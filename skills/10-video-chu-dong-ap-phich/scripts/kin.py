"""Engine CHU DONG & AP PHICH (kinetic typography / poster): nen kem cham bi, dai cheo do-den truot vao, chu Anton khong lo co khoi 3D,
bong lap (echo), vach toc do, vong tron mui ten, dap chu (slam). Chu la hinh anh chinh cua phong cach. Dung mg.py lam timeline/render."""
import os, sys, shutil, subprocess, tempfile, asyncio
sys.path.insert(0, os.path.dirname(__file__))
import mg

KIN = r"""
const KR='#dc3a35',KK='#111',KC='#f4efe0',KY='#ffc933';
let KW;
function kbg(band,t0){const d=$('defs');d.innerHTML=`<pattern id="kdt" width="34" height="34" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="9" cy="9" r="4.4" fill="${KR}" opacity=".32"/><circle cx="26" cy="26" r="4.4" fill="${KR}" opacity=".32"/></pattern>`;
 $('rect',{width:1080,height:1920,fill:KC});$('rect',{width:1080,height:1920,fill:'url(#kdt)'});
 const b=$('polygon',{points:'470,-100 760,-100 300,2020 10,2020',fill:band||KR});const s=$('polygon',{points:'1180,420 1180,2020 600,2020',fill:KK});
 F(t=>{const u=EA.out5(clamp((t-(t0||0))/.7));b.setAttribute('transform',`translate(${(1-u)*-900} 0)`);s.setAttribute('transform',`translate(${(1-u)*700} ${(1-u)*500})`);});
 KW=$('g',{});return KW;}
function kword(txt,cx,cy,size,t0,t1,o){o=o||{};const g=$('g',{},KW);const rot=o.rot===undefined?-5:o.rot;const N=o.depth||14;
 const mk=(fill,dx,dy,par,stroke)=>{const t=$('text',{x:dx,y:dy,'text-anchor':'middle','font-family':'Anton','font-size':size,fill:fill||'none',stroke:stroke||'none','stroke-width':stroke?3:0,'dominant-baseline':'middle'},par);t.textContent=txt;return t;};
 const ech=$('g',{},g);for(let i=3;i>=1;i--){const e=mk('none',-i*26,0,ech,KR);e.setAttribute('opacity',.25+.1*(3-i));}
 for(let i=N;i>=1;i--)mk(KK,i*.9,i*.9,g);const top=mk(o.col||KC,0,0,g);mk('none',0,0,g,KK);
 F(t=>{if(t<t0||(t1&&t>t1+.3)){g.style.display='none';return;}g.style.display='';const u=clamp((t-t0)/.55);const e=EA.back(u);const s=lerp(2.4,1,e);const o2=t1?1-clamp((t-t1)/.3):1;
  const shk=t<t0+.5?Math.sin((t-t0)*60)*8*(1-u):0;g.setAttribute('transform',`translate(${cx+shk} ${cy}) rotate(${rot}) scale(${s})`);g.setAttribute('opacity',(u>0?1:0)*o2);ech.setAttribute('opacity',clamp(1-u)*1.4+.0);});return g;}
function kspeed(t0,t1,n){const g=$('g',{},KW);for(let i=0;i<(n||16);i++){const y=200+(i*113)%1500,len=240+(i*67)%380,w=3+(i%3)*2;const l=$('rect',{height:w,width:len,fill:KK,opacity:.55},g);F(t=>{if(t<t0||t>t1){l.style.display='none';return;}l.style.display='';const k=((t-t0)*1.6+i*.19)%1;l.setAttribute('x',1180-k*1500);l.setAttribute('y',y+(i%2?4:-4)*k);});}return g;}
function kcirc(x,y,t0,r){const g=$('g',{transform:`translate(${x} ${y})`},KW);$('circle',{r:r||90,fill:KR,stroke:KK,'stroke-width':6},g);$('path',{d:'M-40 0 H38 M10 -30 L40 0 L10 30',fill:'none',stroke:'#fff','stroke-width':14,'stroke-linecap':'round','stroke-linejoin':'round'},g);
 F(t=>{const u=EA.back(clamp((t-t0)/.5));g.setAttribute('transform',`translate(${x} ${y}) scale(${u}) rotate(${(1-u)*-90})`);g.style.display=u<=.001?'none':'';});return g;}
function kbar(x,y,w,h,t0,fill,rot){const r=$('rect',{x:0,y:0,width:w,height:h,fill:fill||KK},KW);F(t=>{const u=EA.out5(clamp((t-t0)/.35));r.setAttribute('transform',`translate(${x} ${y}) rotate(${rot||0}) scale(${u} 1)`);r.style.display=u<=.001?'none':'';});return r;}
function kwipe(t0,col){const p=$('polygon',{points:'-200,2100 1300,2100 1300,-200',fill:col||KK},KW);F(t=>{const u=EA.inout(clamp((t-t0)/.5));p.setAttribute('transform',`translate(${(1-u)*1600} ${(1-u)*-1600})`);p.style.display=u<=.001?'none':'';});}

/* ===== THU VIEN HINH HOA AP PHICH (nhan vat, vat the, phong canh) - net den day, mau phang ===== */
const OL={stroke:KK,'stroke-width':7,'stroke-linejoin':'round','stroke-linecap':'round'};
function ob(tag,a,par){return $(tag,Object.assign({},OL,a),par||KW);}
function ilPop(x,y,s,t0,rot,mv,par){const g=$('g',{},par||KW);const inner=$('g',{},g);
 F(t=>{const u=EA.back(clamp((t-t0)/.6));const m=mv?mv(t):[0,0,1];g.setAttribute('transform',`translate(${x+m[0]} ${y+m[1]}) rotate(${rot||0}) scale(${s*u*(m[2]===undefined?1:m[2])})`);g.style.display=u<=.001?'none':'';});return inner;}
function ilHero(g,o){o=o||{};const sk='#f2c29b',sh=o.shirt||'#2f6fd0',hp=o.hat===false?false:true;
 const arm=(sx,d)=>{ob('path',{d:d,fill:'none','stroke-width':36},g);ob('path',{d:d,fill:'none',stroke:sk,'stroke-width':22},g);};
 const ar=o.arms||'down';
 if(ar=='up'){arm(-1,'M-44 -215 Q-100 -290 -82 -395');arm(1,'M44 -215 Q100 -290 82 -395');}
 else if(ar=='knock'){arm(-1,'M-44 -215 Q-70 -140 -58 -86');arm(1,'M44 -215 Q120 -250 170 -270');}
 else if(ar=='reach'){arm(-1,'M-44 -215 Q-70 -140 -58 -86');arm(1,'M44 -215 Q130 -240 190 -215');}
 else{arm(-1,'M-44 -215 Q-74 -140 -58 -80');arm(1,'M44 -215 Q74 -140 58 -80');}
 ob('rect',{x:-36,y:-120,width:30,height:120,rx:10,fill:o.pants||KK},g);ob('rect',{x:6,y:-120,width:30,height:120,rx:10,fill:o.pants||KK},g);
 ob('rect',{x:-50,y:-16,width:46,height:24,rx:11,fill:'#fff'},g);ob('rect',{x:4,y:-16,width:46,height:24,rx:11,fill:'#fff'},g);
 ob('rect',{x:-48,y:-245,width:96,height:140,rx:26,fill:sh},g);
 ob('circle',{cx:0,cy:-292,r:50,fill:sk},g);
 if(hp){ob('path',{d:'M-102 -305 Q0 -332 102 -305 L0 -436Z',fill:o.hatc||KY},g);$('path',{d:'M-48 -302 Q-54 -252 -32 -246',fill:'none',stroke:KK,'stroke-width':4},g);}
 const sad=o.mood=='sad';
 $('circle',{cx:-18,cy:-292,r:5.5,fill:KK},g);$('circle',{cx:18,cy:-292,r:5.5,fill:KK},g);
 if(sad){$('path',{d:'M-20 -258 Q0 -276 20 -258',fill:'none',stroke:KK,'stroke-width':5,'stroke-linecap':'round'},g);$('path',{d:'M-30 -310 L-10 -304 M30 -310 L10 -304',stroke:KK,'stroke-width':5,'stroke-linecap':'round'},g);
  const tr=$('path',{d:'M-24 -278 q-8 14 0 20 q8 -6 0 -20z',fill:'#5ab4ff',stroke:KK,'stroke-width':3},g);F(t=>{const k=(t*1.2)%1;tr.setAttribute('transform',`translate(0 ${k*46})`);tr.setAttribute('opacity',1-k);});}
 else{$('path',{d:'M-22 -270 Q0 -244 22 -270Z',fill:'#fff',stroke:KK,'stroke-width':5,'stroke-linejoin':'round'},g);$('circle',{cx:-34,cy:-272,r:9,fill:'#ff8b7a',opacity:.7},g);$('circle',{cx:34,cy:-272,r:9,fill:'#ff8b7a',opacity:.7},g);}
 return g;}
function ilBike(g,o){o=o||{};
 const wh=(cx)=>{const w=$('g',{transform:`translate(${cx} 0)`},g);const sp=$('g',{},w);ob('circle',{r:64,fill:'#fff','stroke-width':14},sp);ob('circle',{r:10,fill:KK},sp);[0,45,90,135].forEach(a=>$('line',{x1:-58,y1:0,x2:58,y2:0,stroke:KK,'stroke-width':4,transform:`rotate(${a})`},sp));F(t=>sp.setAttribute('transform',`rotate(${t*380})`));return w;};
 wh(-125);wh(125);
 ob('path',{d:'M-125 0 L-40 -112 L72 -112 L125 0',fill:'none','stroke-width':14},g);
 ob('path',{d:'M-70 -112 Q-20 -200 90 -176 L128 -112Z',fill:KR},g);
 ob('rect',{x:-86,y:-140,width:110,height:28,rx:12,fill:KK},g);
 ob('path',{d:'M108 -130 L100 -220 L142 -232',fill:'none','stroke-width':12},g);ob('circle',{cx:140,cy:-168,r:16,fill:KY},g);
 ob('path',{d:'M-50 -150 L-38 -262 Q-8 -284 34 -252 L46 -150Z',fill:'#2f6fd0'},g);
 ob('path',{d:'M22 -240 L108 -222',fill:'none','stroke-width':34},g);ob('path',{d:'M22 -240 L108 -222',fill:'none',stroke:'#f2c29b','stroke-width':20},g);
 ob('circle',{cx:-4,cy:-312,r:48,fill:'#f2c29b'},g);ob('path',{d:'M-104 -322 Q-4 -348 96 -322 L-4 -444Z',fill:KY},g);
 $('circle',{cx:14,cy:-312,r:5.5,fill:KK},g);$('circle',{cx:42,cy:-312,r:5.5,fill:KK},g);$('path',{d:'M14 -290 Q30 -270 46 -292Z',fill:'#fff',stroke:KK,'stroke-width':4},g);
 for(let i=0;i<4;i++){const c=ob('circle',{r:20+i*6,fill:'#fff','stroke-width':5},g);F(t=>{const k=((t*1.1)+i*.25)%1;c.setAttribute('cx',-190-k*210);c.setAttribute('cy',-20-k*40);c.setAttribute('opacity',1-k);});}
 return g;}
function ilSun(x,y,r,t0){const g=ilPop(x,y,1,t0,0);const rs=$('g',{},g);for(let i=0;i<12;i++)ob('path',{d:'M-14 '+(-r-18)+' L0 '+(-r-70)+' L14 '+(-r-18)+'Z',fill:KY,'stroke-width':5,transform:`rotate(${i*30})`},rs);F(t=>rs.setAttribute('transform',`rotate(${t*14})`));ob('circle',{r:r,fill:KY},g);return g;}
function ilHouse(g){ob('rect',{x:-130,y:-170,width:260,height:170,fill:'#f8ecd2'},g);ob('path',{d:'M-170 -160 L0 -300 L170 -160Z',fill:'#c8903f'},g);
 for(let i=-2;i<=2;i++)$('line',{x1:i*34,y1:-168,x2:i*20,y2:-285+Math.abs(i)*28,stroke:KK,'stroke-width':4,opacity:.45},g);
 ob('rect',{x:-30,y:-110,width:60,height:110,rx:6,fill:'#7a4a22'},g);ob('rect',{x:62,y:-130,width:52,height:52,fill:'#9ad7f0'},g);ob('rect',{x:-114,y:-130,width:52,height:52,fill:'#9ad7f0'},g);return g;}
function ilField(t0){const g=$('g',{},KW);
 ob('path',{d:'M-60 1040 L240 720 L470 960 L690 640 L1000 1000 L1160 860 L1160 1180 L-60 1180Z',fill:'#5fa878'},g);
 ob('path',{d:'M-60 1180 L1160 1180 L1160 1920 L-60 1920Z',fill:'#8fcf6a'},g);
 for(let r=0;r<6;r++){$('path',{d:`M-60 ${1260+r*70} Q270 ${1220+r*70} 540 ${1260+r*70} T1160 ${1260+r*70}`,fill:'none',stroke:'#3c8a4a','stroke-width':14,'stroke-linecap':'round'},g);}
 F(t=>{const u=EA.out5(clamp((t-t0)/.8));g.setAttribute('transform',`translate(0 ${(1-u)*500})`);});return g;}
function ilCity(x,y,t0){const g=$('g',{transform:`translate(${x} ${y})`},KW);
 [[-440,150,420,'#2f6fd0'],[-280,130,300,KR],[-140,170,560,'#111'],[40,140,380,KY],[190,170,480,'#2a9a6a'],[370,130,320,KR]].forEach((b,i)=>{const bg=$('g',{},g);
  ob('rect',{x:b[0],y:-b[2],width:b[1],height:b[2],fill:b[3],'vector-effect':'non-scaling-stroke'},bg);
  for(let r=0;r<Math.floor(b[2]/70);r++)for(let c=0;c<2;c++)$('rect',{x:b[0]+22+c*(b[1]/2-6),y:-b[2]+24+r*70,width:b[1]/2-34,height:34,rx:5,fill:'#fff6c8',opacity:.92},bg);
  F(t=>{const u=EA.back(clamp((t-t0-i*.5)/.9));bg.setAttribute('transform',`translate(0 0) scale(1 ${Math.max(u,.001)})`);bg.style.display=u<=.001?'none':'';});});
 ob('rect',{x:-480,y:0,width:960,height:28,fill:KK},g);return g;}
function ilStack(x,y,s,t0,n,dt){const g=$('g',{transform:`translate(${x} ${y}) scale(${s})`},KW);for(let i=0;i<n;i++){const c=$('g',{},g);ob('rect',{x:-86,y:-i*30-30,width:172,height:30,fill:'#e0a512','stroke-width':6},c);ob('ellipse',{cx:0,cy:-i*30-30,rx:86,ry:28,fill:KY,'stroke-width':6},c);$('ellipse',{cx:0,cy:-i*30-30,rx:52,ry:15,fill:'none',stroke:KK,'stroke-width':4,opacity:.6},c);
  F(t=>{const u=EA.back(clamp((t-t0-i*dt)/.35));c.setAttribute('transform',`translate(0 ${(1-u)*-120})`);c.style.display=u<=.001?'none':'';});}return g;}
function ilCoin(g){ob('circle',{r:62,fill:KY},g);$('circle',{r:44,fill:'none',stroke:KK,'stroke-width':5,'stroke-dasharray':'9 7'},g);ob('path',{d:'M0 -28 L8 -9 L28 -9 L12 3 L18 22 L0 11 L-18 22 L-12 3 L-28 -9 L-8 -9Z',fill:'#e0a512','stroke-width':4},g);return g;}
function ilDoor(x,y,s,t0,tOpen){const g=ilPop(x,y,s,t0,0);
 const ray=$('polygon',{points:'0,-250 -700,-1300 700,-1300',fill:KY,opacity:0},g);
 ob('rect',{x:-170,y:-520,width:340,height:520,fill:'#2b1a10'},g);
 const lt=$('rect',{x:-150,y:-500,width:300,height:500,fill:'#fff3b0',opacity:0},g);
 const dp=$('g',{transform:'translate(-150 0)'},g);ob('rect',{x:0,y:-500,width:300,height:500,fill:'#b5692f'},dp);ob('rect',{x:34,y:-460,width:100,height:180,rx:8,fill:'#c97d3f','stroke-width':5},dp);ob('rect',{x:166,y:-460,width:100,height:180,rx:8,fill:'#c97d3f','stroke-width':5},dp);ob('rect',{x:34,y:-250,width:232,height:210,rx:8,fill:'#c97d3f','stroke-width':5},dp);ob('circle',{cx:262,cy:-230,r:15,fill:KY},dp);
 const lk=$('g',{transform:'translate(150 -260)'},dp);ob('path',{d:'M-26 -26 V-52 A26 26 0 0 1 26 -52 V-26',fill:'none','stroke-width':12},lk);ob('rect',{x:-40,y:-30,width:80,height:64,rx:12,fill:KR},lk);$('circle',{cy:2,r:8,fill:KK},lk);
 F(t=>{const u=EA.inout(clamp((t-tOpen)/.9));dp.setAttribute('transform',`translate(-150 0) scale(${1-u*.85} 1)`);lt.setAttribute('opacity',u);ray.setAttribute('opacity',u*.75);lk.style.display=t>tOpen?'none':'';});return g;}
function ilFig(x,y,s,t0,vx,col){const g=ilPop(x,y,s,t0,0,t=>[ (t-t0)*vx*Math.max(0,1), Math.abs(Math.sin(t*7))*-10,1]);col=col||'#4a4a5c';
 ob('rect',{x:-30,y:-120,width:26,height:120,rx:10,fill:col,'stroke-width':6},g);ob('rect',{x:4,y:-120,width:26,height:120,rx:10,fill:col,'stroke-width':6},g);ob('rect',{x:-44,y:-250,width:88,height:140,rx:26,fill:col,'stroke-width':6},g);ob('circle',{cy:-298,r:46,fill:col,'stroke-width':6},g);return g;}
function ilPodium(x,y,s,t0){const g=ilPop(x,y,s,t0,0);[[-230,190,'#c9c9d4','2'],[0,290,KY,'1'],[230,140,'#d99a5b','3']].forEach(b=>{ob('rect',{x:b[0]-100,y:-b[1],width:200,height:b[1],fill:b[2]},g);const t=$('text',{x:b[0],y:-b[1]+120,'text-anchor':'middle','font-family':'Anton','font-size':130,fill:KK},g);t.textContent=b[3];});return g;}
function ilConfetti(t0,n){for(let i=0;i<(n||40);i++){const c=$('rect',{width:16,height:26,fill:[KR,KY,'#2f6fd0','#2a9a6a'][i%4],stroke:KK,'stroke-width':3},KW);const x0=60+(i*263)%960;F(t=>{const k=clamp((t-t0-(i%9)*.06)/2.6);c.style.display=k>0?'':'none';c.setAttribute('transform',`translate(${x0+Math.sin(k*9+i)*40} ${-60+k*2100}) rotate(${k*700+i*30})`);});}}
window.setT=function(t){apply(t);};
"""

def scene_html(js):
    return mg.PAGE % (mg.W, mg.H, mg.W, mg.H, mg.LIB + KIN, js)

def render_scene(js, duration, out, fps=24, quality="final"):
    tmp = tempfile.mkdtemp(prefix="kin_"); n = int(round(duration * fps))
    asyncio.run(mg._frames(scene_html(js), tmp, n, fps, quality, None))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17" if quality == "final" else "26", "-pix_fmt", "yuv420p", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True); return out

def still(js, out_png, t):
    tmp = tempfile.mkdtemp(prefix="kins_")
    asyncio.run(mg._frames(scene_html(js), tmp, 1, 24, "final", t))
    shutil.copy(os.path.join(tmp, "f00000.png"), out_png); shutil.rmtree(tmp, ignore_errors=True)
