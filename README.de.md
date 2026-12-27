<div align="center">

[English](README.md) · **Deutsch**

# ☀️ Solar-Heimkraftwerk

### Stromausfallsichere Energie für eine Wohnung: Solar, Netz, ein selbst gebauter Lithium-Akku und ein Python-Gehirn, das vorausplant

Entwickelt und gebaut von **[tyr2604-cyber](https://github.com/tyr2604-cyber)**

[![CI](https://github.com/tyr2604-cyber/solar-home-power-system/actions/workflows/ci.yml/badge.svg)](https://github.com/tyr2604-cyber/solar-home-power-system/actions/workflows/ci.yml)
[![Python 3.10 – 3.14](docs/assets/badges/python.svg)](pyproject.toml)
[![35 Unit-Tests + 14 Browsertests](docs/assets/badges/tests.de.svg)](tests)
[![MIT-Lizenz](docs/assets/badges/license.de.svg)](LICENSE)
[![In 3 Haushalten installiert](docs/assets/badges/installed.de.svg)](docs/de/build-log.md)

**[▶ Die Geschichte in 3 Minuten](https://tyr2604-cyber.github.io/solar-home-power-system/?lang=de#film)** · **[🌐 Projekt-Website](https://tyr2604-cyber.github.io/solar-home-power-system/?lang=de)** · **[📐 Hardware](docs/de/hardware.md)** · **[🧠 Software](docs/de/software.md)** · **[🛠 Bautagebuch](docs/de/build-log.md)**

<img src="docs/assets/img/banner.jpg" alt="Solar-Heimkraftwerk von tyr2604-cyber: Fotos der Solarmodule, der Akkuteile, des Kupferbands und eines installierten Wechselrichters" width="900">

</div>

### Fotos vom Aufbau

| | | |
|---|---|---|
| <img src="docs/assets/img/pack-layout.jpg" width="260" alt="Teile der Generation 1: Zellmodule, Isolierplatten, Nickel-Verbinder"><br><sub>Gen 1: Zellen, Isolierung, Nickel</sub> | <img src="docs/assets/img/modules-welded.jpg" width="260" alt="Vierzehn punktgeschweißte Akkumodule"><br><sub>Gen 1: 14 Module, punktgeschweißt</sub> | <img src="docs/assets/img/copper-strip.jpg" width="260" alt="0,30 mm Kupferband im Messschieber"><br><sub>0,30 mm Kupfer für die Strompfade</sub> |
| <img src="docs/assets/img/pouch-cells.jpg" width="260" alt="LG-Pouchzellen in der Transportschale"><br><sub>Gen 2: LG-Pouchzellen</sub> | <img src="docs/assets/img/inverter-b.jpg" width="260" alt="Wechselrichter am Verteilerkasten"><br><sub>Installiert: am Verteiler angeschlossen</sub> | <img src="docs/assets/img/inverter-c.jpg" width="260" alt="Installierter Wechselrichter über dem Sicherungskasten"><br><sub>Installiert: saubere Wandmontage</sub> |

---

## Das Problem

Geplante Stromabschaltungen, mehrmals am Tag. Mal kam das Netz für **vier Stunden** zurück, mal nur für **zwei**. Kühlschrank, Router, Licht, Laptop: alles ging mit aus.

**Ziel:** ein Stromausfall, den man nicht bemerkt. Kein Flackern, kein Neustart, kein Stundenzählen.

## Das Ergebnis

| | |
|---|---|
| ⚡ **keine spürbare Unterbrechung** | der Hybrid-Wechselrichter schaltet in ca. 10 ms auf den Akku um, mit sauberem Sinus |
| 🔋 **bis zu 5 Tage** | Autonomie bei normalem Grundverbrauch, ganz ohne Nachladen |
| 🏠 **3 Installationen** | bei mir zu Hause, in der Wohnung meiner Großmutter, bei einem Bekannten der Familie |
| 🔧 **5 Wechselrichter** | auf eigene Spannungsfenster umgebaut und an Selbstbauer verkauft |
| 🧠 **Python-EMS** | prognostiziert die Laufzeit, schützt eine 3-Tage-Reserve, plant das Laden nach dem Abschaltplan |

## Funktionsweise

```mermaid
flowchart LR
    PV["☀️ Solar-PV<br/>~1,8 kWp"] --> INV
    GRID["🔌 Netz<br/>geplante Fenster"] --> INV
    INV["⚡ Hybrid-Wechselrichter<br/>5 kW · reiner Sinus<br/>umgebautes Spannungsfenster"] --> HOME["🏠 Wohnung"]
    INV <--> BAT["🔋 Li-Ionen-Akku<br/>14S · ~10 kWh"]
    BMS["🛡️ Smart-BMS<br/>stärkere MOSFETs"] --- BAT
    EMS["🧠 Python-EMS"] -. liest / steuert .-> INV
    EMS -. liest .-> BMS
```

1. **Netz an:** Die Wohnung läuft am Netz, der Akku lädt. Die Ladestrategie richtet sich nach der Länge des Netzfensters.
2. **Netz aus:** Der Wechselrichter schaltet in Millisekunden auf den Akku. Das EMS überwacht den Verbrauch und garantiert eine 3-Tage-Reserve für die wichtigen Stromkreise.
3. **Tagsüber:** Solar deckt den Verbrauch und lädt den Akku nach, damit die gespeicherte Energie für die Nacht bleibt.

## Technische Highlights

<table>
<tr><td width="50%" valign="top">

### 🔧 Umbau des Wechselrichters
Serienmäßige Smart-Wechselrichter drosseln die Leistung weit oberhalb des echten Entladeendes eines Li-Ionen-Akkus. Spannungserfassung und Abschaltschwellen wurden umgebaut, das Akkufenster liegt jetzt bei **42–58,8 V**. Jetzt **bestimmt das BMS die Grenzen**, und die volle Leistung steht fast bis zum Ende der Ladung zur Verfügung.

</td><td width="50%" valign="top">

### 🛡️ BMS-Upgrade
Die Serien-MOSFETs der BMS-Platinen wurden von Hand ausgelötet und durch stärkere ersetzt: etwa **1,5-facher Dauerstrom** (≈100 A → ≈150 A) bei geringeren Verlusten und niedrigerer Temperatur.

</td></tr>
<tr><td valign="top">

### 🔋 Zwei Akku-Generationen
**v1:** zylindrische Li-Ionen-Zellen in Haltern, Isolierplatten, Nickel-Verbinder, 14 punktgeschweißte Module (Foto oben).
**v2:** kompakte **LG-Lithium-Polymer-Pouchzellen**, dieselbe Technologiefamilie wie in Smartphones. Sie liefern länger hohen Strom, bleiben kühler und passen in ein viel kleineres Gehäuse.

</td><td valign="top">

### 🔥 Montage ohne Überhitzung
**Punktschweißen** für jede Zellverbindung, **Kupfer + Nickel** auf den Hochstrompfaden, Stecker und Leistungsanschlüsse **mit kurzen, kontrollierten Wärmeimpulsen gelötet**. Die Zelloberfläche kam nie in die Nähe einer gefährlichen Temperatur.

</td></tr>
<tr><td valign="top">

### 🧠 Laufzeitprognose und 3-Tage-Reserve
Das EMS glättet den Verbrauch (EMA, τ ≈ 1 h), prognostiziert Stunden und Tage Laufzeit und teilt den Akku in eine **geschützte 72-Stunden-Reserve** und frei nutzbare Energie. Ein Wasserkocher kann die Reserve nicht aufbrauchen.

</td><td valign="top">

### 📅 Laden nach Abschaltplan
**4-h-Netzfenster → BALANCED:** moderater Strom über das ganze Fenster verteilt, bis 100 %.
**2-h-Fenster → FAST:** maximaler Strom, **Lüfter + Wasserkühlung auf voller Leistung** und **Stopp bei 80 %**, damit die Zellen kühl bleiben.

</td></tr>
</table>

<div align="center">
<img src="docs/assets/img/chart-schedule.png" alt="Simulierter Ladezustand über drei Tage mit 4-h- und 2-h-Netzfenstern" width="860">
<br><sub>Erzeugt mit dem enthaltenen Simulator: <code>python tools/make_charts.py</code></sub>
</div>

## Schnellstart (Software)

```bash
git clone https://github.com/tyr2604-cyber/solar-home-power-system.git && cd solar-home-power-system
pip install -e ".[dev]"        # oder: make install  (inkl. Website-Werkzeuge)

solar-ems status --soc 0.65 --load 180       # Laufzeitprognose
solar-ems plan --soc 0.40 --window 2         # Ladeplan für ein 2-h-Netzfenster
solar-ems simulate --days 7 --csv week.csv   # eine Woche mit Abschaltungen
solar-ems autonomy                           # Tage nur mit dem Akku
make check                                   # ruff, mypy --strict, pytest, ESLint, Playwright
```

## Aufbau des Repositorys

```text
├── src/solar_ems/            typisiertes Energiemanagement-Paket (mypy --strict, py.typed)
│   ├── models.py             Typen für Konfiguration, Zustand, Entscheidung
│   ├── estimator.py          Lastglättung und Laufzeitprognose
│   ├── charging.py           Ladeplaner nach Abschaltplan (BALANCED / FAST / Temperaturgrenzen)
│   ├── discharge.py          Entladebegrenzer mit geschützter 3-Tage-Reserve
│   ├── schedule.py           Modell des Abschaltplans
│   ├── controller.py         EnergyManager: eine Entscheidung pro Takt
│   ├── simulator.py          Simulation von Akku, PV und Haushalt
│   └── __main__.py           solar-ems CLI
├── tests/                    pytest (35 Tests, 98 %+ Abdeckung)
│   └── web/                  Playwright-Browsertests (Desktop + Mobil)
├── docs/                     GitHub-Pages-Website + Dokumentation
│   ├── index.html            statische Scroll-Story-Website (ohne Build-Schritt)
│   ├── assets/css/site.css   Cascade Layers, Design-Tokens
│   ├── assets/js/            ES-Module: main, i18n, ui/*, motion (GSAP erst bei Bedarf)
│   ├── architecture.md       Zusammenspiel der Teile, Performance-Budget
│   ├── adr/                  Architektur-Entscheidungen (ADR)
│   ├── en/  de/              Hardware, Software, Bautagebuch, Sicherheit
│   └── video/                Storyboard (aus den Zeitdaten des Films erzeugt)
├── tools/                    Diagramme, Badges, Vorschaubilder, Film-Pipeline (TTS, Roboter, Renderer, Musik)
├── Makefile                  make check = alles, was die CI prüft
└── .github/workflows/ci.yml  Python 3.10–3.14 + Website-Job
```

## Dokumentation

| | Deutsch | English |
|---|---|---|
| Hardware: Wechselrichter, BMS, Akkus, Kühlung | [hardware.md](docs/de/hardware.md) | [hardware.md](docs/en/hardware.md) |
| Software: Algorithmen und Design | [software.md](docs/de/software.md) | [software.md](docs/en/software.md) |
| Bautagebuch: jeder Schritt der Reihe nach | [build-log.md](docs/de/build-log.md) | [build-log.md](docs/en/build-log.md) |
| Sicherheit: Risiken und Gegenmaßnahmen | [safety.md](docs/de/safety.md) | [safety.md](docs/en/safety.md) |

## Technische Qualität

| | |
|---|---|
| **Python** | `mypy --strict` ohne Fehler · 35 Tests · 98 %+ Abdeckung (CI-Grenze 95 %) · ruff |
| **Website** | ESLint · html-validate · 14 Playwright-Tests auf Desktop und Mobil |
| **Performance** | Lighthouse mobil: 99 Performance · 100 Barrierefreiheit · 100 Best Practices · 100 SEO · CLS 0 |
| **Prozess** | CI bei jedem Push · Pre-commit-Hooks · `make check` · Entscheidungsprotokolle |

## Gezeigte Kompetenzen

`Leistungselektronik` · `Li-Ionen-Akkudesign` · `BMS-Integration` · `SMD-Rework und Löten` · `Punktschweißen` · `Thermomanagement` · `Python` · `Regelalgorithmen` · `Simulation und Tests` · `CI/CD` · `Technische Dokumentation (DE/EN)` · `Arbeit mit echten Kunden`

## Hinweis zu den Zahlen

Die Anlage wurde mehrfach gebaut und hat sich dabei weiterentwickelt. Die Werte in diesem Repository (14S, ~10 kWh, 5 kW, ~1,8 kWp, ≈150 A) beschreiben die **repräsentative Konfiguration der Generation 2**. Die Diagramme stammen aus dem enthaltenen Simulator und sind als simuliert gekennzeichnet. Die Steuerlogik wurde für dieses Repository als sauberes, getestetes Python-Paket neu geschrieben.

> ⚠️ Lithium-Akkus und Netzspannung können tödlich sein. Dieses Projekt dokumentiert eigene Ingenieursarbeit und ist keine Bauanleitung. Siehe [safety.md](docs/de/safety.md).

## Autor

**[tyr2604-cyber](https://github.com/tyr2604-cyber)** hat die Anlage entworfen, den Akku geschweißt, Wechselrichter und BMS-Platinen von Hand umgebaut und die Steuersoftware geschrieben.

<div align="center"><sub>© 2026 <a href="https://github.com/tyr2604-cyber">tyr2604-cyber</a> · <a href="LICENSE">MIT-Lizenz</a> · Gebaut mit Lötkolben, Punktschweißgerät und Python</sub></div>
