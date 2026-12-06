#!/usr/bin/env bash
# Builds one ZIP per skill in dist/, with the skill folder at the top level,
# as claude.ai expects when uploading a skill.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
for skill in adopt-method cycle testing security delivery data-migration debugging brainstorm; do
  rm -f "dist/$skill.zip"
  zip -qr "dist/$skill.zip" "$skill" -x "*.DS_Store" -x "*/__pycache__/*"
  echo "dist/$skill.zip"
done
