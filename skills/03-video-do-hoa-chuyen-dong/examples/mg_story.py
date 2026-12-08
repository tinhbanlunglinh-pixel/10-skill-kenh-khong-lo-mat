"""Chang trai Phong Menly - phong cach 03 DO HOA CHUYEN DONG. Moc thoi gian = timings.json (cung loi dan)."""
S = []   # JS tung canh
GX, GY = 100, 330

S.append(r"""
bg(); blob(900,300,150,'url(#cor)',0,8,0,1); blob(150,1580,140,'url(#tea)',.2,9,2,1); glass(); stamp('01','QUÊ NHÀ');
// 0.4 chang trai = mot cham sang
const man=G(240,900); $('circle',{r:26,fill:'#1b1f3b',stroke:'#14b8a6','stroke-width':9,filter:'url(#gw)'},man); ring(man,26,.9,1.8,'#14b8a6'); pop(man,.4,.6);
// 1.71 Thanh Hoa
const pin=chip(330,730,'THANH HÓA'); A(pin,1.71,.7,{y:[520,730],o:[0,1],s:[1,1]},'elastic');
// 3.35 nha que: ngoi nha phang
const house=G(230,1560); $('rect',{x:-70,y:-10,width:140,height:100,rx:10,fill:'#ffc933'},house); tri(house,0,'#ff6b5b'); $('polygon',{points:'-95,-6 0,-85 95,-6',fill:'#ff6b5b'},house); $('rect',{x:-16,y:30,width:32,height:60,rx:8,fill:'#1b1f3b'},house); pop(house,3.35,.7); W(house,0,6,3);
const hc=chip(230,1420,'NHÀ QUÊ','#fff','#1b1f3b',28); pop(hc,3.7,.5);
// 4.57 hai ban tay trang: 3 the so 0
const k=[kpi(250,1140,'#ff6b5b','VỐN','0'),kpi(540,1140,'#14b8a6','HẬU THUẪN','0'),kpi(830,1140,'#ffc933','ĐƯỜNG TẮT','0')];
k.forEach((c,i)=>{pop(c.g,4.57+i*.22,.6)});
// 6.43 chi co mot thu -> the "1" dung dau, thanh bar day dan
const one=chip(400,440,'CHỈ CÓ MỘT ĐIỀU','#ffc933','#1b1f3b',36); A(one,6.43,.6,{y:[500,440],o:[0,1]},'back');
fillw(k[1].bar,6.6,2.4,0,150);
// 7.7 khong chiu dung yen: duong di len
const pts=[[240,900],[360,820],[470,860],[590,700],[690,740],[790,520],[880,430]];
const ch=lineChart(pts,7.7,1.7); ch.dots[0].style.display='none';
A(man,7.7,1.7,{x:[240,880],y:[900,430]},'inout');
cap('Thanh Hóa, một chàng trai',.7,3.3,50); cap('Nhà quê',3.4,4.5,56); cap('Hai bàn tay trắng',4.6,6.3,52); cap('Không chịu đứng yên',6.4,10.0,52);
const cam=0;
""")

S.append(r"""
bg(); blob(900,300,150,'url(#cor)',0,8,1,1); blob(150,1580,140,'url(#tea)',0,9,3,1); glass(); stamp('02','NHỮNG NĂM ĐI LÀM');
const pts=[[240,900],[390,780],[560,830],[700,620],[860,560]];
// 0.4 di lam: duong ve tu dau
const ch=lineChart(pts,.4,7.0,{}); ch.dots.forEach(d=>d.style.display='none');
const man=G(240,900); $('circle',{r:26,fill:'#1b1f3b',stroke:'#14b8a6','stroke-width':9,filter:'url(#gw)'},man);
A(man,.4,.95,{x:[240,390],y:[900,780]},'inout'); A(man,1.35,1.08,{x:[390,560],y:[780,830]},'inout'); A(man,2.43,.92,{x:[560,700],y:[830,620]},'inout');
const lab=(x,y,t,s,col)=>{const c=chip(x,y,t,col||'#fff','#1b1f3b',30);A(c,s,.6,{y:[y+60,y],o:[0,1]},'back');return c;};
lab(390,700,'MỸ PHẨM',1.35); lab(560,760,'NHÀ HÀNG',2.43,'#ffc933');
// 3.35 san TMDT: gio hang + chuoi diem
const cart=G(700,520); $('rect',{x:-44,y:-26,width:88,height:56,rx:12,fill:'#14b8a6'},cart); $('path',{d:'M-56 -42 L-38 -42 L-30 -26',stroke:'#fff','stroke-width':8,fill:'none','stroke-linecap':'round'},cart); $('circle',{cx:-22,cy:48,r:9,fill:'#fff'},cart);$('circle',{cx:22,cy:48,r:9,fill:'#fff'},cart); pop(cart,3.35,.6);
const el=chip(700,440,'SÀN TMĐT','#fff','#1b1f3b',30); A(el,3.5,.6,{o:[0,1],y:[500,440]},'back');
// 5.35 ba nam: dong ho dem
const big=G(540,1020); $('rect',{x:-210,y:-150,width:420,height:300,rx:60,fill:'#fff',stroke:'#1b1f3b','stroke-width':5,filter:'url(#hs)'},big);
const bt=$('text',{x:0,y:30,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':170,fill:'#1b1f3b'},big); bt.textContent='0';
const bl=$('text',{x:0,y:100,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':38,fill:'#ff6b5b','letter-spacing':6},big); bl.textContent='NĂM';
pop(big,5.35,.6); count(bt,5.4,.7,0,3); A(big,6.9,.6,{y:[1020,1180],s:[1,.55]},'inout');
// 6.38 mo cong ty rieng: ngoi sao + ring
const star1=G(860,560); star(star1,64,'#ffc933'); ring(star1,64,6.5,1.4,'#ffc933'); pop(star1,6.38,.8,'elastic');
const co=chip(830,372,'CÔNG TY RIÊNG','#ffc933','#1b1f3b',30); A(co,6.5,.6,{o:[0,1]},'out');
// 8.01 moi buoc deu tra gia: 3 cot gia roi
const pr=chip(540,1500,'GIÁ PHẢI TRẢ','#ff6b5b','#fff',36); A(pr,8.01,.6,{y:[1560,1500],o:[0,1]},'back');
for(let i=0;i<3;i++){const c=G(300+i*240,1380); $('circle',{r:44,fill:'#ffc933',stroke:'#b8860b','stroke-width':8},c); const tx=$('text',{x:0,y:16,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':44,fill:'#a67c00'},c); tx.textContent='$'; A(c,8.1+i*.15,.9,{y:[1100,1380],o:[0,1]},'elastic');}
cap('Làm đủ nghề',.7,5.2,52); cap('Ba năm',5.3,6.3,56); cap('Mở công ty riêng',6.4,7.9,52); cap('Mỗi bước đều trả giá',8.0,10.4,50);
""")

S.append(r"""
bg(); blob(900,300,150,'url(#cor)',0,8,0,1); glass(); stamp('03','ĐÊM, TRƯỚC MÀN HÌNH');
const cam=G(0,0);
// 0.4 AI: qua cau lon phat sang giua panel
const ai=G(540,640); $('circle',{r:150,fill:'url(#tea)',filter:'url(#gw)'},ai); const at=$('text',{x:0,y:50,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':140,fill:'#fff'},ai); at.textContent='AI'; ring(ai,150,.9,2,'#14b8a6'); ring(ai,150,1.7,2,'#14b8a6'); A(ai,.4,1.0,{s:[0,1],o:[0,1]},'elastic');
A(ai,1.85,1.4,{s:[1,.42],y:[640,360]},'inout');
// 1.85 the gioi rong hon: mang luoi cham toa ra
const net=G(540,640); const N=[];for(let i=0;i<26;i++){const a=i*2.399,r=120+Math.sqrt(i)*105;N.push([Math.cos(a)*r*1.5,Math.sin(a)*r*.62]);}
N.forEach((p,i)=>{const n=G(540+p[0],640+p[1]);$('circle',{r:9+(i%4)*4,fill:['#ffc933','#14b8a6','#ff6b5b','#2f8fd8'][i%4]},n);A(n,1.9+i*.06,.5,{s:[0,1],o:[0,.95]},'back');W(n,6,8,5+i%3,i);});
for(let i=1;i<N.length;i++){const j=i-1-(i%3>i-1?0:i%3);const l=$('line',{x1:540+N[i][0],y1:640+N[i][1],x2:540+N[j][0],y2:640+N[j][1],stroke:'#1b1f3b','stroke-opacity':.22,'stroke-width':3});F(t=>l.setAttribute('opacity',clamp((t-1.9-i*.06)/.4)));}
// 4.07 nghi: bong bong
const th=chip(540,880,'NGOÀI KIA…','#fff','#1b1f3b',34); A(th,4.07,.6,{o:[0,1],y:[940,880]},'back');
// 4.95 nguoi ta lam dieu lon: 3 the so tang vot
const k=[kpi(250,1190,'#ff6b5b','TĂNG TRƯỞNG','+0%'),kpi(540,1190,'#14b8a6','NGƯỜI DÙNG','0M'),kpi(830,1190,'#ffc933','HÀI LÒNG','0%')];
k.forEach((c,i)=>{pop(c.g,4.95+i*.3,.6);}); 
count(k[0].v,5.0,2.0,0,128,v=>'+'+Math.round(v)+'%'); count(k[1].v,5.3,2.0,0,2.4,v=>v.toFixed(1)+'M'); count(k[2].v,5.6,2.0,0,98,v=>Math.round(v)+'%');
fillw(k[0].bar,5.0,2,0,110); fillw(k[1].bar,5.3,2,0,90); fillw(k[2].bar,5.6,2,0,140);
// 7.66 phai den do: mui ten + cham bay len goc
const arr=G(540,1450); $('path',{d:'M-120 40 L120 40 M70 -10 L120 40 L70 90',stroke:'#ffc933','stroke-width':16,fill:'none','stroke-linecap':'round','stroke-linejoin':'round',filter:'url(#gw)'},arr); A(arr,7.66,.8,{x:[-300,0],o:[0,1]},'out'); W(arr,14,0,1.6);
const go=chip(540,1580,'TÔI PHẢI ĐẾN ĐÓ','#ffc933','#1b1f3b',36); A(go,7.9,.6,{o:[0,1],y:[1620,1580]},'back');
cap('Rồi anh thấy AI',.5,1.8,56); cap('Một thế giới rộng hơn',1.9,3.9,50); cap('Ngoài kia, người ta làm điều lớn',4.1,7.5,44); cap('Anh phải ra đó',7.7,10.4,54);
""")

S.append(r"""
bg(); blob(900,300,150,'url(#cor)',0,8,0,1); blob(150,1580,140,'url(#tea)',0,9,2,1); glass(); stamp('04','RA THẾ GIỚI');
// 0.4 hoc tung chut: cot bac thang moc dan
const bars=[];const H0=[120,200,290,400,520];
H0.forEach((h,i)=>{const g=G(230+i*135,960); const r=$('rect',{x:-48,y:-h,width:96,height:h,rx:22,fill:['#14b8a6','#14b8a6','#14b8a6','#2fa8d8','#ffc933'][i],opacity:.92},g); A(g,.4+i*.22,.7,{sy:[0,1],o:[0,1]},'out'); g._b.sx=1; bars.push(g);});
// 1.98 / 3.1 / 4.28 ba the tien do
const L=['CÔNG CỤ','THỊ TRƯỜNG','ĐỐI TÁC'], T0=[1.98,3.1,4.28], V=[78,64,52], Cc=['#ff6b5b','#14b8a6','#ffc933'];
const k=L.map((l,i)=>{const c=kpi(250+i*290,1230,Cc[i],l,'0%'); pop(c.g,T0[i],.6); count(c.v,T0[i]+.1,1.3,0,V[i],v=>Math.round(v)+'%'); fillw(c.bar,T0[i]+.1,1.3,0,V[i]*1.5); return c;});
// nhan vat la cham nhay len bac thang
const man=G(180,830); $('circle',{r:26,fill:'#1b1f3b',stroke:'#14b8a6','stroke-width':9,filter:'url(#gw)'},man);
const xs=[230,365,500,635,770],ys=[960-120-30,960-200-30,960-290-30,960-400-30,960-520-30];
for(let i=0;i<5;i++){A(man,.8+i*1.0,.7,{x:[i?xs[i-1]:180,xs[i]],y:[i?ys[i-1]:830,ys[i]],},'inout');}
// 5.48 canh cua mo ra
const door=G(870,420); $('rect',{x:-70,y:-110,width:140,height:220,rx:34,fill:'#ffc933',filter:'url(#gw)'},door); $('circle',{cx:38,cy:6,r:9,fill:'#a67c00'},door); const gl=$('circle',{r:210,fill:'#ffc933',opacity:0},door); F(t=>gl.setAttribute('opacity',clamp((t-5.6)/1.8)*.25));
A(door,5.2,.7,{s:[0,1],o:[0,1]},'elastic'); A(door,6.3,1.6,{sx:[1,.72]},'inout');
const hint=chip(740,250,'GẦN ĐỦ RỒI','#fff','#1b1f3b',30); A(hint,5.6,.6,{o:[0,1],y:[300,250]},'back');
cap('Anh học từng chút',.5,1.9,54); cap('Từng công cụ, từng thị trường',2.0,4.2,42); cap('Từng đối tác',4.3,5.4,54); cap('Đến đủ gần, cánh cửa sẽ mở',5.5,10.4,46);
""")

S.append(r"""
bg(); blob(900,300,150,'url(#cor)',0,8,0,1); blob(150,1580,140,'url(#tea)',0,9,2,1); glass(); stamp('05','CÁNH CỬA KHÔNG MỞ');
const cam=G(0,0);
// cua dong kin + o khoa
const door=G(820,600); $('rect',{x:-90,y:-150,width:180,height:300,rx:44,fill:'#ffc933',filter:'url(#gw)'},door); $('circle',{cx:46,cy:10,r:11,fill:'#a67c00'},door);
const lock=G(0,40,door); $('rect',{x:-30,y:-8,width:60,height:50,rx:12,fill:'#1b1f3b'},lock); $('path',{d:'M-18 -8 V-28 A18 18 0 0 1 18 -28 V-8',stroke:'#1b1f3b','stroke-width':10,fill:'none'},lock); A(lock,1.9,.7,{s:[0,1],o:[0,1]},'elastic');
A(door,0,.1,{x:[820,820]}); A(door,1.85,.5,{x:[820,832]},'out'); A(door,2.35,.5,{x:[832,820]},'elastic'); A(door,3.2,.4,{x:[820,830]},'out'); A(door,3.6,.6,{x:[830,820]},'elastic');
const man=G(540,820); $('circle',{r:26,fill:'#1b1f3b',stroke:'#14b8a6','stroke-width':9,filter:'url(#gw)'},man); A(man,0,.01,{x:[620,620]}); A(man,.0,.7,{x:[420,640],o:[0,1]},'out');
// 0.4 khong ai cho san: so 0 lon
const big=G(300,1200); $('rect',{x:-210,y:-170,width:420,height:340,rx:60,fill:'#fff',stroke:'#1b1f3b','stroke-width':5,filter:'url(#hs)'},big); const bt=$('text',{x:0,y:40,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':190,fill:'#1b1f3b'},big); bt.textContent='0'; const bl=$('text',{x:0,y:112,'text-anchor':'middle','font-family':'Montserrat','font-weight':800,'font-size':32,fill:'#ff6b5b','letter-spacing':4},big); bl.textContent='NGƯỜI CHỜ SẴN'; pop(big,.4,.6);
// 4.29 dieu lon khong cho: cac hinh khoi troi di
const sh=[];const mk=(x,y,t0,kind,col)=>{const g=G(x,y);if(kind=='c')$('circle',{r:70,fill:col},g);else if(kind=='t')tri(g,80,col);else $('circle',{r:55,fill:'none',stroke:col,'stroke-width':20},g);A(g,t0,.6,{s:[0,1],o:[0,1]},'back');A(g,t0+1.2,2.6,{x:[x,x+(kind=='c'?600:500)],y:[y,y-120-(kind=='t'?100:0)],o:[1,0],s:[1,.5]},'in');W(g,0,10,3,x);return g;};
mk(620,1230,4.29,'c','url(#cor)'); mk(800,1360,4.6,'t','#ffc933'); mk(540,1440,4.9,'r','#14b8a6');
for(let i=0;i<3;i++){const c=chip(640+i*130,1090+i*50,['+128%','2.4M','98%'][i],'#fff','#1b1f3b',30);A(c,4.4+i*.3,.5,{o:[0,1]},'out');A(c,6.4+i*.2,1.6,{x:[640+i*130,1200],o:[1,0]},'in');}
const ni=chip(540,1560,'KHÔNG CHỜ AI','#ff6b5b','#fff',36); A(ni,6.97,.6,{o:[0,1],y:[1620,1560]},'back');
cap('Không ai chờ sẵn',.5,1.8,56); cap('Không cánh cửa nào mở sẵn',1.9,4.2,46); cap('Điều lớn lao không đứng đợi',4.3,6.8,46); cap('Chưa từng đợi ai',7.0,10.4,56);
// duong bieu do roi phang
const pts=[[160,520],[300,520],[460,640],[620,860],[780,900],[900,900]]; const ch=lineChart(pts,.5,3.5,{col:'#ff6b5b'});
""")

S.append(r"""
bg(); blob(150,1580,140,'url(#tea)',0,9,0,1); glass(); stamp('06','SAU CÙNG');
const cam=G(0,0);
// 0.4 chang trai ngoi lai: cham roi xuong day
const man=G(540,500); $('circle',{r:30,fill:'#1b1f3b',stroke:'#14b8a6','stroke-width':10,filter:'url(#gw)'},man); A(man,.4,1.1,{y:[300,900],o:[0,1]},'elastic'); A(man,2.0,.3,{s:[1,.9]},'out');
// 2.13 mong da vo: qua cau lon vo thanh manh
const dr=G(540,600); $('circle',{r:170,fill:'url(#cor)'},dr); A(dr,0,.6,{s:[0,1],o:[0,1]},'elastic'); A(dr,2.13,.12,{o:[1,0]},'lin');
for(let i=0;i<14;i++){const a=i*(Math.PI*2/14)+.2,s=G(540,600);const w=60+(i%4)*14;$('polygon',{points:`0,0 ${w},${-w*.4} ${w*.5},${w}`,fill:i%2?'#ff6b5b':'#f0416c'},s);
 A(s,2.13,1.8,{x:[540,540+Math.cos(a)*(260+i*14)],y:[600,600+Math.sin(a)*220+420+i*20],r:[0,260*(i%2?1:-1)],o:[1,0]},'out');F(t=>{if(t<2.13)s.setAttribute('visibility','hidden');else s.setAttribute('visibility','visible');});}
const cr=chip(540,380,'MỘNG ĐÃ VỠ','#ff6b5b','#fff',38); A(cr,2.2,.6,{o:[0,1],y:[430,380]},'back'); A(cr,3.5,.4,{o:[1,0]},'in');
// 3.68 hai ban tay van con do
const hand=(cx,flip)=>{const g=G(cx,1180);const s=flip?-1:1;$('rect',{x:-44,y:-10,width:88,height:110,rx:34,fill:'#14b8a6'},g);for(let i=0;i<4;i++)$('rect',{x:-44+i*23,y:-70-(i==1||i==2?22:i==3?0:-6),width:19,height:90,rx:10,fill:'#14b8a6'},g);$('rect',{x:s*50-9,y:10,width:19,height:70,rx:10,fill:'#14b8a6',transform:`rotate(${-32*s} ${s*50} 40)`},g);return g;};
const h1=hand(400,false),h2=hand(680,true); A(h1,3.68,.9,{y:[1500,1180],o:[0,1]},'elastic'); A(h2,3.8,.9,{y:[1500,1180],o:[0,1]},'elastic'); W(h1,0,8,3); W(h2,0,8,3,1);
const gl=G(540,1180); $('circle',{r:260,fill:'#14b8a6',opacity:0},gl); F(t=>gl.firstChild.setAttribute('opacity',clamp((t-4.2)/2)*.2));
const n2=kpi(540,780,'#14b8a6','BÀN TAY','0'); pop(n2.g,4.6,.7); count(n2.v,4.7,.8,0,2); fillw(n2.bar,4.7,1.5,0,150);
const pts=[[300,980],[420,930],[540,890],[660,820],[780,740]]; const ch=lineChart(pts,6.0,3,{});
cap('Chàng trai ngồi lại',.6,2.0,54); cap('Mộng đã vỡ',2.1,3.5,58); cap('Còn đôi tay thì vẫn còn đó',3.7,12.0,50);
""")

DUR = [10.4, 10.4, 10.4, 10.4, 10.4, 12.0]
