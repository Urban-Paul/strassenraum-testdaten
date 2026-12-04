from playwright.sync_api import sync_playwright
P="/home/claude/strassenraum-testdaten/plaene/"
U="file:///home/claude/strassenraum_tool/index.html"
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={"width":1440,"height":950}); pg=ctx.new_page()
    pg.route("**/gc.zgo.at/**", lambda r: r.abort()); pg.goto(U)
    for t in [500,1000,1500]:
        pg.wait_for_timeout(t if t==500 else 1000 if t==1000 else 1500)
        pg.screenshot(path=f"v168/start_{t}.png", clip={"x":0,"y":0,"width":1440,"height":560})
    pg.set_input_files("#fb", P+"muenchen_ludwigstrasse_1preis_lageplan.png"); pg.wait_for_timeout(6000)
    pg.locator("select:visible").first.select_option(index=1); pg.wait_for_timeout(800)
    pg.locator("#bsave").click(); pg.wait_for_timeout(300)
    pg.set_input_files("#fb", P+"berlin_lausitzer_platz_1preis_lageplan.png"); pg.wait_for_timeout(6000)
    pg.evaluate("document.querySelector('.resgrid').scrollIntoView()"); pg.wait_for_timeout(3500)
    pg.locator(".resgrid").screenshot(path="v168/light_res.png")
    pg.wait_for_timeout(2000)
    pg.emulate_media(media="print"); pg.pdf(path="v168/bericht.pdf", format="A4", print_background=True)
    ctx.close()
    ctx=b.new_context(viewport={"width":1440,"height":950},color_scheme="dark"); pg=ctx.new_page()
    pg.route("**/gc.zgo.at/**", lambda r: r.abort()); pg.goto(U)
    pg.set_input_files("#fb", P+"berlin_lausitzer_platz_1preis_lageplan.png"); pg.wait_for_timeout(6000)
    pg.evaluate("document.querySelector('.resgrid').scrollIntoView()"); pg.wait_for_timeout(3500)
    pg.locator(".resgrid").screenshot(path="v168/dark_res.png")
    ctx.close(); b.close()
