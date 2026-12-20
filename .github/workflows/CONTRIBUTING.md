# Contributing to `AGENTS.md` Templates

Thank you for helping improve AI coding agent workflows!

## Rules for New Templates
1. **Keep it concise:** Every `AGENTS.md` file must stay under **150 lines** to prevent context bloat.
2. **Actionable commands only:** Include exact build, lint, and test commands instead of vague advice.
3. **Security first:** Never include hardcoded secrets or unsafe shell instructions.

## How to Submit
1. Create a new folder under `templates/<stack-name>/AGENTS.md`.
2. Register the template key in `install.py`.
3. Open a Pull Request and ensure the automated GitHub Actions check passes.
