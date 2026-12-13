// Original two-scene vector panorama for the session banner.
const fs=require('fs')
let s='<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="624" viewBox="0 0 640 312">'
const stop=(colors)=>colors.map((c,i)=>'<stop offset="'+i/(colors.length-1)+'" stop-color="#'+c.split(':')[0]+'" stop-opacity="'+(c.split(':')[1]||1)+'"/>').join('')
const grad=(id,c,h=0)=>s+='<linearGradient id="'+id+'" x1="0" x2="'+h+'" y1="0" y2="'+(1-h)+'">'+stop(c.split(' '))+'</linearGradient>'
let seed=39076
const u=()=>((seed=seed*16807%2147483647)-1)/2147483646
let fill=(c)=>c.startsWith('@')?'url(#'+c.slice(1)+')':'#'+c
const r=(x,y,w,h,c,a=1,rx=0)=>s+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="'+fill(c)+'" opacity="'+a+'" rx="'+rx+'"/>'
const p=(path,c,a=1)=>s+='<path d="'+path+'" fill="'+fill(c)+'" opacity="'+a+'"/>'
const dot=(x,y,rad,c,a=1)=>s+='<circle cx="'+x+'" cy="'+y+'" r="'+rad+'" fill="'+fill(c)+'" opacity="'+a+'"/>'
const line=(x,y,xx,yy,col,t=1,a=1)=>s+='<path d="M'+x+' '+y+' L'+xx+' '+yy+'" fill="none" stroke="'+fill(col)+'" stroke-width="'+t+'" opacity="'+a+'"/>'
for(let n=0;n<2;n++){
  let id=k=>k+n,g=k=>'@'+id(k)
  const far=n?'51478d':'c34e70',mid=n?'28336e':'703869',near=n?'121e45':'342247',fg=n?'0c132d':'19152f',sun=n?'ffe6be':'ffce81',light=n?'89dfff':'ffb77a'
  s+='<defs><clipPath id="cut'+n+'"><rect width="640" height="156" rx="13"/></clipPath>'
  grad(id('sky'),n?'101732 29307c 904dae ff91a2':'45275b a14375 fd6566 ffa759')
  grad(id('water'),n?'6c4a99 1c2659 111837':'d66282 532b66 231b3a')
  grad(id('fade'),n?'1a1b36 1a1b36 1a1b36:.88 1a1b36:.15 1a1b36:0':'2b2138 2b2138 2b2138:.88 2b2138:.15 2b2138:0',1)
  grad(id('orb'),n?'ffffff d6efff 95d5ff':'ffffca ffe495 ff9968')
  s+='<radialGradient id="glow'+n+'">'+stop((n?'a4d5ff:.9 8a9bff:.49 5b87ff:.12 507cff:0':'ffd961:1 ffa041:.66 ff6832:.19 ff8c32:0').split(' '))+'</radialGradient></defs>'
  s+='<g transform="translate(0 '+(156*n)+')" clip-path="url(#cut'+n+')">'
  r(0,0,640,102,g('sky'))
  for(let i=0;i<(n?155:37);i++)dot(155+u()*485,3+u()*(n?64:28),u()*.63+.19,'fff6db',.2+.65*u())
  dot(436,n?44:66,n?79:136,g('glow'))
  dot(436,n?44:66,n?19:40,g('orb'))
  if(n){
    for(let i=0;i<11;i++){let a=u()*6.28,z=u()*13;dot(436+z*Math.sin(a),44+z*Math.cos(a),.8+u()*2.2,'879cd8',.22)}
    for(let [x,y] of [[292,19],[562,17],[396,8],[523,33]]){
      p('M'+x+' '+y+'l.7 3.2 2.8 .8 -2.8 .8 -.7 3.5 -.7-3.5 -2.8-.8 2.8-.8z','f7e7ff',.87)
    }
  }else{
    for(let i=0;i<6;i++)r(394,67+i*4.5,85,1+i*.36,'ff905b',.64)
  }
  for(let i=0;i<13;i++){
    let x=169+u()*426,y=21+u()*58,w=u()*82+20
    p('M'+x+' '+y+'l'+w+' -2 -5 1 -12 1 -35 1z',n?'e9b5f9':'ffb595',.15+u()*.34)
  }
  p('M0 85L118 66 163 75 189 52 230 52 246 69 269 72 286 66 313 68 326 73 350 72 381 84 402 81 427 90 458 76 475 77 512 63 526 64 538 60 552 48 571 48 582 61 620 78 647 65 V107H0Z',far)
  p('M10 80L187 39 219 41 226 53 239 53 243 71 262 82 310 76 333 78 370 86 378 92 430 94 491 81 510 79 542 70 554 70 561 58 585 57 592 51 611 52 625 68 646 68 V106H0Z',mid,.81)
  for(let i=0;i<72;i++){
    let x=183+i*6.4,y=95-u()*11 - 19*Math.exp(-((x-330)**2)/1100)
    r(x,y,5+u()*11,101-y,mid,.71)
  }
  r(0,99,640,57,g('water'))
  for(let i=0;i<120;i++){
    let x=170+u()*470,y=100+u()*51
    line(x,y,x+2+u()*34,y,light,.2+u()*.69,u()*.4)
  }
  for(let i=0;i<58;i++){
    let x=436+(u()-.5)*53,y=99+u()*47
    line(x,y,x+1+u()*18,y,sun,.33+u(),.62*u())
  }
  let windows=['ffe3a2','ff8994','ff9755','ffeaa5',light,'c8e8ff']
  function tower(x,h,w,k=0){
    let top=99-h,c=k?near:mid
    r(x,top,w,h,c)
    r(x+Math.floor(.69*w),top,w*.31,h,fg,.39)
    if(k>0) r(x+1.5,top-4,w-3,4,c)
    if(k==2){
      r(x+w*.4-1.6,top-9,3.2,9,c);line(x+w*.4,top-8,x+w*.4,top-18,near,1)
      dot(x+w*.4,top-18,1,'ff8061')
    }
    for(let y=top+3;y<97;y+=3){
      if(u()<.09)line(x+1,y,x+w-1,y,light,1.05,.79)
      else for(let j=x+1.3;j<x+w-1;j+=2.9)if(u()>.55)r(j,y,1.24,.94,windows[Math.floor(u()*6)],u()*.69+.25)
    }
    line(x,top,x+w,top,light,.61)
    if(k===2)line(x+1,top+2,x+1,top+20,n?'65edff':'ff7a66',1.2)
    if(h>40)for(let t=0;t<14;t++)r(x+u()*w,100+u()*18,3+u()*6,.66,windows[t%6],.15+u()*.30)
  }
  for(let a of [[264,32,14,1],[284,45,15,2],[305,62,18,2],[334,53,18,1],[356,33,13,1],[372,27,11,0],[474,23,11,0],[490,37,11,2],[510,28,11,1],[535,43,17,1]])tower(...a)
  for(let i=0;i<36;i++){
    let x=217+i*11
    if(x>393&&x<469)continue
    tower(x,8+u()*20,9+u()*12,1)
  }
  p('M0 94L235 87 259 94 371 95 398 98 396 100H0 M467 99L493 96 521 96 598 87 640 93V100H467Z',near)
  // Causeway over the river.
  for(let x=214;x<640;x+=29) p('M'+x+' 107h10l-3 3v15h-4v-15z',near)
  r(220,104,420,4,near);line(219,104,640,104,light,.8)
  for(let x=222;x<630;x+=15){line(x,104,x,99.5,near,.8);dot(x,99.5,.87,'fff0bf')}
  p('M0 103Q214 91 307 113L338 119 349 123 413 136 448 141 490 142 530 126 554 124 584 115 640 108V160H0Z',fg)
  function palm(x,y,z,lean,c){
    s+='<g transform="translate('+x+' '+y+') scale('+z+' '+z+') rotate('+lean+')">'
    p('M-3.5 0Q-5-51 1-76H4Q1-51 4 0Z',c)
    for(let [side,turn,k] of [[-1,-61,.66],[1,62,.63],[-1,-43,.70],[1,39,.80],[-1,-14,.95],[1,13,1.02],[-1,8,.95],[1,-10,.97],[-1,32,.92],[1,-32,.8],[-1,55,.7],[1,-61,.65]]){
      s+='<g transform="translate(2 -74) rotate('+turn+') scale('+(k*side)+' '+(k*(.84+u()*.2))+')">'
      p('M0 0Q15-16 30-7Q37-3 40 11L35 4L34 7L31-1L31 2L27-4L26 0L23-5L23-1L20-5L19-2L17-5L15-1L14-4L12-1L11-4L9-1L8-2L4-1Z',c)
      s+='</g>'
    }
    s+='</g>'
  }
  palm(587,131,1.20,-8,fg);palm(535,134,.61,7,fg);palm(617,119,.7,7,fg);palm(238,127,.77,-14,fg);palm(267,126,.44,-6,fg)
  for(let i=0;i<36;i++){let x=i<18?211+u()*98:560+u()*80;let y=i<18?115:122;dot(x,y,4+u()*7,fg)}
  r(0,0,343,156,g('fade'))
  s+='</g>'
}
fs.writeFileSync('build/sky.svg',s+'</svg>')
