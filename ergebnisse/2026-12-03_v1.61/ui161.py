from playwright.sync_api import sync_playwright
import glob
P="/home/claude/strassenraum-testdaten/plaene/"
f1=P+"muenchen_ludwigstrasse_1preis_lageplan.png"; f2=sorted(glob.glob(P+"muenchen*2preis*"))[0]
U="file:///home/claude/strassenraum_tool/index.html"
with sync_playwright() as p:
    b=p.chromium.launch()
    for sc in ["light","dark"]:
        ctx=b.new_context(viewport={"width":1440,"height":950},color_scheme=sc); pg=ctx.new_page()
        errs=[]; pg.on("console", lambda m: errs.append(m.text) if m.type=="error" and "ERR_" not in m.text else None)
        pg.route("**/gc.zgo.at/**", lambda r: r.abort()); pg.route("**/tile.openstreetmap.org/**", lambda r: r.abort())
        pg.goto(U); pg.wait_for_timeout(800); pg.screenshot(path=f"v161/{sc}_top.png")
        pg.set_input_files("#fb", f1); pg.wait_for_timeout(6000)
        pg.locator("select:visible").first.select_option(index=1); pg.wait_for_timeout(800)
        pg.locator("#bsave").click(); pg.wait_for_timeout(400)
        pg.set_input_files("#fb", f2); pg.wait_for_timeout(6000)
        m=pg.evaluate("metrics()"); print(sc,"metrics",{k:round(v,4) for k,v in m.items()})
        pg.locator("#ov").scroll_into_view_if_needed(); pg.wait_for_timeout(400)
        pg.locator("#ov").screenshot(path=f"v161/{sc}_plan.png")
        pg.locator("#k1").scroll_into_view_if_needed(); pg.wait_for_timeout(3500)
        pg.screenshot(path=f"v161/{sc}_results.png", full_page=True)
        # Advanced
        sw=pg.locator("[data-mode='adv'], .msw button:has-text('Advanced'), button:has-text('Advanced')").first
        sw.click(); pg.wait_for_timeout(1500); pg.evaluate("window.scrollTo(0,0)")
        pg.screenshot(path=f"v161/{sc}_adv.png", full_page=True)
        print(sc,"errors",errs); ctx.close()
    b.close()
