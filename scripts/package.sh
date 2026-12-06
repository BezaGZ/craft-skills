#!/usr/bin/env bash
# Builds one ZIP per skill in dist/, with the skill folder at the top level, as the
# Claude apps expect when uploading a skill. The apps only accept the frontmatter fields
# of the Agent Skills specification, so the Claude Code-only field
# `disable-model-invocation` is removed from the packaged copy; the skill's own text
# still says to run it only when the owner asks.
set -euo pipefail
unset CDPATH
cd "$(dirname "$0")/.."
mkdir -p dist
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
for skill in adopt-method cycle testing security delivery data-migration debugging brainstorm; do
  rm -f "dist/$skill.zip"
  cp -R "$skill" "$work/$skill"
  # Remove the field only inside the frontmatter (between the first two '---' lines).
  awk 'NR == 1 && $0 == "---" { fm = 1; print; next }
       fm && $0 == "---" { fm = 0; print; next }
       fm && /^disable-model-invocation:/ { next }
       { print }' "$skill/SKILL.md" > "$work/$skill/SKILL.md"
  (cd "$work" && zip -qr "$OLDPWD/dist/$skill.zip" "$skill" -x "*.DS_Store" -x "*/__pycache__/*")
  echo "dist/$skill.zip"
done
