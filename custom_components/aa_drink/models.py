"""Models used by AA Drink."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TypedDict


class AADrinkConfigEntryData(TypedDict):
    """Config entry for the AA Drink integration."""

    email: str | None
    password: str | None


@dataclass
class AADrinkItem:
    """AA Drink item model."""

    name: str = ""
    key: str = ""
    type: str = ""
    translation_key: str = ""
    state: str = ""
    device_key: str = ""
    device_name: str = ""
    device_model: str = ""
    extra_attributes: dict = field(default_factory=dict)
