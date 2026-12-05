import sys, json, os
from playwright.sync_api import sync_playwright
# Echte Pläne mit Referenzwerten (Bäume im Projektperimeter / Straßenraum)
REF = {
 "wien_bernardgasse_abschnitt2_gestaltungsplan.png": {"baeume": 21, "klein": 7, "quelle": "manuell gezählt (Gestaltungsplan MA 28/EGKK), ohne 4 Hofbäume"},
 "wien_bernardgasse_abschnitt3_gestaltungsplan.png": {"baeume": 14, "klein": 1, "quelle": "manuell gezählt (Gestaltungsplan MA 28/EGKK)"},
 "wien_seidengasse_praesentationsplan_ma28.png": {"baeume": 10, "klein": 4, "quelle": "manuell gezählt (MA 28 Präsentationsplan 1:200), klein = Obststräucher"},
 "zuerich_dufourstrasse_situation_planauflage.png": {"baeume": 27, "klein": 0, "quelle": "amtlich: Erläuternder Bericht TAZ 15463, Baumbilanz Dufourstrasse 27"},
}
tool = "file:///home/claude/strassenraum_tool/index.html"
base = "/home/claude/strassenraum-testdaten/plaene/"
out = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/erkennungstest/ref"
os.makedirs(out, exist_ok=True)
res = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for f, ref in REF.items():
        pg = b.new_page(viewport={"width": 1400, "height": 1000})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.route("**/gc.zgo.at/**", lambda r: r.abort())
        pg.goto(tool)
        pg.set_input_files("#fb", base + f)
        pg.wait_for_timeout(7000)
        r = pg.evaluate("""()=>{const m=(typeof metrics==='function')?metrics():null;
          return {W, H, trees:(typeof circ!=='undefined'&&circ)?circ.length:null,
           m: m?Object.fromEntries(Object.entries(m).filter(([k,v])=>typeof v==='number').map(([k,v])=>[k,Math.round(v*1000)/1000])):null}}""")
        r["plan"] = f; r["ref"] = ref; r["errors"] = errs[:3]
        r["abw_baeume"] = None if r["trees"] is None else r["trees"] - ref["baeume"]
        name = os.path.splitext(f)[0]
        try:
            pg.mouse.move(2, 2)
            pg.locator("#ov").screenshot(path=f"{out}/{name}_ov.png")
        except Exception as e:
            r["shot"] = str(e)
        res.append(r); print(json.dumps(r, ensure_ascii=False)); sys.stdout.flush()
        pg.close()
    b.close()
json.dump(res, open(f"{out}/ergebnis.json", "w"), ensure_ascii=False, indent=1)
