"""Reads the chosen sensors and decides the node state."""
from __future__ import annotations

import logging
import math
from datetime import timedelta

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import (
    CONF_BATTERY,
    CONF_CONSUMPTION,
    CONF_SOLAR,
    LOW_BATTERY_PERCENT,
    STATE_LOW_BATTERY,
    STATE_NORMAL,
    STATE_SOLAR_SURPLUS,
)

_LOGGER = logging.getLogger(__name__)

# Multipliers to watts. Any other unit is treated as no data.
POWER_UNITS = {"W": 1.0, "kW": 1000.0}


class StewardshipCoordinator(DataUpdateCoordinator):
    """Polls the sensors every 30 seconds."""

    def __init__(self, hass: HomeAssistant, config_entry: ConfigEntry) -> None:
        super().__init__(
            hass,
            _LOGGER,
            config_entry=config_entry,
            name="Stewardship OS",
            update_interval=timedelta(seconds=30),
        )

    def _read(self, key: str, units: dict[str, float]) -> float | None:
        """Return a sensor value, or None if it cannot be trusted."""
        entity_id = self.config_entry.data.get(key)
        state = self.hass.states.get(entity_id) if entity_id else None
        if state is None:
            return None
        factor = units.get(state.attributes.get("unit_of_measurement"))
        if factor is None:
            return None
        try:
            value = float(state.state)
        except ValueError:  # "unknown", "unavailable" or other text
            return None
        if not math.isfinite(value) or value < 0:
            return None
        return value * factor

    async def _async_update_data(self) -> dict:
        battery = self._read(CONF_BATTERY, {"%": 1.0})
        if battery is not None and not 0 <= battery <= 100:
            battery = None
        solar = self._read(CONF_SOLAR, POWER_UNITS)
        consumption = self._read(CONF_CONSUMPTION, POWER_UNITS)
        return {
            "battery_percent": battery,
            "solar_watts": solar,
            "consumption_watts": consumption,
            "node_state": decide(battery, solar, consumption),
        }


def decide(
    battery: float | None, solar: float | None, consumption: float | None
) -> str | None:
    """Return the node state, or None (shown as unknown) without enough data."""
    if battery is None:
        return None
    if battery < LOW_BATTERY_PERCENT:
        return STATE_LOW_BATTERY
    if solar is None or consumption is None:
        return None
    if solar > consumption:
        return STATE_SOLAR_SURPLUS
    return STATE_NORMAL
