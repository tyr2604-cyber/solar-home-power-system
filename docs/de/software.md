[English](../en/software.md) · **Deutsch** · [← Zurück zum README](../../README.de.md)

# Software: das Energiemanagement

`src/solar_ems` ist ein kleines Python-Paket ohne externe Abhängigkeiten. Jeder Regeltakt erhält einen Messwert-Schnappschuss (`SystemState`) und liefert eine `Decision` an die Hardware: Lademodus, Ladestrom, Ziel-Ladezustand, Kühlstufe, Entladegrenze und ob nicht wichtige Stromkreise abgeworfen werden.

```text
SystemState ──► EnergyManager.tick() ──► Decision
                 │
                 ├─ LoadEstimator      Last glätten, Laufzeit prognostizieren
                 ├─ plan_charge()      Netz an: BALANCED / FAST / IDLE wählen
                 └─ DischargeGovernor  Netz aus: 3-Tage-Reserve schützen
```

## 1. Laufzeitprognose (`estimator.py`)

Kurze Spitzen (Wasserkocher, Mikrowelle) dürfen die Prognose nicht springen lassen. Die Last wird mit einem exponentiellen gleitenden Mittelwert mit etwa einer Stunde Zeitkonstante geglättet:

```
avg ← avg + (1 − e^(−Δt/τ)) · (last − avg)        τ ≈ 1 h
laufzeit_h = (SoC − reserve) · E_akku · η_wr / (avg_last − PV)
```

Das Ergebnis wird als `4 d 21 h` angezeigt und wird „unbegrenzt“, wenn die Sonne den Verbrauch deckt.

## 2. Die 3-Tage-Reserve (`discharge.py`)

Der Akku wird in zwei virtuelle Teile geteilt:

| Teil | Größe | Wofür |
|---|---|---|
| **geschützte Reserve** | `kritische_last × 72 h / η` (≈ 7 kWh bei 90 W) | Kühlschrank, Router, Licht: immer |
| **freie Energie** | alles darüber | alles, bis zur Hardwaregrenze |

Solange freie Energie da ist, bekommen große Verbraucher volle Leistung. Geht sie zur Neige, sinkt die Leistungsgrenze **gleitend** auf die kritische Spitzenlast, und nicht wichtige Stromkreise werden abgeworfen. Eine Lastspitze kann die **Drei-Tage-Reserve also nie angreifen**.

## 3. Laden nach Abschaltplan (`charging.py`)

Der Abschaltplan wird im Voraus veröffentlicht, daher kennt das EMS die **volle Länge** des aktuellen Netzfensters:

| Fenster | Modus | Strom | Ziel | Kühlung |
|---|---|---|---|---|
| ≥ 2,5 h | **BALANCED** | gerade genug, um im Fenster fertig zu werden (≤ 0,3 C) | 100 % | passiv / Lüfter |
| < 2,5 h | **FAST** | maximal (0,5 C) | **80 %** | **Lüfter + Wasser, max.** |

Warum Stopp bei 80 % im FAST-Modus? Die letzten 20 % einer Li-Ionen-Ladung sind die langsame Konstantspannungsphase und erzeugen die meiste Wärme. In einem kurzen Fenster ist es besser, sicher 80 % zu erreichen, als die Zellen für 100 % zu überhitzen.

Temperaturregeln gelten in jedem Modus: Drosselung ab 35 °C, **Pause bei 45 °C**, **kein Laden unter 0 °C**.

> Ein Fehler, den der Simulator gefunden hat: Die erste Version wählte die Strategie nach der *Restzeit* im Fenster. Am Ende eines 4-h-Fensters sah das wie ein „kurzes Fenster“ aus, und es wurde auf FAST umgeschaltet. Die Korrektur nutzt die volle Fensterlänge aus dem Plan, ein Regressionstest sichert sie ab (`test_strategy_uses_full_window_not_time_left`).

## 4. Simulator (`simulator.py`)

Minutengenaues Modell von Akku, PV (sinusförmiger Tag, realistischer Abschlag), einem synthetischen Wohnungsverbrauch (Kühlschrank-Taktung, Licht, Geräte, Wasserkocher-Spitzen, zufällige Spitzen) und dem Netzplan. Verwendet für:

- die Diagramme der Dokumentation (`tools/make_charts.py`)
- Regressionstests, zum Beispiel *„eine Woche mit Abschaltungen ohne Sonne bringt den Akku nie unter die Reserve“*
- die Autonomie-Angabe: **4,9 Tage** bei ~75 W Grundlast ohne Netz und ohne Sonne

## 5. Qualität

- 35 pytest-Tests mit 99 % Zeilenabdeckung: Physik, Ladestrategie, Temperaturgrenzen, Entladebegrenzer, Abschaltplan, Kommandozeile, ganze Wochen
- `mypy --strict` ohne Fehler, das Paket liefert `py.typed` mit
- 14 Playwright-Browsertests für die Website (Desktop + Mobil)
- `ruff`-Lint (pyflakes, bugbear, pyupgrade, isort)
- GitHub-Actions-CI unter Python 3.10, 3.11 und 3.12
- Typisierte Dataclasses, keine Laufzeitabhängigkeiten
