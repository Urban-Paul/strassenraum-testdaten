import re,shutil,os
SRC="/home/claude/strassenraum_tool/index.html"; OUT="/home/claude/design/vorschlag/index.html"; D="/home/claude/design/src/"
s=open(SRC,encoding="utf-8").read()
css=open(D+"design.css",encoding="utf-8").read()
hero=open(D+"hero.html",encoding="utf-8").read()
hjs=open(D+"hero.js",encoding="utf-8").read()
xjs=open(D+"extra.js",encoding="utf-8").read() if os.path.exists(D+"extra.js") else ""
# Google Fonts raus, noindex rein
s=re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>','<meta name="robots" content="noindex">',s)
# neues CSS ans Ende des Stylesheets
i=s.find('</style>'); s=s[:i]+"\n"+css+"\n"+s[i:]
# Kopf und Anleitung ersetzen
a=s.find('<main>')+len('<main>'); b=s.find('<section id="sec1">')
assert a>6 and b>a
s=s[:a]+"\n"+hero+"\n"+s[b:]
# Zusatz-Skripte vor </body>
j=s.rfind('</body>')
s=s[:j]+"<script>\n"+hjs+"\n</script>"+("<script>\n"+xjs+"\n</script>" if xjs else "")+s[j:]
open(OUT,"w",encoding="utf-8").write(s)
print("ok",len(s))
