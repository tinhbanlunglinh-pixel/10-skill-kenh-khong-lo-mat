"""Chang trai Phong Menly - DU LIEU & BAN DO (ke bang hinh)."""
S = []
# 1: que nha - ban do, cham thanh hoa, nguoi, 3 dong ho tron rong, roi di
S.append(r"""
paper();cam([[0,1.0,540,900],[10.4,1.5,560,640]]);
const m=vnMap(WG,.2);
const TH=CT.th;pulse(TH[0],TH[1],RED,1.0,12);cityLbl('hn','Hà Nội',-150,10,1.2);cityLbl('th','Thanh Hóa',-215,34,1.4);cityLbl('sg','TP.HCM',30,10,1.2);
const pg=$('g',{},WG);person(pg,TH[0],TH[1]-22,1.5,INK);F(t=>pg.style.display=t<1.6?'none':'');
stripes(160,130,760,46,2.2,1.0);
meter(120,1330,640,4.6,GLD,0,coinIc);meter(120,1420,640,5.1,BLU,0,handIc);meter(120,1510,640,5.6,GRN,0,arrowIc);
const tr=$('path',{d:'M'+ROUTE.slice(0,4).map(p=>p.join(' ')).join('L'),fill:'none',stroke:RED,'stroke-width':4,'stroke-dasharray':'3 12','stroke-linecap':'round'},WG);draw(tr,6.6,3);tr.style.strokeDasharray='3 12';
F(t=>{tr.style.opacity=t<6.6?0:1;tr.style.strokeDashoffset=0;});
cap('Thanh Hóa, một chàng trai',.7,3.3,50);cap('Nhà quê',3.4,4.5,56);cap('Hai bàn tay trắng',4.6,6.3,52);cap('Không chịu đứng yên',6.4,9.5,52);
""")
# 2: ra di - tuyen duong ve dan tu Thanh Hoa den Sai Gon
S.append(r"""
paper();cam([[0,1.15,560,640],[10.4,1.15,640,1180]]);
vnMap(WG,0);cityLbl('th','Thanh Hóa',-215,34,.2);cityLbl('sg','TP.HCM',-190,-14,8.6);
const A0=CT.th,B0=CT.sg;
const rt=$('path',{d:'M'+ROUTE.map(p=>p.join(' ')).join('L'),fill:'none',stroke:RED,'stroke-width':6,'stroke-linecap':'round'},WG);draw(rt,.8,8.4,'inout');
const L=rt.getTotalLength();for(let i=1;i<14;i++){const p=rt.getPointAtLength(L*i/14);const c=$('circle',{cx:p.x,cy:p.y,r:5,fill:PAP,stroke:INK,'stroke-width':2.5},WG);F(t=>c.setAttribute('opacity',clamp((t-.8-8.4*i/14)/.2)));}
pulse(A0[0],A0[1],INK,0,9);
 const bw=$('g',{},WG);const bi=$('g',{transform:'scale(1.7)'},bw);bikeG(bi,RED);along(rt,bw,.8,8.4,'inout');
const sk=$('g',{},WG);[[0,34],[14,52],[28,40],[42,60]].forEach((b,i)=>{const r=$('rect',{x:B0[0]+30+b[0],y:B0[1]-b[1],width:11,height:b[1],fill:INK},sk);F(t=>{const u=EA.out(clamp((t-8.6-i*.18)/.5));r.setAttribute('height',b[1]*u);r.setAttribute('y',B0[1]-b[1]*u);});});
pulse(B0[0],B0[1],RED,8.6,14);
cap('Ra đi một mình',.7,4.2,52);cap('Với một chiếc xe máy',4.4,7.6,50);cap('Và một niềm tin',7.7,10,52);
""")
# 3: thanh pho - luoi duong ve, cot nha moc len
S.append(r"""
paper();cam([[0,1.0,540,1000],[10.4,1.1,540,900]]);
for(let i=0;i<9;i++){const p=$('path',{d:`M80 ${700+i*110} H1000`,stroke:INK,'stroke-width':i%4==0?5:2.4,fill:'none'},WG);draw(p,.3+i*.15,1.0);const q=$('path',{d:`M${80+i*115} 640 V1580`,stroke:INK,'stroke-width':i%4==0?5:2.4,fill:'none'},WG);draw(q,.5+i*.15,1.0);}
const cols=['#d6432c','#f0a04a','#5a8fc0','#6a9a5a','#e8b04a'];let k=0;
for(let r=0;r<3;r++)for(let c=0;c<7;c++){const x=96+c*115,y0=700+r*330+105+105;const h=70+((c*53+r*37)%9)*34;const col=cols[(c+r)%5];const g=$('g',{},WG);const b=$('rect',{x:x+8,width:84,fill:col,stroke:INK,'stroke-width':3},g);
 const wn=[];for(let i=0;i<Math.floor(h/30);i++){wn.push($('rect',{x:x+22,width:56,height:10,fill:PAP,opacity:.8},g));}
 const tt=3.2+k*.12;k++;F(t=>{const u=EA.back(clamp((t-tt)/.55));const hh=h*u;b.setAttribute('height',Math.max(0,hh));b.setAttribute('y',y0-hh);wn.forEach((w,i)=>{w.setAttribute('y',y0-hh+14+i*30);w.style.display=(14+i*30+10<hh)?'':'none';});});}
cap('Thành phố lớn',.6,3.2,52);cap('Mọi thứ đều phải xây từ đầu',3.3,7.5,48);cap('Từng viên gạch một',7.6,10,52);
""")
# 4: tien - duong tang tu 0 va dong xu chong
S.append(r"""
paper();cam([[0,1.0,540,1000],[10.4,1.06,540,960]]);
$('path',{d:'M110 1500 H980 M110 1500 V500',stroke:INK,'stroke-width':4,fill:'none'},WG);
for(let i=1;i<6;i++)$('line',{x1:110,y1:1500-i*160,x2:980,y2:1500-i*160,stroke:INK,'stroke-opacity':.15,'stroke-width':2},WG);
const pts=[];for(let i=0;i<=28;i++){const u=i/28;pts.push([110+u*870,1500-(Math.pow(u,2.3)*880+Math.sin(i*1.3)*14*u)]);}
const d='M'+pts.map(p=>p.join(' ')).join('L');const ar=$('path',{d:d+`L980 1500L110 1500Z`,fill:'#e9b9a0',opacity:0},WG);const ln=$('path',{d,fill:'none',stroke:RED,'stroke-width':8,'stroke-linejoin':'round'},WG);draw(ln,.8,8,'inout');F(t=>ar.setAttribute('opacity',.7*clamp((t-1.5)/6)*(t>0?1:0)));
const bars=[];for(let i=0;i<=28;i+=4){const p=pts[i];const g=$('g',{},WG);const n=Math.max(1,Math.round((1500-p[1])/55));for(let j=0;j<n;j++){const c=$('ellipse',{cx:p[0],rx:24,ry:9,fill:GLD,stroke:INK,'stroke-width':2.4},g);const tt=.8+8*i/28+j*.03;F(t=>{const u=EA.out(clamp((t-tt)/.3));c.setAttribute('cy',1500-j*13-10-(1-u)*30);c.setAttribute('opacity',u);});}}
const big=$('text',{x:540,y:380,'text-anchor':'middle','font-family':'Lora','font-weight':700,'font-size':200,fill:INK},WG);count(big,.8,8,0,1000000,v=>Math.round(v).toLocaleString('en-US').replace(/,/g,'.'));
cap('Học cách làm ra tiền',.6,4.5,52);cap('Từng đồng một',4.6,8,52);cap('Từ con số không',8.1,10,52);
""")
# 5: canh cua - duong di dung truoc buc tuong, vuot qua
S.append(r"""
paper();cam([[0,1.0,540,1000],[10.4,1.08,540,940]]);
$('path',{d:'M100 1450 H980',stroke:INK,'stroke-width':4,fill:'none'},WG);
const wall=[];for(let r=0;r<7;r++)for(let c=0;c<2;c++){const x=520+c*70,y=1450-(r+1)*86;const b=$('rect',{x,y,width:68,height:84,fill:'#a89f8c',stroke:INK,'stroke-width':3},WG);wall.push([b,x,y,r,c]);F(t=>{const u=EA.back(clamp((t-.4-r*.12-c*.05)/.5));b.setAttribute('opacity',u>0?1:0);b.style.display=t<.4+r*.12?'none':'';});}
const p1=$('path',{d:'M100 1420 C 200 1400, 260 1380, 330 1350 S 440 1330, 500 1340',fill:'none',stroke:RED,'stroke-width':8,'stroke-linecap':'round'},WG);draw(p1,.8,2.4,'out');
const hero=$('g',{},WG);$('circle',{r:26,fill:RED,stroke:INK,'stroke-width':4},hero);person(hero,0,6,.9,PAP);
F(t=>{let x,y;if(t<3.2){const u=EA.out(clamp((t-.8)/2.4));x=lerp(100,500,u);y=lerp(1420,1338,u);}else if(t<6.4){x=500+Math.sin(t*9)*10;y=1338;}else{const u=EA.inout(clamp((t-6.4)/3));x=lerp(500,960,u);y=lerp(1338,1130,u);}hero.setAttribute('transform',`translate(${x} ${y})`);});
F(t=>{wall.forEach(w=>{const b=w[0];if(t>6.4){const u=clamp((t-6.4)/1.2);const dir=w[4]?1:-1;b.setAttribute('transform',`translate(${dir*u*360+ (w[4]?260:-60)*u*0} ${-u*40+u*u*(300+w[3]*60)}) rotate(${dir*u*(40+w[3]*18)} ${w[1]+34} ${w[2]+42})`);b.setAttribute('opacity',1-u*.6);}});});
const p2=$('path',{d:'M500 1340 C 640 1100, 820 1020, 980 760',fill:'none',stroke:RED,'stroke-width':8,'stroke-linecap':'round'},WG);draw(p2,6.4,3,'inout');
const lk=$('g',{transform:'translate(620 1100)'},WG);$('path',{d:'M-16 -4 V-18 A16 16 0 0 1 16 -18 V-4',fill:'none',stroke:'#9a9488','stroke-width':9},lk);$('rect',{x:-26,y:-6,width:52,height:42,rx:9,fill:GLD,stroke:INK,'stroke-width':3},lk);F(t=>{lk.style.display=(t>1.2&&t<6.4)?'':'none';lk.setAttribute('transform',`translate(640 1100) scale(${EA.back(clamp((t-1.2)/.5))*2.2})`);});
cap('Có những cánh cửa đóng',.6,4.2,52);cap('Không ai mở giúp',4.3,6.3,52);cap('Mình tự mở',6.4,10,56);
""")
# 6: duong dua - 1 cham dan dau, nhung cham khac dung im
S.append(r"""
paper();cam([[0,1.0,540,960],[12,1.08,540,940]]);
const lanes=7;for(let i=0;i<lanes;i++){const y=560+i*140;$('line',{x1:90,y1:y,x2:990,y2:y,stroke:INK,'stroke-width':2.4,'stroke-dasharray':'8 10',opacity:.55},WG);}
const fl=$('path',{d:'M930 500 V1500',stroke:INK,'stroke-width':10},WG);const chk=$('g',{},WG);for(let r=0;r<14;r++)for(let c=0;c<2;c++)$('rect',{x:930+c*24,y:500+r*70,width:24,height:35,fill:(r+c)%2?INK:PAP},chk);
$('line',{x1:150,y1:500,x2:150,y2:1500,stroke:RED,'stroke-width':6},WG);
for(let i=0;i<lanes;i++){const y=560+i*140;const hero=i==3;const g=$('g',{},WG);$('circle',{r:hero?34:22,fill:hero?RED:'#9a9488',stroke:INK,'stroke-width':hero?5:3},g);
 if(hero){person(g,0,8,1.0,PAP);const tr=$('rect',{x:-200,y:-6,width:0,height:12,rx:6,fill:RED,opacity:.35},g);F(t=>tr.setAttribute('width',Math.min(500,Math.max(0,(t-3.6)*300)))),tr.setAttribute('x',-200);}
 F(t=>{let x=150+(hero?0:0);if(hero){const u=EA.inout(clamp((t-3.4)/4.6));x=150+u*780;}else{x=150+Math.sin(t*2+i)*3;}g.setAttribute('transform',`translate(${x} ${y})`);});
 if(!hero){const w=$('g',{transform:`translate(${150} ${y-46})`},WG);$('path',{d:'M-9 -10 H9 L0 0 L9 10 H-9 L0 0Z',fill:'none',stroke:INK,'stroke-width':2.6,'stroke-linejoin':'round'},w);F(t=>w.setAttribute('transform',`translate(${150} ${y-44}) rotate(${(t*80)%360>180?180:0})`));}}
for(let i=0;i<24;i++){const c=$('rect',{width:12,height:12,fill:[RED,GLD,BLU,GRN][i%4]},WG);F(t=>{const u=clamp((t-8)/3);const a=i*2.4;c.setAttribute('transform',`translate(${930+Math.cos(a)*u*(120+i*8)} ${1020+Math.sin(a)*u*(160+i*6)+u*u*200}) rotate(${u*360})`);c.setAttribute('opacity',u>0?1-u*.8:0);});}
cap('Không chờ ai',.6,4.5,54);cap('Ai đi trước, người đó thắng',4.6,8.8,48);cap('Phong Menly',9,12,56);
""")
DUR = [10.4, 10.4, 10.4, 10.4, 10.4, 12.0]
