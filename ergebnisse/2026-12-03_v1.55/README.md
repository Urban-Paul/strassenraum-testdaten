# Prüfung Version 1.55 (03.12.2026, 15:15)

tests/ui_test.py: BESTANDEN. Eigene Sichtprüfung mit München Ludwigstraße 1. Preis (Bestand) und 2. Preis (Entwurf), hell und dunkel, Details aufgeklappt.

Behoben: linke Spalte oben ausgerichtet; Amsel sitzt über den Karten und überdeckt keinen Text (Textknoten-Schnitt geprüft, auch nach Aufklappen); Flächentyp-Name neben Chips; Bullet Graphs für Kühlung, Regen, Natur; ein Hinweis „Bestand speichern“.

Offen:
1. Lärmkarte ohne Aussage bleibt volle Karte („Keine Pegeländerung eingestellt“). Als schlanke Zeile oder ausblenden.
2. Natur-Karte hat große Leerfläche zwischen Bewertung und Details (Karte wird gestreckt).
3. Kühlung nennt den Bestand nicht in der Zeile (Regen und Natur tun es). Grauer Geisterbalken nirgends erklärt: einmal kurz im Hinweis oder als Tooltip.
4. Regenwasser: keine Orientierung, ob niedrig gut ist. Belegte Referenz (z. B. unversiegelt nach DIN 1986-100) als Marke, sonst nur Richtung im ⓘ.
5. ui_test.py prüft die Amsel weiter nicht („nicht prüfbar“). Textknoten-Schnitt aus ui155.py übernehmen.
