# Stewardship OS

An early-stage Home Assistant integration that reports the energy state of a home.

**It does not control anything.** It cannot switch loads, detect a power cut or share energy. Do not rely on it for heating, water or medical equipment.

## What it does today

You choose three sensors: battery level (%), solar generation and home consumption (W or kW). Every 30 seconds it sets **Stewardship Node State**:

| State | Meaning |
|---|---|
| Low battery | Battery is below 20% |
| Solar surplus | Solar generation is higher than consumption |
| Normal | Neither of the above |
| Unknown | A sensor it needs is missing, unreadable, negative or in another unit |

Low battery is reported even if the power sensors are missing.

## Ideas for later (not built)

- Switching off non-essential loads
- Detecting a grid outage
- Sharing surplus with neighbouring homes over MQTT

The long-term principles are **Vitality** (life-critical loads first), **Reciprocity** (share surplus locally) and **Resilience** (cope without the grid).

## Installation

1. In HACS, open the three-dot menu and choose **Custom repositories**.
2. Add `https://github.com/jamesowenmorris-gut/Stewardship-OS` with category **Integration**.
3. Download it and restart Home Assistant.
4. Go to **Settings > Devices & Services > Add Integration > Stewardship OS**.

If you set up an earlier version, use **Reconfigure** on the integration to choose your sensors.

## Licence

AGPLv3. See [LICENSE](LICENSE).
