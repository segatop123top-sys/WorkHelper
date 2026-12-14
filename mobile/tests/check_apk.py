"""Verify the mobile deliverable without relying on the APK writer."""
from pathlib import Path
from struct import unpack_from,pack
from hashlib import sha256,sha1
from zlib import adler32
from zipfile import ZipFile, ZIP_STORED
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding
import io
def short(b,i):return unpack_from('<H',b,i)[0]
def num(b,i):return unpack_from('<I',b,i)[0]
def long(b,i):return unpack_from('<Q',b,i)[0]
def chunks(buf):
    j=0
    while j<len(buf):
        length=num(buf,j)
        j+=4
        assert j+length<=len(buf)
        yield buf[j:j+length]
        j+=length
    assert j==len(buf)
def single(b):
    item,=chunks(b)
    return item

def verify(raw):
    assert raw[-22:-18]==b'PK\x05\x06'
    directory=num(raw,len(raw)-6)
    assert raw[directory:directory+4]==b'PK\x01\x02'
    assert directory+num(raw,len(raw)-10)==len(raw)-22
    assert raw[directory-16:directory]==b'APK Sig Block 42'
    sz=long(raw,directory-24)
    start=directory-sz-8
    assert long(raw,start)==sz
    assert long(raw,start+8)==sz-32
    assert num(raw,start+16)==0x7109871a
    signed,sigs,pub=chunks(single(single(raw[start+20:directory-24])))
    digests,certs,attrs=chunks(signed)
    assert not attrs
    key=serialization.load_der_public_key(pub)
    cert=x509.load_der_x509_certificate(single(certs))
    assert cert.public_key().public_numbers()==key.public_numbers()
    sig=single(sigs);digest=single(digests)
    assert num(sig,0)==num(digest,0)==0x0103
    key.verify(single(sig[4:]),signed,padding.PKCS1v15(),hashes.SHA256())
    key.verify(cert.signature,cert.tbs_certificate_bytes,padding.PKCS1v15(),hashes.SHA256())
    out=[]
    for section in (raw[:start],raw[directory:-22],raw[-22:-6]+pack('<I',start)+raw[-2:]):
        src=io.BytesIO(section)
        while piece:=src.read(1048576):
            out.append(sha256(pack('<BI',165,len(piece))+piece).digest())
    assert sha256(pack('<BI',90,len(out))+b''.join(out)).digest()==single(digest[4:])
    print('APK v2 digest and signature verified. Certificate',cert.fingerprint(hashes.SHA256()).hex())

def nodes(data):
    pos=0
    while pos<len(data):
        code,head,sz=unpack_from('<HHI',data,pos)
        assert sz>=head>=8 and pos+sz<=len(data) and not sz%4
        yield code,data[pos:pos+sz]
        pos+=sz
    assert pos==len(data)
def words(data):
    arr=[]
    for i in range(num(data,8)):
        o=num(data,20)+num(data,28+i*4)
        l=data[o+1]
        assert l==data[o] and data[o+l+2]==0
        arr.append(data[o+2:o+l+2].decode())
    return arr
def check_manifest(data):
    (code,root),=nodes(data);assert code==3
    names=[];parents=[];vals={};events=[]
    for tag,block in nodes(root[8:]):
        if tag==1:names=words(block)
        if tag==0x180:ids={names[(n-8)//4]:num(block,n) for n in range(8,len(block),4)}
        if tag==0x102:
            name=names[num(block,20)];parents.append(name);events.append(name)
            assert short(block,24)==short(block,26)==20
            for i in range(short(block,28)):
                off=36+i*20
                k=names[num(block,off+4)]
                typ=block[off+15]
                v=num(block,off+16)
                if k!='package':
                    assert names[num(block,off)]=='http://schemas.android.com/apk/res/android'
                    assert ids[k]
                vals[name,k]=names[v] if typ==3 else v
        if tag==0x103:assert parents.pop()==names[num(block,20)]
    assert not parents and events==['manifest','uses-sdk','application','activity','intent-filter','action','category']
    assert vals['manifest','package']=='com.fepmods.mobile.preview'
    assert vals['application','icon']==0x7f010000 and vals['application','label']=='FEP Mobile'
    assert vals['application','allowBackup']==0 and vals['application','usesCleartextTraffic']==0
    assert vals['uses-sdk','minSdkVersion']==28 and vals['uses-sdk','targetSdkVersion']==34
    assert vals['activity','name']==vals['manifest','package']+'.MainActivity'
    assert vals['activity','exported']==0xffffffff and vals['action','name']=='android.intent.action.MAIN'
    assert vals['category','name']=='android.intent.category.LAUNCHER'
    print('Manifest and launcher activity verified. No uses-permission entries')
def check_table(data):
    (code,root),=nodes(data);assert code==2
    (_,files),(pkg,d)=nodes(root[12:])
    assert pkg==0x200 and num(d,8)==0x7f
    assert d[12:268].decode('utf-16le').strip('\x00')=='com.fepmods.mobile.preview'
    (_,types),(_,keys),(spec,spec_data),(kind,t)=nodes(d[short(d,2):])
    assert words(types)==['drawable'] and words(keys)==['fep']
    assert spec==0x202 and kind==0x201 and t[8]==1 and num(t,12)==1
    entry=num(t,16)+num(t,short(t,2))
    assert short(t,entry)==8 and t[entry+11]==3
    assert words(files)[num(t,entry+12)]=='res/drawable-nodpi/fep.png'
    print('Icon table verified')

def check_dex(d):
    assert d[:8]==b'dex\n035\x00' and num(d,8)==adler32(d[12:])&0xffffffff
    assert d[12:32]==sha1(d[32:]).digest()
    assert num(d,32)==len(d) and num(d,36)==112 and num(d,40)==0x12345678
    assert num(d,104)+num(d,108)==len(d)
    m=num(d,52)
    blocks=[unpack_from('<HHII',d,m+4+12*i) for i in range(num(d,m))]
    assert [b[3] for b in blocks]==sorted(b[3] for b in blocks)
    assert blocks[-1]==(0x1000,0,1,m)
    def leb(o):
        x=0
        for ix in range(5):
            n=d[o+ix];x|=(n&127)<<(ix*7)
            if n<128:return x,o+ix+1
        raise ValueError('bad uleb')
    def array(i,step):return [num(d,i+4)+j*step for j in range(num(d,i))]
    def word(o):
        n,j=leb(o)
        assert not d[j+n]
        return d[j:j+n].decode('ascii')
    texts=[word(num(d,i)) for i in array(56,4)]
    types=[texts[num(d,i)] for i in array(64,4)]
    assert texts==sorted(set(texts)) and types==sorted(set(types))
    protos=[]
    for i in array(72,12):
        o=num(d,i+8)
        args=tuple(short(d,o+4+2*j) for j in range(num(d,o))) if o else ()
        p=(num(d,i+4),args);protos.append(p)
        assert texts[num(d,i)]==''.join(types[x][0] for x in (p[0],*args))
    assert protos==sorted(set(protos))
    methods=[(short(d,i),num(d,i+4),short(d,i+2)) for i in array(88,8)]
    assert methods==sorted(set(methods))
    seen=[];calls=set()
    for pos in array(96,32):
        ci=num(d,pos);p=num(d,pos+24)
        assert types[ci].startswith('Lcom/fepmods/mobile/preview/')
        numbers=[]
        for _ in range(4):
            n,p=leb(p);numbers.append(n)
        assert numbers[0]==0
        for _ in range(numbers[1]):
            f,p=leb(p);access,p=leb(p)
            assert f==0 and access==2
        for count in numbers[2:]:
            mi=0
            for _ in range(count):
                diff,p=leb(p);mi+=diff;flags,p=leb(p);addr,p=leb(p)
                cls,ix,proto=methods[mi]
                assert cls==ci and addr%4==0
                seen.append(texts[ix])
                regs,ins,outs,tries,dbg,n=unpack_from('<4H2I',d,addr)
                assert regs>=ins==1+len(protos[proto][1]) and not tries and not dbg
                code=unpack_from('<'+'H'*n,d,addr+16)
                pc=0;labels=set();branches=set()
                while pc<n:
                    labels.add(pc)
                    op=code[pc]&255
                    width={0x0a:1,0x0c:1,0x0e:1,0x0f:1,0x12:1,0x14:3,0x1a:2,0x22:2,0x38:2,0x54:2,0x5b:2,0x6e:3,0x6f:3,0x70:3,0x71:3}[op]
                    if op==0x38:branches.add(pc+code[pc+1])
                    if op>=0x6e:
                        mt,ms,mp=methods[code[pc+1]]
                        calls.add(texts[ms]);argc=code[pc]>>12
                        assert argc<=outs and argc==len(protos[mp][1])+(op!=0x71)
                        assert all(((code[pc+2]>>(4*k))&15)<regs for k in range(argc))
                    elif op in (0x54,0x5b):
                        assert not code[pc+1] and max((code[pc]>>8)&15,code[pc]>>12)<regs
                    elif op==0x1a:assert code[pc+1]<len(texts)
                    elif op==0x22:assert code[pc+1]<len(types)
                    pc+=width
                assert pc==n and not branches-labels and op in (14,15)
    assert sorted(seen)==['<init>','<init>','onBackPressed','onCreate','onJsPrompt']
    assert {'setDomStorageEnabled','loadUrl','setBlockNetworkLoads','setContentView','createChooser'}<=calls
    assert 'addJavascriptInterface' not in calls
    print('DEX checksum, identifiers, classes, code boundaries and invoke registers verified')

if __name__=='__main__':
    file=Path('dist/FEP-Mobile-1.0-beta.apk')
    raw=file.read_bytes()
    verify(raw)
    with ZipFile(file) as z:
        assert len(z.infolist())==5 and not z.testzip()
        for e in z.infolist():
            if e.compress_type==ZIP_STORED:
                p=e.header_offset
                assert (p+30+short(raw,p+26)+short(raw,p+28))%4==0
        check_manifest(z.read('AndroidManifest.xml'))
        check_table(z.read('resources.arsc'))
        check_dex(z.read('classes.dex'))
        assert z.read('res/drawable-nodpi/fep.png').startswith(b'\x89PNG')
        html=Path('dist/FEP-Mobile.html').read_bytes()
        assert z.read('assets/index.html')==html.replace(b'const apk=false;',b'const apk=true;')
    print('Aligned entries, asset equality and zip CRC verified')

