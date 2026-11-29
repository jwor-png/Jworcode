import fs from 'fs';
import {geoMercator, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
const topo=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json','utf8'));
const all=feature(topo,topo.objects.countries).features;
const ire=all.filter(f=>f.id==='372'), uk=all.filter(f=>f.id==='826');
const W=900,H=1080;
const box={type:'MultiPoint',coordinates:[[-10.9,51.3],[-5.7,51.3],[-5.7,55.5],[-10.9,55.5]]};
const proj=geoMercator().fitExtent([[20,60],[W-20,H-70]],box);
const path=geoPath(proj);
// Expert Hardware pins from the website map screenshot (pixel -> lat/lon, approximate)
const C=[[54.27,-8.47,355,737],[54.95,-7.73,500,512],[54.00,-6.40,755,823],[53.72,-6.35,760,915],[53.52,-7.34,575,980],[53.27,-9.05,247,1057],[53.03,-7.30,577,1137],[52.66,-8.63,328,1250],[52.65,-7.25,590,1253],[52.36,-7.70,500,1345],[52.26,-7.11,613,1377],[51.90,-8.47,355,1488],[52.06,-9.52,160,1440],[52.27,-9.70,120,1372],[52.33,-6.46,738,1355]];
const merc=l=>Math.log(Math.tan(Math.PI/4+l*Math.PI/360));
function fit(xs,ys){const n=xs.length,mx=xs.reduce((a,b)=>a+b)/n,my=ys.reduce((a,b)=>a+b)/n;let sxy=0,sxx=0;xs.forEach((x,i)=>{sxy+=(x-mx)*(ys[i]-my);sxx+=(x-mx)**2});const a=sxy/sxx;return[a,my-a*mx]}
const [ax,bx]=fit(C.map(c=>c[1]),C.map(c=>c[2]));
const [ay,by]=fit(C.map(c=>merc(c[0])),C.map(c=>c[3]));
const inv=(x,y)=>{const lon=(x-bx)/ax;const m=(y-by)/ay;const lat=(2*Math.atan(Math.exp(m))-Math.PI/2)*180/Math.PI;return[lon,lat]};
const pins=[[421,430],[503,484],[426,584],[413,700],[656,750],[690,805],[597,845],[540,865],[483,885],[264,815],[298,805],[240,945],[195,975],[325,935],[197,1040],[268,1030],[520,1005],[653,1065],[462,1090],[473,1180],[648,1160],[680,1190],[180,1160],[220,1195],[280,1210],[133,1220],[720,1265],[690,1285],[648,1305],[483,1340],[763,1350],[395,1455],[30,1475],[85,1480],[170,1525],[800,1100]];
const EH=pins.map(p=>inv(p[0],p[1]));
// Paddy Power shops (town level approximate: name, lat, lon)
const PP=[["Ardee",53.86,-6.54],["Ardkeen, Waterford",52.245,-7.09],["Athlone",53.423,-7.94],["Baggot St Upper",53.335,-6.245],["Ballymun Plaza",53.397,-6.264],["Blanchardstown Village",53.388,-6.377],["Bogside House, Ennis Rd Limerick",52.67,-8.65],["Boyne Centre Drogheda",53.717,-6.35],["Carlow",52.84,-6.93],["Cavan",53.99,-7.36],["Claremorris",53.72,-9.0],["Fergus Drive Shannon",52.70,-8.87],["Greeg Court, Parnell St",53.351,-6.264],["Greystones",53.14,-6.06],["Hanlons Corner, Phibsborough",53.36,-6.28],["Huntsman, Galway",53.273,-9.04],["John Street Kilkenny",52.654,-7.245],["Letterkenny",54.95,-7.73],["Meath Street",53.341,-6.277],["Navan",53.652,-6.681],["Phibsboro",53.362,-6.273],["Raheen, Dooradoyle",52.62,-8.65],["Salthill",53.259,-9.07],["Santry",53.404,-6.246],["Selskar, Wexford",52.334,-6.457],["Smithfield",53.349,-6.278],["St Johns Park, Waterford",52.26,-7.12],["The Goblet, Artane",53.388,-6.215],["Tramore",52.16,-7.15],["Ballincollig West",51.888,-8.59],["Bantry",51.68,-9.45],["Glanmire",51.925,-8.39],["Macroom",51.905,-8.96],["Mitchelstown",52.265,-8.27],["Park Road, Killarney",52.06,-9.51],["Ringsend",53.34,-6.225],["Rush",53.52,-6.09],["Crumlin, Clonard Rd",53.32,-6.31],["Sarsfield Rd, Ballyfermot",53.34,-6.35],["Bluebell",53.325,-6.35],["Rathfarnham",53.30,-6.28],["Sandymount",53.33,-6.215]];
// United Hardware: Homevalue stores found in search (partial) and head office
const HV=[["Kelly Homevalue, Westport",53.80,-9.52],["Foy's Homevalue, Cootehill",54.07,-7.08],["Grange Homevalue, Baldoyle",53.40,-6.13],["Trim Homevalue, Trim",53.555,-6.79],["Bandon Co-op Homevalue, Kinsale",51.705,-8.52],["Smyth's / Kilmurrays Homevalue, Westmeath",53.52,-7.34],["Homevalue, Trinity St, Wexford",52.334,-6.457],["Kehoe's Homevalue, New Ross",52.395,-6.94],["McCarthy's Homevalue, Tramore",52.16,-7.15],["Ferdia Homevalue, Ardee",53.86,-6.54]];
const HQ=["United Hardware, Magna Business Park, Citywest",53.285,-6.43];
const P=(la,lo)=>proj([lo,la]);
let svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" font-family="Arial, Helvetica, sans-serif">
<rect width="${W}" height="${H}" fill="#cfe3ee"/>
<g fill="#f3f1e8" stroke="#9aa5a8" stroke-width="0.8">${[...uk,...ire].map(f=>`<path d="${path(f)}"/>`).join('')}</g>
<text x="${W/2}" y="30" text-anchor="middle" font-size="20" font-weight="bold" fill="#1F3A5F">Ireland: Paddy Power shops, Expert Hardware and United Hardware locations</text>
<text x="${W/2}" y="48" text-anchor="middle" font-size="11" fill="#555">Approximate positions. Meridian Intelligence, 29 Nov 2026. Private and confidential. Status IN REVIEW.</text>`;
// Expert Hardware
for(const [lo,la] of EH){const [x,y]=proj([lo,la]);svg+=`<g><title>Expert Hardware pin (approx. from the experthardware.ie map)</title><path d="M${x},${y} l-9,-16 a10,10 0 1,1 18,0 z" fill="#FFD400" stroke="#000" stroke-width="1.4"/></g>`}
// Dublin cluster
{const [x,y]=P(53.35,-6.26);svg+=`<g><title>Expert Hardware: Dublin-area cluster of 16 pins (individual stores not resolved)</title><circle cx="${x+22}" cy="${y-6}" r="17" fill="#000" stroke="#FFD400" stroke-width="3"/><text x="${x+22}" y="${y-1}" text-anchor="middle" font-size="14" font-weight="bold" fill="#FFD400">16</text></g>`}
// Paddy Power
for(const [n,la,lo] of PP){const [x,y]=P(la,lo);svg+=`<g><title>Paddy Power: ${n}</title><circle cx="${x}" cy="${y}" r="5.2" fill="#D7263D" fill-opacity="0.85" stroke="#fff" stroke-width="1.2"/></g>`}
// Homevalue
for(const [n,la,lo] of HV){const [x,y]=P(la,lo);svg+=`<g><title>United Hardware brand: ${n}</title><rect x="${x-5.5}" y="${y-5.5}" width="11" height="11" fill="#1B6CA8" stroke="#fff" stroke-width="1.3" transform="rotate(45 ${x} ${y})"/></g>`}
{const [x,y]=P(HQ[1],HQ[2]);svg+=`<g><title>${HQ[0]}</title><path d="M${x},${y-13} l4,9 10,1 -7.5,6.5 2.5,10 -9,-5.5 -9,5.5 2.5,-10 -7.5,-6.5 10,-1z" fill="#1B6CA8" stroke="#fff" stroke-width="1.2"/></g>`}
// legend
const lx=22,ly=H-92;
svg+=`<rect x="${lx-10}" y="${ly-16}" width="${W-24}" height="96" fill="#fff" fill-opacity="0.92" stroke="#bbb"/>
<circle cx="${lx+6}" cy="${ly}" r="5.2" fill="#D7263D"/><text x="${lx+20}" y="${ly+4}" font-size="12">Paddy Power shops on the list (${PP.length}), town-level positions</text>
<path d="M${lx+6},${ly+26} l-6,-10 a6.5,6.5 0 1,1 12,0 z" fill="#FFD400" stroke="#000" stroke-width="1.2"/><text x="${lx+20}" y="${ly+22}" font-size="12">Expert Hardware: pins read from the experthardware.ie map (accuracy 5 to 10 km). Dublin is one cluster of 16.</text>
<rect x="${lx+1}" y="${ly+36}" width="10" height="10" fill="#1B6CA8" transform="rotate(45 ${lx+6} ${ly+41})"/><text x="${lx+20}" y="${ly+44}" font-size="12">United Hardware brand: Homevalue stores found in search (PARTIAL, ${HV.length}).  Star: head office, Citywest.</text>
<text x="${lx}" y="${ly+62}" font-size="10" fill="#555">United Hardware's full store list was not accessible. Its network is reported at over 200 stores including Expert Hardware, so that layer is incomplete.</text>
<text x="${lx}" y="${ly+74}" font-size="10" fill="#555">Hover over a symbol in the HTML version for its name.</text>`;
svg+='</svg>';
fs.writeFileSync('Ireland_Map_Paddy_Power_Expert_Hardware_United_Hardware_2026-11-29.svg',svg);
fs.writeFileSync('Ireland_Map_Paddy_Power_Expert_Hardware_United_Hardware_2026-11-29.html',`<!doctype html><html><head><meta charset="utf-8"><title>Ireland map: Paddy Power, Expert Hardware, United Hardware</title><style>body{margin:0;background:#cfe3ee}svg{display:block;margin:auto;max-width:100%;height:auto}</style></head><body>${svg}</body></html>`);
console.log('EH pins',EH.length,'PP',PP.length,'HV',HV.length);
