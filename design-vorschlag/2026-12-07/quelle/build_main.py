"""Baut die neue Gestaltung in index.html des Tools ein (Quelle: index.html Version 1.93 aus git)."""
import re,subprocess,sys
REPO="/home/claude/strassenraum_tool"; D="/home/claude/design/src/"
BASE=sys.argv[1] if len(sys.argv)>1 else "0d731bc"
s=subprocess.run(["git","-C",REPO,"show",f"{BASE}:index.html"],capture_output=True,text=True,check=True).stdout
css=open(D+"design.css",encoding="utf-8").read()
hero=open(D+"hero.html",encoding="utf-8").read()
hjs=open(D+"hero.js",encoding="utf-8").read(); xjs=open(D+"extra.js",encoding="utf-8").read()
n0=len(s)
# Google Fonts raus (Schrift liegt jetzt lokal in fonts/)
s,k=re.subn(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>\n?','',s); assert k==1
# Version
s,k=re.subn(r'const VER="1\.93"','const VER="1.94"',s); assert k==1,k
# Gestaltung ans Ende des Stylesheets, plus Kartenfix: Plan und Schatten über den Kacheln
fix="\n/* Advanced: Plan und Schatten liegen über den Kartenkacheln (Kacheln haben z-index = Zoomstufe) */\n.adv-map #aPl,.adv-map #aSh{z-index:30}\n"
i=s.find('</style>'); s=s[:i]+"\n"+css+fix+s[i:]
# Kopf und Anleitung durch Hero ersetzen
a=s.find('<main>')+len('<main>'); b=s.find('<section id="sec1">'); assert a>6 and b>a
s=s[:a]+"\n"+hero+"\n"+s[b:]
# Kronenplan entfällt (Eingabe bleibt versteckt, weil das Skript sie anspricht)
s,k=re.subn(r'<label class="opt"><b>Kronenplan</b>.*?</label>\s*','',s,flags=re.S); assert k==1,k
s=s.replace('<input type="number" id="area"','<input type="number" id="area"',1)
s=s.replace('</section>\n<section id="work">','<input type="file" id="fk" accept="image/*" hidden><span id="fkn" hidden></span></section>\n<section id="work">',1)
assert 'id="fk"' in s
# Karte: OSM liefert Kacheln nur bis Stufe 19, darüber vergrössert dargestellt; Fehlermeldung, wenn Kacheln nicht laden
old='const zf=loc.z,zi=Math.round(zf);'
assert s.count(old)==1; s=s.replace(old,'const zf=loc.z,zi=Math.min(19,Math.round(zf));')
old='if(t.z!==Math.round(loc.z)){t.i.remove();TL.delete(k)}'
assert s.count(old)==1; s=s.replace(old,'if(t.z!==Math.min(19,Math.round(loc.z))){t.i.remove();TL.delete(k)}')
old='i.onload=()=>{i.style.opacity=1};'
assert s.count(old)==1; s=s.replace(old,'i.onload=()=>{i.style.opacity=1;window.__tileOk=(window.__tileOk||0)+1;const n=document.getElementById("aTileErr");if(n)n.hidden=true};i.onerror=()=>{window.__tileErr=(window.__tileErr||0)+1;if(!window.__tileOk&&window.__tileErr>3){const n=document.getElementById("aTileErr");if(n)n.hidden=false}};')
old='<div class="at">© OpenStreetMap-Mitwirkende</div>'
assert s.count(old)==1; s=s.replace(old,old+'<p class="tile-err" id="aTileErr" hidden>Kartenkacheln laden nicht. Internetverbindung oder Blocker prüfen.</p>')
# Skripte
j=s.rfind('</body>'); s=s[:j]+"<script>\n"+hjs+"\n</script><script>\n"+xjs+"\n</script>"+s[j:]
# Schweizer Rechtschreibung
s=s.replace("ß","ss")
open(REPO+"/index.html","w",encoding="utf-8").write(s)
print("ok",n0,"->",len(s))
