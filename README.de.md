<div align="center">

[English](README.md) | **Deutsch**

<a href="https://tyr2604-cyber.github.io/solar-home-power-system/de/"><img src="docs/assets/img/banner.jpg" alt="Ein beleuchtetes Wohnzimmer in einer dunklen Stadt, versorgt von der Heimspeicher-Anlage von tyr2604-cyber. 3D-Rendering" width="900"></a>

# Solarstation für zu Hause

**Eine Speicheranlage, die in etwa 10 Millisekunden übernimmt und eine Wohnung bis zu fünf Tage versorgt.**<br>
Entworfen, geschweißt und programmiert von [tyr2604-cyber](https://github.com/tyr2604-cyber). In drei Haushalten in Betrieb.

[![CI](https://github.com/tyr2604-cyber/solar-home-power-system/actions/workflows/ci.yml/badge.svg)](https://github.com/tyr2604-cyber/solar-home-power-system/actions/workflows/ci.yml)
[![Python 3.10 – 3.14](docs/assets/badges/python.svg)](pyproject.toml)
[![Unit- und Browsertests](docs/assets/badges/tests.de.svg)](tests)
[![MIT-Lizenz](docs/assets/badges/license.de.svg)](LICENSE)
[![In 3 Haushalten installiert](docs/assets/badges/installed.de.svg)](docs/de/build-log.md)

[**Website öffnen**](https://tyr2604-cyber.github.io/solar-home-power-system/de/) | [**Eigene Anlage planen**](https://tyr2604-cyber.github.io/solar-home-power-system/de/#planner) | [**Film ansehen, 3 Min.**](https://tyr2604-cyber.github.io/solar-home-power-system/de/#film)

</div>

## Warum es das Projekt gibt

Der Strom fiel nach Plan aus, mehrmals am Tag. Manchmal kam das Netz für **vier Stunden** zurück, manchmal nur für **zwei**. Das Ziel war einfach: Zu Hause soll es niemand merken.

| Ziel | Ergebnis |
|---|---|
| Keine Unterbrechung | Der Wechselrichter schaltet in etwa **10 ms** auf den Akku, mit sauberer Sinusspannung |
| Drei Tage Reserve | **72 Stunden** für die wichtigen Stromkreise bleiben geschützt, bis zu **5 Tage** bei normaler Grundlast ganz ohne Laden |
| Laden in jedem Zeitfenster | Das Programm wählt Strom, Kühlung und Ladeziel nach der **Länge des Netzfensters** |
| Nutzen für andere | In **3 Haushalten** installiert (bei mir, bei meiner Großmutter, bei einem Bekannten der Familie), **5 umgebaute Wechselrichter** an Selbstbauer verkauft |

Veröffentlicht ist es für drei Gruppen: für Menschen mit Stromausfällen, die eine Anlage **abschätzen** wollen, für Selbstbauer, die die **Entscheidungen dahinter** sehen wollen, und für Entwickler, die die **Steuerlogik weiterverwenden** wollen.

## Das Innere des Akkus

<div align="center">
<img src="docs/assets/img/battery-exploded.webp" alt="Der Akku öffnet sich: Deckel, BMS, Kupferverbinder, Nickelplatten, Isolierplatten, Zellen und Kühlplatte. 3D-Rendering" width="640">
<br><sub>3D-Rendering, in Blender nach den Fotos unten gebaut: <a href="tools/render">tools/render</a></sub>
</div>

| Schicht | Aufgabe |
|---|---|
| **BMS** | Überwacht alle 14 Zellgruppen. Ich habe seine Transistoren (MOSFETs) von Hand ausgelötet und durch stärkere ersetzt: Aus etwa 100 A wurden etwa **150 A** Dauerstrom |
| **Kupfer und Nickel** | 0,30 mm Kupferband führt den Strom, Nickel darauf ergibt saubere Schweißpunkte |
| **Isolierplatten** | Halten das Metall von den Zellrändern fern |
| **Zellen** | 14 Gruppen in Reihe, 51,8 V, etwa 10 kWh |
| **Kühlung** | Lüfter und Wasserkreislauf, volle Leistung nur beim Schnellladen |

## Die echte Anlage

| | | | |
|---|---|---|---|
| <img src="docs/assets/img/pack-layout.jpg" width="210" alt="Zellmodule in schwarzen Haltern, gelbe Isolierplatten und Nickelplatten"><br><sub>Generation 1, Teile ausgelegt</sub> | <img src="docs/assets/img/modules-welded.jpg" width="210" alt="Vierzehn punktgeschweißte Module"><br><sub>14 Module nach dem Punktschweißen</sub> | <img src="docs/assets/img/copper-strip.jpg" width="210" alt="Kupferband im Messschieber, Anzeige 0,30 mm"><br><sub>0,30 mm Kupferband</sub> | <img src="docs/assets/img/pouch-cells.jpg" width="210" alt="Zwei LG-Pouchzellen in einer Schale"><br><sub>Generation 2, LG-Pouchzellen</sub> |
| <img src="docs/assets/img/inverter-c.jpg" width="210" alt="Wechselrichter über dem Sicherungskasten"><br><sub>Fertige Installation</sub> | <img src="docs/assets/img/inverter-b.jpg" width="210" alt="Offener Hybrid-Wechselrichter mit Verkabelung"><br><sub>An den Verteiler angeschlossen</sub> | <img src="docs/assets/img/inverter-a.jpg" width="210" alt="Wechselrichter bei der Inbetriebnahme"><br><sub>Bei der Inbetriebnahme</sub> | <img src="docs/assets/img/panels.jpg" width="210" alt="Stapel Solarmodule vor der Montage"><br><sub>Module vor der Montage</sub> |

Das sind meine eigenen Fotos. Alles, was am Computer erzeugt wurde, ist als „3D-Rendering“ gekennzeichnet.

## Vier Probleme, vier Entscheidungen

| Problem | Was ich gemacht habe | Wirkung |
|---|---|---|
| Serienmäßige Wechselrichter drosseln ab etwa 48 V, lange bevor ein 14S-Akku leer ist | Spannungserfassung und Schwellen auf **42 bis 58,8 V** umgebaut | Das BMS bestimmt die Grenzen, volle Leistung bis fast leer |
| Das BMS überhitzte bei hoher Last | Serien-MOSFETs durch stärkere ersetzt | Etwa **1,5-facher** Dauerstrom, weniger Wärme |
| Der Akku aus Rundzellen war groß und wurde warm | Wechsel auf **LG-Lithium-Polymer-Pouchzellen**, die Technologiefamilie aus Smartphones | Länger hoher Strom, kühler, viel kleineres Gehäuse |
| Zwei Stunden Netz reichen nicht für sanftes Laden | Ladeplaner programmiert, der den Abschaltplan kennt | 4 h: moderater Strom bis 100 %. 2 h: maximaler Strom, **Lüfter und Wasserkühlung auf voller Leistung, Stopp bei 80 %** |

Die Zellen wurden **punktgeschweißt**, nie gelötet. Stecker und Leistungsanschlüsse wurden mit kurzer, kontrollierter Wärme gelötet, denn eine überhitzte Lithiumzelle ist genau das, was Akkus zerstört. Mehr dazu in [safety.md](docs/de/safety.md).

## So funktioniert es

```mermaid
flowchart LR
    PV["Solarmodule<br/>etwa 1,8 kWp"] --> INV
    GRID["Netz<br/>nach Zeitplan"] --> INV
    INV["Hybrid-Wechselrichter<br/>5 kW, reiner Sinus"] --> HOME["Wohnung"]
    INV <--> BAT["Akku 14S<br/>etwa 10 kWh"]
    BMS["BMS<br/>stärkere MOSFETs"] --- BAT
    EMS["Python-Programm"] -. steuert .-> INV
    EMS -. liest .-> BMS
```

<div align="center">
<img src="docs/assets/img/chart-schedule.png" alt="Simulierter Ladezustand über drei Tage mit Netzfenstern von vier und zwei Stunden" width="820">
<br><sub>Simuliert mit diesem Repository: <code>python tools/make_charts.py</code></sub>
</div>

## Benutzen

**Ohne Installation:** den [Planer](https://tyr2604-cyber.github.io/solar-home-power-system/de/#planner) öffnen, Verbrauch, Akku und Abschaltplan einstellen und den Link teilen.

**Als Programm:**

```bash
git clone https://github.com/tyr2604-cyber/solar-home-power-system.git
cd solar-home-power-system
pip install -e .

solar-ems status --soc 0.65 --load 180       # Wie lange reicht der Akku?
solar-ems plan --soc 0.40 --window 2         # Wie in zwei Stunden laden?
solar-ems simulate --days 7 --csv week.csv   # eine Woche mit Ausfällen, Minute für Minute
solar-ems autonomy                           # Tage nur mit dem Akku
```

**Als Bibliothek:** [examples](examples) zeigt einen Regelschritt. Das Paket hat keine Abhängigkeiten und spricht nie selbst mit der Hardware: Ein eigener Treiber übergibt die Messwerte und führt die Entscheidung aus.

## Inhalt des Repositorys

| Pfad | Inhalt |
|---|---|
| [`src/solar_ems`](src/solar_ems) | Python-Paket: Lastglättung, Laufzeitprognose, 72-Stunden-Reserve, Ladeplaner, Simulator, Kommandozeile |
| [`tests`](tests) | Unit-Tests, Abgleich des Browser-Planers mit Python, Browsertests |
| [`site`](site), [`docs`](docs) | Quelltext der Website und die erzeugten statischen Seiten auf Englisch und Deutsch |
| [`tools`](tools) | Blender-Szenen, Film-Pipeline, Diagramme, Badges |

## Dokumentation

| | Deutsch | English |
|---|---|---|
| Hardware: Wechselrichter, BMS, Akkus, Kühlung | [hardware.md](docs/de/hardware.md) | [hardware.md](docs/en/hardware.md) |
| Software: Algorithmen und Aufbau | [software.md](docs/de/software.md) | [software.md](docs/en/software.md) |
| Bautagebuch, Schritt für Schritt | [build-log.md](docs/de/build-log.md) | [build-log.md](docs/en/build-log.md) |
| Sicherheit: Risiken und Gegenmaßnahmen | [safety.md](docs/de/safety.md) | [safety.md](docs/en/safety.md) |
| Architektur, Entscheidungen, Storyboard | | [architecture.md](docs/architecture.md), [adr](docs/adr), [storyboard.md](docs/video/storyboard.md) |

## Qualität

- **Python:** `mypy --strict`, ruff, mindestens 95 % Testabdeckung, geprüft mit Python 3.10 bis 3.14
- **Website:** kein Framework, keine Anfragen an Dritte. Lighthouse auf dem Smartphone: 100 für Leistung, Barrierefreiheit, Best Practices und SEO, etwa 90 KB für den ersten Bildschirm
- **Browsertests** auf Desktop und Smartphone: keine Konsolenfehler, kein Text außerhalb des Bildschirms ab 320 px, lesbar ohne JavaScript
- `make check` führt alles aus, was auch die CI prüft

## Gezeigte Fähigkeiten

Leistungselektronik, Lithium-Akkubau, BMS-Integration, SMD-Rework und Löten, Punktschweißen, Thermomanagement, Python, Regelalgorithmen, Simulation und Tests, CI, Webentwicklung, technische Dokumentation auf Deutsch und Englisch, Arbeit für echte Nutzer.

## Zu den Zahlen

Die Anlage wurde mehrmals gebaut und immer weiterentwickelt. Die Werte hier (14S, etwa 10 kWh, 5 kW, etwa 1,8 kWp, etwa 150 A) beschreiben die **repräsentative Konfiguration der zweiten Generation**. Die Diagramme stammen aus dem enthaltenen Simulator und sind als simuliert gekennzeichnet. Die Steuerlogik wurde für dieses Repository als sauberes, getestetes Paket neu geschrieben.

> [!WARNING]
> Lithium-Akkus und Netzspannung können tödlich sein. Dieses Projekt dokumentiert eigene Ingenieursarbeit und ist keine Bauanleitung.

## Ersteller

**[tyr2604-cyber](https://github.com/tyr2604-cyber)** hat die Anlage entworfen, den Akku geschweißt, Wechselrichter und BMS-Platinen von Hand umgebaut und die Software geschrieben. Fragen sind in den [Issues](https://github.com/tyr2604-cyber/solar-home-power-system/issues) willkommen.

Code: [MIT-Lizenz](LICENSE). Bilder und Modelle: [Quellen](docs/assets/CREDITS.md).
