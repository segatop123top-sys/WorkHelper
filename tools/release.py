"""Build, simulate and package WorkHelper on a clean Linux checkout."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from version import script_version


def run(*cmd):
    print('+', *cmd, flush=True)
    subprocess.run(cmd, check=True)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def provenance(sums):
    result = '\n## Как проверить сборку\n\n'
    repo = os.environ.get('GITHUB_REPOSITORY', '')
    commit = os.environ.get('GITHUB_SHA', '')
    run_id = os.environ.get('GITHUB_RUN_ID', '')
    if (re.fullmatch(r'[A-Za-z0-9._-]+/[A-Za-z0-9._-]+', repo)
            and re.fullmatch('[a-f0-9]{40}', commit) and run_id.isdecimal()):
        url = f'https://github.com/{repo}'
        source = f'{url}/blob/{commit}'
        result += (f'[Код Lua для чтения]({source}/docs/WorkHelper.lua.txt) · '
                   f'[Установщик на C]({source}/src/setup.c) · '
                   f'[Коммит `{commit[:8]}`]({url}/commit/{commit}) · '
                   f'[Журнал сборки]({url}/actions/runs/{run_id})\n\n')
    return (result + 'В папке загрузки выполни в PowerShell `Get-FileHash .\\WorkHelper-Setup.exe -Algorithm SHA256`. '
            'Сравни поле `Hash` со строкой установщика. Регистр букв не важен.\n\n'
            '~~~text\n' + sums + '~~~\n')


def notes(version):
    history = Path('CHANGELOG.md').read_text(encoding='utf-8')
    match = re.search(r'^## ' + re.escape(version) + r'[ \t]*\n(.+?)(?=^## |\Z)', history, re.M | re.S)
    section = match[1].strip() if match else 'Сборка WorkHelper ULTRA ' + version + '.'
    return ('## Что нового\n\n' + section + '\n\n'
            '## Установка\n\n'
            '- **WorkHelper-Setup.exe** для Windows x64 находит папку игры и сохраняет старую версию. '
            'У установщика нет цифровой подписи.\n'
            '- **WorkHelper.lua** для ручной установки в папку `moonloader`.\n'
            '- **WorkHelper.zip** содержит оба варианта, инструкцию и превью.\n\n'
            'Нужны MoonLoader и mimgui. Открой меню командой `/wh`, настрой оформление через `/whstyle`.\n\n'
            'Сборка прошла автоматические проверки в симуляции. Запуск в игровом клиенте в них не входит.\n')


def verify(file, version):
    script = Path('WorkHelper.lua').read_bytes()
    pe = file.read_bytes()
    if pe[:2] != b'MZ' or pe.count(script) != 1:
        raise ValueError('Windows installer or embedded script mismatch')
    start = struct.unpack_from('<I', pe, 60)[0]
    if pe[start:start+6] != b'PE\0\0\x64\x86' or struct.unpack_from('<H',pe,start+24)[0] != 0x20b:
        raise ValueError('Expected PE32+ x64')
    if version.encode('utf-16le') not in pe or b'asInvoker' not in pe:
        raise ValueError('Unexpected metadata or Windows manifest')
    table = subprocess.check_output(['objdump','-p',str(file)], text=True)
    for entry in Path('src/imports.def').read_text().splitlines()[1:]:
        if entry.strip():
            dll, name = entry.split('.')
            if name not in table.split('DLL Name: '+dll+'.dll')[1].split('DLL Name:')[0]:
                raise ValueError('Missing import ' + entry)


def package(version, exe):
    # A stable asset name keeps /releases/latest/download links usable across releases.
    with tempfile.TemporaryDirectory(dir='build') as temp:
        staging = Path(temp)
        for src, name in [(exe, 'WorkHelper-Setup.exe'), (Path('WorkHelper.lua'),'WorkHelper.lua')]:
            shutil.copyfile(src, staging / name)
        archive = staging / 'WorkHelper.zip'
        members = {'WorkHelper-Setup.exe': staging/'WorkHelper-Setup.exe',
                   'WorkHelper.lua': staging/'WorkHelper.lua', 'README_RU.txt': Path('README_RU.txt'),
                   'Preview/01-WorkHelper.png': Path('docs/main.png'),
                   'Preview/02-AutoAd.png': Path('docs/ads.png'),
                   'Preview/03-Hospital.png': Path('docs/clinic.png'),
                   'Preview/04-Patient.png': Path('docs/card.png'),
                   'Preview/05-Quick.png': Path('docs/quick.png'),
                   'Preview/06-Gauges.png': Path('docs/gauges.png'),
                   'Preview/07-Speedometer.png': Path('docs/drive.png'),
                   'Preview/08-Chat.png': Path('docs/chat.png'),
                   'VERSION.txt': Path('build/VERSION.txt')}
        (staging/'FILES.txt').write_text(
            ''.join(f'{digest(path)}  {name}\n' for name,path in sorted(members.items()) if name!='VERSION.txt'),encoding='ascii')
        members['SHA256SUMS.txt']=staging/'FILES.txt'
        members['VERSION.txt'].write_text(version + '\n')
        with zipfile.ZipFile(archive,'w') as z:
            for name, src in members.items():
                meta = zipfile.ZipInfo(name, (2026,1,1,0,0,0))
                meta.external_attr = 0o100644 << 16
                z.writestr(meta, src.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        with zipfile.ZipFile(archive) as z:
            if z.testzip() or any(z.read(name) != src.read_bytes() for name,src in members.items()):
                raise ValueError('Release archive did not round-trip')
        (staging/'FILES.txt').unlink()
        sums = ''.join(f'{digest(path)}  {path.name}\n' for path in sorted(staging.iterdir()))
        (staging/'SHA256SUMS.txt').write_text(sums, encoding='ascii')
        (staging/'notes.md').write_text(notes(version) + provenance(sums), encoding='utf-8')
        dist = Path('dist')
        dist.mkdir(exist_ok=True)
        for item in sorted(staging.iterdir()):
            os.replace(item, dist/item.name)
        print(sums)


def main():
    os.chdir(ROOT)
    parser = argparse.ArgumentParser()
    parser.add_argument('--tag',help='A release must match the Lua version exactly')
    args = parser.parse_args()
    version = script_version()
    if args.tag is not None and args.tag != 'v'+version:
        parser.error('Tag mismatch. Expected v'+version)
    os.environ['WH_VERSION'] = version
    if not shutil.which('luajit') and not shutil.which('texlua'):
        raise SystemExit('Install LuaJIT or texlua')
    if not os.getenv('WH_LD') and 'i386pep' not in subprocess.check_output(['ld','-V'],text=True):
        os.environ['WH_LD']='x86_64-w64-mingw32-ld'
    run(sys.executable, 'tools/review.py')
    run('sh','src/build.sh')
    exe = Path(f'WorkHelper-ULTRA-{version}-Setup.exe')
    verify(exe,version)
    run(shutil.which('luajit') or 'texlua', 'tests/test.lua.txt')
    run(sys.executable,'tests/real_json.py')
    run(sys.executable,'src/test_setup.py')
    package(version,exe)


if __name__ == '__main__':
    main()
