"""Setup and reconfigure forms."""
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.helpers import selector

from .const import CONF_BATTERY, CONF_CONSUMPTION, CONF_SOLAR, DOMAIN


def _sensor(device_class):
    return selector.EntitySelector(
        selector.EntitySelectorConfig(domain="sensor", device_class=device_class)
    )


SCHEMA = vol.Schema(
    {
        vol.Required("node_id", default="NODE-001"): str,
        vol.Required("location", default="Cardiff"): str,
        vol.Required(CONF_BATTERY): _sensor("battery"),
        vol.Required(CONF_SOLAR): _sensor("power"),
        vol.Required(CONF_CONSUMPTION): _sensor("power"),
    }
)


class StewardshipConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Stewardship OS."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(
                title=f"Stewardship Node: {user_input['node_id']}", data=user_input
            )
        return self.async_show_form(step_id="user", data_schema=SCHEMA)

    async def async_step_reconfigure(self, user_input=None):
        """Change sensors, including for entries made by the old version."""
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            return self.async_update_reload_and_abort(
                entry,
                title=f"Stewardship Node: {user_input['node_id']}",
                data=user_input,
            )
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=self.add_suggested_values_to_schema(SCHEMA, entry.data),
        )
