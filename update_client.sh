#!/bin/bash
set -e

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v bun >/dev/null 2>&1; then
	echo "Bun was not found. Install Bun and make sure it is available on PATH." >&2
	exit 1
fi

bun --cwd="$REPO_DIR/Client-TS" run bundle

cp "$REPO_DIR/Client-TS/out/client.js" "$REPO_DIR/Engine-TS/public/client/client.js"
cp "$REPO_DIR/Client-TS/out/bzip2.wasm" "$REPO_DIR/Engine-TS/public/client/bzip2.wasm"
cp "$REPO_DIR/Client-TS/out/tinymidipcm.wasm" "$REPO_DIR/Engine-TS/public/client/tinymidipcm.wasm"

./localhost-server-update.sh
./localhost-server-start.sh

# end
