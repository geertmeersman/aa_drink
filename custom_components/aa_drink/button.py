"""AA Drink button platform."""

from __future__ import annotations

import logging

from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory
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
        item = next(
            (
                i
                for i in coordinator.data.values()
                if i.type == "activities" and i.key.endswith("_claimable")
            ),
            None,
        )
        if item:
            async_add_entities(
                [
                    AADrinkClaimButton(coordinator, item),
                    AADrinkRefreshButton(coordinator, item),
                ]
            )


class AADrinkClaimButton(AADrinkEntity, ButtonEntity):
    """Button to claim all claimable activities."""

    def __init__(
        self, coordinator: AADrinkDataUpdateCoordinator, item: AADrinkItem
    ) -> None:
        """Initialize the button."""
        from homeassistant.components.button import ButtonEntityDescription

        description = ButtonEntityDescription(
            key="claim_activities", translation_key="claim_activities"
        )
        super().__init__(coordinator, description, item)
        self._attr_unique_id = f"{DOMAIN}_claim_activities_{item.device_key}"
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
        _LOGGER.debug(
            "[AADrinkClaimButton] Claimed %d activities: %s", len(results), results
        )

        if results and self.coordinator.data:
            successful = [
                r for r in results if isinstance(r, dict) and r.get("success")
            ]
            last = next((r for r in reversed(successful)), None)
            for key, item in self.coordinator.data.items():
                if item.type == "activities" and key.endswith("_claimable"):
                    item.state = max(0, (item.state or 0) - len(successful))
                    item.extra_attributes = {"activities": []}
                elif item.type == "activities" and key.endswith("_claimed"):
                    item.state = (item.state or 0) + len(successful)
                elif item.type == "boost_points" and last:
                    item.state = int(last["amount_of_coins"])
            self.coordinator.async_set_updated_data(self.coordinator.data)

        self.hass.async_create_task(self.coordinator.async_request_refresh())


class AADrinkRefreshButton(AADrinkEntity, ButtonEntity):
    """Button to trigger a data refresh."""

    def __init__(
        self, coordinator: AADrinkDataUpdateCoordinator, item: AADrinkItem
    ) -> None:
        """Initialize the button."""
        from homeassistant.components.button import ButtonEntityDescription

        description = ButtonEntityDescription(key="refresh", translation_key="refresh")
        super().__init__(coordinator, description, item)
        self._attr_unique_id = f"{DOMAIN}_refresh_{item.device_key}"
        self._attr_icon = "mdi:refresh"
        self._attr_entity_category = EntityCategory.CONFIG
        self.entity_id = f"button.{DOMAIN}_refresh"

    async def async_press(self) -> None:
        """Trigger a data refresh."""
        await self.coordinator.async_request_refresh()
