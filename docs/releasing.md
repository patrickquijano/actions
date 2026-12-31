# Releasing

This guide is for maintainers. It covers how to release a new version. Back to the [README](../README.md).

The [changelog rule](../CLAUDE.md#changelogmd) states what a tag needs. Check it before you start.

1. Choose the version with [Semantic Versioning](https://semver.org/). [CHANGELOG.md](../CHANGELOG.md) shows the last version.

2. In a pull request, move the entries of `Unreleased` in `CHANGELOG.md` to a new section, `## [X.Y.Z] - YYYY-MM-DD`. Leave `Unreleased` empty above it, and update the links at the end of the file.

3. Merge the pull request, then create a signed tag on that commit of `main` and push it. This example releases `v0.1.0`:

   ```sh
   git switch main
   git pull
   git tag --sign v0.1.0 --message "v0.1.0"
   git push origin v0.1.0
   ```

4. From `v1.0.0`, also move the major version tag to the new release. This example moves `v1` to `v1.2.3`:

   ```sh
   git tag --sign --force v1 'v1.2.3^{}' --message "v1"
   git push --force origin v1
   ```
