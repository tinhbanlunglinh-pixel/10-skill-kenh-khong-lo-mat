"""Engine HINH VE KY THUAT (blueprint / CAD): to giay toi co luoi, net trang ve dan, duong kich thuoc co mui ten,
duong tam cam gach-cham, net khuat net dut, hatching mat cat, dam may sua doi, khung ten, con tro CAD.
Dung chung bo render/timeline cua mg.py (SVG + JS -> Chrome tung khung -> ffmpeg)."""
import os, sys, asyncio, tempfile, shutil, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import mg

BP = r"""
// ================= HINH VE KY THUAT =================
const COL={w:'#eaf2ff',hid:'#8aa3c4',dim:'#5fd3ff',cen:'#ff9a3c',yel:'#ffd23f',red:'#ff6262',grn:'#5be3a8',hat:'#6ea6cf'};
const SHEET='#0f1a1f';let DR,DRW,CUR,CAMG,DEFS,SW,CNT=0,SH={x:60,y:240,w:960,h:1400},SCENE_D=10.4;
const pl=(p,c)=>'M'+p.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join(' L')+(c?' Z':'');
const ci=(x,y,r)=>`M${x-r} ${y} A${r} ${r} 0 1 1 ${x+r} ${y} A${r} ${r} 0 1 1 ${x-r} ${y}`;
const el=(x,y,rx,ry)=>`M${x-rx} ${y} A${rx} ${ry} 0 1 1 ${x+rx} ${y} A${rx} ${ry} 0 1 1 ${x-rx} ${y}`;
const rc=(x,y,w,h)=>pl([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],1);
const T=(p,x,y,s=1)=>p.map(q=>[x+q[0]*s,y+q[1]*s]);
function dashFor(L,Lp,dash,gap){const a=[];let s=0;while(s<Lp){const d=Math.min(dash,Lp-s);a.push(d);s+=d;if(s>=Lp)break;a.push(gap);s+=gap;}a.push(0,L*2);return a.join(' ');}
// ve mot net (net lien hoac net dut) + con tro CAD chay theo dau net
function st(d,col,w,t0,dur,o={}){const par=o.parent||DR;const c=COL[col]||col;
 const p=$('path',{d,stroke:c,'stroke-width':w,fill:'none','stroke-linecap':o.cap||'round','stroke-linejoin':'round'},par);
 let fp=null;if(o.fc){fp=$('path',{d,fill:o.fc,stroke:'none'},par);}
 const Lh=p.getTotalLength();
 F(t=>{const u=clamp((t-t0)/dur),e=EA[o.ease||'inout'](u);
  if(t<t0){p.style.opacity=0;if(fp)fp.style.opacity=0;return;}p.style.opacity=o.op===undefined?1:o.op;
  if(o.dash){p.style.strokeDasharray=dashFor(Lh,Lh*e,o.dash,o.gap||o.dash*.55);}else{p.style.strokeDasharray=`${Lh*e} ${Lh*2}`;}
  if(fp)fp.style.opacity=clamp((t-t0-dur*.7)/.4)*(o.fo||1);
  if(u>0&&u<1&&o.cur!==false&&par===DR){const q=p.getPointAtLength(Lh*e);CUR.setAttribute('transform',`translate(${q.x.toFixed(1)} ${q.y.toFixed(1)})`);CUR.setAttribute('opacity',1);}});
 return p;}
// ve mot vat the gom nhieu net, chia thoi gian theo do dai net
function obj(list,t0,D,o={}){const par=o.parent||DR;
 const Ls=list.map(s=>{const p=$('path',{d:s.d},par);const L=p.getTotalLength();p.remove();return L;});const sum=Ls.reduce((a,b)=>a+b,0)||1;let t=t0;const out=[];
 list.forEach((s,i)=>{const dd=Math.max(.1,D*Ls[i]/sum);out.push(st(s.d,s.c||o.c||'w',s.w||o.w||4,t,dd,{dash:s.dash,gap:s.gap,parent:par,fc:s.fc,fo:s.fo,cur:o.cur,ease:'lin'}));t+=dd*.94;});return out;}
// chu: hien dan tu trai sang phai nhu go phim; val: dem so tu 0
function tx(x,y,str,size,col,t0,d,o={}){const par=o.parent||DR;const id='tc'+(CNT++);
 const cp=$('clipPath',{id},DEFS);const cr=$('rect',{x:-8,y:-size*1.1,width:0,height:size*1.6},cp);
 const g=$('g',{transform:`translate(${x} ${y}) rotate(${o.rot||0})`},par);
 const t=$('text',{x:0,y:0,'font-family':o.font||'Montserrat','font-weight':o.wt||600,'font-size':size,fill:COL[col]||col,'letter-spacing':o.ls||0,'text-anchor':o.anchor||'start','clip-path':`url(#${id})`},g);
 t.textContent=str;const w=(t.getComputedTextLength?t.getComputedTextLength():str.length*size*.6)+16;
 const x0=o.anchor=='middle'?-w/2:o.anchor=='end'?-w:0;
 F(tt=>{const u=clamp((tt-t0)/d);cr.setAttribute('x',x0-8);cr.setAttribute('width',(w+16)*(o.val!==undefined?1:u));
  if(o.val!==undefined){t.textContent=(tt<t0?'':Math.round(lerp(0,o.val,EA.out(u)))+(o.unit||''));}
  g.style.opacity=tt<t0?0:1;});
 return {g,w};}
// duong kich thuoc: a,b diem do; off lech vuong goc; txt hoac {val,unit}
function dim(a,b,off,txt,t0,d,o={}){const dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L;let nx=-uy,ny=ux;const sg=off<0?-1:1;
 const p1=[a[0]+nx*off,a[1]+ny*off],p2=[b[0]+nx*off,b[1]+ny*off],k=sg*8,k2=sg*16;
 st(pl([[a[0]+nx*k,a[1]+ny*k],[p1[0]+nx*k2,p1[1]+ny*k2]]),'dim',2,t0,d*.25,{cur:false});
 st(pl([[b[0]+nx*k,b[1]+ny*k],[p2[0]+nx*k2,p2[1]+ny*k2]]),'dim',2,t0,d*.25,{cur:false});
 st(pl([p1,p2]),'dim',2.6,t0+d*.2,d*.55,{cur:false});
 const ar=(p,dir)=>{const a1=[p[0]+dir*ux*0,p[1]];const bx=dir*ux,by=dir*uy;const pts=[[p[0],p[1]],[p[0]+bx*20-by*6.5,p[1]+by*20+bx*6.5],[p[0]+bx*20+by*6.5,p[1]+by*20-bx*6.5]];
  const pg=$('polygon',{points:pts.map(q=>q.join(',')).join(' '),fill:COL.dim},DR);F(t=>{pg.style.opacity=clamp((t-t0-d*.6)/.2);});};
 ar(p1,1);ar(p2,-1);
 let ang=Math.atan2(dy,dx)*180/Math.PI;if(ang>90||ang<-90)ang+=180;
 const mx=(p1[0]+p2[0])/2,my=(p1[1]+p2[1])/2;const size=o.size||30;
 const g=$('g',{transform:`translate(${mx} ${my}) rotate(${ang})`},DR);
 const isv=typeof txt=='object';const final=isv?txt.val+(txt.unit||''):txt;
 const t=$('text',{x:0,y:size*.35,'text-anchor':'middle','font-family':'Montserrat','font-weight':600,'font-size':size,fill:COL[o.col||'dim']},g);t.textContent=final;
 const w=t.getComputedTextLength()+22;const bgr=$('rect',{x:-w/2,y:-size*.7,width:w,height:size*1.4,fill:SHEET},g);g.insertBefore(bgr,t);
 F(tt=>{const c0=isv&&txt.t0!==undefined?txt.t0:t0+d*.55,cd=isv&&txt.d?txt.d:d*.45;const u=clamp((tt-c0)/cd);g.style.opacity=tt<t0+d*.5?0:1;if(isv)t.textContent=Math.round(lerp(txt.from||0,txt.val,EA.out(u)))+(txt.unit||'');});
 return g;}
// duong tam cam gach-cham
function cen(x1,y1,x2,y2,t0,d){const dxl=x2-x1,dyl=y2-y1,L=Math.hypot(dxl,dyl);
 const p=$('path',{d:pl([[x1,y1],[x2,y2]]),stroke:COL.cen,'stroke-width':2.4,fill:'none','stroke-dasharray':`${L*0} ${L*2}`},DR);
 F(t=>{const u=clamp((t-t0)/d),Lp=L*EA.inout(u);if(t<t0){p.style.opacity=0;return;}p.style.opacity=1;const a=[];let s=0;while(s<Lp){a.push(Math.min(46,Lp-s));s+=46;if(s>=Lp)break;a.push(8);s+=8;if(s>=Lp)break;a.push(Math.min(7,Lp-s));s+=7;if(s>=Lp)break;a.push(8);s+=8;}a.push(0,L*2);p.style.strokeDasharray=a.join(' ');});return p;}
// hatching mat cat trong da giac pts
function hatch(pts,gap,t0,d,col='hat',ang=45){const id='hc'+(CNT++);const cp=$('clipPath',{id},DEFS);$('path',{d:pl(pts,1)},cp);
 const xs=pts.map(q=>q[0]),ys=pts.map(q=>q[1]);const x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);let dd='',k=0;
 for(let c=x0-(y1-y0);c<x1;c+=gap){dd+=(k%2?`M${c+(y1-y0)} ${y0} L${c} ${y1} `:`M${c} ${y1} L${c+(y1-y0)} ${y0} `);k++;}
 const g=$('g',{'clip-path':`url(#${id})`},DR);st(dd,col,1.6,t0,d,{parent:g,cur:false,ease:'lin',op:.9});}
// dam may sua doi (revision cloud)
function cloud(x,y,w,h,t0,d,col='red'){const r=15,pts=[];const per=[[x,y,x+w,y],[x+w,y,x+w,y+h],[x+w,y+h,x,y+h],[x,y+h,x,y]];
 let dd='';per.forEach((s,i)=>{const L=Math.hypot(s[2]-s[0],s[3]-s[1]),n=Math.round(L/(r*1.7));for(let k=0;k<n;k++){const a=k/n,b=(k+1)/n;const px=lerp(s[0],s[2],b),py=lerp(s[1],s[3],b);if(i==0&&k==0)dd+=`M${lerp(s[0],s[2],a)} ${lerp(s[1],s[3],a)} `;dd+=`A${r} ${r} 0 0 1 ${px.toFixed(1)} ${py.toFixed(1)} `;}});
 return st(dd+'Z',col,3.4,t0,d,{ease:'lin'});}
// khung ten goc phai duoi
function tblock(no,name,scale,t0){const X=590,Y=1496,W=380,H=96;
 obj([{d:rc(X,Y,W,H),c:'dim',w:2.4},{d:pl([[X+250,Y],[X+250,Y+H]]),c:'dim',w:2.4},{d:pl([[X,Y+H/2],[X+250,Y+H/2]]),c:'dim',w:2.4}],t0,.7,{cur:false});
 tx(X+14,Y+31,'BẢN VẼ '+no,19,'dim',t0+.5,.4,{ls:2});tx(X+14,Y+77,name,22,'w',t0+.7,.5,{wt:700});tx(X+266,Y+36,'TỈ LỆ',17,'dim',t0+.6,.3,{ls:2});tx(X+266,Y+78,scale,34,'yel',t0+.8,.4,{wt:800});}
// qua tinh lenh: leader co chu
function lead(x1,y1,x2,y2,txt,size,t0,d,col='w',anchor='start'){st(pl([[x1,y1],[x2,y2]]),'dim',2.2,t0,d*.4,{cur:false});
 st(pl([[x2,y2],[x2+(anchor=='end'?-1:1)*(txt.length*size*.6+10),y2]]),'dim',2.2,t0+d*.3,d*.3,{cur:false});tx(x2+(anchor=='end'?-1:1)*5,y2-9,txt,size,col,t0+d*.5,d*.5,{anchor});}
// mui ten dac (huong chuyen dong): pts la duong gap khuc, dau mui ten o diem cuoi
function arrow(pts,col,w,t0,d,o={}){const n=pts.length,a=pts[n-2],b=pts[n-1],L=Math.hypot(b[0]-a[0],b[1]-a[1]),ux=(b[0]-a[0])/L,uy=(b[1]-a[1])/L,h=o.h||26;
 const base=[b[0]-ux*h,b[1]-uy*h];const q=pts.slice(0,n-1).concat([base]);
 st(o.curve?o.curve:pl(q),col,w,t0,d*.85,Object.assign({cur:false},o.o||{}));
 const pg=$('polygon',{points:[b,[base[0]-uy*h*.45,base[1]+ux*h*.45],[base[0]+uy*h*.45,base[1]-ux*h*.45]].map(r=>r.join(',')).join(' '),fill:COL[col]||col},o.parent||DR);F(t=>{pg.style.opacity=clamp((t-t0-d*.8)/.15);});return pg;}
// khoi quet (chuyen canh): duong quet cyan di tu trai sang phai, xoa ban ve sau no
function sweep(t0,d){F(t=>{const u=clamp((t-t0)/d),x=lerp(SH.x-20,SH.x+SH.w+40,EA.inout(u));SW.setAttribute('x',x);SW.setAttribute('width',Math.max(0,1200-x));
 SB.setAttribute('x',x-3);SB.style.opacity=(u>0&&u<1)?1:0;});}
let SB;
function sheet(){DEFS=$('defs');
 DEFS.innerHTML=`<linearGradient id="rm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e5da"/><stop offset="1" stop-color="#cfcabe"/></linearGradient>
 <pattern id="g1" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#8fd0e0" stroke-opacity=".085" stroke-width="1"/></pattern>
 <pattern id="g2" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100 0H0V100" fill="none" stroke="#8fd0e0" stroke-opacity=".17" stroke-width="1.4"/></pattern>
 <radialGradient id="vg" cx=".5" cy=".45" r=".75"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></radialGradient>
 <filter id="sd" x="-30%" y="-30%" width="170%" height="170%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity=".3"/></filter>
 <filter id="gl" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur in="SourceGraphic" stdDeviation="3" result="b"/><feColorMatrix in="b" type="matrix" values="0 0 0 0 .37  0 0 0 0 .83  0 0 0 0 1  0 0 0 .55 0" result="c"/><feMerge><feMergeNode in="c"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <clipPath id="swc"><rect id="swr" x="-40" y="${SH.y}" width="1200" height="${SH.h}"/></clipPath>
 <clipPath id="shc"><rect x="${SH.x+6}" y="${SH.y+6}" width="${SH.w-12}" height="${SH.h-12}" rx="40"/></clipPath>`;
 SW=document.getElementById('swr');
 $('rect',{width:1080,height:1920,fill:'url(#rm)'});$('circle',{cx:140,cy:240,r:420,fill:'#fff',opacity:.22});$('circle',{cx:1000,cy:1700,r:380,fill:'#fff',opacity:.18});
 CAMG=$('g',{});
 $('rect',{x:SH.x,y:SH.y,width:SH.w,height:SH.h,rx:46,fill:'#fff',filter:'url(#sd)'},CAMG);
 const inner=$('g',{'clip-path':'url(#shc)'},CAMG);
 $('rect',{x:SH.x+6,y:SH.y+6,width:SH.w-12,height:SH.h-12,fill:SHEET},inner);
 $('rect',{x:SH.x,y:SH.y,width:SH.w,height:SH.h,fill:'url(#g1)'},inner);$('rect',{x:SH.x,y:SH.y,width:SH.w,height:SH.h,fill:'url(#g2)'},inner);
 $('rect',{x:SH.x,y:SH.y,width:SH.w,height:SH.h,fill:'url(#vg)'},inner);
 $('rect',{x:SH.x+34,y:SH.y+34,width:SH.w-68,height:SH.h-68,rx:6,fill:'none',stroke:COL.w,'stroke-opacity':.55,'stroke-width':2},inner);
 for(let i=1;i<6;i++){const xx=SH.x+34+(SH.w-68)*i/6;$('path',{d:pl([[xx,SH.y+34],[xx,SH.y+50]]),stroke:COL.w,'stroke-opacity':.4},inner);$('path',{d:pl([[xx,SH.y+SH.h-34],[xx,SH.y+SH.h-50]]),stroke:COL.w,'stroke-opacity':.4},inner);}
 DRW=$('g',{'clip-path':'url(#swc)'},inner);DR=$('g',{filter:'url(#gl)'},DRW);
 SB=$('rect',{x:0,y:SH.y,width:6,height:SH.h,fill:COL.dim,opacity:0,filter:'url(#gl)'},inner);
 CUR=$('g',{opacity:0},inner);$('path',{d:'M-26 0H-7M7 0H26M0 -26V-7M0 7V26',stroke:COL.yel,'stroke-width':2.4},CUR);$('rect',{x:-6,y:-6,width:12,height:12,fill:'none',stroke:COL.yel,'stroke-width':2},CUR);
 F(t=>{CUR.setAttribute('opacity',0);const k=1+.04*clamp(t/SCENE_D);CAMG.setAttribute('transform',`translate(540 930) scale(${k.toFixed(4)}) translate(-540 -930)`);});
}
// ---------- thu vien hinh ve (tra ve danh sach net) ----------
const part={
 fig:(x,y,s)=>{const P=p=>T(p,x,y,s),M=p=>p.map(q=>[-q[0],q[1]]);const arm=[[-46,-264],[-72,-200],[-76,-140]],leg=[[-40,-150],[-36,-4],[-6,-4],[-4,-150]];
  return [{d:ci(x,y-312*s,26*s)},{d:pl(P([[0,-286],[0,-268]]))},{d:pl(P([[-46,-268],[46,-268],[40,-150],[-40,-150]]),1)},{d:pl(P(arm))},{d:pl(P(M(arm)))},{d:pl(P(leg))},{d:pl(P(M(leg)))}];},
 seat:(x,y,s)=>{const P=p=>T(p,x,y,s);return [{d:pl(P([[-70,-150],[100,-150],[100,-136],[-70,-136]]),1)},{d:pl(P([[-50,-136],[-50,0]]))},{d:pl(P([[80,-136],[80,0]]))},
  {d:ci(x+26*s,y-326*s,27*s)},{d:pl(P([[10,-298],[-8,-152]]))},{d:pl(P([[4,-290],[60,-224],[104,-172]]))},{d:pl(P([[-8,-152],[110,-160],[116,-6],[170,-6]]))}];},
 house:(x,y,s)=>{const P=p=>T(p,x,y,s);return [{d:pl(P([[-110,0],[-110,-120],[110,-120],[110,0]]))},{d:pl(P([[-135,-120],[0,-215],[135,-120]]),1)},{d:pl(P([[56,-176],[56,-216],[88,-216],[88,-160]]))},{d:rc(x-24*s,y-74*s,48*s,74*s)},{d:rc(x+46*s,y-100*s,48*s,44*s)},{d:pl(P([[70,-100],[70,-56]]))},{d:pl(P([[46,-78],[94,-78]]))},{d:pl(P([[-110,-14],[110,-14]]),0),c:'hid',dash:12,w:2.4}];},
 bottle:(x,y,s)=>{const P=p=>T(p,x,y,s);return [{d:pl(P([[-44,-210],[-44,0],[44,0],[44,-210]]))},{d:pl(P([[-44,-210],[-26,-236],[26,-236],[44,-210]]))},{d:pl(P([[-14,-236],[-14,-262],[14,-262],[14,-236]]))},{d:pl(P([[-8,-262],[-8,-300],[46,-300],[46,-284],[8,-284],[8,-262]]))},{d:pl(P([[-44,-120],[44,-120]])),c:'hid',dash:10,w:2.4},{d:ci(x,y-72*s,22*s),c:'dim',w:2.4}];},
 bowl:(x,y,s)=>{const P=p=>T(p,x,y,s);return [{d:`M${x-125*s} ${y-110*s} L${x+125*s} ${y-110*s}`},{d:`M${x-125*s} ${y-110*s} A${125*s} ${100*s} 0 0 0 ${x+125*s} ${y-110*s}`},{d:pl(P([[-46,-14],[-30,-4],[30,-4],[46,-14]]))},{d:pl(P([[-70,-110],[-110,-186]])),c:'hid',w:3},{d:pl(P([[-54,-110],[-92,-196]])),c:'hid',w:3},
  {d:`M${x-40*s} ${y-130*s} q 14 -26 0 -52 q -14 -26 0 -52`,c:'cen',dash:8,w:2.4},{d:`M${x+20*s} ${y-130*s} q 14 -26 0 -52 q -14 -26 0 -52`,c:'cen',dash:8,w:2.4}];},
 cart:(x,y,s)=>{const P=p=>T(p,x,y,s);return [{d:pl(P([[-140,-190],[-96,-190],[-80,-120],[-52,-48],[84,-48],[112,-132],[-84,-132]]))},{d:pl(P([[-70,-132],[-52,-48]])),w:3},{d:pl(P([[0,-132],[4,-48]])),w:3},{d:pl(P([[66,-132],[60,-48]])),w:3},{d:ci(x-34*s,y-14*s,15*s)},{d:ci(x+66*s,y-14*s,15*s)}];},
 building:(x,y,s)=>{const P=p=>T(p,x,y,s);const o=[{d:pl(P([[-100,0],[-100,-330],[100,-330],[100,0]]))},{d:pl(P([[-100,0],[100,0]]))},{d:pl(P([[0,-330],[0,-384]]))},{d:pl(P([[0,-384],[46,-370],[0,-354]]),1),c:'yel'},{d:rc(x-20*s,y-60*s,40*s,60*s)}];
  for(let r=0;r<4;r++)for(let c=0;c<3;c++)o.push({d:rc(x+(-76+c*54)*s,y+(-300+r*60)*s,34*s,38*s),w:2.6});return o;},
 chip:(x,y,s)=>{const o=[{d:rc(x-130*s,y-130*s,260*s,260*s),w:5},{d:rc(x-92*s,y-92*s,184*s,184*s),w:2.6}];
  for(let i=0;i<5;i++){const k=(-84+i*42)*s;[[x-130*s,y+k,x-176*s,y+k],[x+130*s,y+k,x+176*s,y+k],[x+k,y-130*s,x+k,y-176*s],[x+k,y+130*s,x+k,y+176*s]].forEach(q=>o.push({d:pl([[q[0],q[1]],[q[2],q[3]]]),w:3.4}));}return o;},
 globe:(x,y,r)=>{const o=[{d:ci(x,y,r),w:4},{d:el(x,y,r*.38,r),w:2.6},{d:el(x,y,r*.74,r),w:2.6},{d:pl([[x,y-r],[x,y+r]]),w:2.6},{d:pl([[x-r,y],[x+r,y]]),w:2.6}];
  [-.55,.55].forEach(k=>{const w=Math.sqrt(1-k*k)*r;o.push({d:`M${x-w} ${y+k*r} A${w} ${w*.2} 0 0 0 ${x+w} ${y+k*r}`,w:2.6});});o.push({d:`M${x-r} ${y} A${r} ${r*.22} 0 0 0 ${x+r} ${y}`,w:2.6,c:'dim'});return o;},
 gear:(x,y,r,n)=>{const pts=[],st2=Math.PI*2/n;for(let i=0;i<n;i++){const a=i*st2;[[-.3,.82],[-.17,1],[.17,1],[.3,.82]].forEach(k=>pts.push([x+Math.cos(a+k[0]*st2)*r*k[1],y+Math.sin(a+k[0]*st2)*r*k[1]]));}
  return [{d:pl(pts,1),w:4},{d:ci(x,y,r*.55),w:2.6},{d:ci(x,y,r*.2),w:3.4}];},
 door:(x,y,s)=>{const P=p=>T(p,x,y,s);return [{d:pl(P([[-84,0],[-84,-278],[84,-278],[84,0]]))},{d:pl(P([[-66,0],[-66,-260],[66,-260],[66,0]])),w:2.6},{d:rc(x-46*s,y-236*s,92*s,104*s),w:2.6},{d:rc(x-46*s,y-112*s,92*s,100*s),w:2.6},{d:ci(x+44*s,y-124*s,8*s),w:3},{d:pl(P([[-66,-260],[66,-130],[-66,0]])),c:'hid',dash:12,w:2.4}];},
 lock:(x,y,s)=>[{d:rc(x-16*s,y-4*s,32*s,26*s),c:'red',w:3.4},{d:`M${x-9*s} ${y-4*s} L${x-9*s} ${y-18*s} A${9*s} ${9*s} 0 0 1 ${x+9*s} ${y-18*s} L${x+9*s} ${y-4*s}`,c:'red',w:3.4}],
 rocket:(x,y,s)=>{const P=p=>T(p,x,y,s),M=p=>p.map(q=>[-q[0],q[1]]);const fin=[[-40,-96],[-94,-30],[-94,8],[-40,-40]];
  return [{d:`M${x} ${y-300*s} C ${x+64*s} ${y-230*s} ${x+60*s} ${y-110*s} ${x+40*s} ${y-40*s} L${x-40*s} ${y-40*s} C ${x-60*s} ${y-110*s} ${x-64*s} ${y-230*s} ${x} ${y-300*s} Z`},{d:ci(x,y-190*s,22*s),c:'dim'},{d:pl(P(fin))},{d:pl(P(M(fin)))},{d:pl(P([[-26,-40],[-32,-8],[32,-8],[26,-40]]))},{d:pl(P([[-16,0],[0,64],[16,0]])),c:'cen',w:3}];},
 star:(x,y,r)=>{const p=[];for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*.45:r;p.push([x+Math.cos(a)*rr,y+Math.sin(a)*rr]);}return [{d:pl(p,1),c:'yel',w:4}];},
 hand:(x,y,s,m)=>{ // ban tay phai long ban tay huong ve nguoi xem, ngon huong len; m=-1 la ban tay trai
  const C=[['M',-40,0],['L',-46,-56],['L',-84,-88],['A',11,-69,-104],['L',-46,-84]];const f=(x0,w,h)=>[['L',x0,-100],['L',x0,-100-h+w/2],['A',w/2,x0+w,-100-h+w/2],['L',x0+w,-100]];
  const cm=C.concat(f(-46,20,66),f(-24,20,80),f(-2,20,72),f(20,18,56),[['L',40,-50],['L',36,0],['Z']]);let d='';
  cm.forEach(c=>{if(c[0]=='A'){const rr=c[1]*s;d+=`A${rr} ${rr} 0 0 ${m<0?0:1} ${(x+m*c[2]*s).toFixed(1)} ${(y+c[3]*s).toFixed(1)} `;}else if(c[0]=='Z')d+='Z';else d+=`${c[0]}${(x+m*c[1]*s).toFixed(1)} ${(y+c[2]*s).toFixed(1)} `;});return [{d,w:4}];}
};
window.setT=function(t){for(const f of fxs)f(t);const keep=fxs.splice(0);apply(t);keep.forEach(f=>fxs.push(f));};
"""

PAGE = mg.PAGE


def scene_html(js):
    return PAGE % (mg.W, mg.H, mg.W, mg.H, mg.LIB + BP, js)


def render_scene(js, duration, out, fps=24, quality="final"):
    tmp = tempfile.mkdtemp(prefix="bp_"); n = int(round(duration * fps))
    asyncio.run(mg._frames(scene_html(js), tmp, n, fps, quality, None))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17" if quality == "final" else "26", "-pix_fmt", "yuv420p", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True); return out


def still(js, out_png, t):
    tmp = tempfile.mkdtemp(prefix="bps_")
    asyncio.run(mg._frames(scene_html(js), tmp, 1, 24, "final", t))
    shutil.copy(os.path.join(tmp, "f00000.png"), out_png); shutil.rmtree(tmp, ignore_errors=True)
