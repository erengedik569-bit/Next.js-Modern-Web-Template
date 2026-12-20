import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if ROOT.name == "scripts":
    ROOT = ROOT.parent

MAX_LINES = 150
DEPRECATED_SETTINGS = ['approval_policy = "untrusted"']

def check_markdown_limits() -> None:
    md_files = list(ROOT.rglob("*.md"))
    assert md_files, "Hic Markdown dosyasi bulunamadi!"
    for path in md_files:
        if path.name in ("README.md", "CONTRIBUTING.md", "CHANGELOG.md"):
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        assert len(lines) <= MAX_LINES, f"[FAIL] {path.name} 150 satiri geciyor ({len(lines)} satir)"
        print(f"[PASS] {path.relative_to(ROOT)} ({len(lines)} satir)")

def check_toml_configs() -> None:
    for path in ROOT.rglob("*.toml"):
        raw_text = path.read_text(encoding="utf-8")
        for bad in DEPRECATED_SETTINGS:
            assert bad not in raw_text, f"[FAIL] {path.name} icinde eski ayar var: {bad}"
        data = tomllib.loads(raw_text)
        assert "sandbox_mode" in data, f"[FAIL] {path.name} icinde sandbox_mode eksik"
        print(f"[PASS] Gecerli TOML ayari: {path.relative_to(ROOT)}")

def check_cli_installer() -> None:
    installers = list(ROOT.rglob("install.py"))
    assert installers, "[FAIL] Depoda install.py dosyasi bulunamadi!"
    installer = installers[0]
    res = subprocess.run([sys.executable, "-m", "py_compile", str(installer)], capture_output=True, text=True)
    assert res.returncode == 0, f"[FAIL] install.py sozdizimi hatasi: {res.stderr}"
    print(f"[PASS] install.py hatasiz derlendi: {installer.relative_to(ROOT)}")

if __name__ == "__main__":
    check_markdown_limits()
    check_toml_configs()
    check_cli_installer()
    print("\nTUM DENETIMLER BASARIYLA TAMAMLANDI!")
