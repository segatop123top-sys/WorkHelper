"""Prepare the public mobile assets. Only versioned mobile files go into Source."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED
import shutil,subprocess
root=Path("dist")
apk=root/"FEP-Mobile-1.0-beta.2.apk"
html=root/"FEP-Mobile.html"
doc=root/"FEP-Mobile-Preview.png"
shutil.copyfile(doc.name,doc)
zpath=apk.with_suffix('.zip')
def sums(files):
 return ''.join(f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files)
with ZipFile(zpath,'w',compression=ZIP_DEFLATED,compresslevel=9) as z:
 for path in (apk,html,doc,Path("README_RU.txt")):z.write(path,path.name)
 for rel in subprocess.check_output(['git','ls-files','-z','android','app','assets','tests','tools','ui','README.md','RELEASE.md']).decode().split('\0'):
  if rel:
   assert Path(rel).is_file() and not Path(rel).is_symlink()
   z.write(rel,'Source/'+rel)
 z.writestr('SHA256SUMS.txt',sums([apk,html,doc,Path('README_RU.txt')]))
with ZipFile(zpath) as z:assert z.testzip() is None and z.read(apk.name)==apk.read_bytes() and 'Source/android/ScenePanel.java' in z.namelist()
(root/'SHA256SUMS.txt').write_text(sums([apk,html,doc,zpath]))

