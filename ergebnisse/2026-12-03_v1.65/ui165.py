from playwright.sync_api import sync_playwright
P="/home/claude/strassenraum-testdaten/plaene/"
U="file:///home/claude/strassenraum_tool/index.html"
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={"width":1440,"height":950}); pg=ctx.new_page()
    pg.route("**/gc.zgo.at/**", lambda r: r.abort()); pg.goto(U)
    pg.set_input_files("#fb", P+"muenchen_ludwigstrasse_2preis_lageplan.png"); pg.wait_for_timeout(6000)
    ur=lambda: pg.evaluate("document.getElementById('urp').textContent")
    print("vorher", ur(), pg.evaluate("metrics().vers"))
    pg.click('#ptb .tb[data-p="p2"]'); pg.wait_for_timeout(300)
    pg.click('.zch[data-z="h"]'); pg.click('#wStart'); pg.wait_for_timeout(200)
    bb=pg.locator("#ov").bounding_box()
    for fx,fy in [(.03,.12),(.16,.1),(.30,.08),(.47,.1),(.62,.1),(.78,.08),(.92,.1),(.5,.9),(.65,.88)]:
        pg.mouse.click(bb["x"]+fx*bb["width"], bb["y"]+fy*bb["height"]); pg.wait_for_timeout(700)
        print((fx,fy), ur(), round(pg.evaluate("metrics().vers"),3))
    pg.locator("#ov").screenshot(path="v165/roofs_marked.png")
    ctx.close(); b.close()
