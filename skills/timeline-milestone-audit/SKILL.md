---
name: timeline-milestone-audit
description: Audit a supplied project timeline JSON for sourced milestone dates, display window boundaries, prerequisite order, cycles, and same-day dependencies.
---

# Timeline milestone audit

Use this skill when the user supplies recorded milestones in the [timeline format](references/timeline.md) and wants a date or dependency audit.

1. Ask for the local JSON path if it is missing.
2. Run the bundled `scripts/audit_milestones.py` with that file as its single argument. In Claude Code, use one direct `python3 -B` Bash invocation with the installed skill script path. Read the bundled reference if you need the format.
3. Return stdout verbatim when requested. Preserve supplied dates, status and source locators. Keep all held records and their reasons visible.
