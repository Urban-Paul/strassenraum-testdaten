import json
from playwright.sync_api import sync_playwright
plans={"wien_bernardgasse_abschnitt3_gestaltungsplan.png":14+1,"wien_bernardgasse_abschnitt2_gestaltungsplan.png":34,"wien_seidengasse_praesentationsplan_ma28.png":14,"zuerich_dufourstrasse_situation_planauflage.png":36}
JS="""(k)=>{let C=circ.map(c=>({x:c.x,y:c.y,r:c.r}));let ch=true;
while(ch){ch=false;for(let i=0;i<C.length&&!ch;i++)for(let j=i+1;j<C.length;j++){const a=C[i],b=C[j],d=Math.hypot(a.x-b.x,a.y-b.y);
 if(d<k*(a.r+b.r)){const R=(d+a.r+b.r)/2,t=(R-a.r)/(d||1);const n={x:a.x+(b.x-a.x)*t,y:a.y+(b.y-a.y)*t,r:Math.max(R,a.r,b.r)};if(d+b.r<=a.r){n.x=a.x;n.y=a.y;n.r=a.r}else if(d+a.r<=b.r){n.x=b.x;n.y=b.y;n.r=b.r}
 C.splice(j,1);C.splice(i,1,n);ch=true;break}}}
const mx=Math.max(W,H);const big=C.filter(c=>c.r>=.008*mx);return {vor:circ.length,nach:C.length,nachMin:big.length}}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for f,ref in plans.items():
        pg=b.new_page(viewport={"width":1400,"height":1000});pg.route("**/gc.zgo.at/**",lambda r:r.abort())
        pg.goto("file:///home/claude/strassenraum_tool/index.html");pg.set_input_files("#fb","/home/claude/strassenraum-testdaten/plaene/"+f);pg.wait_for_timeout(7000)
        out={k:pg.evaluate(JS,k) for k in (0.6,0.8,1.0)}
        print(f[:30],"sichtbar",ref,json.dumps(out));pg.close()
    b.close()
