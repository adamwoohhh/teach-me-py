# Repository Guidelines

## Project Structure & Module Organization

This repository is a Python learning workspace. Root files define teaching state:

- `MISSION.md`, `RESOURCES.md`, `NOTES.md`: course intent, trusted resources, and teaching notes.
- `lessons/`: self-contained HTML lessons named `NNNN-slug.html`.
- `reference/`: printable HTML references and roadmaps.
- `assets/`: shared lesson assets, currently `assets/course.css`.
- `learning-records/`: concise progress records named `NNNN-slug.md`.
- `homework/`: lesson deliverables. Each lesson uses `NNNN-slug/`; later lessons contain Python packages, data, and tests.

## Build, Test, and Development Commands

Use Python 3 from the repository root unless a lesson README says otherwise.

```bash
python3 -m html.parser lessons/0012-python-final-weekly-report.html
```
Validates lesson/reference HTML syntax.

```bash
python3 homework/0007-python-csv-rank-table/rank_table.py homework/0007-python-csv-rank-table/scores.csv --top 3
```
Runs a single-file homework script.

```bash
cd homework/0012-python-final-weekly-report
python3 -m weekly_report data/ report.md
python3 -m pytest
```
Runs a package-style project and its tests.

## Coding Style & Naming Conventions

Use 4-space indentation and PEP 8-style spacing. Keep functions small and named by responsibility, for example `load_rows`, `summarize_expenses`, `build_report`. Lesson, reference, homework, and learning-record files should keep the numeric prefix pattern: `0013-python-cli-error-handling.html`, `0013-python-cli-error-handling/`, `0013-cli-error-handling.md`.

Prefer standard-library modules for course work unless the lesson explicitly introduces a tool such as `pytest`.

## Testing Guidelines

Use `pytest` for project lessons. Place tests under `tests/`, name files `test_*.py`, and name test functions `test_*`. Use `tmp_path` for temporary files instead of writing fixtures into the repository. Tests should call core module functions directly and cover success paths, edge cases, and no-result/error behavior.

## Commit & Pull Request Guidelines

This repository currently has no git commits, so no project-specific commit convention exists yet. Use clear imperative messages, for example `Add Lesson 13 error handling`. Pull requests should describe the lesson or homework change, list verification commands run, and mention any generated files such as `report.md`.

## Agent-Specific Instructions

Preserve teaching state. Do not delete existing lessons, references, homework, or learning records unless explicitly asked. When adding a lesson, update the roadmap, create any needed reference or homework directory, and validate HTML with `python3 -m html.parser`.
