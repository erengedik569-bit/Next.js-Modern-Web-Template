# AGENTS.md - Test-Driven Bugfix Workflow

## Execution Loop
1. **Reproduce:** Write a failing unit test that reproduces the reported bug before touching production code.
2. **Isolate:** Identify the root cause using `file:line` references; avoid guessing.
3. **Fix:** Apply the minimal code change required to pass the new test.
4. **Verify:** Run the full test suite (`pytest` or `pnpm test`) and confirm zero regressions.

## Strict Rules
- Never delete or skip existing tests to make the build pass.
- Cap verbose test logs using `tail -c 4000` to focus only on failure tracebacks.
- Keep functions small and single-purpose.
