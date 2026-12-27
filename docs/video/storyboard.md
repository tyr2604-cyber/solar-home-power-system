# Video storyboard

**"Home Solar Power Station: the 3-minute story"** · 1920×1080 · 30 fps · 3:21 · created by [tyr2604-cyber](https://github.com/tyr2604-cyber) · English narration · burned-in English subtitles (+ [SRT](../assets/video/subtitles.en.srt) / [VTT](../assets/video/subtitles.en.vtt))

The narrator is **Volt**, an original chrome engineer robot with amber glasses, a sun antenna and a battery gauge on its chest. It is drawn in code (`cairo`), and its LED mouth is driven by the loudness of the narration.

Rule for every scene: what is on screen is exactly what is being said, at the moment it is said. Real photos are used wherever one exists; only the BMS board and the charts are drawn. Times are in seconds; each scene fades in and out over 0.3 s.

## 01 · hook  `  0.00 –  10.67 s`

**Visual:** A house with all windows lit, "GRID ONLINE". At the cut the windows flicker and go dark, "GRID OUTAGE" in red, the screen dims. Then the light returns: "BATTERY · ~10 ms · NO FLICKER". Volt rises into frame from the bottom right.

| from | to | narration / subtitle |
|---:|---:|---|
| 0.35 | 1.68 | Imagine the power goes out. |
| 2.00 | 5.12 | The lights die, the fridge goes quiet, the router blinks off. |
| 5.44 | 7.52 | Now imagine that nothing happens at all. |
| 7.84 | 10.00 | That is the system I am about to show you. |

## 02 · title  ` 10.67 –  21.65 s`

**Visual:** Volt slides in on the left and waves. Title "HOME SOLAR / POWER STATION" builds up. On "built from scratch" the credit appears: "Created by tyr2604-cyber". Four chips (Solar PV, Grid-tied, Custom Li-ion battery, Python EMS) pop in as each one is spoken. Tagline: designed · built · installed in 3 homes.

| from | to | narration / subtitle |
|---:|---:|---|
| 11.02 | 11.78 | I'm Volt. |
| 12.10 | 14.84 | And this is the story of a home solar power station, |
| 14.98 | 16.02 | built from scratch: |
| 16.34 | 18.20 | solar panels, a grid connection, |
| 18.34 | 20.98 | a custom battery, and software that thinks ahead. |

## 03 · problem  ` 21.63 –  35.22 s`

**Visual:** Section 01. A 24-hour timeline: red outage track, green grid windows (4 h / 2 h) grow in one by one, a yellow cursor runs across the day. Goal card: "an outage you never notice".

| from | to | narration / subtitle |
|---:|---:|---|
| 21.98 | 23.88 | The problem was simple, and painful: |
| 24.20 | 26.68 | scheduled blackouts, several times a day. |
| 27.00 | 29.41 | Sometimes the grid came back for four hours. |
| 29.73 | 31.11 | Sometimes, for only two. |
| 31.43 | 34.55 | The goal was to make outages impossible to notice. |

## 04 · arch  ` 35.23 –  57.43 s`

**Visual:** Section 02. Block diagram builds node by node in sync with the narration: Solar PV (~1.8 kWp), Grid, Hybrid inverter, Home, Li-ion battery, then Python EMS with dashed control lines. Energy dots flow along each link. Callout: grid drop → battery in ~10 ms.

| from | to | narration / subtitle |
|---:|---:|---|
| 35.58 | 36.98 | Here is the architecture. |
| 37.30 | 40.21 | Solar panels and the grid feed a hybrid inverter. |
| 40.53 | 42.44 | A lithium battery stores the energy, |
| 42.58 | 45.33 | a battery management system protects every cell, |
| 45.47 | 48.15 | and a Python controller watches over everything. |
| 48.47 | 49.53 | When the grid drops, |
| 49.67 | 52.29 | the inverter switches to the battery in milliseconds, |
| 52.43 | 56.76 | with a clean sine wave, so even sensitive electronics never notice. |

## 05 · inverter  ` 57.43 –  75.20 s`

**Visual:** Section 03. Power-vs-voltage chart. Red line: stock inverter derating from 48 V. Green line: reworked inverter, full power to 42 V. Three bullets: re-tuned sensing, BMS owns the limits, no artificial power loss.

| from | to | narration / subtitle |
|---:|---:|---|
| 57.78 | 60.46 | Off the shelf, smart inverters had one weakness: |
| 60.78 | 63.05 | they cut power as the battery voltage fell. |
| 63.37 | 66.35 | So the inverter was reworked for a lower voltage window. |
| 66.67 | 70.57 | Now the battery management system sets the limits, not the inverter, |
| 70.71 | 74.53 | and full power stays available almost until the battery is empty. |

## 06 · bms  ` 75.20 –  85.86 s`

**Visual:** Section 04. Drawn BMS PCB with MCU and a row of 8 MOSFETs. Each MOSFET lifts out and comes back amber (replaced). Bars: ≈100 A stock → ≈150 A upgraded. "cooler under load". (No photo of this board exists, so it is drawn.)

| from | to | narration / subtitle |
|---:|---:|---|
| 75.55 | 77.54 | The BMS boards were upgraded too. |
| 77.86 | 81.67 | Their stock MOSFETs were desoldered and replaced with stronger ones, |
| 81.81 | 85.19 | so they carry a higher continuous current without overheating. |

## 07 · v1  ` 85.87 –  95.94 s`

**Visual:** Section 05. Real photo: generation-1 parts laid out (cell modules in holders, yellow glass-epoxy boards, perforated nickel plates). Pulsing markers land on exactly those three objects as each is named. Bullet: 14 parallel groups → 14S, 42–58.8 V.

| from | to | narration / subtitle |
|---:|---:|---|
| 86.22 | 88.18 | This is the first battery generation: |
| 88.50 | 91.20 | cylindrical lithium ion cells in holders, |
| 91.34 | 93.58 | insulation sheets, and nickel bus plates, |
| 93.72 | 95.27 | all laid out before assembly. |

## 08 · weld  ` 95.93 – 109.88 s`

**Visual:** Section 06. Real photo of the 14 spot-welded modules with a slow zoom. On "copper and nickel" a second real photo slides in: 0.30 mm copper strip under a caliper. Bullets follow the narration; red card: cell surface kept well below 60 °C.

| from | to | narration / subtitle |
|---:|---:|---|
| 96.28 | 98.49 | Every cell was joined by spot welding, |
| 98.63 | 101.04 | with copper and nickel for the high current paths. |
| 101.36 | 104.07 | Connectors and power terminals were soldered with short, |
| 104.21 | 105.12 | controlled heat, |
| 105.26 | 109.21 | because an overheated lithium cell is exactly how batteries fail. |

## 09 · v2  `109.87 – 123.95 s`

**Visual:** Section 07. Left: drawn cylindrical cells (v1). Right: real photo of the flat pouch cells (v2) slides in on "LG lithium polymer pouch cells". Comparison bars v1 (grey) vs v2 (amber). Bullets appear with each phrase.

| from | to | narration / subtitle |
|---:|---:|---|
| 110.22 | 112.43 | The second generation moved to compact |
| 112.57 | 114.55 | LG lithium polymer pouch cells, |
| 114.69 | 117.39 | the same family of technology as in phones. |
| 117.71 | 119.64 | They deliver high current for a long time |
| 119.78 | 121.85 | and stay cooler than cylindrical cells, |
| 121.99 | 123.28 | in a much smaller box. |

## 10 · software  `123.97 – 140.76 s`

**Visual:** Section 08. Code editor types out EnergyManager.tick(). Night-time dashboard: state of charge ~78 % falling slowly, load ~86 W, solar 0 W, and a runtime computed live with the same formula as the Python code (≈2 d 20 h). Card: load spike → discharge capped, 3 days guaranteed.

| from | to | narration / subtitle |
|---:|---:|---|
| 124.32 | 127.69 | Then comes the brain: an energy manager written in Python. |
| 128.01 | 131.33 | It tracks the state of charge, consumption, and solar input, |
| 131.47 | 134.53 | and predicts how many hours and days the battery will last. |
| 134.85 | 137.35 | When the load spikes, it limits the discharge, |
| 137.49 | 140.09 | so the station can still run for at least three days. |

## 11 · charging  `140.77 – 157.69 s`

**Visual:** Section 09. The simulated 3-day chart wipes in from the left. Cards: 4 h window → BALANCED (green), 2 h window → FAST (amber) with a spinning cooling fan icon.

| from | to | narration / subtitle |
|---:|---:|---|
| 141.12 | 143.04 | It also knows the outage schedule. |
| 143.36 | 145.35 | If the grid returns for four hours, |
| 145.49 | 147.42 | it charges at a moderate current. |
| 147.74 | 150.35 | If it returns for only two, it goes all in: |
| 150.67 | 152.67 | fans and liquid cooling at maximum, |
| 152.81 | 153.77 | fast charging, |
| 153.91 | 157.02 | and a stop at eighty percent to protect the cells from heat. |

## 12 · solar  `157.70 – 165.17 s`

**Visual:** Section 10. Rotating sun, the real photo of the panels, energy dots flow into a battery icon that fills from 45 % to 90 %.

| from | to | narration / subtitle |
|---:|---:|---|
| 158.05 | 158.84 | During the day, |
| 158.98 | 162.20 | the solar panels take the load off the battery and top it up, |
| 162.34 | 164.50 | so the stored energy is saved for the night. |

## 13 · results  `165.17 – 183.26 s`

**Visual:** Section 11. Stat cards count up as each is spoken: 5 days, 3 homes, 5 inverters. First the simulated autonomy chart (4.9 days at ~75 W); on "three homes" it is replaced by three real photos of installed inverters.

| from | to | narration / subtitle |
|---:|---:|---|
| 165.52 | 169.46 | The result: up to five days of autonomy at normal consumption, |
| 169.60 | 171.01 | with no charging at all. |
| 171.33 | 174.24 | The system was installed in three homes: my own, |
| 174.38 | 177.28 | my grandmother's apartment, and for a family friend. |
| 177.60 | 178.49 | On top of that, |
| 178.63 | 180.59 | five reworked inverters were sold to |
| 180.73 | 182.59 | people building their own stations. |

## 14 · skills  `183.27 – 192.33 s`

**Visual:** Section 12. Five skill chips slide in exactly as each skill is named. Volt stands on the right, looking at the list.

| from | to | narration / subtitle |
|---:|---:|---|
| 183.62 | 184.75 | Power electronics. |
| 185.07 | 186.19 | Battery engineering. |
| 186.51 | 188.01 | Soldering and spot welding. |
| 188.33 | 189.35 | Python software. |
| 189.67 | 191.66 | And above all, designing for safety. |

## 15 · outro  `192.33 – 201.19 s`

**Visual:** Volt centred, waves on "Thanks for watching". Credit: "Created by tyr2604-cyber", then the repository address when the documentation is mentioned. Fade to black.

| from | to | narration / subtitle |
|---:|---:|---|
| 192.68 | 193.89 | Blackouts still happen. |
| 194.21 | 196.57 | In these homes, nobody notices anymore. |
| 196.89 | 197.89 | Thanks for watching. |
| 198.21 | 200.52 | The full documentation is on GitHub. |

## Production pipeline

1. Script written per scene, split into subtitle-sized phrases
2. Each phrase voiced separately (Kokoro TTS), so subtitle timings are exact
3. Scenes rendered frame by frame with cairo (robot, diagrams, charts, real photos)
4. Scenes concatenated; narration mixed with an upbeat 112 bpm track that ducks under the voice
