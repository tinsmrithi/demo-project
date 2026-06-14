## PR Title
`Add temperature converter and standardize PR command workflow`

## Summary
- Added a temperature converter feature with validated Celsius/Fahrenheit conversions and clear exception handling.
- Added comprehensive pytest coverage for conversion happy paths, edge cases, and end-to-end round-trip behavior.
- Standardized PR workflow documentation by adding a canonical `/pull-request` command and aligning `/create-pr` to reference it.

## Changes Detail
| File | Change Type | Description |
|------|-------------|-------------|
| `src/temperature_converter.py` | Added | Added `celsius_to_fahrenheit`, `fahrenheit_to_celsius`, and `convert_temperature` with type hints, docstrings, and explicit input validation. |
| `tests/test_temperature_converter.py` | Added | Added tests for happy path conversions, edge behavior, invalid input types/units, and end-to-end round-trip scenarios. |
| `.claude/commands/pull-request.md` | Added | Added canonical slash-command guidance for generating and creating PRs from latest changes. |
| `.claude/commands/create-pr.md` | Modified | Converted to an alias command that points to `.claude/commands/pull-request.md` to prevent instruction drift. |
| `readme.md` | Added | Added command usage guidance for PR generation and GitHub CLI PR creation. |

## Testing Steps
1. Run the targeted converter tests:
   ```powershell
   Set-Location "C:\Users\Smrithi_Vijayan\IdeaProjects\demo-project"
   pytest -v tests/test_temperature_converter.py
   ```
2. Run all tests:
   ```powershell
   pytest -v
   ```
3. Run coverage:
   ```powershell
   pytest --cov=src
   ```

## Checklist
- [x] Tests added/updated
- [x] Documentation updated (if applicable)
- [x] No breaking changes
- [x] No sensitive data exposed

