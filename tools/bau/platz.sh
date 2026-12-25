#!/bin/bash
# Arbeitsplatz für einen Fachagenten: bash tools/bau/platz.sh <name> <port>  ->  /home/claude/platz/<name>, Zweig <name>
set -e; D=/home/claude/platz/$1; mkdir -p /home/claude/platz; git worktree add -q -B $1 $D HEAD; echo "$D  (dort: export PORT=$2)"
