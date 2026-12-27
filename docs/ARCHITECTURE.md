# Architecture

Stewardship OS is a Home Assistant integration that reads three sensors and reports one state. It controls nothing and sends no data off Home Assistant.

## Files

All in `custom_components/stewardship/`:

| File | Purpose |
|---|---|
| `__init__.py` | Loads and unloads the integration |
| `config_flow.py` | Setup and reconfigure forms |
| `const.py` | Names, states and the low battery threshold |
| `coordinator.py` | Reads the sensors every 30 seconds and decides the state |
| `sensor.py` | The **Stewardship Node State** entity |
| `manifest.json` | Integration metadata |
| `strings.json`, `translations/en.json` | Text for forms and states |

## How the state is decided

The first matching rule wins:

1. Battery reading unusable: unknown
2. Battery below 20%: `low_battery`
3. Solar or consumption reading unusable: unknown
4. Solar above consumption: `solar_surplus`
5. Otherwise: `normal`

A reading is unusable if it is missing, not a finite number, negative, in an unsupported unit, or a battery level outside 0 to 100.

## Not built

Load control, grid outage detection and sharing energy between homes over MQTT are ideas only. See the principles in the [README](../README.md).
