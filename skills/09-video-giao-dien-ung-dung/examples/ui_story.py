"""Chang trai Phong Menly - GIAO DIEN & UNG DUNG thuc te (man hinh app that, co noi dung, icon, tab bar)."""
S = []
# 1: Vi - so du 0, ban be rong, vay khong du dieu kien, bat dau hanh trinh
S.append(r"""
appbg('#eef2fb','#e6f3f6');appheader('Chào Phong','Chào buổi sáng',.2);
const bc=ucard(60,290,960,380,.6,'url(#ugr)',56);T(bc,60,80,'Số dư ví',32,600,'#e8e4ff');ic(bc,'eye',880,70,1,'#fff');
const z=T(bc,60,230,'0 ₫',150,800,'#fff');T(bc,60,300,'Chưa có giao dịch nào',28,500,'#d9f5ef');
[['plus','Nạp tiền',PNK],['up','Chuyển',AMB],['qr','Quét QR',SKY],['star','Ưu đãi',TEA]].forEach((a,i)=>{const g=ucard(60+i*245,710,215,170,1.0+i*.12,'#fff',40);$('circle',{cx:107,cy:62,r:38,fill:a[2],opacity:.18},g);ic(g,a[0],107,62,1,a[2]);T(g,107,140,a[1],26,700,IND,'middle');});
const fr=ucard(60,920,960,250,1.9,'#fff',50);T(fr,40,60,'Người thân & bạn bè',32,800);T(fr,40,100,'Chưa có ai để nhờ giúp đỡ',26,500,'#8a86a8');[0,1,2].forEach(i=>{$('circle',{cx:100+i*130,cy:170,r:42,fill:'none',stroke:'#c9c3ea','stroke-width':5,'stroke-dasharray':'9 9'},fr);ic(fr,'plus',100+i*130,170,.9,'#c9c3ea');});
const vy=ucard(60,1210,960,230,2.3,'#fff',50);T(vy,40,64,'Vay nhanh',32,800);T(vy,40,112,'Hạn mức khả dụng: 0 ₫',28,600,'#8a86a8');const ch=$('rect',{x:640,y:36,width:280,height:50,rx:25,fill:'#ffe3e8'},vy);T(vy,780,70,'Chưa đủ điều kiện',22,700,PNK,'middle');const bn=$('rect',{x:40,y:150,width:880,height:56,rx:28,fill:'#e4e1f2'},vy);T(vy,480,188,'Đăng ký vay',26,700,'#a8a4c4','middle');
const cta=ucard(60,1470,960,100,4.4,'url(#ugr)',50);T(cta,480,64,'Bắt đầu hành trình',34,800,'#fff','middle');ic(cta,'bike',770,50,.9,'#fff');
tabbar(1,.3);cursor([[5.2,900,1300],[6.6,520,1520,1],[9.6,520,1520]]);
cap('Thanh Hóa, một chàng trai',.7,3.3,50);cap('Nhà quê',3.4,4.5,56);cap('Hai bàn tay trắng',4.6,6.3,52);cap('Không chịu đứng yên',6.4,9.5,52);
""")
# 2: app dat xe - ban do thanh pho, tuyen duong, tai xe
S.append(r"""
appbg('#e9eef0','#e9eef0');
const mp=$('g',{},UW);$('rect',{x:0,y:0,width:1080,height:1920,fill:'#e7edef'},mp);
[[80,260,300,240],[430,260,280,240],[760,260,260,240],[80,560,300,300],[430,560,280,300],[760,560,260,300],[80,900,300,260],[760,900,260,260],[80,1200,300,260],[430,1200,280,260],[760,1200,260,260]].forEach(b=>$('rect',{x:b[0],y:b[1],width:b[2],height:b[3],rx:26,fill:'#dde4e7'},mp));
$('rect',{x:430,y:900,width:280,height:260,rx:40,fill:'#cfe8c9'},mp);$('path',{d:'M-20 1380 Q300 1250 540 1330 T1100 1180',fill:'none',stroke:'#bcdcf0','stroke-width':70},mp);
for(let i=0;i<4;i++){$('line',{x1:0,y1:520+i*340-(i==0?0:0),x2:1080,y2:520+i*340,stroke:'#fff','stroke-width':22},mp);}for(let i=0;i<3;i++)$('line',{x1:395+i*340,y1:200,x2:395+i*340,y2:1500,stroke:'#fff','stroke-width':22},mp);
const rt=$('path',{d:'M120 1420 L395 1420 L395 880 L735 880 L735 540 L735 330',fill:'none',stroke:VIO,'stroke-width':18,'stroke-linecap':'round','stroke-linejoin':'round'},UW);draw(rt,.8,8,'inout');
const sp=$('circle',{cx:120,cy:1420,r:22,fill:'#fff',stroke:IND,'stroke-width':8},UW);
const mk=$('g',{},UW);$('circle',{r:48,fill:'#fff',filter:'url(#usd)'},mk);ic(mk,'bike',0,2,1.2,PNK);
(function(){const L=rt.getTotalLength();F(t=>{const u=EA.inout(clamp((t-.8)/8));const p=rt.getPointAtLength(L*u);mk.setAttribute('transform',`translate(${p.x} ${p.y})`);});})();
const dp=$('g',{},UW);F(t=>dp.setAttribute('transform',`translate(735 300) scale(${EA.back(clamp((t-8.6)/.5))})`));ic(dp,'pin',0,-20,2.2,PNK);
const tp=ucard(40,130,1000,230,.3,'#fff',50);$('circle',{cx:70,cy:70,r:12,fill:'#fff',stroke:IND,'stroke-width':6},tp);$('line',{x1:70,y1:90,x2:70,y2:150,stroke:'#c9c3ea','stroke-width':4,'stroke-dasharray':'6 6'},tp);ic(tp,'pin',70,165,.8,PNK);T(tp,120,82,'Thanh Hóa',34,700);T(tp,120,176,'TP. Hồ Chí Minh',34,700);T(tp,940,128,'1.634 km',24,700,VIO,'end');
const sh=ucard(30,1230,1020,420,.6,'#fff',60);face(sh,110,100,64,'#f3c9a3','#2b2118',true);T(sh,210,84,'Phong',44,800);T(sh,210,132,'4,9 ★  ·  128 chuyến',28,600,'#7a76a0');
$('rect',{x:640,y:60,width:340,height:60,rx:30,fill:'#eee9ff'},sh);T(sh,810,102,'Xe máy · 36B1-123.45',24,700,VIO,'middle');
$('rect',{x:40,y:200,width:940,height:16,rx:8,fill:'#e6e2f8'},sh);const pb=$('rect',{x:40,y:200,width:0,height:16,rx:8,fill:'url(#ugr)'},sh);F(t=>pb.setAttribute('width',940*EA.inout(clamp((t-.8)/8))));
T(sh,40,276,'Đang di chuyển',30,700);const eta=T(sh,980,276,'1.634 km',30,800,VIO,'end');count(eta,.8,8,1634,0,v=>Math.round(v).toLocaleString('vi-VN')+' km');
const bt=$('rect',{x:40,y:310,width:940,height:82,rx:41,fill:'url(#ugr)'},sh);T(sh,510,364,'Còn lại hành trình',30,800,'#fff','middle');
cap('Ra đi một mình',.7,4.2,52);cap('Với một chiếc xe máy',4.4,7.6,50);cap('Và một niềm tin',7.7,10,52);
""")
# 3: du an xay dung - checklist
S.append(r"""
appbg('#fff6ea','#eef0fb');
const hd=ucard(60,150,960,620,.3,'#fff',56);
$('rect',{x:30,y:30,width:900,height:420,rx:36,fill:'#dfe9fb'},hd);$('circle',{cx:790,cy:110,r:50,fill:'#ffd86b'},hd);
const gnd=$('rect',{x:30,y:400,width:900,height:50,fill:'#8fcf8a'},hd);
[[90,120,190,'#ff6b5b'],[300,120,260,'#5a8fc0'],[500,110,330,'#2fd6c0'],[700,110,220,'#ffb23f']].forEach((b,i)=>{const r=$('rect',{x:b[0],width:b[1],fill:b[3],rx:8},hd);const wn=[];for(let k=0;k<8;k++)wn.push($('rect',{x:b[0]+22,width:b[1]-44,height:14,rx:5,fill:'#fff',opacity:.9},hd));F(t=>{const u=EA.back(clamp((t-1.2-i*1.5)/1.4));const h=b[2]*u;r.setAttribute('height',Math.max(0,h));r.setAttribute('y',400-h);wn.forEach((w,k)=>{w.setAttribute('y',400-h+20+k*34);w.style.display=(20+k*34+14<h)?'':'none';});});});
T(hd,40,510,'Khu phố mới',42,800);T(hd,40,556,'Dự án xây dựng · 4 công trình',26,500,'#8a86a8');const pc=T(hd,920,556,'0%',44,800,VIO,'end');count(pc,1,8.6,0,100,v=>Math.round(v)+'%');
$('rect',{x:40,y:580,width:880,height:14,rx:7,fill:'#e6e2f8'},hd);const pbar=$('rect',{x:40,y:580,width:0,height:14,rx:7,fill:'url(#ugr)'},hd);F(t=>pbar.setAttribute('width',880*clamp((t-1)/7.6)));
['Đào móng','Dựng khung thép','Xây tầng 1','Xây tầng 2','Hoàn thiện mặt tiền'].forEach((n,i)=>{const r=ucard(60,810+i*150,960,126,1.2+i*1.5,'#fff',40);const cb=$('rect',{x:30,y:30,width:66,height:66,rx:20,fill:'none',stroke:'#c9c3ea','stroke-width':5},r);const ok=$('rect',{x:30,y:30,width:66,height:66,rx:20,fill:TEA},r);const ck=$('g',{},r);ic(ck,'check',63,63,1.2,'#fff');F(t=>{const u=EA.back(clamp((t-2.4-i*1.5)/.5));ok.setAttribute('opacity',u>0?1:0);ck.style.display=u>0?'':'none';});T(r,130,66,n,34,700);T(r,130,102,'Ngày '+(i+1),24,500,'#8a86a8');});
tabbar(2,.5);cursor([[1,900,1500],[3,860,930,1],[5,860,1230,1],[7.5,860,1380,1],[10,860,1380]]);
cap('Thành phố lớn',.6,3.2,52);cap('Mọi thứ đều phải xây từ đầu',3.3,7.5,48);cap('Từng viên gạch một',7.6,10,52);
""")
# 4: ngan hang - so du, giao dich
S.append(r"""
appbg('#f1f7ee','#e8eefb');appheader('Phong Menly','Tài khoản chính',.2);
const bc=ucard(60,290,960,420,.5,'url(#ugr)',56);T(bc,60,80,'Tổng số dư',30,600,'#e8e4ff');const num=T(bc,60,220,'0 ₫',130,800,'#fff');count(num,.8,8.4,0,1000000,v=>Math.round(v).toLocaleString('vi-VN')+' ₫');
const sp=$('path',{d:'M60 380 L180 372 L300 360 L420 340 L540 320 L660 280 L780 230 L900 170',fill:'none',stroke:'#fff','stroke-width':8,'stroke-linecap':'round','stroke-linejoin':'round',opacity:.9},bc);draw(sp,.8,7.6,'inout');
T(bc,60,300,'+ 128% so với tháng trước',26,700,'#d9f5ef');
const hs=T(UW,60,780,'Giao dịch gần đây',36,800);F(t=>hs.setAttribute('opacity',clamp((t-.8)/.4)));
[['Đơn hàng #1021','Khách hàng A','+ 500.000 ₫',TEA],['Đơn hàng #1022','Khách hàng B','+ 1.200.000 ₫',TEA],['Khóa học online','Học viên C','+ 3.000.000 ₫',TEA],['Hoa hồng đối tác','Nền tảng AI','+ 5.500.000 ₫',TEA]].forEach((r,i)=>{const c=ucard(60,830+i*165,960,140,2.2+i*1.3,'#fff',44);$('circle',{cx:80,cy:70,r:40,fill:r[3],opacity:.18},c);ic(c,'down',80,70,.9,TEA);T(c,150,62,r[0],32,700);T(c,150,104,r[1],24,500,'#8a86a8');T(c,920,80,r[2],32,800,TEA,'end');});
for(let i=0;i<4;i++)utoast(60,150,960,2.2+i*1.3,3.6+i*1.3,[TEA,AMB,SKY,PNK][i],g=>{ic(g,'coin',0,0,.9);});
tabbar(1,.5);cursor([[1,900,1500],[4,860,1000,1],[7,860,1250,1],[10,860,1250]]);
cap('Học cách làm ra tiền',.6,4.5,52);cap('Từng đồng một',4.6,8,52);cap('Từ con số không',8.1,10,52);
""")
# 5: nho giup - khong ai tra loi, khoa thong minh
S.append(r"""
appbg('#f1eefb','#e4f5fb');
const hd=ucard(60,150,960,170,.2,'#fff',50);T(hd,40,70,'Nhờ giúp đỡ',40,800);T(hd,40,116,'Gửi cho 3 người · chưa ai trả lời',26,500,'#8a86a8');
[['Anh Hùng','#f3c9a3'],['Chị Lan','#e8b890'],['Bạn Minh','#f3c9a3']].forEach((p,i)=>{const r=ucard(60,350+i*150,960,126,.6+i*.35,'#fff',44);face(r,70,63,40,p[1],['#2b2118','#5a3a22','#1a1a1a'][i]);T(r,140,58,p[0],32,700);T(r,140,98,'Cho em mượn tay mở cánh cửa này với',24,500,'#8a86a8');const ck=T(r,900,60,'✓✓',30,800,SKY,'end');T(r,900,100,'Đã xem',22,600,'#8a86a8','end');});
const lk=G(540,1010,UW);$('circle',{r:170,fill:'#fff',filter:'url(#usd)'},lk);const sh=$('path',{d:'M-52 -14 V-64 A52 52 0 0 1 52 -64 V-14',fill:'none',stroke:IND,'stroke-width':22,'stroke-linecap':'round'},lk);const bd=$('rect',{x:-82,y:-22,width:164,height:126,rx:26,fill:AMB},lk);$('circle',{cy:36,r:15,fill:IND},lk);
F(t=>{const u=EA.back(clamp((t-6.8)/.6));sh.setAttribute('transform',`translate(${u*46} ${-u*40}) rotate(${u*26} 52 -14)`);bd.setAttribute('fill',t>6.8?TEA:AMB);});
A(lk,2.4,.5,{s:[0,1],o:[0,1]},'back');
const st=$('rect',{x:370,y:1220,width:340,height:62,rx:31,fill:'#ffe3e8'},UW);const stt=T(UW,540,1262,'Cửa đang khóa',28,800,PNK,'middle');F(t=>{const o=t>6.8;st.setAttribute('fill',o?'#d8f7ef':'#ffe3e8');stt.textContent=o?'Đã mở khóa':'Cửa đang khóa';stt.setAttribute('fill',o?'#16a58f':PNK);});
const track=ucard(110,1340,860,150,3,'#fff',75);const knob=$('g',{},track);$('circle',{cx:75,cy:75,r:56,fill:VIO},knob);ic(knob,'lock',75,75,1,'#fff');T(track,490,86,'Vuốt để mở khóa',30,700,'#a8a4c4','middle');
F(t=>{let x=0;if(t<4.6)x=0;else if(t<6.4)x=Math.sin(t*5)*10+60*clamp((t-4.6)/1.8);else x=lerp(60,720,EA.inout(clamp((t-6.4)/1.2)));knob.setAttribute('transform',`translate(${x} 0)`);});
cursor([[4.8,900,1600],[6.2,200,1415,1],[7.6,780,1415],[10,780,1415]]);
for(let i=0;i<30;i++){const c=$('rect',{width:14,height:14,fill:[VIO,TEA,AMB,PNK][i%4]},UW);F(t=>{const u=clamp((t-7.6)/2.2),a=i*.9;c.setAttribute('transform',`translate(${540+Math.cos(a)*u*(150+i*14)} ${1010+Math.sin(a)*u*(190+i*9)+u*u*260}) rotate(${u*420})`);c.setAttribute('opacity',u>0?1-u*.8:0);});}
cap('Có những cánh cửa đóng',.6,4.2,52);cap('Không ai mở giúp',4.3,6.3,52);cap('Mình tự mở',6.4,10,56);
""")
# 6: bang xep hang
S.append(r"""
appbg('#f2eeff','#e4fbf4');
T(UW,540,200,'Bảng xếp hạng',46,800,IND,'middle');
const tabs=ucard(240,240,600,90,.2,'#fff',45);$('rect',{x:300,y:8,width:290,height:74,rx:37,fill:VIO},tabs);T(tabs,150,56,'Tuần',28,700,'#a8a4c4','middle');T(tabs,445,56,'Tháng này',28,800,'#fff','middle');
const cr=G(540,400,UW);$('path',{d:'M-60 30 L-70 -30 L-30 0 L0 -50 L30 0 L70 -30 L60 30Z',fill:AMB,stroke:'#fff','stroke-width':6,'stroke-linejoin':'round'},cr);A(cr,8.4,.6,{s:[0,1.5],o:[0,1]},'back');
const names=['Hùng','Lan','Minh','Phong','Thảo','Nam'],sc=[2840,2610,2480,1920,1700,1350],sk=['#f3c9a3','#e8b890','#f3c9a3','#f3c9a3','#e8b890','#f3c9a3'];
for(let i=0;i<6;i++){const y0=470+i*165;const g=G(60,y0,UW);const me=i==3;$('rect',{width:960,height:140,rx:44,fill:me?'url(#ugr)':'#fff',filter:'url(#usd)'},g);
 const rk=T(g,60,86,String(i+1),40,800,me?'#fff':'#a8a4c4','middle');face(g,160,70,48,sk[i],['#2b2118','#5a3a22','#1a1a1a','#2b2118','#3a2a1a','#1a1a1a'][i],me);
 T(g,240,64,me?'Phong (Bạn)':names[i],34,800,me?'#fff':IND);const ch=T(g,240,104,me?'Đang dẫn đầu':'Đang chờ…',24,600,me?'#e8f5ff':'#8a86a8');
 const scr=T(g,920,84,String(sc[i])+' đ',34,800,me?'#fff':IND,'end');
 A(g,.3+i*.15,.5,{o:[0,1]},'out');
 F(t=>{const u=EA.inout(clamp((t-3.4)/4.2));g._b.y=me?lerp(y0,470,u):(i<3?y0+u*165:y0);if(me){scr.textContent=Math.round(lerp(1920,3200,u))+' đ';rk.textContent=u>.5?'1':'4';}else if(i<3){rk.textContent=u>.5?String(i+2):String(i+1);}});}
tabbar(2,.5);
cap('Không chờ ai',.6,4.5,54);cap('Ai đi trước, người đó thắng',4.6,8.8,48);cap('Phong Menly',9,12,56);
""")
DUR = [10.4, 10.4, 10.4, 10.4, 10.4, 12.0]
