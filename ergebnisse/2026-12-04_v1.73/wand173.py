import json,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
U="file:///home/claude/strassenraum_tool/index.html"
B="/home/claude/bench/plans/"
def run(pg,f,clicks,tag,truth=None):
    pg.set_input_files("#fb", f); pg.wait_for_timeout(5500)
    W,H=pg.evaluate("[W,H]")
    before=(pg.evaluate("document.getElementById('urp').textContent"),round(100*pg.evaluate("metrics().ue"),1))
    if not pg.locator('#sWand').is_visible(): pg.click('#ptb .tb[data-p="p3"]'); pg.wait_for_timeout(300)
    pg.click('#sWand'); pg.wait_for_timeout(200)
    print('  wand aktiv', pg.evaluate("document.getElementById('sWand').className"), pg.evaluate("document.getElementById('sWand').getAttribute('aria-pressed')"))
    bb=pg.locator("#ov").bounding_box()
    for fx,fy in clicks:
        pg.mouse.click(bb["x"]+fx*bb["width"], bb["y"]+fy*bb["height"]); pg.wait_for_timeout(900)
    print('  stE',pg.evaluate("typeof stE!=='undefined'?stE.length:'-'"))
    after=(pg.evaluate("document.getElementById('urp').textContent"),round(100*pg.evaluate("metrics().ue"),1))
    pg.mouse.move(2,2); pg.wait_for_timeout(300)
    pg.locator("#ov").screenshot(path=f"/home/claude/erkennungstest/v173/{tag}.png")
    print(tag,"vorher",before,"nachher",after,"wahr",truth)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1440,"height":950}); pg.route("**/gc.zgo.at/**", lambda r: r.abort()); pg.goto(U)
    for st in ["A_flach_0","C_bunt_0","D_transp_0"]:
        t=json.load(open(B+st+".json"))
        # Fahrbahn horizontal, Gehsteig oben/unten, Fahrbahn vertikal, Gehsteig vertikal
        run(pg,B+st+".png",[(.1,.5),(.5,.42),(.5,.6),(.55,.1),(.52,.9)],st,(round(100*t['street_px']/(1400*900),1),round(100*t['kd'],1)))
    run(pg,"/home/claude/strassenraum-testdaten/plaene/muenchen_ludwigstrasse_2preis_lageplan.png",[(.5,.5),(.15,.5),(.85,.5)],"muenchen2")
    b.close()
