# 0002 — Stable, prefixed finding codes

**Status:** accepted
**Date:** 2026-12-04

## Context
Validation tools emit findings consumed by people, CI and other tools.

## Decision
Each project uses a short prefix (`SG`, `CAC`, `AIG`) and three-digit codes
grouped by hundreds (1xx integrity, 2xx completeness, 3xx and above domain
checks). Codes are documented and never reused.

## Consequences
- Users can suppress or gate on specific codes reliably.
- Adding checks requires a docs update and a changelog line.
