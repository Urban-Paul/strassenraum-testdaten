# Referenzlauf Version 1.84 mit echten Plänen (05.12.2026)

| Plan | Referenz | Tool (Bäume) | Bemerkung |
| --- | --- | --- | --- |
| Bernardgasse Abschnitt 3 (Wien) | 14 + 1 klein (manuell) | 69 | Texturkronen zerfallen in viele kleine Kreise, Beete werden als Kronen erkannt |
| Bernardgasse Abschnitt 2 (Wien) | 21 + 7 klein + 4 Hof = 34 sichtbar | 34 | Zahl passt, einzelne Beete als Kronen, kleine Gehölze als Bäume |
| Seidengasse Teil 1 (Wien, MA 28) | 10 + 4 Obststräucher | 22 | alle 14 gefunden, 8 falsch (Baumscheiben-Quadrate in Querstraßen, Grünstreifen) |
| Dufourstrasse (Zürich, Planauflage) | 27 amtlich, ca. 36 sichtbar | 39 | Linienkreise (Kronen) nicht erkannt, Treffer sind Stammpunkte und gelb-grüne Schraffur, Überschirmung 3.4 % statt deutlich höher |

Versuch Zusammenführen (merge_exp.py): Kreise, die sich berühren (Abstand < r1+r2), zu einem Kreis zusammenfassen → Abschnitt 3: 69 → 17 (Referenz 15). Mindestradius 0.8 % der Bildbreite → Seidengasse 22 → 14. Vorsicht: Baumhaine mit sich berührenden Kronen (München Ludwigstraße) würden zusammengelegt. Nur Fragmente zusammenfassen (kleiner Kreis < 0.6 × großer oder beide unter Mindestradius) und an München gegenprüfen.
