/* Hero: Beispielstraße in der Draufsicht. Heute → Entwurf (Scan) → Bäume wachsen 0–40 Jahre.
   Alle Werte werden aus der gezeichneten Geometrie berechnet (Raster 4 px = 0,4 m). */
(function(){
"use strict";
const host=document.getElementById("hs");if(!host)return;
const NS="http://www.w3.org/2000/svg",W=1200,H=340,PX=10; // 10 px = 1 m
const Y={bN:70,sN:110,pN:135,fS:205,pS:230,sS:270}; // Gebäudekante N, Bord N, Fahrbahn N, Fahrbahn S, Bord S, Gebäudekante S
const RM=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
const el=(n,a,p)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e};
/* deterministischer Zufall */
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return(seed-1)/2147483646};

/* ---------- Inhalt ---------- */
const DRIVE_N=[[232,264],[842,874]],DRIVE_S=[[468,500]];
const OLD=[{x:330,y:217.5},{x:705,y:217.5},{x:1045,y:217.5}]; // Bestandsbäume in Baumscheiben
const NEW=[70,190,310,430,550,670,790,1030,1150].map(x=>({x,y:122.5})).concat([150,530,890,1160].map(x=>({x,y:217.5})));
NEW.forEach(t=>{t.rmax=33+rnd()*7;t.rot=rnd()*360;t.n=true});
OLD.forEach(t=>{t.r0=24;t.rmax=40+rnd()*3;t.rot=rnd()*360;t.n=false});
const inDrive=(x,list)=>list.some(([a,b])=>x>=a&&x<=b);
const rNew=(t,age)=>12+(t.rmax-12)*(1-Math.exp(-age/12));
const rOld=(t,age)=>t.r0+(t.rmax-t.r0)*(1-Math.exp(-age/20));

/* ---------- Zeichnung ---------- */
host.setAttribute("viewBox",`0 0 ${W} ${H}`);host.setAttribute("preserveAspectRatio","xMidYMid slice");
const defs=el("defs",{},host);
const hatch=el("pattern",{id:"hz-hatch",width:7,height:7,patternUnits:"userSpaceOnUse",patternTransform:"rotate(45)"},defs);
el("line",{x1:0,y1:0,x2:0,y2:7,class:"h-hatch"},hatch);
const dots=el("pattern",{id:"hz-bed",width:9,height:9,patternUnits:"userSpaceOnUse"},defs);
el("circle",{cx:2,cy:2,r:1.1,class:"h-beddot"},dots);el("circle",{cx:6.5,cy:6.5,r:.9,class:"h-beddot"},dots);
const joints=el("pattern",{id:"hz-pave",width:20,height:20,patternUnits:"userSpaceOnUse"},defs);
el("path",{d:"M0 .5H20M.5 0V20",class:"h-joint"},joints);
const cg=el("radialGradient",{id:"hz-cg",cx:.36,cy:.34,r:.8},defs);[[0,"h-cg0"],[.62,"h-cg1"],[1,"h-cg2"]].forEach(([o,c])=>el("stop",{offset:o,class:c},cg));
const blur=el("filter",{id:"hz-blur",x:"-20%",y:"-20%",width:"140%",height:"140%"},defs);el("feGaussianBlur",{stdDeviation:3},blur);
const cpE=el("clipPath",{id:"hz-cpE"},defs),cpH=el("clipPath",{id:"hz-cpH"},defs);
const rE=el("rect",{x:0,y:0,width:0,height:H},cpE),rH=el("rect",{x:0,y:0,width:W,height:H},cpH);

/* Kronen-Grundform: leicht unruhiger Kreis, Radius 1 */
let cp="";for(let i=0;i<=36;i++){const a=i/36*Math.PI*2,r=1+.045*Math.sin(a*5+1)+.03*Math.sin(a*9);cp+=(i?"L":"M")+(Math.cos(a)*r).toFixed(3)+" "+(Math.sin(a)*r).toFixed(3)}cp+="Z";
let br="";for(let i=0;i<6;i++){const a=i/6*Math.PI*2+.3;br+=`M${(Math.cos(a)*.16).toFixed(3)} ${(Math.sin(a)*.16).toFixed(3)}L${(Math.cos(a+.15)*.66).toFixed(3)} ${(Math.sin(a+.15)*.66).toFixed(3)}`}

el("rect",{x:0,y:0,width:W,height:H,class:"h-paper"},host);
/* Gebäude */
function blocks(y0,h,cuts){let x=-10;const out=[];cuts.concat([[W+20,W+30]]).forEach(([a,b])=>{out.push([x,a]);x=b});out.forEach(([a,b])=>{
  let xx=a;while(xx<b){const w=Math.min(b-xx,90+rnd()*90);el("rect",{x:xx,y:y0,width:w,height:h,class:"h-bldg"},host);el("rect",{x:xx,y:y0,width:w,height:h,fill:"url(#hz-hatch)"},host);xx+=w}})}
blocks(-2,Y.bN+2,DRIVE_N.map(([a,b])=>[a+2,b-2]));blocks(Y.sS,H-Y.sS+2,DRIVE_S.map(([a,b])=>[a+2,b-2]));
DRIVE_N.concat(DRIVE_S).forEach(([a,b],i)=>el("rect",{x:a+2,y:i<2?0:Y.sS,width:b-a-4,height:Y.bN,class:"h-pave"},host));
/* Gehsteige */
[[Y.bN,Y.sN],[Y.pS,Y.sS]].forEach(([a,b])=>{el("rect",{x:0,y:a,width:W,height:b-a,class:"h-pave"},host);el("rect",{x:0,y:a,width:W,height:b-a,fill:"url(#hz-pave)"},host)});
/* Fahrbahn */
el("rect",{x:0,y:Y.pN,width:W,height:Y.fS-Y.pN,class:"h-asph"},host);
const yc=(Y.pN+Y.fS)/2;el("line",{x1:0,y1:yc,x2:432,y2:yc,class:"h-lane"},host);el("line",{x1:572,y1:yc,x2:W,y2:yc,class:"h-lane"},host);
el("text",{x:502,y:yc+4.5,class:"h-name","text-anchor":"middle"},host).textContent="Beispielstraße";

/* Ebene Heute (rechts vom Scan) */
const gH=el("g",{"clip-path":"url(#hz-cpH)"},host);
[[Y.sN,Y.pN],[Y.fS,Y.pS]].forEach(([a,b])=>el("rect",{x:0,y:a,width:W,height:b-a,class:"h-park"},gH));
for(let x=0;x<=W;x+=55){el("line",{x1:x,y1:Y.sN,x2:x,y2:Y.sN+5,class:"h-tick"},gH);el("line",{x1:x,y1:Y.pS-5,x2:x,y2:Y.pS,class:"h-tick"},gH)}
const cars=["#C9CED1","#8F989E","#2F3A44","#ECECE8","#6E7B86","#ECECE8","#3B5E7E","#B8B2A6","#C9CED1","#9C3B30","#5a6168"];
function park(y,skip){for(let x=6;x<W-40;x+=55){if(skip(x))continue;const c=cars[Math.floor(rnd()*cars.length)],g=el("g",{transform:`translate(${x+3+rnd()*5} ${y})`},gH);
  el("rect",{x:0,y:3,width:44,height:19,rx:5,fill:c,class:"h-car"},g);el("rect",{x:9,y:5,width:8,height:15,rx:2,class:"h-glass"},g);el("rect",{x:30,y:5,width:6,height:15,rx:2,class:"h-glass"},g)}}
park(Y.sN,x=>inDrive(x+22,DRIVE_N)||rnd()<.12);park(Y.fS,x=>inDrive(x+22,DRIVE_S)||OLD.some(t=>Math.abs(x+22-t.x)<40)||rnd()<.12);
OLD.forEach(t=>el("rect",{x:t.x-12.5,y:Y.fS,width:25,height:25,class:"h-pit"},gH));

/* Ebene Entwurf (links vom Scan) */
const gE=el("g",{"clip-path":"url(#hz-cpE)"},host);
[[Y.sN,Y.pN,DRIVE_N],[Y.fS,Y.pS,DRIVE_S]].forEach(([a,b,dr])=>{let x=0;dr.concat([[W,W]]).forEach(([p,q])=>{el("rect",{x,y:a,width:p-x,height:b-a,class:"h-bed"},gE);el("rect",{x,y:a,width:p-x,height:b-a,fill:"url(#hz-bed)"},gE);el("rect",{x:p,y:a,width:q-p,height:b-a,class:"h-park"},gE);x=q})});

/* Bäume */
const shadowG=el("g",{filter:"url(#hz-blur)",class:"h-shadows"},host);
const treeG=el("g",{},host),ringG=el("g",{},host);
function mkTree(t){t.sh=el("ellipse",{class:"h-shadow"},shadowG);t.g=el("g",{class:"h-tree"},treeG);
  el("path",{d:cp,class:"h-crown",transform:`rotate(${t.rot})`,fill:"url(#hz-cg)"},t.g);el("path",{d:br,class:"h-branch",transform:`rotate(${t.rot})`},t.g);el("circle",{r:.07,class:"h-trunk"},t.g);
  t.ring=el("circle",{class:"h-ring"},ringG)}
OLD.forEach(mkTree);NEW.forEach(mkTree);

/* Scanlinie */
const scanG=el("g",{class:"h-scan"},host);el("rect",{x:-90,y:0,width:90,height:H,fill:"url(#hz-sg)"},scanG);
const sg=el("linearGradient",{id:"hz-sg",x1:0,x2:1},defs);el("stop",{offset:0,"stop-color":"var(--h-ring)","stop-opacity":0},sg);el("stop",{offset:1,"stop-color":"var(--h-ring)","stop-opacity":.16},sg);
el("line",{x1:0,y1:0,x2:0,y2:H,class:"h-scanline"},scanG);

/* Nordpfeil und Maßstab */
const ng=el("g",{transform:`translate(${W-40} ${H-38})`,class:"h-north"},host);
el("circle",{r:15,class:"h-northc"},ng);el("path",{d:"M0 -11L6 7L0 3L-6 7Z",class:"h-northa"},ng);
const sb=el("g",{transform:`translate(24 ${H-24})`,class:"h-scale"},host);
el("rect",{x:0,y:-5,width:200,height:5,class:"h-sbw"},sb);el("rect",{x:0,y:-5,width:50,height:5,class:"h-sbk"},sb);el("rect",{x:100,y:-5,width:100,height:5,class:"h-sbk"},sb);
[[0,"0"],[50,"5"],[100,"10"],[200,"20 m"]].forEach(([x,t])=>{const e=el("text",{x,y:-11,class:"h-sbt"},sb);e.textContent=t;if(x)e.setAttribute("text-anchor",x===200?"end":"middle")});

/* ---------- Rechnung aus der Zeichnung ---------- */
const ST=4,pts=[];for(let y=Y.bN+ST/2;y<Y.sS;y+=ST)for(let x=ST/2;x<W;x+=ST)pts.push(x,y);
const NP=pts.length/2;
function ground(x,y,ent){ // [versiegelt 0/1, Abflussbeiwert]
  if(y<Y.sN||y>=Y.pS)return[1,.7];
  if(y>=Y.pN&&y<Y.fS)return[1,.9];
  const north=y<Y.pN;
  if(ent){if(inDrive(x,north?DRIVE_N:DRIVE_S))return[1,.9];return[0,.1]}
  if(!north&&OLD.some(t=>Math.abs(x-t.x)<12.5))return[0,.1];
  return[1,.9]}
const S={scan:0,age:0,mode:"h"};
function radii(){OLD.forEach(t=>t.r=rOld(t,S.age));NEW.forEach(t=>t.r=rNew(t,S.age))}
function calc(){let can=0,seal=0,psi=0;const s=S.scan;
  for(let i=0;i<NP;i++){const x=pts[2*i],y=pts[2*i+1],ent=x<s;const g=ground(x,y,ent);seal+=g[0];psi+=g[1];
    let c=false;for(const t of OLD){const dx=x-t.x,dy=y-t.y,r=ent?t.r:t.rh;if(dx*dx+dy*dy<r*r){c=true;break}}
    if(!c&&ent)for(const t of NEW){if(t.x>s)continue;const dx=x-t.x,dy=y-t.y;if(dx*dx+dy*dy<t.r*t.r){c=true;break}}
    if(c)can++}
  return{can:can/NP*100,seal:seal/NP*100,rain:psi/NP*100}}

/* ---------- Darstellung ---------- */
const $=id=>document.getElementById(id);
const oCan=$("hk"),oSeal=$("hv"),oRain=$("hr"),oBar=$("hkb"),oAge=$("hage"),oAgeV=$("hagev"),bH=$("hmH"),bE=$("hmE");
const fmt=v=>Math.round(v).toLocaleString("de-AT");const tW=document.getElementById("hkw"),tZ=document.getElementById("hkz");
function draw(){radii();const s=S.scan;
  rE.setAttribute("width",Math.max(0,s));rH.setAttribute("x",s);rH.setAttribute("width",Math.max(0,W-s));
  scanG.setAttribute("transform",`translate(${s} 0)`);scanG.style.opacity=(s>0&&s<W)?1:0;
  const all=OLD.concat(NEW);
  all.forEach(t=>{const vis=!t.n||t.x<s,r=(!t.n&&t.x>=s)?t.rh:t.r;
    t.g.style.display=t.sh.style.display=vis?"":"none";if(!vis){t.ring.style.opacity=0;return}
    t.g.setAttribute("transform",`translate(${t.x} ${t.y}) scale(${r})`);
    t.sh.setAttribute("cx",t.x+r*.22);t.sh.setAttribute("cy",t.y+r*.2);t.sh.setAttribute("rx",r*.98);t.sh.setAttribute("ry",r*.9);
    t.ring.setAttribute("cx",t.x);t.ring.setAttribute("cy",t.y);t.ring.setAttribute("r",r+3.5);
    const on=S.rings&&t.x<s;t.ring.style.opacity=on?1:0});
  const v=calc();oCan.textContent=fmt(v.can);oSeal.textContent=fmt(v.seal);oRain.textContent=fmt(v.rain);
  oBar.style.width=Math.min(100,v.can/40*100)+"%";if(tW)tW.classList.toggle("ok",v.can>=20);if(tZ)tZ.classList.toggle("ok",v.can>=25);
  const heute=s<=0;oAge.value=heute?0:S.age;oAgeV.textContent=heute?"–":S.age===0?"gepflanzt":(Math.round(S.age)+(Math.round(S.age)===1?" Jahr":" Jahre"));oAge.closest(".ctl").classList.toggle("off",heute);
  const ent=s>=W;bH.setAttribute("aria-pressed",String(!ent&&s<=0));bE.setAttribute("aria-pressed",String(ent));
  host.setAttribute("aria-label",`Beispielstraße ${ent?"im Entwurf, Bäume "+Math.round(S.age)+" Jahre nach Pflanzung":"heute"}: Kronendeckung ${fmt(v.can)} %, versiegelt ${fmt(v.seal)} %, ${fmt(v.rain)} von 100 Litern Regen fließen in den Kanal.`)}
OLD.forEach(t=>t.rh=t.r0);

/* ---------- Ablauf ---------- */
let raf=null;
const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
function tween(ms,fn,done){const t0=performance.now();const step=now=>{const k=Math.min(1,(now-t0)/ms);fn(k);draw();if(k<1)raf=requestAnimationFrame(step);else{raf=null;done&&done()}};raf=requestAnimationFrame(step)}
function stop(){if(raf)cancelAnimationFrame(raf);raf=null}
function play(){stop();S.scan=0;S.age=0;S.rings=true;draw();
  setTimeout(()=>tween(2300,k=>{S.scan=ease(k)*W},()=>setTimeout(()=>tween(5200,k=>{S.age=40*(1-Math.pow(1-k,1.6))}),350)),700)}
function setMode(e){stop();S.rings=true;S.scan=e?W:0;if(!e)S.age=0;else if(S.age===0)S.age=40;draw()}
bH.onclick=()=>setMode(false);bE.onclick=()=>setMode(true);
oAge.oninput=()=>{stop();S.rings=true;S.scan=W;S.age=+oAge.value;draw()};
const rp=$("hplay");if(rp)rp.onclick=()=>{if(RM){setMode(true);return}play()};

/* Start: einmal abspielen, sobald sichtbar */
if(RM){S.scan=W;S.age=40;S.rings=true;draw()}
else{S.scan=0;S.age=0;S.rings=true;draw();
  const io="IntersectionObserver"in window?new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){io.disconnect();play()}},{threshold:.35}):null;
  if(io)io.observe(host);else play()}
window.__hero={play,setMode,state:S,calc:()=>{radii();return calc()}};
})();
