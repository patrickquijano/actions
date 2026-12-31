# actions

`README.md` is the entry page. It owns the action list, usage, and versioning, and links to the guides in `docs/`: steps to add an action, development (prerequisites, commands, linters, layout), and releasing. Read `README.md` and the guide for your task before you change the repository.

## README.md

- Always update `README.md`, or the `docs/` guide that it links to, in the same pull request as every change to the repository.
- Keep `README.md` modular: a summary and a link per topic, at most 200 lines. Put details in one `docs/<topic>.md` per topic, and link every guide from `README.md`.
- Package script, tool, minimum version, path, or release practice changed → update the section or guide that names it.
- Input, output, or permission changed → update the README in the action's own directory.
- `README.md` and `docs/` never conflict with this file or `.claude/rules/`. On a conflict the rule wins: fix the document in the same change. The repository files show that the rule is outdated → ask the user.
- Never copy content between `README.md`, `docs/`, this file, and `.claude/rules/`. Refer to the section by name.

## CHANGELOG.md

- Add an entry under `Unreleased` in the same pull request as every change that a user of the repository can notice. Follow [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
- Never create a tag `vX.Y.Z` unless `CHANGELOG.md` on `main` has the section `## [X.Y.Z] - YYYY-MM-DD`. The first version is `0.1.0`. Steps: `docs/releasing.md`.
- Never change the entries of a version that has a tag.

## Architecture

- Each action is self-contained. `.claude/rules/composite-actions.md` states how one action calls another.
- Prettier owns the layout of Markdown, JavaScript, and JSON, yamlfmt owns the layout of YAML, and Ruff owns the layout of Python. The linters check only what the formatter does not decide, so a new lint rule must accept formatter output.
- `.editorconfig` feeds Prettier its indent width and turns off its print width. Change both tools' settings together.
- No linter or formatter limits the line length, and prose is never wrapped: write each paragraph on one line.
- `.husky/` holds the Git hooks. `.claude/hooks/` formats and lints after each edit and again before Claude stops.

## Precedence

- Order: explicit user request > path-scoped rule > this file > unconditional rules > skill defaults.
- Conflict between two instructions of the same rank → ask the user.
- Design trade-offs: correctness > security > clarity > simplicity > maintainability > testability > measured performance.

## Boundaries

- This repository is public. Never commit private email addresses.
- Never disable a lint rule, or add an ignore entry to make a check pass.
- Never reword `LICENSE.md` or the Contributor Covenant text in `CODE_OF_CONDUCT.md`.
- Ask first: push to `main`, force-push, delete a branch or tag, create or move a release tag, and publish a release.

## Changes

- Change only what the task needs. Every changed line traces to the request.
- Mention unrelated dead code, never delete it. Remove only what your own change left unused.
- Commit per `.claude/rules/commits.md`.

## Definition of done

- [ ] `pnpm run check` passes.
- [ ] A changed action has a test workflow that covers the change.
- [ ] `README.md` and `docs/` are updated and match the repository and the rules.
- [ ] `CHANGELOG.md` has an entry for each change that a user can notice.

## Maintenance

- Update this file and `.claude/rules/` in the same change that alters a convention they state.
- Record a recurring or blocking resolved issue in Claude auto memory (`feedback` memory plus `MEMORY.md` pointer), never in this file.
