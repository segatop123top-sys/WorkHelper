"""Small DEX 035 assembler for the two local UI classes in android/MainActivity.java.
All external methods, types, constants and executable instructions are listed here.
No Java compiler or network required. Only 32-bit and reference arguments are used.
"""
from struct import pack
from hashlib import sha1
from zlib import adler32

def h(*v):return pack('<'+'H'*len(v),*v)
def w(*v):return pack('<'+'I'*len(v),*v)
def u(n):
    assert n>=0
    return bytes([(n&127)|128])+u(n>>7) if n>=128 else bytes([n])

main='Lcom/fepmods/mobile/preview/MainActivity;'
share='Lcom/fepmods/mobile/preview/ShareChrome;'
activity='Landroid/app/Activity;'
context='Landroid/content/Context;'
bundle='Landroid/os/Bundle;'
view='Landroid/view/View;'
web='Landroid/webkit/WebView;'
prefs='Landroid/webkit/WebSettings;'
chrome='Landroid/webkit/WebChromeClient;'
prompt='Landroid/webkit/JsPromptResult;'
result='Landroid/webkit/JsResult;'
string='Ljava/lang/String;'
obj='Ljava/lang/Object;'
seq='Ljava/lang/CharSequence;'
intent='Landroid/content/Intent;'
V='V'
B='Z'
I='I'
page='file:///android_asset/index.html'

parents={main:activity,share:chrome}
field=(main,'browser',web)

def call(kind,owner,name,ret,args,regs):
    assert len(regs)==len(args)+(kind!='static')
    return ('invoke',kind,(owner,name,(ret,tuple(args))),tuple(regs))
def ctor(t,r):
    return call('direct',t,'<init>',V,(),[r])
def virt(t,name,ret,args,*regs):
    return call('virtual',t,name,ret,args,regs)
def supercall(name,args,*regs):
    return call('super',activity,name,V,args,regs)
def code():
    # tuple key = defining class, name, (return type, parameter types)
    # value = access, total registers, instruction sequence
    return {
     (main,'<init>',(V,())):(0x10001,1,[ctor(activity,0),('return',)]),
     (share,'<init>',(V,())):(0x10001,1,[ctor(chrome,0),('return',)]),
     (main,'onCreate',(V,(bundle,))):(4,6,[
        supercall('onCreate',[bundle],4,5),
        ('new',0,web),call('direct',web,'<init>',V,[context],[0,4]),('iput',0,4),
        ('int',1,0xff101015),virt(web,'setBackgroundColor',V,[I],0,1),
        virt(web,'getSettings',prefs,[],0),('object',1),
        ('small',2,0),virt(prefs,'setAllowFileAccess',V,[B],1,2),virt(prefs,'setAllowContentAccess',V,[B],1,2),
        ('small',2,1),virt(prefs,'setBlockNetworkLoads',V,[B],1,2),virt(prefs,'setDomStorageEnabled',V,[B],1,2),
        virt(prefs,'setJavaScriptEnabled',V,[B],1,2),
        ('new',3,share),ctor(share,3),virt(web,'setWebChromeClient',V,[chrome],0,3),
        virt(activity,'setContentView',V,[view],4,0),
        ('str',2,page),virt(web,'loadUrl',V,[string],0,2),('return',)
     ]),
     (main,'onBackPressed',(V,())):(1,3,[
        ('iget',0,2),('zero',0,'exit'),virt(web,'canGoBack',B,[],0),('value',1),('zero',1,'exit'),
        virt(web,'goBack',V,[],0),('return',),('label','exit'),supercall('onBackPressed',[],2),('return',)
     ]),
     (share,'onJsPrompt',(B,(web,string,string,string,prompt))):(1,10,[
        # v4=this, v5=web, v6=origin, v7=message, v8=shared text, v9=result
        ('str',0,page),virt(string,'equals',B,[obj],0,6),('value',1),('zero',1,'deny'),
        ('str',0,'FEP_SHARE'),virt(string,'equals',B,[obj],0,7),('value',1),('zero',1,'deny'),('zero',8,'deny'),
        ('new',0,intent),('str',1,'android.intent.action.SEND'),call('direct',intent,'<init>',V,[string],[0,1]),
        ('str',1,'text/plain'),virt(intent,'setType',intent,[string],0,1),
        ('str',1,'android.intent.extra.TEXT'),virt(intent,'putExtra',intent,[string,string],0,1,8),
        ('str',1,'FEP Mobile'),call('static',intent,'createChooser',intent,[intent,seq],[0,1]),('object',2),
        ('int',1,0x10000000),virt(intent,'addFlags',intent,[I],2,1),
        virt(view,'getContext',context,[],5),('object',3),virt(context,'startActivity',V,[intent],3,2),
        ('str',0,'ok'),virt(prompt,'confirm',V,[string],9,0),('small',0,1),('bool',0),
        ('label','deny'),virt(result,'cancel',V,[],9),('small',0,1),('bool',0)
     ])
    }

def build():
    impl=code()
    ops=[i for _,_,body in impl.values() for i in body]
    methods=set(impl)|{x[2] for x in ops if x[0]=='invoke'}
    protos={q for a,b,q in methods}
    types={owner for owner,_,_ in methods}|{desc for r,p in protos for desc in (r,*p)}
    types=sorted(types)
    def shorty(proto):
        return ''.join(t[0] for t in (proto[0],*proto[1]))
    strs=sorted(set(types)|{m[1] for m in methods}|{shorty(p) for p in protos}|{field[1]}|{x[2] for x in ops if x[0]=='str'})
    assert all(x.isascii() and '\0' not in x for x in strs)
    st=strs.index
    ty=types.index
    protos=sorted(protos,key=lambda p:(ty(p[0]),[ty(t) for t in p[1]]))
    methods=sorted(methods,key=lambda m:(ty(m[0]),st(m[1]),protos.index(m[2])))
    classes=sorted(parents,key=ty)
    so=112
    to=so+4*len(strs)
    po=to+4*len(types)
    fo=po+12*len(protos)
    mo=fo+8
    co=mo+8*len(methods)
    data_at=co+32*len(classes)
    index=[(0,1,0),(1,len(strs),so),(2,len(types),to),(3,len(protos),po),(4,1,fo),(5,len(methods),mo),(6,len(classes),co)]
    out=bytearray(data_at)
    def align():
        out.extend(b'\0'*(-len(out)%4))
    def section(tag,count):index.append((tag,count,len(out)))
    def put(offset,data):out[offset:offset+len(data)]=data
    section(0x2002,len(strs))
    for j,s in enumerate(strs):
        put(so+4*j,w(len(out)));out.extend(u(len(s))+s.encode('ascii')+b'\0')
    put(to,b''.join(w(st(t)) for t in types))
    params={():0}
    align()
    section(0x1001,len(set(q for _,q in protos)-{()}))
    for j,p in enumerate(protos):
        r,q=p
        if q not in params:
            align();params[q]=len(out);out.extend(w(len(q))+h(*(ty(t) for t in q)))
        put(po+j*12,w(st(shorty(p)),ty(r),params[q]))
    put(fo,h(ty(main),ty(web))+w(st('browser')))
    for j,(t,name,proto) in enumerate(methods):
        put(mo+j*8,h(ty(t),protos.index(proto))+w(st(name)))
    align()
    section(0x2001,len(impl))
    codeOffsets={}
    for method in sorted(impl,key=methods.index):
        align()
        codeOffsets[method]=len(out)
        flags,registers,body=impl[method]
        units=[];fix=[];labels={};outs=0
        for item in body:
            op,*v=item
            if op=='invoke':
                kind,callee,regs=v
                outs=max(outs,len(regs))
                assert max(regs)<registers and len(regs)<=5
                a,b,c,d,e=(*regs,*([0]*(5-len(regs))))
                opcode={'virtual':0x6e,'super':0x6f,'direct':0x70,'static':0x71}[kind]
                units.extend([opcode|len(regs)<<12|e<<8,methods.index(callee),a|b<<4|c<<8|d<<12])
            elif op=='new':units.extend([0x22|v[0]<<8,ty(v[1])])
            elif op=='str':units.extend([0x1a|v[0]<<8,st(v[1])])
            elif op=='small':units.append(0x12|v[0]<<8|v[1]<<12)
            elif op=='int':units.extend([0x14|v[0]<<8,v[1]&65535,v[1]>>16])
            elif op in ('iget','iput'):units.extend([(0x54 if op=='iget' else 0x5b)|v[0]<<8|v[1]<<12,0])
            elif op=='return':units.append(0x0e)
            elif op in ('object','value','bool'):units.append({'object':0x0c,'value':10,'bool':0x0f}[op]|v[0]<<8)
            elif op=='zero':
                fix.append((len(units),v[1]));units.extend([0x38|v[0]<<8,0])
            elif op=='label':labels[v[0]]=len(units)
            else:raise ValueError(op)
        for loc,target in fix:units[loc+1]=labels[target]-loc
        out.extend(h(registers,1+len(method[2][1]),outs,0)+w(0,len(units))+h(*units))
    section(0x2000,len(classes))
    for j,t in enumerate(classes):
        put(co+j*32,w(ty(t),1,ty(parents[t]),0,0xffffffff,0,len(out),0))
        direct=[m for m in methods if m in impl and m[0]==t and m[1]=='<init>']
        virtual=[m for m in methods if m in impl and m[0]==t and m[1]!='<init>']
        out.extend(u(0)+u(int(t==main))+u(len(direct))+u(len(virtual)))
        if t==main:out.extend(u(0)+u(2))
        for group in (direct,virtual):
            prev=0
            for m in group:
                ix=methods.index(m)
                out.extend(u(ix-prev)+u(impl[m][0])+u(codeOffsets[m]));prev=ix
    align()
    mapAt=len(out);section(0x1000,1)
    out.extend(w(len(index))+b''.join(h(tag,0)+w(total,off) for tag,total,off in index))
    put(0,b'dex\n035\0')
    put(32,w(len(out),112,0x12345678,0,0,mapAt,len(strs),so,len(types),to,len(protos),po,1,fo,len(methods),mo,len(classes),co,len(out)-data_at,data_at))
    put(12,sha1(out[32:]).digest());put(8,w(adler32(out[12:])&0xffffffff))
    return bytes(out)

