import shutil
import sys
from pathlib import Path

TEMPLATES = {
    "python": "templates/python-fastapi/AGENTS.md",
    "nextjs": "templates/nextjs-saas/AGENTS.md",
    "security": "templates/security-audit/AGENTS.md",
    "tdd": "templates/tdd-bugfix/AGENTS.md",
}

def main():
    if len(sys.argv) < 2 or sys.argv[1] not in TEMPLATES:
        print("Usage: python install.py [python|nextjs|security|tdd] [--sync]")
        sys.exit(1)

    choice = sys.argv[1]
    source = Path(__file__).parent / TEMPLATES[choice]
    destination = Path.cwd() / "AGENTS.md"

    if not source.exists():
        print(f"Error: Template file not found at {source}")
        sys.exit(1)

    shutil.copy(source, destination)
    print(f"Success! Installed '{choice}' rules to AGENTS.md")

    if "--sync" in sys.argv:
        for alias in ("CLAUDE.md", ".cursorrules"):
            shutil.copy(destination, Path.cwd() / alias)
        print("Synced rules to CLAUDE.md and .cursorrules for multi-agent support.")

if __name__ == "__main__":
    main()
