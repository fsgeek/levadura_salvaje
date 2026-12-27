#!/bin/bash
# Daily: complete pending OpenTimestamps proofs on main and push them (levadura-ots-upgrade.timer).
#
# Works in its own detached worktree at origin/main, so it never commits to whatever branch a steward has checked out. It pushes without force, and
# only if every change is under timestamps/ and no recorded commit hash was altered or lost. Anything else stops it, loudly. If main moved
# meanwhile, the push is refused and the next run starts from the new main.
set -euo pipefail
REPO="${REPO:-$(git -C "$(dirname "$0")" rev-parse --show-toplevel)}"
TREE="${TREE:-$HOME/.local/share/levadura/ots-upgrade}"
cd "$REPO"
git fetch -q origin main
if [ -e "$TREE/.git" ]; then
    git -C "$TREE" reset -q --hard && git -C "$TREE" clean -qfd -- timestamps
    git -C "$TREE" checkout -q --detach origin/main
else
    git worktree prune
    git worktree add -q --detach "$TREE" origin/main
fi
cd "$TREE"
BASE=$(git rev-parse HEAD)
# The recorded hashes: every file in timestamps/ that isn't a proof, by name and content, wherever it sits.
hashes() { git ls-tree -r "$1" -- timestamps | awk -F'\t' '$2 !~ /\.ots(\.bak)?$/ {split($1,a," "); n=split($2,p,"/"); print a[3], p[n]}' | sort; }
before=$(hashes "$BASE")
# Proofs may change content (that is the upgrade) and move, but none may vanish.
proofs() { git ls-tree -r --name-only "$1" -- timestamps | grep '\.ots$' | sed 's#.*/##' | sort -u; }
bash scripts/ots-upgrade.sh
[ "$(git rev-parse HEAD)" != "$BASE" ] || { echo "nothing to push"; exit 0; }
other=$(git diff --name-only "$BASE" HEAD | grep -v '^timestamps/' || true)
[ -z "$other" ] || { echo "REFUSED: changes outside timestamps/: $other" >&2; exit 1; }
[ "$before" = "$(hashes HEAD)" ] || { echo "REFUSED: a recorded hash was altered, added or lost" >&2; exit 1; }
lost=$(comm -23 <(proofs "$BASE") <(proofs HEAD))
[ -z "$lost" ] || { echo "REFUSED: a proof went missing: $lost" >&2; exit 1; }
git push -q origin HEAD:refs/heads/main
echo "pushed $(git rev-parse --short HEAD): $(git log -1 --format=%s); recorded hashes $(wc -l <<<"$before") before and after; proofs still pending $(find timestamps -maxdepth 1 -name '*.ots' | wc -l)"
