# actions

`README.md` owns the action list, usage, versioning, layout, steps to add an action, prerequisites, and commands. Read it before you change the repository.

## README.md

- Update `README.md` in the same pull request as every change to the repository. Skip the edit only when every statement in `README.md` stays true and complete, and say so in the pull request.
- Package script, tool, minimum version, path, or release practice changed → update the section that names it.
- Input, output, or permission changed → update the README in the action's own directory.
- Never copy `README.md` content into this file or `.claude/rules/`. Refer to the section by name. When they disagree, check the repository files, then fix the wrong side in the same change.

## Architecture

- Each action is self-contained. `.claude/rules/composite-actions.md` states how one action calls another.
- Prettier owns the layout of Markdown, YAML, and JSON. markdownlint-cli2 and yamllint check only what Prettier does not decide, so a new lint rule must accept Prettier output.
- `.editorconfig` feeds Prettier its indent width. Change both tools' settings together.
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
- [ ] `README.md` matches the repository.

## Maintenance

- Update this file and `.claude/rules/` in the same change that alters a convention they state.
- Record a recurring or blocking resolved issue in Claude auto memory (`feedback` memory plus `MEMORY.md` pointer), never in this file.
