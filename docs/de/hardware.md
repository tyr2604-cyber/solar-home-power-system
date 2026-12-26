[English](../en/hardware.md) · **Deutsch** · [← Zurück zum README](../../README.de.md)

# Hardware

## Systemübersicht

| Baustein | Repräsentative Konfiguration (Generation 2) | Warum |
|---|---|---|
| Wechselrichter | 5 kW Hybrid (MPPT + Netzladegerät + USV), reiner Sinus, ~10 ms Umschaltung | Ein Gerät für PV, Netzladen und Notstrom. Sauberer Sinus für Kühlschrank, Router und PC |
| Akku | 14S Li-Ionen (NMC), 51,8 V nominal, 42–58,8 V, ~200 Ah ≈ 10,4 kWh | Passt zur 48-V-Wechselrichterklasse und nutzt energiedichte Li-Ionen-Zellen |
| BMS | 14S Smart-BMS, MOSFETs aufgerüstet (≈100 A → ≈150 A Dauerstrom) | Schutz auf Zellebene und genug Strom für die volle Wechselrichterleistung |
| PV | ~1,8 kWp monokristalline Module | Deckt den Tagesverbrauch und lädt den Akku |
| Kühlung | Lüfter + Wasserkühlkreislauf, gesteuert vom EMS | Nur beim Schnellladen in kurzen Netzfenstern nötig |
| Steuerung | Python-EMS (dieses Repository) | Laufzeitprognose, 3-Tage-Reserve, Laden nach Abschaltplan |

<img src="../assets/img/inverter-c.jpg" alt="Ein installierter Hybrid-Wechselrichter über dem Sicherungskasten" width="260" align="right">

## 1. Wechselrichter: Umbau des Spannungsfensters

**Das Problem.** Serien-Smart-Wechselrichter sind auf Spannungskurven von Blei- oder LiFePO₄-Akkus abgestimmt. Mit einem 14S-NMC-Akku beginnen sie bei etwa 48 V zu **drosseln**, lange bevor der Akku bei 42 V wirklich leer ist. Ein Drittel der gespeicherten Energie war praktisch nur mit reduzierter Leistung nutzbar, und der Wechselrichter statt des Akkus entschied, wann es dunkel wird.

**Der Umbau.**
- Die Spannungserfassung und die Unterspannungsschwellen wurden in der Hardware auf ein **niedrigeres Fenster (42–58,8 V)** abgestimmt.
- Die Abschaltung des Wechselrichters liegt jetzt unter der des BMS. So **schützt das BMS die Zellen**, und es kennt die einzelnen Zellspannungen.
- Ergebnis: **volle Nennleistung bis der Akku fast leer ist**, ohne künstliche Drosselung.

Derselbe Umbau wurde später an **fünf weiteren Wechselrichtern** für andere Selbstbauer gemacht, jeweils angepasst an die Spannung ihres Akkus.

## 2. BMS: stärkere MOSFETs

Das BMS schaltet den gesamten Akkustrom über eine Reihe von MOSFETs. Auf den Serienplatinen waren sie der Engpass: Unter hoher Last wurden sie heiß, und das BMS begrenzte den Strom.

- Serien-MOSFETs **von Hand ausgelötet** (Heißluft, Flussmittel, kontrolliertes Vorheizen, damit die Platine nicht delaminiert).
- Ersetzt durch Bauteile mit **niedrigerem R<sub>DS(on)</sub> und höherem Nennstrom**.
- Ergebnis: etwa **1,5-facher Dauerstrom** (≈100 A → ≈150 A), weniger Wärme bei gleicher Last, keine BMS-Grenze unterhalb der Wechselrichterleistung.

## 3. Akku Generation 1: zylindrische Zellen

<img src="../assets/img/pack-layout.jpg" alt="Teile der Generation 1: Zellmodule in Haltern, Isolierplatten, Nickel-Verbinder" width="400"> <img src="../assets/img/modules-welded.jpg" alt="Derselbe Akku nach dem Punktschweißen: 14 Module" width="400">

- Zylindrische Li-Ionen-Zellen in Kunststoffhaltern, aufgeteilt in **14 Parallelgruppen → 14S**
- **Isolierplatten** (gelb, Glas-Epoxid) zwischen Zellpolen und Verbindern
- **Gelochte Nickel-Verbinder**, auf jede Zelle punktgeschweißt
- Erkenntnis: funktioniert gut, aber groß, viele Schweißpunkte, und die Zellen erwärmen sich bei hohem Dauerstrom

## 4. Akku Generation 2: LG-Pouchzellen

- **LG-Lithium-Polymer-Pouchzellen**, dieselbe Technologiefamilie wie Smartphone-Akkus, aber im Großformat
- Flache Zellen lassen sich dicht stapeln, das Gehäuse ist bei gleicher Energie **viel kleiner**
- Große Ableiter und kurze Strompfade: **lange hoher Strom**, mit weniger Erwärmung als 18650- oder 21700-Zellen
- Die Zellen sind in einem Rahmen gleichmäßig verspannt

<img src="../assets/img/pouch-cells.jpg" alt="Lithium-Polymer-Pouchzellen in der Transportschale" width="320">

## 5. Verbindungstechnik: Punktschweißen, Kupfer + Nickel, Löten

| Verbindung | Verfahren | Warum |
|---|---|---|
| Zelle ↔ Verbinder | **Punktschweißen** | Strom nur für Millisekunden, kaum Wärme erreicht die Zelle |
| Hochstrompfade | **Kupfer + Nickel** im Verbund (0,30 mm Kupferband) | Kupfer leitet den Strom, Nickel lässt sich gut schweißen |
| Stecker, Leistungsanschlüsse, Balancer-Leitungen | **Löten** mit kurzen Wärmeimpulsen, gutem Flussmittel, großer Spitze | nie eine Zelle direkt erhitzen: eine heiße Zelle altert oder gast aus |

## 6. Thermomanagement

- **Passiv** im Normalbetrieb: Der Akku erwärmt sich bei üblicher Last kaum
- **Lüfter** beim Laden über etwa 60 % des Balanced-Stroms
- **Lüfter + Wasserkühlung auf Maximum** im FAST-Lademodus (kurze Netzfenster)
- Laden **pausiert über 45 °C** und ist **unter 0 °C gesperrt** (siehe [Software](software.md))

## 7. Installationen

| # | Wo | Hinweise |
|---|---|---|
| 1 | eigene Wohnung | erster Aufbau, Prototyp für alle späteren Änderungen |
| 2 | Wohnung der Großmutter | vollautomatisch, keine Bedienung nötig |
| 3 | Bekannter der Familie | auf Anfrage gebaut, nachdem er Anlage Nr. 1 gesehen hatte |
| +5 | umgebaute Wechselrichter | an Selbstbauer verkauft, jeweils auf deren Akkuspannung abgestimmt |
