"""Engine BANG TRANG & NET VE TAY: but long ve tung net (co but chay theo), chu viet tay, hinh que nguoi, xoa bang bang chui.
Dung chung bo render/timeline cua mg.py (SVG + JS -> Chrome tung khung -> ffmpeg)."""
import os, sys, asyncio, tempfile, shutil, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import mg

WB = r"""
// ================= BANG TRANG v2 (net ve tu nhien) =================
const INKC={blue:'#1f3fa8',red:'#e0382d',black:'#222428',green:'#1f9d55',orange:'#e8891d',skin:'#f3c9a5',navy:'#2f3a5f',yellow:'#f4c542'};
let SEED=11;function rnd(){SEED=(SEED*16807)%2147483647;return (SEED-1)/2147483646;}
const jit=(v,j)=>v+(rnd()-.5)*2*j;
// them do cong nhe (tay nguoi khong bao gio thang tuyet doi) + diem trung gian
function densify(pts,step=70,bow=.02){const o=[pts[0]];for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i],dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy),n=Math.max(1,Math.floor(L/step)),nx=-dy/(L||1),ny=dx/(L||1);
  const bw=(rnd()-.5)*2*L*bow;for(let k=1;k<=n;k++){const u=k/(n+1),off=Math.sin(u*Math.PI)*bw;o.push([lerp(a[0],b[0],u)+nx*off,lerp(a[1],b[1],u)+ny*off]);}o.push(b);}return o;}
function sm(pts){let d='M'+pts[0][0].toFixed(1)+' '+pts[0][1].toFixed(1);for(let i=0;i<pts.length-1;i++){const p0=pts[i-1]||pts[i],p1=pts[i],p2=pts[i+1],p3=pts[i+2]||p2;
 d+=` C${(p1[0]+(p2[0]-p0[0])/6).toFixed(1)} ${(p1[1]+(p2[1]-p0[1])/6).toFixed(1)},${(p2[0]-(p3[0]-p1[0])/6).toFixed(1)} ${(p2[1]-(p3[1]-p1[1])/6).toFixed(1)},${p2[0].toFixed(1)} ${p2[1].toFixed(1)}`;}return d;}
const L2=(x1,y1,x2,y2)=>[[x1,y1],[x2,y2]];
const RC=(x,y,w,h)=>[[x,y],[x+w*.5,y-1.5],[x+w,y+2],[x+w+3,y+h*.5],[x+w,y+h],[x+w*.5,y+h+1],[x-2,y+h-2],[x+1,y+h*.5],[x+2,y-7]];
const CI=(cx,cy,r,a0=-1.2,a1=5.3,n=28)=>{const o=[];for(let i=0;i<=n;i++){const a=lerp(a0,a1,i/n);const rr=r*(1+.03*Math.sin(a*2+cx)+(a>a1-1.2?.05*(a-a1+1.2):0));o.push([cx+Math.cos(a)*rr,cy+Math.sin(a)*rr*(1-.03*Math.cos(a*3))]);}return o;};
const SPEED=.6;
let INK,PENL,CAMG,BOARD={x:60,y:240,w:960,h:1400},PENS={},WCNT=0,DEFS,SCENE_D=10.4;
function dashFor(L,Lp,dash,gap){const a=[];let s=0;while(s<Lp){const d=Math.min(dash,Lp-s);a.push(d);s+=d;if(s>=Lp)break;a.push(gap);s+=gap;}a.push(0,L*2);return a.join(' ');}
function penSprite(col){const g=G(0,0,PENL);g._b.o=0;
 // chi con but chi that (khong tay): dau than chi, goc go, than vang luc giac, khuyen kim loai, tay gom hong
 const sc=$('g',{transform:'scale(.9)'},g);const r=$('g',{transform:'rotate(38)'},sc);
 $('polygon',{points:'0,0 -15,-46 15,-46',fill:'#e8c391',stroke:'#b88a55','stroke-width':2,'stroke-linejoin':'round'},r);
 $('polygon',{points:'0,0 -4.5,-14 4.5,-14',fill:'#2b2f34'},r);
 $('rect',{x:-16,y:-300,width:32,height:254,fill:'#f7c92b',stroke:'#c99a10','stroke-width':2},r);
 $('rect',{x:-5,y:-300,width:10,height:254,fill:'#ffe27a'},r);
 $('rect',{x:-16,y:-300,width:7,height:254,fill:'#e0a912'},r);
 $('rect',{x:-16,y:-336,width:32,height:38,fill:'#c9ced6',stroke:'#8d939c','stroke-width':2},r);
 [-326,-316,-306].forEach(y=>$('rect',{x:-16,y,width:32,height:3,fill:'#8d939c'},r));
 $('rect',{x:-16,y:-368,width:32,height:34,rx:12,fill:'#f19aa8',stroke:'#c9707f','stroke-width':2},r);
 g.setAttribute('filter','url(#sd)');return g;}
function pen(col){if(!PENS.one)PENS.one=penSprite('#2b2f34');return PENS.one;}
function penAt(col,x,y,t){const p=pen(col);p._b.x=x+2;p._b.y=y+3;p._b.o=1;}
function seg0(pts,j){return pts.map(p=>[jit(p[0],j),jit(p[1],j)]);}
// ve mot net: pts -> duong cong tay. o: {fc:mau to, fo:do dam to, dash,gap,parent,pen,ease}
function ink(pts,col,w,t0,d,o={}){d=d*SPEED;const c=INKC[col]||col;const par=o.parent||INK;
 const pp=o.raw?pts:sm(seg0(densify(pts,o.step||80,o.bow===undefined?.02:o.bow),o.j===undefined?.9:o.j));
 let fp=null;if(o.fc){fp=$('path',{d:pp,fill:INKC[o.fc]||o.fc,stroke:'none',transform:'translate(4 5)'},par);fp.style.mixBlendMode='multiply';}
 const path=$('path',{d:pp,stroke:c,'stroke-width':w,fill:'none','stroke-linecap':'round','stroke-linejoin':'round','stroke-opacity':.93},par);path.style.mixBlendMode='multiply';
 const Lh=path.getTotalLength();const gp=o.parent;
 F(t=>{const u=clamp((t-t0)/d);const e=EA[o.ease||'inout'](u);
  if(t<t0){path.style.opacity=0;if(fp)fp.style.opacity=0;return;}path.style.opacity=1;
  if(o.dash){path.style.strokeDasharray=dashFor(Lh,Lh*e,o.dash,o.gap||o.dash*1.2);}else{path.style.strokeDasharray=`${Lh*e} ${Lh*2}`;}
  if(fp){fp.style.opacity=clamp((t-t0-d*.6)/.5)*(o.fo||.32);}
  if(o.pen!==false&&u>0&&u<1){const p=path.getPointAtLength(Lh*e);let X=p.x,Y=p.y;if(gp){const m=CAMG.getCTM().inverse().multiply(path.getCTM());const q=new DOMPoint(p.x,p.y).matrixTransform(m);X=q.x;Y=q.y;}penAt(col,X,Y,t);}});
 return path;}
// chu viet tay: moi chu lech nhe, hien dan, but chay theo
function write(x,y,txt,size,col,t0,d,rot=0,o={}){d=d*SPEED;const c=INKC[col]||col;const id='wc'+(WCNT++);
 const cp=$('clipPath',{id},DEFS);const cr=$('rect',{x:-20,y:-size*1.3,width:0,height:size*1.9},cp);
 const g=G(x,y,INK);g._b.r=rot;const w=txt.length*size*(o.k||.56)+30;
 const t=$('text',{x:0,y:0,'font-family':'Comic Relief','font-size':size,fill:c,'clip-path':`url(#${id})`,'text-anchor':o.anchor||'start'},g);t.textContent=txt;
 const dy=[],ro=[];let prev=0;for(let i=0;i<txt.length;i++){const v=(rnd()-.5)*size*.07;dy.push((v-prev).toFixed(2));prev=v;ro.push(((rnd()-.5)*5).toFixed(1));}
 t.setAttribute('dy',dy.join(' '));t.setAttribute('rotate',ro.join(' '));t.style.mixBlendMode='multiply';
 const off=o.anchor=='middle'?-w/2:0;cr.setAttribute('x',off-20);
 F(t2=>{const u=clamp((t2-t0)/d);cr.setAttribute('width',(w+40)*u);
  if(t2>t0&&u<1&&o.pen!==false){const px=x+(off+w*u)*Math.cos(rot*Math.PI/180),py=y+(off+w*u)*Math.sin(rot*Math.PI/180)-size*.25+Math.sin(t2*30)*4;penAt(col,px,py,t2);}});
 return g;}
// nguoi hoat hinh: dau co toc/mat, ao to mau, tay chan cong
function person(x,y,s,t0,d,o={}){const g=G(x,y,INK);g._b.s=s;const k=d/9,pose=o.pose||'stand',P={parent:g};
 const shirt=o.shirt||'#4a6bd6';
 // chan
 const legs={stand:[[[-16,-112],[-20,-56],[-22,-6]],[[16,-112],[20,-56],[22,-6]]],walk:[[[-16,-112],[-38,-58],[-56,-8]],[[16,-112],[26,-56],[22,-6]]],sit:[[[-16,-112],[-80,-104],[-96,-44]],[[16,-112],[-50,-92],[-60,-30]]]}[pose];
 legs.forEach((l,i)=>ink(l,'navy',12,t0+k*(.2+i*.4),k*1.3,P));
 // than ao (to mau)
 ink([[-36,-222],[36,-222],[48,-108],[-48,-108],[-36,-222]],'#2c3e8f',8,t0+k*1.3,k*1.5,Object.assign({fc:shirt,fo:.9},P));
 // tay
 const arms={stand:[[[-36,-212],[-60,-165],[-64,-118]],[[36,-212],[60,-165],[64,-118]]],walk:[[[-36,-212],[-58,-170],[-44,-128]],[[36,-212],[64,-176],[84,-140]]],open:[[[-36,-212],[-84,-190],[-124,-150]],[[36,-212],[84,-190],[124,-150]]],up:[[[-36,-212],[-70,-250],[-84,-300]],[[36,-212],[70,-250],[84,-300]]],knock:[[[-36,-212],[-58,-172],[-50,-130]],[[36,-212],[88,-196],[130,-190]]],sit:[[[-36,-212],[-56,-160],[-44,-118]],[[36,-212],[56,-160],[48,-116]]]}[o.arms||(pose=='walk'?'walk':pose=='sit'?'sit':'stand')];
 arms.forEach((a,i)=>ink(a,'skin',10,t0+k*(2.7+i*.3),k,Object.assign({},P)));
 // dau
 ink(CI(0,-264,40),'black',8,t0+k*4,k*1.4,Object.assign({fc:'#f6d3b0',fo:.95},P));
 ink([[-40,-270],[-34,-304],[0,-316],[34,-304],[40,-270]],'black',10,t0+k*5.3,k,Object.assign({fc:'#2b2b2b',fo:.9},P));
 ink(CI(-14,-264,3.5,0,6.3,8),'black',6,t0+k*6.2,k*.4,P);ink(CI(14,-264,3.5,0,6.3,8),'black',6,t0+k*6.3,k*.4,P);
 ink([[-14,-246],[0,-238],[14,-246]],'red',5,t0+k*6.5,k*.6,P);
 if(o.hat){ink([[-84,-292],[0,-386],[84,-292],[-84,-292]],'#b8860b',7,t0+k*7,k*1.6,Object.assign({fc:'#f4d58d',fo:.9},P));ink([[-30,-300],[-10,-352]],'#b8860b',4,t0+k*8.3,k*.5,P);ink([[30,-300],[10,-352]],'#b8860b',4,t0+k*8.4,k*.5,P);}
 // giay
 ink([[-34,-4],[-8,-4]],'black',10,t0+k*8,k*.4,P);ink([[8,-4],[36,-4]],'black',10,t0+k*8.2,k*.4,P);
 return g;}
function doodle(x,y,t0,kind,col='orange'){ // trang tri nho: tia sang, sao, mui ten cong
 if(kind=='spark'){[[0,-26,0,-46],[22,-18,38,-34],[-22,-18,-38,-34]].forEach((r,i)=>ink(L2(x+r[0],y+r[1],x+r[2],y+r[3]),col,6,t0+i*.06,.15,{pen:false}));}
 if(kind=='star'){ink([[x,y-26],[x+8,y-6],[x+28,y-6],[x+12,y+8],[x+18,y+28],[x,y+16],[x-18,y+28],[x-12,y+8],[x-28,y-6],[x-8,y-6],[x,y-26]],col,6,t0,.4,{pen:false,fc:col,fo:.5});}
}
function board(){
 const d=$('defs');DEFS=d;
 d.innerHTML=`<linearGradient id="rm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e5e1d7"/><stop offset="1" stop-color="#cdc8bb"/></linearGradient>
 <linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#f7f8fb"/><stop offset="1" stop-color="#eceef3"/></linearGradient>
 <linearGradient id="gla" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <filter id="sd" x="-30%" y="-30%" width="170%" height="180%"><feDropShadow dx="6" dy="12" stdDeviation="8" flood-color="#000" flood-opacity=".26"/></filter>
 <filter id="mk" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.0" result="dd"/><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="8" result="g"/><feColorMatrix in="g" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -.3 1.12" result="gm"/><feComposite in="dd" in2="gm" operator="in"/></filter>
 <clipPath id="bclip"><rect x="${BOARD.x+14}" y="${BOARD.y+14}" width="${BOARD.w-28}" height="${BOARD.h-28}" rx="30"/></clipPath>`;
 $('rect',{width:1080,height:1920,fill:'url(#rm)'});
 CAMG=$('g',{});
 $('rect',{x:BOARD.x-6,y:BOARD.y-6,width:BOARD.w+12,height:BOARD.h+12,rx:44,fill:'#b8bcc4',filter:'url(#sd)'},CAMG);
 $('rect',{x:BOARD.x,y:BOARD.y,width:BOARD.w,height:BOARD.h,rx:38,fill:'url(#bd)'},CAMG);
 for(let i=0;i<9;i++){const a=rnd()*600+130,b=rnd()*1100+330;$('path',{d:`M${a} ${b} q ${rnd()*120+30} ${rnd()*60-30} ${rnd()*220+60} ${rnd()*40-20}`,stroke:'#9aa0b0',opacity:.11,'stroke-width':14+rnd()*10,fill:'none','stroke-linecap':'round'},CAMG);}
 $('rect',{x:BOARD.x,y:BOARD.y+BOARD.h-6,width:BOARD.w,height:46,rx:10,fill:'#aeb3bd',filter:'url(#sd)'},CAMG);
 $('rect',{x:BOARD.x,y:BOARD.y+BOARD.h-6,width:BOARD.w,height:12,rx:6,fill:'#c8ccd4'},CAMG);
 INK=$('g',{'clip-path':'url(#bclip)',filter:'url(#mk)'},CAMG);
 // vet loa cham nhe quet qua bang
 const gl=$('rect',{x:-300,y:BOARD.y,width:260,height:BOARD.h,fill:'url(#gla)',opacity:.35,transform:'skewX(-14)','clip-path':'url(#bclip)'},CAMG);
 PENL=$('g',{'clip-path':'url(#bclip)'},CAMG);
 F(t=>{for(const k in PENS){PENS[k]._b.o=0;} const k=1+.045*clamp(t/SCENE_D);CAMG.setAttribute('transform',`translate(540 930) scale(${k.toFixed(4)}) translate(-540 -930)`);gl.setAttribute('x',-300+(t/SCENE_D)*1500);});
}
function eraseRect(x,y,w,h,t0,d,full=false){const g=INK;const r=$('rect',{x,y,width:0,height:h,fill:'#fbfcfe'},g);
 const e=G(x,y,PENL);const sp=$('g',{transform:'rotate(-8)'},e);$('rect',{x:-110,y:-50,width:220,height:96,rx:16,fill:'#2e3238'},sp);$('rect',{x:-104,y:-8,width:208,height:50,rx:12,fill:'#e9ebef'},sp);e.setAttribute('filter','url(#sd)');e._b.o=0;
 F(t=>{const u=clamp((t-t0)/d),ee=EA.inout(u);r.setAttribute('width',w*ee);e._b.o=(u>0&&u<1)?1:0;e._b.x=x+w*ee;e._b.y=y+h/2+Math.sin(u*Math.PI*6)*h*.42;});
 return g;}
window.setT=function(t){for(const f of fxs)f(t);const keep=fxs.splice(0);apply(t);keep.forEach(f=>fxs.push(f));};
"""

PAGE = mg.PAGE


def scene_html(js):
    return PAGE % (mg.W, mg.H, mg.W, mg.H, mg.LIB + WB, js)


def render_scene(js, duration, out, fps=24, quality="final"):
    tmp = tempfile.mkdtemp(prefix="wb_"); n = int(round(duration * fps))
    asyncio.run(mg._frames(scene_html(js), tmp, n, fps, quality, None))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17" if quality == "final" else "26", "-pix_fmt", "yuv420p", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True); return out


def still(js, out_png, t):
    tmp = tempfile.mkdtemp(prefix="wbs_")
    asyncio.run(mg._frames(scene_html(js), tmp, 1, 24, "final", t))
    shutil.copy(os.path.join(tmp, "f00000.png"), out_png); shutil.rmtree(tmp, ignore_errors=True)
