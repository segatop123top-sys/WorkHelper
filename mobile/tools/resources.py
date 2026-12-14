"""Create the binary manifest and a single Android drawable resource for FEP Mobile."""
from struct import pack
from xml.etree import ElementTree
from pathlib import Path
from dex import h,w

A='http://schemas.android.com/apk/res/android'
P='com.fepmods.mobile.preview'
N=0xffffffff
icon='res/drawable-nodpi/fep.png'
attrs=dict(theme=0x01010000,label=0x01010001,icon=0x01010002,name=0x01010003,
 exported=0x01010010,configChanges=0x0101001f,minSdkVersion=0x0101020c,
 versionCode=0x0101021b,versionName=0x0101021c,windowSoftInputMode=0x0101022b,
 targetSdkVersion=0x01010270,allowBackup=0x01010280,usesCleartextTraffic=0x010104ec)
def block(tag,head,payload=b''):
    assert (len(head)+len(payload))%4==0
    return h(tag,8+len(head))+w(8+len(head)+len(payload))+head+payload
def pool(words):
    # All strings in these pools are shorter than 128 bytes and ASCII.
    buf=b''; offsets=[]
    for s in words:
        assert len(s)<128 and s.isascii()
        offsets.append(len(buf))
        buf+=bytes([len(s),len(s)])+s.encode()+b'\0'
    buf+=b'\0'*(-len(buf)%4)
    return block(1,w(len(words),0,0x100,28+len(words)*4,0),w(*offsets)+buf)
def val(kind,value):
    return h(8)+bytes([0,kind])+w(value)
def manifest():
    root=ElementTree.parse('android/AndroidManifest.xml').getroot()
    assert root.attrib['package']==P
    names=sorted(attrs,key=attrs.get)
    words=[*names]
    def intern(s):
        if s not in words:words.append(s)
        return words.index(s)
    ns=intern(A)
    prefix=intern('android')
    def typed(k,v):
        if k in ('minSdkVersion','targetSdkVersion','versionCode'):return N,val(16,int(v))
        if k in ('allowBackup','usesCleartextTraffic','exported'):return N,val(18,N if v=='true' else 0)
        if k=='theme':return N,val(1,0x0103022e)
        if k=='icon':return N,val(1,0x7f010000)
        if k=='configChanges':return N,val(17,0x0ca0)
        if k=='windowSoftInputMode':return N,val(17,0x10)
        value=intern(v)
        return value,val(3,value)
    def node(tag,body):
        return block(tag,w(1,N),body)
    def encode(e):
        name=intern(e.tag)
        ax=[]
        for key,text in e.attrib.items():
            local=key.split('}')[-1]
            isAndroid=key.startswith('{'+A+'}')
            raw,value=typed(local,text)
            record=w(ns if isAndroid else N,intern(local),raw)+value
            ax.append((attrs[local] if isAndroid else N,record))
        ax.sort()
        fields=b''.join(b for i,b in ax)
        start=node(0x102,w(N,name)+h(20,20,len(ax),0,0,0)+fields)
        return start+b''.join(encode(c) for c in e)+node(0x103,w(N,name))
    body=node(0x100,w(prefix,ns))+encode(root)+node(0x101,w(prefix,ns))
    ids=block(0x180,b'',w(*(attrs[n] for n in names)))
    return block(3,b'',pool(words)+ids+body)
def table():
    # A drawable-nodpi bitmap and a conventional resource package.
    t=pool(['drawable']);k=pool(['fep'])
    pkg=w(0x7f)+P.encode('utf-16le').ljust(256,b'\0')+w(288,1,288+len(t),1,0)
    spec=block(0x202,w(1,1),w(0))
    cfg=bytearray(64);cfg[:4]=w(len(cfg));cfg[14:16]=h(0xffff)
    entry=h(8,0)+w(0)+val(3,0)
    typed=block(0x201,w(1,1,20+len(cfg)+4)+cfg,w(0)+entry)
    return block(2,w(1),pool([icon])+block(0x200,pkg,t+k+spec+typed))

