---
paths:
  - '**/*.yml'
  - '**/*.yaml'
---

# YAML

- Write every mapping in block style. Only empty braces (`{}`) are allowed. A `${{ }}` expression is not a mapping.
- Apply the same style to YAML examples in Markdown files, which yamllint does not check.

Verify: `pnpm run lint:yaml`.
