from ctypes import *
import json
L=CDLL('liblua5.4.so.0')
v=c_void_p; i=c_int; s=c_char_p; z=c_size_t
cb=CFUNCTYPE(i,v)
def fun(name,ret,*args):
    f=getattr(L,'lua'+name);f.argtypes=args;f.restype=ret;return f
new=fun('L_newstate',v);init=fun('L_openlibs',None,v);end=fun('_close',None,v)
load=fun('L_loadstring',i,v,s);execute=fun('_pcallk',i,v,i,i,i,c_longlong,v)
pushc=fun('_pushcclosure',None,v,cb,i);setglobal=fun('_setglobal',None,v,s)
kind=fun('_type',i,v,i);isint=fun('_isinteger',i,v,i);boolean=fun('_toboolean',i,v,i)
toint=fun('_tointegerx',c_longlong,v,i,v);tonum=fun('_tonumberx',c_double,v,i,v);tochars=fun('_tolstring',v,v,i,POINTER(z))
nxt=fun('_next',i,v,i);pushtab=fun('_createtable',None,v,i,i);settable=fun('_settable',None,v,i)
pushnil=fun('_pushnil',None,v);pushint=fun('_pushinteger',None,v,c_longlong);pushnum=fun('_pushnumber',None,v,c_double)
pushbool=fun('_pushboolean',None,v,i);pushstr=fun('_pushlstring',v,v,s,z);settop=fun('_settop',None,v,i);absolute=fun('_absindex',i,v,i)
def get(l,idx):
    ty=kind(l,idx)
    if ty==0:return None
    if ty==1:return bool(boolean(l,idx))
    if ty==3:return toint(l,idx,None) if isint(l,idx) else tonum(l,idx,None)
    if ty==4:
        size=z(0);p=tochars(l,idx,byref(size));return string_at(p,size.value).decode('utf-8')
    if ty==5:
        idx=absolute(l,idx);a={};pushnil(l)
        while nxt(l,idx):
            k=get(l,-2);a[k]=get(l,-1);settop(l,-2)
        if a and set(a)==set(range(1,len(a)+1)):return [a[j] for j in range(1,len(a)+1)]
        return a
    raise TypeError(ty)
def push(l,o):
    if o is None:pushnil(l)
    elif isinstance(o,str):
        b=o.encode('utf-8');pushstr(l,b,len(b))
    elif isinstance(o,bool):pushbool(l,o)
    elif isinstance(o,int):pushint(l,o)
    elif isinstance(o,float):pushnum(l,o)
    elif isinstance(o,(list,dict)):
        pushtab(l,0,0)
        for k,r in (enumerate(o,1) if isinstance(o,list) else o.items()):
            push(l,k);push(l,r);settable(l,-3)
    else: raise TypeError(type(o))
@cb
def encode(l):
    push(l,json.dumps(get(l,1),ensure_ascii=False,allow_nan=False));return 1
@cb
def decode(l):
    try:obj=json.loads(get(l,1))
    except (ValueError,TypeError):obj=None
    push(l,obj);return 1
l=new();init(l)
for name,fn in [(b'encodeJson',encode),(b'decodeJson',decode)]:
    pushc(l,fn,0);setglobal(l,name)
assert not load(l,b"dofile('tests/test.lua.txt')")
rc=execute(l,0,0,0,0,None)
if rc:print('ERROR',get(l,-1))
end(l)
assert rc==0
