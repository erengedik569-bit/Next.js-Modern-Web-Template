# AGENTS.md - Repository Maintainer Rules

## Project Overview
This repository hosts production-ready `AGENTS.md` templates and a zero-dependency Python CLI installer (`install.py`).

## Validation & Quality Rules
- Every template under `templates/*/AGENTS.md` must remain strictly under **150 lines**.
- Never add external third-party dependencies to `install.py`; use Python standard library only (`shutil`, `sys`, `pathlib`).
- Keep `README.md` table of templates synchronized whenever a new folder is added under `templates/`.
