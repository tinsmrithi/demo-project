"""Tests for src.temperature_converter."""

import math

import pytest

from src.temperature_converter import (
    celsius_to_fahrenheit,
    convert_temperature,
    fahrenheit_to_celsius,
)


def test_celsius_to_fahrenheit_returns_32_when_zero_celsius() -> None:
    """Convert freezing point from C to F."""
    assert celsius_to_fahrenheit(0) == 32.0


def test_celsius_to_fahrenheit_returns_212_when_boiling_point() -> None:
    """Convert boiling point from C to F."""
    assert celsius_to_fahrenheit(100) == 212.0


def test_fahrenheit_to_celsius_returns_0_when_32_fahrenheit() -> None:
    """Convert freezing point from F to C."""
    assert fahrenheit_to_celsius(32) == 0.0


def test_fahrenheit_to_celsius_returns_100_when_212_fahrenheit() -> None:
    """Convert boiling point from F to C."""
    assert fahrenheit_to_celsius(212) == 100.0


def test_convert_temperature_returns_same_value_when_units_match() -> None:
    """No conversion should happen when units are the same."""
    assert convert_temperature(25, "celsius", "celsius") == 25.0


def test_convert_temperature_supports_short_units_case_insensitive() -> None:
    """Support c/f aliases with mixed casing."""
    result = convert_temperature(0, "C", "f")
    assert result == 32.0


def test_convert_temperature_c_to_f_when_valid_input() -> None:
    """End-to-end conversion from C to F."""
    result = convert_temperature(37, "celsius", "fahrenheit")
    assert math.isclose(result, 98.6, rel_tol=1e-9)


def test_convert_temperature_f_to_c_when_valid_input() -> None:
    """End-to-end conversion from F to C."""
    result = convert_temperature(98.6, "fahrenheit", "celsius")
    assert math.isclose(result, 37.0, rel_tol=1e-9)


def test_convert_temperature_round_trip_when_celsius_to_f_and_back() -> None:
    """End-to-end round-trip scenario keeps original value."""
    original_c = 21.5
    fahrenheit = convert_temperature(original_c, "celsius", "fahrenheit")
    round_trip_c = convert_temperature(fahrenheit, "fahrenheit", "celsius")

    assert math.isclose(round_trip_c, original_c, rel_tol=1e-9)


@pytest.mark.parametrize(
    "value",
    ["10", None, [], {}],
)
def test_celsius_to_fahrenheit_raises_type_error_when_value_is_not_numeric(
    value: object,
) -> None:
    """Reject non-numeric celsius inputs."""
    with pytest.raises(TypeError, match="celsius must be a number"):
        celsius_to_fahrenheit(value)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "value",
    ["10", None, [], {}],
)
def test_fahrenheit_to_celsius_raises_type_error_when_value_is_not_numeric(
    value: object,
) -> None:
    """Reject non-numeric fahrenheit inputs."""
    with pytest.raises(TypeError, match="fahrenheit must be a number"):
        fahrenheit_to_celsius(value)  # type: ignore[arg-type]


def test_convert_temperature_raises_type_error_when_value_is_not_numeric() -> None:
    """Reject invalid conversion values."""
    with pytest.raises(TypeError, match="value must be a number"):
        convert_temperature("15", "celsius", "fahrenheit")  # type: ignore[arg-type]


def test_convert_temperature_raises_type_error_when_units_are_not_strings() -> None:
    """Reject non-string units."""
    with pytest.raises(TypeError, match="from_unit must be a string"):
        convert_temperature(10, 1, "fahrenheit")  # type: ignore[arg-type]

    with pytest.raises(TypeError, match="to_unit must be a string"):
        convert_temperature(10, "celsius", 2)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "from_unit,to_unit",
    [
        ("kelvin", "celsius"),
        ("celsius", "kelvin"),
        ("x", "f"),
        ("c", "y"),
    ],
)
def test_convert_temperature_raises_value_error_when_units_invalid(
    from_unit: str,
    to_unit: str,
) -> None:
    """Reject unsupported units."""
    with pytest.raises(ValueError, match="unit must be one of"):
        convert_temperature(10, from_unit, to_unit)

