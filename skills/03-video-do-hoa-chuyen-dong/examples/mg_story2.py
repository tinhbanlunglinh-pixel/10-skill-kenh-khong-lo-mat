"""Chang trai Phong Menly - DO HOA CHUYEN DONG v2: moi canh mot MAN HINH/bo cuc khac nhau (ban do dong muc, dong thoi gian cuon,
dien thoai + mang luoi, radar ky nang + canh cua, man den chu lon, trang toi gian)."""
S = []

# ---------- 0: BAN DO DONG MUC + DONG HO DO
S.append(r"""
bg(); stamp('01','QUÊ NHÀ');
const rings=contour(540,880,9,470,.1);
const man=G(540,880); $('circle',{r:26,fill:'#1b1f3b',stroke:'#14b8a6','stroke-width':9,filter:'url(#gw)'},man); ring(man,26,.9,1.8,'#14b8a6'); pop(man,.4,.6);
// 1.71 ghim roi xuong + chip
const pin=G(540,880); $('path',{d:'M0 0 C-60 -70 -60 -150 0 -150 C60 -150 60 -70 0 0 Z',fill:'#ff6b5b',stroke:'#1b1f3b','stroke-width':5,transform:'translate(0 -30)',filter:'url(#hs)'},pin); $('circle',{cx:0,cy:-148,r:18,fill:'#fff'},pin);
A(pin,1.71,.9,{y:[420,850],o:[0,1]},'elastic');
const rp=G(540,880); ring(rp,40,2.2,1.8,'#ff6b5b');
const pc=chip(540,1010,'THANH HÓA','#ffc933','#1b1f3b',40); A(pc,1.9,.6,{o:[0,1],y:[1060,1010]},'back');
// 3.35 nha que
const hc=G(220,1250); $('rect',{x:-90,y:-90,width:180,height:180,rx:44,fill:'#fff',stroke:'#1b1f3b','stroke-width':4,filter:'url(#hs)'},hc);
$('rect',{x:-44,y:-4,width:88,height:62,rx:8,fill:'#ffc933'},hc);$('polygon',{points:'-62,-2 0,-56 62,-2',fill:'#ff6b5b'},hc);$('rect',{x:-11,y:22,width:22,height:36,rx:6,fill:'#1b1f3b'},hc); pop(hc,3.35,.7,'back');
const hl=chip(220,1385,'NHÀ QUÊ','#fff','#1b1f3b',26); pop(hl,3.6,.5);
// 4.57 ba dong ho = 0
const g0=gauge(540,1250,70,'#ff6b5b',4.7,.1,0,v=>Math.round(v*100)+'',null); 
""")
S[-1]=S[-1].replace("const g0=gauge(540,1250,70,'#ff6b5b',4.7,.1,0,v=>Math.round(v*100)+'',null); ","""
const GG=[gauge(500,1250,66,'#ff6b5b',5.0,.1,0,v=>'0','VỐN'),gauge(720,1250,66,'#14b8a6',5.0,.1,0,v=>'0','HẬU THUẪN'),gauge(940,1250,66,'#ffc933',5.0,.1,0,v=>'0','ĐƯỜNG TẮT')];
GG.forEach((g,i)=>pop(g,4.57+i*.22,.6));
const one=chip(540,720,'CHỈ CÓ MỘT ĐIỀU','#ffc933','#1b1f3b',38); A(one,6.43,.6,{o:[0,1],y:[780,720]},'back'); A(one,7.9,.4,{o:[1,0]},'in');
// 6.43 dong ho giua bat dau day (kinh nghiem) -> thay bang ring sang
ring(man,26,6.5,1.2,'#ffc933');
// 7.7 khong chiu dung yen: duong di cong tu giua len goc, ban do no rong
const route=$('path',{d:'M540 880 C650 760 700 640 880 520',stroke:'#1b1f3b','stroke-width':8,fill:'none','stroke-dasharray':'4 22','stroke-linecap':'round'}); draw(route,7.7,1.6);
F(t=>{route.style.strokeDasharray=t<9.3?'4 22':'none';});
A(man,7.7,1.7,{x:[540,880],y:[880,520]},'inout'); A(pin,7.6,.6,{o:[1,0],y:[850,780]},'in'); 
rings.forEach((r,i)=>A(r,7.7,2.4,{s:[1,1.5],o:[1,.3]},'out'));
cap('Thanh Hóa, một chàng trai',.7,3.3,50); cap('Nhà quê',3.4,4.5,56); cap('Hai bàn tay trắng',4.6,6.3,52); cap('Không chịu đứng yên',6.4,10.0,52);
""")

# ---------- 1: DONG THOI GIAN CUON DOC
S.append(r"""
bg(); stamp('02','NHỮNG NĂM ĐI LÀM');
const cam=G(0,0);
const KP=[[.4,380],[1.35,720],[2.43,980],[3.35,1240],[5.35,1560],[6.38,1840]];
const track=$('rect',{x:528,y:380,width:24,height:10,rx:12,fill:'#1b1f3b'},cam); const fill=$('rect',{x:534,y:380,width:12,height:10,rx:6,fill:'#14b8a6'},cam);
F(t=>{const y=kf(t,KP,'inout');track.setAttribute('height',Math.max(10,y-380));fill.setAttribute('height',Math.max(10,y-380-6));});
const node=(y,t0,col)=>{const g=G(540,y,cam);$('circle',{r:34,fill:'#fff',stroke:'#1b1f3b','stroke-width':6},g);$('circle',{r:14,fill:col},g);A(g,t0,.5,{s:[0,1],o:[0,1]},'back');return g;};
const card=(x,y,t0,title,icon,col)=>{const g=G(x,y,cam);$('rect',{x:-190,y:-80,width:380,height:160,rx:40,fill:'#fff',stroke:'#1b1f3b','stroke-width':4,filter:'url(#hs)'},g);
 $('circle',{cx:-110,cy:0,r:52,fill:col},g);icon(g);const t=$('text',{x:-40,y:12,'font-family':'Montserrat','font-weight':800,'font-size':34,fill:'#1b1f3b'},g);t.textContent=title;
 A(g,t0,.7,{x:[x+(x<540?-80:80),x],o:[0,1]},'out');return g;};
node(380,.4,'#14b8a6'); const st=chip(780,380,'ĐI LÀM','#ffc933','#1b1f3b',34); A(st,.4,.6,{o:[0,1],y:[430,380]},'back'); st.parent&&0; cam.appendChild(st);
node(720,1.35,'#ff6b5b'); card(300,720,1.35,'MỸ PHẨM',g=>{$('rect',{x:-124,y:-30,width:28,height:50,rx:8,fill:'#fff'},g);$('rect',{x:-122,y:-42,width:24,height:14,rx:4,fill:'#1b1f3b'},g);},'#ff6b5b');
node(980,2.43,'#ffc933'); card(780,980,2.43,'NHÀ HÀNG',g=>{$('path',{d:'M-136 0 H-84 A26 26 0 0 1 -136 0 Z',fill:'#fff'},g);$('path',{d:'M-136 -4 H-84 A26 26 0 0 1 -136 -4Z',fill:'#fff',transform:'translate(0 4)'},g);$('rect',{x:-138,y:-10,width:56,height:10,rx:5,fill:'#fff'},g);},'#ffc933');
node(1240,3.35,'#14b8a6'); card(300,1240,3.35,'SÀN TMĐT',g=>{$('rect',{x:-136,y:-20,width:52,height:34,rx:8,fill:'#fff'},g);$('circle',{cx:-124,cy:30,r:7,fill:'#fff'},g);$('circle',{cx:-98,cy:30,r:7,fill:'#fff'},g);},'#14b8a6');
// 5.35: ba nam = vong tron lon dem 0->3
const yr=gauge(540,1560,120,'#ff6b5b',5.4,1.6,1,v=>Math.round(v*3)+'','NĂM',cam); A(yr,5.35,.6,{s:[0,1],o:[0,1]},'back');
// 6.38 cong ty rieng: ngoi sao
const sg=G(540,1980,cam); $('circle',{r:58,fill:'#ffc933',stroke:'#1b1f3b','stroke-width':6},sg); star(sg,30,'#1b1f3b'); ring(sg,58,6.6,1.4,'#ffc933'); A(sg,6.38,.8,{s:[0,1],o:[0,1]},'elastic');
const cc=chip(790,1980,'CÔNG TY RIÊNG','#fff','#1b1f3b',32); A(cc,6.5,.6,{o:[0,1]},'out'); cam.appendChild(cc);
A(cam,3.9,1.3,{y:[0,-300]},'inout'); A(cam,5.9,1.0,{y:[-300,-780]},'inout');
// 8.01 gia phai tra: dong xu roi tu tren
const pr=chip(540,400,'GIÁ PHẢI TRẢ','#ff6b5b','#fff',40); A(pr,8.01,.6,{o:[0,1],y:[330,400]},'back');
for(let i=0;i<5;i++){const c=G(200+i*170,300); $('circle',{r:44,fill:'#ffc933',stroke:'#1b1f3b','stroke-width':5,filter:'url(#hs)'},c); const tx=$('text',{x:0,y:16,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':44,fill:'#1b1f3b'},c); tx.textContent='$'; A(c,8.1+i*.12,1.0,{y:[200,560+(i%2)*90],o:[0,1],r:[-30,0]},'elastic');}
cap('Làm đủ nghề',.7,5.2,52); cap('Ba năm',5.3,6.3,56); cap('Mở công ty riêng',6.4,7.9,52); cap('Mỗi bước đều trả giá',8.0,10.4,50);
""")

# ---------- 2: DIEN THOAI -> MANG LUOI THE GIOI -> THONG KE
S.append(r"""
bg(); stamp('03','ĐÊM, TRƯỚC MÀN HÌNH');
const cam=G(540,900); const world=G(-540,-900,cam);
const ph=phone(540,900,500,860,world); A(ph,0,1.0,{y:[1700,900]},'elastic');
// noi dung man hinh dien thoai
const orb=G(0,-230,ph); $('circle',{r:100,fill:'url(#tea)',filter:'url(#gw)'},orb); const ot=$('text',{x:0,y:30,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':84,fill:'#fff'},orb); ot.textContent='AI'; ring(orb,100,.9,2,'#14b8a6'); A(orb,.4,.8,{s:[0,1],o:[0,1]},'elastic');
const bub=(y,w,col,t0,right)=>{const b=G(right?60:-60,y,ph);$('rect',{x:-w/2,y:-34,width:w,height:68,rx:34,fill:col},b);A(b,t0,.5,{o:[0,1],y:[y+30,y],s:[.6,1]},'back');return b;};
bub(-40,300,'#ece8dd',.9,false); bub(60,220,'#1b1f3b',1.2,true); bub(160,340,'#ece8dd',1.5,false); bub(260,240,'#14b8a6',1.8,true);
A(cam,1.85,1.5,{s:[1,.48]},'inout');
// 1.85 the gioi rong hon: mang luoi quanh dien thoai
const N=[];for(let i=0;i<30;i++){const a=i*2.399,r=360+Math.sqrt(i)*150;N.push([540+Math.cos(a)*r*1.1,900+Math.sin(a)*r*1.05]);}
N.forEach((p,i)=>{const n=G(p[0],p[1],world);$('circle',{r:26+(i%4)*8,fill:['#ffc933','#14b8a6','#ff6b5b','#2f8fd8'][i%4],stroke:'#1b1f3b','stroke-width':5},n);A(n,2.3+i*.07,.5,{s:[0,1],o:[0,1]},'back');W(n,8,10,5+i%3,i);});
for(let i=1;i<N.length;i++){const j=i-1-(i%3>i-1?0:i%3);const l=$('line',{x1:N[i][0],y1:N[i][1],x2:N[j][0],y2:N[j][1],stroke:'#1b1f3b','stroke-opacity':.28,'stroke-width':6},world);F(t=>l.setAttribute('opacity',clamp((t-2.3-i*.07)/.4)));}
const th=chip(540,640,'NGOÀI KIA…','#fff','#1b1f3b',40); A(th,4.07,.6,{o:[0,1],y:[700,640]},'back');
// 4.95 thong ke: ba dong ngang
const rows=[row(540,1330,'#ff6b5b','TĂNG TRƯỞNG'),row(540,1480,'#14b8a6','NGƯỜI DÙNG'),row(540,1630,'#ffc933','HÀI LÒNG')];
rows.forEach((r,i)=>{A(r.g,4.95+i*.3,.7,{x:[200,540],o:[0,1]},'out');A(r.g,7.3,.4,{o:[1,0]},'in');});
count(rows[0].v,5.0,2.0,0,128,v=>'+'+Math.round(v)+'%'); count(rows[1].v,5.3,2.0,0,2.4,v=>v.toFixed(1)+'M'); count(rows[2].v,5.6,2.0,0,98,v=>Math.round(v)+'%');
fillw(rows[0].bar,5.0,2,0,300); fillw(rows[1].bar,5.3,2,0,230); fillw(rows[2].bar,5.6,2,0,350);
// 7.66 phai den do
const arr=G(540,1500); $('path',{d:'M-140 40 L140 40 M85 -15 L140 40 L85 95',stroke:'#ff6b5b','stroke-width':22,fill:'none','stroke-linecap':'round','stroke-linejoin':'round',filter:'url(#gw)'},arr); A(arr,7.66,.8,{x:[-260,0],o:[0,1]},'out'); W(arr,16,0,1.5);
const go=chip(540,1330,'TÔI PHẢI ĐẾN ĐÓ','#ffc933','#1b1f3b',44); A(go,7.9,.6,{o:[0,1],y:[1390,1330]},'back');
cap('Rồi anh thấy AI',.5,1.8,56); cap('Một thế giới rộng hơn',1.9,3.9,50); cap('Ngoài kia, người ta làm điều lớn',4.1,7.5,44); cap('Anh phải ra đó',7.7,10.4,54);
""")

# ---------- 3: RADAR KY NANG + CANH CUA
S.append(r"""
bg(); stamp('04','RA THẾ GIỚI');
const CX=540,CY=860,R=310; const V=[[CX,CY-R],[CX+R*.866,CY+R*.5],[CX-R*.866,CY+R*.5]];
[.25,.5,.75,1].forEach((k,i)=>{const g=G(0,0);$('polygon',{points:V.map(p=>(CX+(p[0]-CX)*k)+','+(CY+(p[1]-CY)*k)).join(' '),fill:i==3?'#fffdf8':'none',stroke:'#1b1f3b','stroke-opacity':i==3?.9:.22,'stroke-width':i==3?5:3,filter:i==3?'url(#hs)':'none'},g);A(g,.1+i*.1,.6,{o:[0,1],s:[.8,1]},'out');g._b.x=0;});
V.forEach(p=>$('line',{x1:CX,y1:CY,x2:p[0],y2:p[1],stroke:'#1b1f3b','stroke-opacity':.2,'stroke-width':3}));
const poly=$('polygon',{fill:'rgba(20,184,166,.35)',stroke:'#14b8a6','stroke-width':10,'stroke-linejoin':'round'});
const KFS=[[[.4,0],[1.2,.25],[1.98,.25],[3.0,.85]],[[.4,0],[1.2,.2],[3.1,.2],[4.1,.75]],[[.4,0],[1.2,.2],[4.28,.2],[5.3,.7]]];
const dots=V.map(p=>$('circle',{r:20,fill:'#fff',stroke:'#1b1f3b','stroke-width':6}));
const pct=V.map((p,i)=>{const t=$('text',{x:p[0],y:p[1]+(i?72:-92),'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':50,fill:'#1b1f3b'});return t;});
F(t=>{const pts=V.map((p,i)=>{const v=kf(t,KFS[i],'inout');return [CX+(p[0]-CX)*v,CY+(p[1]-CY)*v,v];});poly.setAttribute('points',pts.map(q=>q[0]+','+q[1]).join(' '));pts.forEach((q,i)=>{dots[i].setAttribute('cx',q[0]);dots[i].setAttribute('cy',q[1]);dots[i].setAttribute('opacity',clamp((t-.4)*3));pct[i].textContent=Math.round(q[2]*100)+'%';pct[i].setAttribute('opacity',clamp((t-.6)*3));});});
const L=[['CÔNG CỤ',CX,CY-R-165,1.98,'#ff6b5b'],['THỊ TRƯỜNG',CX+R*.866+40,CY+R*.5+150,3.1,'#14b8a6'],['ĐỐI TÁC',CX-R*.866-40,CY+R*.5+150,4.28,'#ffc933']];
L.forEach(l=>{const c=chip(l[1],l[2],l[0],l[4],l[4]=='#ffc933'?'#1b1f3b':'#fff',32);A(c,l[3],.6,{s:[0,1],o:[0,1]},'back');});
// 5.48 canh cua
const floor=$('rect',{x:80,y:1612,width:920,height:8,rx:4,fill:'#1b1f3b'});
const door=G(850,1480); const gl=$('circle',{r:230,fill:'#ffc933',opacity:0},door);F(t=>gl.setAttribute('opacity',clamp((t-6.2)/2.2)*.3));
const dp=G(0,0,door); $('rect',{x:-80,y:-130,width:160,height:260,rx:40,fill:'#ffc933',stroke:'#1b1f3b','stroke-width':6,filter:'url(#hs)'},dp); $('circle',{cx:42,cy:8,r:10,fill:'#1b1f3b'},dp);
A(door,5.3,.7,{s:[0,1],o:[0,1]},'elastic'); A(dp,7.6,1.4,{sx:[1,.8]},'inout');
const man=G(150,1580); $('circle',{r:28,fill:'#1b1f3b',stroke:'#14b8a6','stroke-width':9,filter:'url(#gw)'},man); A(man,5.48,.5,{o:[0,1],s:[0,1]},'back');
for(let i=0;i<5;i++)A(man,5.9+i*.85,.7,{x:[150+i*118,150+(i+1)*118],y:[1580,1580]},'inout');
const hint=chip(560,1380,'GẦN ĐỦ RỒI','#fff','#1b1f3b',34); A(hint,6.0,.6,{o:[0,1],y:[1440,1380]},'back');
cap('Anh học từng chút',.5,1.9,54); cap('Từng công cụ, từng thị trường',2.0,4.2,42); cap('Từng đối tác',4.3,5.4,54); cap('Đến đủ gần, cánh cửa sẽ mở',5.5,10.4,46);
""")

# ---------- 4: MAN DEN - CHU LON
S.append(r"""
bg('ink'); stamp('05','CÁNH CỬA KHÔNG MỞ',true);
const big=$('text',{x:540,y:700,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':520,fill:'#f3eee3'}); big.textContent='0';
const bg0=G(540,700); A(bg0,0,.01,{o:[1,1]});
F(t=>{const u=EA.back(clamp((t-.3)/.8));big.setAttribute('transform',`translate(540 ${700-250}) scale(${Math.max(u,.01)}) translate(-540 ${-(700-250)})`);big.setAttribute('opacity',clamp((t-.3)*4));});
const lb=chip(540,790,'NGƯỜI CHỜ SẴN','#ffc933','#1b1f3b',40); A(lb,.7,.6,{o:[0,1],y:[840,790]},'back');
// cua vang dong kin + khoa
const door=G(760,1230); $('rect',{x:-110,y:-180,width:220,height:360,rx:54,fill:'#ffc933',stroke:'#f3eee3','stroke-width':6},door); $('circle',{cx:58,cy:14,r:13,fill:'#14172e'},door);
const lock=G(0,40,door); $('rect',{x:-32,y:-8,width:64,height:54,rx:13,fill:'#14172e'},lock); $('path',{d:'M-19 -8 V-30 A19 19 0 0 1 19 -30 V-8',stroke:'#14172e','stroke-width':11,fill:'none'},lock); A(lock,1.9,.7,{s:[0,1],o:[0,1]},'elastic');
A(door,0,.1,{x:[760,760]}); [[1.85,12],[2.5,-9],[3.2,10]].forEach(a=>{A(door,a[0],.12,{x:[760,760+a[1]]},'out');A(door,a[0]+.12,.4,{x:[760+a[1],760]},'elastic');});
const man=G(330,1300); $('circle',{r:30,fill:'#14172e',stroke:'#14b8a6','stroke-width':10},man); A(man,0,.8,{x:[100,330],o:[0,1]},'out'); [[1.85,60],[2.5,60],[3.2,60]].forEach(a=>{A(man,a[0]-.25,.25,{x:[330,330+a[1]]},'in');A(man,a[0],.4,{x:[330+a[1],330]},'out');});
// dem song phang
const el=$('path',{d:'M60 1600 L240 1600 L280 1540 L330 1660 L370 1600 L1020 1600',stroke:'#ff6b5b','stroke-width':9,fill:'none','stroke-linecap':'round','stroke-linejoin':'round'}); draw(el,.5,3.2,'inout');
// 4.29 hinh khoi troi di
const mk=(x,y,t0,kind,col)=>{const g=G(x,y);if(kind=='c')$('circle',{r:70,fill:col},g);else if(kind=='t')tri(g,80,col);else $('circle',{r:55,fill:'none',stroke:col,'stroke-width':20},g);A(g,t0,.6,{s:[0,1],o:[0,1]},'back');A(g,t0+1.2,2.6,{x:[x,x+(kind=='c'?650:540)],y:[y,y-140-(kind=='t'?120:0)],o:[1,0],s:[1,.4]},'in');W(g,0,10,3,x);return g;};
mk(560,1030,4.29,'c','url(#cor)'); mk(320,1110,4.6,'t','#ffc933'); mk(520,1260,4.9,'r','#14b8a6');
for(let i=0;i<3;i++){const c=chip(300+i*190,1000+i*20,['+128%','2.4M','98%'][i],'#f3eee3','#1b1f3b',34);A(c,4.4+i*.3,.5,{o:[0,1]},'out');A(c,6.4+i*.2,1.6,{x:[300+i*190,1250],o:[1,0]},'in');}
const ni=chip(540,1500,'KHÔNG CHỜ AI','#ff6b5b','#fff',44); A(ni,6.97,.6,{o:[0,1],y:[1560,1500]},'back');
cap('Không ai chờ sẵn',.5,1.8,56,true); cap('Không cánh cửa nào mở sẵn',1.9,4.2,46,true); cap('Điều lớn lao không đứng đợi',4.3,6.8,46,true); cap('Chưa từng đợi ai',7.0,10.4,56,true);
""")

# ---------- 5: TRANG TOI GIAN - HAI BAN TAY
S.append(r"""
bg(); stamp('06','SAU CÙNG');
const man=G(540,500); $('circle',{r:34,fill:'#1b1f3b',stroke:'#14b8a6','stroke-width':11,filter:'url(#gw)'},man); A(man,.4,1.1,{y:[240,1180],o:[0,1]},'elastic'); A(man,2.0,.3,{sy:[1,.82],sx:[1,1.12]},'out');
const dr=G(540,640); $('circle',{r:190,fill:'url(#cor)',filter:'url(#hs)'},dr); A(dr,0,.6,{s:[0,1],o:[0,1]},'elastic'); A(dr,2.13,.12,{o:[1,0]},'lin');
for(let i=0;i<14;i++){const a=i*(Math.PI*2/14)+.2,s=G(540,640);const w=64+(i%4)*14;$('polygon',{points:`0,0 ${w},${-w*.4} ${w*.5},${w}`,fill:i%2?'#ff6b5b':'#f0416c',stroke:'#1b1f3b','stroke-width':3},s);
 A(s,2.13,1.9,{x:[540,540+Math.cos(a)*(280+i*14)],y:[640,640+Math.sin(a)*240+460+i*22],r:[0,260*(i%2?1:-1)],o:[1,0]},'out');F(t=>{s.setAttribute('visibility',t<2.13?'hidden':'visible');});}
const cr=chip(540,380,'MỘNG ĐÃ VỠ','#ff6b5b','#fff',42); A(cr,2.2,.6,{o:[0,1],y:[430,380]},'back'); A(cr,3.5,.4,{o:[1,0]},'in');
// 3.68 hai ban tay lon + so 2
const hand=(cx,flip)=>{const g=G(cx,1380);g._b.s=1.5;const s=flip?-1:1;$('rect',{x:-44,y:-10,width:88,height:110,rx:34,fill:'#14b8a6',stroke:'#1b1f3b','stroke-width':5},g);for(let i=0;i<4;i++)$('rect',{x:-44+i*23,y:-70-(i==1||i==2?22:i==3?0:-6),width:19,height:90,rx:10,fill:'#14b8a6',stroke:'#1b1f3b','stroke-width':5},g);$('rect',{x:s*50-9,y:10,width:19,height:70,rx:10,fill:'#14b8a6',stroke:'#1b1f3b','stroke-width':5,transform:`rotate(${-32*s} ${s*50} 40)`},g);return g;};
const h1=hand(360,false),h2=hand(720,true); A(h1,3.68,.9,{y:[1750,1380],o:[0,1],s:[1.5,1.5]},'elastic'); A(h2,3.8,.9,{y:[1750,1380],o:[0,1],s:[1.5,1.5]},'elastic'); W(h1,0,9,3); W(h2,0,9,3,1);
const gl=G(540,1330); $('circle',{r:330,fill:'#14b8a6',opacity:0},gl); F(t=>gl.firstChild.setAttribute('opacity',clamp((t-4.2)/2)*.16));
const n2=$('text',{x:540,y:760,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':400,fill:'#1b1f3b',opacity:0}); n2.textContent='0';
F(t=>{const u=clamp((t-4.6)/.8);n2.setAttribute('opacity',u);n2.textContent=Math.round(2*EA.out(clamp((t-4.7)/.8)));n2.setAttribute('transform',`translate(540 620) scale(${.6+.4*EA.back(u)}) translate(-540 -620)`);});
const bl=chip(540,860,'BÀN TAY','#ffc933','#1b1f3b',40); A(bl,4.9,.6,{o:[0,1],y:[910,860]},'back');
const up=$('path',{d:'M240 1130 C360 1090 420 1020 540 1010 S760 880 880 800',stroke:'#14b8a6','stroke-width':10,fill:'none','stroke-linecap':'round'}); draw(up,6.2,2.8);
cap('Chàng trai ngồi lại',.6,2.0,54); cap('Mộng đã vỡ',2.1,3.5,58); cap('Còn đôi tay thì vẫn còn đó',3.7,12.0,50);
""")
DUR = [10.4, 10.4, 10.4, 10.4, 10.4, 12.0]
