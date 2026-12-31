# actions

Reusable GitHub Actions for CI/CD: linting, testing, security checks, and release automation.

This repository holds several composite actions, one per directory. Use them to add consistent pipeline steps to your workflows without repeating the setup. Every action script is POSIX shell, so that the actions work on Linux systems such as Ubuntu, Alpine, Fedora, and RHEL.

- [Available actions](#available-actions)
- [Usage](#usage)
- [Versioning](#versioning)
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

Reference an action by its directory and a Git ref:

```yaml
---
name: Example

on:
  pull_request:

permissions:
  contents: read

jobs:
  example:
    runs-on: ubuntu-latest
    steps:
      - uses: patrickquijano/actions/<action-name>@<ref>
```

- `<action-name>`: a path from [Available actions](#available-actions).
- `<ref>`: a full commit SHA or a release tag. See [Versioning](#versioning).

The README of each action lists its inputs, outputs, and required permissions, with a full example.

The actions are not in GitHub Marketplace, because a listing [requires a single metadata file at the repository root](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/publish-in-github-marketplace).

## Versioning

Versions follow [Semantic Versioning](https://semver.org/). One tag covers the whole repository, so it releases every action. [CHANGELOG.md](CHANGELOG.md) lists the changes of each version.

| Reference         | Example               | Behavior                                                                                                                                                                                             |
| ----------------- | --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Full commit SHA   | `@<40-character SHA>` | Never changes. This is the safest reference, because [tags can be moved or deleted](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/find-and-customize-actions). |
| Version tag       | `@v1.2.3`             | Names one release.                                                                                                                                                                                   |
| Major version tag | `@v1`                 | Moves to the newest release of that major version. Available from `v1.0.0`.                                                                                                                          |

Before `v1.0.0`, a minor version can contain a breaking change. If the [tags page](https://github.com/patrickquijano/actions/tags) is empty, use a commit SHA.

Maintainers follow the [release guide](docs/releasing.md).

## Add a composite action

In Claude Code, run `/build-composite-action <what the action does>`. To add an action by hand, follow the [step-by-step guide](docs/add-composite-action.md), which has an example action and test workflow.

## Development

The [development guide](docs/development.md) lists the prerequisites, commands, linters, and layout. After the setup, run every check:

```sh
pnpm install
pnpm run check
```

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the branch, commit, and pull request rules. Everyone who takes part follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Support

Ask a question or report a bug in [GitHub Issues](https://github.com/patrickquijano/actions/issues). Report a security problem with the [private report form](https://github.com/patrickquijano/actions/security/advisories/new).

## License

[MIT](LICENSE.md) © Patrick Quijano
