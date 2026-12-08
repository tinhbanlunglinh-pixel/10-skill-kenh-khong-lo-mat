"""Engine do hoa chuyen dong (motion graphics) bang code: SVG + JS timeline -> Chrome tung khung -> ffmpeg.
Dung: render_scene(js_code, duration, out_mp4, fps=24, quality='final', still_at=None)"""
import asyncio, os, shutil, subprocess, tempfile

CHROME = ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]
W, H = 1080, 1920

LIB = r"""
const NS='http://www.w3.org/2000/svg', C={bg:'#efe9dd',coral:'#ff6b5b',pink:'#f0416c',mint:'#14b8a6',yel:'#ffc933',wh:'#fff',ink:'#1b1f3b',sky:'#2f8fd8'};
const root=document.getElementById('root');
const $=(tag,a={},p=root)=>{const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e;};
const EA={lin:x=>x,out:x=>1-Math.pow(1-x,3),out5:x=>1-Math.pow(1-x,5),inout:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,in:x=>x*x*x,
 back:x=>{const c=1.70158,c3=c+1;return 1+c3*Math.pow(x-1,3)+c*Math.pow(x-1,2);},
 elastic:x=>x<=0?0:x>=1?1:Math.pow(2,-10*x)*Math.sin((x*10-.75)*(2*Math.PI/3))+1};
const lerp=(a,b,u)=>a+(b-a)*u, clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const nodes=[], fxs=[];
// G: nhom co toa do goc (x,y), ve noi dung quanh (0,0)
function G(x=0,y=0,p=root){const g=$('g',{},p);g._b={x,y,s:1,r:0,o:1,sx:null,sy:null};g._t=[];g._w=[];nodes.push(g);return g;}
// A: hoat canh thuoc tinh x,y,s,r,o,sx,sy tu t0 trong d giay. p={x:[a,b],...}
function A(g,t0,d,p,ease='out'){g._t.push({t0,d,p,e:EA[ease]||EA.out});return g;}
// W: troi nhe lien tuc (bien do ax, ay, chu ky T, pha ph)
function W(g,ax,ay,T=4,ph=0){g._w.push({ax,ay,T,ph});return g;}
// show/hide nhanh: hien tu t0 (pop), an tu t1
function pop(g,t0,d=.5,ease='back',from=.0){A(g,t0,d,{s:[from,1],o:[0,1]},ease);return g;}
function F(fn){fxs.push(fn);}
function draw(path,t0,d,ease='inout'){const L=path.getTotalLength();path.style.strokeDasharray=L;F(t=>{const u=clamp((t-t0)/d);path.style.strokeDashoffset=L*(1-EA[ease](u));path.style.opacity=t<t0?0:1;});}
function count(el,t0,d,a,b,fmt=v=>Math.round(v)){F(t=>{const u=clamp((t-t0)/d);el.textContent=fmt(lerp(a,b,EA.out(u)));});}
function fillw(rect,t0,d,w0,w1,ease='out'){F(t=>{const u=clamp((t-t0)/d);rect.setAttribute('width',Math.max(0,lerp(w0,w1,EA[ease](u))));});}
function apply(t){
 for(const g of nodes){
  const b=g._b,v={x:b.x,y:b.y,s:b.s,r:b.r,o:b.o,sx:b.sx,sy:b.sy};
  const keys=new Set();g._t.forEach(tr=>Object.keys(tr.p).forEach(k=>keys.add(k)));
  for(const k of keys){let val;const trs=g._t.filter(tr=>k in tr.p).sort((a,c)=>a.t0-c.t0);
   for(const tr of trs){ if(t<tr.t0){ if(val===undefined) val=tr.p[k][0]; break;} const u=clamp((t-tr.t0)/tr.d); val=lerp(tr.p[k][0],tr.p[k][1],tr.e(u)); }
   v[k]=val;}
  let x=v.x,y=v.y; for(const w of g._w){x+=w.ax*Math.sin(2*Math.PI*t/w.T+w.ph);y+=w.ay*Math.cos(2*Math.PI*t/w.T+w.ph);}
  const sx=(v.sx===null?v.s:v.sx), sy=(v.sy===null?v.s:v.sy);
  g.setAttribute('transform',`translate(${x.toFixed(2)} ${y.toFixed(2)}) rotate(${v.r.toFixed(2)}) scale(${Math.max(sx,1e-4).toFixed(4)} ${Math.max(sy,1e-4).toFixed(4)})`);
  g.setAttribute('opacity',clamp(v.o).toFixed(3));
 }
 for(const f of fxs) f(t);
}
// ---- thanh phan dung chung
function bg(mode){
 const d=$('defs');
 d.innerHTML=`<linearGradient id="bgg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3eee3"/><stop offset="1" stop-color="#e3dccb"/></linearGradient>
 <linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffefb"/><stop offset="1" stop-color="#f7f2e8"/></linearGradient>
 <linearGradient id="cor" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff9a5c"/><stop offset="1" stop-color="#f0416c"/></linearGradient>
 <linearGradient id="tea" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3fdcb8"/><stop offset="1" stop-color="#2f8fd8"/></linearGradient>
 <linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14b8a6" stop-opacity=".38"/><stop offset="1" stop-color="#14b8a6" stop-opacity="0"/></linearGradient>
 <filter id="sd" x="-30%" y="-30%" width="170%" height="180%"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#3a2f1c" flood-opacity=".20"/></filter>
 <filter id="hs" x="-30%" y="-30%" width="170%" height="180%"><feOffset in="SourceAlpha" dx="9" dy="11" result="o"/><feFlood flood-color="#1b1f3b" flood-opacity=".16"/><feComposite in2="o" operator="in" result="sh"/><feMerge><feMergeNode in="sh"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="gw" x="-60%" y="-60%" width="220%" height="240%"><feDropShadow dx="0" dy="8" stdDeviation="7" flood-color="#14786a" flood-opacity=".35"/></filter>
 <filter id="pg" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="4"/><feColorMatrix type="matrix" values="0 0 0 0 .35  0 0 0 0 .28  0 0 0 0 .18  0 0 0 .55 0"/></filter>
 <filter id="fb" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".004 .008" numOctaves="3" seed="9"/><feColorMatrix type="matrix" values="0 0 0 0 .55  0 0 0 0 .45  0 0 0 0 .3  0 0 0 .5 -.1"/></filter>
 <radialGradient id="vg" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#6b5a3a" stop-opacity="0"/><stop offset="1" stop-color="#6b5a3a" stop-opacity=".22"/></radialGradient>
 <clipPath id="pc"><rect x="100" y="330" width="880" height="650" rx="46"/></clipPath>`;
 if(mode=='ink'){$('rect',{width:1080,height:1920,fill:'#14172e'});const dd=G(0,0);for(let y=0;y<16;y++)for(let x=0;x<9;x++)$('circle',{cx:70+x*120,cy:60+y*120,r:3,fill:'#f3eee3',opacity:.09},dd);return;}
 $('rect',{width:1080,height:1920,fill:'url(#bgg)'});
 $('rect',{width:1080,height:1920,filter:'url(#fb)',opacity:.5});
 // luoi cham nhe nhu giay ke o
 const dots=G(0,0);for(let y=0;y<16;y++)for(let x=0;x<9;x++)$('circle',{cx:70+x*120,cy:60+y*120,r:3,fill:'#1b1f3b',opacity:.1},dots);
 // hinh trang tri bay cham o vung trong
 const deco=[[90,1640,'ring','#ff6b5b'],[960,1450,'tri','#ffc933'],[980,1700,'sq','#14b8a6'],[70,1330,'plus','#1b1f3b'],[950,1250,'ring','#2f8fd8'],[520,1690,'plus','#ff6b5b'],[170,1450,'sq','#ffc933']];
 deco.forEach((d,i)=>{const g=G(d[0],d[1]);g._b.r=i*17;
  if(d[2]=='ring')$('circle',{r:26,fill:'none',stroke:d[3],'stroke-width':9},g);
  else if(d[2]=='tri')$('polygon',{points:'0,-30 28,22 -28,22',fill:d[3],opacity:.95},g);
  else if(d[2]=='sq')$('rect',{x:-20,y:-20,width:40,height:40,rx:9,fill:d[3]},g);
  else {$('rect',{x:-24,y:-6,width:48,height:12,rx:6,fill:d[3]},g);$('rect',{x:-6,y:-24,width:12,height:48,rx:6,fill:d[3]},g);}
  W(g,10,14,6+i%3,i);A(g,0,.01,{r:[i*17,i*17]});g._t.push({t0:0,d:30,p:{r:[i*17,i*17+(i%2?90:-90)]},e:EA.lin});});
}
function blob(x,y,r,fill,t0=0,T=7,ph=0,op=1){const g=G(x,y);$('circle',{r,fill,filter:'url(#hs)'},g);W(g,18,22,T,ph);A(g,t0,.9,{s:[0,1],o:[0,op]},'out');return g;}
function glass(){const g=G(0,0);$('rect',{x:100,y:330,width:880,height:650,rx:46,fill:'url(#gl)',stroke:'#1b1f3b','stroke-opacity':.9,'stroke-width':4,filter:'url(#hs)'},g);
 for(let i=1;i<5;i++)$('rect',{x:140,y:330+i*125,width:800,height:2,fill:'#1b1f3b',opacity:.07},g);
 for(let i=1;i<7;i++)$('rect',{x:100+i*126,y:360,width:2,height:590,fill:'#1b1f3b',opacity:.05},g);
 // thanh tieu de cua so
 $('circle',{cx:150,cy:368,r:9,fill:'#ff6b5b'},g);$('circle',{cx:184,cy:368,r:9,fill:'#ffc933'},g);$('circle',{cx:218,cy:368,r:9,fill:'#14b8a6'},g);return g;}
function chip(x,y,text,col='#ffd23f',tc='#0e1538',size=34){const g=G(x,y);const w=text.length*size*.62+56;
 $('rect',{x:-w/2,y:-size*.95,width:w,height:size*1.9,rx:size,fill:col,stroke:'#1b1f3b','stroke-width':3.5,filter:'url(#hs)'},g);
 const t=$('text',{x:0,y:size*.36,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':size,fill:tc},g);t.textContent=text;return g;}
function kpi(cx,cy,col,label,val){ // the so lieu kieu poster
 const g=G(cx,cy);$('rect',{x:-105,y:-125,width:210,height:250,rx:34,fill:'#fff',stroke:'#1b1f3b','stroke-width':4,filter:'url(#hs)'},g);
 $('circle',{cx:-58,cy:-72,r:23,fill:col},g);$('path',{d:'M-70 -64 L-62 -74 L-56 -68 L-46 -80',stroke:'#fff','stroke-width':5,fill:'none','stroke-linecap':'round','stroke-linejoin':'round'},g);
 const v=$('text',{x:0,y:20,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':50,fill:'#1b1f3b'},g);v.textContent=val;
 const l=$('text',{x:0,y:62,'text-anchor':'middle','font-family':'Montserrat','font-weight':700,'font-size':21,fill:'#6b6a80','letter-spacing':1.5},g);l.textContent=label;
 $('rect',{x:-75,y:86,width:150,height:12,rx:6,fill:'#ece8dd'},g);const bar=$('rect',{x:-75,y:86,width:0,height:12,rx:6,fill:col},g);
 return {g,v,bar,col};}
function cap(text,t0,t1,size=54,dark=false){const g=G(540,1790);const w=Math.min(960,text.length*size*.6+90);
 $('rect',{x:-w/2,y:-size*.95,width:w,height:size*1.8,rx:size*.9,fill:dark?'#f3eee3':'#1b1f3b',filter:'url(#sd)'},g);
 const t=$('text',{x:0,y:size*.33,'text-anchor':'middle','font-family':'Montserrat','font-weight':700,'font-size':size,fill:dark?'#1b1f3b':'#fff'},g);t.textContent=text;
 A(g,t0,.35,{y:[1860,1790],o:[0,1]},'out');A(g,t1-.3,.3,{o:[1,0],y:[1790,1770]},'in');return g;}
function stamp(num,name,dark=false){const g=G(100,170);const b=$('rect',{x:0,y:-48,width:96,height:96,rx:26,fill:'#ffc933',stroke:'#1b1f3b','stroke-width':5,filter:'url(#hs)'},g);
 const n=$('text',{x:48,y:20,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':50,fill:'#1b1f3b'},g);n.textContent=num;
 const t=$('text',{x:122,y:12,'font-family':'Montserrat','font-weight':700,'font-size':32,fill:dark?'#f3eee3':'#1b1f3b','letter-spacing':4,opacity:.9},g);t.textContent=name;
 A(g,.2,.6,{x:[40,100],o:[0,1]},'out');A(g,4.4,.5,{o:[1,0]},'in');return g;}
// bieu do duong: pts=[[x,y],...] ; tra ve {path,dots,area}
function lineChart(pts,t0,d,opt={}){
 const dpath=pts.map((p,i)=>(i?'L':'M')+p[0]+' '+p[1]).join(' ');
 const area=$('path',{d:dpath+` L${pts[pts.length-1][0]} 960 L${pts[0][0]} 960 Z`,fill:'url(#area)'});area.setAttribute('clip-path','url(#pc)');
 const line=$('path',{d:dpath,stroke:opt.col||'#14b8a6','stroke-width':11,fill:'none','stroke-linecap':'round','stroke-linejoin':'round',filter:'url(#gw)'});
 draw(line,t0,d);
 const xs=pts.map(p=>p[0]),x0=xs[0],x1=xs[xs.length-1];
 F(t=>{const u=clamp((t-t0)/d);area.setAttribute('opacity',EA.inout(u)*.9);area.style.clipPath='none';});
 const dots=pts.map((p,i)=>{const frac=i/(pts.length-1);const g=G(p[0],p[1]);$('circle',{r:19,fill:'#fff',stroke:'#1b1f3b','stroke-width':7},g);A(g,t0+d*frac*.92,.4,{s:[0,1],o:[0,1]},'back');return g;});
 return {line,area,dots};}
function ring(g,r,t0,T=1.6,col='#1b1f3b'){const c=$('circle',{r,fill:'none',stroke:col,'stroke-width':4},g);F(t=>{if(t<t0){c.setAttribute('opacity',0);return;}const u=((t-t0)%T)/T;c.setAttribute('r',r*(1+u*1.1));c.setAttribute('opacity',(1-u)*.9);});}
function star(g,r,fill){const pts=[];for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*.45:r;pts.push((Math.cos(a)*rr).toFixed(1)+','+(Math.sin(a)*rr).toFixed(1));}return $('polygon',{points:pts.join(' '),fill},g);}
function tri(g,s,fill){return $('polygon',{points:`0,${-s} ${s*.95},${s*.7} ${-s*.95},${s*.7}`,fill},g);}

function kf(t,a,ease='out'){if(t<=a[0][0])return a[0][1];for(let i=1;i<a.length;i++){if(t<=a[i][0]){const u=(t-a[i-1][0])/(a[i][0]-a[i-1][0]);return lerp(a[i-1][1],a[i][1],EA[ease](u));}}return a[a.length-1][1];}
function gauge(cx,cy,r,col,t0,d,pct,fmt,label,parent){const g=G(cx,cy,parent);$('circle',{r:r+26,fill:'#fff',stroke:'#1b1f3b','stroke-width':4,filter:'url(#hs)'},g);
 $('circle',{r,fill:'none',stroke:'#ece8dd','stroke-width':22},g);const C2=2*Math.PI*r;
 const arc=$('circle',{r,fill:'none',stroke:col,'stroke-width':22,'stroke-linecap':'round',transform:'rotate(-90)'},g);arc.style.strokeDasharray=C2;
 const v=$('text',{x:0,y:r*.22,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':r*.62,fill:'#1b1f3b'},g);
 let lb=null;if(label){lb=$('text',{x:0,y:r+82,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':26,fill:'#1b1f3b','letter-spacing':3},g);lb.textContent=label;}
 F(t=>{const u=EA.out(clamp((t-t0)/d));arc.style.strokeDashoffset=C2*(1-pct*u);arc.style.opacity=u>0?1:0;v.textContent=fmt(pct*u);});
 g._arc={arc,C2,v};return g;}
function contour(cx,cy,n,rmax,t0){const out=[];for(let i=n;i>=1;i--){const r=rmax*i/n;let d='';for(let k=0;k<=72;k++){const a=k/72*Math.PI*2;const rr=r*(1+.09*Math.sin(3*a+i*.9)+.05*Math.sin(5*a+i*1.7));d+=(k?'L':'M')+(Math.cos(a)*rr).toFixed(1)+' '+(Math.sin(a)*rr*.82).toFixed(1)+' ';}
 const g=G(cx,cy);$('path',{d:d+'Z',fill:i%2?'rgba(20,184,166,.13)':'rgba(255,201,51,.18)',stroke:'#1b1f3b','stroke-opacity':.38,'stroke-width':4},g);A(g,t0+(n-i)*.09,.8,{s:[.2,1],o:[0,1]},'out');W(g,6,5,8+i%3,i);out.push(g);}return out;}
function phone(cx,cy,w,h,parent){const g=G(cx,cy,parent);$('rect',{x:-w/2,y:-h/2,width:w,height:h,rx:74,fill:'#1b1f3b',filter:'url(#hs)'},g);$('rect',{x:-w/2+16,y:-h/2+16,width:w-32,height:h-32,rx:60,fill:'#fffdf8'},g);$('rect',{x:-70,y:-h/2+30,width:140,height:34,rx:17,fill:'#1b1f3b'},g);return g;}
function row(cx,cy,col,label){const g=G(cx,cy);$('rect',{x:-400,y:-70,width:800,height:140,rx:40,fill:'#fff',stroke:'#1b1f3b','stroke-width':4,filter:'url(#hs)'},g);
 $('circle',{cx:-335,cy:0,r:30,fill:col},g);$('path',{d:'M-348 8 L-338 -4 L-330 4 L-318 -10',stroke:'#fff','stroke-width':6,fill:'none','stroke-linecap':'round','stroke-linejoin':'round'},g);
 const l=$('text',{x:-280,y:-12,'font-family':'Montserrat','font-weight':800,'font-size':26,fill:'#6b6a80','letter-spacing':3},g);l.textContent=label;
 $('rect',{x:-280,y:20,width:360,height:14,rx:7,fill:'#ece8dd'},g);const bar=$('rect',{x:-280,y:20,width:0,height:14,rx:7,fill:col},g);
 const v=$('text',{x:370,y:22,'text-anchor':'end','font-family':'Montserrat','font-weight':800,'font-size':64,fill:'#1b1f3b'},g);return {g,v,bar};}
let CAMERA;
function camera(){CAMERA=G(0,0);return CAMERA;}
window.setT=function(t){apply(t);};
"""

PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#0f1740}svg{display:block}</style></head>
<body><svg id="svg" xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><g id="root"></g></svg>
<script>%s
%s
setT(0);</script></body></html>"""


def scene_html(js):
    return PAGE % (W, H, W, H, LIB, js)


async def _frames(html, outdir, n, fps, quality, still_at):
    from playwright.async_api import async_playwright
    exe = next((c for c in CHROME if os.path.exists(c)), None)
    path = os.path.join(outdir, "scene.html"); open(path, "w", encoding="utf-8").write(html)
    async with async_playwright() as p:
        kw = dict(args=["--no-sandbox"]);
        if exe: kw["executable_path"] = exe
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        msgs = []; pg.on("pageerror", lambda e: msgs.append(str(e))); pg.on("console", lambda m: msgs.append(m.text) if m.type == "error" else None)
        await pg.goto("file://" + path); await pg.wait_for_timeout(300)
        frames = [still_at] if still_at is not None else [i / fps for i in range(n)]
        for i, t in enumerate(frames):
            await pg.evaluate("setT(%f)" % t)
            await pg.screenshot(path=os.path.join(outdir, "f%05d.png" % i) if still_at is not None else os.path.join(outdir, "f%05d.jpg" % i),
                                type="png" if still_at is not None else "jpeg", **({} if still_at is not None else dict(quality=96 if quality == "final" else 80)))
        await b.close()
        if msgs: print("JS:", msgs[:3])


def render_scene(js, duration, out, fps=24, quality="final"):
    tmp = tempfile.mkdtemp(prefix="mg_"); n = int(round(duration * fps))
    asyncio.run(_frames(scene_html(js), tmp, n, fps, quality, None))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17" if quality == "final" else "26", "-pix_fmt", "yuv420p", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True); return out


def still(js, out_png, t):
    tmp = tempfile.mkdtemp(prefix="mgs_")
    asyncio.run(_frames(scene_html(js), tmp, 1, 24, "final", t))
    shutil.copy(os.path.join(tmp, "f00000.png"), out_png); shutil.rmtree(tmp, ignore_errors=True)
