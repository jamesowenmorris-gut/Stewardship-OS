"""Run with: pip install homeassistant pytest && python -m pytest"""
from types import SimpleNamespace

import pytest

from custom_components.stewardship.coordinator import (
    POWER_UNITS,
    StewardshipCoordinator,
    decide,
)


def read(value, unit="W", units=POWER_UNITS):
    state = SimpleNamespace(state=value, attributes={"unit_of_measurement": unit})
    fake = SimpleNamespace(
        config_entry=SimpleNamespace(data={"key": "sensor.x"}),
        hass=SimpleNamespace(states=SimpleNamespace(get=lambda _: state)),
    )
    return StewardshipCoordinator._read(fake, "key", units)


@pytest.mark.parametrize(
    "value,unit,expected",
    [
        ("500", "W", 500),
        ("2", "kW", 2000),
        ("0", "W", 0),
        ("-500", "W", None),
        ("-0.1", "kW", None),
        ("unavailable", "W", None),
        ("nan", "W", None),
        ("500", "MW", None),
    ],
)
def test_read_power(value, unit, expected):
    assert read(value, unit) == expected


@pytest.mark.parametrize(
    "battery,solar,consumption,expected",
    [
        (None, 1, 0, None),
        (19.9, None, None, "low_battery"),
        (20, None, 0, None),
        (50, 0, None, None),
        (50, 501, 500, "solar_surplus"),
        (50, 500, 500, "normal"),
    ],
)
def test_decide(battery, solar, consumption, expected):
    assert decide(battery, solar, consumption) == expected
