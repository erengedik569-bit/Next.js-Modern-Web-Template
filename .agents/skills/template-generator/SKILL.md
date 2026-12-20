---
name: agents-md-generator
description: Analyzes a repository's tech stack and generates a concise, under-150-line AGENTS.md file.
---

# AGENTS.md Auto-Generator Skill

## Execution Steps
1. Inspect the repository root for stack indicators (`pyproject.toml`, `requirements.txt`, `package.json`, `Cargo.toml`, `go.mod`).
2. Identify the exact package manager, linter, and test runner commands.
3. Generate a root `AGENTS.md` under 150 lines containing:
   - **Key Commands** (install, lint, typecheck, test)
   - **Architecture & Code Style**
   - **Context Discipline** (capping verbose outputs with `tail -c 4000`)
   - **Three-Tier Boundaries** (`Always`, `Ask First`, `Never`)
4. Never include hardcoded secrets or vague instructions.
