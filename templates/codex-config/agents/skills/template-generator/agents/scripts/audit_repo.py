#!/usr/bin/env python3
"""
OpenAI Codex Resmi Skill & Repository Doğrulama Betiği
(openai/codex quick_validate.py kurallarıyla %100 uyumludur)
"""

from pathlib import Path
import re
import sys

EXCLUDED_DIRS = {".git", "node_modules", ".next", "__pycache__", ".venv", "venv"}
NAME_PATTERN = re.compile(r"^[a-z0-9-]+$")


def get_repo_root() -> Path:
    cwd = Path.cwd().resolve()
    for parent in [cwd, *cwd.parents]:
        if (parent / ".git").exists():
            return parent
    return cwd


def parse_frontmatter(text: str) -> dict[str, str]:
    """SKILL.md başındaki YAML frontmatter bloğunu harici kütüphane olmadan okur."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md '---' ile baslayan YAML frontmatter icermelidir.")

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break

    if end_idx is None:
        raise ValueError("YAML frontmatter kapanis '---' etiketi eksik.")

    data: dict[str, str] = {}
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in stripped:
            continue
        key, val = stripped.split(":", 1)
        val = val.strip().strip('"').strip("'")
        data[key.strip()] = val
    return data


def validate_skill(skill_md: Path, repo_root: Path) -> list[str]:
    errors: list[str] = []
    rel = skill_md.relative_to(repo_root)
    text = skill_md.read_text(encoding="utf-8")

    try:
        meta = parse_frontmatter(text)
    except ValueError as exc:
        return [f"{rel}: {exc}"]

    name = meta.get("name", "")
    description = meta.get("description", "")

    if not name:
        errors.append(f"{rel}: 'name' alani zorunludur.")
    elif len(name) > 64 or not NAME_PATTERN.match(name) or name.startswith("-") or name.endswith("-") or "--" in name:
        errors.append(f"{rel}: 'name' ({name}) yalnizca kucuk harf, rakam ve tire icermelidir.")
    elif skill_md.parent.name != name:
        errors.append(f"{rel}: 'name' ({name}) ust klasor adiyla ({skill_md.parent.name}) eslesmelidir.")

    if not description:
        errors.append(f"{rel}: 'description' alani zorunludur.")
    elif len(description) > 1024:
        errors.append(f"{rel}: 'description' 1024 karakterden kisa olmalidir.")

    return errors


def check_markdown_limits(repo_root: Path) -> list[str]:
    errors: list[str] = []
    md_files = [
        p for p in repo_root.rglob("*.md")
        if not any(part in EXCLUDED_DIRS for part in p.parts)
    ]

    if not md_files:
        return [f"Hic Markdown dosyasi bulunamadi! Aranan dizin: {repo_root}"]

    for md_file in sorted(md_files):
        content = md_file.read_text(encoding="utf-8")
        if not content.strip():
            errors.append(f"Bos Markdown dosyasi: {md_file.relative_to(repo_root)}")
        else:
            print(f"[OK] {md_file.relative_to(repo_root)} ({len(content.splitlines())} satir)")

    return errors


def main() -> int:
    repo_root = get_repo_root()
    print(f"Depo koku: {repo_root}")

    errors = check_markdown_limits(repo_root)

    skill_files = [
        p for p in repo_root.rglob("SKILL.md")
        if not any(part in EXCLUDED_DIRS for part in p.parts)
    ]
    for skill_md in skill_files:
        errors.extend(validate_skill(skill_md, repo_root))

    if errors:
        print("\nDOGRULAMA HATALARI:")
        for err in errors:
            print(f" - {err}")
        return 1

    print("\nTUM KONTROLLER BASARIYLA GECTI!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
