# Verify the timeline skills

Run the following from the repository root on Python 3.9 or newer.

```sh
python3 -B -m unittest discover -s tests
python3 -B .github/scripts/validate_repo.py
```

The four exact cases cover both skills using both fictional timelines. The trigger checks document when each skill should be selected. The live records capture one isolated Claude Code run per skill on the West Quay fixture.

- [Milestone audit live run](timeline-milestone-audit/runs.md)
- [Timeline slide brief live run](timeline-slide-brief/runs.md)
