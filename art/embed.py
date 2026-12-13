"""Re-embed the two locally generated PNG atlases in the standalone Lua file."""
from pathlib import Path
import struct
import os

script = Path('WorkHelper.lua')
source = script.read_bytes().decode('utf-8')
newline = '\r\n' if '\r\n' in source else '\n'
for key, dim in (('cards',(640,640)),('sky',(960,468))):
    data = Path('build',key+'.png').read_bytes()
    assert data.startswith(b'\x89PNG\r\n\x1a\n') and data[-8:-4]==b'IEND'
    assert struct.unpack_from('>II',data,16)==dim, 'Unexpected '+key+' dimensions'
    mark = "        UI.pro.art.readTexture('"+key+"',table.concat({"+newline
    assert source.count(mark)==1
    begin = source.index(mark)+len(mark)
    end = source.index(newline+'        }))',begin)
    def quote(chunk):
        return '            "'+''.join(chr(b) if 32<=b<=126 and b not in (34,92) else '\\%03d'%b for b in chunk)+'"'
    payload = (','+newline).join(quote(data[i:i+768]) for i in range(0,len(data),768))
    source = source[:begin]+payload+source[end:]
new = script.with_suffix('.lua.pending')
with new.open('xb') as f:
    f.write(source.encode('utf-8'))
os.replace(new, script)
print('Embedded both galleries.')
