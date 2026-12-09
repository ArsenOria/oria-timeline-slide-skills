# Timeline slide brief: East Landing trial

**Slide window:** 2027-01-02 through 2027-01-20 (inclusive)
**Scope:** 2 ready to plot · 10 held

## Plot on the date axis

| ID | Label | Recorded date | Recorded status | Date source | Depends on |
| --- | --- | --- | --- | --- | --- |
| `SITE` | Visit site | 2027-01-03 | planned | Visit plan 3 | `PRE` |
| `END` | Review trial | 2027-01-20 | at risk | Trial plan 14 | `SITE` |

Use calendar-day spacing within the stated window. Keep separate markers for distinct milestones on the same date.

## Review before plotting

| ID | Label | Recorded date | Recorded status | Date source | Depends on | Review |
| --- | --- | --- | --- | --- | --- | --- |
| `PRE` | Approve scope | 2027-01-01 | complete | Scope note 2 | None recorded | Outside the display window |
| `SIGN` | Sign notice | 2027-01-03 | planned | Notice 4 | `SITE` | Same-day order with `SITE` needs confirmation |
| `POST` | Post notice | 2027-01-04 | planned | Notice 5 | `SIGN` | Dependency `SIGN` needs review |
| `REVERSE` | Close site | 2027-01-02 | planned | Visit plan 5 | `SITE` | Dependency `SITE` has a later date |
| `DATE` | Send map | 2027-01-05 | planned | Unrecorded | None recorded | Date source unrecorded |
| `WAIT` | Review map | 2027-01-07 | planned | Map notes 3 | `DATE` | Dependency `DATE` has no sourced date |
| `REF` | Prepare report | 2027-01-08 | planned | Report plan 2 | `MISSING`, `MISSING` | Repeated dependency `MISSING` · Unknown dependency `MISSING` |
| `LOOP-A` | Walk route | 2027-01-10 | planned | Route plan 2 | `LOOP-B` | Dependency `LOOP-B` has a later date · Dependency chain is part of or waits on a cycle |
| `LOOP-B` | Check route | 2027-01-12 | planned | Route plan 3 | `LOOP-A` | Dependency chain is part of or waits on a cycle |
| `AFTER` | Mark route | 2027-01-14 | planned | Route plan 4 | `LOOP-B` | Dependency chain is part of or waits on a cycle |

Preserve the supplied dates, source labels and statuses in the design.
