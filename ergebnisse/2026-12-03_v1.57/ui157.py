from playwright.sync_api import sync_playwright
import glob
P="/home/claude/strassenraum-testdaten/plaene/"
fs=sorted(glob.glob(P+"muenchen*"))[:3]; print(fs)
U="file:///home/claude/strassenraum_tool/index.html"
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={"width":1440,"height":950}); pg=ctx.new_page()
    errs=[]; pg.on("console", lambda m: errs.append(m.text) if m.type=="error" and "ERR_FAILED" not in m.text else None)
    pg.route("**/gc.zgo.at/**", lambda r: r.abort())
    pg.goto(U)
    for i,f in enumerate(fs):
        pg.set_input_files("#fb", f); pg.wait_for_timeout(6000)
        if i==0:
            pg.locator("select:visible").first.select_option(index=1); pg.wait_for_timeout(1000)
        try: pg.locator("#cadd").click(); pg.wait_for_timeout(800)
        except Exception as e: print("cadd",e)
    pg.wait_for_timeout(2000)
    pg.screenshot(path="v157/desk_vergleich.png", full_page=True)
    bb=pg.evaluate("()=>{const e=document.querySelector('#cadd');let c=e;for(let i=0;i<4&&c.parentElement;i++)c=c.parentElement;const r=c.getBoundingClientRect();return [r.x,r.y+scrollY,r.width,r.height]}")
    print("cmp box",bb)
    pg.emulate_media(media="print"); pg.pdf(path="v157/bericht.pdf", format="A4", print_background=True); pg.emulate_media(media="screen")
    print("errors",errs)
    ctx.close()
    ctx=b.new_context(viewport={"width":390,"height":844}, device_scale_factor=2, color_scheme="dark"); pg=ctx.new_page()
    pg.route("**/gc.zgo.at/**", lambda r: r.abort()); pg.goto(U)
    pg.set_input_files("#fb", fs[0]); pg.wait_for_timeout(6000)
    pg.locator("select:visible").first.select_option(index=1); pg.wait_for_timeout(1000)
    pg.locator("#bsave").click(); pg.wait_for_timeout(500)
    pg.set_input_files("#fb", fs[1]); pg.wait_for_timeout(6000)
    pg.locator("#k1").scroll_into_view_if_needed(); pg.wait_for_timeout(3000)
    pg.screenshot(path="v157/m390_karten.png", full_page=True)
    print("scrollW", pg.evaluate("document.documentElement.scrollWidth"))
    ctx.close(); b.close()
