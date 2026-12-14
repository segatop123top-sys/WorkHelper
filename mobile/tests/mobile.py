"""Run in a disposable Playwright Chromium context. No network or local EXE is needed."""
from pathlib import Path
import tempfile,subprocess,os
from zipfile import ZipFile
from pathlib import Path
Path('build').mkdir(exist_ok=True)
apk_file=Path('dist/FEP-Mobile-1.0-beta.2.apk')
pages=[Path('dist/FEP-Mobile.html').read_text(),Path('build/index.html').read_text()]
if apk_file.is_file():
 with ZipFile(apk_file) as package:
  assert package.read('assets/index.html').decode()==pages[1]
test=Path('tests/ui.js').read_text()
def run(path,w,h):
 if os.getenv('FEP_RENDER'):
  result=subprocess.run([os.environ['FEP_RENDER'],str(path),str(w),str(h)],text=True,capture_output=True,timeout=22,check=True)
  return result.stderr
 from playwright.sync_api import sync_playwright
 with sync_playwright() as pw:
  opts={'executable_path':os.environ['CHROMIUM']} if os.getenv('CHROMIUM') else {}
  b=pw.chromium.launch(**opts)
  p=b.new_page(viewport=dict(width=w,height=h))
  logs=[]
  def add(s):logs.append(s)
  p.on('console',lambda msg:add(msg.text))
  p.on('pageerror',lambda err:add('FEP_TEST_FAIL '+str(err)))
  p.goto(path.as_uri())
  for i in range(75):
   if any('FEP_TEST_' in s for s in logs):break
   p.wait_for_timeout(50)
  b.close()
  return '\n'.join(logs)
for apk,w,h in [(True,390,844),(True,360,740),(False,320,690),(False,430,932),(True,844,390),(True,820,1100)]:
 with tempfile.TemporaryDirectory(dir='build') as root:
  path=Path(root).resolve()/'qa.html'
  html=pages[int(apk)]
  path.write_text(html.replace('<script>', '''<script>window.onerror=(msg,s,l,c,e)=>console.error("FEP_TEST_FAIL "+msg+' at '+l+','+c);</script><script>''').replace('</body>', '<script>'+test+'</script></body>'))
  log=run(path,w,h)
  assert 'FEP_TEST_PASS' in log and 'FEP_TEST_FAIL' not in log, log[-1350:]
  print(next(line for line in log.splitlines() if 'FEP_TEST_PASS' in line))
print('Verified mobile HTML and APK interface in 6 layouts')

