[English](../en/build-log.md) · **Deutsch** · [← Zurück zum README](../../README.de.md)

# Bautagebuch

Jeder Schritt, in der Reihenfolge, in der er passiert ist.

| Phase | Was gemacht wurde | Ergebnis |
|---|---|---|
| **1 · Analyse** | Abschaltplan protokolliert und gemessen, was die Wohnung bei Stromausfall wirklich braucht (Kühlschrank, Router, Licht, Geräte) | Grundlast ≈ 75–90 W im Mittel, Spitzen durch Wasserkocher und Mikrowelle |
| **2 · Architektur** | Hybrid-Wechselrichter (PV + Netz + USV in einem), Li-Ionen-Akku der 48-V-Klasse und ein Schutzkonzept rund um das BMS gewählt | Ein integriertes System statt einzelner Ladegeräte und Umschalter |
| **3 · Umbau Wechselrichter** | Spannungserfassung und Schwellen auf ein Fenster von 42–58,8 V abgestimmt | Volle Leistung bis zum fast leeren Akku; das BMS bestimmt die Grenzen |
| **4 · BMS-Upgrade** | Heißluft-Rework: Serien-MOSFETs ausgelötet, stärkere eingesetzt | ≈1,5-facher Dauerstrom, kühler unter Last |
| **5 · Akku v1** | Zellen sortiert, 14 Parallelgruppen in Haltern, Isolierplatten, Nickel-Verbinder | Erster funktionierender Akku (Foto im README) |
| **6 · Schweißen und Löten** | Jede Zelle punktgeschweißt; Kupfer + Nickel auf Hochstrompfaden; Anschlüsse und Balancer-Leitungen mit kurzen Wärmeimpulsen gelötet | Verbindungen mit geringem Widerstand, ohne Wärmeschäden an den Zellen |
| **7 · Inbetriebnahme** | BMS-Konfiguration, Zellausgleich, erste Lade- und Entladetests unter Last | Stabile Umschaltung, kein Gerät startet bei Stromausfall neu |
| **8 · Software** | Python-EMS: Laufzeitprognose, 3-Tage-Reserve, Laden nach Abschaltplan, Kühlungssteuerung | Die Anlage plant ihr Laden selbst nach dem Abschaltplan |
| **9 · Solar** | Monokristalline PV-Module ergänzt | Tagesverbrauch von der Sonne, Akku bleibt für die Nacht |
| **10 · Akku v2** | Umstieg auf kompakte LG-Lithium-Polymer-Pouchzellen | Kleineres Gehäuse, mehr Strom, weniger Wärme |
| **11 · Installationen 2 und 3** | Wohnung der Großmutter, dann bei einem Bekannten der Familie | Vollautomatischer Betrieb durch Laien |
| **12 · Verkauf von Wechselrichtern** | Fünf Wechselrichter für andere Selbstbauer umgebaut, jeweils für deren Akkuspannung | Erste zahlende Kunden |
| **13 · Dieses Repository** | Steuerlogik als getestetes Paket neu geschrieben, Simulator, Doku (DE/EN), Website und Video ergänzt | Reproduzierbare, überprüfbare technische Dokumentation |
