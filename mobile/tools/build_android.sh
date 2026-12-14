#!/usr/bin/env bash
# Build the preview from Java sources with the Android SDK. No release key in the checkout.
set -euo pipefail
cd "$(dirname "$0")/.."
sdk="${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}"
test -n "$sdk" || { echo "Set ANDROID_HOME"; exit 1; }
tools=$(find "$sdk/build-tools" -mindepth 1 -maxdepth 1 -type d -name '[0-9]*' | grep -E '/[0-9]+\.[0-9]+\.[0-9]+$' | sort -V | tail -1)
jar=$(find "$sdk/platforms" -name android.jar | grep -E '/android-[0-9]+/android.jar$' | sort -V | tail -1)
test -f "$jar"
echo "Android tools $tools, platform $jar"
python3 tools/mobile.py
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
mkdir -p "$out"/{classes,res/drawable-nodpi,dex,assets}
cp build/index.html "$out/assets/"
cp ui/logo.png "$out/res/drawable-nodpi/fep.png"
"$tools/aapt2" compile --dir "$out/res" -o "$out/res.zip"
"$tools/aapt2" link -I "$jar" --manifest android/AndroidManifest.xml -A "$out/assets" -o "$out/base.apk" "$out/res.zip"
javac -encoding UTF-8 -source 8 -target 8 -bootclasspath "$jar" -d "$out/classes" android/*.java
"$tools/d8" --min-api 28 --lib "$jar" --output "$out/dex" "$out"/classes/com/fepmods/mobile/beta2/*.class
zip -q -j -0 "$out/base.apk" "$out/dex/classes.dex"
"$tools/zipalign" -f 4 "$out/base.apk" "$out/aligned.apk"
target=dist/FEP-Mobile-1.0-beta.2.apk
export SIGN_PASS
SIGN_PASS=$(openssl rand -hex 24)
keytool -genkeypair -alias preview -keystore "$out/preview.p12" -storetype PKCS12 \
  -storepass:env SIGN_PASS -keypass:env SIGN_PASS -keyalg RSA -keysize 3072 -validity 3650 \
  -dname "CN=FEP mods Android Beta 2" -noprompt
"$tools/apksigner" sign --ks "$out/preview.p12" --ks-pass env:SIGN_PASS --v4-signing-enabled false --out "$target" "$out/aligned.apk"
unset SIGN_PASS
"$tools/apksigner" verify --verbose --print-certs "$target"
"$tools/zipalign" -c 4 "$target"
"$tools/aapt" dump badging "$target" > build/badging.txt
grep -E '^(package:|sdkVersion:|targetSdkVersion:|launchable-activity:|uses-permission:)' build/badging.txt
python3 tests/check_apk.py

