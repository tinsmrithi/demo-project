"""Temperature conversion utilities with input validation."""

from __future__ import annotations


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a Celsius temperature to Fahrenheit.

    Args:
        celsius: Temperature in Celsius.

    Returns:
        Temperature converted to Fahrenheit.

    Raises:
        TypeError: If celsius is not an int or float.
    """
    if not isinstance(celsius, (int, float)):
        raise TypeError("celsius must be a number (int or float).")

    return (float(celsius) * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert a Fahrenheit temperature to Celsius.

    Args:
        fahrenheit: Temperature in Fahrenheit.

    Returns:
        Temperature converted to Celsius.

    Raises:
        TypeError: If fahrenheit is not an int or float.
    """
    if not isinstance(fahrenheit, (int, float)):
        raise TypeError("fahrenheit must be a number (int or float).")

    return (float(fahrenheit) - 32) * 5 / 9


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature between Celsius and Fahrenheit.

    Supported units:
        - "celsius", "fahrenheit"
        - "c", "f" (case-insensitive)

    Args:
        value: Input temperature value.
        from_unit: Source unit.
        to_unit: Target unit.

    Returns:
        Converted temperature as float.

    Raises:
        TypeError: If value is not numeric or units are not strings.
        ValueError: If units are invalid or conversion is not supported.
    """
    if not isinstance(value, (int, float)):
        raise TypeError("value must be a number (int or float).")
    if not isinstance(from_unit, str):
        raise TypeError("from_unit must be a string.")
    if not isinstance(to_unit, str):
        raise TypeError("to_unit must be a string.")

    normalized_from = _normalize_unit(from_unit)
    normalized_to = _normalize_unit(to_unit)

    if normalized_from == normalized_to:
        return float(value)
    if normalized_from == "celsius" and normalized_to == "fahrenheit":
        return celsius_to_fahrenheit(float(value))
    if normalized_from == "fahrenheit" and normalized_to == "celsius":
        return fahrenheit_to_celsius(float(value))

    raise ValueError(
        f"Unsupported conversion: from '{from_unit}' to '{to_unit}'."
    )


def _normalize_unit(unit: str) -> str:
    """Normalize a temperature unit to canonical form."""
    normalized = unit.strip().lower()
    mapping = {
        "c": "celsius",
        "celsius": "celsius",
        "f": "fahrenheit",
        "fahrenheit": "fahrenheit",
    }

    if normalized not in mapping:
        raise ValueError(
            "unit must be one of: 'celsius', 'fahrenheit', 'c', 'f'."
        )
    return mapping[normalized]

