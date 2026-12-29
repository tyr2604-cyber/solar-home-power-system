# Video storyboard

**"Home solar power station, the 3-minute story"**, 1920×1080, 30 fps, created by [tyr2604-cyber](https://github.com/tyr2604-cyber). English narration with burned-in English subtitles, also as [SRT](../assets/video/subtitles.en.srt) and [VTT](../assets/video/subtitles.en.vtt).

The narrator is **Volt**, an original robot drawn in code. Its mouth follows the loudness of the voice.

Rule for every scene: the picture shows what is being said, at the moment it is said. Photos are the real station. The room, the open battery, the BMS close-up and the pouch pack are computer-generated and labelled "3D render". Times are in seconds.

## 1. A quiet evening (0.00 to 10.67 s)

The living room, slowly moving towards the window. At "the lights die" the city outside flickers twice and goes dark. The lamp, router and laptop stay on: "Here, the light stays on". The camera moves back and shows the station.

| from | to | narration and subtitle |
|---:|---:|---|
| 0.35 | 1.68 | Imagine the power goes out. |
| 2.00 | 5.12 | The lights die, the fridge goes quiet, the router blinks off. |
| 5.44 | 7.52 | Now imagine that nothing happens at all. |
| 7.84 | 10.00 | That is the system I am about to show you. |

## 2. Title (10.67 to 21.65 s)

Volt waves. "Home solar power station, created by tyr2604-cyber". Photos of the panels, the grid connection and the battery and a piece of the program appear as each one is named.

| from | to | narration and subtitle |
|---:|---:|---|
| 11.02 | 11.78 | I'm Volt. |
| 12.10 | 14.84 | And this is the story of a home solar power station, |
| 14.98 | 16.02 | built from scratch: |
| 16.34 | 18.20 | solar panels, a grid connection, |
| 18.34 | 20.98 | a custom battery, and software that thinks ahead. |

## 3. The problem (21.63 to 35.22 s)

One day as a bar: light where the grid is on, dark where it is off. First the four-hour windows stand out, then the two-hour ones. Goal: nobody notices.

| from | to | narration and subtitle |
|---:|---:|---|
| 21.98 | 23.88 | The problem was simple, and painful: |
| 24.20 | 26.68 | scheduled blackouts, several times a day. |
| 27.00 | 29.41 | Sometimes the grid came back for four hours. |
| 29.73 | 31.11 | Sometimes, for only two. |
| 31.43 | 34.55 | The goal was to make outages impossible to notice. |

## 4. How it works (35.23 to 57.43 s)

The camera travels through the room: panels (photo) and grid, inverter, battery, BMS, then the laptop with the Python controller. At "when the grid drops" the city goes dark: about 10 ms, then the sine wave draws itself.

| from | to | narration and subtitle |
|---:|---:|---|
| 35.58 | 36.98 | Here is the architecture. |
| 37.30 | 40.21 | Solar panels and the grid feed a hybrid inverter. |
| 40.53 | 42.44 | A lithium battery stores the energy, |
| 42.58 | 45.33 | a battery management system protects every cell, |
| 45.47 | 48.15 | and a Python controller watches over everything. |
| 48.47 | 49.53 | When the grid drops, |
| 49.67 | 52.29 | the inverter switches to the battery in milliseconds, |
| 52.43 | 56.76 | with a clean sine wave, so even sensitive electronics never notice. |

## 5. Inverter rework (57.43 to 75.20 s)

Photo of a real inverter. The stock curve bends down from 48 V, the reworked curve stays at full power until 42 V. The area between them is the energy gained.

| from | to | narration and subtitle |
|---:|---:|---|
| 57.78 | 60.46 | Off the shelf, smart inverters had one weakness: |
| 60.78 | 63.05 | they cut power as the battery voltage fell. |
| 63.37 | 66.35 | So the inverter was reworked for a lower voltage window. |
| 66.67 | 70.57 | Now the battery management system sets the limits, not the inverter, |
| 70.71 | 74.53 | and full power stays available almost until the battery is empty. |

## 6. BMS upgrade (75.20 to 85.86 s)

A close look at the row of transistors. The current counts from 100 A to 150 A.

| from | to | narration and subtitle |
|---:|---:|---|
| 75.55 | 77.54 | The BMS boards were upgraded too. |
| 77.86 | 81.67 | Their stock MOSFETs were desoldered and replaced with stronger ones, |
| 81.81 | 85.19 | so they carry a higher continuous current without overheating. |

## 7. Generation 1 (85.87 to 95.94 s)

Left: photo of the parts laid out. Right: the battery opens, and each layer is marked when it is named.

| from | to | narration and subtitle |
|---:|---:|---|
| 86.22 | 88.18 | This is the first battery generation: |
| 88.50 | 91.20 | cylindrical lithium ion cells in holders, |
| 91.34 | 93.58 | insulation sheets, and nickel bus plates, |
| 93.72 | 95.27 | all laid out before assembly. |

## 8. Welding and soldering (95.93 to 109.88 s)

Photos of the welded modules and the 0.30 mm copper strip. Labels follow the voice.

| from | to | narration and subtitle |
|---:|---:|---|
| 96.28 | 98.49 | Every cell was joined by spot welding, |
| 98.63 | 101.04 | with copper and nickel for the high current paths. |
| 101.36 | 104.07 | Connectors and power terminals were soldered with short, |
| 104.21 | 105.12 | controlled heat, |
| 105.26 | 109.21 | because an overheated lithium cell is exactly how batteries fail. |

## 9. Generation 2 (109.87 to 123.95 s)

The pouch pack, then the photo of the LG cells. Three advantages, each when it is spoken.

| from | to | narration and subtitle |
|---:|---:|---|
| 110.22 | 112.43 | The second generation moved to compact |
| 112.57 | 114.55 | LG lithium polymer pouch cells, |
| 114.69 | 117.39 | the same family of technology as in phones. |
| 117.71 | 119.64 | They deliver high current for a long time |
| 119.78 | 121.85 | and stay cooler than cylindrical cells, |
| 121.99 | 123.28 | in a much smaller box. |

## 10. The program (123.97 to 140.76 s)

The real control step as code. Runtime comes from the same formula as in the package. A load spike is capped so that three days stay in reserve.

| from | to | narration and subtitle |
|---:|---:|---|
| 124.32 | 127.69 | Then comes the brain: an energy manager written in Python. |
| 128.01 | 131.33 | It tracks the state of charge, consumption, and solar input, |
| 131.47 | 134.53 | and predicts how many hours and days the battery will last. |
| 134.85 | 137.35 | When the load spikes, it limits the discharge, |
| 137.49 | 140.09 | so the station can still run for at least three days. |

## 11. Charging by the timetable (140.77 to 157.69 s)

Two batteries fill: four hours of grid to 100 %, two hours to 80 % with the fan turning at full speed. Currents are calculated by the charge planner.

| from | to | narration and subtitle |
|---:|---:|---|
| 141.12 | 143.04 | It also knows the outage schedule. |
| 143.36 | 145.35 | If the grid returns for four hours, |
| 145.49 | 147.42 | it charges at a moderate current. |
| 147.74 | 150.35 | If it returns for only two, it goes all in: |
| 150.67 | 152.67 | fans and liquid cooling at maximum, |
| 152.81 | 153.77 | fast charging, |
| 153.91 | 157.02 | and a stop at eighty percent to protect the cells from heat. |

## 12. Solar by day (157.70 to 165.17 s)

Photo of the panels, the battery fills up for the night.

| from | to | narration and subtitle |
|---:|---:|---|
| 158.05 | 158.84 | During the day, |
| 158.98 | 162.20 | the solar panels take the load off the battery and top it up, |
| 162.34 | 164.50 | so the stored energy is saved for the night. |

## 13. Results (165.17 to 183.26 s)

5 days without charging, 3 homes with photos of the installations, 5 reworked inverters sold.

| from | to | narration and subtitle |
|---:|---:|---|
| 165.52 | 169.46 | The result: up to five days of autonomy at normal consumption, |
| 169.60 | 171.01 | with no charging at all. |
| 171.33 | 174.24 | The system was installed in three homes: my own, |
| 174.38 | 177.28 | my grandmother's apartment, and for a family friend. |
| 177.60 | 178.49 | On top of that, |
| 178.63 | 180.59 | five reworked inverters were sold to |
| 180.73 | 182.59 | people building their own stations. |

## 14. Skills (183.27 to 192.33 s)

Volt lists them, safety last and in orange.

| from | to | narration and subtitle |
|---:|---:|---|
| 183.62 | 184.75 | Power electronics. |
| 185.07 | 186.19 | Battery engineering. |
| 186.51 | 188.01 | Soldering and spot welding. |
| 188.33 | 189.35 | Python software. |
| 189.67 | 191.66 | And above all, designing for safety. |

## 15. End (192.33 to 201.19 s)

The same room in a dark city, the lamp still on. Thanks, creator and the address of the repository.

| from | to | narration and subtitle |
|---:|---:|---|
| 192.68 | 193.89 | Blackouts still happen. |
| 194.21 | 196.57 | In these homes, nobody notices anymore. |
| 196.89 | 197.89 | Thanks for watching. |
| 198.21 | 200.52 | The full documentation is on GitHub. |

## Production

Every step is code: [tools/video](../../tools/video).
