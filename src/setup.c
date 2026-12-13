/* WorkHelper Installer. Freestanding, Unicode, x64 Windows GUI.
   Only the confirmed game folder is updated. HKCU stores the last successful path. */
#include "../build/version.h"
typedef unsigned int D;
typedef unsigned short H;
typedef __WCHAR_TYPE__ W;
typedef void *Handle;
typedef const W *Text;
typedef struct {H year,month,dow,day,hour,minute,second,ms;} Time;
typedef struct {D attr,times[6],hi,lo,res1,res2; W name[260],alt[14];} FindData;
typedef struct {Handle owner,root; W *display; Text title; D flags; Handle callback,lp; int image;} Browse;
#define INVALID ((Handle)(-1LL))
#define BAD 0xffffffffU
#define RLINK 1024
#define DIR 16
#define MAX_COPIES 32
#define MISSING 2
#define PATH_MISSING 3
#define IO_ERROR 1
#define MB_FAIL 0x10
#define MB_INFO 0x40
#define YESNO 4
#define CANCEL 2
#define YES 6
#define NO 7
#define CAP 1024
_Static_assert(sizeof(W)==2 && sizeof(FindData)==592 && sizeof(Browse)==64, "Windows ABI");
extern void ExitProcess(D);
extern D GetLastError(void);
extern D GetFileAttributesW(Text);
extern D GetEnvironmentVariableW(Text,W*,D);
extern D GetModuleFileNameW(Handle,W*,D);
extern D GetCurrentProcessId(void);
extern void GetLocalTime(Time*);
extern Handle CreateFileW(Text,D,D,Handle,D,D,Handle);
extern int ReadFile(Handle,void*,D,D*,Handle);
extern int WriteFile(Handle,const void*,D,D*,Handle);
extern int FlushFileBuffers(Handle);
extern int CloseHandle(Handle);
extern int CopyFileW(Text,Text,int);
extern int MoveFileW(Text,Text);
extern int DeleteFileW(Text);
extern int CreateDirectoryW(Text,Handle);
extern Handle FindFirstFileW(Text,FindData*);
extern int FindNextFileW(Handle,FindData*);
extern int FindClose(Handle);
extern int MessageBoxW(Handle,Text,Text,D);
extern Handle SHBrowseForFolderW(Browse*);
extern int SHGetPathFromIDListW(Handle,W*);
extern int OleInitialize(Handle);
extern void OleUninitialize(void);
extern void CoTaskMemFree(Handle);
extern const unsigned char package_start[];
extern const unsigned char package_end[];

extern D GetLogicalDrives(void);
extern D GetDriveTypeW(Text);
extern Text GetCommandLineW(void);
extern W **CommandLineToArgvW(Text,int*);
extern Handle LocalFree(Handle);
extern int MultiByteToWideChar(D,D,const char*,int,W*,int);
extern D FormatMessageW(D,Handle,D,D,W*,D,Handle);
extern void Sleep(D);
extern int RegGetValueW(Handle,Text,Text,D,D*,void*,D*);
extern int RegSetKeyValueW(Handle,Text,Text,D,const void*,D);
#define HKCU ((Handle)(long long)-2147483647)
#define MAX_JSON 262144
static const W title[]=L"WorkHelper ULTRA    |    Установщик " WH_VERSION L"";
static const W key[]=L"Software\\FEP mods\\WorkHelper";
static const W keyValue[]=L"GamePath";
static W root[CAP],ml[CAP],dest[CAP],temp[CAP],backup[CAP],base[CAP],files[MAX_COPIES][CAP],copies[MAX_COPIES][CAP];
static W path[CAP],path2[CAP],arg[CAP],buff[8192],display[CAP],stamp[80];
static unsigned char chunk[65536];
static D count;
static int needRestore,initMl,uncertain;
static FindData found;
static D len(Text s){ D n=0;while(s[n])n++;return n; }
static W lower(W c){return c>=65 && c<=90 ? c+32:c;}
static int equal(Text a,Text b){
    while(*a && lower(*a)==lower(*b)){a++;b++;}
    return !*a && !*b;
}
static void add(W *s,Text a){s+=len(s);while(*a)*s++=*a++;*s=0;}
static void set(W *s,Text a){if(s!=a){*s=0;add(s,a);}}
static void num(W *s,D n,D digits){
    W buf[16]; D k=0;
    do {buf[k++]=48+n%10;n/=10;} while(n || k<digits);
    s+=len(s);while(k)*s++=buf[--k];*s=0;
}
static int join(W *out,Text dir,Text item){
    D n=len(dir);
    if(!n || n+1+len(item)>=CAP){out[0]=0;return 0;}
    set(out,dir); if(dir[n-1]!=92)add(out,L"\\");add(out,item);return 1;
}
static int parent(W *str){
    D i=len(str);while(i && str[i-1]!=92)i--;
    if(i<2)return 0;
    str[(i==3 && str[1]==58)?i:i-1]=0;return 1;
}
static int folder(Text p){D a=GetFileAttributesW(p);return a!=BAD && (a&DIR) && !(a&RLINK);}
static int regular(Text p){D a=GetFileAttributesW(p);return a!=BAD && !(a&(DIR|RLINK));}
static int missingCode(D e){return e==MISSING || e==PATH_MISSING;}
static int alert(Text text,D flags){return MessageBoxW(0,text,title,flags);}
static int locked(D e){return e==32 || e==33;}
static Handle readFile(Text p){return CreateFileW(p,0x80000000u,7,0,3,128,0);}
static D problem;
static W failedPath[CAP],detail[CAP],step[512],osmsg[600];
static int fail(Text action,Text file,D code){
    set(step,action);set(failedPath,file);problem=code;detail[0]=0;return 0;
}
static int ioFail(Text action,Text file){D code=GetLastError();return fail(action,file,code);}
static int failLong(Text file){return fail(L"Слишком длинный путь",file,206);}
static int hasFile(Text dir,Text leaf){
    return join(path,dir,leaf) && regular(path);
}
static int localDrive(Text s){
    W c=lower(s[0]);
    if(c<'a'||c>'z'||s[1]!=':'||s[2]!='\\')return 0;
    W disk[4]={s[0],':','\\',0};
    D kind=GetDriveTypeW(disk);return kind==3 || kind==2;
}
static void normalize(W *s){
    D n=len(s);
    for(D i=0;i<n;++i)if(s[i]=='/')s[i]=92;
    while(n>3 && s[n-1]==92)s[--n]=0;
}
static int env(Text var,W *out){
    D n=GetEnvironmentVariableW(var,out,CAP);
    if(!n || n>=CAP)return 0;
    normalize(out);return localDrive(out);
}

/* Score verified candidates. A generic GTA installation without Arizona or
   WorkHelper markers can only be used through explicit user selection. */
static W candidate[CAP],sub[CAP],location[CAP],probedMl[CAP],preferred[CAP],provenance[180];
static int best;
static void probe(Text p,int priority,Text source,int manual){
    if(!p[0] || len(p)>CAP-135 || !folder(p) || !join(probedMl,p,L"moonloader"))return;
    D a=GetFileAttributesW(probedMl);
    int present=a!=BAD && (a&DIR) && !(a&RLINK);
    if(a!=BAD && !present)return;
    int asi=hasFile(p,L"moonloader.asi") || hasFile(p,L"plugins\\moonloader.asi");
    int arizona=hasFile(p,L"arizona.asi") || hasFile(p,L"arizona_configurator.asi");
    int gta=arizona || hasFile(p,L"gta_sa.exe") || hasFile(p,L"gta-sa.exe");
    int old=present && hasFile(probedMl,L"WorkHelper.lua");
    int log=present && hasFile(probedMl,L"moonloader.log");
    if(!asi && !(present && ((old && (gta || log || manual)) || (gta && log) || (manual && gta))))return;
    if(!present && !(asi && gta))return;
    if(!manual && !arizona && !old && priority<=2)return;
    int score=priority+old*25+asi*8+arizona*5+present*2;
    if(score<=best)return;
    best=score;set(root,p);set(ml,probedMl);set(provenance,source);
    join(dest,ml,L"WorkHelper.lua");
    initMl=!present;uncertain=!asi;
}
static void variants(Text p,int priority,Text source,int manual){
    if(!p[0] || len(p)>CAP-40 || !folder(p))return;
    probe(p,priority,source,manual);
    if(join(sub,p,L"bin\\arizona"))probe(sub,priority,source,manual);
    if(join(sub,p,L"arizona"))probe(sub,priority,source,manual);
}
static void hint(Text p,int priority,Text source,int manual){
    if(!p || !p[0] || len(p)>=CAP)return;
    set(location,p);normalize(location);
    if(!localDrive(location))return;
    if(regular(location)){
        if(!parent(location))return;
    }
    variants(location,priority,source,manual);
    D i=len(location);while(i && location[i-1]!=92)i--;
    if((equal(location+i,L"moonloader") || equal(location+i,L"config") || equal(location+i,L"lib")) && parent(location)){
        variants(location,priority,source,manual);
        if(parent(location))probe(location,priority,source,manual);
    }
}
static void common(Text p,int priority,Text source){
    if(!folder(p))return;
    static const W names[]=L"Arizona Games Launcher\0Arizona Games\0Arizona RP\0Arizona\0Arizona Online\0Arizona Launcher\0Arizona Role Play\0ArizonaGames\0ArizonaRP\0ARZ\0Аризона\0Аризона РП\0ArizonaRP Launcher\0";
    for(Text name=names;*name;name+=len(name)+1)
        if(join(candidate,p,name))variants(candidate,priority,source,0);
}
static void rootSearch(Text p){
    static const W containers[]=L"Games\0Игры\0Game\0Program Files\0Program Files (x86)\0Лаунчеры\0";
    static W box[CAP];
    common(p,6,L"Автопоиск на локальном диске");
    if(join(sub,p,L"bin\\arizona"))probe(sub,5,L"Папка bin на локальном диске",0);
    for(Text dir=containers;*dir;dir+=len(dir)+1){
        if(!join(box,p,dir) || !folder(box))continue;
        common(box,6,L"Автопоиск на локальном диске");
        if(join(sub,box,L"bin\\arizona"))probe(sub,5,L"Папка bin на локальном диске",0);
    }
}

/* Read only absolute local path hints in launcher settings. Do not retain or
   execute any setting. Support JSON UTF-8, escaped slashes and \uXXXX. */
static char bytes[MAX_JSON+1];
static W decoded[MAX_JSON+2],hintPath[CAP];
static int hexDigit(W ch){
    if(ch>='0' && ch<='9')return ch-'0';
    ch=lower(ch);return ch>='a' && ch<='f'?ch-'a'+10:-1;
}
static void launcherSettings(Text dir,Text file){
    if(!join(path,dir,file) || !regular(path))return;
    Handle f=readFile(path);if(f==INVALID)return;
    D size=0;int ok=ReadFile(f,bytes,MAX_JSON+1,&size,0);CloseHandle(f);
    if(!ok || size<4 || size>MAX_JSON)return;
    int n=MultiByteToWideChar(65001,8,bytes,(int)size,decoded,MAX_JSON);
    if(n<=0)return;
    decoded[n]=0;
    int used=0;
    for(int i=0;i<n && used<32;i++){
        if(decoded[i]!='"')continue;
        int valid=1;D j=0;
        for(++i;i<n && decoded[i]!='"';i++){
            W c=decoded[i];
            if(c==92){
                if(++i>=n){valid=0;break;}
                c=decoded[i];
                if(c=='u' && i+4<n){
                    c=0;
                    for(int t=0;t<4;t++){
                        int d=hexDigit(decoded[++i]);if(d<0){valid=0;d=0;}c=(W)(c*16+d);
                    }
                }else if(c!=92 && c!='/')valid=0;
            }
            if(c<32 || c=='*' || c=='?' || c=='|' || c=='"' || c=='<' || c=='>')valid=0;
            if(j<CAP-1)hintPath[j++]=c;else valid=0;
        }
        if(!valid || i==n || j<3 || hintPath[1]!=':')continue;
        hintPath[j]=0;normalize(hintPath);
        if(!localDrive(hintPath))continue;
        used++;
        hint(hintPath,17,L"Настройки лаунчера Arizona",0);
    }
}
/* One extra level for customized installation names, only when normal
   hints did not match. Never recurse and skip system, hidden and linked folders. */
static void customFolders(Text dir){
    static W mask[CAP],child[CAP];
    static FindData f;
    if(!folder(dir) || !join(mask,dir,L"*"))return;
    Handle search=FindFirstFileW(mask,&f);
    if(search==INVALID)return;
    D checked=0;
    do{
        if(!(f.attr&DIR) || (f.attr&(RLINK|2|4)))continue;
        if(*f.name=='.' || *f.name=='$' || equal(f.name,L"Windows") || equal(f.name,L"Users") ||
           equal(f.name,L"ProgramData") || equal(f.name,L"Recovery") || equal(f.name,L"System Volume Information"))continue;
        if(!join(child,dir,f.name))continue;
        variants(child,1,L"Поиск папки Arizona на локальном диске",0);
        if(best || ++checked>=100)break;
    }while(FindNextFileW(search,&f));
    FindClose(search);
}
static void fallbackSearch(D drives){
    static const W dirs[]=L"Games\0Игры\0Game\0";
    static W basePath[CAP];
    W disk[4]={'C',':','\\',0};
    for(D i=0;i<26 && !best;i++){
        if(!(drives&(1U<<i)))continue;
        disk[0]=(W)('A'+i);
        if(GetDriveTypeW(disk)!=3)continue;
        for(Text it=dirs;*it && !best;it+=len(it)+1)
            if(join(basePath,disk,it))customFolders(basePath);
        if(!best)customFolders(disk);
    }
}

static int autoLocate(void){
    best=0;
    D n=GetModuleFileNameW(0,arg,CAP);
    if(n && n<CAP && parent(arg))hint(arg,15,L"Рядом с установщиком",0);
    D size=sizeof(arg);
    if(RegGetValueW(HKCU,key,keyValue,2,0,arg,&size)==0 && size>=4 && size<=sizeof(arg)){
        arg[CAP-1]=0;hint(arg,19,L"Путь от предыдущей установки",0);
    }
    if(env(L"APPDATA",arg)){
        launcherSettings(arg,L"arizona-launcher\\settings.json");
        launcherSettings(arg,L"Arizona Games Launcher\\settings.json");
        launcherSettings(arg,L"arizona-launcher\\config.json");
    }
    if(env(L"LOCALAPPDATA",arg)){
        launcherSettings(arg,L"arizona-launcher\\settings.json");
        common(arg,11,L"Локальные данные пользователя");
        if(join(preferred,arg,L"Programs"))common(preferred,12,L"Программы пользователя");
        if(join(preferred,arg,L"SAMP\\Arizona"))variants(preferred,8,L"Локальные данные пользователя",0);
    }
    if(env(L"USERPROFILE",arg)){
        common(arg,9,L"Папка пользователя");
        if(join(preferred,arg,L"Games"))common(preferred,9,L"Игры пользователя");
        if(join(preferred,arg,L"Desktop"))common(preferred,8,L"Рабочий стол");
        if(join(preferred,arg,L"AppData\\Local\\Programs"))common(preferred,10,L"Программы пользователя");
    }
    if(env(L"ProgramFiles",arg))common(arg,8,L"Program Files");
    if(env(L"ProgramFiles(x86)",arg))common(arg,8,L"Program Files (x86)");
    size=sizeof(arg);
    if(RegGetValueW(HKCU,L"Software\\SAMP",L"gta_sa_exe",2,0,arg,&size)==0 && size>=4 && size<=sizeof(arg)){
        arg[CAP-1]=0;hint(arg,2,L"Путь SA-MP с файлами Arizona или WorkHelper",0);
    }
    D drives=GetLogicalDrives();
    W disk[4]={'C',':','\\',0};
    for(D i=0;i<26;i++){
        if(!(drives&(1U<<i)))continue;
        disk[0]=(W)('A'+i);
        if(GetDriveTypeW(disk)==3)rootSearch(disk);
    }
    if(!best)fallbackSearch(drives);
    return best>0;
}
static int selectPath(Text dir){
    best=0;
    hint(dir,100,L"Выбрано вручную",1);
    if(!best && len(dir)<CAP && localDrive(dir))common(dir,100,L"В выбранной папке");
    return best?1:-1;
}
static int browse(void){
    Browse b={0};b.display=display;b.flags=0x251;
    b.title=L"Укажи папку игры или moonloader. Путь можно вставить в поле внизу.";
    Handle id=SHBrowseForFolderW(&b);
    if(!id)return 0;
    int ok=SHGetPathFromIDListW(id,arg);CoTaskMemFree(id);
    return ok?selectPath(arg):-1;
}
/* Ordinary Windows elevation for an explicitly approved local install.
   Both invocations validate the destination; the second does not rediscover it.
   No command interpreter or external program is involved. */
typedef struct {
    D size,mask;
    Handle hwnd;
    Text verb,file,parameters,directory;
    int show;
    Handle instance,idList;
    Text className;
    Handle classKey;
    D hotKey;
    Handle icon,process;
} ShellInfo;
_Static_assert(sizeof(ShellInfo)==112 && __builtin_offsetof(ShellInfo,process)==104,"SHELLEXECUTEINFOW");
extern int ShellExecuteExW(ShellInfo *);
extern int IsUserAnAdmin(void);
static int adminAttempt;
static const W retryArg[]=L"--confirm-write";
static W checkPath[CAP],imagePath[CAP],adminArgs[CAP+64];
static int safeRoot(Text dir){
    if(!dir || !localDrive(dir) || len(dir)<4 || len(dir)>CAP-135)return 0;
    D i=3,begin=3;
    checkPath[0]=dir[0];checkPath[1]=':';checkPath[2]=92;
    for(;;i++){
        W c=dir[i];
        if(!c || c==92){
            if(i==begin || dir[i-1]=='.' || dir[i-1]==' ')return 0;
            checkPath[i]=0;
            if(!folder(checkPath))return 0;
            if(!c)break;
            begin=i+1;
        }else if(c<32 || c=='"' || c=='/' || c==':' || c=='*' || c=='?')return 0;
        checkPath[i]=c;
    }
    return 1;
}
static int initialChoice(void){
    int argc=0,result=0;
    W **argv=CommandLineToArgvW(GetCommandLineW(),&argc);
    if(argv){
        if(argc>1 && equal(argv[1],retryArg)){
            adminAttempt=1;
            best=0;
            if(argc==3 && IsUserAnAdmin() && safeRoot(argv[2]))
                probe(argv[2],100,L"Установка с разрешения Windows",1);
            result=best?1:-2;
        }else if(argc>1)result=selectPath(argv[1]);
        LocalFree(argv);
    }
    return result?result:autoLocate();
}
/* Return 3 after a successful handoff, 2 to browse, 0 to exit. */
static int askPermission(void){
    set(buff,L"Windows не разрешила запись в эту папку (код 5).\n\n");
    add(buff,ml);
    add(buff,L"\n\nДля установки здесь можно запросить права администратора только для этого установщика. Права на папку и настройки защиты не изменятся.");
    add(buff,L"\n\n«Да» — открыть системный запрос Windows.\n«Нет» — указать другую папку.\n«Отмена» — выйти без установки.");
    int answer=alert(buff,3|0x20);
    if(answer!=YES)return answer==NO?2:0;
    D n=GetModuleFileNameW(0,imagePath,CAP);
    if(!n || n>=CAP || !localDrive(imagePath) || !safeRoot(root)){
        alert(L"Не удалось подтвердить путь. Сохрани установщик на компьютере и проверь папку игры.",MB_FAIL);
        return 0;
    }
    set(adminArgs,retryArg);add(adminArgs,L" \"");add(adminArgs,root);add(adminArgs,L"\"");
    ShellInfo info={0};
    info.size=sizeof(info);info.mask=0x100; /* SEE_MASK_NOASYNC */
    info.verb=L"runas";info.file=imagePath;info.parameters=adminArgs;info.show=1;
    if(ShellExecuteExW(&info))return 3;
    D e=GetLastError();
    if(e==1223){
        alert(L"Запрос Windows отменён. Прежняя установка сохранена.",MB_INFO);
    }else{
        set(buff,L"Windows не запустила установщик с правами администратора. Код Windows ");num(buff,e,1);
        if(FormatMessageW(0x1200,0,e,0,osmsg,600,0)){add(buff,L"\n");add(buff,osmsg);}
        add(buff,L"\n\nМожно установить скрипт вручную через Проводник из ZIP.");
        alert(buff,MB_FAIL);
    }
    return 0;
}

static int contains(D n,const char *pattern){
    for(D i=0;i<n;++i){
        D j=0;while(pattern[j] && i+j<n && chunk[i+j]==(unsigned char)pattern[j])++j;
        if(!pattern[j])return 1;
    }
    return 0;
}
static D readError;
static Handle openRetry(Text p){
    Handle h=INVALID;
    for(int i=0;i<5;i++){
        h=readFile(p);if(h!=INVALID)break;
        readError=GetLastError();
        if(!locked(readError) || i==4)break;
        Sleep(125);
    }
    return h;
}
static int ours(Text p){
    readError=0;
    Handle h=openRetry(p);if(h==INVALID)return 0;
    D n=0;int ok=ReadFile(h,chunk,4096,&n,0);
    if(!ok)readError=GetLastError();
    CloseHandle(h);
    if(!ok || n<55)return 0;
    return (contains(n,"script_name('Work Helper by FEP mods')") || contains(n,"script_name(\"Work Helper by FEP mods\")"))
        && (contains(n,"feplab Corporation") || contains(n,"FEP mods | Publisher"));
}
static int scan(void){
    count=0;
    if(!initMl && !folder(ml))return fail(L"Папка MoonLoader недоступна",ml,3);
    if(initMl && GetFileAttributesW(ml)==BAD){
        D e=GetLastError();
        if(missingCode(e))return 1;
        return fail(L"Не удалось проверить MoonLoader",ml,e);
    }
    if(!folder(ml))return fail(L"Вместо каталога MoonLoader обнаружена ссылка или файл",ml,0);
    initMl=0;
    if(!join(path,ml,L"*.lua"))return failLong(ml);
    Handle search=FindFirstFileW(path,&found);
    if(search!=INVALID){
        int good=1;
        do {
            if(found.attr&(DIR|RLINK))continue;
            if(!join(path,ml,found.name)){good=failLong(ml);break;}
            if(!ours(path)){
                if(readError && equal(path,dest)){good=fail(L"Не удалось прочитать старый скрипт",dest,readError);break;}
                continue;
            }
            if(count>=MAX_COPIES){good=fail(L"Найдено более 32 копий. Оставь только нужные скрипты",ml,0);break;}
            set(files[count++],path);
        }while(FindNextFileW(search,&found));
        if(good){
            D e=GetLastError();
            if(e!=18)good=fail(L"Не удалось прочитать список скриптов",ml,e);
        }
        FindClose(search);
        if(!good)return 0;
    }else{
        D e=GetLastError();
        if(e!=MISSING)return fail(L"Не удалось открыть список скриптов",ml,e);
    }
    if(GetFileAttributesW(dest)==BAD){
        D e=GetLastError();
        return missingCode(e)?1:fail(L"Не удалось проверить существующий файл",dest,e);
    }
    for(D i=0;i<count;++i)if(equal(files[i],dest))return 1;
    return fail(L"Этот файл не распознан как WorkHelper от FEP mods. Замена отменена",dest,0);
}
static int verify(Text file){
    Handle h=openRetry(file);
    if(h==INVALID)return fail(L"Файл недоступен для проверки",file,readError);
    D expected=(D)(package_end-package_start);
    D at=0,n=0;int good=1;
    for(;;){
        if(!ReadFile(h,chunk,sizeof(chunk),&n,0)){good=ioFail(L"Не удалось проверить содержимое",file);break;}
        if(!n)break;
        if(n>expected-at){good=fail(L"Размер записанного файла не совпал",file,0);break;}
        for(D i=0;i<n;++i)if(chunk[i]!=package_start[at+i]){good=fail(L"Содержимое файла не совпало с оригиналом",file,0);break;}
        if(!good)break;
        at+=n;
    }
    CloseHandle(h);
    if(good && at!=expected)good=fail(L"Скрипт записан не полностью",file,0);
    return good;
}
static int stage(void){
    Handle h=CreateFileW(temp,0x40000000u,0,0,1,128,0);
    if(h==INVALID)return ioFail(L"Не удалось создать временный файл в moonloader",temp);
    D n=0,expected=(D)(package_end-package_start);
    int ok=1;
    if(!WriteFile(h,package_start,expected,&n,0))ok=ioFail(L"Ошибка записи скрипта",temp);
    else if(n!=expected)ok=fail(L"Windows записала только часть скрипта",temp,0);
    else if(!FlushFileBuffers(h))ok=ioFail(L"Не удалось сохранить скрипт на диске",temp);
    if(!CloseHandle(h) && ok)ok=ioFail(L"Не удалось завершить запись файла",temp);
    if(!ok || !verify(temp)){DeleteFileW(temp);return 0;}
    return 1;
}
static int backupConfig(Text suffix,Text name){
    if(!join(path,ml,suffix) || !join(path2,backup,name))return failLong(backup);
    D attr=GetFileAttributesW(path);
    if(attr==BAD){
        D e=GetLastError();return missingCode(e)?1:fail(L"Не удалось прочитать настройки",path,e);
    }
    if(attr&(RLINK|DIR))return fail(L"Вместо файла настроек обнаружена папка или ссылка",path,0);
    for(int i=0;i<5;i++){
        if(CopyFileW(path,path2,1))return 1;
        D e=GetLastError();
        if(!locked(e) || i==4){
            fail(L"Не удалось создать резервную копию настроек",path,e);
            set(detail,path2);return 0;
        }
        Sleep(125);
    }
    return 0;
}
static int makeBackup(Text dir){
    if(!join(base,dir,L"FEP-WorkHelper-Backups"))return failLong(dir);
    if(!folder(base) && !CreateDirectoryW(base,0))return ioFail(L"Не удалось создать каталог копий",base);
    if(!folder(base))return fail(L"Каталог копий недоступен",base,0);
    for(D i=0;i<50;i++){
        if(!join(backup,base,stamp) || len(backup)>CAP-5)return failLong(base);
        if(i){add(backup,L"-");num(backup,i,2);}
        if(CreateDirectoryW(backup,0))return 1;
        D e=GetLastError();
        if(e!=183 && e!=80)return fail(L"Не удалось создать резервную копию",backup,e);
    }
    return fail(L"Папка резервной копии уже существует",backup,183);
}
static int prepare(void){
    Time t;GetLocalTime(&t);stamp[0]=0;
    num(stamp,t.year,4);num(stamp,t.month,2);num(stamp,t.day,2);add(stamp,L"-");
    num(stamp,t.hour,2);num(stamp,t.minute,2);num(stamp,t.second,2);num(stamp,t.ms,3);
    add(stamp,L"-");num(stamp,GetCurrentProcessId(),1);
    set(path,L"WorkHelper-");add(path,stamp);add(path,L".tmp");
    if(!join(temp,ml,path))return failLong(ml);
    if(initMl){
        if(!CreateDirectoryW(ml,0))return ioFail(L"Не удалось создать папку moonloader",ml);
        initMl=0;
    }
    if(!folder(ml))return fail(L"Папка moonloader изменилась. Выбери путь повторно",ml,0);
    if(join(path,ml,L"config")){
        D attr=GetFileAttributesW(path);
        if(attr!=BAD && (attr&RLINK))return fail(L"Папка настроек является ссылкой. Используй ручную установку",path,0);
    }
    if(!stage())return 0;
    /* In protected game roots, the scripts folder may still be writable.
       Fallback copies end in .bak, so MoonLoader cannot treat them as mods. */
    int nested=!makeBackup(root);
    if(nested && !makeBackup(ml)){DeleteFileW(temp);return 0;}
    if(!backupConfig(L"config\\WorkHelper.json",L"WorkHelper.json") ||
       !backupConfig(L"config\\WorkHelper.json.bak",L"WorkHelper.json.bak") ||
       !backupConfig(L"WorkHelper.json",L"root-WorkHelper.json") ||
       !backupConfig(L"WorkHelper.json.bak",L"root-WorkHelper.json.bak")){
        DeleteFileW(temp);return 0;
    }
    for(D i=0;i<count;i++){
        Text name=files[i]+len(ml)+1;
        if(!join(copies[i],backup,name) || len(copies[i])+4>=CAP){DeleteFileW(temp);return failLong(backup);}
        if(nested)add(copies[i],L".bak");
    }
    return 1;
}
static int moveChecked(Text from,Text to,Text what){
    for(int i=0;i<5;i++){
        if(MoveFileW(from,to))return 1;
        D e=GetLastError();
        if(!locked(e) || i==4){
            fail(what,from,e);set(detail,to);return 0;
        }
        Sleep(125);
    }
    return 0;
}
static int apply(void){
    needRestore=0;
    if(adminAttempt && !safeRoot(root))return fail(L"Папка игры изменилась",root,0);
    if(!prepare())return 0;
    D moved=0;
    while(moved<count){
        if(!regular(files[moved])){fail(L"Прежний скрипт перемещён или заменён",files[moved],0);break;}
        if(!ours(files[moved])){fail(L"Повторная проверка старого скрипта не пройдена",files[moved],readError);break;}
        if(!moveChecked(files[moved],copies[moved],L"Не удалось перенести старый скрипт в резервную папку"))break;
        moved++;
    }
    if(moved==count && moveChecked(temp,dest,L"Не удалось установить новый файл WorkHelper")){
        if(verify(dest))return 1;
        if(!join(path,backup,L"failed-install.tmp") || !moveChecked(dest,path,L"Не удалось сохранить сбойный файл"))needRestore=1;
    }else DeleteFileW(temp);
    while(moved){
        --moved;
        if(!moveChecked(copies[moved],files[moved],L"Не удалось вернуть предыдущий скрипт"))needRestore=1;
    }
    return 0;
}

static int report(void){
    if(problem==5 && !needRestore && !adminAttempt && !IsUserAnAdmin() && safeRoot(root))
        return askPermission();
    set(buff,step);add(buff,L".\n\n");add(buff,failedPath);
    if(detail[0]){add(buff,L"\n\nКуда\n");add(buff,detail);}
    if(problem){
        add(buff,L"\n\nКод Windows ");num(buff,problem,1);
        if(FormatMessageW(0x1200,0,problem,0,osmsg,600,0)){
            add(buff,L"\n");add(buff,osmsg);
        }
        if(locked(problem))add(buff,L"\nФайл занят другой программой. Освободи его и повтори установку.");
        else if(problem==5)add(buff,L"\nWindows отказала в доступе. Проверь право на запись в указанную папку. Для защищённой папки можно скопировать WorkHelper.lua вручную через Проводник.");
        else if(problem==112 || problem==39)add(buff,L"\nОсвободи место на диске и повтори установку.");
        else if(problem==206)add(buff,L"\nВыбери более короткий путь к игре.");
        else if(problem==3 || problem==2)add(buff,L"\nУточни путь к папке игры и попробуй снова.");
    }
    if(needRestore){
        add(buff,L"\n\nПроверь старые файлы в moonloader. Папка для восстановления\n");add(buff,backup);
        alert(buff,MB_FAIL);return 0;
    }
    if(adminAttempt){
        add(buff,L"\n\nПовторного запроса прав не будет. Прежние скрипты не заменены.");
        alert(buff,MB_FAIL);return 0;
    }
    add(buff,L"\n\nПрежние скрипты не заменены.\n«Да» — повторить. «Нет» — указать другую папку.\n«Отмена» — выйти.");
    int r=alert(buff,MB_FAIL|3);
    return r==YES?1:r==NO?2:0;
}
static int remember(void){
    return RegSetKeyValueW(HKCU,key,keyValue,1,root,(len(root)+1)*sizeof(W))==0;
}
static int run(void){
    int selected=initialChoice();
    if(selected==-2){
        alert(L"Не удалось повторно подтвердить папку игры или права Windows. Файлы не изменены.",MB_FAIL);
        return IO_ERROR;
    }
    for(;;){
        if(selected<1 && adminAttempt)return 0;
        if(selected<1){
            if(selected<0)alert(L"Игра или MoonLoader не найдены в выбранном месте. Укажи каталог bin\\arizona, папку moonloader или каталог с moonloader.asi и файлами игры.",MB_INFO);
            selected=browse();if(!selected)return 0;
            if(selected<0)continue;
        }
        needRestore=0;problem=0;detail[0]=0;
        if(!scan()){
            int r=report();if(r==3)return 0;if(!r)return IO_ERROR;selected=r==2?0:1;continue;
        }
        int same=count==1 && equal(files[0],dest) && verify(dest);
        set(buff,provenance);add(buff,L"\n\n");add(buff,ml);
        if(same)add(buff,L"\n\nЗдесь уже стоит WorkHelper ULTRA " WH_VERSION L". Файл проверен.\n«Да» — оставить эту копию и запомнить путь.");
        else{
            add(buff,L"\n\nУстановить WorkHelper ULTRA " WH_VERSION L" в эту папку?");
            if(count){add(buff,L"\nПрежних копий WorkHelper — ");num(buff,count,1);add(buff,L". Они будут перенесены в резервную папку.");}
            if(initMl)add(buff,L"\nКаталог moonloader будет создан.");
            if(uncertain)add(buff,L"\nФайл moonloader.asi не найден. Проверь, установлен ли MoonLoader.");
            add(buff,L"\nНастройки сохранятся. Путь запомнится для обновлений.\n\n«Да» — установить.");
        }
        add(buff,adminAttempt?L"\n«Нет» или «Отмена» — выйти.":L"\n«Нет» — выбрать другую папку. «Отмена» — выйти.");
        int result=alert(buff,3|MB_INFO);
        if(result==NO){selected=0;continue;}
        if(result!=YES)return 0;
        if(same){if(!remember())alert(L"Установка уже проверена. Запомнить путь не удалось.",MB_INFO);return 0;}
        if(!apply()){
            int r=report();if(r==3)return 0;if(!r)return IO_ERROR;selected=r==2?0:1;continue;
        }
        int saved=remember();
        set(buff,L"WorkHelper ULTRA " WH_VERSION L" установлен и проверен.\n\n");add(buff,dest);
        add(buff,L"\n\nЗапусти игру и введи /wh. Если игра уже была запущена, перезапусти её, чтобы загрузить обновление.");
        add(buff,L"\n\nПапка резервной копии\n");add(buff,backup);
        if(!saved)add(buff,L"\n\nЗапомнить путь на будущее не удалось.");
        alert(buff,MB_INFO);return 0;
    }
}
void start(void){
    int ole=OleInitialize(0);
    int status=run();
    if(ole>=0)OleUninitialize();
    ExitProcess((D)status);
}
