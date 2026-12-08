"""Engine DU LIEU & BAN DO (data storytelling / infographic bien tap): giay kem, net muc, ban do Viet Nam, tuyen duong ve dan,
cot nha cao tang, duong bieu do, rao can, duong dua. Ke chuyen bang HINH (so lieu + ban do), khong nhan chu mo ta.
Dung mg.py lam bo timeline/render (SVG + JS -> Chrome tung khung -> ffmpeg)."""
import os, sys, json, shutil, subprocess, tempfile, asyncio
sys.path.insert(0, os.path.dirname(__file__))
import mg

GEO = json.load(open(os.path.join(os.path.dirname(__file__), "vn_geo.json")))

DAT = r"""
const INK='#2a2118',RED='#d6432c',ORG='#f0a04a',BLU='#5a8fc0',PAP='#efe6d4',GRN='#6a9a5a',GLD='#e8b04a';
let WG;
function paper(){ $('rect',{width:1080,height:1920,fill:PAP});
 for(let y=0;y<1920;y+=60)$('line',{x1:0,y1:y,x2:1080,y2:y,stroke:INK,'stroke-opacity':.05});
 for(let x=0;x<1080;x+=60)$('line',{x1:x,y1:0,x2:x,y2:1920,stroke:INK,'stroke-opacity':.05});
 WG=$('g',{});return WG;}
function cam(keys){F(t=>{let i=0;while(i<keys.length-1&&t>=keys[i+1][0])i++;const a=keys[i],b=keys[Math.min(i+1,keys.length-1)];const u=b[0]==a[0]?1:EA.inout(clamp((t-a[0])/(b[0]-a[0])));
 const s=lerp(a[1],b[1],u),cx=lerp(a[2],b[2],u),cy=lerp(a[3],b[3],u);WG.setAttribute('transform',`translate(${540-cx*s} ${960-cy*s}) scale(${s})`);});}
const CT=GEO.cities,ROUTE=GEO.route;
function vnMap(par,t0){const g=$('g',{},par);
 $('rect',{x:-600,y:-600,width:2300,height:3100,fill:'#cfe3ea'},g);
 GEO.grat.forEach(d=>$('path',{d,fill:'none',stroke:'#fff','stroke-width':1.6,opacity:.7},g));
 GEO.nb.forEach(n=>{const e=$('path',{d:n.d,fill:'#ece3cf',stroke:'#9d927c','stroke-width':1.8,'stroke-linejoin':'round'},g);});
 const fill=$('path',{d:GEO.vn,fill:'#f7d9a0',stroke:'none'},g);const out=$('path',{d:GEO.vn,fill:'none',stroke:INK,'stroke-width':3.4,'stroke-linejoin':'round'},g);draw(out,t0,1.6);
 F(t=>fill.setAttribute('opacity',clamp((t-t0-.7)/.8)));
 [['hn','#7a6a4a'],['dn','#7a6a4a'],['hue','#7a6a4a'],['nt','#7a6a4a']].forEach(c=>{const p=CT[c[0]];$('circle',{cx:p[0],cy:p[1],r:6,fill:c[1],opacity:.8},g);});
 return g;}
function cityLbl(k,txt,dx,dy,t0){const p=CT[k];const t=$('text',{x:p[0]+dx,y:p[1]+dy,'font-family':'Lora','font-weight':700,'font-size':30,fill:INK},WG);t.textContent=txt;F(tt=>t.setAttribute('opacity',clamp((tt-t0)/.4)));return t;}
function pulse(x,y,col,t0,r){const g=$('g',{transform:`translate(${x} ${y})`},WG);const c=$('circle',{r:r||12,fill:col},g);const rg=$('circle',{r:r||12,fill:'none',stroke:col,'stroke-width':3},g);
 F(t=>{if(t<t0){g.style.display='none';return;}g.style.display='';const u=EA.back(clamp((t-t0)/.5));c.setAttribute('r',(r||12)*u);const k=((t-t0)%1.6)/1.6;rg.setAttribute('r',(r||12)*(1+k*2.6));rg.setAttribute('opacity',(1-k)*.8);});return g;}
function person(par,x,y,k,col){const g=$('g',{transform:`translate(${x} ${y}) scale(${k||1})`},par);$('circle',{cx:0,cy:-26,r:9,fill:col||INK},g);$('rect',{x:-10,y:-14,width:20,height:30,rx:10,fill:col||INK},g);return g;}
function bikeG(par,col){const g=$('g',{},par);[[-14,0],[14,0]].forEach(w=>$('circle',{cx:w[0],cy:w[1],r:8,fill:'none',stroke:col||INK,'stroke-width':3.2},g));$('path',{d:'M-14 0 L-2 -16 L12 -16 L14 0 M-2 -16 L-6 -24 M12 -16 L9 -26 L16 -26',fill:'none',stroke:col||INK,'stroke-width':3.2,'stroke-linecap':'round','stroke-linejoin':'round'},g);return g;}
function along(path,g,t0,d,ease){const L=path.getTotalLength();F(t=>{const u=EA[ease||'inout'](clamp((t-t0)/d));const p=path.getPointAtLength(L*u),q=path.getPointAtLength(Math.min(L,L*u+2));g.setAttribute('transform',`translate(${p.x.toFixed(1)} ${p.y.toFixed(1)})`);g.style.display=t<t0?'none':'';});}
function stripes(x,y,w,h,t0,seed){const n=45,bw=w/n;const g=$('g',{},WG);for(let i=0;i<n;i++){const v=.5+.5*Math.sin(i/n*Math.PI*1.4+seed)+.15*Math.sin(i*2.1);const r=$('rect',{x:x+i*bw,y,width:bw-1,height:h,fill:`hsl(${200-v*190},62%,${60-v*10}%)`},g);F(t=>r.setAttribute('opacity',clamp((t-t0-i*.02)/.2)));}return g;}
function meter(x,y,w,t0,col,fillTo,icon){const g=$('g',{transform:`translate(${x} ${y})`},WG);$('rect',{x:70,y:-14,width:w,height:28,rx:14,fill:'#ddd0b4',stroke:INK,'stroke-width':3},g);const f=$('rect',{x:70,y:-14,width:0,height:28,rx:14,fill:col},g);
 const ic=$('g',{},g);icon(ic);F(t=>{const u=EA.back(clamp((t-t0)/.5));g.style.display=t<t0?'none':'';ic.setAttribute('transform',`scale(${u})`);f.setAttribute('width',Math.max(0,fillTo*w*EA.out(clamp((t-t0-.4)/1.2))));});return g;}
function coinIc(g){$('circle',{r:26,fill:GLD,stroke:INK,'stroke-width':3},g);$('circle',{r:15,fill:'none',stroke:'#b8860b','stroke-width':3},g);}
function handIc(g){$('path',{d:'M-18 14 L-18 -4 Q-18 -10 -12 -10 L-12 -22 Q-12 -28 -6 -28 Q0 -28 0 -22 L0 -12 L8 -12 Q14 -12 14 -6 L14 4 Q14 18 2 20 L-10 20Z',fill:'none',stroke:INK,'stroke-width':3.4,'stroke-linejoin':'round'},g);}
function arrowIc(g){$('path',{d:'M-22 18 Q-26 -14 8 -16 L8 -28 L28 -10 L8 8 L8 -4 Q-10 -2 -8 18Z',fill:'none',stroke:INK,'stroke-width':3.4,'stroke-linejoin':'round'},g);}
function banIc(g){$('circle',{r:30,fill:'none',stroke:RED,'stroke-width':7},g);$('line',{x1:-21,y1:-21,x2:21,y2:21,stroke:RED,'stroke-width':7,'stroke-linecap':'round'},g);}
window.setT=function(t){apply(t);};
"""

def scene_html(js):
    return mg.PAGE % (mg.W, mg.H, mg.W, mg.H, mg.LIB + 'const GEO=' + json.dumps(GEO) + ';' + DAT, js)

def render_scene(js, duration, out, fps=24, quality="final"):
    tmp = tempfile.mkdtemp(prefix="dat_"); n = int(round(duration * fps))
    asyncio.run(mg._frames(scene_html(js), tmp, n, fps, quality, None))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17" if quality == "final" else "26", "-pix_fmt", "yuv420p", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True); return out

def still(js, out_png, t):
    tmp = tempfile.mkdtemp(prefix="dats_")
    asyncio.run(mg._frames(scene_html(js), tmp, 1, 24, "final", t))
    shutil.copy(os.path.join(tmp, "f00000.png"), out_png); shutil.rmtree(tmp, ignore_errors=True)
