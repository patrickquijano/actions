# Principles

- Workflow: state assumptions, and ask when the request is unclear. Name a simpler way when one exists.
- Simplicity: build the simplest action that meets the need. Add no input that nobody asked for. Extract a shared action on the third repeat of the same steps.
- Structure: one job per action. Split an action when its description needs the word "and" for unrelated work.
- Behavior: fail fast on a bad input. Make a step safe to run twice. Keep the inputs and outputs of released actions compatible.
- Security: use the fewest permissions, and prefer a preinstalled tool over a new third-party action.
- Validation: treat inputs and event data, such as branch names and pull request titles, as untrusted.
- Errors and observability: never hide a failure with `|| true` or `continue-on-error` without a comment that says why. Group long logs with `::group::`.
- Testing: test the outputs and effects of an action, not its internal steps. Reproduce a bug in its test workflow before the fix.
- Maintainability: write comments only for the reason behind the code.
- Cleanup: tidy only the lines the change already edits. Record larger cleanups in GitHub Issues.
- Patterns: add a pattern only for a problem the code shows now. Name the problem in the pull request or a code comment.
- Avoid: overengineering, hidden dependencies on earlier workflow steps, and unnecessary dependencies.
- Verify: review the diff against this file, then complete the Definition of done in `CLAUDE.md`.
