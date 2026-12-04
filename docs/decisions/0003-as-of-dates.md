# 0003 — Every time-dependent calculation takes an as-of date

**Status:** accepted
**Date:** 2026-12-04

## Context
Deadlines, review cadences and evidence freshness depend on "today", which
makes tests flaky and historical reports impossible.

## Decision
Functions and CLIs accept `as_of`/`--as-of`, defaulting to today only at the
outermost layer.

## Consequences
Deterministic tests; reports can be regenerated for any past date.
