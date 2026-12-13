from pathlib import Path
import tempfile, subprocess, sys, os, json
root=Path(__file__).resolve().parent.parent
script=(root/'WorkHelper.lua').read_bytes()
old=(Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else b"script_name('Work Helper by FEP mods')\nscript_author('feplab Corporation')\nscript_version('2.1.0')\n")
mock=root/'build/simulate'
subprocess.run(['gcc','-fshort-wchar','-no-pie','-Wl,-z,noexecstack','src/mock-win.c','build/setup.o','build/package.o','-o',mock],cwd=root,check=True)
paths={'root':'C:/Arizona Games/bin/arizona','games':'C:/Games/Arizona Games/bin/arizona',
       'russian':'C:/Игры/Arizona RP/bin/arizona','programfiles':'C:/Program Files/Arizona Games Launcher/bin/arizona',
       'x86':'C:/Program Files (x86)/Arizona Games/bin/arizona','local':'C:/Users/Иван/AppData/Local/Programs/Arizona Games Launcher/bin/arizona',
       'profile':'C:/Users/Иван/Games/Arizona RP/bin/arizona','standalone':'C:/Arizona Games/arizona',
       'two':'D:/Games/Arizona RP/bin/arizona', 'launcherroot':'C:/Games/Arizona Games Launcher',
       'customname':'C:/Games/Моя Аризона/bin/arizona','customtop':'C:/Сборка 2026/bin/arizona','plugin':'C:/Arizona/bin/arizona','missingml':'C:/Arizona/bin/arizona',
       'protected':'C:/Program Files/Arizona/bin/arizona','noasi':'C:/Arizona/bin/arizona'}
custom='settings escaped jsonslash saved samp drag dragbin dragexe browse alternative beside'.split()
cases=list(paths)+custom+' new upgrade multiple unrelated cancel denied short rollback second copyfail corrupt symlink readlock locked retry transient full identical collision priority long unknown'.split()
failures=['unrelated','denied','short','rollback','second','copyfail','corrupt','symlink','readlock','locked','full']
for case in cases:
    with tempfile.TemporaryDirectory() as work:
        wk=Path(work)
        normal='C:/Games/Arizona RP/bin/arizona'
        gp=paths.get(case,'C:/Мои сборки/Игра 7/bin/arizona' if case in custom else normal)
        if case=='long':gp='C:/Игры/'+('custom'*25)+'/'+('test'*30)+'/bin/arizona'
        if case=='unknown':gp='C:/Example'
        game=wk/gp;ml=game/'moonloader'
        game.mkdir(parents=True)
        if case=='plugin':
            (game/'plugins').mkdir();(game/'plugins/moonloader.asi').touch()
        elif case not in ('noasi','unknown'):(game/'moonloader.asi').touch()
        if case!='unknown':(game/'arizona.asi').touch()
        (game/'gta_sa.exe').touch()
        cfg=ml/'config/WorkHelper.json'
        if case!='missingml':
            cfg.parent.mkdir(parents=True)
            cfg.write_bytes(b'{"goal":1234567}')
            (ml/'example.lua').write_bytes(b"script_name('Other')")
        target=ml/'WorkHelper.lua'
        if case=='unrelated':target.write_bytes(b'-- user script')
        elif case=='symlink':target.symlink_to(ml/'example.lua')
        elif case=='identical':target.write_bytes(script)
        elif case not in ('new','missingml','unknown'):target.write_bytes(old)
        dup=ml/'Копия WorkHelper (1).lua'
        if case in ['multiple','second','rollback','corrupt']:dup.write_bytes(old+b'\n-- other\n')
        if case=='collision':(game/'FEP-WorkHelper-Backups/20261212-175021000-101').mkdir(parents=True)
        env={k:v for k,v in os.environ.items() if k not in ('SAVED','SAMP','DRAG','BROWSE')}
        env['EXE_PATH']='C:/Users/Иван/Downloads/Setup.exe'
        if case=='beside':env['EXE_PATH']=gp+'/Setup.exe'
        if case in ('saved','long'):env['SAVED']=gp
        if case=='samp':env['SAMP']=gp+'/gta_sa.exe'
        if case in ('settings','escaped','jsonslash'):
            p=wk/'C:/Users/Иван/AppData/Roaming/arizona-launcher/settings.json'
            p.parent.mkdir(parents=True)
            hint=str(Path(gp).parent.parent)
            if case!='jsonslash':hint=hint.replace('/','\\')
            p.write_text(json.dumps({'arizona':{'gamePath':hint},'notPath':'do-not-show','stale':'C:\\OldGame','network':'\\\\server\\share'},ensure_ascii=(case=='escaped')),encoding='utf-8-sig')
        if case=='drag':env['DRAG']=gp+'/moonloader'
        if case=='dragbin':env['DRAG']=str(Path(gp).parent)
        if case=='dragexe':env['DRAG']=gp+'/gta_sa.exe'
        if case in ('browse','alternative'):env['BROWSE']=gp+'/moonloader'
        if case in ('alternative','priority'):
            other=wk/'C:/Arizona Games/bin/arizona'
            (other/'moonloader').mkdir(parents=True);(other/'moonloader.asi').touch()
        before={p.name:p.read_bytes() for p in ml.glob('*.lua')}
        run=subprocess.run([mock,case],env=env,cwd=wk,text=True,stdout=subprocess.PIPE,timeout=8)
        out=run.stdout
        success=case not in failures+['cancel','unknown']
        assert run.returncode==(1 if case in failures else 0),(case,out,run.returncode)
        assert ('MANUAL SELECT' in out)==(case in ('alternative','browse','unknown')),(case,out)
        assert 'закрой игру' not in out.lower() and 'do-not-show' not in out
        if case!='missingml':
            assert cfg.read_bytes()==b'{"goal":1234567}' and (ml/'example.lua').read_bytes()==b"script_name('Other')"
        assert not list(ml.glob('*.tmp'))
        if success:
            assert target.read_bytes()==script and not dup.exists(),(case,out)
            assert 'SAVED '+gp in out,(case,out)
            if case=='identical':
                assert 'уже стоит' in out and not (game/'FEP-WorkHelper-Backups').exists()
            else:
                bk=(ml if case=='protected' else game)/'FEP-WorkHelper-Backups'
                backup=sorted(bk.iterdir())[-1]
                if case!='missingml':assert (backup/'WorkHelper.json').read_bytes()==cfg.read_bytes()
                for name,data in before.items():
                    if name!='example.lua':
                        assert (backup/(name+('.bak' if case=='protected' else ''))).read_bytes()==data
        else:
            assert before=={p.name:p.read_bytes() for p in ml.glob('*.lua')},case
            assert 'SAVED ' not in out
        if case in ('denied','copyfail','retry'):assert 'Код Windows 5' in out and gp in out,(case,out)
        if case in ('locked','readlock'):assert 'Код Windows 32' in out and 'занят' in out and gp in out
        if case=='full':assert 'Код Windows 112' in out
        if case in ('alternative','priority'):assert not (other/'moonloader/WorkHelper.lua').exists()
        print('PASS',case)
# Windows 11 / single drive / real path from the failure report.
for case in ('uacaccept','uacno','uaccancel','uacfail','uacdenyagain','uacbadtoken','uacgone','uacnew','uacnormal'):
    with tempfile.TemporaryDirectory() as work:
        wk=Path(work)
        gp='C:/Program Files/Arizona Games Launcher/bin/arizona'
        game=wk/gp;ml=game/'moonloader'
        (ml/'config').mkdir(parents=True)
        for marker in ('moonloader.asi','arizona.asi','gta_sa.exe'):(game/marker).touch()
        cfg=ml/'config/WorkHelper.json'
        cfg.write_bytes(b'{"goal":1234567}')
        foreign={ml/'Hospital Helper.lua':b'script_name("Hospital Helper")',
                 ml/'autoad v3.1.lua':b"script_version('3.1.2')",
                 ml/'config/autoad.json':b'{"configs":[]}',
                 ml/'Hospital Helper/Settings.json':b'{"price":{"heal":42000}}'}
        for name,value in foreign.items():
            name.parent.mkdir(parents=True,exist_ok=True)
            name.write_bytes(value)
        target=ml/'WorkHelper.lua'
        if case!='uacnew':target.write_bytes(old)
        env={k:v for k,v in os.environ.items() if k not in ('SAVED','SAMP','DRAG','BROWSE','CONFIRM_DIR')}
        env['EXE_PATH']='C:/Users/Иван/Downloads/WorkHelper-Setup.exe'
        def test():
            return subprocess.run([mock,case],env=env,cwd=wk,text=True,stdout=subprocess.PIPE,timeout=8)
        first=test();out=first.stdout
        assert 'MANUAL SELECT' not in out and gp in out,(case,out)
        if case=='uacnormal':
            assert 'UAC HANDOFF' not in out and first.returncode==0
        else:
            assert 'права администратора' in out and 'SAVED ' not in out and not list(ml.glob('*.tmp')),(case,out)
            if case!='uacnew':assert target.read_bytes()==old
            else:assert not target.exists()
            if case=='uacno':
                assert first.returncode==1 and 'UAC HANDOFF' not in out
            else:
                token='UAC HANDOFF --confirm-write "'+gp+'"'
                assert out.count(token)==1,(case,out)
                if case=='uaccancel':
                    assert 'отменён' in out and first.returncode==1
                elif case=='uacfail':
                    assert 'Windows не запустила' in out and first.returncode==1
                else:
                    assert first.returncode==0
                    env['CONFIRM_DIR']=gp if case!='uacgone' else gp+'-missing'
                    second=test()
                    assert 'UAC HANDOFF' not in second.stdout and 'MANUAL SELECT' not in second.stdout
                    if case in ('uacbadtoken','uacgone','uacdenyagain'):
                        assert second.returncode==1 and target.read_bytes()==old,(case,second.stdout)
                    else:
                        assert second.returncode==0 and 'SAVED '+gp in second.stdout,(case,second.stdout)
        if case in ('uacaccept','uacnew','uacnormal'):
            assert target.read_bytes()==script
            backup=next((game/'FEP-WorkHelper-Backups').iterdir())
            assert (backup/'WorkHelper.json').read_bytes()==cfg.read_bytes()
            if case!='uacnew':assert (backup/'WorkHelper.lua').read_bytes()==old
        assert cfg.read_bytes()==b'{"goal":1234567}'
        assert all(name.read_bytes()==value for name,value in foreign.items()),case
        print('PASS',case)
print(len(cases)+9,'installer scenarios passed')
