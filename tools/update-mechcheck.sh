#!/usr/bin/env bash
#
# Fetch the current mechcheck.sty from upstream.
#
# The .sty is vendored into this project rather than installed, because
# Overleaf has no package manager for anything that is not on CTAN. That
# means it goes stale, and this is how it stops being stale.
#
#   bash tools/update-mechcheck.sh      (or: make update-mechcheck)

set -euo pipefail

URL="https://raw.githubusercontent.com/M-Colley/mechcheck/main/latex/mechcheck.sty"
TARGET="$(cd "$(dirname "$0")/.." && pwd)/mechcheck.sty"
TEMP="$(mktemp)"
trap 'rm -f "$TEMP"' EXIT

echo "fetching $URL"
curl -fsSL "$URL" -o "$TEMP"

# Never overwrite a working file with an error page or a truncated download.
if ! grep -q 'ProvidesPackage{mechcheck}' "$TEMP"; then
  echo "refusing to install: what came back is not mechcheck.sty" >&2
  exit 1
fi

if [ -f "$TARGET" ] && cmp -s "$TEMP" "$TARGET"; then
  echo "already up to date"
  exit 0
fi

cp "$TEMP" "$TARGET"
grep -m1 'ProvidesPackage{mechcheck}' "$TARGET" | sed 's/^/installed: /'
echo
echo "Recompile once and check the report page still appears."
