#!/bin/bash
# Обложки v5 «Кота Барсика»: собрать рабочую папку с нуля (новый чат, пустая машина).
#   bash podgotovka.sh <папка> <сборка> [<сборка> …]      пример: bash podgotovka.sh /home/claude/cov 42c 43e
# Кладёт в <папка>: скрипты kadr/sostav (ветка oblozhka-3d), afisha.py, compose.py, covers/stil30.py, covers/rot.py (ветка studio),
# спрайты героев kadr/out/sprites → spr/, элементы сборок (релиз studio-<сборка>, elementy.zip) → el/<сборка>/.
set -e
D=${1:?папка}; shift; R=https://github.com/mikhailusenko88-hub/Mikhail
mkdir -p "$D/covers" "$D/spr" "$D/el" "$D/out" "$D/geroi"; G="$D/_git"; rm -rf "$G"; git init -q "$G"; cd "$G"
git fetch -q --depth=1 --filter=blob:none $R +refs/heads/studio:refs/remotes/o/st +refs/heads/oblozhka-3d:refs/remotes/o/ob
for f in afisha.py compose.py; do git show o/st:$f > "$D/$f"; done
for f in stil30.py rot.py; do git show o/st:covers/$f > "$D/covers/$f"; done
git -c core.quotepath=false ls-tree -r o/ob kadr/sostav | while read m t h p; do n=${p#kadr/sostav/}; mkdir -p "$D/$(dirname "$n")"; git cat-file blob $h > "$D/$n"; done
git -c core.quotepath=false ls-tree -r o/ob kadr/out/sprites | grep '_0_9.png' | while read m t h p; do git cat-file blob $h > "$D/spr/$(basename "$p")"; done
for B in "$@"; do
  id=$(gh api repos/mikhailusenko88-hub/Mikhail/releases/tags/studio-$B --jq '.assets[]|select(.name=="elementy.zip")|.id')
  [ -z "$id" ] && { echo "нет elementy.zip в релизе studio-$B"; continue; }
  gh api -H "Accept: application/octet-stream" repos/mikhailusenko88-hub/Mikhail/releases/assets/$id > "$D/el/$B.zip"
  mkdir -p "$D/el/$B" && (cd "$D/el/$B" && unzip -q -o "../$B.zip" && [ -d el ] && mv el/* . && rmdir el; rm -f "../$B.zip")
  echo "элементы $B: $(ls "$D/el/$B" | wc -l) файлов"
done
echo "спрайтов: $(ls "$D/spr" | wc -l); готово: cd $D && python3 v4.py <серия> el/<сборка> out/<серия>.jpg"
