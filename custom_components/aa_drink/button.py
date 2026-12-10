"""AA Drink button platform."""

from __future__ import annotations

import logging

from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import AADrinkDataUpdateCoordinator
from .const import DOMAIN
from .entity import AADrinkEntity
from .models import AADrinkItem

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up AA Drink buttons."""
    coordinator: AADrinkDataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]

    if coordinator.data:
        item = next((i for i in coordinator.data.values() if i.type == "activities" and i.key.endswith("_claimable")), None)
        if item:
            async_add_entities([AADrinkClaimButton(coordinator, item)])


class AADrinkClaimButton(AADrinkEntity, ButtonEntity):
    """Button to claim all claimable activities."""

    def __init__(self, coordinator: AADrinkDataUpdateCoordinator, item: AADrinkItem) -> None:
        """Initialize the button."""
        from homeassistant.helpers.entity import EntityDescription
        description = EntityDescription(key="claim_activities", name="Verzilver activiteiten")
        super().__init__(coordinator, description, item)
        self._attr_unique_id = f"{DOMAIN}_claim_activities_{item.device_key}"
        self._attr_name = "Verzilver activiteiten"
        self._attr_icon = "mdi:hand-coin"
        self.entity_id = f"button.{DOMAIN}_claim_activities"

    async def async_press(self) -> None:
        """Claim all claimable activities."""
        if not self.item.state:
            _LOGGER.debug("[AADrinkClaimButton] No claimable activities, skipping")
            return
        results = await self.hass.async_add_executor_job(
            self.coordinator.client.claim_activities
        )
        _LOGGER.debug("[AADrinkClaimButton] Claimed %d activities: %s", len(results), results)
        await self.coordinator.async_request_refresh()
