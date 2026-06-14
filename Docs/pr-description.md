## PR Title
`Add temperature converter module with end-to-end pytest coverage`

## Summary
- Added a new temperature conversion module to support Celsius/Fahrenheit conversion in both directions with strict input validation and clear error messages.
- Implemented a general-purpose conversion function with unit normalization (`c`, `f`, `celsius`, `fahrenheit`) to simplify future integrations.
- Added comprehensive pytest coverage, including happy paths, edge scenarios, and end-to-end round-trip conversion checks.

## Changes Detail
| File | Change Type | Description |
|------|-------------|-------------|
| `src/temperature_converter.py` | Added | Added `celsius_to_fahrenheit`, `fahrenheit_to_celsius`, and `convert_temperature` with type hints, docstrings, and explicit error handling. |
| `tests/test_temperature_converter.py` | Added | Added tests for direct conversions, alias/case-insensitive units, invalid input types, invalid units, and round-trip end-to-end behavior. |

## Testing Steps
1. Run the targeted test file:
   ```powershell
   Set-Location "C:\Users\Smrithi_Vijayan\IdeaProjects\demo-project"
   pytest -v tests/test_temperature_converter.py
   ```
2. Run the full suite:
   ```powershell
   pytest -v
   ```
3. Run coverage report:
   ```powershell
   pytest --cov=src
   ```

## Checklist
- [x] Tests added/updated
- [ ] Documentation updated (if applicable)
- [x] No breaking changes
- [x] No sensitive data exposed

