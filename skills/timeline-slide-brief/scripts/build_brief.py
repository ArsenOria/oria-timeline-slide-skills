"""Prepare a chronological slide brief using only usable sourced milestones."""

from timeline import command, details, literal, review, table


def render(timeline):
    entries = review(timeline)
    usable = sorted((entry.milestone for entry in entries if not entry.issues),
                    key=lambda milestone: (milestone.date, milestone.id))
    held = [entry for entry in entries if entry.issues]
    lines = [f"# Timeline slide brief: {literal(timeline.project)}", "",
             f"**Slide window:** {timeline.start} through {timeline.end} (inclusive)",
             f"**Scope:** {len(usable)} ready to plot · {len(held)} held", "",
             "## Plot on the date axis", ""]
    headers = ("ID", "Label", "Recorded date", "Recorded status", "Date source", "Depends on")
    lines.extend(table(headers, [details(milestone) for milestone in usable]) if usable
                 else ["No sourced milestones pass the plotting checks."])
    lines.extend(["", "Use calendar-day spacing within the stated window. Keep separate markers for distinct milestones on the same date.", "",
                  "## Review before plotting", ""])
    if held:
        lines.extend(table(headers + ("Review",),
                           [details(entry.milestone) + (" · ".join(entry.issues),) for entry in held]))
    else:
        lines.append("No held milestones in the supplied records.")
    lines.extend(["", "Preserve the supplied dates, source labels and statuses in the design."])
    return "\n".join(lines)


if __name__ == "__main__":
    command(__doc__, render)
