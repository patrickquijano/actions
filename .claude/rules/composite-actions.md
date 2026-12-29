---
paths:
  - '**/action.yml'
  - '**/*.sh'
  - '.github/workflows/*.yml'
---

# Composite actions and workflows

## Security

- Never put `${{ }}` inside a `run` script. Pass the value through `env` and read it as a quoted shell variable.
- Pin every third-party `uses` to a full commit SHA, with the version in a trailing comment.
- Take a secret as an input, and never print it. Name the needed token scope in the input description.
- Set `permissions` in every workflow, starting from `contents: read`.

## Naming

- Directory: kebab-case, starting with a verb. Metadata file: `action.yml`.
- `name` in `action.yml` and in the README table: the directory name in sentence case, such as `Setup tools` for `setup-tools`. Test workflow `name`: `Test <action-name>`.
- Inputs, outputs, and step IDs: kebab-case. Environment variables for inputs: `<ACTION>_<INPUT>`, such as `GREET_NAME`, so that they never replace a system variable.
- Main script file: `<action-name>.sh`.

## Interface

- Give every input and output a `description`. Give every optional input a `default`.
- Every input arrives as a string. Compare booleans with `== 'true'`.
- Check required inputs in the first step and fail with an `::error::` message that names the input. GitHub does not enforce `required: true`.
- Renaming or removing an input or output, changing a default, or making an input required is a breaking change. Mark the commit with `!`.

## Steps

- Set `shell: sh` and write POSIX shell. Actions support every Linux system, such as Ubuntu, Alpine, Fedora, and RHEL. This rule has no exception.
- Use only POSIX utilities and options: no `sed -i`, `grep -P`, `readlink -f`, or `echo -e`. Print a variable with `printf '%s\n'`, because `echo` treats a backslash differently in each shell. For any other tool, such as `curl` or `jq`, check `command -v` first and fail with an `::error::` message that names it.
- Never install a package or call a distribution's package manager, unless that is the job of the action.
- `sh` has no `pipefail`. Store the output of a command that can fail in a variable before you pipe it.
- Write outputs to `"${GITHUB_OUTPUT}"`. Use a random delimiter for a value that can hold a newline.
- Move a script longer than about 20 lines to a `.sh` file in the action directory. Start it with `#!/bin/sh` and `set -eu`, and call it with `sh "${GITHUB_ACTION_PATH}/<file>.sh"`.
- Reference another action in this repository with the `$/` prefix, never with `patrickquijano/actions/...@ref`.

Verify: `pnpm run check`, then a passing test workflow run for the changed action.
