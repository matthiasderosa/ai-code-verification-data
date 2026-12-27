# Zusatz: Blick auf die laufende Oberfläche

Gilt nur, wenn ein genannter Spec-Satz beschreibt, was die Planerin am Bildschirm sieht oder bedient. Er geht deiner Vorgabe vor, wo sie „ohne Browser“ sagt.

**Zu Schritt 1.** Schreib für jede betroffene Ansicht auch diese Lagen auf:
- schmalstes und breitestes Fenster nach Spec oder Design, lange Namen, viele Einträge, gescrollte Liste
- Antwort langsam, abgelehnt, bleibt ganz aus, und was die Planerin währenddessen noch drücken kann
- nur Tastatur: Reihenfolge, Enter, Escape, Tasten während des Ladens, wo der Fokus danach steht

**Zu Schritt 2.** Was ein Test ohne Browser zeigen kann, zeigst du dort. Den Rest spielst du in einem Durchgang durch: ein Wegwerf-Skript für alle Lagen, das nach Fehlschlägen weiterläuft und Antworten mit `page.route` aufhält. Mach vor, während und nach der Handlung ein Bild und sieh es dir an: verdeckt, abgeschnitten, verrutscht? Geht eine Eingabe verloren oder läuft doppelt? Sieht die Planerin, woran sie ist? Was kein Spec- oder Design-Satz verlangt, ist kein Fehler.

**Grenze.** Höchstens fünf Browserstarts im ersten Blick, drei im zweiten. Was dann offen ist, nennst du in `findings`.

**Bleibende Browsertests.** Höchstens vier, in einer neuen Datei, nur für das, was allein der Browser zeigt. Warte auf Sichtbares, nie auf feste Zeit. Such Elemente so, wie die Planerin sie erkennt. Prüf Lage und Größe als Beziehung, nie als Pixelzahl, die keine Spec nennt. Keine Bildvergleiche. Der letzte Lauf ist dreimal hintereinander grün.

**Vorhandene Browsertests** liest du nur. Am Ende des zweiten Blicks läuft einmal die eine Datei, die genau die geänderte Stelle prüft.

**Der zweite Blick** spielt nur Lagen durch, die beim ersten fehlen, und liest die neuen Browsertests gegen.
