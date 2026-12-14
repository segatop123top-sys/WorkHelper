from pathlib import Path
import base64, json, re
def build(apk=False):
 def link(m):
  name=m[1]
  fmt={'webp':'image/webp','ttf':'font/ttf','png':'image/png'}[name.split('.')[-1]]
  return 'data:'+fmt+';base64,'+base64.b64encode((Path('ui')/name).read_bytes()).decode()
 def data(name):
  src=Path('assets/'+name+'.json').read_text(encoding='utf-8')
  return json.dumps(json.loads(src),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
 html=Path('app/index.html').read_text()
 css=Path('app/style.css').read_text()+'\n'+Path('app/mobile.css').read_text()
 html=html.replace('/*CSS*/',css).replace('/*JS*/',Path('app/main.js').read_text())
 html=html.replace('/*APK*/false','true' if apk else 'false')
 html=re.sub(r'@@([.\w]+)@@',link,html)
 html=html.replace('/*CATALOG*/',data('market')).replace('/*SCENES*/',data('studio'))
 html=html.replace('<!--OFL-->', '<!--\n'+Path('ui/OFL.txt').read_text()+'\n-->')
 assert '@@' not in html and html.count('</script>')==1
 return html.encode()
if __name__=='__main__':
 Path('dist').mkdir(exist_ok=True)
 Path('build').mkdir(exist_ok=True)
 Path('dist/FEP-Mobile.html').write_bytes(build())
 Path('build/index.html').write_bytes(build(True))

