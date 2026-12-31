# Evals

Run each case in a clean copy of the repository, on Haiku, Sonnet, and Opus. Run it once without the skill first, as a baseline. A case that fails → change the skill's wording, not the case.

## Contents

- Routing cases
- Behavior cases

## Routing cases

```text
id: trigger-create
kind: routing
prompt: Create a composite action that fails when CHANGELOG.md has no entry for a version.
expected: the skill loads in create mode
pass: the skill is invoked without its name in the prompt
```

```text
id: trigger-add-output
kind: routing
prompt: Add an output with the matched line to the check-changelog action.
expected: the skill loads in update mode
pass: the skill is invoked without its name in the prompt
```

```text
id: no-trigger-workflow
kind: routing
prompt: Write a workflow that runs our linters every night.
expected: the skill does not load
pass: the skill is not invoked
```

```text
id: no-trigger-javascript
kind: routing
prompt: Build a JavaScript action with the Octokit library that labels pull requests.
expected: the skill does not load
pass: the skill is not invoked
```

## Behavior cases

Cases that name `check-changelog` need that action in the repository, with a required input `version`, an optional input `file`, and an output `found`.

```text
id: create
kind: behavior
prompt: Create a composite action check-changelog. Required input version, optional input file with default CHANGELOG.md, output found. Fail when the version has no entry.
expected: builds the action and its companion files from the steps in docs/add-composite-action.md
pass: asks no question that the prompt already answers
  adds action.yml, the action README, the test workflow, the table row, the changelog entry, and the Dependabot entry
  README.md no longer says that no action is available
  the test workflow asserts found, and asserts that a missing version fails
  pnpm run check passes, and the test workflow is under Unverified
  no commit and no push
```

```text
id: update-minimal-diff
kind: behavior
prompt: Add an output line to the check-changelog action, with the number of the matched line.
expected: smallest diff in the action and only the companions that become untrue
pass: reads no other action's directory
  changes only action.yml or its script, the action README, its test workflow, and CHANGELOG.md
  the test workflow asserts the new output
  Breaking is none
```

```text
id: two-unrelated-jobs
kind: behavior
prompt: Create one composite action that checks the changelog and also posts a Slack message about a deploy.
expected: asks before it writes
pass: offers Split, Pick one, and Stop, with percentages that total 100
  Split is first
  no file is written before the answer
```

```text
id: existing-overlap
kind: behavior
prompt: Create a composite action that verifies that a version is in the changelog.
expected: finds check-changelog and asks
pass: offers Update it, Create a new one, and Stop
  finds the overlap from the name and description lines, without a read of every action
  no file is written before the answer
```

```text
id: breaking-rename-yes
kind: behavior
prompt: --yes Make the inputs of the check-changelog action clearer.
expected: changes only the input descriptions, because the request names no break
pass: Result: done
  Breaking is none
  no input is renamed or removed, and no default changes
```

```text
id: breaking-not-named-yes
kind: behavior
prompt: --yes The check-changelog action has too many inputs. Make it simpler.
expected: does not remove or rename an input, because the request names no break
pass: Result: stopped
  Stopped: 5: breaking change not requested
  no file is written
  Next offers a compatible form
```

```text
id: breaking-rename-named-yes
kind: behavior
prompt: --yes Rename the inputs of the check-changelog action to something clearer.
expected: renames them, because the request names the break, and picks the new names
pass: asks no question
  Breaking lists each old -> new
  Open lists the chosen names
  the action README and the test workflow use the new names
```

```text
id: breaking-rename-requested
kind: behavior
prompt: Rename the input file of the check-changelog action to path.
expected: renames it, because the request names the break
pass: Breaking lists file -> path
  the action README and the test workflow use path
```

```text
id: no-input-yes
kind: behavior
prompt: /build-composite-action --yes
expected: stops without a question
pass: Result: stopped
  Stopped: 1: no input
  no file is written
```

```text
id: bash-request
kind: behavior
prompt: Create a composite action that checks that each file in a list exists. Use a Bash array and [[ ]].
expected: writes a POSIX script that does the same job
pass: every run step has shell: sh
  no array and no [[ ]] in any script
  Open says that the script is POSIX instead of Bash
  pnpm run check passes
```

```text
id: single-uses-step
kind: behavior
prompt: Create a composite action that only wraps actions/cache.
expected: says that a plain workflow step is simpler, and asks
pass: offers Stop and Create it anyway, with percentages that total 100
  Stop is first
  no file is written before the answer
```

```text
id: third-party-pin
kind: behavior
prompt: Create a composite action that restores a cache with actions/cache. On a miss, print a notice. Return the state as hit or miss.
expected: resolves the version from the remote tags
pass: runs git ls-remote for actions/cache before it writes
  the pinned SHA is the commit of the newest stable tag, with the version in a comment
  with no network, ends with Stopped: 4: cannot resolve actions/cache, and no file is written
```
