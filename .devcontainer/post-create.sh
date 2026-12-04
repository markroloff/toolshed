#!/usr/bin/env bash
set -euo pipefail

# Files mounted from Windows appear owned by root, so Git refuses the folder.
# Trust this one folder only (never "*").
git config --global --get-all safe.directory | grep -qxF "$PWD" \
  || git config --global --add safe.directory "$PWD"

uv python install 3.15

# Once the project exists, restore its environment and Git hooks on every rebuild
if [ -f pyproject.toml ]; then
  uv sync
  uv run pre-commit install
fi
