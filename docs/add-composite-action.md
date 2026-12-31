# Add a composite action

This guide lists the steps to add an action by hand or with Claude Code. Back to the [README](../README.md).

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
         run: |-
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
           container:
             - ''
             - alpine:3
             - fedora:latest
             - registry.access.redhat.com/ubi10/ubi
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

5. Add a row to [Available actions](../README.md#available-actions), with the action name linked to its README.

6. Add `/<action-name>` to the `directories` of the `github-actions` entry in `.github/dependabot.yml`. Dependabot then updates the actions that yours uses.

7. Add an entry under `Unreleased` in [CHANGELOG.md](../CHANGELOG.md).

8. Run `pnpm run format` and `pnpm run check`, then open a pull request. The [development guide](development.md) lists the tools that these commands need.
