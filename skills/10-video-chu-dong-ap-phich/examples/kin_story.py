"""Chang trai Phong Menly - AP PHICH day du hinh hoa (nhan vat, canh, vat the) + chu lam tieu de."""
S = []
# 1: Que nha - buon, tay trang
S.append(r"""
kbg(KR);kword('QUÊ',480,330,360,.5,null,{rot:-6});
ilField(.3);ilSun(850,640,90,.6);
ilHouse(ilPop(250,1350,1.25,.9,0));
ilHero(ilPop(640,1400,1.35,1.4,0,t=>[Math.max(0,t-6.4)*Math.max(0,t-6.4)*260,0,1]),{mood:'sad'});
[0,1,2].forEach(i=>{const g=ilPop(300+i*210,1000,.8,3.4+i*.35,0);$('circle',{r:62,fill:'none',stroke:KK,'stroke-width':8,'stroke-dasharray':'14 12'},g);});
kspeed(6.4,10.4);
cap('Thanh Hóa, một chàng trai',.7,3.3,50);cap('Nhà quê',3.4,4.5,56);cap('Hai bàn tay trắng',4.6,6.3,52);cap('Không chịu đứng yên',6.4,9.5,52);
""")
# 2: Xe may len duong
S.append(r"""
kbg('#2f6fd0');kword('ĐI',520,330,520,.5,null,{rot:-7});
ilSun(820,620,100,.4);
const rd=ob('path',{d:'M-100 1520 L1200 1260 L1200 1500 L-100 1780Z',fill:KK});$('path',{d:'M-60 1650 L1160 1385',stroke:KY,'stroke-width':10,'stroke-dasharray':'60 50',fill:'none'});
kspeed(1,10.4,22);
ilBike(ilPop(520,1480,1.5,.9,-6,t=>[Math.sin(t*2)*0,Math.sin(t*9)*-4,1]));
cap('Ra đi một mình',.7,4.2,52);cap('Với một chiếc xe máy',4.4,7.6,50);cap('Và một niềm tin',7.7,10,52);
""")
# 3: Thanh pho lon - xay tu dau
S.append(r"""
kbg('#2a9a6a');kword('LÊN',540,330,400,.5,null,{rot:-5});
ilSun(900,560,70,.4);
ilCity(540,1480,1.2);
ilHero(ilPop(250,1500,1.1,.9,0),{mood:'happy',arms:'up'});
for(let i=0;i<5;i++){const b=ob('rect',{width:110,height:56,fill:[KR,KY,KK,'#fff'][i%4]});F(t=>{const k=clamp((t-4-i*.5)/1.4);b.style.display=k>0?'':'none';b.setAttribute('transform',`translate(${150+i*190} ${200+k*1050}) rotate(${k*30})`);b.setAttribute('opacity',1-clamp((k-.8)*5));});}
cap('Thành phố lớn',.6,3.2,52);cap('Mọi thứ đều phải xây từ đầu',3.3,7.5,48);cap('Từng viên gạch một',7.6,10,52);
""")
# 4: Kiem tien - dong xu
S.append(r"""
kbg(KR);kword('KIẾM',500,330,400,.5,null,{rot:-6});
ilStack(440,1480,.95,2,3,.5);ilStack(690,1480,1.0,3,6,.45);ilStack(940,1480,1.0,4,9,.35);
for(let i=0;i<12;i++){const g=$('g',{},KW);ilCoin(g);F(t=>{const k=clamp((t-4.6-i*.28)/2.2);g.style.display=k>0?'':'none';g.setAttribute('transform',`translate(${100+(i*173)%880} ${300+k*500}) scale(${.5+(i%3)*.15}) rotate(${k*360})`);g.setAttribute('opacity',1-clamp((k-.85)*6));});}
ilHero(ilPop(170,1500,1.25,1.0,0),{mood:'happy',arms:'up'});
cap('Học cách làm ra tiền',.6,4.5,52);cap('Từng đồng một',4.6,8,52);cap('Từ con số không',8.1,10,52);
""")
# 5: Cua dong - khong ai giup - tu mo
S.append(r"""
kbg('#7b4fcf');kword('MỞ',560,330,520,.5,null,{col:KY,rot:-7});
ilDoor(690,1500,1.35,.5,6.4);
const f1=ilFig(980,1470,.95,2.2,-90,'#4a4a5c');const f2=ilFig(920,1470,.85,2.7,-110,'#5a5a6c');const f3=ilFig(1040,1470,.9,3.1,-70,'#4a4a5c');
ilHero(ilPop(250,1500,1.3,1.0,0,t=>[t>6.4?Math.min(330,(t-6.4)*340):0,0,1]),{mood:'sad',arms:'knock'});
cap('Có những cánh cửa đóng',.6,4.2,52);cap('Không ai mở giúp',4.3,6.3,52);cap('Mình tự mở',6.4,10,56);
""")
# 6: Dan dau
S.append(r"""
kbg(KR);kword('PHONG',540,300,330,.5,null,{rot:-5});kword('MENLY',540,600,330,.9,null,{rot:-5,col:KY});
ilSun(540,1000,110,.5);
ilPodium(540,1560,1.0,1.0);
ilHero(ilPop(310,1370,.7,2.0,0),{mood:'sad',shirt:'#2a9a6a'});ilHero(ilPop(770,1420,.65,2.3,0),{mood:'sad',shirt:'#c0392b',hat:false});
ilHero(ilPop(540,1270,.95,3.2,0),{mood:'happy',arms:'up'});
ilConfetti(5.0,44);
cap('Không chờ ai',.6,4.5,54);cap('Ai đi trước, người đó thắng',4.6,8.8,48);cap('Phong Menly',9,12,56);
""")
DUR = [10.4, 10.4, 10.4, 10.4, 10.4, 12.0]
