/** Deutsche Texte. Die Schlüssel entsprechen den `data-i18n`-Attributen in index.html. */
export default {
  meta: {
    title: "Solar-Heimkraftwerk: stromausfallsichere Energie, selbst gebaut",
    play: "Video abspielen",
  },
  "nav.story": "Geschichte", "nav.build": "Aufbau", "nav.film": "Film", "nav.software": "Software", "nav.results": "Ergebnisse", "nav.creator": "Entwickler",
  "brand": "Solar-Kraftwerk", "skip": "Zum Inhalt springen",

  "hero.kicker": "Solar · Netz · Selbst gebauter Akku · Python",
  "hero.l1": "Der Strom fällt aus.", "hero.l2": "Niemand merkt es.",
  "hero.text": "Ein Heimkraftwerk, von Grund auf selbst gebaut: Es schaltet in etwa 10 ms auf den Akku um, plant das Laden nach dem Abschaltplan und hält Kühlschrank, Router und Licht bis zu fünf Tage am Laufen.",
  "hero.watch": "Den 3-Minuten-Film ansehen", "hero.scroll": "Geschichte scrollen",
  "by": "Entwickelt und gebaut von",
  "chip.1": "~10 ms Umschaltung", "chip.2": "bis zu 5 Tage mit Akku", "chip.3": "3 Haushalte", "chip.4": "5 Wechselrichter verkauft",

  "word.title": "14 Module. Jede Zelle von Hand geschweißt.",
  "word.text": "Akku Generation 1, montiert: Nickel-Verbinder auf jede Zelle punktgeschweißt, Glas-Epoxid-Isolierung zwischen den Reihen.",

  "story.kicker": "01 · Das Problem",
  "story.text": "Geplante Abschaltungen, mehrmals am Tag. Mal kam das Netz für vier Stunden zurück, mal nur für zwei. Das Ziel war einfach: eine Wohnung, in der ein Stromausfall kein Ereignis ist.",
  "story.accent": ["Abschaltungen,", "Ereignis"],

  "marquee": ["Punktschweißen", "BMS-Umbau", "Wechselrichter-Abstimmung", "Python-EMS", "Temperaturregelung", "3 Haushalte versorgt"],

  "numbers.title": "Die wichtigsten Zahlen",
  "n1.title": "Vom Netz auf den Akku. Ohne Flackern.", "n1.text": "Ein Hybrid-Wechselrichter mit sauberem Sinus übernimmt in etwa zehn Millisekunden. Router starten nicht neu, Uhren laufen einfach weiter.",
  "n2.unit": "Tage", "n2.title": "Nur mit dem Akku.", "n2.text": "Etwa zehn Kilowattstunden halten die wichtigen Stromkreise bis zu fünf Tage am Laufen, ganz ohne Nachladen.",
  "n3.value": "1,5", "n3.title": "Mehr Strom durch das BMS.", "n3.text": "Serien-MOSFETs von Hand ausgelötet und durch stärkere ersetzt: von etwa 100 A auf etwa 150 A Dauerstrom.",
  "n4.unit": "Haushalte", "n4.title": "Gebaut, installiert, läuft.", "n4.text": "Meine Wohnung, die meiner Großmutter und die eines Bekannten der Familie. Dazu fünf umgebaute Wechselrichter für andere Selbstbauer.",

  "arch.kicker": "02 · Architektur", "arch.title": "Ein Gerät verbindet alles.",
  "arch.text": "Ein Hybrid-Wechselrichter verbindet Solar, Netz, Akku und Wohnung. Das BMS schützt jede Zelle. Ein Python-Energiemanager entscheidet, wie geladen und wie viel abgegeben wird.",
  "arch.hint": "Wischen, um das ganze Schema zu sehen →",
  "d.pv": "Solar-PV", "d.grid": "Netz", "d.gridsub": "geplante Fenster", "d.inv": "Wechselrichter", "d.invsub": "5 kW · reiner Sinus", "d.bat": "Akku + BMS", "d.home": "Wohnung", "d.homesub": "alle Stromkreise", "d.emssub": "Prognose · Steuerung",
  "s1.title": "Netz an", "s1.text": "Die Wohnung läuft am Netz. Der Akku lädt, und die Fensterlänge wählt die Strategie.",
  "s2.title": "Netz aus", "s2.text": "Der Wechselrichter schaltet in ca. 10 ms auf den Akku. Der Energiemanager schützt eine 3-Tage-Reserve.",
  "s3.title": "Tagsüber", "s3.text": "Die Sonne trägt den Verbrauch und lädt nach, damit die Energie für die Nacht bleibt.",

  "build.kicker": "03 · Der Aufbau", "build.title": "Jeder Schritt, von der Zelle bis zur Wohnung.", "build.hint": "Weiter scrollen (oder wischen) durch den Aufbau →",
  "c1.title": "Zellen, Isolierung, Nickel", "c1.text": "Generation 1 vor der Montage: Zellmodule in Haltern, Isolierplatten aus Glas-Epoxid und gelochte Nickel-Verbinder, ein Satz pro Modul.",
  "c2.title": "14 Module, punktgeschweißt", "c2.text": "Jede Zelle punktgeschweißt: Strom für wenige Millisekunden, kaum Wärme in der Zelle. 14 Parallelgruppen in Reihe ergeben 14S, 42–58,8 V.",
  "c3.title": "Kupfer + Nickel für den Strom", "c3.text": "0,30 mm Kupferband auf den Hochstrompfaden, Nickel darüber für saubere Schweißpunkte. Anschlüsse mit kurzen, kontrollierten Impulsen gelötet.",
  "c4.title": "Umbau des Wechselrichters", "c4.text": "Serien-Wechselrichter drosseln ab etwa 48 V, lange bevor ein 14S-Akku leer ist. Spannungserfassung und Schwellen wurden neu abgestimmt, damit das BMS die Grenzen setzt.",
  "ch.stock": "Serie: drosselt ab 48 V", "ch.mod": "umgebaut: volle Leistung bis 42 V",
  "art.bms": "14S SMART-BMS · 8 × MOSFET ERSETZT", "art.amps": "≈100 A → ≈150 A DAUERSTROM",
  "c5.title": "BMS-Upgrade", "c5.text": "Heißluft-Rework: Serien-MOSFETs raus, stärkere mit geringem Widerstand rein. Etwa 1,5-facher Dauerstrom, kühler unter Last.",
  "c6.title": "Generation 2: LG-Pouchzellen", "c6.text": "Flache Lithium-Polymer-Zellen, dieselbe Familie wie Smartphone-Akkus. Stundenlang hoher Strom, kühler als 18650 / 21700, ein viel kleineres Gehäuse.",
  "c7.title": "Solar obendrauf", "c7.text": "Die Module tragen den Tagesverbrauch und laden den Akku nach, damit die Energie für die Nacht bleibt.",
  "c8.title": "Verkabelt und in Betrieb", "c8.text": "Sicherungen, Verkabelung, BMS-Einrichtung, Zellausgleich und Lasttests. Dann der echte Test: der nächste Stromausfall.",
  "c9.text": "Geräte neu gestartet während eines Ausfalls.",

  "film.kicker": "04 · Der Film", "film.title": "Das ist Volt. Er erklärt alles in 3 Minuten.",
  "film.lang": "Englischer Sprecher · englische Untertitel", "film.dl": "1080p-Datei ↓", "film.sb": "Storyboard, Sekunde für Sekunde →",

  "did.kicker": "05 · Was ich gemacht habe",
  "r1.title": "Umbau Wechselrichter", "r1.text": "Das Akku-Spannungsfenster auf 42–58,8 V abgestimmt, damit das BMS die Grenzen bestimmt und die volle Leistung bis zum Ende bleibt. An meinem Gerät und fünf weiteren für andere Selbstbauer.",
  "r2.title": "BMS & Strompfade", "r2.text": "MOSFETs von Hand getauscht für etwa 1,5-fachen Dauerstrom; Kupfer + Nickel auf den Hochstrompfaden; Anschlüsse gelötet, ohne eine einzige Zelle zu erhitzen.",
  "r3.title": "Akku-Entwicklung", "r3.text": "Zwei Generationen: 14S zylindrische Zellen, Modul für Modul punktgeschweißt, dann kompakte LG-Pouchzellen, die in einem viel kleineren Gehäuse kühler laufen.",
  "r4.title": "Python-Energiemanager", "r4.text": "Laufzeitprognose, eine geschützte 72-Stunden-Reserve und Laden nach dem Abschaltplan. 35 Unit-Tests mit 99 % Abdeckung, strikte Typisierung, CI, ein Simulator und eine Kommandozeile.",

  "sw.kicker": "06 · Software", "sw.title": "Ein Python-Gehirn, das den Abschaltplan kennt.",
  "sw.text": "In jedem Takt prognostiziert es die Laufzeit, schützt eine 3-Tage-Reserve und wählt die Ladestrategie nach der Länge des nächsten Netzfensters.",
  "m.b.w": "4-Stunden-Netzfenster", "m.b.text": "Moderater Strom über das ganze Fenster. Die Zellen bleiben kühl, Laden bis 100 %.",
  "m.f.w": "2-Stunden-Netzfenster", "m.f.text": "Maximaler Strom, Lüfter + Wasserkühlung auf voller Leistung, Stopp bei 80 %, damit die Zellen kühl bleiben.",
  "sw.c1": "Simuliert: 4-Stunden-Fenster laden bis 100 %, 2-Stunden-Fenster stoppen bei 80 %.",
  "sw.c2": "Simuliert: 4,9 Tage bei ~75 W Grundlast ohne Netz und ohne Sonne.",

  "res.kicker": "07 · Ergebnisse", "res.title": "Drei Haushalte. Drei Wechselrichter-Plattformen.",
  "h1.title": "Saubere Wandmontage", "h1.text": "Wechselrichter, Kabelkanal und Sicherungskasten: fertig und läuft ohne Bedienung.",
  "h2.title": "Am Verteiler angeschlossen", "h2.text": "Hybrid-Wechselrichter am Verteilerkasten mit eigener Absicherung.",
  "h3.title": "Bei der Inbetriebnahme", "h3.text": "Verkabelung und Tests, bevor die Abdeckung draufkommt. Gleiche Steuerlogik, andere Hardware.",
  "x1": "Umschaltung, sauberer Sinus", "x2": "Autonomie ohne Laden", "x3": "Haushalte installiert", "x4": "umgebaute Wechselrichter verkauft",

  "safe.kicker": "08 · Sicherheit", "safe.title": "Überhitzte Zellen lassen Akkus versagen. Also wird nichts heiß.",
  risks: [
    ["Überhitzung der Zellen", "Punktschweißen an Zellen; Löten nur an Anschlüssen, mit kurzen Impulsen."],
    ["Über- / Tiefentladung", "Zellgenaue BMS-Abschaltung; der Wechselrichter schaltet unter dem BMS ab; 8 % Planungsreserve."],
    ["Überstrom", "Aufgerüstete MOSFETs über der Wechselrichterleistung ausgelegt; abgesichertes Hauptkabel."],
    ["Wärme beim Schnellladen", "FAST nur in kurzen Fenstern, Grenze 80 %, maximale Kühlung, Drosselung ab 35 °C, Pause bei 45 °C."],
    ["Laden bei Kälte", "Unter 0 °C gesperrt, um Lithium-Plating zu verhindern."],
    ["Kurzschlüsse", "Isoliertes Werkzeug, Isolierplatten, Aufbau mit offenem Hauptpfad."],
  ],
  "note": "Hinweis zu den Zahlen: Die Anlage wurde mehrfach gebaut und hat sich weiterentwickelt. Die Bauteilwerte beschreiben die repräsentative Konfiguration der Generation 2; die Diagramme stammen aus dem enthaltenen Simulator.",

  "cr.kicker": "09 · Der Entwickler",
  "cr.text": "Ich habe diese Anlage entworfen, den Akku geschweißt, Wechselrichter und BMS-Platinen von Hand umgebaut und die Software geschrieben, die das Laden steuert.",
  "cr.profile": "GitHub-Profil", "cr.code": "Quellcode", "cr.skills": "Eingesetzte Fähigkeiten",
  skills: ["Leistungselektronik", "Li-Ionen-Akkudesign", "BMS-Integration", "SMD-Rework & Löten", "Punktschweißen", "Thermomanagement", "Python", "Regelalgorithmen", "Simulation & Tests", "CI/CD", "Technische Doku DE/EN", "Echte Kunden"],

  "ft.license": "MIT-Lizenz", "ft.code": "Quellcode", "ft.docs": "Dokumentation", "ft.top": "Nach oben ↑",
};
