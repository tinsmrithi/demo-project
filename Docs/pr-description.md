## PR Title
`Add temperature converter, code review, and PR workflow improvements`

## Summary
- Added a temperature converter module with validated Celsius/Fahrenheit conversions, full type hints, and clear exception handling.
- Added comprehensive pytest coverage for conversion happy paths, edge cases, and round-trip behavior.
- Added a structured senior-level code review report for all `src/` files, saved under `Docs/code-review.md`.
- Standardized the PR workflow by introducing a canonical `/pull-request` slash command and converting `/create-pr` to an alias.
- Added `readme.md` with command usage guidance and captured a sample API response from jsonplaceholder.

## Changes Detail
| File | Change Type | Description |
|------|-------------|-------------|
| `src/temperature_converter.py` | Added | `celsius_to_fahrenheit`, `fahrenheit_to_celsius`, and `convert_temperature` with type hints, docstrings, and input validation. |
| `tests/test_temperature_converter.py` | Added | Tests for happy path, edge cases, invalid input types/units, and round-trip conversions. |
| `Docs/code-review.md` | Added | Senior-level review report covering bugs, warnings, and info-level findings across all `src/` files. |
| `Docs/pr-description.md` | Added | Canonical PR description file used as the `--body-file` for `gh pr create`. |
| `.claude/commands/pull-request.md` | Added | Canonical slash-command guidance for generating and creating PRs from latest changes. |
| `.claude/commands/create-pr.md` | Modified | Converted to an alias that points to `pull-request.md` to prevent instruction drift. |
| `.claude/commands/PR-creation` | Added | Alias entry point that delegates to `pull-request.md` for PR generation. |
| `readme.md` | Added | Command usage guidance for PR generation and GitHub CLI PR creation. |
| `api-response.json` | Added | Sample API response captured from jsonplaceholder posts/1. |
| `claude.md` | Modified | Updated project instructions. |

## Testing Steps
1. Run the targeted converter tests:
   ```powershell
   pytest -v tests/test_temperature_converter.py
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
