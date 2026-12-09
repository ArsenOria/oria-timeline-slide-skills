<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - Timeline Slide Claude Skills</h1>

<p align="center">Check recorded milestones and prepare a sourced project timeline slide with two open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="A fictional wayfinding project has three plottable dates and one held milestone. The illustrative Oria slide positions the three recorded dates on a date axis."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Audit supplied milestone dates, sources and dependencies | ✅ | ✅ |
| Prepare a dated timeline slide brief with held milestones listed separately | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Check project milestones locally and keep held records visible for review. Give Oria the checked material when you are ready to design a slide from it. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** Record each milestone, date, source and predecessor ID. Check the sequence and use a day-scaled axis for the dated milestones you want to show.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method. [Billing and usage](https://www.oria.one/docs/billing/overview)

**Connected source.** The Claude skills read local JSON and print Markdown. Install the Oria connector or PowerPoint add-in separately to design slides from your reviewed material.

## Overview

A timeline slide puts project milestones in date order. Use this milestone audit to check supplied dates, source locators, the display window and predecessor order before building a review-ready timeline brief. [PowerPoint timeline guide](https://support.microsoft.com/en-us/powerpoint/create-a-timeline-in-powerpoint) · [Project timeline guide](https://www.atlassian.com/work-management/project-management/project-planning/timeline/)

## Quick start

### Audit the West Quay milestone dates and build a timeline slide brief

Run both scripts from the repository root with Python 3.9 or newer.

```sh
python3 -B skills/timeline-milestone-audit/scripts/audit_milestones.py examples/west-quay.json
python3 -B skills/timeline-slide-brief/scripts/build_brief.py examples/west-quay.json
```

The example puts three dates on the axis and keeps one milestone with an unrecorded date in the review table. [West Quay audit](examples/west-quay-audit.md) · [West Quay slide brief](examples/west-quay-brief.md)

### Run the installed audit

After installing the plugin, copy the [West Quay JSON](examples/west-quay.json) into a working folder and open Claude Code there. Run the [audit prompt](tests/timeline-milestone-audit/prompt.md) or the [slide brief prompt](tests/timeline-slide-brief/prompt.md). [Run records](tests/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-timeline-slide@oria-timeline-slide
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-timeline-slide-skills
/plugin install oria-timeline-slide@oria-timeline-slide
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-timeline-slide
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Timeline milestone audit](skills/timeline-milestone-audit/SKILL.md) | Which dates are supported and which dependencies need review? | Markdown audit with every recorded date, status, source and hold reason. |
| [Timeline slide brief](skills/timeline-slide-brief/SKILL.md) | Which sourced milestones can I place on the timeline slide? | Chronological plot table plus a separate review table for the held milestones. |

## What to export

| Task | Report or file |
| --- | --- |
| Check milestone dates | [Milestone audit](examples/west-quay-audit.md) |
| Prepare a date-axis slide | [Timeline slide brief](examples/west-quay-brief.md) |

Choose an inclusive date window. Supply milestone IDs, date locators, recorded statuses and exact predecessor IDs.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Use the [timeline format](skills/timeline-milestone-audit/references/timeline.md). The [West Quay pilot](examples/west-quay.json) shows three plottable milestones. The [East Landing trial](examples/east-landing.json) exercises same-day and reversed prerequisites, missing source evidence and a cycle with an independent branch.

**Oria connector.** Install the official Oria connector in Claude or ChatGPT and give it the reviewed milestone brief. Check the dates, status labels and which items should appear on the date axis before requesting editable PowerPoint export. To redesign an existing slide, open it in a supported desktop PowerPoint build with the Oria add-in. [Workflow by surface](connector/README.md)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Oria setup](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)
2. Provide the reviewed brief and check the date axis, source labels and held milestones in the preview.
3. Export through the connector for an editable PowerPoint file, or insert through the add-in. PowerPoint for the web inserts the selected design as a picture. [Connection FAQ](https://www.oria.one/docs/connect/faq)

## Trust

The bundled scripts read one JSON file locally. The examples and preview use fictional project records. Choose which project material to share with the separately installed connector. [Oria security documentation](https://www.oria.one/docs/security/overview)

See the [security policy](.github/SECURITY.md).

## Limits

The checks use recorded day-level dates and source locators. A person reviews the source records and any same-day ordering. The applied status comes from the input. The brief is Markdown for slide design.

## FAQ

<details>
<summary>What belongs on a project timeline slide?</summary>

Use a visible date window and labeled milestones with recorded dates. Keep date sources with the brief and review uncertain milestones before putting them on the axis. [Microsoft timeline guide](https://support.microsoft.com/en-us/powerpoint/create-a-timeline-in-powerpoint)

</details>

<details>
<summary>How does the audit handle a same-day dependency?</summary>

A predecessor and successor with the same date need review because day-level records cannot establish their order. The brief keeps the affected milestone in the held table.

</details>

<details>
<summary>Can a predecessor fall outside the date axis?</summary>

Yes. An otherwise sound predecessor can support a successor’s ordering even when its own date falls outside the inclusive display window.

</details>

<details>
<summary>What happens to unrecorded dates and dependency conflicts?</summary>

The brief puts them in a separate review table with the supplied values and reason. Dependent milestones are also held if prerequisite issues leave their order unresolved.

</details>

<details>
<summary>How do I make an editable timeline slide in PowerPoint?</summary>

Share the reviewed brief with the official Oria connector for Claude or ChatGPT, review the design and request editable PowerPoint export. The PowerPoint web add-in inserts the selected design as a picture. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a validation or documentation problem.

## Contributing

Include a synthetic timeline, the result you expected and the output you observed. Run the [unit and exact-output tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria RACI Chart Claude Skills](https://github.com/ArsenOria/oria-raci-chart-skills) — Review responsibility assignments and accountability gaps.
- [Oria RAID Log Claude Skills](https://github.com/ArsenOria/oria-raid-log-skills) — Review risks, assumptions, issues and dependencies.
- [Oria Meeting Minutes Claude Skills](https://github.com/ArsenOria/oria-meeting-minutes-skills) — Trace decisions and follow-up actions to labeled notes.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
