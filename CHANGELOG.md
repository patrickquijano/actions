# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Format YAML files with yamlfmt instead of Prettier. `pnpm run format` and `pnpm run check` now need yamlfmt.

## [0.1.0] - 2026-12-31

### Added

- Add guides to add a composite action, set up the repository, and release a version.
- Add the `build-composite-action` skill for Claude Code, which creates or updates a composite action with its README and test workflow.
- Add `pnpm run check`, which checks the format, runs every linter, and checks each action against the project rules.
- Add formatter and linter settings with no line length limit, no wrapped prose, and no YAML braces except empty ones.
- Add Git hooks that check each commit message and report a missing signature.
- Add contribution guidelines, a code of conduct, and the MIT license.

### Security

- Override KaTeX, a dependency of the Markdown linter, with a version that fixes [GHSA-238p-pmpm-9mq7](https://github.com/advisories/GHSA-238p-pmpm-9mq7).

[unreleased]: https://github.com/patrickquijano/actions/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/patrickquijano/actions/releases/tag/v0.1.0
