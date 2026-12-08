"""Engine GIAO DIEN & UNG DUNG (UI motion): man hinh toan khung, the bo goc, vong tien do, cong tac, man hinh khoa, ban do dinh vi,
bang xep hang, con tro bam. Ke chuyen bang HINH GIAO DIEN (khong nhan chu mo ta). Dung mg.py lam timeline/render."""
import os, sys, shutil, subprocess, tempfile, asyncio
sys.path.insert(0, os.path.dirname(__file__))
import mg

UI = r"""
const IND='#2a2a5a',VIO='#7b61ff',TEA='#2fd6c0',AMB='#ffb23f',PNK='#ff6b8a',SKY='#4a9ae8';
let UW;
function uibg(a,b){const d=$('defs');d.innerHTML=`<linearGradient id="ubg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${a||'#f2f0ff'}"/><stop offset="1" stop-color="${b||'#e4fbf6'}"/></linearGradient><filter id="usd" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#5b4fcf" flood-opacity=".18"/></filter><linearGradient id="ugr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${VIO}"/><stop offset="1" stop-color="${TEA}"/></linearGradient>`;
 $('rect',{width:1080,height:1920,fill:'url(#ubg)'});$('circle',{cx:950,cy:260,r:300,fill:'#d9d4ff',opacity:.5});$('circle',{cx:100,cy:1500,r:340,fill:'#c8f4ea',opacity:.5});UW=$('g',{});
 $('text',{x:80,y:100,'font-family':'Montserrat','font-weight':700,'font-size':34,fill:IND},UW).textContent='9:41';
 const bt=$('rect',{x:900,y:72,width:76,height:34,rx:10,fill:'none',stroke:IND,'stroke-width':4},UW);$('rect',{x:906,y:78,width:50,height:22,rx:6,fill:IND},UW);return UW;}
function ucard(x,y,w,h,t0,fill,r){const g=G(x,y,UW);const rc=$('rect',{x:0,y:0,width:w,height:h,rx:r||44,fill:fill||'#fff',filter:'url(#usd)'},g);A(g,t0,.55,{o:[0,1],y:[y+50,y]},'back');g.cw=w;g.ch=h;return g;}
function uring(par,cx,cy,r,t0,d,pct,col){$('circle',{cx,cy,r,fill:'none',stroke:'#e6e2f8','stroke-width':24},par);const c=$('circle',{cx,cy,r,fill:'none',stroke:col||'url(#ugr)','stroke-width':24,'stroke-linecap':'round',transform:`rotate(-90 ${cx} ${cy})`},par);const L=2*Math.PI*r;
 F(t=>{const u=EA.out(clamp((t-t0)/d))*pct;c.style.strokeDasharray=`${L*u} ${L}`;c.style.opacity=u>.002?1:0;});return c;}
function utoggle(par,x,y,t0,on){const g=$('g',{transform:`translate(${x} ${y})`},par);const bgc=$('rect',{x:0,y:0,width:90,height:50,rx:25,fill:'#d9d4f3'},g);const kn=$('circle',{cy:25,r:19,fill:'#fff'},g);
 F(t=>{const u=on?EA.inout(clamp((t-t0)/.35)):0;bgc.setAttribute('fill',on&&u>.5?VIO:'#d9d4f3');kn.setAttribute('cx',25+u*40);});return g;}
function cursor(keys){const g=$('g',{},UW);$('path',{d:'M0 0 L0 54 L14 42 L24 66 L34 61 L24 38 L44 38Z',fill:'#111',stroke:'#fff','stroke-width':4,'stroke-linejoin':'round'},g);const rg=$('circle',{r:0,fill:'none',stroke:VIO,'stroke-width':5,opacity:0},g);
 F(t=>{let i=0;while(i<keys.length-1&&t>=keys[i+1][0])i++;const a=keys[i],b=keys[Math.min(i+1,keys.length-1)];const u=b[0]==a[0]?1:EA.inout(clamp((t-a[0])/(b[0]-a[0])));g.setAttribute('transform',`translate(${lerp(a[1],b[1],u)} ${lerp(a[2],b[2],u)})`);g.style.display=t<keys[0][0]?'none':'';
  let tap=0;keys.forEach(k=>{if(k[3]&&t>k[0]&&t<k[0]+.5)tap=(t-k[0])/.5;});rg.setAttribute('r',tap*50);rg.setAttribute('opacity',tap>0?1-tap:0);});return g;}
function uava(par,x,y,r,col,glyph){const g=$('g',{transform:`translate(${x} ${y})`},par);$('circle',{r,fill:col},g);$('circle',{cy:-r*.22,r:r*.32,fill:'#fff'},g);$('rect',{x:-r*.5,y:r*.2,width:r,height:r*.6,rx:r*.3,fill:'#fff'},g);return g;}
function utoast(x,y,w,t0,t1,col,iconFn){const g=G(x,y,UW);$('rect',{x:0,y:0,width:w,height:110,rx:36,fill:'#fff',filter:'url(#usd)'},g);const ic=$('g',{transform:'translate(64 55)'},g);$('circle',{r:30,fill:col},ic);iconFn&&iconFn(ic);$('rect',{x:120,y:34,width:w-200,height:16,rx:8,fill:'#d9d4f3'},g);$('rect',{x:120,y:62,width:(w-200)*.6,height:14,rx:7,fill:'#ece9fb'},g);
 A(g,t0,.5,{o:[0,1],y:[y-80,y]},'back');if(t1)A(g,t1,.3,{o:[1,0]},'out');return g;}

// ====== THU VIEN UI THUC TE ======
function T(par,x,y,str,size,w,fill,anchor){const t=$('text',{x,y,'font-family':'Montserrat','font-weight':w||600,'font-size':size||30,fill:fill||IND,'text-anchor':anchor||'start'},par);t.textContent=str;return t;}
function ic(par,name,x,y,s,col){const g=$('g',{transform:`translate(${x} ${y}) scale(${s||1})`},par);const st={fill:'none',stroke:col||IND,'stroke-width':4.5,'stroke-linecap':'round','stroke-linejoin':'round'};
 const P_=d=>$('path',Object.assign({d},st),g);
 if(name=='home'){P_('M-22 4 L0 -18 L22 4 M-16 0 V20 H16 V0');}
 if(name=='wallet'){$('rect',Object.assign({x:-22,y:-14,width:44,height:32,rx:8},st),g);P_('M-22 -4 H22');$('circle',{cx:12,cy:8,r:3,fill:col||IND},g);}
 if(name=='chart'){P_('M-20 18 V-2 M-6 18 V-14 M8 18 V4 M22 18 V-20');}
 if(name=='user'){$('circle',Object.assign({cx:0,cy:-8,r:10},st),g);P_('M-20 20 Q0 -4 20 20');}
 if(name=='bell'){P_('M-16 12 Q-12 -4 -12 -10 A12 12 0 0 1 12 -10 Q12 -4 16 12Z M-6 18 H6');}
 if(name=='search'){$('circle',Object.assign({cx:-4,cy:-4,r:14},st),g);P_('M6 6 L20 20');}
 if(name=='plus'){P_('M0 -16 V16 M-16 0 H16');}
 if(name=='up'){P_('M0 18 V-14 M-12 -2 L0 -16 L12 -2');}
 if(name=='down'){P_('M0 -18 V14 M-12 2 L0 16 L12 2');}
 if(name=='qr'){$('rect',Object.assign({x:-20,y:-20,width:16,height:16},st),g);$('rect',Object.assign({x:4,y:-20,width:16,height:16},st),g);$('rect',Object.assign({x:-20,y:4,width:16,height:16},st),g);P_('M6 8 H20 M12 8 V20 M20 14 V20');}
 if(name=='star'){$('polygon',{points:'0,-20 6,-6 21,-5 10,5 13,20 0,12 -13,20 -10,5 -21,-5 -6,-6',fill:col||AMB,stroke:'none'},g);}
 if(name=='check'){P_('M-16 2 L-5 14 L18 -12');}
 if(name=='lock'){$('rect',Object.assign({x:-18,y:-4,width:36,height:28,rx:7},st),g);P_('M-10 -4 V-12 A10 10 0 0 1 10 -12 V-4');}
 if(name=='pin'){P_('M0 22 Q-20 0 -20 -8 A20 20 0 0 1 20 -8 Q20 0 0 22Z');$('circle',{cx:0,cy:-8,r:6,fill:col||IND},g);}
 if(name=='bike'){[[-16,8],[16,8]].forEach(w=>$('circle',Object.assign({cx:w[0],cy:w[1],r:9},st),g));P_('M-16 8 L-4 -10 H10 L16 8 M-4 -10 L-8 -18 M10 -10 L7 -20 H16');}
 if(name=='coin'){$('circle',{r:20,fill:AMB,stroke:'#c98a10','stroke-width':4},g);$('circle',{r:11,fill:'none',stroke:'#c98a10','stroke-width':3.5},g);}
 if(name=='heart'){P_('M0 18 L-18 0 A10 10 0 0 1 0 -10 A10 10 0 0 1 18 0Z');}
 if(name=='eye'){P_('M-22 0 Q0 -20 22 0 Q0 20 -22 0');$('circle',{r:6,fill:col||IND},g);}
 return g;}
function face(par,x,y,r,skin,hair,hat){const g=$('g',{transform:`translate(${x} ${y})`},par);$('circle',{r,fill:skin||'#f3c9a3'},g);$('path',{d:`M${-r} ${-r*.1} A${r} ${r} 0 0 1 ${r} ${-r*.1} Q0 ${-r*.5} ${-r} ${-r*.1}Z`,fill:hair||'#2b2118'},g);$('circle',{cx:-r*.3,cy:r*.1,r:r*.07,fill:'#2b2118'},g);$('circle',{cx:r*.3,cy:r*.1,r:r*.07,fill:'#2b2118'},g);$('path',{d:`M${-r*.25} ${r*.4} Q0 ${r*.6} ${r*.25} ${r*.4}`,fill:'none',stroke:'#a05a3a','stroke-width':r*.07,'stroke-linecap':'round'},g);
 if(hat)$('polygon',{points:`${-r*1.5},${-r*.2} 0,${-r*1.5} ${r*1.5},${-r*.2}`,fill:'#e8c476',stroke:'#b8923e','stroke-width':3},g);return g;}
function appbg(a,b){uibg(a||'#f4f6fb',b||'#eaf0f8');
 const sb=$('g',{transform:'translate(760 70)'},UW);[[0,10],[16,18],[32,26],[48,34]].forEach(x=>$('rect',{x:x[0],y:34-x[1],width:10,height:x[1],rx:3,fill:IND},sb));ic(sb,'bell',-40,22,.001,IND);
 return UW;}
function tabbar(active,t0){const g=G(0,1590,UW);$('rect',{x:30,y:0,width:1020,height:130,rx:44,fill:'#fff',filter:'url(#usd)'},g);
 [['home','Trang chủ'],['wallet','Ví'],['chart','Thống kê'],['user','Tôi']].forEach((a,i)=>{const x=165+i*250;ic(g,a[0],x,50,1.15,i==active?VIO:'#a8a4c4');T(g,x,108,a[1],24,i==active?800:600,i==active?VIO:'#a8a4c4','middle');});
 A(g,t0||0,.5,{o:[0,1]},'out');return g;}
function appheader(title,sub,t0){const g=G(60,130,UW);face(g,60,60,56,'#f3c9a3','#2b2118',true);T(g,150,52,sub,28,500,'#7a76a0');T(g,150,96,title,42,800,IND);const b=$('g',{},g);b.setAttribute('transform','translate(900 60)');$('circle',{r:44,fill:'#fff',filter:'url(#usd)'},b);ic(b,'bell',0,0,1,IND);$('circle',{cx:20,cy:-22,r:9,fill:PNK},b);A(g,t0||0,.5,{o:[0,1],y:[100,130]},'out');return g;}
window.setT=function(t){apply(t);};
"""

def scene_html(js):
    return mg.PAGE % (mg.W, mg.H, mg.W, mg.H, mg.LIB + UI, js)

def render_scene(js, duration, out, fps=24, quality="final"):
    tmp = tempfile.mkdtemp(prefix="ui_"); n = int(round(duration * fps))
    asyncio.run(mg._frames(scene_html(js), tmp, n, fps, quality, None))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(tmp, "f%05d.jpg"), "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17" if quality == "final" else "26", "-pix_fmt", "yuv420p", out], check=True)
    shutil.rmtree(tmp, ignore_errors=True); return out

def still(js, out_png, t):
    tmp = tempfile.mkdtemp(prefix="uis_")
    asyncio.run(mg._frames(scene_html(js), tmp, 1, 24, "final", t))
    shutil.copy(os.path.join(tmp, "f00000.png"), out_png); shutil.rmtree(tmp, ignore_errors=True)
