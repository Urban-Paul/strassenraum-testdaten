# Gestaltungsvorschlag 07.12.2026 (Planblatt)

Pauls Auftrag 07.12.2026, 11:41: komplett überarbeitetes Layout als Unterseite des Tools, modern, mit kleiner Animation im Hero, die zum Thema passt und neugierig macht.

- `vorschlag/` → wird 1:1 nach `strassenraum_tool/vorschlag/` kopiert (index.html, fonts/). Live: https://urban-paul.github.io/strassenraum_tool/vorschlag/
- Grundlage: index.html Version 1.93, alle Funktionen unverändert. tests/ui_test.py: 515 von 515 bestanden. real_edit_test.py: OK. Bericht A4 eine Seite.
- `quelle/`: design.css (Tokens und Layout), hero.html, hero.js (Animation), extra.js (Drag & Drop, Sprung zur Arbeitsfläche), build.py (erzeugt vorschlag/index.html aus einer Tool-Version).
- Schrift Fira Sans (OFL), lokal eingebunden, keine Google Fonts mehr. noindex gesetzt.
- Hero: Beispielstraße in der Draufsicht, Scan zeigt den Entwurf, Bäume wachsen 0–40 Jahre, Kronendeckung, Versiegelung und Regenabfluss werden aus der Zeichnung berechnet. Wien bewertet die Überschirmung an etwa 40 Jahre alten Bäumen, darum der Regler.
- Übernahme ins Haupttool erst nach Pauls Freigabe: build.py auf die dann aktuelle index.html anwenden und prüfen.

- 07.12.2026, 18:00: Gestaltung als Version 1.94 ins Tool übernommen (Commit fc0171e). Quelle hier aktualisiert (Hero mit Autos, Velos, zu Fuss Gehenden, Vögeln; Tesla-artiger Aufbau; kein Logo; Kronenplan entfernt; Schweizer Schreibung ss; Karte: Plan über den Kacheln, Kacheln höchstens Stufe 19). Weiterentwicklung ab jetzt direkt in index.html.
