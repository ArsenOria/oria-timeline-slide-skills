"""Read milestone records and check their stated dates and dependencies."""

import argparse
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from datetime import date
import html
import json
from pathlib import Path
import re
from typing import Optional, Tuple


CODES = ("planned", "complete", "at risk")
IDENTIFIER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,47}")
ISO_DAY = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
MARKDOWN = re.compile(r"([\\`*_{}\[\]()!#+.\-|~])")


@dataclass(frozen=True)
class Milestone:
    id: str
    label: str
    date: Optional[date]
    source: Optional[str]
    status: str
    depends_on: Tuple[str, ...]


@dataclass(frozen=True)
class Timeline:
    project: str
    start: date
    end: date
    milestones: Tuple[Milestone, ...]


@dataclass(frozen=True)
class Review:
    milestone: Milestone
    issues: Tuple[str, ...]


def record(value, label, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError(f"{label} must have these fields: {', '.join(keys)}")
    return value


def items(value, label):
    if not isinstance(value, list):
        raise ValueError(f"{label} must be an array")
    return value


def identifier(value, label):
    if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
        raise ValueError(f"{label} must use 1–48 ASCII letters, digits, hyphens or underscores")
    return value


def line(value, label):
    if not isinstance(value, str) or not value.isprintable() or not value.strip():
        raise ValueError(f"{label} must be nonempty, printable, single-line text")
    return value.strip()


def day(value, label):
    if not isinstance(value, str) or not ISO_DAY.fullmatch(value):
        raise ValueError(f"{label} must use YYYY-MM-DD")
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise ValueError(f"{label} must be a valid calendar date") from None


def read_milestone(value, label):
    row = record(value, label, ("id", "label", "date", "source", "status", "depends_on"))
    status = row["status"]
    if not isinstance(status, str) or status not in CODES:
        raise ValueError(f"{label} status must be planned, complete or at risk")
    when = day(row["date"], f"{label} date") if row["date"] is not None else None
    source = line(row["source"], f"{label} source") if row["source"] is not None else None
    dependencies = tuple(identifier(key, f"{label} dependency")
                         for key in items(row["depends_on"], f"{label} depends_on"))
    return Milestone(identifier(row["id"], f"{label} id"), line(row["label"], f"{label} label"),
                     when, source, status, dependencies)


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("input contains a duplicate JSON key")
        result[key] = value
    return result


def nonstandard_constant(_):
    raise ValueError("input contains a nonfinite JSON number")


def read_json(path):
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        raise ValueError("input must be a readable UTF-8 file") from None
    try:
        return json.loads(raw, object_pairs_hook=unique_pairs, parse_constant=nonstandard_constant)
    except json.JSONDecodeError as error:
        raise ValueError(f"invalid JSON at line {error.lineno}, column {error.colno}") from None
    except RecursionError:
        raise ValueError("input JSON is nested too deeply") from None


def load(path):
    row = record(read_json(path), "timeline", ("project", "window", "milestones"))
    window = record(row["window"], "window", ("start", "end"))
    start = day(window["start"], "window start")
    end = day(window["end"], "window end")
    if end <= start:
        raise ValueError("window end must be later than window start")
    milestones = tuple(read_milestone(item, f"milestone {index}")
                       for index, item in enumerate(items(row["milestones"], "milestones"), 1))
    if len({milestone.id for milestone in milestones}) != len(milestones):
        raise ValueError("milestone IDs must be unique")
    return Timeline(line(row["project"], "project"), start, end, milestones)


def key_ref(key):
    return f"`{key}`"


def dependency_issues(milestone, by_id):
    issues = []
    for key, count in Counter(milestone.depends_on).items():
        name = key_ref(key)
        if count > 1:
            issues.append(f"Repeated dependency {name}")
        predecessor = by_id.get(key)
        if predecessor is None:
            issues.append(f"Unknown dependency {name}")
        elif key == milestone.id:
            issues.append(f"Self-dependency {name}")
        elif predecessor.date is None or predecessor.source is None:
            issues.append(f"Dependency {name} has no sourced date")
        elif milestone.date is not None:
            if predecessor.date > milestone.date:
                issues.append(f"Dependency {name} has a later date")
            elif predecessor.date == milestone.date:
                issues.append(f"Same-day order with {name} needs confirmation")
    return issues


def review(timeline):
    by_id = {milestone.id: milestone for milestone in timeline.milestones}
    reasons = defaultdict(list)
    predecessors = {}
    successors = defaultdict(list)
    for milestone in timeline.milestones:
        key = milestone.id
        if milestone.date is None:
            reasons[key].append("Date unrecorded")
        if milestone.source is None:
            reasons[key].append("Date source unrecorded")
        reasons[key].extend(dependency_issues(milestone, by_id))
        predecessors[key] = tuple(dict.fromkeys(dependency for dependency in milestone.depends_on
                                               if dependency in by_id))
        for dependency in predecessors[key]:
            successors[dependency].append(key)

    # Traverse known edges in order. Nodes left over can be part of a cycle
    # or depend on one, so report the unresolved chain without guessing membership.
    outstanding = {key: len(dependencies) for key, dependencies in predecessors.items()}
    ready = deque(key for key, count in outstanding.items() if not count)
    while ready:
        key = ready.popleft()
        for successor in successors[key]:
            outstanding[successor] -= 1
            if not outstanding[successor]:
                if not reasons[successor]:
                    reasons[successor].extend(f"Dependency {key_ref(dependency)} needs review"
                                              for dependency in predecessors[successor] if reasons[dependency])
                ready.append(successor)
    for key, count in outstanding.items():
        if count:
            reasons[key].append("Dependency chain is part of or waits on a cycle")

    # The display window only affects plotting. A dated predecessor outside it
    # still supports ordering for a milestone inside it.
    for milestone in timeline.milestones:
        if milestone.date is not None and not timeline.start <= milestone.date <= timeline.end:
            reasons[milestone.id].append("Outside the display window")
    return tuple(Review(milestone, tuple(reasons[milestone.id])) for milestone in timeline.milestones)


def literal(value):
    return MARKDOWN.sub(r"\\\1", html.escape(value, quote=False))


def details(milestone):
    when = milestone.date.isoformat() if milestone.date is not None else "Unrecorded"
    source = literal(milestone.source) if milestone.source is not None else "Unrecorded"
    predecessors = ", ".join(map(key_ref, milestone.depends_on)) or "None recorded"
    return key_ref(milestone.id), literal(milestone.label), when, milestone.status, source, predecessors


def table(headers, rows):
    return ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |",
            *("| " + " | ".join(row) + " |" for row in rows)]


def command(description, render):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("input", help="Path to the supplied project timeline JSON")
    args = parser.parse_args()
    try:
        output = render(load(args.input))
    except ValueError as error:
        parser.exit(2, f"Error: {error}\n")
    print(output)
