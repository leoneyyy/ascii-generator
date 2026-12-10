# ASCII-Konverter

Ein Python-Skript, das Bilder in ASCII-Art umwandelt: Jeder Pixel wird je nach Helligkeit zu einem Textzeichen.

```
 ..::--==++**##%%@@
 dunkel  →  hell
```

Ein Lernprojekt: Ich baue den Konverter Schritt für Schritt selbst, um Bildverarbeitung mit Python zu verstehen.

## Funktionen

- Bild laden (PNG, JPG)
- Umwandlung in Graustufen
- Verkleinern unter Beibehaltung des Seitenverhältnisses
- Korrektur für die Zeichenform (Zeichen sind etwa doppelt so hoch wie breit)
- Ausgabe als ASCII-Art im Terminal

## Voraussetzungen

- Python 3
- [Pillow](https://pypi.org/project/pillow/): Bilder laden und bearbeiten
- [NumPy](https://numpy.org/): Pixel als Array verarbeiten

```bash
pip install pillow numpy
```

## Benutzung

1. Ein Bild als `test.png` in den Projektordner legen
2. Skript starten:

```bash
python ascii.py
```

Die ASCII-Art erscheint im Terminal. Ist das Bild zu breit, das Terminal-Fenster vergrößern oder rauszoomen.

**Einstellen lässt sich:**
- `neueBreite`: Anzahl der Zeichen pro Zeile (z. B. 40 für grob, 150 für fein)
- Der Korrekturfaktor `0.5`: je nach Terminal-Schrift 0.45–0.55, falls das Bild gestreckt oder gestaucht wirkt

## So funktioniert es

1. **Graustufen:** Das Bild wird in Graustufen umgewandelt. Jeder Pixel hat dann eine Helligkeit von 0 (schwarz) bis 255 (weiß).
2. **Verkleinern:** Ein Pixel wird später zu einem Zeichen, deshalb wird das Bild auf z. B. 80 Pixel Breite verkleinert. Die Höhe ergibt sich aus dem Seitenverhältnis (Höhe ÷ Breite) und wird halbiert, weil Zeichen etwa doppelt so hoch wie breit sind.
3. **Helligkeit → Zeichen:** Die Helligkeit wird in einen Anteil von 0 bis 1 umgerechnet und auf die Länge der Zeichenliste übertragen. Dunkle Pixel werden zu Leerzeichen oder `.`, helle zu `#` oder `@`.
4. **Ausgabe:** Die Zeichen werden Zeile für Zeile zusammengesetzt und ausgegeben.

## Geplant

- [ ] Umrechnung mit NumPy statt Schleifen (schneller)
- [ ] Farbige ASCII-Art
- [ ] Ergebnis als Bild speichern statt nur im Terminal
- [ ] Videos Frame für Frame umwandeln (OpenCV)
- [ ] Web-Oberfläche mit Streamlit (Upload, Regler, Download)
- [ ] VHS-/Retro-Look

## Was ich dabei gelernt habe

- Bilder als Arrays: NumPy speichert `(Höhe, Breite)`, Pillow arbeitet mit `(Breite, Höhe)`
- Werte von einem Bereich in einen anderen umrechnen (teilen und malnehmen statt Modulo)
- `int()` schneidet ab, `round()` rundet, und das macht einen sichtbaren Unterschied
- Verschachtelte Schleifen und Einrückung in Python
- `.gitignore`, damit Test- und Ausgabebilder nicht im Repo landen
