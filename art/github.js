// Run from the project root after node art/sky.js. All cover art is local.
const fs = require('fs')
let scene = fs.readFileSync('build/sky.svg','utf8').replace(/^<svg[^>]*>/,'').split('<defs><clipPath id="cut1">')[0]
const svg = (width,height,contents) => '<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+height+'" viewBox="0 0 '+width+' '+height+'">'+contents+'</svg>'
const text = (x,y,size,weight,space,fill,value) => '<text x="'+x+'" y="'+y+'" font-family="Inter, Arial, sans-serif" font-size="'+size+'" font-weight="'+weight+'" letter-spacing="'+space+'" fill="'+fill+'">'+value+'</text>'
const path = (d,fill) => '<path d="'+d+'" fill="'+fill+'"/>'
const write = (slug,src) => fs.writeFileSync('build/'+slug+'.svg',src)
const peach='#ffad7d', white='#fff8fc'
write('cover',svg(1280,312,
  '<rect width="1280" height="312" rx="26" fill="#2b2138"/><g transform="scale(2)">'+scene+'</g>'+
  '<defs><linearGradient id="shade"><stop stop-color="#22182f" stop-opacity=".24"/><stop offset=".37" stop-color="#24192f" stop-opacity=".83"/><stop offset=".53" stop-color="#21172a" stop-opacity=".62"/><stop offset=".66" stop-color="#2b2138" stop-opacity="0"/></linearGradient></defs><rect width="1280" height="312" rx="26" fill="url(#shade)"/>'+
  '<g transform="translate(61,56)">'+path('M0 22L10 0H19L9 22Z M14 22L24 0H33L23 22Z M28 22L38 0H47L37 22Z',peach)+'</g>'+
  text(125,75,22,650,2.2,peach,'FEP MODS')+
  text(284,75,22,400,2,'#ac8ca4','/')+
  text(313,75,22,600,2.4,'#e1cddf','ARIZONA RP')+
  text(54,180,90,800,-4.2,white,'WorkHelper')+
  '<rect x="569" y="126" width="125" height="46" rx="13" fill="'+peach+'"/>'+
  text(585,158,26,800,1.3,'#2b1933','ULTRA')+
  text(61,246,29,500,-.4,'#e7dce9','Отыгровки, рынок и учёт смен в одном меню')
))
const makeBtn = (name,w,title,icon,primary=false)=>{
  const ink=primary?'#271931':'#f3edff'
  const box='<rect width="'+w+'" height="60" rx="14" fill="'+(primary?peach:'#302b43')+'"/>'
  let mark='<g fill="none" stroke="'+(primary?ink:peach)+'" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" transform="translate(21 17)"><path d="'+icon+'"/></g>'
  write(name,svg(w,60,box+mark+text(59,38,21,650,-.35,ink,title)))
}
makeBtn('setup',253,'Скачать для ПК','M12 2V17M6 11L12 17L18 11M2 17V23H22V17',true)
makeBtn('zip',208,'Архив ZIP','M3 9H21V23H3ZM1 3H23V9H1ZM9 14H15')
makeBtn('lua',200,'Файл Lua','M7 6L1 13L7 20M18 6L24 13L18 20M15 3L10 23')

