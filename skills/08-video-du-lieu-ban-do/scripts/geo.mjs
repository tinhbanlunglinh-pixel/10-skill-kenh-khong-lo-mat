import {geoMercator,geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
import fs from 'fs';
const topo=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const fc=feature(topo,topo.objects.countries);
const by=n=>fc.features.find(f=>f.properties.name===n);
const vn=by('Vietnam');
const proj=geoMercator().fitExtent([[130,230],[950,1560]],vn);
const path=geoPath(proj).digits(1);
const out={vn:path(vn),nb:[],cities:{},route:[],grat:[]};
for(const n of ['Laos','Cambodia','China','Thailand','Myanmar']){const f=by(n);if(f)out.nb.push({n,d:path(f)});}
const C={hn:[105.85,21.03],th:[105.78,19.81],vinh:[105.68,18.68],hue:[107.59,16.46],dn:[108.22,16.05],nt:[109.19,12.24],sg:[106.70,10.78]};
for(const k in C){const p=proj(C[k]);out.cities[k]=[+p[0].toFixed(1),+p[1].toFixed(1)];}
const R=[[105.78,19.81],[105.68,18.68],[106.62,17.47],[107.59,16.46],[108.22,16.05],[108.80,15.12],[109.22,13.78],[109.19,12.24],[108.10,10.93],[106.70,10.78]];
out.route=R.map(c=>proj(c).map(v=>+v.toFixed(1)));
for(let lat=8;lat<=24;lat+=2){const pts=[];for(let lon=100;lon<=114;lon+=1)pts.push(proj([lon,lat]));out.grat.push('M'+pts.map(p=>p.map(v=>v.toFixed(1)).join(' ')).join('L'));}
for(let lon=100;lon<=114;lon+=2){const pts=[];for(let lat=6;lat<=25;lat+=1)pts.push(proj([lon,lat]));out.grat.push('M'+pts.map(p=>p.map(v=>v.toFixed(1)).join(' ')).join('L'));}
fs.writeFileSync('geo.json',JSON.stringify(out));
console.log(out.cities,out.vn.length,out.nb.map(x=>x.n+':'+x.d.length));
