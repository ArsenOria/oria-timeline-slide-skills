---
name: timeline-slide-brief
description: Build a sourced timeline slide brief from supplied project milestone JSON, with chronological dated markers and a separate review table for held records.
---

# Timeline slide brief

Use this skill when the user wants a brief for a milestone timeline slide from the [timeline format](references/timeline.md).

1. Ask for the local JSON path if it is missing.
2. Run the bundled `scripts/build_brief.py` with that file as its single argument. In Claude Code, use one direct `python3 -B` Bash invocation with the installed skill script path. Read the bundled reference if you need the format.
3. Return stdout verbatim when requested. Keep the date axis, exact source locators and held records visible. The output is a Markdown handoff for a slide design.
