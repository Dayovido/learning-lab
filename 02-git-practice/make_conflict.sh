#!/usr/bin/env bash
# Creates a throwaway repository with a guaranteed merge conflict to practise on.
set -euo pipefail
cd "$(dirname "$0")"
rm -rf conflict-sandbox && mkdir conflict-sandbox && cd conflict-sandbox
git init -q -b main
git config user.name  "Practice"
git config user.email "practice@example.com"
echo "Target SOC increase: 0.4 t C/ha/yr" > targets.txt
git add targets.txt && git commit -qm "Initial target"
git switch -qc conflict-b
echo "Target SOC increase: 0.3 t C/ha/yr (conservative, from field data)" > targets.txt
git commit -qam "Conservative target"
git switch -q main
echo "Target SOC increase: 0.5 t C/ha/yr (4 per 1000 initiative)" > targets.txt
git commit -qam "Ambitious target"
echo
echo "Ready. Now run:"
echo "  cd $(pwd)"
echo "  git merge conflict-b"
