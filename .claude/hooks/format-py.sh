#!/usr/bin/env bash
# Auto-format Python files after every edit. Failures here should not block
# the workflow — exit 0 even if formatting fails.

set -uo pipefail

file_path=$(jq -r '.tool_input.file_path // empty')

if [[ -n "$file_path" && "$file_path" == *.py && -f "$file_path" ]]; then
  ruff format "$file_path" >/dev/null 2>&1 || true
  echo "Formatted: $file_path"
fi

exit 0