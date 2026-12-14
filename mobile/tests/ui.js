// UI tests run only on a temporary copy of the bundled page.
(async()=>{
 const assert=(cond,msg)=>{if(!cond)throw new Error(msg)};
 const click=key=>{const el=$('[data-go="'+key+'"]');assert(el, 'button '+key);el.click()};
 const fill=(selector,text,ev='input')=>{let el=$(selector);assert(el,selector);el.value=text;el.dispatchEvent(new Event(ev,{bubbles:true}))};
 const tick=()=>new Promise(resolve=>setTimeout(resolve,10));
 const ensure=async f=>{for(let i=0;i<50&&!f();i++)await tick();assert(f(),'not ready')};
 await ensure(()=>$('.banner'));
 const checkWidth=()=>assert($('#dock').getBoundingClientRect().height>10&&document.body.scrollWidth<=innerWidth+1,tab+' overflow '+document.body.scrollWidth+' / '+innerWidth);
 assert(state.custom.length===2&&state.custom.every(p=>p.archived),'archived bots');
 assert(catalog.length===10845&&scenes.length===108,'counts');
 assert($('a[href="'+supportURL+'"]')&&$('.aboutFep').innerText.includes('FEP mods'),'support page');
 assert(!document.body.innerText.includes('MerchantId')&&!document.body.innerText.includes('X-Secret'),'no credential prompt');
 if(!apk)assert(!$('[data-go="panel"]'),'no fake web panel');
 const first=editing;
 for(const scene of scenes){editing=scene;assert(!problem(),scene.title+' '+problem())}
 editing=first;
 for(const k of Object.keys(pages)){go(k);checkWidth()}
 click('go:library');click('go:archive');assert($('#stage').textContent.includes('Nexora'),'discord');
 click('project:vpn');click('archive:vpn');assert(!$('#pa').checked,'edit before return');fill('#pu','@fep_mock');click('commit:vpn');
 assert(get('vpn').url==='https://t.me/fep_mock'&&!get('vpn').archived,'telegram');
 click('project:vpn');click('pin:vpn');assert($('.banner')&&$('.banner .btn').href==='https://t.me/fep_mock','pin project');
 click('project:vpn');click('archive:vpn');assert(!state.pinned,'clear pin');assert(get('vpn').archived,'restore');
 click('go:library');click('add');fill('#pt','Test <X>');fill('#pu','javascript:alert(1)');click('commit:');assert($('#err').textContent.length,'url validation');
 fill('#pu','https://example.org/');click('commit:');assert(state.custom.length===3&&!$('#stage x'),'escaped');
 const id=state.custom[2].id;click('project:'+id);click('delete:'+id);$('#confirm').click();assert(!get(id),'delete');
 click('search');fill('#query','554');$('#found [data-go^="jump:"]').click();
 assert(tab==='market'&&$('#trade h2').textContent==='Twin Turbo','market search ID');
 fill('#mq','twin turbo');assert($('#buy').value==='18677259','buy casa grande');click('city:6');assert($('#sell').value==='263762','sell vice city');
 $('#trade .mark').click();click('filter');assert($('#items .hit')&&state.stars.length===1,'stars');
 fill('#buy','100');fill('#sell','180');fill('#qty','5');fill('#fee','10');assert($('#result b').textContent==='+$310','profit');
 fill('#qty','0');assert(!$('#result b'),'zero quantity');fill('#mq','zzzNoResult');assert(!$('#trade h2'),'no result');
 click('go:rp');click('blank');fill('#scTitle','Проверка');fill('#scLines','/foo wrong');assert(problem(),'bad command');
 fill('#scLines','Привет, {name}!\n/me открывает журнал.');
 assert(JSON.parse(localStorage.getItem(draftKey)).title==='Проверка','draft cache');editing={};restoreEdit();assert(editing.title==='Проверка','restore draft');
 click('fields');fill('#f_name','Иван');click('setFields');click('run');assert($('#chat').textContent==='Привет, Иван!'&&simTimer,'first line');click('run');assert(!simTimer,'stopped');
 click('saveRP');assert(!localStorage.getItem(draftKey),'draft discarded after save');assert(state.drafts.length===1&&state.drafts[0].text.includes('{name}'),'draft');
 click('go:time');fill('#job','=demo');click('begin');fill('#amount','10000');click('entry:1');fill('#amount','800');click('entry:-1');
 assert(total(state.active)===9200&&$('#watch'),'net income');click('finish');$('#confirm').click();assert(!state.active&&state.history.length===1,'completed');
 click('log:0');assert($('#modal').textContent.includes('Итог'),'log');click('close');
 const dl=download;let capture;download=(name,val)=>{capture=val};click('csv');assert(capture.includes("'=demo")&&capture.includes('9200'),'csv');click('go:settings');click('export');
 const profile=JSON.parse(capture);download=dl;
 assert(hydrate(profile).history[0].name==='=demo','rehydrate');click('color:1');$('#quiet').click();assert(state.quiet&&state.accent===colors[1],'style');
 await importState(new Blob(['{}']));assert(!$('#confirm'),'bad import');
 await importState(new Blob([capture]));$('#confirm').click();assert(!state.quiet&&state.accent===colors[0],'import');

 const saved=hydrate(JSON.parse(localStorage.getItem(storageKey)));assert(saved.stars.length===1&&saved.history.length===1&&saved.custom.length===2,'stored');
 click('go:home');click('go:wh');assert($('[data-go="command:0"]')&&!$('a[href$=".exe"]'),'no exe');
 assert(!document.body.innerText.includes('Запустить Arizona'),'no game launch');
 assert(document.querySelectorAll('#dock .tab').length===5,'navigation');
 click('go:home');click('go:settings');click('paste');fill('#inText',capture);click('loadtext');
 await ensure(()=>$('#confirm'));$('#confirm').click();
 assert(state.drafts.length===1&&state.stars.length===1,'import through UI');
 if(apk){
  let payload=null,stopped=false;
  window.prompt=(msg,val)=>{if(msg==='FEP_PANEL')payload=JSON.parse(val);if(msg==='FEP_STOP')stopped=true;return 'ok'};
  click('go:home');click('panel');
  assert($('#inGameScene').options.length===110,'scene choices');checkWidth();
  fill('#inGameScene','0','change');fill('#gameDelay','8','change');click('panelFields');
  fill('#f_name','Саша');click('setFields');assert($('#gameSample').innerText.includes('Саша'),'overlay substitutions');
  click('float:play');assert(payload&&payload.game&&payload.delay===8&&payload.lines[0]==='Привет, Саша!','launch game with custom scene');
  click('float:only');assert(payload.game===false,'panel only');click('endpanel');assert(stopped,'stop panel');
  click('go:rp');click('blank');fill('#scTitle','Проверка');fill('#scLines','/foo wrong');click('panel');payload=null;click('float:play');
  assert(!payload&&$('#err').textContent.length,'invalid command rejected');click('close');
  fill('#scTitle','Тест');fill('#scLines','Привет, {name}!');click('go:settings');
  let shareText='';
  window.prompt=(msg,val)=>{if(msg==='FEP_SHARE')shareText=val;return 'ok'};
  click('export');click('shareText');assert(JSON.parse(shareText).version===1,'Android profile export');click('close');
  click('go:rp');click('txt');click('shareText');assert(shareText.includes('{name}'),'Android scene export');click('close');
 }
 click('go:home');assert(!$('#saveWarning').textContent,'profile persistence');
 console.error('FEP_TEST_PASS '+(apk?'apk':'html')+' '+innerWidth+'x'+innerHeight);
})().catch(err=>console.error('FEP_TEST_FAIL '+err.message+' '+err.stack));
