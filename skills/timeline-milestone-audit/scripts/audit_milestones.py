"""Audit each supplied milestone against source, window and sequence checks."""

from timeline import command, details, literal, review, table


def render(timeline):
    entries = review(timeline)
    count = sum(not entry.issues for entry in entries)
    lines = [f"# Timeline milestone audit: {literal(timeline.project)}", "",
             f"Display window: {timeline.start} through {timeline.end} (inclusive)", "",
             f"**{count} ready to plot · {len(entries) - count} held**", ""]
    headers = ("ID", "Milestone", "Recorded date", "Recorded status", "Date source", "Depends on", "Review")
    rows = [details(entry.milestone) + (" · ".join(entry.issues) or "Ready to plot",) for entry in entries]
    lines.extend(table(headers, rows) if rows else ["No milestones supplied."])
    lines.extend(["", "Recorded status is supplied separately from the date. A date alone does not establish completion."])
    return "\n".join(lines)


if __name__ == "__main__":
    command(__doc__, render)
