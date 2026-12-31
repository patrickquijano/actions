# Development

This guide covers the setup, the commands, and the layout of the repository. Back to the [README](../README.md).

## Prerequisites

- Node.js 22.13 or later in the 22 series, or Node.js 24 or later
- [pnpm](https://pnpm.io/installation) 10 or later, which switches to the version pinned in `package.json`
- [Go](https://go.dev/doc/install) 1.22 or later, to install yamlfmt
- Python 3.12 or later, for the Git and Claude Code hooks
- [pipx](https://pipx.pypa.io/), to install yamllint, Ruff, and ShellCheck
- [yamlfmt](https://github.com/google/yamlfmt), [yamllint](https://yamllint.readthedocs.io/en/stable/quickstart.html), [Ruff](https://docs.astral.sh/ruff/), and [ShellCheck](https://www.shellcheck.net/), on your `PATH`

## Setup

Install the tools and the Git hooks:

```sh
go install github.com/google/yamlfmt/cmd/yamlfmt@v0.21.0
pipx install yamllint
pipx install ruff
pipx install shellcheck-py
pnpm install
```

Go installs yamlfmt in `$(go env GOPATH)/bin`. Add that directory to your `PATH`.

## Commands

| Command                 | Purpose                                                                       |
| ----------------------- | ----------------------------------------------------------------------------- |
| `pnpm run format`       | Format every supported file with Prettier, yamlfmt, and Ruff                  |
| `pnpm run format:check` | Report files that are not formatted                                           |
| `pnpm run lint`         | Run every linter and the action check                                         |
| `pnpm run lint:md`      | Lint Markdown files with markdownlint-cli2                                    |
| `pnpm run lint:yaml`    | Lint YAML files with yamllint, where a warning is an error                    |
| `pnpm run lint:js`      | Lint JavaScript and JSON files with ESLint, where a warning is an error       |
| `pnpm run lint:py`      | Lint Python files with Ruff                                                   |
| `pnpm run lint:actions` | Check every action against the project rules, with ShellCheck for its scripts |
| `pnpm run check`        | Run the format check, the linters, and the action check                       |

The [Lint workflow](../.github/workflows/lint.yml) runs the same checks on every pull request and on every push to `main`.

## Formatters and linters

| Files                    | Formatter | Linter            | Configuration                     |
| ------------------------ | --------- | ----------------- | --------------------------------- |
| Markdown                 | Prettier  | markdownlint-cli2 | `.markdownlint-cli2.jsonc`        |
| YAML                     | yamlfmt   | yamllint          | `.yamlfmt.yaml`, `.yamllint.yaml` |
| JavaScript and JSON      | Prettier  | ESLint            | `eslint.config.mjs`               |
| Python                   | Ruff      | Ruff              | `ruff.toml`                       |
| Shell scripts of actions | None      | ShellCheck        | `scripts/check-actions.mjs`       |
| Commit messages          | None      | commitlint        | `.commitlintrc.json`              |

Prettier reads `.prettierrc.json` and `.editorconfig`. `.editorconfig` turns off the print width of Prettier, and `ruff.toml` sets the highest line length that Ruff accepts. `.prettierignore` leaves YAML files to yamlfmt. YAML files follow the [YAML rule](../.claude/rules/yaml.md).

## Layout

```text
<action-name>/
  action.yml                 Action metadata and steps
  README.md                  Inputs, outputs, permissions, and example
docs/                        Guides that README.md links to
.github/
  dependabot.yml             Weekly updates for npm packages and pinned actions
  workflows/
    lint.yml                 Format check, linters, and action check
    test-<action-name>.yml   Test workflow for one action
.claude/
  hooks/                     Format and lint after each edit by Claude Code
  rules/                     Project rules
  skills/
    build-composite-action/  Claude Code skill that adds or updates an action
.husky/                      Git hooks
scripts/
  check-actions.mjs          Check that every action follows the project rules
CHANGELOG.md                 Notable changes of each version
pnpm-workspace.yaml          pnpm settings, such as overrides for vulnerable packages
```
