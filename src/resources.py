"""Pack the existing WorkHelper logo, version information and asInvoker manifest."""
from pathlib import Path
import os,re,struct,subprocess
from version import script_version
release=script_version()
major,minor,patch=map(int,release.split('.'))
from struct import pack
def pad(buf):
    return buf+b'\0'*(-len(buf)%4)
def wide(text): return (text+'\0').encode('utf-16le')
def info(key,kind=1,value=b'',children=()):
    if type(value)==str: value=wide(value)
    head=pad(bytes(6)+wide(key))
    body=head+value
    for ch in children: body=pad(body)+ch
    return pack('<HHH',len(body),len(value)//(2 if kind else 1),kind)+body[6:]
words={'CompanyName':'FEP mods','FileDescription':'WorkHelper ULTRA - Setup','FileVersion':release,'OriginalFilename':f'WorkHelper-ULTRA-{release}-Setup.exe',
       'ProductName':'WorkHelper ULTRA','ProductVersion':release}
strings=info('StringFileInfo',children=[info('040904B0',children=[info(k,value=v) for k,v in words.items()])])
translation=info('VarFileInfo',children=[info('Translation',0,pack('<HH',0x409,1200))])
fixed=pack('<13I',0xFEEF04BD,0x10000,(major<<16)|minor,patch<<16,(major<<16)|minor,patch<<16,63,0,0x40004,1,0,0,0)
version=info('VS_VERSION_INFO',0,fixed,[strings,translation])
manifest=f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">
<assemblyIdentity type="win32" name="FEPmods.WorkHelper" version="{release}.0" processorArchitecture="amd64"/>
<description>WorkHelper ULTRA {release}</description>
<trustInfo xmlns="urn:schemas-microsoft-com:asm.v3"><security><requestedPrivileges>
<requestedExecutionLevel level="asInvoker" uiAccess="false"/>
</requestedPrivileges></security></trustInfo>
<application xmlns="urn:schemas-microsoft-com:asm.v3"><windowsSettings><longPathAware xmlns="http://schemas.microsoft.com/SMI/2016/WindowsSettings">true</longPathAware></windowsSettings></application>
</assembly>'''.encode('utf-8')
src=Path('WorkHelper.lua').read_text(encoding='utf-8')
png=bytes(int(s) for s in re.findall(r'\\(\d{3})',src.split('local raw=table.concat({',1)[1].split('})',1)[0]))
assert png[1:4]==b'PNG' and png[-8:-4]==b'IEND'
w,h,depth,color=struct.unpack('>IIBB',png[16:26])
group=pack('<HHHBBBBHHIH',0,1,1,w,h,0,0,1,24 if color==2 else 32,len(png),1)
rs={3:png,14:group,16:version,24:manifest}
def directory(n):return pack('<IIHHHH',0,0,0,0,0,n)
def entry(i,offset,sub=True):
    return pack('<II',i,offset | (0x80000000 if sub else 0))
def generate(rva):
    n=len(rs)
    base=16+n*8
    units=base+n*48
    data=units+16*n
    tree=directory(n)
    branches=b'';meta=b'';raw=b''
    for i,(typ,blob) in enumerate(rs.items()):
        offset=base+i*48
        tree+=entry(typ,offset)
        branches+=directory(1)+entry(1,offset+24)+directory(1)+entry(0x0409,units+i*16,False)
        meta+=pack('<IIII',rva+data+len(raw),len(blob),0,0)
        raw+=pad(blob)
    return tree+branches+meta+raw
def build(rva):
    Path('build/res.bin').write_bytes(generate(rva))
    subprocess.check_call(['gcc','-c','-m64','src/res.S','-o','build/res.o'])
    outfile=f'WorkHelper-ULTRA-{release}-Setup.exe'
    subprocess.check_call([os.getenv('WH_LD','ld'),'-mi386pep','--no-insert-timestamp','--subsystem','windows:6.1','-s','-e','start','-o',outfile,
                            'build/setup.o','build/package.o','build/res.o','src/imports.def'])
    file=Path(outfile).read_bytes()
    pe=struct.unpack_from('<I',file,0x3c)[0]
    start,sz=struct.unpack_from('<II',file,pe+24+112+16)
    assert start and sz>=len(generate(rva))
    assert file.count(src.encode('utf-8'))==1
    assert generate(rva) in file
    return start
rva=build(0)
assert build(rva)==rva

