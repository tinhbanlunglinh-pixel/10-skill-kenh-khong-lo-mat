"""Chang trai Phong Menly - HINH VE KY THUAT (blueprint). Moi canh la mot to ban ve bo cuc khac nhau, dong bo tung cau loi binh."""
S = []
SW_ = "sweep(9.5,.8);"

# ---------- 0: BAN VE CON NGUOI - QUE NHA
S.append(r"""
sheet(); stamp('01','QUÊ NHÀ');
st(pl([[130,1400],[950,1400]]),'w',4,.1,.6,{cur:false}); hatch([[130,1400],[950,1400],[950,1424],[130,1424]],14,.2,.6);
cen(260,930,260,1450,.3,.9);
obj(part.fig(260,1400,1.25),.4,1.25);
dim([210,1400],[210,980],-70,{val:170,unit:' cm'},1.0,.8);
// 1.71 Thanh Hoa
obj([{d:ci(760,500,64),c:'dim',w:2.6},{d:ci(760,500,34),c:'dim',w:2.6},{d:pl([[670,500],[850,500]]),c:'w',w:3},{d:pl([[760,410],[760,590]]),c:'w',w:3}],1.71,.9);
tx(150,478,'THANH HÓA',64,'w',1.71,.9,{wt:800,ls:3}); tx(150,528,'19°48′ B  ·  105°46′ Đ',27,'dim',2.4,.7,{ls:2});
st(pl([[560,470],[640,486]]),'dim',2.2,2.5,.3,{cur:false});
// 3.35 nha que
obj(part.house(800,1400,1.1),3.35,1.0); cen(800,1100,800,1450,3.6,.6); tx(800,1462,'NHÀ QUÊ',32,'w',4.0,.5,{anchor:'middle',wt:700,ls:3});
// 4.57 thong so khoi dau
tx(130,618,'THÔNG SỐ KHỞI ĐẦU',24,'dim',4.45,.5,{ls:3});
st(pl([[130,636],[860,636]]),'dim',2.4,4.5,.5,{cur:false}); st(pl([[560,636],[560,846]]),'dim',2.4,4.55,.5,{cur:false});
[['VỐN',4.57],['CHỖ DỰA',5.12],['ĐƯỜNG TẮT',5.67]].forEach((r,i)=>{const y=636+(i+1)*70;st(pl([[130,y],[860,y]]),'dim',2.4,r[1],.35,{cur:false});tx(150,y-22,r[0],32,'w',r[1]+.05,.4,{wt:700,ls:2});tx(600,y-18,'0 đ',44,'yel',r[1]+.2,.3,{wt:800});});
// 6.43 + 7.7
tx(130,1466,'CHỈ CÒN MỘT ĐIỀU…',32,'w',6.43,1.0,{wt:600,ls:2});
arrow([[410,1250],[620,1250]],'yel',7,7.7,.7); tx(515,1218,'v ≠ 0',42,'yel',8.0,.4,{anchor:'middle',wt:800});
[[1170],[1215],[1285]].forEach((r,i)=>st(pl([[330+i*10,r[0]+85],[390+i*10,r[0]+85]]),'hid',3,7.9+i*.1,.25,{cur:false}));
tx(560,1170,'KHÔNG ĐỨNG YÊN',32,'yel',8.2,.9,{anchor:'middle',wt:800,ls:2});
tblock('01','CON NGƯỜI','1 : 1',.6);
""" + SW_ + r"""
cap('Thanh Hóa, một chàng trai',.7,3.3,50); cap('Nhà quê',3.4,4.5,56); cap('Hai bàn tay trắng',4.6,6.3,52); cap('Không chịu đứng yên',6.4,9.5,52);
""")

# ---------- 1: DONG THOI GIAN LAO DONG
S.append(r"""
sheet(); stamp('02','NHỮNG NĂM ĐI LÀM');
// truc thoi gian
st(pl([[130,1100],[950,1100]]),'w',4,.4,.9,{cur:false}); for(let i=0;i<=12;i++)st(pl([[130+i*68.3,1100],[130+i*68.3,1100+(i%4?10:20)]]),'w',2.4,.5+i*.05,.2,{cur:false});
// 1.35 my pham  2.43 nha hang  3.35 thuong mai dien tu
obj(part.bottle(210,1100,.95),1.35,.9); cen(210,760,210,1140,1.5,.5); tx(210,1160,'MỸ PHẨM',26,'w',1.9,.4,{anchor:'middle',wt:700,ls:2});
obj(part.bowl(430,1100,.9),2.43,.65); cen(430,820,430,1140,2.55,.5); tx(430,1160,'NHÀ HÀNG',26,'w',2.8,.4,{anchor:'middle',wt:700,ls:2});
obj(part.cart(640,1100,.95),3.35,.9); cen(640,880,640,1140,3.5,.5); tx(640,1160,'THƯƠNG MẠI',24,'w',4.0,.4,{anchor:'middle',wt:700,ls:2}); tx(640,1190,'ĐIỆN TỬ',24,'w',4.3,.4,{anchor:'middle',wt:700,ls:2});
// 5.35 ba nam
dim([130,1100],[735,1100],150,{val:3,unit:' NĂM'},5.35,.9,{size:34,col:'yel'});
// 6.38 cong ty
obj(part.building(865,1100,.85),6.38,1.2); tx(865,1160,'CÔNG TY',26,'yel',7.2,.4,{anchor:'middle',wt:800,ls:2});
// 8.01 moi buoc mot cai gia: bac thang
tx(130,372,'MỖI BƯỚC · MỘT CÁI GIÁ',30,'w',7.9,.9,{wt:700,ls:3});
const stp=[[130,760],[330,760],[330,700],[530,700],[530,640],[730,640],[730,580],[930,580]];
st(pl(stp),'w',4,8.0,.9,{cur:false});
[[230,760],[430,700],[630,640],[830,580]].forEach((c,i)=>{const t=8.3+i*.25;obj([{d:ci(c[0],c[1]-36,22),c:'yel',w:3.4},{d:ci(c[0],c[1]-36,11),c:'yel',w:2.4}],t,.3,{cur:false});tx(c[0],c[1]-74,'GIÁ',20,'yel',t+.15,.2,{anchor:'middle',wt:700,ls:2});});
tblock('02','LAO ĐỘNG','1 : 2',.6);
""" + SW_ + r"""
cap('Làm đủ nghề',.7,5.2,52); cap('Ba năm',5.3,6.3,56); cap('Mở công ty riêng',6.4,7.9,52); cap('Mỗi bước đều trả giá',8.0,9.5,50);
""")

# ---------- 2: SO DO MACH - THE GIOI AI
S.append(r"""
sheet(); stamp('03','AI XUẤT HIỆN');
obj(part.chip(540,580,1.0),.4,1.1); tx(540,610,'AI',84,'yel',1.0,.5,{anchor:'middle',wt:800});
[[-84,-1,0],[0,-1,1],[84,-1,0],[-42,1,0],[42,1,1]].forEach((k,i)=>{const y=580+k[0],dx=k[1];const a=[[540+dx*176,y],[540+dx*236,y],[540+dx*276,y+(i%2?44:-44)],[540+dx*380,y+(i%2?44:-44)]];st(pl(a),'dim',2.4,1.0+i*.1,.5,{cur:false});obj([{d:ci(a[3][0],a[3][1],8),c:'dim',w:2.4}],1.5+i*.1,.2,{cur:false});});
// 1.85 the gioi rong hon
obj([{d:ci(210,1260,72),c:'w',w:4}],1.85,.6); tx(210,1370,'THẾ GIỚI',22,'w',2.2,.3,{anchor:'middle',wt:700,ls:2}); tx(210,1398,'CỦA ANH',22,'w',2.35,.3,{anchor:'middle',wt:700,ls:2});
obj(part.globe(680,1090,270),2.3,1.5); cen(680,790,680,1450,2.5,.7);
dim([410,1090],[950,1090],360,'ĐƯỜNG KÍNH ×4',3.0,.8,{size:28});
// 4.07 anh nghi
[[262,1180,6],[290,1130,10],[322,1070,15]].forEach((b,i)=>obj([{d:ci(b[0],b[1],b[2]),c:'dim',w:2.4}],4.07+i*.18,.2,{cur:false}));
// 4.95 ngoai kia nguoi ta lam dieu lon
[[560,960],[760,1010],[630,1180],[820,1200]].forEach((p,i)=>obj(part.star(p[0],p[1],26),5.0+i*.55,.35,{cur:false}));
tx(540,376,'NGOÀI KIA…',34,'w',5.0,1.0,{anchor:'middle',wt:800,ls:4});
// 7.66 phai ra do
arrow([[282,1210],[360,1130],[440,1090]],'cen',7,7.66,.8);
tx(130,960,'PHẢI RA ĐÓ',34,'cen',7.8,.7,{wt:800,ls:3});
tblock('03','THẾ GIỚI MỚI','1 : 4',.6);
""" + SW_ + r"""
cap('Rồi anh thấy AI',.5,1.8,56); cap('Một thế giới rộng hơn',1.9,3.9,50); cap('Ngoài kia, người ta làm điều lớn',4.1,7.5,44); cap('Anh phải ra đó',7.7,9.0,54);
""")

# ---------- 3: BAN VE LAP RAP - HOC TUNG CHUT
S.append(r"""
sheet(); stamp('04','HỌC & KẾT NỐI');
for(let i=0;i<10;i++)obj([{d:rc(150+i*50,368,32,32),c:'grn',w:3,fc:'#5be3a8',fo:.55}],.4+i*.13,.15,{cur:false});
tx(670,396,'TỪNG CHÚT',24,'grn',.5,.7,{ls:3,wt:700});
// gears (1.98 cong cu / 3.1 thi truong / 4.28 doi tac)
const gs=[[240,640,92,14,1.98,'1','CÔNG CỤ'],[390,640,66,10,3.1,'2','THỊ TRƯỜNG'],[522,640,82,12,4.28,'3','ĐỐI TÁC']];
gs.forEach((g,i)=>{const gg=G(g[0],g[1],DR);obj(part.gear(0,0,g[2],g[3]),g[4],.8,{parent:gg,cur:false});A(gg,g[4],12,{r:[0,(i%2?-1:1)*70*92/g[2]]},'lin');
 const by=g[1]-g[2]-62;obj([{d:ci(g[0],by,22),c:'yel',w:3},{d:pl([[g[0],by+22],[g[0],g[1]-g[2]-6]]),c:'yel',w:2.4}],g[4]+.4,.4,{cur:false});tx(g[0],by+10,g[5],28,'yel',g[4]+.7,.2,{anchor:'middle',wt:800});});
st(pl([[640,500],[960,500],[960,740],[640,740],[640,500]]),'dim',2.4,2.0,.8,{cur:false});[560,620,680].forEach(y=>st(pl([[640,y],[960,y]]),'dim',2.4,2.0,.6,{cur:false}));
tx(654,540,'CHI TIẾT',20,'dim',2.2,.4,{ls:3});
gs.forEach((g,i)=>{const y=[602,662,722][i];tx(654,y-4,g[5]+'  '+g[6],24,'w',g[4]+.5,.5,{wt:700});});
// 5.48 cua se mo
cen(700,1000,700,1480,5.4,.7);
obj(part.door(700,1440,1.05),5.48,1.3);
const fg=G(0,0,DR);obj(part.fig(400,1440,.8),5.5,1.0,{parent:fg,cur:false});A(fg,6.2,2.2,{x:[-170,0]},'inout');
dim([461,1440],[612,1440],30,{val:20,from:150,unit:' cm',t0:6.2,d:2.2},8.4,.6,{size:24,col:'yel'});
obj([{d:pl(T([[-66,-260],[30,-236],[30,-30],[-66,0]],700,1440,1.05),1),c:'grn',dash:10,w:2.6}],8.3,.9,{cur:false});
[[44,-210,80,-224],[44,-130,90,-130],[44,-50,80,-40]].forEach((r,i)=>st(pl(T([[r[0],r[1]],[r[2],r[3]]],700,1440,1.05)),'grn',2.4,8.8+i*.12,.25,{cur:false,dash:6}));
tx(540,1010,'ĐỦ GẦN  →  CỬA SẼ MỞ',32,'w',5.6,2.6,{anchor:'middle',wt:800,ls:2});
tblock('04','LẮP RÁP','1 : 5',.6);
""" + SW_ + r"""
cap('Anh học từng chút',.5,1.9,54); cap('Từng công cụ, từng thị trường',2.0,4.2,42); cap('Từng đối tác',4.3,5.4,54); cap('Đến đủ gần, cánh cửa sẽ mở',5.5,9.5,46);
""")

# ---------- 4: CANH CUA DONG - NET KHUAT - TEN LUA RA DI
S.append(r"""
sheet(); stamp('05','CÁNH CỬA ĐÓNG');
// dong ho cho doi
obj([{d:ci(540,620,130),w:4},{d:ci(540,620,8),w:3}],.4,.8);
for(let i=0;i<12;i++){const a=i*Math.PI/6;st(pl([[540+Math.sin(a)*112,620-Math.cos(a)*112],[540+Math.sin(a)*124,620-Math.cos(a)*124]]),'w',3,.8+i*.04,.15,{cur:false});}
const hd=G(540,620,DR);$('path',{d:pl([[0,0],[0,-92]]),stroke:COL.cen,'stroke-width':5,'stroke-linecap':'round'},hd);A(hd,.9,9,{r:[0,300]},'lin');
const hd2=G(540,620,DR);$('path',{d:pl([[0,0],[56,0]]),stroke:COL.w,'stroke-width':6,'stroke-linecap':'round'},hd2);A(hd2,.9,9,{r:[0,40]},'lin');
tx(540,812,'CHỜ ĐỢI',30,'w',1.0,.5,{anchor:'middle',wt:700,ls:3});
st(pl([[390,470],[690,770]]),'red',8,1.35,.3,{cur:false}); st(pl([[690,470],[390,770]]),'red',8,1.6,.3,{cur:false});
// 1.85 canh cua
obj(part.door(300,1400,1.2),1.85,1.1); obj(part.lock(342,1262,1.3),2.8,.5,{cur:false});
cloud(170,1040,262,392,3.1,1.0); tx(300,1012,'KHÔNG TỰ MỞ',32,'red',3.4,.6,{anchor:'middle',wt:800,ls:2});
st(pl([[130,1400],[480,1400]]),'w',4,1.7,.4,{cur:false}); hatch([[130,1400],[480,1400],[480,1424],[130,1424]],14,1.8,.4);
tx(540,905,'ĐẾN NƠI  ≠  CỬA MỞ',34,'yel',2.3,1.5,{anchor:'middle',wt:800,ls:2});
// 4.29 dieu lon lao
const rg=G(0,0,DR);obj(part.rocket(780,1370,.9),4.29,1.1,{parent:rg,cur:false});
tx(780,1450,'ĐIỀU LỚN LAO',26,'w',4.9,.6,{anchor:'middle',wt:700,ls:2});
[[-30],[0],[30]].forEach((r,i)=>st(pl([[780+r[0],1420],[780+r[0],1500]]),'hid',3,6.9,.2,{parent:rg,cur:false,dash:8}));
A(rg,6.97,2.3,{x:[0,150],y:[0,-1000]},'in');
st(pl([[780,1000],[930,560]]),'cen',2.6,7.0,1.6,{cur:false,dash:12});
tx(130,1470,'KHÔNG CHỜ AI',36,'yel',7.0,1.0,{wt:800,ls:3});
tblock('05','CÁNH CỬA','1 : 1',.6);
""" + SW_ + r"""
cap('Không ai chờ sẵn',.5,1.8,56); cap('Không cánh cửa nào mở sẵn',1.9,4.2,46); cap('Điều lớn lao không đứng đợi',4.3,6.8,46); cap('Chưa từng đợi ai',7.0,9.0,56);
""")

# ---------- 5: GIAC MO VO - CHI TIET HAI BAN TAY
S.append(r"""
sheet(); stamp('06','SAU CÙNG');
st(pl([[130,1400],[520,1400]]),'w',4,.1,.5,{cur:false}); hatch([[130,1400],[520,1400],[520,1424],[130,1424]],14,.2,.5);
obj(part.seat(300,1400,1.2),.4,1.5);
// giac mo (kim cuong) 1.0 - vo 2.13
tx(330,520,'GIẤC MƠ',28,'dim',1.0,.5,{anchor:'middle',wt:700,ls:3});
const pc=[[[0,-100],[80,-30],[6,-14]],[[80,-30],[0,100],[6,-14]],[[0,100],[-80,-30],[0,-100],[6,-14]]];
const pg=pc.map(p=>{const g=G(330,700,DR);obj([{d:pl(p,1),c:'w',w:4,fc:'#5be3a8',fo:.14}],1.2,.6,{parent:g,cur:false});return g;});
st(pl([[-80,-30],[-30,-10],[6,-14],[30,40],[0,100]].map(q=>[330+q[0],700+q[1]])),'red',3,2.13,.4,{cur:false});
A(pg[0],2.55,1.0,{x:[330,376],y:[700,670],r:[0,18]},'out'); A(pg[1],2.55,1.1,{x:[330,370],y:[700,820],r:[0,34]},'in'); A(pg[2],2.55,1.2,{x:[330,280],y:[700,790],r:[0,-22]},'in');
tx(330,860,'ĐÃ VỠ',34,'red',2.7,.5,{anchor:'middle',wt:800,ls:3});
// 3.68 chi tiet A - hai ban tay
obj([{d:ci(745,1010,205),c:'dim',w:2.6,dash:16}],3.68,.8,{cur:false});
st(pl([[420,1170],[570,1130]]),'dim',2.2,3.7,.4,{cur:false,dash:8});
tx(745,770,'CHI TIẾT A  (2 : 1)',26,'dim',3.9,.7,{anchor:'middle',wt:700,ls:2});
obj(part.hand(660,1130,1.0,-1),4.0,.9,{cur:false}); obj(part.hand(832,1130,1.0,1),4.4,.9,{cur:false});
cen(745,810,745,1230,4.4,.6);
dim([618,1160],[874,1160],45,'2 / 2  CÒN NGUYÊN',5.0,.9,{size:24,col:'grn'});
// 6.8 bat dau lai
arrow([[900,800],[925,640],[940,480]],'yel',7,6.8,1.0);
tx(945,440,'BẮT ĐẦU LẠI',34,'yel',7.3,.8,{anchor:'end',wt:800,ls:3});
tblock('06','HAI BÀN TAY','1 : 1',.6);
cap('Chàng trai ngồi lại',.6,2.0,54); cap('Mộng đã vỡ',2.1,3.5,58); cap('Còn đôi tay thì vẫn còn đó',3.7,12.0,50);
""")
DUR = [10.4, 10.4, 10.4, 10.4, 10.4, 12.0]

# NOTXT: ke chuyen bang hinh, vo hieu chu mo ta trong canh
_NT = "tx=function(){return G(0,0,DR);};lead=function(){};tblock=function(){};{const _d=dim;dim=function(a,b,off,txt,t0,d,o){return _d(a,b,off,' ',t0,d,o);};}"
S = [_NT + x for x in S]
