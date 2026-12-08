"""Chang trai Phong Menly - TRO CHOI 8-BIT. Moi canh la mot man choi khac nhau, dong bo tung cau loi binh."""
LIBS = r"""
function houseG(x,y,t0){const g=G(x,y,GR);pxr(g,17,0,3,5,'#8a4a3a');for(let i=0;i<8;i++){const xw=Math.round(3+i*1.55);pxr(g,12-xw,i+1,2*xw,1,i%2?'#c92f35':'#e0383c');}
 pxr(g,1,9,22,11,'#f3e0b5');pxr(g,1,9,22,1,'#d8c08a');pxr(g,9,13,5,7,'#6b3f1f');pxr(g,12,16,1,1,'#ffd23f');pxr(g,16,12,4,4,'#bfe9ff');pxr(g,17.8,12,.4,4,'#6b8ca8');pxr(g,16,13.8,4,.4,'#6b8ca8');
 A(g,t0,.01,{o:[0,1]},'lin');return g;}
function castleG(x,y,t0){const g=G(x,y,GR);pxr(g,0,8,18,22,'#2a1f45');for(let i=0;i<4;i++)pxr(g,i*5,5,3,3,'#2a1f45');pxr(g,8,-6,.8,11,'#ddd');
 [[3,12],[12,12],[3,19],[12,19]].forEach(w=>pxr(g,w[0],w[1],3,4,'#ffd27a'));pxr(g,6.5,21,5,9,'#ffd27a');pxr(g,7.5,22,3,8,'#fff1b8');
 const fl=pxr(g,8.8,-6,5,3,'#e0383c');F(t=>{const u=clamp((t-t0-.5)/.6);fl.setAttribute('y',Math.round(2-8*u));});
 A(g,t0,.01,{o:[0,1]},'lin');burst(x+9,y+30,t0,['#c9b8e8','#8a7aa8','#fff'],12,14,30);return g;}
function doorG(x,y,w,h,t0){const g=G(x,y,GR);pxr(g,0,0,w,h,'#4a2f1f');pxr(g,1.2,1.2,w-2.4,h-2.4,'#7a4a2a');pxr(g,3,3,w/2-4,h/2-5,'#5c3820');pxr(g,w/2+1,3,w/2-4,h/2-5,'#5c3820');pxr(g,3,h/2,w/2-4,h/2-4,'#5c3820');pxr(g,w/2+1,h/2,w/2-4,h/2-4,'#5c3820');
 pxr(g,w/2-.3,1.2,.6,h-2.4,'#3a2414');A(g,t0,.01,{o:[0,1]},'lin');return g;}
function padlock(x,y,t0,c='#e0383c'){const g=G(x,y,GR);pxr(g,2,0,.9,4,'#c9ced6');pxr(g,5.1,0,.9,4,'#c9ced6');pxr(g,2,0,4,.9,'#c9ced6');pxr(g,0,4,8,6,c);pxr(g,3.4,6,1.2,2.6,'#1a1a1a');A(g,t0,.01,{o:[0,1]},'lin');return g;}
function seaWaves(seed){RS=seed;for(let i=0;i<44;i++){const x=Math.floor(rnd2()*88),y=14+Math.floor(rnd2()*118),r=pxr(GR,x,y,3,.8,'#ffffff',{opacity:.25});const ph=rnd2()*6;F(t=>{r.style.opacity=Math.sin(t*2+ph)>0?.28:.08;});}}
const GLOBE=["...ccccc...","..cccwccc..",".ccwwccccc.","cccwcccwccc","ccccccwwccc","cwwcccccccc","ccwwwccccwc",".cccccwwcc.","..ccccccc..","...ccccc..."];
/*KHONG CHU MO TA TRONG CANH: ptx/dbox/stamp vo hieu, ke chuyen bang hinh*/
var __nt=function(){return G(0,0,GR);};ptx=__nt;dbox=__nt;stamp=function(){};
const PARTN=["..pp....pp..","..pp....pp..",".pppp..pppp.","pppppppppppp",".pppp..pppp.","..pp....pp.."];
"""
S = []
IRIS_ = "iris(9.5,540,930);"

# ---------- 0: MAN 1-1 THANH HOA
S.append(LIBS + r"""
game(null,{hearts:[[0,3]],score:[[0,0]],coin:[[0,0]],lv:'1-1'}); stamp('01','QUÊ NHÀ'); """ + IRIS_ + r"""
stars(34,5,42);
for(let dy=-8;dy<=8;dy++){const w=Math.floor(Math.sqrt(64-dy*dy)*2);pxr(GR,68-w/2,84+dy,w,1,dy>3?'#ffb36b':'#ffe27a');}
mount(3,105,'#4a2a70',22); mount(9,117,'#2c1a4d',15); ground();
// 0.4 nhan vat
const h=hero([[.4,14,107,'stand'],[7.7,14,107,'walk'],[9.5,104,107,'walk']],{flash:[.4,1.1]});
ptx(20,101,'P1',3,'y',.6,.3,{anchor:'middle',blink:true,until:7.6}); const ar=ptx(20,105,'▼',3,'y',.6,.1,{anchor:'middle',until:7.6});
// 1.71 Thanh Hoa
ptx(47,30,'THANH HÓA',8,'y',1.71,.9,{anchor:'middle'}); ptx(47,37,'WORLD 1-1',3,'c',2.5,.5,{anchor:'middle'});
// 3.35 nha que
houseG(56,101,3.35); grow(86,2,26,'#3dba5a',3.7,.7,'#1f7a3a'); grow(90,2,19,'#3dba5a',3.9,.6,'#1f7a3a'); ptx(68,97,'NHÀ QUÊ',3.4,'w',3.6,.6,{anchor:'middle'});
// 4.57 kho do trong
[['VỐN',4,4.57],['CHỖ DỰA',33,5.12],['ĐƯỜNG TẮT',62,5.67]].forEach(s=>{const g=dbox(s[1],125,27,10.5,s[2],0);ptx(s[1]+13.5,128.6,s[0],2.4,'n',s[2]+.05,.35,{anchor:'middle'});ptx(s[1]+13.5,134.2,'0',5,'y',s[2]+.3,.1,{anchor:'middle'});});
// 6.43
dbox(10,46,74,16,6.43,7.6); ptx(47,56.4,'CHỈ CÒN MỘT ĐIỀU…',3.8,'w',6.5,.9,{anchor:'middle',until:7.6});
// 7.7
ptx(47,70,'KHÔNG ĐỨNG YÊN!',5.2,'y',7.8,.8,{anchor:'middle',blink:true});
cap('Thanh Hóa, một chàng trai',.7,3.3,50); cap('Nhà quê',3.4,4.5,56); cap('Hai bàn tay trắng',4.6,6.3,52); cap('Không chịu đứng yên',6.4,9.5,52);
""")

# ---------- 1: MAN 1-2 LEO NAC DI LAM
S.append(LIBS + r"""
game(['#0e1a3f','#16296b','#22408f','#3a62b4','#5a86cc','#8fb1dc','#c9d9ec','#f3dcc0','#f7c49a'],{hearts:[[0,3],[8.0,2],[8.7,1]],score:[[0,0],[1.9,100],[3.1,300],[4.5,600],[7.7,1000]],coin:[[0,0],[1.9,1],[3.1,2],[4.5,3]],lv:'1-2'}); stamp('02','NHỮNG NĂM ĐI LÀM'); """ + IRIS_ + r"""
stars(14,8,30); mount(5,105,'#2f4a8a',20,5); ground();
grass(6,106,20,.4); grass(32,92,20,2.2); grass(52,78,18,3.1); grass(70,64,24,5.7);
item(SP.bottle,16,92,1.35,1.9); item(SP.bowl,40,82,2.43,3.1); item(SP.cart,58,68,3.35,4.5);
hero([[.4,2,107,'walk'],[1.2,10,107,'stand',13],[1.8,16,92,'walk'],[2.0,19,92,'stand'],[2.5,25,92,'stand',12],[3.0,38,78,'walk'],[3.3,41,78,'stand'],[3.6,46,78,'stand',11],[4.1,56,64,'walk'],[4.5,60,64,'stand'],[5.5,64,64,'stand',10],[6.2,72,50,'walk'],[7.4,82,50,'walk'],[7.6,82,50,'hide']]);
// 5.35 ba nam
ptx(8,17,'THỜI GIAN',2.4,'c',5.2,.4); pxr(GR,8,19,78,3.2,'#14102a',{stroke:'#fff','stroke-width':.4}); const bar=pxr(GR,9,19.8,0,1.6,'#3ddc84'); F(t=>{bar.setAttribute('width',Math.round(76*clamp((t-5.35)/.95)/3)*3);});
ptx(86,17,'3 NĂM',2.8,'y',6.3,.4,{anchor:'end'});
// 6.38 cong ty
castleG(76,34,6.38); ptx(85,25,'CÔNG TY',2.8,'y',7.0,.4,{anchor:'middle'});
// 8.01 gia
floatTx(7,13,'-1','r',8.0,3.6); floatTx(16,13,'-1','r',8.7,3.6);
ptx(47,40,'MỖI BƯỚC · MỘT CÁI GIÁ',3.2,'r',8.0,1.3,{anchor:'middle',blink:true});
cap('Làm đủ nghề',.7,5.2,52); cap('Ba năm',5.3,6.3,56); cap('Mở công ty riêng',6.4,7.9,52); cap('Mỗi bước đều trả giá',8.0,9.5,50);
""")

# ---------- 2: BAN DO THE GIOI - AI
S.append(LIBS + r"""
game(['#0b1a4a','#10246b','#17338f','#1f45ae','#2a58c4','#3a6cd4','#4a80de','#5c92e6','#6ea3ec'],{hearts:[[0,3]],score:[[0,0],[5.2,500]],coin:[[0,0]],lv:'W-2'}); stamp('03','AI XUẤT HIỆN'); """ + IRIS_ + r"""
pxr(GR,0,GROUND,GW,GH-GROUND,'#6ea3ec'); seaWaves(11);
ptx(47,19,'WORLD MAP',4.4,'w',.3,.5,{anchor:'middle',until:4.9});
// 0.4 chip AI
const chp=G(40,24,GR); const gl=pxr(chp,-3,-3,20,20,'#5fd3ff',{opacity:.3}); for(let i=0;i<5;i++){[pxr(chp,-2,1.5+i*3,2,1,'#c9ced6'),pxr(chp,14,1.5+i*3,2,1,'#c9ced6'),pxr(chp,1.5+i*3,-2,1,2,'#c9ced6'),pxr(chp,1.5+i*3,14,1,2,'#c9ced6')];}
pxr(chp,0,0,14,14,'#1d2a4a',{stroke:'#5fd3ff','stroke-width':.7}); const aiT=$('text',{x:7,y:10,'text-anchor':'middle','font-family':'DejaVu Sans Mono','font-weight':700,'font-size':6.4,fill:P.y},chp);aiT.textContent='AI'; A(chp,.4,.01,{o:[0,1]},'lin');
F(t=>{gl.style.opacity=.15+.25*(Math.floor(t*5)%2);}); burst(47,31,.4,['#5fd3ff','#fff','#ffd23f'],16,20,10);
ptx(47,50,'NEW WORLD!',5,'y',.9,.6,{anchor:'middle',blink:true,until:1.8});
// 1.85 dao nho
const isl=[[14,100,10],[10,102,18],[8,104,22],[8,106,22],[10,108,18],[14,110,10]]; isl.forEach((r,i)=>{const g=G(0,0,GR);pxr(g,r[0],r[1],r[2],2,'#e3c98a');pxr(g,r[0]+1,r[1],r[2]-2,2,'#3dba5a');A(g,1.85+i*.06,.01,{o:[0,1]},'lin');});
houseG(13,95,2.2).setAttribute('transform','translate(13 95) scale(.5)'); 
ptx(19,118,'THẾ GIỚI CỦA ANH',2.2,'w',2.2,.7,{anchor:'middle'}); 
// luc dia lon
RS=21; const cont=[]; for(let r=0;r<36;r++){const y=28+r*2,x0=34+Math.round(8*Math.sin(r*.33)+rnd2()*3);const sand=pxr(GR,x0,y,94-x0,2,'#e3c98a'),gr=pxr(GR,x0+2,y,94-x0-2,2,r%7==3?'#2f9f2a':'#3dba5a');cont.push([sand,gr]);}
F(t=>{cont.forEach((c,r)=>{const s=t>=2.0+r*.045;c[0].style.display=s?'':'none';c[1].style.display=s?'':'none';});});
GR.appendChild(chp); A(chp,1.9,.9,{x:[40,64],y:[24,36]},'inout');
ptx(64,96,'THẾ GIỚI MỚI  ×4',2.8,'y',3.0,.8,{anchor:'middle'});
// 4.95 ngoai kia
ptx(47,19,'NGOÀI KIA…',4.4,'y',5.0,.9,{anchor:'middle'});
[[44,52],[70,58],[52,74],[76,78],[60,64]].forEach((p,i)=>{const t=5.0+i*.55;const s=spr(SP.star,{},p[0],p[1],GR);A(s,t,.01,{o:[0,1]},'lin');burst(p[0]+4,p[1]+4,t,['#ffd23f','#fff'],10,14,20);});
// 7.66 phai ra do
const mk=spr(SP.hero[0].slice(0,7),{},0,0,GR); mk.style.display='none';
const path=[[19,98],[26,92],[34,86],[44,82],[54,78]];
path.forEach((p,i)=>{for(let k=0;k<4;k++){const q=path[Math.min(i+1,path.length-1)];const x=lerp(p[0],q[0],k/4),y=lerp(p[1],q[1],k/4);const d=pxr(GR,Math.round(x),Math.round(y),1.4,1.4,'#fff');const tt=7.7+(i*4+k)*.05;F(t=>{d.style.display=t>=tt?'':'none';});}});
F(t=>{const u=clamp((t-7.7)/1.0);if(t<7.7){mk.style.display='none';return;}mk.style.display='';const f=u*(path.length-1),i=Math.min(path.length-2,Math.floor(f)),w=f-i;mk._b.x=Math.round(lerp(path[i][0],path[i+1][0],w))-4;mk._b.y=Math.round(lerp(path[i][1],path[i+1][1],w))-8;});
ptx(47,132,'PHẢI RA ĐÓ!',5,'y',7.8,.8,{anchor:'middle',blink:true});
cap('Rồi anh thấy AI',.5,1.8,56); cap('Một thế giới rộng hơn',1.9,3.9,50); cap('Ngoài kia, người ta làm điều lớn',4.1,7.5,44); cap('Anh phải ra đó',7.7,9.0,54);
""")

# ---------- 3: MENU NANG CAP - HOC TUNG CHUT
S.append(LIBS + r"""
game(['#06161c','#08202a','#0b2a36','#0e3340','#103c4b','#124555','#144e60','#165769','#185f72'],{hearts:[[0,3]],score:[[0,0],[2.9,300],[4.1,600],[5.3,900]],coin:[[0,0]],lv:'UP'}); stamp('04','HỌC & KẾT NỐI'); """ + IRIS_ + r"""
pxr(GR,0,GROUND,GW,GH-GROUND,'#1a3a44'); for(let i=0;i<GW;i+=8)pxr(GR,i,GROUND,.6,GH-GROUND,'#0e2a33');pxr(GR,0,GROUND,GW,.8,'#5fd3ff',{opacity:.5});
for(let i=0;i<GW;i+=6)pxr(GR,i,11,.3,110,'#5fd3ff',{opacity:.05}); for(let j=11;j<121;j+=6)pxr(GR,0,j,GW,.3,'#5fd3ff',{opacity:.05});
ptx(47,25,'LEVEL UP!',7,'y',.4,.7,{anchor:'middle',blink:true});
// 0.4 thanh XP tung chut
ptx(8,31.5,'XP',2.6,'g',.5,.2); pxr(GR,14,28.5,72,4.4,'#14102a',{stroke:'#fff','stroke-width':.4});
for(let i=0;i<24;i++){const s=pxr(GR,15+i*3,29.3,2.4,2.8,'#3ddc84');const tt=.5+i*.06;F(t=>{s.style.display=t>=tt?'':'none';});}
// ky nang
const ROW=[['CÔNG CỤ',38,1.98,'gear'],['THỊ TRƯỜNG',57,3.1,'globe'],['ĐỐI TÁC',76,4.28,'link']];
ROW.forEach((r,ri)=>{const t=r[2],y=r[1];dbox(6,y,82,17,t,0);const ic=r[3]=='gear'?SP.gear:r[3]=='globe'?GLOBE:PARTN;const s=spr(ic,{},12,y+3,GR);A(s,t,.01,{o:[0,1]},'lin');
 ptx(30,y+6.5,r[0],3.4,'w',t+.1,.5);ptx(84,y+6.5,'LV',2.4,'y',t+.3,.2,{anchor:'end'});
 for(let i=0;i<10;i++){const q=pxr(GR,30+i*5.4,y+10,4.4,4,'#14102a',{stroke:'#5fd3ff','stroke-width':.3});const f=pxr(GR,30+i*5.4,y+9,4.4,4,'#ffd23f');const tt=t+.5+i*.09;F(t2=>{f.style.display=t2>=tt?'':'none';q.style.opacity=t2>=t?1:0;f.style.opacity=t2>=t?1:0;});}
 burst(20,y+9,t+1.4,['#ffd23f','#fff'],8,12,20);});
// 5.48 cua se mo
doorG(70,97,16,24,5.48); ptx(78,94,'CỬA',2.4,'n',5.6,.3,{anchor:'middle'});
hero([[.4,-14,107,'hide'],[5.48,6,107,'walk'],[8.3,46,107,'walk'],[9.5,46,107,'stand']]);
const dtx=$('text',{x:47,y:98.5,'text-anchor':'middle','font-family':'DejaVu Sans Mono','font-weight':700,'font-size':2.8,fill:P.c},GR);F(t=>{if(t<5.8){dtx.style.display='none';return;}dtx.style.display='';const u=clamp((t-6.2)/2.1);dtx.textContent='';});
ptx(47,105,'ĐỦ GẦN → CỬA SẼ MỞ',3.2,'g',5.6,2.2,{anchor:'middle',blink:true});
const beam=pxr(GR,70,97,16,24,'#bff0ff',{opacity:0});F(t=>{beam.style.opacity=t<8.4?0:.18+.18*(Math.floor(t*6)%2);});
cap('Anh học từng chút',.5,1.9,54); cap('Từng công cụ, từng thị trường',2.0,4.2,42); cap('Từng đối tác',4.3,5.4,54); cap('Đến đủ gần, cánh cửa sẽ mở',5.5,9.5,46);
""")

# ---------- 4: CUA KHOA - KHONG AI CHO - TEN LUA
S.append(LIBS + r"""
game(['#1b1233','#2a1a4d','#3d2466','#552f7d','#6e3a8c','#88469a','#a355a4','#bc6aaf','#d283ba'],{hearts:[[0,3],[2.4,2]],score:[[0,0]],coin:[[0,0]],lv:'1-4'}); stamp('05','CÁNH CỬA ĐÓNG'); """ + IRIS_ + r"""
stars(24,13,40); mount(7,108,'#3a2058',20,5); ground();
doorG(34,52,28,69,1.0); padlock(44,79,1.85); const dn=ptx(48,45,'ACCESS DENIED',3.4,'r',2.0,.9,{anchor:'middle',blink:true});
hero([[.4,4,107,'walk'],[1.7,24,107,'walk'],[1.9,24,107,'stand'],[2.2,12,107,'stand',5],[2.6,10,107,'stand'],[7.0,10,107,'stand']],{flash:[2.2,3.0]});
floatTx(18,100,'!','y',1.9,5); floatTx(8,12,'-1','r',2.4,3.6);
// 1.85 den noi khong bang cua mo
dbox(8,22,78,12,2.4,4.1); ptx(47,30,'ĐẾN NƠI  ≠  CỬA MỞ',3.8,'y',2.5,1.3,{anchor:'middle',until:4.1});
// 0.4 khong ai cho
pxr(GR,66,111,14,1.6,'#7a4a2a'); pxr(GR,67,112.6,1.6,8.4,'#4a2f1f'); pxr(GR,77,112.6,1.6,8.4,'#4a2f1f'); ptx(73,106,'...',4,'n',.8,.6,{anchor:'middle',blink:true}); ptx(73,99,'KHÔNG AI',2.4,'n',.9,.5,{anchor:'middle'});
// 4.29 ten lua - dieu lon lao
const rk=spr(SP.rocket,{},82,106,GR); rk.style.display='none';
F(t=>{if(t<4.4){rk.style.display='none';return;}rk.style.display='';const u=clamp((t-6.0)/1.7);rk._b.y=Math.round(107-EA.in(u)*130);});
ptx(86,128,'ĐIỀU LỚN',2.4,'w',4.5,.5,{anchor:'end'}); ptx(86,131.4,'LAO',2.4,'w',4.8,.3,{anchor:'end'});
for(let k=0;k<7;k++){const f=pxr(GR,84+(k%2)*2,0,1.6,1.6,'#ffd23f');F(t=>{const u=clamp((t-6.0)/1.7);const base=107-EA.in(u)*130+11+k*3;f.style.display=(t>6.0&&t<7.9&&base<125)?'':'none';f.setAttribute('y',Math.round(base));f.setAttribute('x',84+((k+Math.floor(t*8))%2)*2);});}
// 6.97
dbox(8,22,78,12,7.0,0); ptx(47,30,'KHÔNG CHỜ AI',4.4,'y',7.0,.9,{anchor:'middle',blink:true});
cap('Không ai chờ sẵn',.5,1.8,56); cap('Không cánh cửa nào mở sẵn',1.9,4.2,46); cap('Điều lớn lao không đứng đợi',4.3,6.8,46); cap('Chưa từng đợi ai',7.0,9.0,56);
""")

# ---------- 5: GAME OVER - CONTINUE
S.append(LIBS + r"""
game(['#0a0614','#0c0818','#100a1e','#140c24','#18102b','#1c1232','#201638','#241a3f','#281e46'],{hearts:[[0,0],[10.0,1],[10.3,2],[10.6,3]],score:[[0,0]],coin:[[0,0]],lv:'1-6'}); stamp('06','SAU CÙNG'); iris(99,540,930);
stars(30,17,45); pxr(GR,0,GROUND,GW,GH-GROUND,'#2b1f3d'); pxr(GR,0,GROUND,GW,1,'#5a4670'); for(let i=0;i<GW;i+=6)pxr(GR,i,GROUND+4,2,2,'#3a2b52');
// 0.4 ngoi xuong
hero([[.4,36,108,'sit'],[9.6,36,108,'sit'],[9.9,36,108,'stand',14],[10.6,36,107,'stand']],{flash:[.4,.9]});
ptx(47,24,'GAME OVER',9,'r',1.0,.9,{anchor:'middle',blink:true,until:4.6});
// 2.13 mong vo
const cr=G(40,58,GR); const crs=[[4,0,4,2],[3,2,6,2],[2,4,8,2],[1,6,10,2],[2,8,8,2],[3,10,6,2],[4,12,4,2]]; crs.forEach(c=>{pxr(cr,c[0],c[1],c[2],c[3],'#7fe7ff');pxr(cr,c[0]+1,c[1],1,c[3],'#e8fbff');});
F(t=>{cr.style.display=(t>=1.2&&t<2.15)?'':'none';cr._b.y=58+Math.round(Math.sin(t*4));});
ptx(46,52,'GIẤC MƠ',3,'c',1.3,.5,{anchor:'middle',until:2.15});
burst(46,64,2.15,['#7fe7ff','#e8fbff','#5fd3ff','#ffffff'],30,26,70); burst(46,64,2.3,['#7fe7ff','#e8fbff'],16,18,70);
ptx(47,86,'ĐÃ VỠ',4.6,'r',2.7,.5,{anchor:'middle',until:4.6});
// 3.68 hai ban tay
[[22,92,3.68],[62,92,3.9]].forEach((p,i)=>{const hd=spr(SP.hand,{},p[0],p[1],GR,i==1);A(hd,p[2],.01,{o:[0,1]},'lin');burst(p[0]+5,p[1]+5,p[2],['#ffd23f','#fff'],10,12,20);});
ptx(47,112,'2 / 2  ĐÔI TAY VẪN CÒN',3.2,'g',4.2,1.0,{anchor:'middle',blink:true});
// continue
const cn=ptx(47,52,'CONTINUE?',5.4,'y',4.7,.6,{anchor:'middle',until:9.7});
const cd=$('text',{x:47,y:70,'text-anchor':'middle','font-family':'DejaVu Sans Mono','font-weight':700,'font-size':11,fill:P.w},GR);
F(t=>{if(t<5.2||t>9.7){cd.style.display='none';return;}cd.style.display='';cd.textContent=String(Math.max(0,9-Math.floor((t-5.2)*2)));});
ptx(47,132,'PRESS START',5,'g',9.7,.5,{anchor:'middle',blink:true});
cap('Chàng trai ngồi lại',.6,2.0,54); cap('Mộng đã vỡ',2.1,3.5,58); cap('Còn đôi tay thì vẫn còn đó',3.7,12.0,50);
""")
DUR = [10.4, 10.4, 10.4, 10.4, 10.4, 12.0]
