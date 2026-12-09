# Timeline input and review rules

Supply one UTF-8 JSON object with `project`, `window` and `milestones`. The top-level object, display window and each record take exactly the documented fields.

| Field | Format |
| --- | --- |
| `project` | One printable project title. |
| `window` | An object with `start` and `end`, both inclusive Gregorian dates. The end must be later than the start. |
| `milestones` | A list of records with `id`, `label`, `date`, `source`, `status` and `depends_on`. |
| `id` | Unique milestone ID of 1–48 ASCII letters, digits, hyphens or underscores, starting with a letter or digit. |
| `label` | One printable milestone label. |
| `date` | A real calendar day in `YYYY-MM-DD` form, or null when the date is unrecorded. |
| `source` | A one-line locator for the recorded date, such as a plan item, or null if unrecorded. |
| `status` | Explicitly supplied `planned`, `complete` or `at risk`. Presence of a date conveys no completion evidence. |
| `depends_on` | List of exact predecessor milestone IDs, or an empty list. |

Each dependency requires an earlier sourced predecessor date. A later date flags reversed order. A same-day pair needs review because a calendar day does not establish order within that day. Unresolved dependency records hold their successors, including successors that wait on cycles. Other branches can still be usable. The window filters the plot separately. An otherwise sound predecessor outside the display window can establish order for an in-window successor.

Duplicate milestone IDs are invalid. Repeated, missing or cyclical dependency references appear in the review. The brief sorts plottable milestones by date and then ID. It keeps missing dates, sources and conflicting dependencies in the held table with the supplied values and reasons. A source locator is supplied evidence for review and the scripts do not fetch or verify the source.

Read [Microsoft’s PowerPoint timeline guide](https://support.microsoft.com/en-us/powerpoint/create-a-timeline-in-powerpoint) for presenting target dates, and [Atlassian’s dependency mapping guide](https://www.atlassian.com/team-playbook/plays/dependency-mapping) for reviewing project dependencies.
