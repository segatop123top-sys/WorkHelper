"""Tap the packaged app in a disposable CI emulator. No game or external service is installed."""
import os,subprocess,time,re,xml.etree.ElementTree as ET
from pathlib import Path
assert os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('ANDROID_SERIAL')=='emulator-5554'
pkg='com.fepmods.mobile.beta2'
def adb(*args,check=True):
 return subprocess.run(['adb',*args],capture_output=True,check=check,timeout=32).stdout.decode(errors="replace").strip()
assert adb("shell","getprop","ro.kernel.qemu")=="1"
def xml():
 adb("shell","uiautomator","dump","--windows","/sdcard/fep.xml",check=False)
 return adb('exec-out','cat','/sdcard/fep.xml',check=False)
def find(label,tap=True):
 for retry in range(5):
  tree=xml()
  try: nodes=ET.fromstring(tree)
  except ET.ParseError: continue
  for x in nodes.iter('node'):
   name=(x.get('text','') or x.get('content-desc','')).lower()
   if label.lower() not in name: continue
   x0,y0,x1,y1=map(int,re.findall(r'\d+',x.get('bounds')))
   if x0>=x1 or y0>=y1:continue
   if tap:adb('shell','input','tap',str((x0+x1)//2),str((y0+y1)//2))
   print('PASS',label,flush=True)
   return
  time.sleep(1)
 print('Visible:',re.findall('text="([^"]+)"',tree)[:35])
 raise AssertionError('missing '+label)
def panel():
 return 'FEP Scene Panel' in adb('shell','dumpsys','window','windows')
adb('shell','input','keyevent','82')
print(adb('install','-r','dist/FEP-Mobile-1.0-beta.2.apk'))
adb('shell','am','start','-W','-n',pkg+'/.MainActivity')
time.sleep(4)
find("В игру")
find("Только панель")
find("Показ поверх других приложений",False)
find("Отмена")
assert not panel()
# Simulate a user's grant on this temporary emulator only.
adb('shell','appops','set',pkg,'SYSTEM_ALERT_WINDOW','allow')
find('Только панель')
find('Показать панель')
time.sleep(2)
assert panel(),'panel did not open'
find("Копировать",False)
find("Следующая реплика")
find("Свернуть панель")
find("Развернуть FEP")
find("Закрыть панель")
time.sleep(1)
assert not panel()
assert adb('shell','pidof',pkg,check=False)
print('PASS install, launch, cancellation, floating scene controls and teardown on Android 15')

