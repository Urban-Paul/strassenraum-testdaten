# Erkennungstest 02.12.2026, Version 1.44

Alle 11 Pläne laden ohne Skriptfehler. Kreise = erkannte Baumkronen. Variante = strengere Zusammenfassung überlappender Kreise (`return d<a.r+.35*q.r` statt `return d<.85*a.r||(q.r<.6*a.r&&d<a.r+.5*q.r)` in detect()).

| Plan | Kreise 1.44 | Kreise Variante | Kronendeckung 1.44 | Variante | Versiegelt 1.44 |
| --- | --- | --- | --- | --- | --- |
| berlin_alice_salomon_platz_1preis_lageplan.png | 87 | 72 | 8.7 % | 8.6 % | 84.5 % |
| berlin_alice_salomon_platz_3preis_lageplan.png | 101 | 84 | 22.6 % | 22.6 % | 69.2 % |
| berlin_lausitzer_platz_1preis_lageplan.png | 132 | 109 | 22.6 % | 22.5 % | 79.1 % |
| berlin_lausitzer_platz_3preis_lageplan.png | 218 | 175 | 24.3 % | 24.0 % | 61.8 % |
| graz_griesplatz_wettbewerb_lageplan.png | 73 | 58 | 10.4 % | 10.3 % | 91.8 % |
| muenchen_ludwigstrasse_1preis_lageplan.png | 72 | 54 | 11.7 % | 11.6 % | 92.7 % |
| muenchen_ludwigstrasse_2preis_lageplan.png | 50 | 40 | 6.8 % | 6.8 % | 95.8 % |
| muenchen_ludwigstrasse_3preis_lageplan.png | 81 | 63 | 10.0 % | 9.9 % | 88.7 % |
| wien_nordwestbahnhof_ausschnitt.png | 89 | 68 | 18.2 % | 18.1 % | 75.4 % |
| wien_nordwestbahnhof_wettbewerb_phase2_projekt1.png | 103 | 82 | 19.1 % | 19.0 % | 79.7 % |
| wien_servitengasse_buergerinfo.png | 56 | 49 | 5.2 % | 5.2 % | 96.5 % |

Befunde:
- Mehrere überlappende Kreise je Krone bei dicht gezeichneten Kronen und Baumhainen. Die Variante reduziert die Kreise um 15 bis 25 %, die Kronendeckung ändert sich um höchstens 0,1 Prozentpunkte.
- Bäume außerhalb des Straßenraums (Höfe, Parks, z. B. Hofgarten bei der Ludwigstraße) werden mitgezählt. Ausschnitt-Werkzeug hilft, Straßenflächen-Erkennung prüfen.
- Graue Bestandsbaum-Symbole (ohne Grün) werden nicht erkannt.
- Versiegelt liegt bei allen Plänen sehr hoch (62 bis 97 %). Prüfen, ob Gebäude oder Umgebung als Straße gezählt werden.

Hauptbefund Straßenfläche (wichtiger als die Kreise):
- Die automatische Straßenfläche umfasst 40 bis 86 % des Bildes. Graue Gebäude (Servitengasse) und Dächer und Höfe (Ludwigstraße) werden als Straße gezählt, siehe *_strassenflaeche_v1.44.jpg.
- Folge: Kronendeckung wird stark unterschätzt, Versiegelung überschätzt. Ohne manuell gesetzte Straßenfläche oder Ausschnitt sind die Werte bei echten Lageplänen nicht belastbar.
