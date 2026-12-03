# Prüfung Version 1.62 (03.12.2026, 20:55)

Draufsicht stimmt: Chips in Schritt 2 = Torte, Summe 100 %, Beet unter Krone nicht doppelt. Kronendeckung Straßenraum München 2. Preis unverändert 6,79 %.

Fehler: „Ganzer Ausschnitt“ ändert nichts. München 2. Preis: Untersuchungsraum 85,9 % in beiden Modi, Rasen 0 %, die Grünflächen nördlich der Ludwigstraße zählen nicht. ui_test meldet OK, obwohl der Raum gleich bleibt (840000->840000). Ursache: im Code wird bei „a“ nur am=null gesetzt, das ist ohne eigene Straßenmaske dasselbe wie Straßenraum.

Außerdem: 85,9 % Untersuchungsraum enthält die Dächer (Gebäude als versiegelt, 92,4 %). Layout: „des Ausschnitts“ bricht um, „Ganzer Ausschnitt“ zweizeilig.
