#!/usr/bin/env bash
# Block edits to existing Alembic migrations. Exit 2 tells Claude Code to
# block the tool call and feed the stderr message back to the agent.

set -euo pipefail

file_path=$(jq -r '.tool_input.file_path // empty')

case "$file_path" in
  */alembic/versions/*)
    cat >&2 <<EOF
Migrations are append-only in this project.

Do not edit files under alembic/versions/. To change the schema, generate a
new migration with:

    alembic revision -m "<short description>"

Then edit the newly created file.
EOF
    exit 2
    ;;
esac

exit 0