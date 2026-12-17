#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
mkdir -p ketqua
export ANDROID_SERIAL=$(adb get-serialno)
adb shell wm size 720x1440
adb shell wm density 320
adb install /tmp/mda.apk
adb emu geo fix -122.084 37.4219983
export EVIDENCE_DIR=ketqua
appium --address 127.0.0.1 --port 4731 --log-level warn >ketqua/appium.log 2>&1 &
server=$!
trap 'kill "$server" || true' EXIT
curl -sf --retry 20 --retry-connrefused --retry-delay 2 http://127.0.0.1:4731/status
python -m pytest -q kichban_tu_dong --junitxml=ketqua/result.xml --html=ketqua/index.html --self-contained-html --alluredir=ketqua/allure
