# Contributing

Thank you for helping. This guide covers how to submit a change. The [README](README.md) links to the [setup and commands](docs/development.md) and [how to add an action](docs/add-composite-action.md).

## Branches and commits

Follow the [commit and branch rules](.claude/rules/commits.md). The `commit-msg` hook checks the message format, type, and length. The `post-commit` hook reports a missing or unverified signature and does not block the commit.

## Pull requests

1. Follow the [README rule](CLAUDE.md#readmemd).
2. Add an entry to [CHANGELOG.md](CHANGELOG.md) for a change that users can notice, as the [changelog rule](CLAUDE.md#changelogmd) says.
3. Run `pnpm run check` and fix every problem.
4. Open the pull request against `main`. Explain what changed and why. The Lint workflow must pass.
5. Say when a change breaks existing users of an action, such as a renamed or removed input.

## Reporting issues

- Bugs and questions: open a [GitHub issue](https://github.com/patrickquijano/actions/issues).
- Security problems: use the [private report form](https://github.com/patrickquijano/actions/security/advisories/new). Do not open a public issue.

## Code of conduct

Follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

This project uses the [MIT License](LICENSE.md).
