"""Run after tools/build_android.sh. Android SDK verifies signatures and alignment separately."""
from pathlib import Path
from zipfile import ZipFile
import re
p=Path("dist/FEP-Mobile-1.0-beta.2.apk")
badging=Path("build/badging.txt").read_text()
assert "package: name='com.fepmods.mobile.beta2' versionCode='2' versionName='1.0.0-beta.2'" in badging
assert "launchable-activity: name='com.fepmods.mobile.beta2.MainActivity'" in badging
assert "sdkVersion:'28'" in badging and "targetSdkVersion:'34'" in badging
assert set(re.findall(r"^uses-permission[^:]*: name='([^']+)'",badging,re.M))=={
 "android.permission.SYSTEM_ALERT_WINDOW","android.permission.FOREGROUND_SERVICE",
 "android.permission.FOREGROUND_SERVICE_SPECIAL_USE"}
with ZipFile(p) as z:
 assert z.testzip() is None
 assert len(z.namelist())==len(set(z.namelist()))
 assert "AndroidManifest.xml" in z.namelist()
 assert not [f for f in z.namelist() if f.endswith(('.jks','.p12','.pem','.so','.key'))]
 src=z.read('assets/index.html')
 assert src==Path('build/index.html').read_bytes()
 assert src==Path('dist/FEP-Mobile.html').read_bytes().replace(b"const apk=false;",b"const apk=true;")
 dex=z.read('classes.dex')
 assert b'ScenePanel;' in dex and b'FEP_PANEL' in dex and b'MainActivity;' in dex
 assert all(s not in src+dex for s in (b'X-Secret', b'X-MerchantId', b'addJavascriptInterface', b'getPrimaryClip'))
 print("PASS offline payload, Java activity and panel, permission allowlist")

