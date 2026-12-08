"""Engine TRO CHOI DIEN TU 8-bit: luoi pixel 94x138 (moi o 10 px), sprite tu ban do ky tu, HUD (tim, diem, xu),
nen hoang hon theo dai mau, nhan vat nhay/chay theo keyframe luong tu, hop thoai RPG, hat no pixel, scanline CRT, man cua so iris.
Dung chung bo render/timeline cua mg.py (SVG + JS -> Chrome tung khung -> ffmpeg)."""
import os, sys, asyncio, tempfile, shutil, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import mg

PX = r"""
// ================= TRO CHOI 8-BIT =================
const U=10,OX=70,OY=250,GW=94,GH=138,GROUND=121;
const P={r:'#e0383c',s:'#f7c8a0',k:'#1a1a1a',u:'#2f5fd0',y:'#ffd23f',d:'#4a2f1f',m:'#c0392b',w:'#ffffff',g:'#3ddc84',G:'#1f9d55',o:'#e8891d',c:'#5fd3ff',p:'#b84fd8',n:'#8a8fa8',b:'#7a4a2a',B:'#4a2f1f',t:'#2b2f4a',l:'#bff0ff'};
let GR,SCR,OVL,IRIS,CNT2=0,SC_D=10.4,RS=7;
function rnd2(){RS=(RS*16807)%2147483647;return (RS-1)/2147483646;}
const pxr=(par,x,y,w,h,c,o={})=>$('rect',Object.assign({x,y,width:w,height:h,fill:P[c]||c},o),par);
// sprite tu ban do ky tu: moi hang la chuoi, '.' la trong
function spr(map,pal,x,y,par,flip){const g=G(x,y,par||GR);const by={};map.forEach((row,r)=>{const rr=flip?row.split('').reverse().join(''):row;for(let c=0;c<rr.length;c++){const k=rr[c];if(k=='.'||k==' ')continue;(by[k]=by[k]||[]).push(`M${c} ${r}h1v1h-1z`);}});
 for(const k in by)$('path',{d:by[k].join(''),fill:(pal&&pal[k])||P[k]||k},g);g._w_=map[0].length;g._h_=map.length;return g;}
const SP={
 hero:[["...rrrrrr...","..rrrrrrrrr.","..rrrrrrrrrr","..sssssss...","..sksssks...","..ssssssss..","...ssmmss...","..uuuuuuuu..",".suuyuuyuus.",".ssuuuuuuss.","..uuuuuuuu..","..uuu..uuu..","..uuu..uuu..","..ddd..ddd.."],
  ["...rrrrrr...","..rrrrrrrrr.","..rrrrrrrrrr","..sssssss...","..sksssks...","..ssssssss..","...ssmmss...","..uuuuuuuu..",".suuyuuyuus.",".ssuuuuuuss.","..uuuuuuuu..","...uu..uuu..","..dd....uu..","........ddd."],
  ["...rrrrrr...","..rrrrrrrrr.","..rrrrrrrrrr","..sssssss...","..sksssks...","..ssssssss..","...ssmmss...","..uuuuuuuu..",".suuyuuyuus.",".ssuuuuuuss.","..uuuuuuuu..","..uuu...uu..","..uu.....uu.","..dd.....dd."],
  ["...rrrrrr...","..rrrrrrrrr.","..rrrrrrrrrr","ss.sssss.ss.","ssskssksss..","ssssssssss..","...ssmmss...","..uuuuuuuu..",".uuuyuuyuuu.",".u.uuuuuu.u.","..uuuuuuuu..","..uuu..uuu..","..uuu..uuu..","..ddd..ddd.."],
  ["............","...rrrrrr...","..rrrrrrrrr.","..rrrrrrrrrr","..sssssss...","..sksssks...","..ssssssss..","..uuuuuuuu..",".suuyuuyuus.","ssuuuuuuuuss","..uuu..uuu..","dddd...dddd.","............","............"]],
 heart:["..rr.rr..",".rrrrrrr.","rrrrrrrrr",".rrrrrrr.","..rrrrr..","...rrr...","....r...."],
 slime:["...gggg...","..gggggg..",".gggggggg.",".gwkggwkg.",".gggggggg.","gggggggggg"],
 bottle:["....yy....","....yy....","...yyyy...","...nnnn...","..cccccc..",".cllcccpc.",".clcccccc.",".cccccccc.",".cccwwccc.",".cccwwccc.",".cccccccc.","..cccccc.."],
 bowl:["..w..w..w...","...w..w.....","..w..w..w...","yyyyyyyyyyyy","roooooooooor",".roooooooor.","..rrrrrrrr..","...rr..rr..."],
 cart:["rr.........","..r........",".nnnnnnnnnn.",".n.n.n.n.n.","..nnnnnnnn..","...nnnnnn...","..nn....nn..",".nddn..nddn.","..nn....nn.."],
 gear:["....yy....","..y.yy.y..",".yyyyyyyy.","yyy.yy.yyy",".yy.yy.yy.","yyyy..yyyy","yyyy..yyyy",".yy.yy.yy.","yyy.yy.yyy",".yyyyyyyy.","..y.yy.y..","....yy...."],
 star:["....y....","....y....","...yyy...","yyyyyyyyy",".yyyyyyy.","..yyyyy..","..yy.yy..",".yy...yy."],
 hand:["....s.s.s...","....s.s.s...",".s..s.s.s...",".s.sssssss..",".ssssssssss.",".ssssssssss.","..sssssssss.","..sssssssss.","...ssssssss.","....sssssss.",".....ssss..."],
 rocket:["....w....","...www...","..wwwww..","..wcwcw..","..wwwww..","..wwwww..",".rwwwwwr.","rrwwwwwrr","rr.www.rr","...ooo...","....o...."],
};
// ---------- dung canh ----------
function game(sky,hudo){SCR=$('g',{});
 const d=$('defs');d.innerHTML=`<linearGradient id="rm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e5da"/><stop offset="1" stop-color="#cfcabe"/></linearGradient>
 <filter id="sd" x="-30%" y="-30%" width="170%" height="170%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000" flood-opacity=".3"/></filter>
 <pattern id="sl" width="4" height="6" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity=".16"/></pattern>
 <radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>
 <clipPath id="scc"><rect x="${OX}" y="${OY}" width="${GW*U}" height="${GH*U}" rx="34"/></clipPath>`;
 $('rect',{width:1080,height:1920,fill:'url(#rm)'});$('circle',{cx:140,cy:240,r:420,fill:'#fff',opacity:.22});$('circle',{cx:1000,cy:1700,r:380,fill:'#fff',opacity:.18});
 const cam=$('g',{});SCR=cam;
 $('rect',{x:60,y:240,width:960,height:1400,rx:44,fill:'#fff',filter:'url(#sd)'},cam);
 const clip=$('g',{'clip-path':'url(#scc)'},cam);
 GR=$('g',{transform:`translate(${OX} ${OY}) scale(${U})`,'shape-rendering':'crispEdges'},clip);
 // bau troi dai mau
 const cols=sky||['#1a1033','#2b1654','#43206e','#6a2a8f','#a02f8f','#d83f86','#f2605f','#ff8a5c','#ffb36b'];const top=11,hh=GROUND-top,n=cols.length;
 cols.forEach((c,i)=>pxr(GR,0,top+Math.floor(hh*i/n),GW,Math.ceil(hh/n)+1,c));
 pxr(GR,0,0,GW,top,'#14102a');
 // phu: scanline + vignette tren man hinh (khong anh huong chu trang bao ngoai)
 OVL=$('g',{},clip);$('rect',{x:OX,y:OY,width:GW*U,height:GH*U,fill:'url(#sl)'},OVL);$('rect',{x:OX,y:OY,width:GW*U,height:GH*U,fill:'url(#vg)'},OVL);
 IRIS=$('path',{fill:'#000','fill-rule':'evenodd'},clip);
 F(t=>{const k=1+.025*clamp(t/SC_D);cam.setAttribute('transform',`translate(540 930) scale(${k.toFixed(4)}) translate(-540 -930)`);});
 hudo=hudo||{};hud(hudo);return clip;}
// iris: mo man dau canh, dong cuoi canh
function iris(tc,cx,cy){F(t=>{let r=1500;if(t<.6)r=1500*EA.out(t/.6)*(t>0);else if(t>tc)r=1500*(1-EA.in(clamp((t-tc)/.8)));if(t<=0)r=0;r=Math.floor(r/32)*32;
 IRIS.setAttribute('d',`M0 0H1080V1920H0Z M${cx-r} ${cy} a${r} ${r} 0 1 0 ${2*r} 0 a${r} ${r} 0 1 0 ${-2*r} 0Z`);});}
// HUD
function hud(o){const hearts=o.hearts||[[0,3]],score=o.score||[[0,0]],coin=o.coin||[[0,0]],lv=o.lv||'1-1';
 const hs=[0,1,2].map(i=>{const g=spr(SP.heart,{},3+i*9,3,GR);const e=spr(SP.heart,{r:'#3a2a4a'},3+i*9,3,GR);return [g,e];});
 const sc=$('text',{x:91,y:5.8,'text-anchor':'end','font-family':'DejaVu Sans Mono','font-weight':700,'font-size':3.6,fill:P.y},GR);
 const cc=$('text',{x:91,y:9.6,'text-anchor':'end','font-family':'DejaVu Sans Mono','font-weight':700,'font-size':2.5,fill:'#fff'},GR);
 const at=(arr,t)=>{let v=arr[0][1],p=arr[0][1],tt=-9;for(const e of arr){if(e[0]<=t){p=v;v=e[1];tt=e[0];}}return [p,v,tt];};
 F(t=>{const h=at(hearts,t)[1];hs.forEach((x,i)=>{x[0].style.display=i<h?'':'none';x[1].style.display=i<h?'none':'';});
  const s=at(score,t),u=clamp((t-s[2])/.45);sc.textContent='SCORE '+String(Math.round(lerp(s[0],s[1],u))).padStart(6,'0');
  const c=at(coin,t);cc.textContent='COIN x '+String(c[1]).padStart(2,'0')+'  LV '+lv;});}
function ptx(x,y,str,size,col,t0,d,o={}){const t=$('text',{x:0,y,'font-family':'DejaVu Sans Mono','font-weight':700,'font-size':size,fill:P[col]||col,'text-anchor':'start'},o.parent||GR);t.textContent=str;
 const w=t.getComputedTextLength();const x0=o.anchor=='middle'?x-w/2:o.anchor=='end'?x-w:x;t.setAttribute('x',x0);
 F(tt=>{if(tt<t0){t.style.display='none';return;}t.style.display='';const u=clamp((tt-t0)/d);let n=Math.floor(str.length*u+.0001);let s=str.slice(0,n);
  if(o.until&&tt>o.until){t.style.display='none';return;}if(o.blink&&u>=1&&Math.floor(tt*3)%2)t.style.display='none';t.textContent=s;});return t;}
function dbox(x,y,w,h,t0,t1){const g=G(0,0,GR);pxr(g,x,y,w,h,'#14102a');pxr(g,x+.6,y+.6,w-1.2,h-1.2,'#14102a',{stroke:'#fff','stroke-width':.7});pxr(g,x+1.4,y+1.4,w-2.8,h-2.8,'none',{stroke:'#5fd3ff','stroke-width':.4});
 A(g,t0,.01,{o:[0,1]},'lin');if(t1)A(g,t1,.01,{o:[1,0]},'lin');return g;}
function item(map,x,y,t0,tk,pts,coins,pal){const g=spr(map,pal,x,y,GR);F(t=>{if(t<t0||t>=tk){g.style.display='none';return;}g.style.display='';g._b.y=y+Math.round(Math.sin(t*5)*.7+.5);});
 if(tk<99){burst(x+4,y+4,tk,['#ffd23f','#fff6cf','#ffb36b'],12,16,50);floatTx(x+5,y,pts||'+100','y',tk);}return g;}
function grow(x,w,H,col,t0,d,node){const r=pxr(GR,x,GROUND,w,0,col);F(t=>{const h=Math.round(H*EA.out(clamp((t-t0)/d)));r.setAttribute('y',GROUND-h);r.setAttribute('height',h);});if(node)for(let y=4;y<H;y+=6){const q=pxr(GR,x,GROUND-y,w,.8,node);F(t=>{q.style.display=t>t0+d*y/H?'':'none';});}}
function onoff(g,t0,t1){A(g,t0,.01,{o:[0,1]},'lin');if(t1)A(g,t1,.01,{o:[1,0]},'lin');return g;}
// hat no pixel
function burst(x,y,t0,cols,n=14,sp=18,grav=60){const ps=[];for(let i=0;i<n;i++){const a=rnd2()*6.283,v=sp*(.4+rnd2()),c=cols[i%cols.length];const r=pxr(GR,0,0,1.2,1.2,c);ps.push({r,vx:Math.cos(a)*v,vy:Math.sin(a)*v-sp*.3});}
 F(t=>{const u=t-t0;ps.forEach(p=>{if(u<0||u>1.4){p.r.style.display='none';return;}p.r.style.display='';p.r.setAttribute('x',Math.round(x+p.vx*u));p.r.setAttribute('y',Math.round(y+p.vy*u+grav*u*u/2));p.r.style.opacity=u>.9?1-(u-.9)/.5:1;});});}
function floatTx(x,y,str,col,t0,size=3){const t=$('text',{x,y,'font-family':'DejaVu Sans Mono','font-weight':700,'font-size':size,fill:P[col]||col,'text-anchor':'middle'},GR);t.textContent=str;
 F(tt=>{const u=tt-t0;if(u<0||u>1.1){t.style.display='none';return;}t.style.display='';t.setAttribute('y',Math.round(y-u*9));});}
// co moc, nen
function grass(x,y,w,t0){const g=G(0,0,GR);pxr(g,x,y,w,2.4,'#58d03a');pxr(g,x,y+1.6,w,1,'#2f9f2a');pxr(g,x,y+2.4,w,4,'#8a5a32');for(let i=1;i<w-1;i+=4)pxr(g,x+i,y+3.4,1.6,1.6,'#4a2f1f');if(t0!==undefined)A(g,t0,.01,{o:[0,1]},'lin');return g;}
function ground(){pxr(GR,0,GROUND,GW,2.4,'#58d03a');pxr(GR,0,GROUND+1.6,GW,1,'#2f9f2a');pxr(GR,0,GROUND+2.4,GW,GH-GROUND,'#8a5a32');for(let r=0;r<3;r++)for(let i=(r%2)*2;i<GW;i+=4)pxr(GR,i,GROUND+4+r*4.2,1.6,1.6,'#4a2f1f');}
function stars(n,seed,ymax){RS=seed;for(let i=0;i<n;i++){const x=Math.floor(rnd2()*GW),y=12+Math.floor(rnd2()*ymax),r=pxr(GR,x,y,1,1,'#fff6cf');const ph=rnd2()*6;F(t=>{r.style.opacity=.35+.65*(Math.sin(t*3+ph)>0?1:.2);});}}
function mount(seed,base,col,amp,w=4){RS=seed;let h=amp*.6,out=[];for(let x=0;x<GW;x+=w){h+=(rnd2()-.5)*amp*.8;h=Math.max(amp*.2,Math.min(amp,h));out.push(h);}
 const g=$('g',{},GR);out.forEach((hh,i)=>pxr(g,i*w,base-Math.round(hh),w,Math.round(hh)+1,col));return g;}
// nhan vat: keyframes [t,x,y,state,arc] (x,y la goc tren-trai; chan o y+14)
function hero(keys,o={}){const g=G(0,0,GR);const fr=SP.hero.map(m=>{const f=spr(m,{},0,0,g);f.style.display='none';return f;});
 F(t=>{const k=keys;if(t<k[0][0]){g._b.o=0;return;}g._b.o=1;let i=0;while(i<k.length-1&&t>=k[i+1][0])i++;const a=k[i],b=k[Math.min(i+1,k.length-1)];
  const u=b[0]==a[0]?1:clamp((t-a[0])/(b[0]-a[0]));let x=lerp(a[1],b[1],u),y=lerp(a[2],b[2],u);let st=a[3]||'stand';const arc=a[4]||0;if(arc){y-=arc*4*u*(1-u);st='jump';}
  if(u>=1&&i==k.length-1)st=a[3]||'stand';if(st=='hide')g._b.o=0;
  g._b.x=Math.round(x);g._b.y=Math.round(y);if(st=='hide')g._b.o=0;let f=0;if(st=='walk')f=1+(Math.floor(t*7)%2);else if(st=='jump')f=3;else if(st=='sit')f=4;fr.forEach((q,j)=>q.style.display=j==f?'':'none');
  if(o.flash&&t>o.flash[0]&&t<o.flash[1])g._b.o=Math.floor(t*10)%2?.2:1;});return g;}
window.setT=function(t){for(const f of fxs)f(t);const keep=fxs.splice(0);apply(t);keep.forEach(f=>fxs.push(f));};
"""

PAGE = mg.PAGE


def scene_html(js):
    return PAGE % (mg.W, mg.H, mg.W, mg.H, mg.LIB + PX, js)


def render_scene(js, duration, out, fps=24, quality="final"):
    tmp = tempfile.mkdtemp(prefix="px_"); n = int(round(duration * fps))
    asyncio.run(mg._frames(scene_html(js), tmp, n, fps, quality, None))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17" if quality == "final" else "26", "-pix_fmt", "yuv420p", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True); return out


def still(js, out_png, t):
    tmp = tempfile.mkdtemp(prefix="pxs_")
    asyncio.run(mg._frames(scene_html(js), tmp, 1, 24, "final", t))
    shutil.copy(os.path.join(tmp, "f00000.png"), out_png); shutil.rmtree(tmp, ignore_errors=True)
