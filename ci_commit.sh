#!/bin/bash
# Сохранить состояние и отчёт обратно в ветку tj-chat (ролики не храним).
git config user.name "tj-chat-bot"
git config user.email "tj-chat-bot@users.noreply.github.com"
for f in state.json status login; do [ -e "$f" ] && git add -A "$f"; done
git diff --cached --quiet && exit 0
msg="$(head -1 status/last.txt 2>/dev/null | cut -c1-120)"
[ -n "$msg" ] || msg="$(head -1 status/channel.txt 2>/dev/null | cut -c1-120)"
[ -n "$msg" ] || msg="tj-chat: состояние"
git commit -qm "$msg"
for i in 1 2 3 4 5; do
  git pull -q --rebase origin tj-chat && git push -q origin HEAD:tj-chat && exit 0
  sleep 7
done
exit 1
