# Installing Stewardship OS

Stewardship OS only reports a state. It does not control any devices, so do not rely on it for heating, water or medical equipment.

## Before you start

- Home Assistant. It has been tested on 2026.2.3 only.
- [HACS](https://hacs.xyz/). Installing through HACS has not yet been tested.
- Three sensors: battery level (%), solar generation (W or kW) and home consumption (W or kW). Each needs the matching device class (battery or power) to appear in the setup form.

## Install

1. In HACS, open the three-dot menu and choose **Custom repositories**.
2. Add `https://github.com/jamesowenmorris-gut/Stewardship-OS` with category **Integration**.
3. Download **Stewardship OS**, then restart Home Assistant.
4. Go to **Settings > Devices & Services > Add Integration > Stewardship OS**.
5. Enter a node identifier and location, then choose your three sensors.

## Check it works

**Stewardship Node State** should show Low battery, Solar surplus or Normal. It refreshes every 30 seconds.

## Troubleshooting

- **State is Unknown:** check that each chosen sensor has a number of zero or more and one of the units above. A meter that shows exported power as negative will not work as the consumption sensor.
- **Integration not found:** restart Home Assistant after downloading.
- **Upgrading from an earlier version:** use **Reconfigure** to choose your sensors. You can delete the old load shedder switch if it shows as unavailable.
