from playwright.sync_api import sync_playwright
P="/home/claude/strassenraum-testdaten/plaene/"
with sync_playwright() as p:
    b=p.chromium.launch()
    for sc in ["light","dark"]:
        pg=b.new_page(viewport={"width":1440,"height":950},color_scheme=sc); pg.route("**/gc.zgo.at/**", lambda r: r.abort()); pg.route("**/tile.openstreetmap.org/**", lambda r: r.abort())
        pg.goto("file:///home/claude/strassenraum_tool/index.html")
        pg.set_input_files("#fb", P+"berlin_lausitzer_platz_1preis_lageplan.png"); pg.wait_for_timeout(6000)
        pg.click("#mA"); pg.wait_for_timeout(1500); pg.evaluate("__adv.setLoc(52.5003,13.4275)")
        pg.evaluate("(()=>{const a=document.getElementById('area');a.value=9000;a.dispatchEvent(new Event('input',{bubbles:true}))})()"); pg.wait_for_timeout(1500)
        pg.mouse.move(2,2)
        pg.evaluate("document.getElementById('aOut').scrollIntoView({block:'center'})"); pg.wait_for_timeout(800)
        pg.screenshot(path=f"/home/claude/erkennungstest/v170/{sc}_adv.png", full_page=True)
        print(sc, pg.inner_text("#aOut")[:300].replace('\n',' | '))
        pg.close()
    b.close()
