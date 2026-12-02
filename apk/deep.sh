#!/bin/bash
# Deep static analysis: decompile with jadx (nothing is executed) and show the code
# that decides whether the device is a Rubetek panel, plus any battery / model checks.
APK="$(readlink -f "$1")"
OUT=/tmp/jx
BT=$(ls -d "$ANDROID_HOME"/build-tools/* | sort -V | tail -1)
echo "== sdk"
"$BT/aapt2" dump badging "$APK" 2>&1 | grep -E "sdkVersion|targetSdk" | head
echo "== jadx"
curl -sSL -o /tmp/jadx.zip https://github.com/skylot/jadx/releases/download/v1.5.1/jadx-1.5.1.zip
mkdir -p /tmp/jadx && unzip -q -o /tmp/jadx.zip -d /tmp/jadx
export JAVA_OPTS="-Xmx12g"
/tmp/jadx/bin/jadx -q -j 4 --no-res --show-bad-code -d "$OUT" "$APK" > /tmp/jadx.log 2>&1 || true
tail -3 /tmp/jadx.log
echo "java files: $(find $OUT -name '*.java' | wc -l)"
cd "$OUT/sources" || exit 0
echo "== files with rubetek string literals or Build.* checks (app code only)"
grep -rlE '"[^"]*([Rr]ubetek|RUBETEK|rcp|RCP)[^"]*"' com/domonap 2>/dev/null | head -40
echo "== every rubetek/RCP string literal with context"
grep -rnE '"[^"]*([Rr]ubetek|RUBETEK|RCP-?0)[^"]*"' com/domonap 2>/dev/null | cut -c1-220 | head -80
echo "== Build.* usage in app code"
grep -rnE 'Build\.(MANUFACTURER|MODEL|BRAND|DEVICE|PRODUCT|HARDWARE|BOARD|FINGERPRINT|DISPLAY)' com/domonap 2>/dev/null | cut -c1-220 | head -60
for pat in 'isRubetekDevice' 'isAlmostRubetekDeviceType' 'getDeviceManufacturer' 'isRubetek' 'PACKAGE_RUBETEK' 'disableSystemBarsForRubetek' 'enter_rubetek_confirm_code'; do
  echo; echo "########## $pat"
  for f in $(grep -rl "$pat" . 2>/dev/null | head -6); do
    echo "---- $f"
    n=$(grep -n "$pat" "$f" | head -1 | cut -d: -f1)
    s=$((n>40?n-40:1)); sed -n "${s},$((n+60))p" "$f" | cut -c1-200
  done
done
echo; echo "########## files that call Build.MANUFACTURER together with rubetek"
for f in $(grep -rlE 'Build\.MANUFACTURER|Build\.MODEL' com/domonap 2>/dev/null); do
  if grep -qiE 'rubetek' "$f"; then echo "---- $f"; grep -nE 'Build\.|ubetek|equals|contains|startsWith|toLowerCase|lowercase' "$f" | cut -c1-200 | head -60; fi
done
echo; echo "########## battery checks in app code"
grep -rnE 'BatteryManager|BATTERY_CHANGED|EXTRA_PRESENT|EXTRA_LEVEL|isCharging|BATTERY_PROPERTY|getIntProperty' com/domonap 2>/dev/null | cut -c1-220 | head -40
echo "== done"
