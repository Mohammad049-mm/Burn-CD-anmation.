![Vorschau](screenshot.png)




# Modern Optical Burn Transfer (Old-Style Animation)

Eine moderne, flüssige Python-Animation im Old-Design, inspiriert von der klassischen Software-Burning-Transfer-Animation. Weiße Dokumente schweben im ruhigen Laufwerkstempo von einem modernen Display zu einer schillernden CD/DVD und lösen beim Eintauchen einen leuchtenden Energie-Impuls aus.

## Features

* **Modernes macOS-Design:** Minimalistisches Aluminium-Display mit abgerundeten Ecken, Farbverlauf-Wallpaper und Dock.
* **Dynamische Datei-Animation:** Weiße Dokumente wachsen beim Abheben heran, neigen sich sanft entlang der Flugbahn und schrumpfen im Zentrum der Disc.
* **Irisierende Disc & Effekte:** Mehrfarbige Lichtreflexe, rotierende Glanzkegel, Leuchtschweif-Partikel und eine rote Ripple-Welle beim Auftreffen einer Datei.
* **Retina-Kantenglättung:** 2x Supersampling sorgt für gestochen scharfe Kreise und Rundungen ohne Treppeneffekte.

## Voraussetzungen

* **Python 3.10** oder neuer
* **Pygame** oder **Pygame-CE**

## Installation

Installiere die benötigte Bibliothek über das Terminal (empfohlen für aktuelle Python-Versionen und Linux/Fedora):

```bash
pip install pygame-ce --user
```

## Verwendung

1. Speichere den Python-Code als `neso.py`.
2. Starte das Skript über VS Code oder direkt im Terminal:

```bash
python neso.py
```

## Anpassung

Im Code lassen sich zentrale Parameter leicht verändern:
* **Geschwindigkeit:** Passe den Wert `t += 0.0042` in der Hauptschleife an (kleiner = langsamer, größer = schneller).
* **Fenstergröße:** Ändere `WIDTH, HEIGHT = 1040, 280` am Anfang der Datei.
* **Kantenglättung:** `SCALE_AA = 2` steuert das Supersampling (`1` für maximale Performance, `2` für glatte Kanten).


