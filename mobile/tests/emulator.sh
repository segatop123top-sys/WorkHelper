#!/usr/bin/env bash
# For a disposable hosted CI runner only, never a user's phone.
set -euo pipefail
[[ "$GITHUB_ACTIONS" = true && "$RUNNER_ENVIRONMENT" = github-hosted ]]
export PATH="$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$ANDROID_HOME/cmdline-tools/latest/bin:$PATH"
export ANDROID_SERIAL=emulator-5554
# Make avdmanager and the native emulator agree even when they use different
# XDG locations on the runner. No pre-existing devices are used.
export ANDROID_USER_HOME="$RUNNER_TEMP/fep-android"
export ANDROID_EMULATOR_HOME="$ANDROID_USER_HOME"
export ANDROID_AVD_HOME="$ANDROID_USER_HOME/avd"
mkdir -p "$ANDROID_AVD_HOME"
name=fep_beta_test
avd="$ANDROID_AVD_HOME/$name.avd"
image='system-images;android-35;google_apis;x86_64'
if [[ ! -w /dev/kvm ]]; then
  command -v setfacl >/dev/null || sudo apt-get install -y --no-install-recommends acl
  sudo setfacl -m "u:$(id -un):rw" /dev/kvm
fi
sdkmanager "$image" >build/sdk.log
avdmanager create avd --name "$name" --package "$image" --device pixel_5 --path "$avd" <<<no
test -s "$avd/config.ini"
printf 'avd.ini.encoding=UTF-8\npath=%s\ntarget=android-35\n' "$avd" >"$ANDROID_AVD_HOME/$name.ini"
emulator -list-avds | tee build/devices.txt
grep -Fxq "$name" build/devices.txt
adb start-server
emulator -avd "$name" -port 5554 -no-boot-anim -no-snapshot -no-window -no-audio \
  -gpu swiftshader_indirect -camera-back none -camera-front none -cores 2 -memory 3072 >build/emulator.log 2>&1 &
emu=$!
cleanup() {
  tail -20 build/emulator.log
  if kill -0 "$emu" 2>/dev/null; then timeout 8 adb emu kill >/dev/null 2>&1 || kill "$emu" || true; fi
}
trap cleanup EXIT
for run in {1..120}; do
  kill -0 "$emu" || { echo "Emulator exited before boot"; exit 1; }
  if [[ "$(timeout 10 adb shell getprop sys.boot_completed 2>/dev/null | tr -d '\r' || true)" == 1 ]]; then break; fi
  sleep 2
done
[[ "$(adb shell getprop sys.boot_completed | tr -d '\r')" == 1 ]]
python3 -u tests/emulator.py || { adb logcat -d -s AndroidRuntime:E chromium:E | tail -50; exit 1; }

