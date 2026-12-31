---
paths:
  - '**/*.yml'
  - '**/*.yaml'
---

# YAML

- Write every mapping in block style. Only empty braces (`{}`) are allowed. A `${{ }}` expression is not a mapping.
- End a file whose last value is a block scalar with `|-`, not `|`, because yamlfmt rewrites it ([issue 261](https://github.com/google/yamlfmt/issues/261)).
- Apply the same style to YAML examples in Markdown files, which yamlfmt and yamllint do not check.

Verify: `pnpm run format:check` and `pnpm run lint:yaml`.
