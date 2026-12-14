const $=s=>document.querySelector(s), E=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])), num=n=>new Intl.NumberFormat('ru-RU',{maximumFractionDigits:2}).format(n),cash=n=>'$'+num(n), day=t=>new Date(t).toLocaleDateString('ru-RU',{day:'numeric',month:'short',year:'numeric'}),clean=s=>String(s??'').trim(),norm=s=>clean(s).toLowerCase().replace(/ё/g,'е'),uid=()=>Array.from(crypto.getRandomValues(new Uint8Array(16)),b=>b.toString(16).padStart(2,'0')).join(''),short=(s,n)=>clean(s).slice(0,n);
const repo='https://github.com/segatop123top-sys/WorkHelper',ver='4.3.1',whRelease=repo+'/releases/tag/v'+ver;
const art={logo:'@@logo.png@@'};
const paths={home:'M3 10 12 3 21 10V20Q21 21 20 21H15V14H9V21H4Q3 21 3 20Z',grid:'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',box:'M3 4H21V9H3ZM5 9V20H19V9M10 13H14',star:'M12 2 15 8.3 22 9.4 17 14.2 18.2 21.3 12 18 5.8 21.3 7 14.2 2 9.4 9 8.3Z',plus:'M12 5V19M5 12H19',search:'M18 10.5A7.5 7.5 0 1 1 3 10.5 7.5 7.5 0 1 1 18 10.5M16 16L21 21',market:'M4 20V4M4 20H21M7 14L12 9 15 12 21 5M16 5H21V10',rp:'M3 5Q3 3 5 3H19Q21 3 21 5V16Q21 18 19 18H9L4 22V18Q3 18 3 17ZM7 8H17M7 12H14',time:'M21 12A9 9 0 1 1 3 12 9 9 0 1 1 21 12M12 6V12L16 14',settings:'M4 6H14M18 6H21M4 12H7M11 12H21M4 18H12M16 18H21 M18 6A2 2 0 1 1 14 6 2 2 0 1 1 18 6M11 12A2 2 0 1 1 7 12 2 2 0 1 1 11 12M16 18A2 2 0 1 1 12 18 2 2 0 1 1 16 18',git:'M8 19C3 20 3 16 1 16M15 22V18C15 16 14 16 14 15C18 15 21 13 21 9C21 7 20 6 19 5C20 4 19 2 19 2C17 2 16 3 15 4Q12 3 9 4C8 3 7 2 5 2C5 2 4 4 5 5C4 6 3 7 3 9C3 13 6 15 10 15C10 16 9 16 9 18V22',arrow:'M3 12H20M14 6 20 12 14 18',next:'M9 5L16 12 9 19',out:'M6 18 18 6M7 6H18V17',down:'M12 3V15M7 10L12 15 17 10M4 16V20H20V16',up:'M12 16V4M7 9L12 4 17 9M4 16V20H20V16',close:'M6 6L18 18M6 18 18 6',dots:'M5 12h.2M12 12h.2M19 12h.2',menu:'M3 6H21M3 12H21M3 18H21',play:'M6 4L20 12 6 20Z',check:'M4 12 10 18 21 6',folder:'M3 5H9L12 8H21V20H3ZM3 10H21',refresh:'M20 5V10H15M4 19V14H9M5 8A8 8 0 0 1 20 10M4 14A8 8 0 0 0 19 16',copy:'M8 8H21V21H8ZM16 5V3H3V16H5',tg:'M2 11L22 3 18 21 11 16 7 19 7 14 2 11M7 14L17 8 11 16',discord:'M8 6L7 4 3 6Q1 12 2 17L7 20 9 17M16 6L17 4 21 6Q23 12 22 17L17 20 15 17M6 16Q12 19 18 16M6 7Q12 5 18 7M8 12H9M15 12H16',edit:'M4 16L16 4 20 8 8 20 3 21ZM13 7 17 11',bin:'M4 6H20M6 6L7 21H17L18 6M10 10V17M14 10V17M9 6V3H15V6',news:'M4 4H17V20H5L3 18V4ZM17 9H21V18Q21 20 19 20H17M7 9H13M7 13H13M7 16H11',link:'M9 15L15 9M8 11L5 14A4 4 0 0 0 11 20L14 17M16 13L19 10A4 4 0 0 0 13 4L10 7',bell:'M4 17H20L18 14V10A6 6 0 0 0 6 10V14ZM10 20Q12 22 14 20',stop:'M5 5H19V19H5Z'};
const I=n=>n?`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${n==='dots'?3.5:1.75}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${paths[n]||paths.grid}"/></svg>`:'';
const btn=(a,t,i='',cls='')=>`<button class="btn ${cls}" data-go="${E(a)}">${I(i)}${E(t)}</button>`,rnd=(a,i,t,cls='')=>`<button data-go="${a}" class="round ${cls}" title="${E(t)}" aria-label="${E(t)}">${I(i)}</button>`,ext=(url,t,i='out',cls='')=>`<a href="${E(url)}" class="btn ${cls}" target="${apk?'_self':'_blank'}" rel="noopener noreferrer">${I(i)}${E(t)}</a>`,obj=i=>`<span class="object" aria-hidden="true" style="--xy:${(i%4)*100/3}% ${Math.floor(i/4)*100/3}%"></span>`;
const tag=(t,c='')=>`<span class="tag ${c}">${E(t)}</span>`,empty=t=>`<div class="empty">${I('box')}${E(t)}</div>`,section=(name,a='',link='')=>`<div class="row sec"><h2>${E(name)}</h2>${a?`<button class="link" data-go="${a}">${link} ${I('next')}</button>`:''}</div>`;
const apk=/*APK*/false;
let tab='home',state={},toastId,warn='',simTimer=null,comingBack=false,readOnly=false;
const archiveCount=()=>state.custom.filter(p=>p.archived).length;
const commandList=[['/wh','Открыть WorkHelper'],['/whfast 42','Приём пациента с ID 42'],['/whmed','Приёмная больницы'],['/whstudio','Свои RP-сцены'],['/whpause','Пауза или продолжение'],['/whstop','Остановить отыгровку'],['/whmarket 554','Найти Twin Turbo'],['/whad','Редактор объявлений']];
paths.share='M9 12L17 6M9 13L17 18M9 12A3 3 0 1 1 3 12A3 3 0 1 1 9 12M22 5A3 3 0 1 1 16 5A3 3 0 1 1 22 5M22 19A3 3 0 1 1 16 19A3 3 0 1 1 22 19';
paths.back='M20 12H4M11 5L4 12 11 19';
const storageKey='fep.mobile.v1',colors=['#ff793c','#74d9b2','#b3a5ff','#74c1ff'];
const builtin=[
{id:'wh',title:'WorkHelper ULTRA',info:'Панель для игры, команды на ПК и автор проекта.',icon:'grid',type:'Для ПК',code:repo},
{id:'market',title:'FEP Market',info:'Каталог предметов, архив цен и калькулятор сделок.',icon:'market',art:2,type:'Инструмент'},
{id:'rp',title:'RP Studio',info:'Сценарии, редактор реплик и репетиция диалога.',icon:'rp',art:12,type:'Инструмент'},
{id:'time',title:'Учёт смен',info:'Таймер работы, доходы и расходы по каждой смене.',icon:'time',art:15,type:'Инструмент'}
];
const bots=[{id:'vpn',title:'VPN-бот',type:'Telegram',info:'Бот для продажи VPN в Telegram.',archived:true},{id:'nexora',title:'Nexora',type:'Discord',info:'Многофункциональный бот для Discord.',archived:true}];
const kinds=['Сайт','Программа','Мод','Telegram','Discord','Другое'];
const okid=x=>typeof x==='string'&&/^[a-f0-9]{32}$/.test(x);
function https(value){
 const t=clean(value);if(!t||t.length>750||!/^https:\/\//i.test(t))return '';
 try{const u=new URL(t);if(u.username||u.password||!u.hostname||/[?&](api[-_]?key|token|password|access_token)=/i.test(u.search)||/api\.telegram\.org\/bot|discord(app)?\.com\/api\/webhooks/i.test(u.href))return '';return u.href}catch{return ''}
}
function project(p){
 return {id:p.id,title:short(p.title,54),type:kinds.includes(p.type)?p.type:'Другое',info:short(p.info,200),url:https(p.url),code:https(p.code),dash:https(p.dash),archived:!!p.archived,app:'',file:''}
}
function hydrate(s={}){
 if(!s||typeof s!=='object')throw Error('Неверный профиль');
 const arr=(x,n)=>Array.isArray(x)?x.slice(0,n):[];
 const custom=arr(s.custom||bots,50).filter(p=>p&&clean(p.title)&&(okid(p.id)||['nexora','vpn'].includes(p.id))).map(project);
 const events=xs=>arr(xs,150).filter(e=>e&&Number.isSafeInteger(e.sum)&&Math.abs(e.sum)<=1e12).map(e=>({sum:e.sum,label:short(e.label,64),at:+e.at||0}));
 const shift=h=>h&&Number.isSafeInteger(h.start)&&h.start>0?{name:short(h.name,42)||'Смена',start:h.start,end:+h.end||0,events:events(h.events)}:null;
 return {version:1,custom,pinned:custom.some(p=>p.id===s.pinned&&!p.archived)?s.pinned:'',stars:arr(s.stars,200).filter(i=>Number.isInteger(i)&&catalog[i]),server:s.server===6?6:2,accent:colors.includes(s.accent)?s.accent:colors[0],quiet:s.quiet===true,active:shift(s.active),history:arr(s.history,40).map(shift).filter(Boolean),drafts:arr(s.drafts,35).filter(d=>d&&okid(d.id)&&d.title&&d.text).map(d=>({id:d.id,title:short(d.title,60),text:short(d.text,3000)})),delay:Math.max(4,Math.min(15,Math.round(Number(s.delay)||4))),seen:!!s.seen,az:'',azFile:''};
}
function style(){document.documentElement.style.setProperty('--a',state.accent);document.documentElement.classList.toggle('quiet',state.quiet)}
function storageWarning(message){
 const bar=$('#saveWarning');bar.hidden=!message;bar.textContent=message||'';return false
}
function save(){
 if(readOnly)return storageWarning('Временная сессия. Экспортируй данные через «Настройки», чтобы их сохранить.');
 const json=JSON.stringify(state);
 if(new Blob([json]).size>258000)return storageWarning('Профиль заполнен. Экспортируй данные в настройках и удали старые записи.');
 storageWarning('');
 
try{localStorage.setItem(storageKey,json)}catch{return storageWarning('Не удалось сохранить данные. Экспортируй профиль в настройках.')}
 return true
}
function download(name,data,type='text/plain;charset=utf-8'){
 if(apk)return transfer(name,data);
 const a=document.createElement('a'),u=URL.createObjectURL(new Blob([data],{type}));a.download=name;a.href=u;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),4000)
}
function transfer(title,text){
 pop(title,`<p class="word">${title.endsWith('.json')?'Здесь личные записи и ссылки. Сохрани копию у себя. Для импорта нужен весь текст JSON.':'Можно скопировать текст или отправить его через выбранное приложение.'}</p>
 <textarea readonly rows="7" id="transferText" aria-label="Текст для переноса"></textarea>
 <div class="line wrap">${btn('copyText','Копировать','copy','solid')}${apk||navigator.share?btn('shareText','Поделиться','share'):''}</div>`);
 $('#transferText').value=text
}
async function clip(text,el){
 try{await navigator.clipboard.writeText(text);return true}catch{}
 if(!el)return false;
 el.focus();el.select();el.setSelectionRange(0,el.value.length);
 try{if(document.execCommand('copy'))return true}catch{}
 toast('Текст выделен. Выбери «Копировать».');return false
}
function importBox(){
 pop('Перенос профиля',`<p>Вставь JSON из резервной копии FEP Launcher или FEP Mobile.</p>
 <textarea id="inText" rows="7" spellcheck="false" placeholder="Вставь сюда текст JSON" aria-label="Профиль"></textarea>
 <div class="line wrap">${btn('loadtext','Продолжить','arrow','solid')}${!apk?btn('import','Из файла','folder'):''}</div>`)
}

const modal=$('#modal');
function close(){if(modal.open)modal.close();modal.innerHTML=''}
function pop(title,body,wide=510){
 modal.style.width='min('+wide+'px,94vw)';modal.innerHTML=`<div class="head row"><h2>${E(title)}</h2>${rnd('close','close','Закрыть')}</div><div class="inside stack">${body}<div class="error" id="err" role="alert"></div></div>`;
 if(!modal.open)modal.showModal();modal.scrollTop=0;modal.querySelector('[autofocus]')?.focus()
}
function toast(t){
 if(modal.open&&$('#err')){$('#err').textContent=t;return}
 const el=$('#toast');el.textContent=t;el.classList.add('up');clearTimeout(toastId);toastId=setTimeout(()=>el.classList.remove('up'),3500)
}
function confirmBox(title,body,fn,yes='Подтвердить'){
 pop(title,`<p>${E(body)}</p><div class="row">${btn('close','Отмена')}<button id="confirm" class="btn solid">${E(yes)}</button></div>`);$('#confirm').onclick=()=>{close();fn()}
}
const all=()=>[...builtin,...state.custom],get=id=>all().find(p=>p.id===id);
const pages={home:'Главная',library:'Проекты',archive:'Архив',wh:'WorkHelper',market:'FEP Market',rp:'RP Studio',time:'Учёт смен',settings:'Настройки',news:'Обновления'};
const tabs=[['home','Главная','home'],['market','Рынок','market'],['rp','RP Studio','rp'],['time','Смены','time'],['library','Проекты','grid']];
function shell(){
 const active=tab==='archive'||tab==='wh'||tab==='news'?'library':tab;
 $('#dock').innerHTML=tabs.map(([key,name,i])=>`<button data-go="go:${key}" ${active===key?'aria-current="page"':''} class="tab ${active===key?'current':''} ${key==='time'&&state.active?'working':''}">${I(i)}<span>${name}</span></button>`).join('');
 $('#top').innerHTML=`${tab==='home'?`<button class="brandline grow" data-go="go:home"><img src="${art.logo}" alt=""><b>FEP</b><span>MOBILE</span></button>`:`${rnd('back','back','Назад')}<h1 class="grow ellipsis">${E(pages[tab])}</h1>`}
 ${rnd('search','search','Поиск по всему приложению','glass')}${tab==='library'||tab==='archive'?rnd('add','plus','Добавить проект','glass hot'):rnd(tab==='settings'?'go:home':'go:settings',tab==='settings'?'home':'settings',tab==='settings'?'Главная':'Настройки','glass')}`
}
function pageHistory(k){
 if(!comingBack&&k!==tab)try{history.pushState({page:k},'')}catch{}
}
addEventListener('popstate',e=>{
 comingBack=true;
 const dest=e.state?.page||'home';
 if(modal.open){close();if(dest!==tab)try{history.pushState({page:tab},'')}catch{}}
 else go(dest);
 comingBack=false
});
function back(){
 if(modal.open)return close();
 if(history.state?.page&&history.state.page!=='home')history.back();
 else go('home')
}

function go(k,scroll=true){
 if(!Object.prototype.hasOwnProperty.call(pages,k))return;
 pageHistory(k);close();stopSim();tab=k;document.title=pages[k]+' · FEP Mobile';
 if(k==='news'&&!state.seen){state.seen=true;save()}shell();const box=$('#stage');
 box.innerHTML=({home,wh:detail,archive:library,library,settings,news,market,rp:studio,time:shifts})[tab]();
 if(tab==='market')marketView();if(tab==='rp')rpView();if(tab==='time')timer();
 if(scroll){window.scrollTo(0,0);box.getAnimations?.().forEach(x=>{x.cancel();x.play()})}
 if(warn){toast(warn);warn=''}
}
const stories=[['4.3.1','О проекте','Автор FEP mods, открытый код и добровольная поддержка.',3],['4.3.0','Быстрый приём в больнице','Alt + M, карточка пациента и автоматические RP-реплики.',1],['4.2.0','Три режима в WorkHelper','Объявления AutoAd, приёмная и очередь пациентов.',12],['4.1.0','Новый вид меню','Закат, ночной город и плавные переходы.',14]];
const updates=n=>`<div class="box news">${stories.slice(0,n).map(([v,t,d,i])=>`<a class="entry" rel="noopener noreferrer" target="_blank" href="${repo}/releases/tag/v${v}">${obj(i)}<div class="grow"><h3>${t}</h3><small>${d}</small></div>${tag(v,'orange')}${I('out')}</a>`).join('')}</div>`;
function featured(){
 const p=state.custom.find(item=>item.id===state.pinned&&!item.archived);
 const href=p&&(p.url||p.dash||p.code);
 const buttons=p?(href?ext(href,'Открыть','out','solid'):btn('edit:'+p.id,'Настроить','edit','solid'))+btn('project:'+p.id,'Карточка','','light'):
 btn(apk?'panel':'go:rp',apk?'В игру':'RP Studio',apk?'play':'rp','solid')+btn('go:wh','WorkHelper','next','light');
 return `<section class="banner">
 <div class="topbadge"><i></i>${p?E(p.type):'FEP mods  ·  Beta 2'}</div>
 <div class="bannerBody"><div class="bigTitle"><strong class="ellipsis">${E(p?.title||'WorkHelper')}</strong>${p?'':'<em>ULTRA</em>'}</div>
 <div class="bannerActions">${buttons}</div></div></section>`
}
function home(){
 const custom=state.custom.filter(p=>!p.archived&&p.id!==state.pinned);
 return `${featured()}${section('Быстрый доступ','go:library','Проекты')}
 <div class="toolstack">${builtin.slice(1).map((p,i)=>`<button class="toolrow tone${i}" data-go="go:${p.id}">
 ${obj(p.art)}<span class="grow"><b>${E(p.title)}</b><small>${['10 845 предметов · архив цен','108 сцен · свои реплики',state.active?'Идёт смена · '+E(state.active.name):'Доходы, расходы и таймер'][i]}</small></span><i>${I('next')}</i></button>`).join('')}</div>
 ${custom.length?section('Мои проекты','add','Добавить')+`<div class="grid">${custom.slice(0,3).map(projectCard).join('')}</div>`:''}
 ${section('WorkHelper','go:news','Все версии')}${apk?panelCard():''}${aboutCard()}`
}
const credits='WorkHelper ULTRA и FEP Mobile — FEP mods | '+repo;
const supportURL=repo+'/blob/main/SUPPORT.md';
function aboutCard(){
 return `<article class="box pad stack aboutFep"><div class="row"><h3>FEP mods</h3>${tag('Автор проекта','orange')}</div>
 <p class="word">Если делишься хелпером или своей доработкой, пожалуйста, укажи FEP mods и ссылку на проект. Спасибо за уважение к автору!</p>
 <div class="line wrap">${btn('credit','Скопировать подпись','copy','mini')}${ext(repo,'GitHub','git','light mini')}</div>
 <div class="supportLine"><b>Добровольная поддержка</b><p class="word">Все функции бесплатны. Сумму выбираешь сам. На странице проекта можно узнать, как поддержать разработку.</p></div>
 ${ext(supportURL,'Поддержать проект','out','light')}</article>`
}
function panelCard(){
 return `<article class="box pad stack panelFep"><div class="row"><h3>Панель поверх игры</h3>${tag('Android','orange')}</div><p class="word">Открой сцену в небольшом окне поверх Arizona. Таймер листает реплики, а ты копируешь нужный текст и отправляешь его вручную.</p>
 <div class="line wrap">${btn('panel','В игру','play','solid')}${btn('endpanel','Убрать панель','stop','mini')}</div></article>`
}
function panelPicker(){
 if(!apk)return;
 stopSim();
 const allScenes=sceneList();
 pop('WorkHelper в игре',`<div class="stack">
 <label>Сцена<select id="inGameScene"><option value="-1">${E(editing.title||'Мой текст')} · в редакторе</option>${options(allScenes.map(s=>s.group+' · '+s.title),-1)}</select></label>
 <div id="gameSample" class="sceneSample"></div>
 <div class="line wrap"><label class="grow">Интервал<select id="gameDelay">${options(Array.from({length:12},(_,i)=>(i+4)+' сек.'),state.delay,4)}</select></label>${btn('panelFields','Мои данные','edit','light mini')}</div>
 <small>Проверь имя и должность в репликах. Их можно заменить в «Мои данные». Панель не читает экран и не отправляет сообщения.</small>
 ${btn('float:play','Панель и Arizona','play','solid')}
 <div class="line wrap">${btn('float:only','Только панель','grid','light')}${btn('endpanel','Закрыть панель','stop','mini')}</div>
 <small>При первом запуске разреши показ поверх других приложений, вернись и повтори запуск. Чтобы переместить окно, тяни за заголовок FEP. Закрой его кнопкой × после игры.</small>
 </div>`);
 const select=$('#inGameScene');
 function renderPanel(){
  const item=allScenes[Number(select.value)]||editing;
  const values=item.text.split(/\r?\n/).map(clean).filter(Boolean).map(expand);
  $('#gameSample').innerHTML=values.map((line,i)=>`<div><b>${i+1}</b><span>${E(line)}</span></div>`).join('')||'Добавь реплики в RP Studio.';
 }
 select.onchange=renderPanel;renderPanel()
}
function startPanel(game){
 if(!apk||!$('#inGameScene'))return;
 const item=sceneList()[Number($('#inGameScene').value)]||editing;
 const msg=problem(item);if(msg)return toast(msg);
 const delay=+$('#gameDelay').value;
 const value={title:item.title||'RP',lines:item.text.split(/\r?\n/).map(clean).filter(Boolean).map(expand),delay,game};
 if(prompt('FEP_PANEL',JSON.stringify(value))!=='ok')return toast('Панель недоступна. Проверь разрешения FEP Mobile.');
 state.delay=delay;save();if($('#delay'))$('#delay').value=delay
}
function detail(){
 return `<div class="stack">${apk?panelCard():""}<div class="box pad stack"><div class="row"><h2>WorkHelper ULTRA</h2>${tag(ver,'orange')}</div>
 <p class="word">Эти команды работают в Arizona RP на ПК с установленным WorkHelper. На телефоне можно выбрать и скопировать команду или подготовить сцену.</p>${btn('go:rp','Открыть RP Studio','rp','solid')}</div>
 <div class="box pad"><h3>Команды на ПК</h3><div class="cmds">${commandList.map(([cmd,desc],i)=>`<button data-go="command:${i}" class="hit"><span><b>${cmd}</b><small>${desc}</small></span>${I('copy')}</button>`).join('')}</div></div>
 <div class="box pad stack"><h3>Установка на Windows</h3><p class="word">С компьютера открой релиз, скачай установщик для Windows x64 и проверь путь к MoonLoader. Для работы меню нужен mimgui.</p>${ext(whRelease,'Релиз '+ver,'git','light')}</div>${aboutCard()}</div>`
}
function news(){return `<div class="stack">${updates(4)}${ext(repo+'/releases/latest','Последний релиз для ПК','git','light')}</div>`}

function badge(p){
 const k=p.type==='Telegram'?'tg':p.type==='Discord'?'discord':p.app?'play':'link';
 return `<span class="badge" style="--bg:${k==='tg'?'#208bc4':k==='discord'?'#585ed5':'#30303d'}">${p.id==='wh'?`<img src="${art.logo}" alt="">`:p.art!=null?obj(p.art):I(k)}</span>`
}
function projectCard(p){
 const editable=!builtin.includes(p);
 return `<article class="box proj"><div class="row">${badge(p)}${tag(p.archived?'В архиве':p.type,p.archived?'':'green')}</div>
 <h3 class="break">${E(p.title)}</h3><p class="break">${E(p.info||p.type)}</p><div class="line">${btn(editable?'project:'+p.id:'go:'+p.id,p.archived?'Карточка':'Открыть',p.archived?'box':'arrow')}${editable?rnd('edit:'+p.id,'edit','Изменить'):''}</div></article>`
}
function library(){
 const archived=tab==='archive',list=all().filter(p=>!!p.archived===archived);
 return `<div class="projectbar"><button class="chip ${!archived?'on':''}" data-go="go:library">Библиотека</button><button class="chip ${archived?'on':''}" data-go="go:archive">Архив · ${archiveCount()}</button></div>
 <div class="grid space">${list.map(projectCard).join('')}</div>${list.length?'':empty('В архиве пока пусто.')}
 ${btn('add','Добавить проект','plus','full space light')}`
}
function projectInfo(id){
 const p=get(id);if(!p)return;
 pop(p.title,`<div class="line">${tag(p.type)}${tag(p.archived?'В архиве':'В библиотеке',p.archived?'':'green')}</div><p class="break">${E(p.info)}</p>
 ${p.archived?`<div class="note">Возврат в библиотеку меняет только расположение карточки.${['Discord','Telegram'].includes(p.type)?' Для работы бота нужно отдельно запустить его код на компьютере или сервере.':''}</div>`:btn('pin:'+id,state.pinned===id?'Вернуть WorkHelper на главную':'Закрепить на главной','star','light')}
 <div class="line wrap">${p.url?ext(p.url,'Открыть','out','solid'):''}${p.dash?ext(p.dash,'Панель'):''}${p.code?ext(p.code,'Исходники','git'):''}</div>
 <div class="line wrap">${btn('edit:'+id,'Изменить','edit')}${btn('archive:'+id,p.archived?'Вернуть':'В архив','box')}${rnd('delete:'+id,'bin','Удалить карточку')}</div>`)
}

function editor(p={}){
 if(!p.id&&state.custom.length>=50)return toast('Можно сохранить до 50 карточек.');

 pop(p.id?'Изменить проект':'Новый проект',`<label>Название<input id="pt" autofocus maxlength="54" placeholder="Например, FEP Tools" value="${E(p.title)}"></label>
 <label>Категория<select id="pk">${kinds.map(t=>`<option ${p.type===t?'selected':''}>${t}</option>`).join('')}</select></label>
 <label>Описание<input id="pi" maxlength="200" value="${E(p.info)}" placeholder="Коротко о проекте"></label>
 <label>Ссылка на проект<input autocapitalize="none" inputmode="url" id="pu" placeholder="https:// или @username в Telegram" value="${E(p.url)}"></label>

 <details ${p.code||p.dash?'open':''}><summary>Панель и исходники</summary><div class="stack" style="margin-top:12px"><label>Панель управления<input id="pd" placeholder="https://" value="${E(p.dash)}"></label><label>Репозиторий<input id="pc" placeholder="https://github.com/…" value="${E(p.code)}"></label></div></details>
 <label class="line"><input type="checkbox" id="pa" ${p.archived?'checked':''}>Оставить в архиве</label>
 <small>Только публичные HTTPS-ссылки. Не указывай пароли, вебхуки или токены.</small>
 ${btn('commit:'+(p.id||''),'Сохранить','check','solid')}`)
}
function commit(id){
 let title=clean($('#pt').value),type=$('#pk').value,info=clean($('#pi').value),url=clean($('#pu').value),code=clean($('#pc').value),dash=clean($('#pd').value),archived=$('#pa').checked;
 if(/^@[a-zA-Z0-9_]{5,32}$/.test(url))url='https://t.me/'+url.slice(1);
 if(!title)return toast('Укажи название проекта.');
 if([url,code,dash].some(x=>x&&!https(x)))return toast('Проверь HTTPS-ссылки. Убери секреты и данные для входа.');
 if(!archived&&!url&&!code&&!dash)return toast('Добавь публичную ссылку. Без ссылки проект можно сохранить в архив.');
 const p=project({id:id||uid(),title,type,info,url,code,dash,archived});
 if(id)state.custom=state.custom.map(v=>v.id===id?p:v);else state.custom.push(p);
 if(archived&&state.pinned===id)state.pinned='';
 const stored=save();go(archived?'archive':'library');if(stored)toast('Проект сохранён')
}

const mIndex=catalog.map(r=>norm(r[0])),example=catalog.findIndex(r=>r[1]==='554');
const marketOrder={};
function topItems(k){
 if(!marketOrder[k]){
  const vol=i=>catalog[i][k+1]+catalog[i][k+3];
  marketOrder[k]=[example,...catalog.map((r,i)=>i).filter(i=>i!==example).sort((a,b)=>vol(b)-vol(a))]
 }
 return marketOrder[k]
}
let mq='',onlyStars=false,selected=example,limit=45;
const itemIds=r=>r[1]?'ID '+r[1].split(',').join(', '):'Без ID';
const metric=(name,value,c='')=>`<div class="metric mono"><small>${E(name)}</small><b class="${c}">${E(value)}</b></div>`;
function findItems(q,starred=false){
 q=norm(q);if(!q)return starred?[...state.stars]:topItems(state.server);const pieces=q.split(/\s+/),byId=/^\d+$/.test(q),hits=[],first=[];
 for(let i=0;i<catalog.length;i++){
  if(starred&&!state.stars.includes(i))continue;
  if((byId&&catalog[i][1].split(',').includes(q))||mIndex[i]===q)first.push(i);
  else if(!q||pieces.every(x=>mIndex[i].includes(x)))hits.push(i)
 }
 return first.concat(hits)
}
function market(){
 return `<div class="row wrap"><div class="line"><button class="chip ${state.server===2?'on':''}" data-go="city:2">Casa Grande</button><button class="chip ${state.server===6?'on':''}" data-go="city:6">Vice City</button></div>
 <small>Архив за 18.10–16.11.2026 · ${state.server===2?'SA$':'VC$'}</small></div>
 <div class="split space"><div class="box pad stack">
 <div class="line"><input id="mq" type="search" aria-label="Поиск предметов" placeholder="Название или ID предмета" value="${E(mq)}">${rnd('filter','star','Только избранное','border mark '+(onlyStars?'ok':''))}</div>
 <div class="row"><small id="mcount"></small><small>Средняя продажа</small></div><div class="feed" id="items"></div></div>
 <div class="box pad stack" id="trade"></div></div>`
}
const star=i=>rnd('star:'+i,'star',state.stars.includes(i)?'Убрать из избранного':'В избранное','mark '+(state.stars.includes(i)?'ok':''));
function marketView(){
 $('#mq').oninput=e=>{mq=e.target.value;limit=45;listMarket(true);$('#items').scrollTop=0};
 listMarket(false);trade()
}
function listMarket(reset){
 const k=state.server,hits=findItems(mq,onlyStars);
 if(reset||!hits.includes(selected))selected=hits[0]??-1;
 $('#mcount').textContent=(onlyStars?'Избранное · ':'Найдено · ')+num(hits.length);
 $('#items').innerHTML=hits.slice(0,limit).map(i=>{
  const r=catalog[i];return `<div class="listrow">${star(i)}<button class="hit ${i===selected?'active':''}" data-go="item:${i}"><span class="ellipsis">${E(r[0])}<small class="ellipsis">${E(itemIds(r))}</small></span><b class="mono">${r[k+1]?cash(r[k]):'—'}</b></button></div>`
 }).join('')+(hits.length>limit?btn('more','Показать ещё','plus','full mini'):hits.length?'':empty(onlyStars?'Ничего не найдено. Выключи фильтр со звездой.':'Попробуй другой ID или часть названия.'));
 if(reset)trade()
}
function trade(){
 const r=catalog[selected],k=state.server,box=$('#trade');
 box.oninput=null;if(!r){box.innerHTML=empty('Выбери предмет для расчёта сделки.');return}
 const sell=r[k+1]?r[k]:'',buy=r[k+3]?r[k+2]:'';
 box.innerHTML=`<div class="row"><div class="grow break"><h2>${E(r[0])}</h2><small>${E(itemIds(r))}</small></div>${star(selected)}</div>
 <div class="half">${metric('Продажа · '+num(r[k+1])+' шт.',sell===''?'—':cash(sell))}${metric('Скупка · '+num(r[k+3])+' шт.',buy===''?'—':cash(buy))}</div>
 <small>Средние цены прошлых сделок по названию. Прочерк означает, что в архиве нет сделок.</small>
 <h3>Калькулятор сделки</h3><div class="half">
 <label>Покупка за шт.<input id="buy" type="number" inputmode="decimal" min="0" placeholder="0" value="${buy}"></label>
 <label>Продажа за шт.<input id="sell" type="number" inputmode="decimal" min="0" placeholder="0" value="${sell}"></label>
 <label>Количество<input id="qty" type="number" inputmode="numeric" value="1" min="1" step="1"></label>
 <label>Комиссия, %<input id="fee" type="number" inputmode="decimal" min="0" max="100" step=".1" value="0"></label></div>
 <div id="result" aria-live="polite"></div>`;
 box.oninput=calculate;calculate()
}
function calculate(){
 const fields=['#buy','#sell','#qty','#fee'].map(x=>$(x).valueAsNumber),[b,s,q,f]=fields;
 const result=$('#result'),sum=q*(s*(1-f/100)-b);
 if(!fields.every(x=>Number.isFinite(x)&&x>=0)||q<1||!Number.isInteger(q)||f>100||q*Math.max(s,b)>Number.MAX_SAFE_INTEGER){result.innerHTML='<small>Заполни обе цены и количество. Комиссия от 0 до 100%.</small>';return}
 result.innerHTML=metric('Итог с комиссией · '+(state.server===2?'SA$':'VC$'),(sum>0?'+':'')+cash(sum),sum>=0?'good':'bad')
}
function toggleStar(i){
 const a=state.stars,last=selected;
 if(a.includes(i))state.stars=a.filter(n=>n!==i);
 else if(a.length>=200)return toast('В избранном уже 200 предметов.');
 else a.push(i);
 save();listMarket(false);
 if(last!==selected)trade();else if(i===selected)$('#trade .mark').outerHTML=star(i)
}


const scenes=packs.flatMap(([group,rows],g)=>rows.map(([title,...lines])=>({g,group,title,text:lines.join('\n')}))).map((d,i)=>({...d,id:'s'+i}));
const sceneList=()=>[...state.drafts.map(d=>({...d,g:-2,group:'Мои сцены'})),...scenes];
let category=1,rq='',editing={...scenes.find(s=>s.g===1)},dirty=false;
const draftKey=storageKey+'.unsaved';
function cacheEdit(){
 if(readOnly)return;
 try{
  if(dirty)localStorage.setItem(draftKey,JSON.stringify({id:editing.id,title:editing.title,text:editing.text}));
  else localStorage.removeItem(draftKey);
 }catch{storageWarning('Черновик не сохранён. Скопируй текст перед выходом.')}
}
function restoreEdit(){
 try{
  const d=JSON.parse(localStorage.getItem(draftKey)||'null');
  if(!d||typeof d.text!=='string'||typeof d.title!=='string')return;
  const old=sceneList().find(s=>s.id===d.id);
  editing={...(old||{id:'',g:-2,group:'Черновик'}),title:d.title.slice(0,60),text:d.text.slice(0,3000)};
  dirty=true;category=editing.g;
 }catch{}
}
let replacements={name:'Иван Петров',rank:'Врач',tag:'ДМЦ',place:'приёмная',org:'Больница'};
const fieldNames={name:'Имя',rank:'Должность',tag:'Тег',place:'Место',org:'Организация'};
const options=(names,n,offset=0)=>names.map((s,i)=>`<option value="${i+offset}" ${i+offset===n?'selected':''}>${E(s)}</option>`).join('');
function studio(){
 return `<div class="split rev"><div class="box pad stack"><div class="row"><h3>Сценарии</h3>${btn('blank','Новый','plus','mini')}</div>
 <input id="rq" type="search" aria-label="Поиск сценариев" placeholder="Поиск по всем сценариям" value="${E(rq)}">
 <select id="group" aria-label="Группа сценариев">${options(['Мои сцены ('+state.drafts.length+')','Все группы',...packs.map(p=>p[0])],category,-2)}</select>
 <div class="feed" id="scenes"></div></div>
 <div class="stack"><div id="editor" class="box pad stack"></div>
 <div class="box pad stack"><div class="row wrap"><h3>Репетиция</h3>${btn('fields','Подстановки','edit','light mini')}</div>
 <div class="line wrap"><label class="grow">Пауза между строками<select id="delay">${options(Array.from({length:12},(_,i)=>(i+4)+' сек.'),state.delay,4)}</select></label>
 <div id="runner">${btn('run','Начать','play','solid')}</div></div><div class="chat" aria-live="polite" id="chat">Реплики появятся только здесь. Чат игры не затрагивается.</div></div></div></div>`
}
function rpView(){
 $('#rq').oninput=e=>{rq=e.target.value;category=-1;$('#group').value=-1;listRP()};
 $('#group').onchange=e=>{category=+e.target.value;$('#rq').value=rq='';listRP()};
 $('#delay').onchange=e=>{state.delay=+e.target.value;stopSim();save()};
 listRP();showRP()
}
function listRP(){
 const list=sceneList().filter(s=>(category===-1||s.g===category)&&norm(s.group+' '+s.title+' '+s.text).includes(norm(rq)));
 $('#scenes').innerHTML=list.map(s=>`<button data-go="scene:${s.id}" class="hit ${editing.id===s.id?'active':''}"><span class="break">${E(s.title)}<small style="display:block">${category===-1?E(s.group)+' · ':''}${s.text.split('\n').length} стр.</small></span>${I('next')}</button>`).join('')||empty('Нет сценариев. Можно создать свой.')
}
function showRP(){
 const d=editing,own=okid(d.id);
 $('#editor').innerHTML=`<div class="row wrap"><h3>Редактор</h3>${tag(d.group||'Новая сцена','orange')}</div>
 <input id="scTitle" aria-label="Название сцены" maxlength="60" placeholder="Название сцены" value="${E(d.title)}">
 <textarea rows="7" id="scLines" aria-label="Текст сценария" maxlength="3000" placeholder="По одной реплике на строку">${E(d.text)}</textarea>
 <small id="rpStatus"></small><div class="line wrap">${btn('saveRP','Сохранить','check','solid mini')}${btn('copy','Копировать','copy','mini')}${rnd('txt',apk?'share':'down',apk?'Поделиться сценой':'Скачать TXT','border')}${own?rnd('dropRP','bin','Удалить сцену'):''}</div>
 ${apk?btn('panel','Показать поверх игры','play','solid'):''}
 <small>На ПК открой <b>/whstudio</b> и вставь текст в поле реплик. Встроенные сценарии остаются без изменений.</small>`;
 $('#scTitle').oninput=$('#scLines').oninput=()=>{stopSim();editing.title=$('#scTitle').value;editing.text=$('#scLines').value;dirty=true;cacheEdit();statusRP()};statusRP()
}
function pickRP(id){
 const act=()=>{
  const d=sceneList().find(s=>s.id===id);editing=d?{...d}:{title:'',text:'',id:''};dirty=false;cacheEdit();stopSim();
  if(tab!=='rp'){category=d?.g??-2;rq='';go('rp')}else {close();showRP();listRP();$('#chat').textContent='Нажми «Начать», чтобы проверить реплики.'}
  if(innerWidth<=744)$('#editor').scrollIntoView({block:'start'});if(!d)$('#scTitle').focus()
 };
 if(dirty)confirmBox('Сменить сцену?','В текущей сцене остались несохранённые изменения.',act,'Сменить');else act()
}
const lines=()=>editing.text.split(/\r?\n/).map(clean).filter(Boolean);
const expand=s=>s.replace(/\{(name|rank|place|org|tag)\}/g,(m,k)=>replacements[k]||m);
function problem(item=editing){
 const list=item.text.split(/\r?\n/).map(clean).filter(Boolean);if(!list.length||list.length>12)return 'Для WorkHelper нужно от 1 до 12 реплик.';
 if(new Blob([item.text]).size>4224)return 'Сократи общий текст до 4 224 байт.';
 for(const [j,l] of list.entries()){
  const p='Строка '+(j+1)+'. ',s=expand(l);
  if(/[{}]/.test(s))return p+'Проверь переменные в фигурных скобках.';
  if(s.startsWith('/')&&!/^\/(me|do|todo|r|d) +\S/i.test(s))return p+'Доступны /me, /do, /todo, /r и /d.';
  if(s.length>128||new Blob([l]).size>350)return p+'Лимит после подстановки — 128 символов.';
  if(/[\x00-\x1f\x7f]|\p{Extended_Pictographic}/u.test(s))return p+'Убери управляющие символы или эмодзи.'
 }
 return ''
}
function statusRP(){
 const msg=problem();$('#rpStatus').className=msg?'bad':'';
 $('#rpStatus').textContent=msg||lines().length+' из 12 строк · '+(dirty?'Черновик · нажми «Сохранить»':'Готово к репетиции')
}
function saveRP(){
 const title=clean(editing.title),text=clean(editing.text);
 if(!title||title.includes('##')||new Blob([title]).size>96)return toast('Укажи короткое название без ## (до 96 байт).');
 if(!text)return toast('Добавь реплики.');
 const edit=okid(editing.id),d={id:edit?editing.id:uid(),title,text};
 if(!edit&&state.drafts.length>=35)return toast('Можно сохранить до 35 своих сцен.');
 state.drafts=[d,...state.drafts.filter(x=>x.id!==d.id)];
 const stored=save();
 editing={...d,g:-2,group:'Мои сцены'};category=-2;rq='';dirty=!stored;cacheEdit();go('rp',false);if(stored)toast(problem()?'Сохранено как черновик. Проверь предупреждение.':'Сцена сохранена')
}
let fromPanel=null;
function fields(){
 pop('Мои данные',`<small>Применяются в репетиции и панели. В исходном тексте сохраняются переменные WorkHelper.</small>${Object.entries(fieldNames).map(([k,v])=>`<label>${v} {${k}}<input id="f_${k}" maxlength="45" value="${E(replacements[k])}"></label>`).join('')}${btn('setFields','Применить','check','solid')}`)
}
function stopSim(){
 clearInterval(simTimer);simTimer=null;
 if($('#runner'))$('#runner').innerHTML=btn('run','Начать','play','solid')
}
function rehearse(){
 if(simTimer){stopSim();return}
 if(problem())return toast(problem());
 const list=lines().map(expand),chat=$('#chat');let n=0;chat.textContent='';
 const play=()=>{const el=document.createElement('div');el.textContent=list[n++];chat.append(el);chat.scrollTop=chat.scrollHeight;if(n===list.length)stopSim()};
 $('#runner').innerHTML=btn('run','Стоп','stop');simTimer=setInterval(play,state.delay*1000);play()
}
async function copyScene(){
 const text=clean(editing.text);if(!text)return toast('Добавь реплики.');
 if(await clip(text,$('#scLines')))toast('Сцена скопирована.');
}

const pad2=x=>String(x).padStart(2,'0'),hms=t=>{const s=Math.floor(Math.max(0,t)/1000);return pad2(Math.floor(s/3600))+':'+pad2(Math.floor(s/60)%60)+':'+pad2(s%60)};
const total=(s,x=0)=>s.events.reduce((a,e)=>!x||Math.sign(e.sum)===x?a+e.sum:a,0);
const clock=t=>new Date(t).toLocaleTimeString('ru-RU',{hour:'2-digit',minute:'2-digit'});
const ledger=s=>s.events.slice().reverse().map(e=>`<div class="row"><div class="break grow">${E(e.label|| (e.sum>0?'Доход':'Расход'))} <small>${clock(e.at)}</small></div><b class="mono ${e.sum>=0?'good':'bad'}">${e.sum>0?'+':'−'}${cash(Math.abs(e.sum))}</b></div>`).join('');
function shifts(){
 const s=state.active;return `<div class="split"><div class="box pad stack">${s?
 `<div class="row wrap"><h2 class="break">${E(s.name)}</h2>${tag('Идёт смена','green')}</div><div class="metric mono"><small>Время на работе</small><strong id="watch"></strong><small id="rate"></small></div>
 <div class="half">${metric('Доход',cash(total(s,1)),'good')}${metric('Расходы',cash(-total(s,-1)))}</div>
 <div class="row wrap"><h3>Чистый доход</h3><h2 class="mono brand">${cash(total(s))}</h2></div>
 <div class="half"><label>Сумма, $<input id="amount" type="number" inputmode="numeric" min="1" step="1" placeholder="10 000"></label><label>Комментарий<input id="memo" maxlength="64" placeholder="Например, аренда"></label></div>
 <div class="half">${btn('entry:1','Доход','plus','solid')}${btn('entry:-1','Расход','down')}</div>
 ${s.events.length?`<div class="row"><h3>Операции</h3>${btn('undo','Отменить последнюю','','mini light')}</div><div class="feed stack">${ledger(s)}</div>`:''}
 ${btn('finish','Завершить смену','stop','full')}`:
 `<div class="line">${obj(15)}<h2>Новая смена</h2></div><p>Укажи работу, запусти таймер и вноси доходы и расходы вручную. Время продолжит идти, даже если ты закроешь лаунчер.</p>
 <label>Работа или организация<input id="job" maxlength="42" placeholder="Например, больница"></label>${btn('begin','Начать смену','play','solid')}<small>Журнал хранится в профиле лаунчера. Он ведётся отдельно от внутриигрового счётчика.</small>`}</div>
 <div class="box pad stack"><div class="row"><h3>История смен</h3>${state.history.length||s?btn('csv','CSV','down','mini'):''}</div>
 ${state.history.length?metric('Итог по завершённым сменам',cash(state.history.reduce((a,h)=>a+total(h),0)),'brand')+`<div class="feed">${state.history.map((h,i)=>`<button class="hit" data-go="log:${i}"><span class="ellipsis">${E(h.name)}<small class="ellipsis">${day(h.start)} · ${hms(h.end-h.start)}</small></span><b class="mono">${cash(total(h))}</b></button>`).join('')}</div>`:empty('Здесь появятся завершённые смены.')}
 <small>Сохраняются последние 40 смен. В каждой может быть до 150 операций.</small></div></div>`
}
function timer(){
 const s=state.active;if(!s||!$('#watch'))return;const t=Date.now()-s.start;
 $('#watch').textContent=hms(t);$('#rate').textContent=t<60000?'Доход в час появится через минуту':cash(Math.round(total(s)*36e5/t))+' в час'
}
function logShift(i){
 const h=state.history[i];pop(h.name,`<p>${day(h.start)} · ${clock(h.start)} – ${clock(h.end)}</p><div class="half">${metric('Длительность',hms(h.end-h.start))}${metric('Итог',cash(total(h)))}</div>${ledger(h)||'<small>Без операций</small>'}${btn('clearShift:'+i,'Удалить запись','bin','light')}`)
}
function csv(){
 const rows=[['Смена','Начало','Конец','Длительность','Операция','Комментарий','Сумма','Итог за смену']];
 const stamp=v=>new Date(v).toLocaleString('ru-RU');
 for(const h of [state.active,...state.history].filter(Boolean)){
  const a=[h.name,stamp(h.start),h.end?stamp(h.end):'Идёт',hms((h.end||Date.now())-h.start)];
  h.events.forEach(e=>rows.push([...a,stamp(e.at),e.label,e.sum,'']));rows.push([...a,'Итого','','',total(h)])
 }
 const quote=x=>typeof x==='number'?String(x):'"'+(/^[\s]*[=@+\-]/.test(x)?"'":'')+x.replace(/"/g,'""')+'"';
 download('FEP-Shifts.csv','\ufeff'+rows.map(r=>r.map(quote).join(';')).join('\r\n'),'text/csv;charset=utf-8')
}
function settings(){
 return `<div class="split"><div class="stack"><div class="box pad stack"><h3>Оформление</h3>
 <div class="row wrap"><p>Акцентный цвет</p><div class="line">${colors.map((c,i)=>`<button class="color ${state.accent===c?'sel':''}" data-go="color:${i}" style="background:${c}" aria-label="${['Оранжевый','Мятный','Сиреневый','Голубой'][i]}"></button>`).join('')}</div></div>
 <label class="line"><input type="checkbox" id="quiet" ${state.quiet?'checked':''}>Уменьшить движение</label></div>
 <div class="box pad stack"><h3>Локальный профиль</h3>
 <p class="word">Данные хранятся на устройстве. Сохрани копию перед удалением приложения или очисткой данных.</p>
 <div class="half">${metric('Свои проекты',state.custom.length)}${metric('Избранное рынка',state.stars.length)}${metric('Мои сцены',state.drafts.length)}${metric('История смен',state.history.length)}</div>
 <div class="line wrap">${btn('export','Экспорт JSON',apk?'share':'down','solid mini')}${btn('paste','Импорт','up','mini')}<input hidden type="file" id="importer" accept=".json,application/json"></div>
 <small>Профиль совместим с FEP Launcher 1.0 для ПК. Переносятся ссылки и личные записи. После импорта на ПК заново выбери привязанные EXE.</small></div></div>
 <div class="box pad stack"><div class="row"><h3>FEP Mobile</h3>${tag('1.0 · Бета 2','orange')}</div><p class="word">Рынок, редактор и таймер работают без сети. Ссылки на внешние проекты открываются отдельно. Данные не синхронизируются автоматически.</p>${btn('go:wh','Открыть WorkHelper','grid','light')}${ext(repo,'WorkHelper на GitHub','git','light')}</div>${aboutCard()}</div>`
}

function exportState(){
 const data={...state,az:'',azFile:'',custom:state.custom.map(p=>({...p,app:'',file:''}))};
 download('FEP-Profile.json',JSON.stringify(data),'application/json')
}
async function importState(file){
 if(!file)return;
 try{
  if(file.size>1100000)throw Error();
  const data=JSON.parse(await file.text());
  if(!data||data.version!==1||!['custom','stars','history','drafts'].every(k=>Array.isArray(data[k]))||!data.custom.every(p=>p&&(!p.url||https(p.url))&&(!p.code||https(p.code))&&(!p.dash||https(p.dash))))throw Error();
  const next=hydrate(data);next.az=next.azFile='';next.custom.forEach(p=>p.app=p.file='');
  if(['custom','stars','history','drafts'].some(k=>next[k].length!==data[k].length)||new Set(next.custom.map(p=>p.id)).size!==next.custom.length||new Blob([JSON.stringify(next)]).size>258000)throw Error();
  confirmBox('Заменить текущий профиль?',`Будут загружены проекты (${next.custom.length}), сцены (${next.drafts.length}) и завершённые смены (${next.history.length}). Личные записи и текущая смена будут заменены.`,()=>{
   state=next;editing={...scenes.find(s=>s.g===1)};dirty=false;cacheEdit();category=1;rq=mq='';onlyStars=false;selected=example;style();save();go('settings');toast('Профиль загружен')
  },'Загрузить')
 }catch{toast('Не удалось открыть профиль. Выбери JSON из FEP Launcher 1.0.')}
}
function search(){
 pop('Поиск по лаунчеру',`<input autofocus id="query" type="search" placeholder="Проект, ID предмета или сценарий"><div id="found" class="feed"></div>`,620);
 const hit=(a,t,d,i)=>`<button class="hit" data-go="${a}">${I(i)}<span class="grow break">${E(t)}<small style="display:block">${E(d)}</small></span>${I('next')}</button>`;
 function draw(){
  const q=norm($('#query').value);
  let rows=all().filter(p=>!q||norm([p.title,p.type,p.info].join(' ')).includes(q)).slice(0,7).map(p=>hit((builtin.includes(p)?'go:':'project:')+p.id,p.title,p.archived?'В архиве':p.type,p.icon||'grid'));
  for(const k of ['library','archive','news','settings'])if(norm(pages[k]).includes(q))rows.push(hit('go:'+k,pages[k],'Раздел','grid'));
  if(q){
   rows.push(...sceneList().filter(s=>norm(s.title+' '+s.group).includes(q)).slice(0,5).map(s=>hit('scene:'+s.id,s.title,s.group,'rp')));
   rows.push(...findItems(q).slice(0,6).map(i=>hit('jump:'+i,catalog[i][0],itemIds(catalog[i]),'market')))
  }
  $('#found').innerHTML=rows.join('')||empty('Попробуй другое название или ID.')
 }
 draw();$('#query').oninput=draw;$('#query').onkeydown=e=>{if(e.key==='Enter')$('#found button')?.click()}
}



function persistShift(){save();go('time',false)}
async function action(a,id){
 const p=id&&get(id),s=state.active;
 switch(a){
  case 'go':return go(id);
  case 'close':return close();

  case 'search':return search();
  case 'add':return editor();
  case 'project':return projectInfo(id);
  case 'edit':return editor(p);
  case 'pin':
   if(!p||p.archived)return;
   state.pinned=state.pinned===id?'':id;save();go('home');return;
  case 'archive':
   if(p.archived&&!p.url&&!p.app&&!p.code&&!p.dash){editor({...p,archived:false});return toast('Для возврата добавь публичную ссылку.')}
   p.archived=!p.archived;if(state.pinned===id)state.pinned='';save();go(p.archived?'archive':'library');return;
  case 'delete':return confirmBox('Удалить карточку?',p.title+' исчезнет из профиля. Сам проект останется доступен по ссылке.',()=>{state.custom=state.custom.filter(x=>x.id!==id);if(state.pinned===id)state.pinned='';save();go(tab,false)},'Удалить');
  case 'commit':return commit(id);
  case 'back':return back();
  case 'command':{const cmd=commandList[+id][0];if(await clip(cmd))toast('Скопировано '+cmd);else transfer('Команда для ПК',cmd);return}
  case 'paste':return importBox();
  case 'loadtext':return importState(new Blob([clean($('#inText').value)]));
  case 'copyText':if(await clip($('#transferText').value,$('#transferText'))){close();toast('Скопировано')}return;
  case 'shareText':{
   const text=$('#transferText').value;
   if(apk){if(prompt('FEP_SHARE',text)!=='ok')toast('Выбери «Копировать».');return}
   try{await navigator.share({text})}catch(err){if(err.name!=='AbortError')toast('Выбери «Копировать».')}return
  }
  case 'star':return toggleStar(+id);
  case 'city':state.server=+id;save();go('market',false);return;
  case 'item':selected=+id;listMarket(false);trade();if(innerWidth<=744)$('#trade').scrollIntoView({block:'start'});return;
  case 'filter':onlyStars=!onlyStars;limit=45;go('market',false);return;
  case 'more':limit+=45;listMarket(false);return;
  case 'jump':selected=+id;onlyStars=false;mq=catalog[selected][0];limit=45;go('market');if(innerWidth<=744)$('#trade').scrollIntoView({block:'start'});return;
  case 'scene':return pickRP(id);
  case 'blank':return pickRP('');
  case 'run':return rehearse();
  case 'credit':if(await clip(credits))toast('Подпись скопирована');else transfer('Автор проекта',credits);return;
  case 'panel':return panelPicker();
  case 'float':return startPanel(id==='play');
  case 'endpanel':if(apk&&prompt('FEP_STOP','')==='ok'){close();toast('Панель закрыта.')}return;
  case 'panelFields':fromPanel=[$('#inGameScene').value,$('#gameDelay').value];return fields();
  case 'fields':fromPanel=null;return fields();
  case 'setFields':for(const k of Object.keys(fieldNames))replacements[k]=clean($('#f_'+k).value);close();stopSim();if($('#rpStatus'))statusRP();
   if(fromPanel){const [id,delay]=fromPanel;fromPanel=null;panelPicker();$('#inGameScene').value=id;$('#gameDelay').value=delay;$('#inGameScene').onchange()}return;
  case 'saveRP':return saveRP();
  case 'copy':return copyScene();
  case 'txt':if(!clean(editing.text))return toast('Добавь реплики.');return download('FEP-RP.txt',editing.text);
  case 'dropRP':return confirmBox('Удалить свою сцену?',editing.title,()=>{state.drafts=state.drafts.filter(x=>x.id!==editing.id);dirty=false;cacheEdit();editing={...scenes[0]};category=0;rq='';save();go('rp',false)},'Удалить');
  case 'begin':if(!s){state.active={name:clean($('#job').value)||'Смена',start:Date.now(),end:0,events:[]};persistShift()}return;
  case 'entry':{
   const sum=$('#amount').valueAsNumber;
   if(!Number.isSafeInteger(sum)||sum<1||sum>1e12)return toast('Введи целую положительную сумму до 1 трлн.');
   if(s.events.length>=150)return toast('Достигнут лимит в 150 операций.');
   s.events.push({sum:sum*Number(id),at:Date.now(),label:clean($('#memo').value)});persistShift();return
  }
  case 'undo':return confirmBox('Убрать последнюю операцию?',cash(s.events[s.events.length-1].sum),()=>{s.events.pop();persistShift()},'Убрать');
  case 'finish':return confirmBox('Завершить смену?',s.name+' · '+hms(Date.now()-s.start)+' · '+cash(total(s))+(state.history.length===40?' Старейшая запись будет заменена.':''),()=>{s.end=Date.now();state.history.unshift(s);state.history.length=Math.min(40,state.history.length);state.active=null;persistShift()},'Завершить');
  case 'log':return logShift(+id);
  case 'clearShift':return confirmBox('Удалить смену?',state.history[id].name+' · '+day(state.history[id].start),()=>{state.history.splice(+id,1);persistShift()},'Удалить');
  case 'csv':return csv();
  case 'color':state.accent=colors[+id];style();save();go(tab,false);return;
  case 'export':return exportState();
  case 'import':$('#importer').value='';$('#importer').click();return
 }
}
document.addEventListener('click',e=>{
 
 if(e.target===modal){const r=modal.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)close();return}
 const b=e.target.closest('[data-go]');
 if(!b){if(!e.target.closest('button,a'))e.target.closest('.proj')?.querySelector('.btn')?.click();return}
 const [key,id]=b.dataset.go.split(':');action(key,id).catch(err=>toast(err.message||'Не удалось выполнить действие.'))
});
document.addEventListener('change',e=>{
 if(e.target.id==='quiet'){state.quiet=e.target.checked;style();save()}
 if(e.target.id==='importer'){const f=e.target.files[0];if(f)importState(f)}
});
document.addEventListener('visibilitychange',()=>{
 if(document.hidden&&simTimer){stopSim();if($('#chat'))$('#chat').textContent+='\nРепетиция остановлена при сворачивании приложения.'}
 if(!document.hidden&&tab==='time')timer()
});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&!modal.open)back();
 if((e.ctrlKey||e.metaKey)&&e.code==='KeyK'){e.preventDefault();if(!modal.open)search()}
});
async function boot(){
 try{state=hydrate(JSON.parse(localStorage.getItem(storageKey)||'{}'))}
 catch{state=hydrate();warn='Профиль недоступен. Открыта временная сессия.';readOnly=true}
 restoreEdit();style();go('home');if(readOnly)storageWarning('Локальный профиль недоступен. Настройки и записи сохраняются только до закрытия окна.');setInterval(()=>{if(tab==='time'&&state.active)timer()},1000);
 try{history.replaceState({page:'home'},'')}catch{}
}

boot();

