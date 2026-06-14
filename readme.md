# Weather Demo

A minimal Python project that models and displays weather data using clean, print-based output.

## Development Commands

```powershell
pytest
pytest --cov=src
pytest -v
python -m src.display
```

## AI Command Usage

Use the custom command file `.claude/commands/pull-request.md` to generate a professional PR title and body from the latest branch changes.

Typical flow:

1. Run your tests locally.
2. Update `Docs/pr-description.md` with generated PR content.
3. Create the PR using GitHub CLI.

```powershell
gh pr create --base main --head <your-branch> --title "<your-title>" --body-file Docs/pr-description.md
```

