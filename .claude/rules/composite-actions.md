---
paths:
  - '**/action.yml'
  - '.github/workflows/*.yml'
---

# Composite actions and workflows

## Security

- Never put `${{ }}` inside a `run` script. Pass the value through `env` and read it as a quoted shell variable.
- Pin every third-party `uses` to a full commit SHA, with the version in a trailing comment.
- Take a secret as an input, and never print it. Name the needed token scope in the input description.
- Set `permissions` in every workflow, starting from `contents: read`.

## Interface

- Give every input and output a `description`. Give every optional input a `default`.
- Every input arrives as a string. Compare booleans with `== 'true'`.
- Check required inputs in the first step and fail with an `::error::` message that names the input. GitHub does not enforce `required: true`.
- Renaming or removing an input or output, or changing a default, is a breaking change. Mark the commit with `!`.

## Steps

- Set `shell` to `bash` unless the action targets Windows only.
- Write outputs to `"${GITHUB_OUTPUT}"`. Use a random delimiter for a value that can hold a newline.
- Move a script longer than about 20 lines to a file in the action directory, and call it through `"${GITHUB_ACTION_PATH}"`.
- Reference another action in this repository with the `$/` prefix, never with `patrickquijano/actions/...@ref`.

Verify: `pnpm run check`, then a passing test workflow run for the changed action.
