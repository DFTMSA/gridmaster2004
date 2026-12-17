#!/bin/bash
set -e

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v bun >/dev/null 2>&1; then
	echo "Bun was not found. Install Bun and make sure it is available on PATH." >&2
	exit 1
fi

if [ ! -f "$REPO_DIR/Engine-TS/package.json" ]; then
	echo "Engine-TS is missing or its submodule has not been initialized." >&2
	echo "Run: git submodule update --init Engine-TS content" >&2
	exit 1
fi

bun --cwd="$REPO_DIR/Engine-TS" install
bun --cwd="$REPO_DIR/Engine-TS" run "$REPO_DIR/Engine-TS/tools/pack/Clean.ts"
bun --cwd="$REPO_DIR/Engine-TS" run "$REPO_DIR/Engine-TS/tools/server/setup.ts"
