## PR Title
`[GH-1] Add find_day module, tests, and code quality fixes`

## Summary
- Added `src/find_day.py`: a day-of-week calculator supporting YYYY-MM-DD and DD-MM-YYYY input, with full type hints, input validation, and structured error handling.
- Extracted `run()` from `main()` to make the CLI output path unit-testable without mocking `input()`.
- Added `tests/test_find_day.py` with 10 tests covering happy paths, edge cases, and error scenarios for all public functions.
- Applied code review fixes: added `isinstance` type guard to `parse_date`, moved `logging.basicConfig` out of `main()` and into the `__main__` guard.
- Added `src/temperature_converter.py` with validated Celsius/Fahrenheit conversions and comprehensive pytest coverage.
- Standardized PR workflow with a canonical `/pull-request` slash command and converted `/create-pr` to an alias.

## Changes Detail
| File | Change Type | Description |
|------|-------------|-------------|
| `src/find_day.py` | Added | Day-of-week calculator with `parse_date`, `get_weekday`, `find_day`, `run`, and `main` functions |
| `tests/test_find_day.py` | Added | 10 pytest tests covering all public functions in `find_day.py` |
| `src/temperature_converter.py` | Added | `celsius_to_fahrenheit`, `fahrenheit_to_celsius`, and `convert_temperature` with type hints and validation |
| `tests/test_temperature_converter.py` | Added | Tests for happy path, edge cases, invalid input types/units, and round-trip conversions |
| `Docs/code-review.md` | Added | Senior-level review report covering all `src/` files |
| `Docs/pr-description.md` | Modified | Updated to include `find_day` work |
| `.claude/commands/pull-request.md` | Added | Canonical slash-command for PR generation |
| `.claude/commands/PR-creation.md` | Modified | Updated PR creation command |
| `.claude/commands/generate-code.md` | Added | Code generation slash command |
| `readme.md` | Added | Command usage guidance |
| `claude.md` | Modified | Updated project instructions |
| `api-response.json` | Added | Sample API response from jsonplaceholder |

## Testing Steps
1. Run targeted `find_day` tests:
   ```powershell
   pytest -v tests/test_find_day.py
   ```
2. Run all tests:
   ```powershell
   pytest -v
   ```
3. Run with coverage:
   ```powershell
   pytest --cov=src
   ```

## Checklist
- [x] Tests added/updated
- [x] Documentation updated (if applicable)
- [x] No breaking changes
- [x] No sensitive data exposed
