"""AA Drink integration."""

from __future__ import annotations

import hashlib
import logging
from pathlib import Path
import shutil

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from requests.exceptions import ConnectionError

from .client import AADrinkClient
from .const import COORDINATOR_UPDATE_INTERVAL, DOMAIN, PLATFORMS
from .exceptions import (
    AADrinkException,
    AADrinkServiceException,
    BadCredentialsException,
)
from .models import AADrinkItem

_LOGGER = logging.getLogger(__name__)
STORAGE_VERSION = 1
BLUEPRINT_HASHES_STORAGE_KEY = f"{DOMAIN}_blueprint_hashes"


def _md5(path: Path) -> str:
    """Return the MD5 hex digest of a file."""
    return hashlib.md5(path.read_bytes()).hexdigest()  # noqa: S324


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Set up AA Drink integration."""
    store = Store(hass, STORAGE_VERSION, BLUEPRINT_HASHES_STORAGE_KEY)
    stored_hashes: dict[str, str] = await store.async_load() or {}
    updated_hashes = await hass.async_add_executor_job(
        _install_blueprints, hass, stored_hashes
    )
    if updated_hashes != stored_hashes:
        await store.async_save(updated_hashes)
    return True


def _install_blueprints(
    hass: HomeAssistant, stored_hashes: dict[str, str]
) -> dict[str, str]:
    """Copy bundled blueprints to the HA blueprints folder.

    A blueprint is only overwritten when the installed file still matches the
    hash that was recorded when we last wrote it (i.e. the user has not edited
    it).  This preserves user customisations while still delivering updates.
    """
    src = Path(__file__).parent / "blueprints"
    dst = Path(hass.config.config_dir) / "blueprints"
    hashes = dict(stored_hashes)
    if not src.exists():
        return hashes
    for blueprint in src.rglob("*.yaml"):
        relative = str(blueprint.relative_to(src))
        target = dst / relative
        bundled_hash = _md5(blueprint)
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(blueprint, target)
            hashes[relative] = bundled_hash
            _LOGGER.debug("Installed new blueprint: %s", relative)
        elif hashes.get(relative) == bundled_hash:
            _LOGGER.debug("Blueprint already up to date, skipping: %s", relative)
        elif _md5(target) != hashes.get(relative):
            _LOGGER.debug(
                "Blueprint %s was modified by the user, skipping update", relative
            )
        else:
            shutil.copy2(blueprint, target)
            hashes[relative] = bundled_hash
            _LOGGER.debug("Updated blueprint: %s", relative)
    return hashes


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up AA Drink from a config entry."""
    hass.data.setdefault(DOMAIN, {})

    client = AADrinkClient(
        email=entry.data[CONF_EMAIL],
        password=entry.data[CONF_PASSWORD],
    )

    dev_reg = dr.async_get(hass)
    hass.data[DOMAIN][entry.entry_id] = coordinator = AADrinkDataUpdateCoordinator(
        hass,
        config_entry=entry,
        dev_reg=dev_reg,
        client=client,
    )

    await coordinator.async_load_stored_data()
    if coordinator.data:
        await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
        hass.async_create_task(coordinator.async_request_refresh())
    else:
        await coordinator.async_config_entry_first_refresh()
        await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    if unload_ok := await hass.config_entries.async_unload_platforms(entry, PLATFORMS):
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok


async def async_remove_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Remove a config entry and clean up stored data."""
    store = Store(hass, STORAGE_VERSION, f"{DOMAIN}.{entry.entry_id}.data")
    await store.async_remove()
    blueprint_store = Store(hass, STORAGE_VERSION, BLUEPRINT_HASHES_STORAGE_KEY)
    await blueprint_store.async_remove()


class AADrinkDataUpdateCoordinator(DataUpdateCoordinator):
    """Data update coordinator for AA Drink."""

    data: dict[str, AADrinkItem]
    config_entry: ConfigEntry

    def __init__(
        self,
        hass: HomeAssistant,
        config_entry: ConfigEntry,
        dev_reg: dr.DeviceRegistry,
        client: AADrinkClient,
    ) -> None:
        """Initialize coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=COORDINATOR_UPDATE_INTERVAL,
            config_entry=config_entry,
        )
        self._device_registry = dev_reg
        self.client = client
        self._store = Store(
            hass, STORAGE_VERSION, f"{DOMAIN}.{config_entry.entry_id}.data"
        )

    async def async_load_stored_data(self) -> None:
        """Load persisted data from storage into self.data on startup."""
        stored = await self._store.async_load()
        if isinstance(stored, dict):
            self.data = {k: AADrinkItem(**v) for k, v in stored.items()}
            _LOGGER.debug("Loaded %d items from storage", len(self.data))

    async def _async_update_data(self) -> dict | None:
        """Update data."""
        try:
            data = await self.hass.async_add_executor_job(self.client.fetch_data)
            await self._store.async_save({k: vars(v) for k, v in data.items()})
            return data
        except BadCredentialsException as exception:
            raise ConfigEntryAuthFailed(exception) from exception
        except ConnectionError as exception:
            raise UpdateFailed(f"ConnectionError {exception}") from exception
        except AADrinkServiceException as exception:
            raise UpdateFailed(f"AADrinkServiceException {exception}") from exception
        except AADrinkException as exception:
            raise UpdateFailed(f"AADrinkException {exception}") from exception
        except Exception as exception:
            raise UpdateFailed(f"Exception {exception}") from exception
