from playwright.sync_api import sync_playwright
P="/home/claude/strassenraum-testdaten/plaene/"
f1=P+"muenchen_ludwigstrasse_1preis_lageplan.png"
import glob; f2=sorted(glob.glob(P+"muenchen*2*"))[0]
with sync_playwright() as p:
    b=p.chromium.launch()
    for scheme in ["light","dark"]:
        ctx=b.new_context(viewport={"width":1440,"height":950}, color_scheme=scheme); pg=ctx.new_page()
        errs=[]; pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
        pg.route("**/gc.zgo.at/**", lambda r: r.abort())
        pg.goto("file:///home/claude/strassenraum_tool/index.html"); pg.set_input_files("#fb", f1); pg.wait_for_timeout(6000)
        pg.locator("select:visible").first.select_option(index=1); pg.wait_for_timeout(1500)
        pg.screenshot(path=f"v155/{scheme}_1_ohneBestand.png", full_page=True)
        try:
            pg.locator("#bsave").click(); pg.wait_for_timeout(800)
        except Exception as e: print("bsave",e)
        pg.set_input_files("#fb", f2); pg.wait_for_timeout(6000)
        pg.screenshot(path=f"v155/{scheme}_2_mitBestand.png", full_page=True)
        for d in pg.locator(".card details:visible").all():
            try: d.locator("summary").first.click(); pg.wait_for_timeout(200)
            except: pass
        pg.wait_for_timeout(5000)
        pg.screenshot(path=f"v155/{scheme}_3_details.png", full_page=True)
        # amsel intersection with text
        r=pg.evaluate("""()=>{const a=[...document.querySelectorAll('svg,img,div,span')].find(e=>/amsel|bird|vogel/i.test((e.id||'')+' '+(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)));
          if(!a) return 'keine Amsel gefunden'; const ar=a.getBoundingClientRect(); const cs=getComputedStyle(a);
          const hits=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(!n.textContent.trim())continue;const rg=document.createRange();rg.selectNodeContents(n);for(const q of rg.getClientRects()){if(q.right>ar.left&&q.left<ar.right&&q.bottom>ar.top&&q.top<ar.bottom&&!a.contains(n)){hits.push(n.textContent.trim().slice(0,40));break}}}
          return {id:a.id,cls:String(a.className.baseVal||a.className),rect:[ar.left,ar.top,ar.width,ar.height].map(Math.round),vis:cs.visibility,disp:cs.display,op:cs.opacity,hits}}""")
        print(scheme, r); print("errors", errs)
        ctx.close()
    b.close()
