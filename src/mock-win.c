/* Linux test adapter for the actual installer object. All paths are inside a private temp directory. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <dirent.h>
#include <unistd.h>
#include <sys/stat.h>
#include <assert.h>
#include <errno.h>
typedef unsigned int D;
typedef unsigned short H;
typedef __WCHAR_TYPE__ W;
typedef void *Handle;
typedef const W *Text;
typedef struct {H year,month,dow,day,hour,minute,second,ms;} Time;
typedef struct {D attr,times[6],hi,lo,res1,res2; W name[260],alt[14];} FindData;
typedef struct {Handle owner,root; W *display; Text title; D flags; Handle callback,lp; int image;} Browse;
#define INVALID ((Handle)(-1LL))
#define MS __attribute__((ms_abi))
extern void MS start(void);
static D error;
static const char *test;
static int moves,underway,choices,attempts,locks,picked,folders;
static int is(const char *s){return !strcmp(s,test);}
static const char *utf8(Text in){
    static char paths[16][32768];static unsigned idx;
    char *p=paths[(idx++)%16];char *q=p;
    while(*in){
        unsigned short c=*(in++);
        if(c==92)*(q++)='/';
        else if(c<128)*(q++)=(char)c;
        else if(c<2048){*(q++)=192|(c>>6);*(q++)=128|(c&63);}
        else {*(q++)=224|(c>>12);*(q++)=128|((c>>6)&63);*(q++)=128|(c&63);}
    }
    *q=0;
    return p;
}
static const char *name(Text in){
    const char *p=utf8(in);
    assert(!strstr(p,"..") && p[0]!='/' && p[1]==':' && (p[0]=='C'||p[0]=='D'));
    return p;
}
static D wide(W *out,const char *in){
    D n=0;
    while(*in){
        unsigned char c=*in++;
        if(c=='/')out[n++]=92;
        else if(c<128)out[n++]=c;
        else {assert(c<224);out[n++]=((c&31)|0)*64+((*in++)&63);}
    }
    out[n]=0;return n;
}
static int err(int r){if(!r)error=errno==ENOENT?2:errno==EEXIST?183:5;return r;}
void MS ExitProcess(D code){exit((int)code);}
D MS GetLastError(void){return error;}
D MS GetFileAttributesW(Text p){
    struct stat s;
    if(lstat(name(p),&s)){error=errno==ENOENT?2:5;return 0xffffffffu;}
    return S_ISDIR(s.st_mode)?16:S_ISLNK(s.st_mode)?1024:128;
}
D MS GetEnvironmentVariableW(Text var,W *b,D n){
    const char *v=utf8(var);
    if(!strcmp(v,"APPDATA"))return wide(b,"C:/Users/Иван/AppData/Roaming");
    if(!strcmp(v,"LOCALAPPDATA"))return wide(b,"C:/Users/Иван/AppData/Local");
    if(!strcmp(v,"USERPROFILE"))return wide(b,"C:/Users/Иван");
    if(!strcmp(v,"ProgramFiles"))return wide(b,"C:/Program Files");
    if(!strcmp(v,"ProgramFiles(x86)"))return wide(b,"C:/Program Files (x86)");
    return 0;
}
D MS GetModuleFileNameW(Handle mod,W *b,D n){return wide(b,getenv("EXE_PATH"));}
D MS GetCurrentProcessId(void){return 101;}
void MS GetLocalTime(Time *t){*t=(Time){2026,12,0,12,17,50,21,0};}
Text MS GetCommandLineW(void){return L"Setup.exe";}
W ** MS CommandLineToArgvW(Text args,int *count){
    static W s[1024];static W *a[3];
    a[0]=(W*)args;*count=1;const char *v=getenv("DRAG");
    if(getenv("CONFIRM_DIR")){wide(s,getenv("CONFIRM_DIR"));*count=3;a[1]=L"--confirm-write";a[2]=s;return a;}
    if(v){wide(s,v);*count=2;a[1]=s;}return a;
}
Handle MS LocalFree(Handle h){return 0;}
D MS GetLogicalDrives(void){return 4+(is("two")?8:0);}
D MS GetDriveTypeW(Text d){return d[0]=='C'||(is("two") && d[0]=='D')?3:4;}
int MS RegGetValueW(Handle h,Text key,Text val,D flags,D* type,void*data,D* size){
    assert((intptr_t)h==-2147483647);
    const char *k=utf8(key);
    if(!strcmp(k,"Software/SAMP") && getenv("SAMP")){
        *size=(wide(data,getenv("SAMP"))+1)*2;return 0;
    }
    if(!strcmp(k,"Software/FEP mods/WorkHelper") && getenv("SAVED")){
        *size=(wide(data,getenv("SAVED"))+1)*2;return 0;
    }
    return 2;
}
int MS RegSetKeyValueW(Handle h,Text key,Text val,D type,const void*data,D size){
    assert(!strcmp(utf8(key),"Software/FEP mods/WorkHelper") && type==1);
    printf("SAVED %s\n",name(data));return 0;
}
void MS Sleep(D n){assert(n==125);}
int MS MultiByteToWideChar(D cp,D flags,const char* in,int n,W *dest,int cap){
    assert(cp==65001 && cap>=n);
    char *temp=calloc(n+1,1);memcpy(temp,in,n);int j=0;
    unsigned char *p=(unsigned char*)temp;
    while(*p){
        D c=*p++;
        if(c>=240){j=0;break;}
        if(c>=224){if(!*p){j=0;break;}c=(c&15)*64+(*p++&63);if(!*p){j=0;break;}c=c*64+(*p++&63);}
        else if(c>=192){if(!*p){j=0;break;}c=(c&31)*64+(*p++&63);}
        dest[j++]=(W)c;
    }
    free(temp);return j;
}
D MS FormatMessageW(D flags,Handle x,D code,D lang,W *s,D n,Handle q){return wide(s,"System error.");}
Handle MS CreateFileW(Text p,D access,D share,Handle sa,D mode,D attrs,Handle templ){
    const char *fpath=name(p);
    if(mode==1){
        assert(underway);
        attempts++;
        if(!strncmp(test,"uac",3) && !is("uacnormal") && (!getenv("CONFIRM_DIR") || is("uacdenyagain"))){error=5;return INVALID;}
        if(is("denied") || (is("retry") && attempts==1)){error=5;return INVALID;}
    }
    if(is("readlock") && strstr(fpath,"/WorkHelper.lua")){error=32;return INVALID;}
    FILE *f=fopen(fpath,mode==1?"wbx":"rb");
    if(!f){err(0);return INVALID;}
    return f;
}
int MS ReadFile(Handle f,void *data,D size,D *n,Handle ov){
    *n=fread(data,1,size,f);return !ferror(f);
}
int MS WriteFile(Handle f,const void *data,D size,D *n,Handle ov){
    if(is("short"))size-=1;
    if(is("full")){error=112;return 0;}
    *n=fwrite(data,1,size,f);return !ferror(f);
}
int MS FlushFileBuffers(Handle f){return !fflush(f);}
int MS CloseHandle(Handle f){return !fclose(f);}
int MS CopyFileW(Text a,Text b,int exclusive){
    if(is("copyfail")){error=5;return 0;}
    FILE *in=fopen(name(a),"rb");if(!in)return err(0);
    FILE *out=fopen(name(b),"wbx");assert(out);
    int c;while((c=fgetc(in))!=EOF)fputc(c,out);
    fclose(in);return !fclose(out);
}
int MS MoveFileW(Text a,Text b){
    const char *from=name(a),*to=name(b);
    ++moves;
    if(is("locked") || (is("transient") && locks++<2)){error=32;return 0;}
    if((is("second") && moves==2) || (is("rollback") && strstr(from,".tmp"))){error=5;return 0;}
    if(!access(to,F_OK)){error=183;return 0;}
    if(rename(from,to))return err(0);
    if(is("corrupt") && strstr(from,".tmp")){
        FILE *f=fopen(to,"ab");fputs("X",f);fclose(f);
    }
    return 1;
}
int MS DeleteFileW(Text p){assert(strstr(name(p),".tmp"));return !unlink(name(p));}
int MS CreateDirectoryW(Text p,Handle sa){
    assert(underway);
    const char *s=name(p);
    if(is("protected") && strstr(s,"FEP-WorkHelper-Backups") && !strstr(s,"moonloader/")){error=5;return 0;}
    return err(!mkdir(s,0700));
}
int MS FindNextFileW(Handle d,FindData *info){
    struct dirent *ent;
    while((ent=readdir(d))){
        int n=(int)strlen(ent->d_name);
        if(!folders && (n<4 || strcasecmp(ent->d_name+n-4,".lua")))continue;
        wide(info->name,ent->d_name);
        info->attr=ent->d_type==DT_LNK?1024:ent->d_type==DT_DIR?16:128;return 1;
    }
    error=18;return 0;
}
Handle MS FindFirstFileW(Text p,FindData *info){
    char path[2048];strcpy(path,name(p));folders=!strcmp(strrchr(path,'/'),"/*");*strrchr(path,'/')=0;
    DIR *d=opendir(path);assert(d);
    if(!FindNextFileW(d,info)){closedir(d);error=2;return INVALID;}
    return d;
}
int MS FindClose(Handle d){return !closedir(d);}
int MS MessageBoxW(Handle owner,Text text,Text title,D flags){
    const char *msg=utf8(text);printf("DIALOG %s\n",msg);
    if((flags&32) && is("uacno"))return 2;
    if(flags&16){if(is("retry") && attempts==1)return 6;return 2;}
    if((flags&15)==3){
        if(is("cancel"))return 2;
        if(is("alternative") && choices++==0)return 7;
        underway=1;return 6;
    }
    return 1;
}
Handle MS SHBrowseForFolderW(Browse *b){
    printf("MANUAL SELECT\n");
    if(!getenv("BROWSE") || picked++)return 0;
    return (Handle)1;
}
int MS SHGetPathFromIDListW(Handle id,W *p){wide(p,getenv("BROWSE"));return 1;}
int MS OleInitialize(Handle h){return 0;}
void MS OleUninitialize(void){}
void MS CoTaskMemFree(Handle h){}
int main(int argc,char **argv){assert(argc==2);test=argv[1];start();return 5;}

/* No process is launched by this adapter. The test runner supplies a
   second, independent invocation for a successful Windows confirmation. */
typedef struct {
    D size,mask;Handle hwnd;Text verb,file,parameters,directory;
    int show;Handle instance,idList;Text className;Handle classKey;D hotKey;Handle icon,process;
} ShellInfo;
int MS IsUserAnAdmin(void){
    if(is("uacbadtoken"))return 0;
    return getenv("CONFIRM_DIR")!=NULL || strncmp(test,"uac",3)!=0;
}
int MS ShellExecuteExW(ShellInfo *info){
    assert(info->size==112 && info->mask==0x100 && info->show==1);
    assert(!strcmp(utf8(info->verb),"runas") && !strcmp(utf8(info->file),getenv("EXE_PATH")));
    assert(!getenv("CONFIRM_DIR"));
    printf("UAC HANDOFF %s\n",utf8(info->parameters));
    if(is("uaccancel")){error=1223;return 0;}
    if(is("uacfail")){error=5;return 0;}
    return 1;
}
