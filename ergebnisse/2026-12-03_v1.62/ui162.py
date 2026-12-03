from playwright.sync_api import sync_playwright
import glob,re
P="/home/claude/strassenraum-testdaten/plaene/"
fs=[sorted(glob.glob(P+"muenchen*2preis*"))[0], P+"wien_servitengasse.png" if glob.glob(P+"wien_servitengasse*") else sorted(glob.glob(P+"*serviten*"))[0]]
U="file:///home/claude/strassenraum_tool/index.html"
def rd(pg):
    chips=pg.evaluate("[...document.querySelectorAll('#vchips small[data-k]')].map(e=>[e.dataset.k,e.textContent])")
    leg=pg.evaluate("[...document.querySelectorAll('.pl li')].map(e=>e.innerText.replace(/\\s+/g,' '))")
    ur=pg.evaluate("document.getElementById('urp').textContent")
    m=pg.evaluate("metrics()")
    return chips,leg,ur,round(m['ue']*100,2)
with sync_playwright() as p:
    b=p.chromium.launch()
    for sc in ["light","dark"]:
        ctx=b.new_context(viewport={"width":1440,"height":950},color_scheme=sc); pg=ctx.new_page()
        errs=[]; pg.on("console", lambda m: errs.append(m.text) if m.type=="error" and "ERR_" not in m.text else None)
        pg.route("**/gc.zgo.at/**", lambda r: r.abort())
        pg.goto(U)
        for f in fs:
            pg.set_input_files("#fb", f); pg.wait_for_timeout(6000)
            print(sc, f.split('/')[-1]); print(" S", rd(pg))
            pg.click("#urA"); pg.wait_for_timeout(1500); print(" A", rd(pg))
            pg.locator("#work").screenshot(path=f"v162/{sc}_{f.split('/')[-1][:12]}_A.png")
            pg.click("#urS"); pg.wait_for_timeout(1500)
            pg.locator("#work").screenshot(path=f"v162/{sc}_{f.split('/')[-1][:12]}_S.png")
        pg.locator("#k1").scroll_into_view_if_needed(); pg.wait_for_timeout(3000)
        pg.screenshot(path=f"v162/{sc}_results.png", full_page=True)
        print(sc,"errors",errs); ctx.close()
    b.close()
