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
