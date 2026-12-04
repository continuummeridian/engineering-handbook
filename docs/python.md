# Python conventions

- **Versions:** support the three most recent CPython minor releases; CI
  tests all of them.
- **Packaging:** `pyproject.toml` with setuptools; `src/` layout; console
  scripts for CLIs.
- **Dependencies:** as few as possible. PyYAML is our usual only runtime
  dependency. Pin lower bounds, not exact versions, in libraries.
- **Typing:** annotate public functions; use `from __future__ import annotations`.
  Dataclasses for records, `Enum` for closed vocabularies.
- **Lint and format:** ruff (`E,F,I,B,UP,SIM`) and black, line length 110.
- **Errors:** raise a project-specific `…Error(ValueError)` with a message that
  names the file and field at fault. CLIs catch it and exit `2`.
- **Exit codes:** `0` success, `1` the check found problems, `2` usage or
  input error, `3` reserved for "ran but the result does not meet the target".
- **Tests:** pytest; parametrise rule tables; one test per finding code;
  example data exercised end-to-end through the CLI.
- **Dates:** every time-dependent function accepts an `as_of` date so tests
  are deterministic.
