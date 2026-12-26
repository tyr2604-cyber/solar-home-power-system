**English** · [Deutsch](../de/build-log.md) · [← Back to README](../../README.md)

# Build log

Every step, in the order it happened.

| Phase | What was done | Outcome |
|---|---|---|
| **1 · Analysis** | Logged the outage schedule and measured what the apartment really needs during an outage (fridge, router, lights, devices) | Essential load ≈ 75–90 W average, peaks from kettle and microwave |
| **2 · Architecture** | Chose a hybrid inverter (PV + grid + UPS in one), a 48 V-class Li-ion pack and a BMS-centred protection concept | One integrated system instead of separate chargers and switches |
| **3 · Inverter rework** | Re-tuned voltage sensing and thresholds for a 42–58.8 V window | Full power down to an almost empty pack; the BMS owns the limits |
| **4 · BMS upgrade** | Hot-air rework: desoldered stock MOSFETs, fitted stronger parts | ≈1.5× continuous current, cooler under load |
| **5 · Battery v1** | Sorted cells, built 14 parallel groups in holders, insulation boards, nickel plates | First working pack (photo in the README) |
| **6 · Welding and soldering** | Spot-welded every cell; copper + nickel on high-current paths; soldered terminals and balance leads with short heat bursts | Low-resistance joints with no thermal damage to the cells |
| **7 · Commissioning** | BMS configuration, cell balancing, first discharge and charge tests under load | Stable switchover, no reboot of any device during outages |
| **8 · Software** | Python EMS: runtime forecast, 3-day reserve, schedule-aware charging, cooling control | Station plans its own charging around the outage schedule |
| **9 · Solar** | Added monocrystalline PV panels | Daytime load from the sun, battery saved for the night |
| **10 · Battery v2** | Moved to compact LG Li-polymer pouch cells | Smaller box, more current, less heat |
| **11 · Installations 2 and 3** | Grandmother's apartment, then a family friend's home | Fully automatic operation by non-technical users |
| **12 · Inverter sales** | Reworked five inverters for other builders, each for their own pack voltage | First paid customers |
| **13 · This repository** | Rewrote the control logic as a tested package, added a simulator, docs (EN/DE), a website and a video | Reproducible, reviewable engineering documentation |
