#!/usr/bin/env bash
# Screenshot an HTML template with headless Firefox.
#
#   ./scripts/render.sh templates/kv-classic.html out.png 1920 1080
#
# Firefox is used because it ships on most desktops and needs no extra
# download; MOZ_HEADLESS + software GL keeps it working without a GPU or X.
set -euo pipefail

HTML=${1:?usage: render.sh <html|url> <out.png> [width] [height]}
OUT=${2:?usage: render.sh <html|url> <out.png> [width] [height]}
W=${3:-1920}
H=${4:-1080}
PROFILE=${FFPROFILE:-${TMPDIR:-/tmp}/ffprof-endfield}

# Accept plain paths as well as file:// URLs.
if [[ "$HTML" != file://* && "$HTML" != http*://* ]]; then
  HTML="file://$(realpath "$HTML")"
fi

export MOZ_HEADLESS=1 LIBGL_ALWAYS_SOFTWARE=1
mkdir -p "$PROFILE"
firefox --headless --profile "$PROFILE" \
  --screenshot "$(realpath -m "$OUT")" \
  --window-size="$W,$H" "$HTML" >/dev/null 2>&1

echo "$OUT"
