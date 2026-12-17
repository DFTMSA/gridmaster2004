#!/bin/bash
set -e

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v bun >/dev/null 2>&1; then
	echo "Bun was not found. Install Bun and make sure it is available on PATH." >&2
	exit 1
fi

ENV_FILE="$REPO_DIR/Engine-TS/.env"
if [ ! -f "$ENV_FILE" ]; then
	ENV_FILE="$REPO_DIR/Engine-TS/.env.example"
fi
if [ ! -f "$ENV_FILE" ]; then
	echo "Server configuration is missing. Run localhost-server-update.sh and complete setup first." >&2
	exit 1
fi

if [ ! -f "$REPO_DIR/Engine-TS/.env" ]; then
	echo "Using default configuration from Engine-TS/.env.example."
fi

exec bun --env-file="$ENV_FILE" --cwd="$REPO_DIR/Engine-TS" run "$REPO_DIR/Engine-TS/src/app.ts"
