[English](../en/safety.md) · **Deutsch** · [← Zurück zum README](../../README.de.md)

# Sicherheit

> Dies dokumentiert eigene Ingenieursarbeit und ist **keine Bauanleitung**. Lithium-Akkus speichern genug Energie für Brände, die sehr schwer zu löschen sind, und Wechselrichter arbeiten mit Netzspannung. Arbeiten an der Hausinstallation müssen den örtlichen Vorschriften entsprechen und sind oft Elektrofachkräften vorbehalten.

| Risiko | Wie es in diesem Projekt behandelt wird |
|---|---|
| Überhitzung der Zellen bei der Montage | Punktschweißen statt Löten an Zellen; Löten nur an Anschlüssen, mit kurzen Impulsen |
| Über- / Tiefentladung | Zellgenaue BMS-Abschaltung; Wechselrichter-Abschaltung *unter* der des BMS, damit das BMS zuerst reagiert; 8 % Planungsreserve im EMS |
| Überstrom | aufgerüstete BMS-MOSFETs, über der Wechselrichterleistung ausgelegt; abgesichertes Hauptkabel |
| Wärme beim Schnellladen | FAST-Modus nur in kurzen Fenstern, Ladegrenze 80 %, Lüfter + Wasserkühlung auf Maximum, Drosselung ab 35 °C, Pause bei 45 °C |
| Laden bei Kälte | Laden unter 0 °C gesperrt (Lithium-Plating) |
| Kurzschlüsse bei der Montage | isoliertes Werkzeug, Isolierplatten zwischen Zellpolen und Verbindern, Aufbau mit offenem Hauptpfad |
| Mechanische Belastung der Pouchzellen | Zellen in einem Rahmen gleichmäßig verspannt, keine scharfen Kanten |
