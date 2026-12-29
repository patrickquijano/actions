# Contributing

Thank you for helping. This guide covers how to submit a change. The [README](README.md) covers the [setup and commands](README.md#development) and [how to add an action](README.md#add-a-composite-action).

## Branches and commits

Follow the [commit and branch rules](.claude/rules/commits.md). The `commit-msg` hook checks the message format, type, and length. The `post-commit` hook reports a missing or unverified signature and does not block the commit.

## Pull requests

1. Follow the [README rule](CLAUDE.md#readmemd).
2. Run the check in [Development](README.md#development) and fix every problem.
3. Open the pull request against `main`. Explain what changed and why. The Lint workflow must pass.
4. Say when a change breaks existing users of an action, such as a renamed or removed input.

## Reporting issues

- Bugs and questions: open a [GitHub issue](https://github.com/patrickquijano/actions/issues).
- Security problems: use the [private report form](https://github.com/patrickquijano/actions/security/advisories/new). Do not open a public issue.

## Code of conduct

Follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## License

This project uses the [MIT License](LICENSE.md).
