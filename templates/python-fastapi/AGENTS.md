# 🤖 Production-Ready `AGENTS.md` Templates for OpenAI Codex

A curated collection of battle-tested `AGENTS.md` configuration templates and a zero-dependency CLI installer designed for **OpenAI Codex**, **Claude Code**, **Cursor**, and **GitHub Copilot**.

## 🚀 Why Use These Templates?
AI coding agents perform best with concise, boundary-driven rules (under 150 lines) rather than long generic prompts. These templates prevent agents from breaking existing code, leaking secrets, or installing unwanted dependencies.

## 📂 Available Templates
* **`templates/python-fastapi/AGENTS.md`** — Enforces strict type hints, Pydantic validation, ORM-only queries, and `pytest` verification.
* **`templates/nextjs-saas/AGENTS.md`** — Enforces App Router, Server Components, strict TypeScript, and `pnpm` workflows.
* **`templates/security-audit/AGENTS.md`** — Turns your coding agent into a security auditor scanning for injections, auth flaws, and exposed secrets.
* **`templates/tdd-bugfix/AGENTS.md`** — Forces a strict Test-Driven Development loop (reproduce bug with failing test first, then fix).

## ⚡ Quick Install
Clone this repository and inject any template directly into your project root:

```bash
python install.py python   # For Python / FastAPI projects
python install.py nextjs   # For Next.js / TypeScript projects
python install.py security # For Security Audits
```

### Universal Compatibility (Cursor & Claude Code)
To share the same rules across all AI coding tools without duplicating files:
```bash
ln -s AGENTS.md CLAUDE.md && ln -s AGENTS.md .cursorrules
```
