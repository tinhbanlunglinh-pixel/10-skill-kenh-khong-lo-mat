"""Chang trai Phong Menly - BANG TRANG v3: hinh ve chi tiet (thu vien icon), mot but, ve nhanh. Cuoi canh bang chui xoa sach."""
import os
ICONS = open(os.path.join(os.path.dirname(__file__), "wb_icons.js"), encoding="utf-8").read()
S = []
ER = "eraseRect(60,240,960,1400,%s,.85);"

# ---------- 0: PHAC HOA QUE NHA
S.append(r"""
board(); stamp('01','QUÊ NHÀ');
ink(L2(130,1250,950,1250),'green',9,.1,.7);
icon('sun',820,430,1.0,.2,.7); icon('cloud',470,380,.8,.5,.4); icon('bird',330,330,1,.8,.25); icon('bird',400,290,.8,.9,.25);
const boy=person(480,1250,.95,.4,1.0,{pose:'walk',hat:true});
// 1.71 Thanh Hoa + nha
write(150,560,'Thanh Hóa',92,'blue',1.71,.9,-3);
icon('house',265,1250,.95,2.2,1.0);
ink([[250,650],[262,790],[265,980]],'red',8,2.9,.5,{dash:16,gap:14}); ink([[232,950],[265,990],[298,950]],'red',8,3.3,.2,{pen:false});
// 3.35 nha que + tre
write(150,1345,'nhà quê',60,'green',3.35,.8,-2);
bamboo(905,1250,330,3.4,.7); bamboo(960,1250,260,3.7,.6);
// 4.57 hai ban tay trang
[[400,'vốn'],[570,'chỗ dựa'],[740,'đường tắt']].forEach((c,i)=>{const t=4.57+i*.55;ink(CI(c[0],690,76),'red',8,t,.5,{dash:10,gap:12}); write(c[0]-24,715,'0',70,'red',t+.4,.2,0,{pen:false}); write(c[0]-70,830,c[1],38,'black',t+.2,.5,0,{k:.58});});
// 6.43 chi co mot dieu
write(130,1430,'chỉ còn 1 điều…',64,'black',6.43,1.0,-2); ink(L2(130,1460,720,1450),'red',8,7.35,.35);
// 7.7 khong chiu dung yen
ink([[560,1215],[660,1200],[760,1190],[860,1170]],'red',9,7.7,1.5,{dash:4,gap:26,pen:false}); A(boy,7.7,1.7,{x:[480,800]},'inout');
write(180,1530,'không đứng yên!',70,'red',7.9,1.1,-3);
""" + ER % 9.55 + r"""
cap('Thanh Hóa, một chàng trai',.7,3.3,50); cap('Nhà quê',3.4,4.5,56); cap('Hai bàn tay trắng',4.6,6.3,52); cap('Không chịu đứng yên',6.4,9.5,52);
""")

# ---------- 1: CON DUONG UON LUON
S.append(r"""
board(); stamp('02','NHỮNG NĂM ĐI LÀM');
const road=[[300,1560],[620,1480],[690,1320],[520,1190],[540,1000],[560,820],[470,650],[430,470]];
ink(road,'black',10,.4,6.8,{ease:'lin',step:40,j:1});
ink(road.map(p=>[p[0]+34,p[1]+4]),'black',5,.5,6.8,{ease:'lin',step:40,j:1,pen:false,dash:14,gap:18});
write(110,1595,'đi làm',64,'blue',.4,.8,-2);
// 1.35 my pham
icon('bottle',230,1440,.85,1.35,.8); write(70,1520,'mỹ phẩm',54,'blue',1.5,.8,-3);
// 2.43 nha hang
icon('bowl',860,1270,.85,2.43,.9); write(730,1360,'nhà hàng',54,'red',2.6,.7,2);
// 3.35 san TMDT
icon('cart',230,1060,.8,3.35,1.1); write(90,1190,'sàn TMĐT',54,'green',3.7,1.0,-2);
// 5.35 ba nam
icon('calendar',810,830,1.0,5.35,1.0); write(700,1030,'3 năm',70,'red',6.0,.6,2);
// 6.38 cong ty rieng
icon('building',825,600,.85,6.38,1.2); write(600,680,'công ty riêng',46,'blue',7.0,.9,-2);
// 8.01 gia phai tra
icon('coins',870,1450,.8,8.1,.6); write(600,1570,'giá phải trả!',58,'red',8.2,1.0,-3); ink(L2(600,1590,960,1578),'red',8,9.0,.3);
""" + ER % 9.55 + r"""
cap('Làm đủ nghề',.7,5.2,52); cap('Ba năm',5.3,6.3,56); cap('Mở công ty riêng',6.4,7.9,52); cap('Mỗi bước đều trả giá',8.0,9.5,50);
""")

# ---------- 2: SO DO TU DUY
S.append(r"""
board(); stamp('03','ĐÊM, TRƯỚC MÀN HÌNH');
icon('chip',540,720,1.0,.4,.9); write(470,760,'AI',110,'red',1.0,.5,0,{k:.6});
const W6=[['Mỹ',-170,-330],['Nhật',200,-340],['Hàn',360,-70],['Âu',-360,-80],['Úc',-250,220],['Đức',250,230]];
W6.forEach((w,i)=>{const t=1.85+i*.32;const x=540+w[1],y=720+w[2];ink(L2(540+Math.sign(w[1])*70,720+Math.sign(w[2])*60,x-Math.sign(w[1])*40,y-Math.sign(w[2])*38),'blue',6,t,.3,{pen:false,dash:10,gap:10});icon('globe',x,y,.62,t+.1,.5);write(x-(w[0].length*13),y+84,w[0],42,'blue',t+.45,.4,0,{pen:false});});
const man=person(170,1560,.55,2.0,1.0,{pose:'stand'});
ink([[330,1280],[420,1230],[520,1250],[620,1210],[760,1235],[880,1290],[860,1380],[760,1400],[600,1390],[420,1400],[340,1360],[330,1280]],'black',7,4.07,.9,{fc:'#eef3ff',fo:.9});
ink(CI(290,1470,14),'black',6,4.7,.3,{pen:false}); ink(CI(240,1520,8),'black',6,4.85,.2,{pen:false});
write(400,1322,'ngoài kia…',46,'black',4.5,.8,0);
[[700,1370,70,'#a9e3bf'],[760,1370,115,'#a9e3bf'],[820,1370,160,'#a9e3bf']].forEach((b,i)=>ink(RC(b[0],b[1]-b[2],40,b[2]),'green',8,4.95+i*.4,.4,{pen:false,fc:b[3],fo:.9}));
ink([[680,1340],[740,1290],[790,1310],[870,1240]],'red',9,5.9,.8); write(700,1200,'+128%',48,'red',6.4,.7,-3);
ink([[300,1560],[420,1500],[620,1480],[860,1520],[900,1520]],'red',11,7.66,1.0,{dash:30,gap:16}); ink([[840,1470],[905,1520],[845,1575]],'red',11,8.5,.3,{pen:false});
write(160,1600,'tôi phải đến đó!',64,'red',7.9,1.2,-2);
""" + ER % 9.0 + r"""
cap('Rồi anh thấy AI',.5,1.8,56); cap('Một thế giới rộng hơn',1.9,3.9,50); cap('Ngoài kia, người ta làm điều lớn',4.1,7.5,44); cap('Anh phải ra đó',7.7,9.0,54);
""")

# ---------- 3: BAC THANG + CANH CUA
S.append(r"""
board(); stamp('04','RA THẾ GIỚI');
const steps=[[150,350,1400,'#cfe3ff'],[350,550,1280,'#bfeacb'],[550,750,1160,'#ffe08a'],[750,930,1040,'#f6c1b8']];
steps.forEach((s,i)=>{const t=.4+i*.35;ink(`M${s[0]} 1500 V${s[2]} H${s[1]} V1500 Z`,'black',9,t,.5,{raw:true,fc:s[3],fo:.9}); ink(`M${s[0]} ${s[2]} l24 -18 H${s[1]+24} l-24 18`,'black',6,t+.2,.3,{raw:true,pen:false,fc:'#ffffff',fo:.7});});
const man=person(240,1400,.42,.5,.9,{pose:'stand'});
const labs=[['công cụ',170,1450,1.98,'red',250],['thị trường',370,1330,3.1,'green',250],['đối tác',570,1210,4.28,'orange',200]];
labs.forEach((l,i)=>{write(l[1],l[2],l[0],46,l[4],l[3],.9,-2);ink([[l[1]+l[5]-10,l[2]-12],[l[1]+l[5]+16,l[2]+14],[l[1]+l[5]+58,l[2]-36]],'green',9,l[3]+.9,.35,{pen:false});});
A(man,2.0,.8,{x:[240,440],y:[1400,1280]},'inout'); A(man,3.1,.8,{x:[440,640],y:[1280,1160]},'inout'); A(man,4.3,.8,{x:[640,790],y:[1160,1040]},'inout');
icon('door',885,1040,.85,5.48,1.0);
[[845,770,825,710],[885,760,885,690],[925,770,950,710],[800,810,740,780],[965,810,1010,780]].forEach((r,i)=>ink(L2(r[0],r[1],r[2],r[3]),'orange',8,6.3+i*.1,.2,{pen:false}));
write(600,1585,'sẽ mở…?',70,'red',7.2,.9,-3);
""" + ER % 9.55 + r"""
cap('Anh học từng chút',.5,1.9,54); cap('Từng công cụ, từng thị trường',2.0,4.2,42); cap('Từng đối tác',4.3,5.4,54); cap('Đến đủ gần, cánh cửa sẽ mở',5.5,9.5,46);
""")

# ---------- 4: CHIA DOI BANG
S.append(r"""
board(); stamp('05','CÁNH CỬA KHÔNG MỞ');
ink(L2(540,300,540,1580),'#b9bdc7',6,.2,.8,{dash:14,gap:14,pen:false});
icon('door',335,980,1.1,.4,1.0);
const man=person(130,1250,.6,.5,1.0,{arms:'knock'});
icon('lock',335,830,.9,1.9,.5);
[[190,610],[250,625],[310,610]].forEach((c,i)=>ink(CI(c[0],c[1],9,-1,5),'blue',5,2.6+i*.12,.15,{pen:false}));
write(180,1110,'cốc cốc',48,'blue',2.7,.7,-3);
ink(L2(190,500,490,1000),'red',16,3.3,.4); ink(L2(490,500,190,1000),'red',16,3.6,.4);
write(640,640,'0',380,'red',.5,1.0,0,{k:.6});
write(590,780,'người chờ sẵn',46,'black',1.6,.9,2);
const stg=icon('star',700,1130,1.1,4.29,.6); A(stg,5.2,2.2,{x:[0,520],y:[0,-160],o:[1,0]},'in');
const rk=icon('rocket',830,1480,.85,4.9,.8); A(rk,5.8,2.2,{x:[0,520],y:[0,-260],o:[1,0]},'in');
[[600,1000],[580,1070],[560,1140]].forEach((m,i)=>ink(L2(m[0]-70,m[1],m[0]-130,m[1]),'#8b91a3',6,5.2+i*.1,.2,{pen:false}));
write(120,1560,'không chờ ai cả!',64,'red',6.97,1.0,-2);
""" + ER % 9.0 + r"""
cap('Không ai chờ sẵn',.5,1.8,56); cap('Không cánh cửa nào mở sẵn',1.9,4.2,46); cap('Điều lớn lao không đứng đợi',4.3,6.8,46); cap('Chưa từng đợi ai',7.0,9.0,56);
""")

# ---------- 5: GIAC MO BI XOA - HAI BAN TAY
S.append(r"""
board(); stamp('06','SAU CÙNG');
const sit=person(540,1440,.62,.4,1.0,{pose:'sit'});
ink([[250,760],[240,660],[330,620],[380,540],[500,540],[560,480],[690,500],[740,570],[830,580],[880,670],[860,760],[250,760]],'blue',9,.5,1.0,{fc:'#dbe7ff',fo:.9});
icon('rocket',430,740,.7,1.2,.7); icon('star',700,640,.8,1.6,.4);
write(320,860,'giấc mơ',54,'blue',1.9,.2,0,{pen:false});
""" + "eraseRect(140,420,800,520,2.13,1.2);" + r"""
write(260,640,'mộng đã vỡ',70,'red',3.2,.7,-3);
icon('hand',340,1200,1.5,3.68,.9,{arg:false}); icon('hand',740,1200,1.5,3.8,.9,{arg:true});
write(300,1560,'còn đôi tay',74,'black',5.2,1.1,-2); ink(L2(300,1590,770,1580),'red',8,6.2,.4);
ink([[540,1150],[560,1000],[600,900],[660,830],[740,780]],'green',11,6.6,1.6); ink([[680,780],[745,775],[730,835]],'green',11,8.0,.3,{pen:false});
cap('Chàng trai ngồi lại',.6,2.0,54); cap('Mộng đã vỡ',2.1,3.5,58); cap('Còn đôi tay thì vẫn còn đó',3.7,12.0,50);
""")
S = [ICONS + s for s in S]
DUR = [10.4, 10.4, 10.4, 10.4, 10.4, 12.0]

# NOTXT: ke chuyen bang hinh, vo hieu chu mo ta trong canh
_NT = 'write=function(){return G(0,0,INK);};'
S = [_NT + x for x in S]
