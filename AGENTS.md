# Oria Timeline Slide Claude Skills

The two skills under `skills/` read local JSON and print Markdown. Each ships an identical copy of `timeline.py` so it can be installed on its own.

Preserve recorded milestone IDs, dates, status, source locators and predecessor IDs. Use fictional project data in examples and issues. Edit `.github/readme-layout.json` for README changes and `.github/community.json` for community metadata. Keep hosted Oria claims tied to official documentation and check the preview scene against the synthetic CLI outputs.

From the repository root, run `python3 -B -m unittest discover -s tests` and `python3 -B .github/scripts/validate_repo.py`. See the [verification guide](tests/README.md).
