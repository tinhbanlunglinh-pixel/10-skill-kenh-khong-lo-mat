"""Engine 3D & MO HINH THU NHO (diorama / tilt-shift): khoi 3D nhin nghieng (isometric) co 3 mat sang-toi, toa nha moc len tung tang,
mai nha, cua so sang den, nguoi tí hon, xe may, cay, bien bao, den long, bong do mem, MO NET KIEU TILT-SHIFT (tren/duoi mo, giua net),
keo net (focus pull) khi chuyen canh. Dung chung bo render/timeline cua mg.py (SVG + JS -> Chrome tung khung -> ffmpeg)."""
import os, sys, asyncio, tempfile, shutil, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import mg

DIO = r"""
// ================= MO HINH THU NHO =================
const SC=50,CX=540,CY=1440,SKW=.3,DEP=.66,CW=7,CD=12;let OUTG,CAMW,WORLD,SHAD,GRD,ENT,FGL,ents=[],FPB,FPW,CRE,SKY,CAM2;
function P(x,y,z){return [(x-CW)*SC+(y-CD)*SC*SKW,(y-CD)*SC*DEP-(z||0)*SC];}
const pts=a=>a.map(q=>q[0].toFixed(1)+','+q[1].toFixed(1)).join(' ');
function shade(hex,k){if(hex[0]!='#')return hex;const n=parseInt(hex.slice(1),16);let r=n>>16,g=(n>>8)&255,b=n&255;if(k<1){r*=k;g*=k;b*=k;}else{r+=(255-r)*(k-1);g+=(255-g)*(k-1);b+=(255-b)*(k-1);}return `rgb(${Math.round(r)},${Math.round(g)},${Math.round(b)})`;}
const poly=(par,fill,ex)=>$('polygon',Object.assign({fill},ex||{}),par);
function hull(p){p=p.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const cr=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);const lo=[],up=[];for(const q of p){while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],q)<=0)lo.pop();lo.push(q);}for(const q of p.slice().reverse()){while(up.length>1&&cr(up[up.length-2],up[up.length-1],q)<=0)up.pop();up.push(q);}return lo.slice(0,-1).concat(up.slice(0,-1));}
// ---------- dung canh ----------
function dio(o){o=o||{};const d=$('defs');
 d.innerHTML=`<linearGradient id="rm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e5da"/><stop offset="1" stop-color="#cfcabe"/></linearGradient>
 <filter id="sd" x="-30%" y="-30%" width="170%" height="170%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity=".3"/></filter>
 <filter id="b5" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="5"/></filter>
 <filter id="b13" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="14"/></filter>
 <filter id="shb" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>
 <filter id="cg" x="0" y="0" width="100%" height="100%"><feColorMatrix type="saturate" values="1.22"/></filter>
 <filter id="fp" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur id="fpb" stdDeviation="0"/></filter>
 <linearGradient id="gS" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="1920"><stop offset="0" stop-color="#000"/><stop offset=".24" stop-color="#000"/><stop offset=".38" stop-color="#fff"/><stop offset=".62" stop-color="#fff"/><stop offset=".76" stop-color="#000"/><stop offset="1" stop-color="#000"/></linearGradient>
 <linearGradient id="gB5" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="1920"><stop offset="0" stop-color="#fff"/><stop offset=".24" stop-color="#fff"/><stop offset=".38" stop-color="#000"/><stop offset=".62" stop-color="#000"/><stop offset=".76" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient>
 <linearGradient id="gB13" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="1920"><stop offset="0" stop-color="#fff"/><stop offset=".1" stop-color="#fff"/><stop offset=".24" stop-color="#000"/><stop offset=".76" stop-color="#000"/><stop offset=".9" stop-color="#fff"/><stop offset="1" stop-color="#fff"/></linearGradient>
 <mask id="mS" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920"><rect width="1080" height="1920" fill="url(#gS)"/></mask>
 <mask id="mB5" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920"><rect width="1080" height="1920" fill="url(#gB5)"/></mask>
 <mask id="mB13" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920"><rect width="1080" height="1920" fill="url(#gB13)"/></mask>
 <linearGradient id="skg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${(o.sky||['#bcd0e0','#ecdcc4'])[0]}"/><stop offset="1" stop-color="${(o.sky||['#bcd0e0','#ecdcc4'])[1]}"/></linearGradient>
 <radialGradient id="vgn" cx=".5" cy=".5" r=".72"><stop offset=".55" stop-color="#2a1a10" stop-opacity="0"/><stop offset="1" stop-color="#2a1a10" stop-opacity=".38"/></radialGradient>
 <linearGradient id="wm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".32"/><stop offset=".5" stop-color="#ffd9a0" stop-opacity="0"/></linearGradient>
 <pattern id="brk" width="22" height="12" patternUnits="userSpaceOnUse"><rect width="22" height="12" fill="none"/><path d="M0 .5H22M0 6.5H22M5.5 0V6M16.5 6V12" stroke="#5a2a14" stroke-width="1.3" opacity=".55" fill="none"/></pattern>
 <pattern id="rtl" width="16" height="10" patternUnits="userSpaceOnUse"><path d="M0 9.5Q4 4 8 9.5T16 9.5M-8 4.5Q-4 -1 0 4.5T8 4.5T16 4.5" stroke="#000" stroke-opacity=".35" stroke-width="1.4" fill="none"/></pattern>
 <pattern id="grs" width="18" height="14" patternUnits="userSpaceOnUse"><path d="M2 12l1-5 1.5 5M9 9l1-5 1.5 5M14 13l1-4 1.5 4" stroke="#2f7a34" stroke-opacity=".5" stroke-width="1.5" fill="none"/></pattern>
 <pattern id="wdg" width="40" height="6" patternUnits="userSpaceOnUse"><path d="M0 2Q10 0 20 2T40 2M0 5Q10 3 20 5T40 5" stroke="#3a2210" stroke-opacity=".3" stroke-width="1" fill="none"/></pattern>
 <filter id="grn" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 .25  0 0 0 0 .2  0 0 0 0 .15  0 0 0 .55 0"/></filter>
 <linearGradient id="ao" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".32"/></linearGradient>
 <linearGradient id="gls" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff6cf"/><stop offset="1" stop-color="#ffc766"/></linearGradient>
 <clipPath id="scc"><rect x="0" y="0" width="1080" height="1920"/></clipPath>`;
 $('rect',{width:1080,height:1920,fill:'url(#rm)'});$('circle',{cx:140,cy:240,r:420,fill:'#fff',opacity:.22});$('circle',{cx:1000,cy:1700,r:380,fill:'#fff',opacity:.18});

 const clip=$('g',{'clip-path':'url(#scc)'});FPW=$('g',{},clip);const cgw=$('g',{filter:'url(#cg)'},FPW);
 $('rect',{x:0,y:0,width:1080,height:1920,fill:'url(#skg)'},cgw);
 // bong do mem phia xa
 RS_=3;for(let i=0;i<16;i++){const x=90+rr()*900,y=270+rr()*330,r=14+rr()*30;$('circle',{cx:x,cy:y,r,fill:['#fff2c8','#ffd6a8','#ffffff'][i%3],opacity:.16+rr()*.16,filter:'url(#shb)'},cgw);}
 OUTG=$('g',{},cgw);const SHW=$('g',{mask:'url(#mS)'},OUTG);CAMW=$('g',{id:'camw'},SHW);WORLD=$('g',{},CAMW);GRD=$('g',{},WORLD);SHAD=$('g',{filter:'url(#shb)'},WORLD);ENT=$('g',{},WORLD);FGL=$('g',{},WORLD);
 const u0=$('use',{href:'#camw',mask:'url(#mB5)',filter:'url(#b5)'},OUTG),u1=$('use',{href:'#camw',mask:'url(#mB13)',filter:'url(#b13)'},OUTG);

 CAM2=$('g',{},clip);$('rect',{x:0,y:0,width:1080,height:1920,fill:'url(#wm)'},clip);$('rect',{x:0,y:0,width:1080,height:1920,fill:'url(#vgn)'},clip);
 $('rect',{x:0,y:0,width:1080,height:1920,filter:'url(#grn)',opacity:.5,style:'mix-blend-mode:multiply'},clip);CRE=$('rect',{x:0,y:0,width:1080,height:1920,fill:'#efe6d6',opacity:0},clip);
 const cam=o.cam||[[0,1,0,0]];
 F(t=>{let i=0;while(i<cam.length-1&&t>=cam[i+1][0])i++;const a=cam[i],b=cam[Math.min(i+1,cam.length-1)];const u=b[0]==a[0]?1:EA.inout(clamp((t-a[0])/(b[0]-a[0])));
  const z=lerp(a[1],b[1],u)*1.38,x=lerp(a[2],b[2],u),y=lerp(a[3],b[3],u);const tr=`translate(${CX+x} ${CY+y}) scale(${z.toFixed(4)})`;CAMW.setAttribute('transform',tr);CAM2.setAttribute('transform',tr);});
 // keo net khi chuyen canh
 FPB=document.getElementById('fpb');
 F(t=>{let b=0;if(t<.7)b=16*(1-EA.out(t/.7));else if(t>(o.tc||9.5))b=18*EA.in(clamp((t-(o.tc||9.5))/.8));if(t<=0)b=16;FPB.setAttribute('stdDeviation',b.toFixed(2));FPW.setAttribute('filter',b>.3?'url(#fp)':'none');CRE.setAttribute('opacity',clamp(b/18)*.55);});
 return clip;}
let RS_=3;function rr(){RS_=(RS_*16807)%2147483647;return (RS_-1)/2147483646;}
// ---------- hinh khoi ----------
function Box(x,y,w,d,h,col,o){o=o||{};const par=o.par||ENT;const g=$('g',{},par);const z0=o.z||0;
 const T=poly(g,o.top||shade(col,1.16),{stroke:'rgba(255,255,255,.4)','stroke-width':1.4,'stroke-linejoin':'round'}),L=poly(g,o.left||shade(col,.95),{stroke:'rgba(0,0,0,.18)','stroke-width':1}),R=poly(g,o.right||shade(col,.74),{stroke:'rgba(0,0,0,.2)','stroke-width':1});const LO=o.patL?poly(g,'url(#'+o.patL+')',{opacity:.7}):null,TO=o.patT?poly(g,'url(#'+o.patT+')',{opacity:.8}):null,AO=o.noao?null:poly(g,'url(#ao)',{});
 const b={g,x,y,w,d,h,z0,key:o.key!==undefined?o.key:y+d+z0*.02-x*.01};
 b.set=function(hh){b.hh=hh;const z1=z0+hh;if(hh<=.001){g.style.display='none';return;}g.style.display='';
  T.setAttribute('points',pts([P(x,y,z1),P(x+w,y,z1),P(x+w,y+d,z1),P(x,y+d,z1)]));
  const lp=pts([P(x,y+d,z0),P(x+w,y+d,z0),P(x+w,y+d,z1),P(x,y+d,z1)]);L.setAttribute('points',lp);if(LO)LO.setAttribute('points',lp);if(AO)AO.setAttribute('points',lp);if(TO)TO.setAttribute('points',T.getAttribute('points'));
  R.setAttribute('points',pts([P(x,y,z0),P(x,y+d,z0),P(x,y+d,z1),P(x,y,z1)]));};
 b.set(o.t0===undefined?h:0);
 if(o.t0!==undefined)F(t=>{b.set(h*EA.back(clamp((t-o.t0)/(o.dur||.6))));});
 if(par===ENT)ents.push(b);return b;}
function tile(x,y,w,d,col,h){if(x===0&&w>=16){x=-6;w+=12;}return Box(x,y,w,d,h||.06,col,{par:GRD,top:col,left:shade(col,.85),right:shade(col,.7),noao:true});}
function slab(w,d,topCol,soil){soil=soil||'#8b5e3c';const sh=poly(GRD,'#000',{opacity:0});
 sh.setAttribute('points',pts([P(-6,d+.9,-1.1),P(w+1.2,d+.9,-1.1),P(w+1.8,-.3,-1.1),P(-.9,-.3,-1.1)]));
 const b=Box(-6,-10,w+12,d+22,1.1,soil,{par:GRD,z:-1.1,top:topCol,left:shade(soil,.95),right:shade(soil,.7)});
 const r=Box(-6,-10,w+12,d+22,.001,topCol,{par:GRD,top:topCol,patT:'grs',noao:true});r.set(.001);return b;}
function Roof(x,y,w,d,rh,col,o){o=o||{};const g=$('g',{},o.par||ENT);const ov=o.ov===undefined?.25:o.ov;
 const bk=poly(g,shade(col,.78)),gb=poly(g,o.gable||shade('#e8d8b8',.72)),fr=poly(g,col,{stroke:'rgba(255,255,255,.35)','stroke-width':1.4}),ft=poly(g,'url(#rtl)',{opacity:.6}),rg=$('line',{stroke:shade(col,.6),'stroke-width':4,'stroke-linecap':'round'},g);
 const r={g};r.set=function(zb,hr){if(hr<=.001){g.style.display='none';return;}g.style.display='';const x0=x-ov,x1=x+w+ov,y0=y-ov,y1=y+d+ov,ym=y+d/2;
  bk.setAttribute('points',pts([P(x0,y0,zb),P(x1,y0,zb),P(x1,ym,zb+hr),P(x0,ym,zb+hr)]));
  gb.setAttribute('points',pts([P(x,y,zb),P(x,y+d,zb),P(x,ym,zb+hr)]));
  const fp=pts([P(x0,y1,zb),P(x1,y1,zb),P(x1,ym,zb+hr),P(x0,ym,zb+hr)]);fr.setAttribute('points',fp);ft.setAttribute('points',fp);const a=P(x0,ym,zb+hr),b=P(x1,ym,zb+hr);rg.setAttribute('x1',a[0]);rg.setAttribute('y1',a[1]);rg.setAttribute('x2',b[0]);rg.setAttribute('y2',b[1]);};return r;}
// toa nha: than + mai + cua so; moc len tu t0
function Bld(x,y,w,d,h,wall,roofCol,rh,t0,dur,o){o=o||{};const g=$('g',{},ENT);const bx=Box(x,y,w,d,h,wall,{par:g,t0:undefined,patL:o.pat===undefined?'brk':o.pat});const rf=roofCol?Roof(x,y,w,d,rh,roofCol,{par:g,ov:o.ov}):null;
 const wins=(o.win||[]).map(wn=>{const p=poly(g,'url(#gls)',{stroke:'#fff3dc','stroke-width':3.2,'stroke-linejoin':'round'});return {p,wn};});
 const sh=poly(SHAD,'#000',{opacity:.5});const key=y+d-x*.01;ents.push({g,key});
 function set(u){const hh=h*u;bx.set(hh);if(rf)rf.set(hh,(rh||0)*Math.min(1,Math.max(0,u)));
  wins.forEach(q=>{const wn=q.wn,vis=hh>=wn[4]-.01;q.p.style.display=vis?'':'none';if(!vis)return;
   const a=wn[0]=='L'?[P(x+wn[1]*w,y+d,wn[3]),P(x+wn[2]*w,y+d,wn[3]),P(x+wn[2]*w,y+d,wn[4]),P(x+wn[1]*w,y+d,wn[4])]:[P(x,y+wn[1]*d,wn[3]),P(x,y+wn[2]*d,wn[3]),P(x,y+wn[2]*d,wn[4]),P(x,y+wn[1]*d,wn[4])];q.p.setAttribute('points',pts(a));});
  if(hh<=.001){sh.style.display='none';}else{sh.style.display='';const vx=hh*.5+(rh||0)*.3,vy=hh*.35;const A=[P(x,y+d,0),P(x+w,y+d,0),P(x+w,y,0),P(x,y,0),P(x+vx,y+d+vy,0),P(x+w+vx,y+d+vy,0),P(x+w+vx,y+vy,0),P(x+vx,y+vy,0)];sh.setAttribute('points',pts(hull(A)));}}
 set(t0===undefined?1:0);if(t0!==undefined)F(t=>{set(EA.back(clamp((t-t0)/(dur||.7))));});
 const b={g,set,key,x,y,w,d,h};return b;}
// ---------- sinh vat va do vat ----------
function place(e,x,y,z,bob,rot){const p=P(x,y,z||0);e.g.setAttribute('transform',`translate(${p[0].toFixed(1)} ${p[1].toFixed(1)})`);if(e.bdy)e.bdy.setAttribute('transform',`translate(0 ${-(bob||0)}) rotate(${rot||0})`);e.key=y+(e.kb||.3)-x*.01;}
function Fig(o){o=o||{};const g=$('g',{},CAM2);const k=(o.k||1)*1.45,c=o.col||'#4a6bd6';$('ellipse',{cx:0,cy:0,rx:17*k,ry:7*k,fill:'#ffe49a',opacity:.55,filter:'url(#shb)'},g);
 $('ellipse',{cx:0,cy:0,rx:9*k,ry:4*k,fill:'#000',opacity:.25},g);const bdy=$('g',{},g);
 $('rect',{x:-6*k,y:-22*k,width:12*k,height:21*k,rx:5*k,fill:c},bdy);$('rect',{x:-9*k,y:-20*k,width:4*k,height:11*k,rx:2*k,fill:shade(c,.78)},bdy);$('rect',{x:5*k,y:-20*k,width:4*k,height:11*k,rx:2*k,fill:shade(c,.78)},bdy);
 $('circle',{cx:0,cy:-29*k,r:7*k,fill:'#f4c9a0'},bdy);$('path',{d:`M${-7*k} ${-30*k} A${7*k} ${7*k} 0 0 1 ${7*k} ${-30*k} Q0 ${-33*k} ${-7*k} ${-30*k}Z`,fill:o.hair||'#2b2118'},bdy);
 if(o.hat)$('polygon',{points:`${-16*k},${-33*k} 0,${-50*k} ${16*k},${-33*k}`,fill:'#e8c476',stroke:'#b8923e','stroke-width':1},bdy);
 const e={g,bdy,key:0,kb:.3};return e;}
function walk(e,keys){F(t=>{if(t<keys[0][0]){e.g.style.display='none';return;}e.g.style.display='';let i=0;while(i<keys.length-1&&t>=keys[i+1][0])i++;const a=keys[i],b=keys[Math.min(i+1,keys.length-1)];const u=b[0]==a[0]?1:clamp((t-a[0])/(b[0]-a[0]));
 const x=lerp(a[1],b[1],u),y=lerp(a[2],b[2],u),mv=(a[1]!=b[1]||a[2]!=b[2])&&u<1;const pop=t<keys[0][0]+.4?EA.back(clamp((t-keys[0][0])/.4)):1;
 place(e,x,y,0,mv?Math.abs(Math.sin(t*11))*3.4:0,mv?Math.sin(t*11)*4:0);e.key=900;e.g.setAttribute('transform',e.g.getAttribute('transform')+` scale(${pop})`);});}
function Bike(col,o){o=o||{};const g=$('g',{},CAM2);const dir=o.dir||1;const inner=$('g',{},g);$('ellipse',{cx:0,cy:0,rx:22,ry:5,fill:'#000',opacity:.25},inner);
 [[-14,-7],[14,-7]].forEach(w=>{$('circle',{cx:w[0],cy:w[1],r:7,fill:'#2b2b2b'},inner);$('circle',{cx:w[0],cy:w[1],r:2.6,fill:'#bbb'},inner);});
 $('path',{d:'M-20 -12 Q-6 -27 8 -18 L22 -16 L18 -8 L-18 -8Z',fill:col},inner);$('path',{d:'M13 -18 L15 -34 L24 -36',stroke:'#2b2118','stroke-width':2.4,fill:'none'},inner);
 if(o.box)$('rect',{x:-26,y:-31,width:15,height:15,fill:'#c9955a',stroke:'#8a5a2a','stroke-width':1},inner);if(o.box)$('rect',{x:-19.5,y:-31,width:2.4,height:15,fill:'#f4ecd8'},inner);
 $('rect',{x:-4,y:-32,width:9,height:14,rx:3,fill:o.rc||'#3e63b8'},inner);$('circle',{cx:1,cy:-37,r:6,fill:'#f4c9a0'},inner);$('path',{d:'M-5 -38 A6 6 0 0 1 7 -38Z',fill:'#e0383c'},inner);
 const e={g,key:0,kb:.5,dir,inner};return e;}
function ride(e,keys){F(t=>{if(t<keys[0][0]||t>keys[keys.length-1][0]){e.g.style.display='none';return;}e.g.style.display='';let i=0;while(i<keys.length-1&&t>=keys[i+1][0])i++;const a=keys[i],b=keys[Math.min(i+1,keys.length-1)];const u=b[0]==a[0]?1:clamp((t-a[0])/(b[0]-a[0]));
 place(e,lerp(a[1],b[1],u),lerp(a[2],b[2],u),0);e.key=899;e.inner.setAttribute('transform',`scale(${e.dir} 1) translate(0 ${-Math.abs(Math.sin(t*14))*1.2})`);});}
function Tree(x,y,t0,sc){sc=sc||1;const g=$('g',{},ENT);const inner=$('g',{},g);$('ellipse',{cx:0,cy:0,rx:16*sc,ry:6*sc,fill:'#000',opacity:.22},inner);$('rect',{x:-3*sc,y:-26*sc,width:6*sc,height:26*sc,fill:'#7a5230'},inner);
 [[0,-38,16,'#3f9a4a'],[-9,-30,12,'#4fb35a'],[10,-30,12,'#52b85e'],[0,-46,12,'#66c870']].forEach(c=>$('circle',{cx:c[0]*sc,cy:c[1]*sc,r:c[2]*sc,fill:c[3]},inner));
 const e={g,key:y+.4};ents.push(e);place(e,x,y,0);F(t=>{const u=t0===undefined?1:EA.back(clamp((t-t0)/.6));g.style.display=u<=.001?'none':'';inner.setAttribute('transform',`scale(${u})`);});return e;}
function Sign(x,y,txt,h,t0,o){o=o||{};const g=$('g',{},CAM2);const inner=$('g',{},g);const col=o.col||'#e0562c';$('ellipse',{cx:0,cy:0,rx:8,ry:3,fill:'#000',opacity:.22},inner);
 const ph=h*SC;$('rect',{x:-2,y:-ph,width:4,height:ph,fill:'#6b4a2a'},inner);const t=$('text',{x:0,y:-ph-10,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':o.size||26,fill:o.tc||'#2b2118'},inner);t.textContent=txt;const w=t.getComputedTextLength()+30,fs=o.size||26;
 const bx=$('rect',{x:-w/2,y:-ph-fs-18,width:w,height:fs+22,rx:9,fill:o.bg||'#fffaf0',stroke:col,'stroke-width':4},inner);inner.insertBefore(bx,t);
 const e={g};place(e,x,y,0);F(t2=>{const u=EA.back(clamp((t2-t0)/.5));g.style.display=u<=.001?'none':'';inner.setAttribute('transform',`scale(${u})`);if(o.t1&&t2>o.t1)g.style.display='none';});return e;}
function lantern(x,y,z,col,ph){const p=P(x,y,z);const g=$('g',{transform:`translate(${p[0]} ${p[1]})`},FGL);const s=$('g',{},g);$('line',{x1:0,y1:0,x2:0,y2:10,stroke:'#5a3a1a','stroke-width':1.4},s);$('circle',{cx:0,cy:20,r:10,fill:col,filter:'url(#shb)',opacity:.55},s);$('ellipse',{cx:0,cy:20,rx:7,ry:9,fill:col},s);$('rect',{x:-4,y:10,width:8,height:2.4,fill:'#e8b04a'},s);
 F(t=>{s.setAttribute('transform',`rotate(${Math.sin(t*1.8+ph)*6})`);});}
function Coin(x,y,n,t0){const g=$('g',{},ENT);for(let i=0;i<n;i++){const c=$('g',{},g);const yy=-i*5;$('ellipse',{cx:0,cy:yy+5,rx:12,ry:5.5,fill:'#c8901a'},c);$('rect',{x:-12,y:yy,width:24,height:5,fill:'#e0a826'},c);$('ellipse',{cx:0,cy:yy,rx:12,ry:5.5,fill:'#ffd23f'},c);$('ellipse',{cx:0,cy:yy,rx:7,ry:3.2,fill:'none',stroke:'#e0a826','stroke-width':1.4},c);
  const tt=t0+i*.12;F(t=>{const u=EA.back(clamp((t-tt)/.35));c.style.display=u<=.001?'none':'';c.setAttribute('transform',`translate(0 ${(1-u)*-40})`);});}
 const e={g,key:y+.5};ents.push(e);place(e,x,y,0);return e;}
function glow(x,y,z,r,col,t0,op){const p=P(x,y,z);const c=$('circle',{cx:p[0],cy:p[1],r,fill:col,opacity:0,filter:'url(#shb)'},FGL);F(t=>{c.setAttribute('opacity',t<t0?0:(op||.5)*(.75+.25*Math.sin(t*5)));});}

// ---------- bong y nghi bang hinh (ke chuyen bang hinh anh, khong chu) ----------
function ico(g,k){const A=(n,a,p)=>$(n,a,p||g);
 if(k=='wallet'){A('rect',{x:-36,y:-22,width:72,height:46,rx:10,fill:'#8b5a2b'});A('path',{d:'M-36 -8 H36',stroke:'#5a3714','stroke-width':4});A('polygon',{points:'-18,24 18,24 12,46 -12,46',fill:'#f4e8d0',stroke:'#b8a27a','stroke-width':2});A('circle',{cx:24,cy:2,r:6,fill:'#e8b04a'});[[-30,-34],[0,-40],[26,-32]].forEach(c=>A('circle',{cx:c[0],cy:c[1],r:3.2,fill:'#b0b0b0'}));}
 if(k=='nohelp'){[[-18,'#8a93a3'],[18,'#a0a8b6']].forEach(f=>{A('circle',{cx:f[0],cy:-12,r:9,fill:f[1]});A('rect',{x:f[0]-10,y:-2,width:20,height:28,rx:9,fill:f[1]});});A('circle',{cx:0,cy:2,r:40,fill:'none',stroke:'#d6322c','stroke-width':8});A('line',{x1:-28,y1:-26,x2:28,y2:30,stroke:'#d6322c','stroke-width':8,'stroke-linecap':'round'});}
 if(k=='noshort'){A('path',{d:'M-30 24 Q-34 -18 8 -20 L8 -32 L32 -12 L8 8 L8 -4 Q-14 -4 -12 24Z',fill:'#6b7280'});A('circle',{cx:0,cy:2,r:40,fill:'none',stroke:'#d6322c','stroke-width':8});A('line',{x1:-28,y1:-26,x2:28,y2:30,stroke:'#d6322c','stroke-width':8,'stroke-linecap':'round'});}
 if(k=='skyline'){[[-34,22,18],[-14,50,20],[8,34,18],[26,60,18]].forEach(b=>{A('rect',{x:b[0],y:30-b[1],width:b[2],height:b[1],fill:'#4a6a98'});for(let i=0;i<b[1]-12;i+=14)A('rect',{x:b[0]+4,y:36-b[1]+i,width:5,height:7,fill:'#ffe49a'});});A('rect',{x:-40,y:30,width:84,height:5,fill:'#3a4a6a'});}
 if(k=='lock'){A('path',{d:'M-16 -4 V-18 A16 16 0 0 1 16 -18 V-4',fill:'none',stroke:'#9aa0aa','stroke-width':9});A('rect',{x:-26,y:-6,width:52,height:42,rx:9,fill:'#e8b04a'});A('circle',{cx:0,cy:12,r:6,fill:'#6a4a10'});A('rect',{x:-2.5,y:12,width:5,height:14,fill:'#6a4a10'});}
 if(k=='key'){A('circle',{cx:-18,cy:0,r:16,fill:'none',stroke:'#e8b04a','stroke-width':9});A('rect',{x:-4,y:-4.5,width:48,height:9,fill:'#e8b04a'});A('rect',{x:28,y:4,width:7,height:14,fill:'#e8b04a'});A('rect',{x:40,y:4,width:7,height:10,fill:'#e8b04a'});}
 if(k=='rocket'){A('path',{d:'M0 -44 Q22 -20 14 20 H-14 Q-22 -20 0 -44Z',fill:'#f4f0e0',stroke:'#c8c4b4','stroke-width':2});A('circle',{cx:0,cy:-8,r:8,fill:'#4a8ad8'});A('polygon',{points:'-14,8 -28,28 -14,22',fill:'#d6322c'});A('polygon',{points:'14,8 28,28 14,22',fill:'#d6322c'});A('path',{d:'M-8 22 Q0 46 8 22Z',fill:'#ffb12c'});}}
function Bub(x,y,z,t0,t1,k,sc){sc=sc||1;const p=P(x,y,z);const g=$('g',{transform:`translate(${p[0].toFixed(1)} ${p[1].toFixed(1)})`},CAM2);const in_=$('g',{},g);
 $('path',{d:'M-62 -62 H62 A16 16 0 0 1 78 -46 V46 A16 16 0 0 1 62 62 H12 L0 84 L-12 62 H-62 A16 16 0 0 1 -78 46 V-46 A16 16 0 0 1 -62 -62Z',fill:'#fffaf0',stroke:'#2b2118','stroke-width':4},in_);
 const c=$('g',{},in_);c.setAttribute('transform','scale(1.1)');ico(c,k);
 F(t=>{const u=EA.back(clamp((t-t0)/.45)),v=t1?1-clamp((t-t1)/.3):1;const q=u*v;g.style.display=q<=.001?'none':'';in_.setAttribute('transform',`translate(0 84) scale(${(q*sc*1.0).toFixed(3)}) translate(0 -84) translate(0 ${-Math.sin(t*3)*3})`);});}
window.setT=function(t){for(const f of fxs)f(t);ents.sort((a,b)=>a.key-b.key);let bad=false;for(let i=0;i<ents.length;i++)if(ENT.children[i]!==ents[i].g){bad=true;break;}if(bad)ents.forEach(e=>ENT.appendChild(e.g));const keep=fxs.splice(0);apply(t);keep.forEach(f=>fxs.push(f));};
"""

PAGE = mg.PAGE


def scene_html(js):
    return PAGE % (mg.W, mg.H, mg.W, mg.H, mg.LIB + DIO, js)


def render_scene(js, duration, out, fps=24, quality="final"):
    tmp = tempfile.mkdtemp(prefix="dio_"); n = int(round(duration * fps))
    asyncio.run(mg._frames(scene_html(js), tmp, n, fps, quality, None))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17" if quality == "final" else "26", "-pix_fmt", "yuv420p", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True); return out


def still(js, out_png, t):
    tmp = tempfile.mkdtemp(prefix="dios_")
    asyncio.run(mg._frames(scene_html(js), tmp, 1, 24, "final", t))
    shutil.copy(os.path.join(tmp, "f00000.png"), out_png); shutil.rmtree(tmp, ignore_errors=True)
