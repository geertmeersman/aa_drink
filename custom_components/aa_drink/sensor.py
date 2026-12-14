"""AA Drink sensor platform."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
import logging
from typing import Any

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import EntityDescription
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.typing import StateType

from . import AADrinkDataUpdateCoordinator
from .const import DOMAIN
from .entity import AADrinkEntity
from .models import AADrinkItem

_LOGGER = logging.getLogger(__name__)


@dataclass
class AADrinkSensorDescription(SensorEntityDescription):
    """Class to describe an AA Drink sensor."""

    value_fn: Callable[[Any], StateType] | None = None


SENSOR_DESCRIPTIONS: list[AADrinkSensorDescription] = [
    AADrinkSensorDescription(
        key="boost_points", icon="mdi:star-circle", native_unit_of_measurement="pts"
    ),
    AADrinkSensorDescription(key="transactions", icon="mdi:history"),
    AADrinkSensorDescription(key="codes", icon="mdi:barcode"),
    AADrinkSensorDescription(key="activities", icon="mdi:run"),
]


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the AA Drink sensors."""
    coordinator: AADrinkDataUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    entities: list[AADrinkSensor] = []

    SUPPORTED_KEYS = {d.key: d for d in SENSOR_DESCRIPTIONS}

    if coordinator.data:
        for item in coordinator.data.values():
            if description := SUPPORTED_KEYS.get(item.type):
                sensor_description = AADrinkSensorDescription(
                    key=str(item.key),
                    translation_key=item.translation_key or None,
                    name=item.name if not item.translation_key else None,
                    value_fn=description.value_fn,
                    native_unit_of_measurement=description.native_unit_of_measurement,
                    icon=description.icon,
                )
                entities.append(
                    AADrinkSensor(
                        coordinator=coordinator,
                        description=sensor_description,
                        item=item,
                    )
                )

        async_add_entities(entities)


class AADrinkSensor(AADrinkEntity, SensorEntity):
    """Representation of an AA Drink sensor."""

    entity_description: AADrinkSensorDescription

    def __init__(
        self,
        coordinator: AADrinkDataUpdateCoordinator,
        description: EntityDescription,
        item: AADrinkItem,
    ) -> None:
        """Set entity ID."""
        super().__init__(coordinator, description, item)
        self.entity_id = f"sensor.{DOMAIN}_{self.item.key}"

    @property
    def native_value(self) -> StateType:
        """Return the state of the sensor."""
        state = self.item.state
        if self.entity_description.value_fn:
            return self.entity_description.value_fn(state)
        return state

    @property
    def extra_state_attributes(self):
        """Return attributes for sensor."""
        if not self.coordinator.data:
            return {}
        attributes = {"last_synced": self.last_synced}
        attributes.update(self.item.extra_attributes)
        return attributes
