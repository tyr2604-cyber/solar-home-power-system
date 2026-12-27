/** English copy. Keys match `data-i18n` attributes in index.html. */
export default {
  meta: {
    title: "Home Solar Power Station: blackout-proof energy, built from scratch",
    play: "Play the video",
  },
  "nav.story": "Story", "nav.build": "Build", "nav.film": "Film", "nav.software": "Software", "nav.results": "Results", "nav.creator": "Creator",
  "brand": "Solar Station", "skip": "Skip to content",

  "hero.kicker": "Solar · Grid · Hand-built battery · Python",
  "hero.l1": "Blackouts happen.", "hero.l2": "Nobody notices.",
  "hero.text": "A home power station built from scratch: it switches to battery in about 10 ms, plans its charging around the outage schedule and keeps the fridge, router and lights running for up to five days.",
  "hero.watch": "Watch the 3-minute film", "hero.scroll": "Scroll the story",
  "by": "Created by",
  "chip.1": "~10 ms switchover", "chip.2": "up to 5 days on battery", "chip.3": "3 homes", "chip.4": "5 inverters sold",

  "word.title": "14 modules. Every cell welded by hand.",
  "word.text": "Battery generation 1, assembled: nickel plates spot-welded onto every cell, glass-epoxy insulation between the rows.",

  "story.kicker": "01 · The problem",
  "story.text": "Scheduled blackouts, several times a day. Sometimes the grid came back for four hours, sometimes for only two. The goal was simple: a home where a blackout is a non-event.",
  "story.accent": ["blackouts,", "non-event."],

  "marquee": ["Spot welding", "BMS rework", "Inverter tuning", "Python EMS", "Thermal control", "3 homes powered"],

  "numbers.title": "Key numbers",
  "n1.title": "From grid to battery. No flicker.", "n1.text": "A hybrid inverter with a clean sine wave takes over in about ten milliseconds. Routers don't reboot, clocks don't reset.",
  "n2.unit": "days", "n2.title": "On battery alone.", "n2.text": "About ten kilowatt-hours keep the essential circuits running for up to five days with no charging at all.",
  "n3.value": "1.5", "n3.title": "More current through the BMS.", "n3.text": "Stock MOSFETs desoldered by hand and replaced with stronger parts: from about 100 A to about 150 A continuous.",
  "n4.unit": "homes", "n4.title": "Built, installed, still running.", "n4.text": "My home, my grandmother's apartment and a family friend's home. Plus five reworked inverters sold to other builders.",

  "arch.kicker": "02 · Architecture", "arch.title": "One box connects everything.",
  "arch.text": "A hybrid inverter joins solar, grid, battery and home. The BMS protects every cell. A Python energy manager decides how to charge and how much to give.",
  "arch.hint": "Swipe to see the whole diagram →",
  "d.pv": "Solar PV", "d.grid": "Grid", "d.gridsub": "scheduled windows", "d.inv": "Inverter", "d.invsub": "5 kW · pure sine", "d.bat": "Battery + BMS", "d.home": "Home", "d.homesub": "all circuits", "d.emssub": "forecast · control",
  "s1.title": "Grid on", "s1.text": "The home runs from the grid. The battery charges, and the window length picks the strategy.",
  "s2.title": "Grid off", "s2.text": "The inverter switches to the battery in about 10 ms. The energy manager guards a 3-day reserve.",
  "s3.title": "Daytime", "s3.text": "Solar carries the load and tops the battery up, so the stored energy is left for the night.",

  "build.kicker": "03 · The build", "build.title": "Every step, from cells to a working home.", "build.hint": "Keep scrolling (or swipe) through the build →",
  "c1.title": "Cells, insulation, nickel", "c1.text": "Generation 1 laid out before assembly: cell modules in holders, glass-epoxy insulation boards and perforated nickel plates, one set per module.",
  "c2.title": "14 modules, spot-welded", "c2.text": "Every cell spot-welded: a few milliseconds of current, almost no heat in the cell. 14 parallel groups in series give 14S, 42–58.8 V.",
  "c3.title": "Copper + nickel for current", "c3.text": "0.30 mm copper strip on the high-current paths, nickel on top for clean welds. Terminals soldered in short, controlled bursts.",
  "c4.title": "Inverter rework", "c4.text": "Stock inverters start cutting power at about 48 V, long before a 14S pack is empty. Voltage sensing and thresholds were re-tuned so the BMS, not the inverter, sets the limits.",
  "ch.stock": "stock: derates from 48 V", "ch.mod": "reworked: full power to 42 V",
  "art.bms": "14S SMART BMS · 8 × MOSFET REPLACED", "art.amps": "≈100 A → ≈150 A CONTINUOUS",
  "c5.title": "BMS upgrade", "c5.text": "Hot-air rework: stock MOSFETs out, stronger low-resistance parts in. About 1.5× the continuous current, cooler under load.",
  "c6.title": "Generation 2: LG pouch cells", "c6.text": "Flat lithium-polymer cells, the same family as phone batteries. High current for hours, cooler than 18650 / 21700 cells, a much smaller box.",
  "c7.title": "Solar on top", "c7.text": "Panels carry the daytime load and top the battery up, so the stored energy is left for the night.",
  "c8.title": "Wired in and commissioned", "c8.text": "Breakers, cabling, BMS setup, balancing and load tests. Then the real test: the next blackout.",
  "c9.text": "devices rebooted during an outage.",

  "film.kicker": "04 · The film", "film.title": "Meet Volt. He explains it in 3 minutes.",
  "film.lang": "English narration · English subtitles", "film.dl": "1080p file ↓", "film.sb": "Storyboard, second by second →",

  "did.kicker": "05 · What I did",
  "r1.title": "Inverter rework", "r1.text": "Re-tuned the battery voltage window to 42–58.8 V so the BMS owns the limits and full power stays available to the end. Done on my own unit and five more for other builders.",
  "r2.title": "BMS & power paths", "r2.text": "MOSFETs replaced by hand for about 1.5× continuous current; copper + nickel on the high-current paths; terminals soldered without heating a single cell.",
  "r3.title": "Battery engineering", "r3.text": "Two generations: 14S cylindrical cells, spot-welded module by module, then compact LG pouch cells that run cooler in a much smaller box.",
  "r4.title": "Python energy manager", "r4.text": "Runtime forecast, a protected 72-hour reserve and charging planned around the outage schedule. 35 unit tests at 99 % coverage, strict typing, CI, a simulator and a CLI.",

  "sw.kicker": "06 · Software", "sw.title": "A Python brain that knows the schedule.",
  "sw.text": "Every tick it forecasts runtime, protects a 3-day reserve and picks a charging strategy from the length of the next grid window.",
  "m.b.w": "4-hour grid window", "m.b.text": "Moderate current spread over the window. Cells stay cool, charge to 100 %.",
  "m.f.w": "2-hour grid window", "m.f.text": "Maximum current, fans + liquid cooling at full power, stop at 80 % to keep the cells cool.",
  "sw.c1": "Simulated: 4-hour windows charge to 100 %, 2-hour windows stop at 80 %.",
  "sw.c2": "Simulated: 4.9 days at ~75 W essential load with no grid and no sun.",

  "res.kicker": "07 · Results", "res.title": "Three homes. Three inverter platforms.",
  "h1.title": "Clean wall install", "h1.text": "Inverter, cable duct and breaker box: finished and running without user action.",
  "h2.title": "Wired into the board", "h2.text": "Hybrid inverter connected to the distribution board with separate protection.",
  "h3.title": "During commissioning", "h3.text": "Wiring and tests before the cover goes on. Same control logic, different hardware.",
  "x1": "switchover, clean sine wave", "x2": "autonomy without charging", "x3": "homes installed", "x4": "reworked inverters sold",

  "safe.kicker": "08 · Safety", "safe.title": "An overheated cell is how batteries fail. So nothing gets hot.",
  risks: [
    ["Cell overheating", "Spot welding on cells; soldering only on terminals, in short bursts."],
    ["Over-charge / over-discharge", "BMS cell-level cut-offs; the inverter cuts off below the BMS; 8 % planning reserve."],
    ["Over-current", "Upgraded MOSFETs sized above the inverter rating; fused main cable."],
    ["Heat while fast charging", "FAST only in short windows, 80 % cap, maximum cooling, derating from 35 °C, pause at 45 °C."],
    ["Charging in the cold", "Blocked below 0 °C to prevent lithium plating."],
    ["Short circuits", "Insulated tools, insulation boards, pack built with the main path open."],
  ],
  "note": "A note on the numbers: the station was built several times and evolved along the way. Component values describe the representative generation-2 configuration; the charts come from the included simulator.",

  "cr.kicker": "09 · The creator",
  "cr.text": "I designed this station, welded its battery, reworked the inverters and BMS boards by hand and wrote the software that decides how it charges.",
  "cr.profile": "GitHub profile", "cr.code": "Source code", "cr.skills": "Skills used in this project",
  skills: ["Power electronics", "Li-ion battery design", "BMS integration", "SMD rework & soldering", "Spot welding", "Thermal management", "Python", "Control algorithms", "Simulation & testing", "CI/CD", "Technical writing EN/DE", "Real customers"],

  "ft.license": "MIT License", "ft.code": "Source code", "ft.docs": "Documentation", "ft.top": "Back to top ↑",
};
