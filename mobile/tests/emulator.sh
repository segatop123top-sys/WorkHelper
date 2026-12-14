#!/usr/bin/env bash
# For a disposable hosted CI runner only, never a user's phone.
set -euo pipefail
[[ "$GITHUB_ACTIONS" = true && "$RUNNER_ENVIRONMENT" = github-hosted ]]
export PATH="$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$ANDROID_HOME/cmdline-tools/latest/bin:$PATH"
export ANDROID_SERIAL=emulator-5554
image='system-images;android-35;google_apis;x86_64'
if [[ ! -w /dev/kvm ]]; then
  command -v setfacl >/dev/null || sudo apt-get install -y --no-install-recommends acl
  sudo setfacl -m "u:$(id -un):rw" /dev/kvm
fi
sdkmanager "$image" >build/sdk.log
avdmanager create avd --name fep_beta_test --package "$image" --device pixel_5 <<<no
adb start-server
emulator -avd fep_beta_test -port 5554 -no-boot-anim -no-snapshot -no-window -no-audio \
  -gpu swiftshader_indirect -camera-back none -camera-front none -cores 2 -memory 3072 >build/emulator.log 2>&1 &
emu=$!
trap 'tail -20 build/emulator.log; adb emu kill >/dev/null 2>&1 || kill "$emu" || true' EXIT
timeout 130 adb wait-for-device
for run in {1..100}; do
  [[ "$(adb shell getprop sys.boot_completed | tr -d '\r')" == 1 ]] && break
  sleep 2
done
[[ "$(adb shell getprop sys.boot_completed | tr -d '\r')" == 1 ]]
python3 -u tests/emulator.py || { adb logcat -d -s AndroidRuntime:E chromium:E | tail -50; exit 1; }

