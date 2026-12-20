# AGENTS.override.md - Incident & Hotfix Mode (Overrides Root AGENTS.md)

## Emergency Constraints
- **Read-Only First:** Do not modify any files until you present a verified root-cause analysis with `file:line` references.
- **Minimal Diff:** Apply the smallest possible patch to resolve the active incident. Zero refactoring allowed.
- **Mandatory Check:** Run targeted unit tests for the affected module before proposing a commit.
