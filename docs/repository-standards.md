# Repository standards

Every public repository has:

| File | Purpose |
|---|---|
| `README.md` | what it is, why, install, quick start, licence |
| `LICENSE` | Apache 2.0 for code; CC BY 4.0 for prose-only repos |
| `CHANGELOG.md` | human-readable history per release |
| `CONTRIBUTING.md` | how to propose changes; data rules |
| `SECURITY.md` | private disclosure address |
| `.github/workflows/ci.yml` | lint and test on every push and pull request |
| `.gitignore` | at minimum caches, build output and virtual environments |

Recommended layout for Python projects:

```
pyproject.toml
src/<package>/
tests/
examples/        # synthetic only
docs/
```

Default branch is `main`. Branch protection requires CI to pass and one
approving review before merge. Squash-merge keeps history readable.
