# AGENTS.md - OpenAI Codex Repository Standards

## 1. Project Overview & Architecture
This repository provides production-ready `AGENTS.md` templates, `.codex/config.toml` sandbox presets, and a zero-dependency Python CLI installer (`install.py`) for **OpenAI Codex**, **Claude Code**, and **Cursor**.
- `templates/`: Stack-specific agent rule files (`python-fastapi`, `nextjs-saas`, `security-audit`, `tdd-bugfix`, `override`, `codex-config`).
- `.agents/skills/`: Modular Codex Agent Skills (`SKILL.md`).
- `install.py`: Standard-library Python CLI to inject templates into target repositories.

## 2. Build, Lint & Test Commands
- **Validate All Templates:** `python -c "from pathlib import Path; [print(f, len(f.read_text().splitlines())) for f in Path('templates').rglob('AGENTS.md')]"`
- **Test CLI Installer:** `python install.py python --sync`
- **Verify Syntax:** `python -m py_compile install.py`

## 3. Coding Conventions
- Keep `install.py` strictly zero-dependency (use only Python 3.12+ standard library modules: `shutil`, `sys`, `pathlib`).
- Every `AGENTS.md` template under `templates/` must stay concise and strictly under **150 lines** to prevent context window bloat.
- Use clear, imperative instructions and exact shell commands rather than vague prose.

## 4. Context & Token Discipline
- Cap terminal command outputs (`head -c 4000` or `tail -c 4000`) when inspecting logs or test outputs.
- Never read `.git/` internals, lockfiles, or virtual environments into context.

## 5. Security & Safety Boundaries
- **Always:** Run `python -m py_compile install.py` and verify template line counts before finishing a task.
- **Ask First:** Before renaming existing template keys in `install.py` or altering `.github/workflows/validate.yml`.
- **Never:** Hardcode API keys, tokens, secrets, or unsafe shell execution patterns (`eval`, `exec`, `shell=True`).

## 6. Pull Request & Commit Guidelines
- Keep commits atomic and descriptive (e.g., `feat: add rust-axum AGENTS.md template`).
- Whenever a new template is added under `templates/`, update both `install.py` and the `README.md` template table in the same PR.

