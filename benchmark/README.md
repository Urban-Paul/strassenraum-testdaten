# Benchmark mit synthetischen Plänen (Wahrheit bekannt)

Stand 04.12.2026, Version 1.69. Eigene, generierte Pläne (kein Urheberrecht Dritter, dürfen auch ins öffentliche Repo).

- `gen.py` erzeugt 20 Pläne in 4 Stilen (A flache grüne Kronen, B nur Kronenumriss, C bunt, D halbtransparent), je 5 Varianten, mit Wahrheit: Straßenmaske (`*_street.npy`) und Kronen (`*_crown.npy`). Aufruf: `python3 gen.py` (schreibt `plans/`).
- `run.py` lädt jeden Plan ins Tool (Playwright, index.html lokal), liest `metrics()`, `circ`, `LAST.A` und vergleicht.

## Ergebnis Version 1.69 (Mittel je Stil)

| Stil | Kronendeckung wahr | Tool | Tool-Kreise mit wahrer Straßenmaske | Untersuchungsraum Tool | wahr | Kronen-IoU |
|---|---|---|---|---|---|---|
| A flach grün | 17,7 % | 4,4 % | 2,9 % | 92,9 % | 24,8 % | 0,12 |
| B nur Umriss | 17,7 % | 0 % | 0 % | 27,1 % | 24,8 % | 0,00 |
| C bunt | 17,7 % | 6,4 % | 8,3 % | 92,9 % | 24,8 % | 0,40 |
| D halbtransparent | 17,7 % | 6,8 % | 12,1 % | 92,9 % | 24,8 % | 0,61 |

Befund:
1. Untersuchungsraum: Gebäude zählen als versiegelte Straße (93 % statt 25 %). Das verdünnt die Kronendeckung etwa um den Faktor 3,7.
2. Flache mittelgrüne Kronen (122,170,98) werden nicht als Baum eingestuft (Palette: keine Kategorie „b“), es entstehen nur kleine Kreise an Stammpunkten und Kreisketten an Umrissen (probe_ov.png).
3. Kronen nur als Umriss (häufig in Lageplänen) werden gar nicht erkannt.
4. Halbtransparente Kronen am besten (IoU 0,61), aber auch dort zu wenig.

Grenzen: Synthetische Pläne sind einfacher als echte Wettbewerbspläne (keine Schatten, Texturen, Möblierung). Sie messen, ob die Methode bekannte Grundfälle trifft.

## Ergebnis Version 1.72 (04.12.2026, 16:00, nachgemessen)

| Stil | wahr | Tool 1.69 | Tool 1.72 | Kreise mit wahrer Maske 1.69 → 1.72 | Kronen-IoU 1.69 → 1.72 |
|---|---|---|---|---|---|
| A flach grün | 17,7 % | 4,4 % | 8,0 % | 2,9 → 13,1 % | 0,12 → 0,73 |
| B nur Umriss | 17,7 % | 0 % | 17,3 % | 0 → 17,2 % | 0,00 → 0,94 |
| C bunt | 17,7 % | 6,4 % | 7,0 % | 8,3 → 8,3 % | 0,40 → 0,49 |
| D halbtransparent | 17,7 % | 6,8 % | 6,8 % | 12,1 → 12,1 % | 0,61 → 0,61 |

Kronen deutlich besser. Restfehler bei A, C, D fast ganz durch den Untersuchungsraum (Gebäude, 93 % statt 25 %). B ist gut, weil dort Gebäude weiß sind und nicht als Straße zählen.

## Erweiterung auf 8 Stile (05.12.2026, 12:20, Version 1.78)

Neu: E mit Kronenschatten, F dunkler Plan, G mit Textur/Rauschen, H in Farben nach Wiener MA-28-CAD-Richtlinie (Gebäude hellorange, Gehsteig grau, Bäume nur als dunkelgrüner Kreis). Bild: styles2.png.

| Stil | Kronendeckung wahr | Tool | Kreise mit wahrer Straßenmaske | Untersuchungsraum Tool (wahr ~25 %) | Kronen-IoU |
|---|---|---|---|---|---|
| E Schatten | 17,7 % | 8,3 % | 13,6 % | 93,1 % | 0,73 |
| F dunkel | 17,7 % | 5,7 % | 3,5 % | 99,9 % | 0,31 |
| G Textur | 17,7 % | 6,6 % | 13,8 % | 95,3 % | 0,75 |
| H MA 28 | 17,7 % | 1,2 % | 1,9 % | 92,1 % | 0,08 |

H: Kronen nur als Umriss wie B, aber die Ringsuche greift nicht, weil sie nur bei weniger als 3 erkannten Kronen läuft und hier Fehlkreise gefunden werden. F: dunkler Hintergrund wird als Straße genommen (99,9 %).

## Farben anlernen (Version 1.78), nachgemessen an den neuen Stilen E–G (05.12.2026, 12:40)

Kronenfarbe an Plan _0 angelernt, auf _1 bis _4 angewendet (train_efg.py), mittlere Kronen-IoU:

| Stil | Automatik | angelernt |
|---|---|---|
| E Schatten | 0,73 | 0,93 |
| F dunkel | 0,33 | 0,95 |
| G Textur | 0,75 | 0,93 |

Zusammen mit dem Lauf (A 0,73→0,93, C 0,49→0,93, D 0,60→0,78): Anlernen bringt in jedem Stil mit gefüllten Kronen deutlich mehr. Offen: H (nur Ringe, MA 28) und B, dort trägt die Kronenfarbe nicht.
