import math
from playwright.sync_api import sync_playwright
def sun(lat,lon,y,mo,d,hutc):
    # NOAA simplified (independent implementation)
    import datetime
    N=datetime.date(y,mo,d).timetuple().tm_yday
    g=2*math.pi/365*(N-1+(hutc-12)/24)
    eot=229.18*(0.000075+0.001868*math.cos(g)-0.032077*math.sin(g)-0.014615*math.cos(2*g)-0.040849*math.sin(2*g))
    dec=0.006918-0.399912*math.cos(g)+0.070257*math.sin(g)-0.006758*math.cos(2*g)+0.000907*math.sin(2*g)-0.002697*math.cos(3*g)+0.00148*math.sin(3*g)
    tst=hutc*60+eot+4*lon; ha=math.radians(tst/4-180)
    la=math.radians(lat)
    cz=math.sin(la)*math.sin(dec)+math.cos(la)*math.cos(dec)*math.cos(ha); z=math.acos(cz)
    az=math.degrees(math.atan2(math.sin(ha),math.cos(ha)*math.sin(la)-math.tan(dec)*math.cos(la)))+180
    return round(90-math.degrees(z),2),round(az%360,2)
cases=[(48.2082,16.3738,"2026-06-21",15,2),(48.2082,16.3738,"2026-06-21",9,2),(47.3769,8.5417,"2026-12-21",12,1),(48.2082,16.3738,"2026-03-20",12.5,1)]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.route("**/gc.zgo.at/**", lambda r: r.abort())
    pg.goto("file:///home/claude/strassenraum_tool/index.html"); pg.wait_for_timeout(800)
    for la,lo,ds,h,tz in cases:
        t=pg.evaluate("a=>__adv.sun(...a)",[la,lo,ds,h]); y,m,d=map(int,ds.split('-'))
        print(ds,h,"Tool alt/az",round(t['alt'],2),round(t['az'],2)," unabh.",sun(la,lo,y,m,d,h-tz))
    b.close()
