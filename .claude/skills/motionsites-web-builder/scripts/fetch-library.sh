#!/usr/bin/env bash
# Pulls the MotionSites examples/ and media/ folders (© MotionSites, LICENSE §2) next to this skill.
# They are git-ignored: usable for building sites, not for redistribution, so they never go in this public repo.
#   skills/motionsites-web-builder/scripts/fetch-library.sh [ref]   (default: pinned upstream commit)
set -euo pipefail
REF="${1:-a57e6d245ec4982fd804db5ac38711569bdfd094}"
DIR="$(cd "$(dirname "$0")/.." && pwd)"
[ -f "$DIR/examples/INDEX.md" ] && [ -f "$DIR/media/MEDIA.md" ] && [ "${1:-}" = "" ] && { echo "already fetched"; exit 0; }
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
git clone -q --filter=blob:none --no-checkout https://github.com/Motionsites-AI/claude-skill.git "$T/r"
git -C "$T/r" sparse-checkout set --no-cone /plugins/motionsites-web-builder/skills/motionsites-web-builder/examples /plugins/motionsites-web-builder/skills/motionsites-web-builder/media
git -C "$T/r" checkout -q "$REF"
P="$T/r/plugins/motionsites-web-builder/skills/motionsites-web-builder"
rm -rf "$DIR/examples" "$DIR/media"; cp -r "$P/examples" "$P/media" "$DIR/"
test -f "$DIR/examples/INDEX.md" && test -f "$DIR/media/MEDIA.md"
echo "fetched examples/ and media/ at $REF"
