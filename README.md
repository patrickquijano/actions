# actions

Reusable GitHub Actions for CI/CD: linting, testing, security checks, and release automation.

This repository holds several custom composite actions, one per directory. Use them to add consistent pipeline steps to your workflows without repeating the setup.

- [Available actions](#available-actions)
- [Usage](#usage)
- [Versioning](#versioning)
- [Layout](#layout)
- [Add a composite action](#add-a-composite-action)
- [Development](#development)
- [Contributing](#contributing)
- [Support](#support)
- [License](#license)

## Available actions

No action is available yet. Each new action gets one row here.

| Action | Path | Description |
| ------ | ---- | ----------- |

## Usage

Reference an action by its directory and a Git ref. Replace `<action-name>` with a path from the table and `<ref>` with a full commit SHA or a release tag.

```yaml
steps:
  - uses: patrickquijano/actions/<action-name>@<ref>
```

The inputs, outputs, required permissions, and a full example are in the README of each action.

## Versioning

- Tags follow [Semantic Versioning](https://semver.org/) and cover the whole repository, so one tag releases every action.
- `vX.Y.Z` is a fixed release. `vX` moves to the newest release of that major version.
- A full commit SHA is the safest reference, because [tags can be moved or deleted](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions).
- No release tag exists yet. Use a commit SHA until the first release.

The actions are not listed in GitHub Marketplace. A listing [requires a single metadata file at the repository root](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/publish-in-github-marketplace), and the actions here are in subdirectories.

## Layout

```text
<action-name>/
  action.yml                 Action metadata and steps
  README.md                  Inputs, outputs, permissions, and example
.github/
  dependabot.yml             Weekly updates for npm packages and pinned actions
  workflows/
    lint.yml                 Format check, linters, and action check
    test-<action-name>.yml   Test workflow for one action
.claude/skills/
  build-composite-action/    Claude Code skill that adds or updates an action
scripts/
  check-actions.mjs          Check that every action follows the project rules
pnpm-workspace.yaml          pnpm settings, such as overrides for vulnerable packages
```

## Add a composite action

In Claude Code, run `/build-composite-action <what the action does>` to do these steps. To do them yourself:

1. Create a directory at the repository root. Use a short kebab-case name that starts with a verb, such as `setup-tools`.

2. Add `<action-name>/action.yml`. Every `run` step needs `shell: sh` and a POSIX script, so that the action works on every Linux system.

   ```yaml
   ---
   name: Greet
   description: Print a greeting and return it as an output

   inputs:
     name:
       description: Name to greet
       required: false
       default: world

   outputs:
     greeting:
       description: The printed greeting
       value: ${{ steps.greet.outputs.greeting }}

   runs:
     using: composite
     steps:
       - id: greet
         shell: sh
         env:
           GREET_NAME: ${{ inputs.name }}
         run: |
           greeting="Hello, ${GREET_NAME}"
           printf '%s\n' "${greeting}"
           printf 'greeting=%s\n' "${greeting}" >> "${GITHUB_OUTPUT}"
   ```

3. Add `<action-name>/README.md` with the purpose, inputs, outputs, required permissions, and one example.

4. Add `.github/workflows/test-<action-name>.yml`. The `$/` prefix [runs the action from the same repository and commit](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions), so no checkout is needed. The empty `container` value runs the job on the Ubuntu runner itself. The other values cover Alpine, Fedora, and RHEL through its [Universal Base Image](https://catalog.redhat.com/en/software/containers/ubi10/66f2a8d39bdbdc1b74e81460).

   ```yaml
   ---
   name: Test greet

   on:
     pull_request:
       paths:
         - greet/**
         - .github/workflows/test-greet.yml

   permissions:
     contents: read

   jobs:
     test:
       name: Test on ${{ matrix.container || 'ubuntu' }}
       runs-on: ubuntu-26.04
       container: ${{ matrix.container }}
       timeout-minutes: 10
       strategy:
         fail-fast: false
         matrix:
           container: ['', alpine:3, fedora:latest, registry.access.redhat.com/ubi10/ubi]
       steps:
         - id: greet
           uses: $/greet
           with:
             name: Octocat
         - name: Check the output
           shell: sh
           env:
             GREETING: ${{ steps.greet.outputs.greeting }}
           run: test "${GREETING}" = "Hello, Octocat"
   ```

5. Add a row to [Available actions](#available-actions), with the action name linked to its README.

6. Add `/<action-name>` to the `directories` of the `github-actions` entry in `.github/dependabot.yml`. Dependabot then updates the actions that yours uses.

7. Run `pnpm run format` and `pnpm run check`, then open a pull request.

## Development

Prerequisites:

- Node.js 22.12 or later
- [pnpm](https://pnpm.io/installation) 10 or later, which switches to the version pinned in `package.json`
- Python 3.12 or later, for the Git and Claude Code hooks
- [pipx](https://pipx.pypa.io/), to install yamllint and ShellCheck
- [yamllint](https://yamllint.readthedocs.io/en/stable/quickstart.html) and [ShellCheck](https://www.shellcheck.net/), on your `PATH`

Install the tools and the Git hooks:

```sh
pipx install yamllint shellcheck-py
pnpm install
```

| Command                 | Purpose                                                                       |
| ----------------------- | ----------------------------------------------------------------------------- |
| `pnpm run format`       | Format Markdown, YAML, and JSON files with Prettier                           |
| `pnpm run format:check` | Report files that are not formatted                                           |
| `pnpm run lint`         | Run every linter and the action check                                         |
| `pnpm run lint:md`      | Lint Markdown files with markdownlint-cli2                                    |
| `pnpm run lint:yaml`    | Lint YAML files with yamllint, where a warning is an error                    |
| `pnpm run lint:actions` | Check every action against the project rules, with ShellCheck for its scripts |
| `pnpm run check`        | Run the format check, the linters, and the action check                       |

The [Lint workflow](.github/workflows/lint.yml) runs the same checks on every pull request and on every push to `main`.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the branch, commit, and pull request rules. Everyone who takes part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Support

Ask a question or report a bug in [GitHub Issues](https://github.com/patrickquijano/actions/issues). Report a security problem with the [private report form](https://github.com/patrickquijano/actions/security/advisories/new).

## License

[MIT](LICENSE.md) © Patrick Quijano
