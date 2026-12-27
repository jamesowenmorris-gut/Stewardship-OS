"""Node state sensor."""
from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, STATE_LOW_BATTERY, STATE_NORMAL, STATE_SOLAR_SURPLUS


async def async_setup_entry(hass, entry, async_add_entities):
    """Set up the sensor."""
    async_add_entities([StewardshipStateSensor(hass.data[DOMAIN][entry.entry_id])])


class StewardshipStateSensor(CoordinatorEntity, SensorEntity):
    """Current state of this home."""

    _attr_name = "Stewardship Node State"
    _attr_icon = "mdi:home-lightning-bolt"
    _attr_device_class = SensorDeviceClass.ENUM
    _attr_options = [STATE_LOW_BATTERY, STATE_SOLAR_SURPLUS, STATE_NORMAL]
    _attr_translation_key = "node_state"

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_unique_id = f"stewardship_state_{coordinator.config_entry.entry_id}"

    @property
    def native_value(self):
        return self.coordinator.data["node_state"]

    @property
    def extra_state_attributes(self):
        data = self.coordinator.data
        return {k: v for k, v in data.items() if k != "node_state"}
