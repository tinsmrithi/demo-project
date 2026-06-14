Create a pull request from the current branch using the latest repository changes.

Goal:
- Produce a high-quality PR title and body based on staged, unstaged, and untracked changes.
- Use `Docs/pr-description.md` as the canonical body file when available.

Process:
1. Confirm current branch is not `main`.
2. Summarize latest changes from source and tests.
3. Generate:
   - PR title (<= 70 chars)
   - PR summary bullets (what changed and why)
   - File-level change table
   - Testing steps
   - Checklist
4. If `Docs/pr-description.md` exists, update it with the generated content.
5. Provide the exact `gh pr create` command using:
   - `--base main`
   - `--head <current-branch>`
   - `--title "<title>"`
  - `--body-file Docs/pr-description.md`
6. If GitHub CLI is unavailable, provide manual PR creation steps.

Output format:
## PR Title
`<short descriptive title under 70 characters>`

## Summary
- <bullet point 1: what changed and why>
- <bullet point 2: what changed and why>
- <bullet point 3 (optional)>

## Changes Detail
| File | Change Type | Description |
|------|-------------|-------------|
| `<file path>` | Added / Modified / Deleted | <brief description> |

## Testing Steps
1. <step 1>
2. <step 2>
3. <step 3>

## Checklist
- [ ] Tests added/updated
- [ ] Documentation updated (if applicable)
- [ ] No breaking changes
- [ ] No sensitive data exposed

