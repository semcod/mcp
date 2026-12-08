# Ticket 037: Track pyproject.toml version in goal.yaml

- **ID**: ticket-037
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-08

## Goal and scope

Replace the stale virtualenv path in `goal.yaml` `versioning.files` with `pyproject.toml:version` alongside `VERSION` to satisfy `wellmanifest/python` `PYTHON-GOAL-002`. Linked GitHub issue: `semcod/mcp#69`.

## Acceptance criteria

- [x] AC-01: `goal.yaml` passes `wellman.python_pack_checker.check_python_pack` with zero findings.
- [x] AC-02: `./project/governance-check.sh` passes cleanly (`GOV-PASS`).

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

<!-- ticket-radar:start -->
## Ticket Radar

Initial planned-scope estimate; advisory only, not execution or merge approval.

| Measure | Initial assessment |
| --- | --- |
| Impact score | 44/100 |
| Complexity | M |
| Estimated effort | 48 min |
| Planning budget | 30 min |
| Split recommended | yes |

Diagnostics: RADAR-ACCEPTANCE-MISSING, RADAR-BUDGET-EXCEEDED.
<!-- ticket-radar:end -->
