#!/bin/bash
# Two-way sync for macOS/Linux: commit local changes, pull (rebase), push.
# Safe to run on a timer: on a conflict it stops and leaves everything as it was.
set -u
cd "$(dirname "$0")/.." || exit 1

LOG="${SYNC_LOG:-$HOME/Library/Logs/jaysonkhan-sync.log}"
mkdir -p "$(dirname "$LOG")"
log() { echo "$(date '+%Y-%m-%d %H:%M:%S') $*" >> "$LOG"; }
alert() {
  log "$*"
  command -v osascript >/dev/null && osascript -e "display notification \"$*\" with title \"JaysonKhan sync\"" 2>/dev/null
}

for p in rebase-merge rebase-apply MERGE_HEAD; do
  if [ -e "$(git rev-parse --git-path "$p")" ]; then
    alert "Conflict hal qilinmagan, sinxron to'xtatildi"
    exit 1
  fi
done

git add -A
if ! git diff --cached --quiet; then
  git commit -q -m "sync (mac): $(date '+%Y-%m-%d %H:%M')" || { alert "Commit xatosi"; exit 1; }
  log "commit qilindi"
fi

if ! git pull --rebase -q 2>>"$LOG"; then
  git rebase --abort 2>/dev/null
  alert "Pull bo'lmadi (conflict yoki tarmoq). Qo'lda tekshiring"
  exit 1
fi

if [ -n "$(git log '@{u}..' --oneline 2>/dev/null)" ]; then
  git push -q 2>>"$LOG" || { alert "Push bo'lmadi"; exit 1; }
  log "push qilindi"
fi
