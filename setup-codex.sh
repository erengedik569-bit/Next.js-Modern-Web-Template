#!/usr/bin/env bash
set -e
python3 --version
python3 -m py_compile install.py
echo "Codex sandbox environment ready!"
