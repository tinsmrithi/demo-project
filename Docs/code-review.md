# Code Review — `src/`

**Date:** 2026-06-14

---

## `src/weather.py`

**[Info] Missing type hints on all functions**
`get_weather`, `get_temperature_label`, and `get_humidity_label` have no type annotations. `temperature_converter.py` in the same project uses them consistently — align for uniformity.

```python
# current
def get_weather(city, temperature, condition):

# suggested
def get_weather(city: str, temperature: float, condition: str) -> dict:
```

**[Warning] `condition` not guarded against non-string input**
`get_weather` calls `condition.lower()` before any type check. Passing a non-string (e.g., `None`, `123`) raises an `AttributeError` instead of the expected `ValueError`.

```python
# add before line 10
if not isinstance(condition, str):
    raise TypeError("Condition must be a string")
```

**[Warning] `get_humidity_label` not used or exported anywhere**
The function exists in `weather.py` but is never imported by `display.py` or `__init__.py`. Either wire it into the display layer or document why it's standalone — dead code is a maintenance risk.

**[Info] `VALID_CONDITIONS` is a `list` — use a `set` or `frozenset` for O(1) membership tests**
`condition.lower() not in VALID_CONDITIONS` is O(n) on a list. For a constant lookup table, prefer:

```python
VALID_CONDITIONS: frozenset[str] = frozenset({"sunny", "cloudy", "rainy", "snowy", "windy"})
```

**[Info] `city` validation accepts whitespace-only strings**
`"   "` passes `if not city` because a non-empty string is truthy, but `city.strip().title()` will return `""`. Add `.strip()` before the truthiness check:

```python
if not isinstance(city, str) or not city.strip():
    raise ValueError("City must be a non-empty string")
```

---

## `src/display.py`

**[Warning] No input validation — assumes well-formed dicts**
`format_weather_line`, `print_weather_report`, and `print_single_city` all access `weather["city"]`, `weather["temperature"]`, etc. directly. A missing key raises a raw `KeyError` with no useful message. At minimum, validate the dict shape or document the expected contract.

**[Warning] `print_weather_report` silently handles an empty list**
Calling `print_weather_report([])` prints a header and footer with nothing in between. This is likely unintended. Consider:

```python
if not weather_list:
    raise ValueError("weather_list must not be empty")
```

or print a "No data available" message to make the empty case explicit.

**[Info] No type hints**
Both functions lack annotations. Suggested:

```python
def format_weather_line(weather: dict) -> str: ...
def print_weather_report(weather_list: list[dict]) -> None: ...
def print_single_city(weather: dict) -> None: ...
```

**[Info] `print_single_city` duplicates the "feels like" logic from `format_weather_line`**
Both functions call `get_temperature_label(weather["temperature"])` directly. This is minor but worth noting if more fields are added later.

---

## `src/temperature_converter.py`

**[Info] `bool` values pass the `isinstance(value, (int, float))` guard**
In Python, `bool` is a subclass of `int`, so `celsius_to_fahrenheit(True)` returns `33.8` without raising. If booleans should be rejected:

```python
if isinstance(value, bool) or not isinstance(value, (int, float)):
    raise TypeError(...)
```

**[Info] `convert_temperature` passes `float(value)` to helpers that already accept `int | float`**
The explicit `float()` cast on lines 74 and 76 is redundant — the helpers already handle both types and internally cast. Not a bug, just minor noise.

**[Info] The module docstring is a one-liner at file level — consider a richer module docstring or none**
The current `"""Temperature conversion utilities with input validation."""` is minimal but acceptable. No action required.

---

## `src/__init__.py`

**[Info] Package is effectively empty**
The `# src package` comment is a placeholder. If `src` is intended as a public package, consider re-exporting key symbols (`get_weather`, `print_weather_report`) here for cleaner imports.

---

## Summary

| Severity | Count | Files Affected |
|----------|-------|----------------|
| Critical | 0     | —              |
| Warning  | 4     | `weather.py`, `display.py` |
| Info     | 7     | all files      |

The most actionable fixes are the **unguarded `condition.lower()` call** in `weather.py` and the **missing input validation** in `display.py` — both can produce confusing runtime errors. The rest are quality improvements aligned with the project's own conventions.
