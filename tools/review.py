"""Create a readable, non-installable view of the standalone MoonLoader file."""
import argparse
import hashlib
from pathlib import Path
import re
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'WorkHelper.lua'
VIEW = ROOT / 'docs' / 'WorkHelper.lua.txt'


def png_literal(block):
    """Only allow quoted byte strings, never expressions, in the omitted lines."""
    pieces = []
    lines = block.strip('\n').split('\n')
    for index, line in enumerate(lines):
        match = re.fullmatch(r' +"((?:[^"\\\r\n]|\\[0-9]{3})*)"([,]?)', line)
        if not match or bool(match[2]) != (index + 1 < len(lines)):
            raise ValueError('Non-literal in image data')
        pieces.append(re.sub(rb'\\([0-9]{3})', lambda m: bytes([int(m[1])]),
                             match[1].encode('ascii')))
    data = b''.join(pieces)
    if not data.startswith(b'\x89PNG\r\n\x1a\n'):
        raise ValueError('Missing PNG header')
    at = 8
    while at < len(data):
        size, kind = struct.unpack_from('>I4s', data, at)
        end = at + 8 + size
        crc, = struct.unpack_from('>I', data, end)
        if zlib.crc32(data[at+4:end]) != crc:
            raise ValueError('Bad PNG chunk')
        at = end + 4
        if kind == b'IEND' and size == 0 and at == len(data):
            return len(data)
    raise ValueError('Missing PNG end')


def render(raw):
    text = raw.decode('utf-8')
    tables = {'ArchiveMarket.catalog = ': 'Каталог',
              'ArchiveMarket.plans = {sell = ': 'Продажа', ', buy = ': 'Покупка'}
    for prefix, label in tables.items():
        marker = prefix + '[====[\n'
        if text.count(marker) != 1:
            raise ValueError('Missing or duplicated table ' + label)
        start = text.index(marker) + len(marker)
        end = text.index(']====]', start)
        count = len(text[start:end].splitlines())
        text = text[:start] + f'    {label} · пропущено строк данных — {count}\n' + text[end:]
    for marker, ending, label in [
        ('local raw=table.concat({\n', '})', 'Логотип'),
        ("UI.pro.art.readTexture('cards',table.concat({\n", '\n        }))', 'Карточки'),
        ("UI.pro.art.readTexture('sky',table.concat({\n", '\n        }))', 'Панорама'),
    ]:
        if text.count(marker) != 1:
            raise ValueError('Missing or duplicated image ' + label)
        start = text.index(marker) + len(marker)
        end = text.index(ending, start)
        length = png_literal(text[start:end])
        text = text[:start] + f'            --[[{label} · PNG · {length} байт]]' + text[end:]
    head = ('-- Версия для чтения. Для игры скачай WorkHelper.lua из релиза.\n'
            '-- tools/review.py пропускает только три таблицы рынка и три изображения PNG.\n'
            f'-- SHA-256 полного файла WorkHelper.lua  {hashlib.sha256(raw).hexdigest()}\n\n')
    return (head + text).encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate the documentation view')
    args = parser.parse_args()
    rendered = render(SCRIPT.read_bytes())
    if args.write:
        VIEW.write_bytes(rendered)
    if not VIEW.is_file() or VIEW.read_bytes() != rendered:
        raise SystemExit('Lua view is outdated. Run python3 tools/review.py --write')
    print('PASS Lua source view matches WorkHelper.lua, including its SHA-256')


if __name__ == '__main__':
    main()
