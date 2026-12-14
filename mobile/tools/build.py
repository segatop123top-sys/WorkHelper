"""Package the offline mobile client. Uses only Python, cryptography and project files."""
from pathlib import Path
from datetime import datetime,timezone
from io import BytesIO
from hashlib import sha256
from struct import pack,unpack_from
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED,ZIP_STORED
import sys
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import padding,rsa
from cryptography.x509.oid import NameOID
import resources,dex,mobile

def u32(v):return pack('<I',v)
def u64(v):return pack('<Q',v)
def length(data):return u32(len(data))+data
def jar(files):
    stream=BytesIO()
    with ZipFile(stream,'w',allowZip64=False) as archive:
        for name,data in files.items():
            info=ZipInfo(name,(2026,1,1,0,0,0))
            info.compress_type=ZIP_DEFLATED if name.startswith('assets/') else ZIP_STORED
            if info.compress_type==ZIP_STORED:
                pad=-(stream.tell()+30+len(name.encode()))%4
                if pad:
                    size=(pad-6)%4
                    info.extra=pack('<HH',0xd935,size+2)+pack('<H',4)+bytes(size)
            archive.writestr(info,data)
    return stream.getvalue()
def digest_sections(*parts):
    leaves=[]
    for section in parts:
        for start in range(0,len(section),1<<20):
            part=section[start:start+(1<<20)]
            leaves.append(sha256(b'\xa5'+length(part)).digest())
    return sha256(b'\x5a'+u32(len(leaves))+b''.join(leaves)).digest()
def signing_key():
    # A new disposable preview key is generated unless the developer supplies a key pair.
    if len(sys.argv)==3:
        key=serialization.load_pem_private_key(Path(sys.argv[1]).read_bytes(),None)
        cert=x509.load_pem_x509_certificate(Path(sys.argv[2]).read_bytes())
        assert isinstance(key,rsa.RSAPrivateKey) and key.key_size>=2048
        assert cert.public_key().public_numbers()==key.public_key().public_numbers()
        return key,cert
    assert len(sys.argv)==1
    key=rsa.generate_private_key(public_exponent=65537,key_size=3072)
    name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'FEP Mobile local preview')])
    cert=(x509.CertificateBuilder().subject_name(name).issuer_name(name)
        .public_key(key.public_key()).serial_number(x509.random_serial_number())
        .not_valid_before(datetime(2025,1,1,tzinfo=timezone.utc))
        .not_valid_after(datetime(2055,1,1,tzinfo=timezone.utc))
        .sign(key,hashes.SHA256()))
    return key,cert
def sign(raw,key,cert):
    # APK Signature Scheme v2, RSA/SHA-256 (algorithm 0x0103).
    eocd=raw[-22:];assert eocd[:4]==b'PK\x05\x06'
    off=unpack_from('<I',eocd,16)[0]
    prefix,central=raw[:off],raw[off:-22]
    digest=digest_sections(prefix,central,eocd)
    alg=u32(0x0103)
    der=serialization.Encoding.DER
    public=key.public_key().public_bytes(der,serialization.PublicFormat.SubjectPublicKeyInfo)
    signed=length(length(alg+length(digest)))+length(length(cert.public_bytes(der)))+length(b'')
    sig=key.sign(signed,padding.PKCS1v15(),hashes.SHA256())
    signer=length(signed)+length(length(alg+length(sig)))+length(public)
    entry=u32(0x7109871a)+length(length(signer))
    body=u64(len(entry))+entry
    size=u64(len(body)+24)
    block=size+body+size+b'APK Sig Block 42'
    return prefix+block+central+eocd[:16]+u32(off+len(block))+eocd[20:]
if __name__=='__main__':
    dest=Path('dist');dest.mkdir(exist_ok=True)
    (dest/'FEP-Mobile.html').write_bytes(mobile.build())
    files={'AndroidManifest.xml':resources.manifest(),'resources.arsc':resources.table(),
           resources.icon:Path('ui/logo.png').read_bytes(),'classes.dex':dex.build(),
           'assets/index.html':mobile.build(True)}
    key,cert=signing_key()
    apk=sign(jar(files),key,cert)
    (dest/'FEP-Mobile-1.0-beta.apk').write_bytes(apk)
    print('Preview APK bytes',len(apk))
    print('Certificate SHA256',cert.fingerprint(hashes.SHA256()).hex())
    print('APK SHA256',sha256(apk).hexdigest())

