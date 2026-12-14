#!/bin/bash
# Сохранить состояние и отчёт обратно в ветку kg-chat (ролики не храним).
git config user.name "kg-chat-bot"
git config user.email "kg-chat-bot@users.noreply.github.com"
for f in state.json status login; do [ -e "$f" ] && git add -A "$f"; done
git diff --cached --quiet && exit 0
git commit -qm "$(head -1 status/last.txt 2>/dev/null | cut -c1-120)"
for i in 1 2 3 4 5; do
  git pull -q --rebase origin kg-chat && git push -q origin HEAD:kg-chat && exit 0
  sleep 7
done
exit 1
