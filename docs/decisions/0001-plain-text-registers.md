# 0001 — Keep registers and catalogues as plain-text YAML

**Status:** accepted
**Date:** 2026-12-04

## Context
Our tools manage standards registers, compliance catalogues and AI
inventories. Users include engineers and compliance staff who review changes
but rarely write code. Small organisations need something they can adopt
without running a server.

## Decision
Store all registers as YAML in Git, loaded by small Python libraries with a
CLI. No database or server in the core tools.

## Consequences
- Changes are reviewable in pull requests and auditable through history.
- Concurrency and very large registers are harder; acceptable at our scale.
- A web interface, if added later, must read and write the same files.
