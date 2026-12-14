"""Tap the packaged app in a disposable CI emulator. No game or external service is installed."""
import os,subprocess,time,re,xml.etree.ElementTree as ET
assert os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('ANDROID_SERIAL')=='emulator-5554'
pkg='com.fepmods.mobile.beta2'
def adb(*args,check=True):
 return subprocess.run(['adb',*args],capture_output=True,check=check,timeout=40).stdout.decode(errors="replace").strip()
assert adb("shell","getprop","ro.kernel.qemu")=="1"
def xml():
 adb('shell','rm','-f','/sdcard/fep.xml',check=False)
 reply=adb("shell","uiautomator","dump","--windows","/sdcard/fep.xml",check=False)
 tree=adb('exec-out','cat','/sdcard/fep.xml',check=False)
 if not tree:print('Dump:',reply[:200])
 return tree
def find(label,tap=True):
 for retry in range(5):
  tree=xml()
  try: nodes=ET.fromstring(tree)
  except ET.ParseError:
   time.sleep(1);continue
  matches=[]
  for x in nodes.iter('node'):
   names=[x.get(attr,'').strip().casefold() for attr in ('text','content-desc')]
   if not any(label.casefold() in n for n in names):continue
   coords=re.findall(r'-?\d+',x.get('bounds',''))
   if len(coords)!=4:continue
   x0,y0,x1,y1=map(int,coords)
   if x0>=x1 or y0>=y1 or y1<=0:continue
   matches.append((label.casefold() not in names,(x1-x0)*(y1-y0),(x0+x1)//2,(y0+y1)//2))
  if matches:
   _,_,x,y=min(matches)
   if tap:adb('shell','input','tap',str(x),str(y))
   print('PASS',label,flush=True)
   time.sleep(.4)
   return
  time.sleep(1)
 print('Visible:',[t[:70] for t in re.findall('(?:text|content-desc)="([^"]+)"',tree)][:50])
 raise AssertionError('missing '+label)
def panel():
 return 'FEP Scene Panel' in adb('shell','dumpsys','window','windows')
adb('shell','input','keyevent','82')
adb('shell','wm','density','380')
adb('shell','wm','size','1080x2340')
print(adb('install','-r','dist/FEP-Mobile-1.0-beta.2.apk'))
print(adb('shell','am','start','-W','-n',pkg+'/.MainActivity'))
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
find("Копировать",False)
assert panel(),'panel did not open'
find("Следующая реплика")
find("Свернуть панель")
find("Развернуть FEP")
find("Закрыть панель")
time.sleep(1)
assert not panel()
assert adb('shell','pidof',pkg,check=False)
print('PASS install, launch, cancellation, floating scene controls and teardown on Android 15')
