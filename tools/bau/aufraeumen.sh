#!/bin/bash
# Behält auf GitHub nur die letzten 3 Stände (Auftrag vom 24.12.2026). Schreibt die Geschichte von main neu, das lässt sich nicht rückgängig machen.
# Nur ausführen, wenn der aktuelle Stand geprüft und veröffentlicht ist: bash tools/bau/aufraeumen.sh
set -e; cd "$(dirname "$0")/../.."; N=${1:-3}
[ -z "$(git status --porcelain)" ] || { echo 'Es gibt ungesicherte Änderungen'; exit 1; }
ALT=$(git ls-remote origin refs/heads/main | cut -f1); [ "$ALT" = "$(git rev-parse HEAD)" ] || { echo 'GitHub und hier sind nicht gleich'; exit 1; }
[ "$(git rev-list --count HEAD)" -gt "$N" ] || { echo 'Nichts zu tun'; exit 0; }
P=(); for i in $(seq $((N-1)) -1 0); do c=$(git rev-parse "HEAD~$i"); export GIT_AUTHOR_DATE=$(git log -1 --format=%aI $c) GIT_COMMITTER_DATE=$(git log -1 --format=%cI $c); n=$(git log -1 --format=%B $c | git -c user.name=mycollecto -c user.email=mycollecto@users.noreply.github.com commit-tree "$c^{tree}" "${P[@]}"); P=(-p $n); done
[ "$(git rev-parse $n^{tree})" = "$(git rev-parse HEAD^{tree})" ]
git push -q --force-with-lease=main:$ALT origin $n:refs/heads/main && git reset -q --soft $n && git log --oneline
