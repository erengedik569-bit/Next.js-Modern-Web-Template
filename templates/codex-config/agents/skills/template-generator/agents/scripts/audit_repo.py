import subprocess
import sys
import tomllib
from pathlib import Path

MAX_LINES = 150
REQUIRED_KEYS = ["python", "nextjs", "security", "tdd", "override", "config"]
DEPRECATED_SETTINGS = ['approval_policy = "untrusted"']

def check_markdown_limits() -> None:
    md_files = list(Path("templates").rglob("*.md")) + list(Path(".agents").rglob("SKILL.md"))
    assert md_files, "No template or skill markdown files found!"
    for path in md_files:
        lines = path.read_text(encoding="utf-8").splitlines()
        assert len(lines) <= MAX_LINES, f"[FAIL] {path} exceeds {MAX_LINES} lines ({len(lines)})"
        assert any(line.startswith("# ") for line in lines), f"[FAIL] {path} missing H1 title"
        print(f"[PASS] {path} ({len(lines)} lines)")

def check_toml_configs() -> None:
    for path in Path("templates").rglob("*.toml"):
        raw_text = path.read_text(encoding="utf-8")
        for bad in DEPRECATED_SETTINGS:
            assert bad not in raw_text, f"[FAIL] {path} contains deprecated Codex setting: {bad}"
        data = tomllib.loads(raw_text)
        assert "sandbox_mode" in data, f"[FAIL] {path} missing sandbox_mode"
        assert data.get("approval_policy") in ("on-request", "never", "on-failure"), f"[FAIL] Invalid approval_policy in {path}"
        print(f"[PASS] Valid modern Codex TOML config: {path}")

def check_cli_installer() -> None:
    tmp_dir = Path("/tmp/codex_test_env")
    tmp_dir.mkdir(parents=True, exist_ok=True)
    for key in REQUIRED_KEYS:
        res = subprocess.run(
            [sys.executable, str(Path("install.py").resolve()), key, "--sync"],
            cwd=tmp_dir,
            capture_output=True,
            text=True,
        )
        assert res.returncode == 0, f"[FAIL] install.py failed for '{key}': {res.stderr}"
        print(f"[PASS] CLI installed '{key}' cleanly")

if __name__ == "__main__":
    check_markdown_limits()
    check_toml_configs()
    check_cli_installer()
    print("\nALL REPOSITORY AUDITS PASSED SUCCESSFULLY!")
