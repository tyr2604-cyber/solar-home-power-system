**English** · [Deutsch](../de/hardware.md) · [← Back to README](../../README.md)

# Hardware

## System overview

| Block | Representative configuration (generation 2) | Why |
|---|---|---|
| Inverter | 5 kW hybrid (MPPT + grid charger + UPS), pure sine wave, ~10 ms transfer | One box does PV, grid charging and backup. A clean sine keeps fridges, routers and PCs happy |
| Battery | 14S Li-ion (NMC), 51.8 V nominal, 42–58.8 V, ~200 Ah ≈ 10.4 kWh | Matches a 48 V inverter class while using energy-dense Li-ion |
| BMS | 14S smart BMS, MOSFETs upgraded (≈100 A → ≈150 A continuous) | Cell-level protection plus enough current for the full inverter rating |
| PV | ~1.8 kWp monocrystalline panels | Covers daytime load and recharges the battery |
| Cooling | fans + liquid cooling loop, controlled by the EMS | Needed only for fast charging in short grid windows |
| Controller | Python EMS (this repository) | Runtime forecast, 3-day reserve, outage-aware charging |

<img src="../assets/img/inverter-c.jpg" alt="An installed hybrid inverter above its breaker box" width="260" align="right">

## 1. Inverter: reworking the voltage window

**The problem.** Off-the-shelf smart inverters are tuned for lead-acid or LiFePO₄ voltage curves. With a 14S NMC pack they start **derating** at roughly 48 V, long before the pack is actually empty at 42 V. In practice a third of the stored energy could only be used at reduced power, and the inverter, not the battery, decided when the house went dark.

**The rework.**
- The battery-voltage sensing and the low-voltage thresholds were re-tuned in hardware for a **lower voltage window (42–58.8 V)**.
- The inverter's own cut-off moved below the BMS cut-off, so the **BMS is now the component that protects the cells**, and it is the one that knows the cell voltages.
- Result: **full rated power until the pack is almost empty**, with no artificial derating.

The same rework was later done on **five more inverters** for other builders, each adapted to the voltage of their pack.

## 2. BMS: stronger MOSFETs

The BMS switches the whole battery current through a bank of MOSFETs. On the stock boards these were the bottleneck: at high load they heated up and the BMS limited current.

- Stock MOSFETs were **desoldered by hand** (hot air, flux, controlled preheating so the PCB doesn't delaminate).
- Replaced with parts that have **lower R<sub>DS(on)</sub> and higher current rating**.
- Result: about **1.5× continuous current** (≈100 A → ≈150 A), less heat at the same load, and no BMS limit below the inverter's rating.

## 3. Battery generation 1: cylindrical cells

<img src="../assets/img/pack-layout.jpg" alt="Generation 1 parts laid out: cell modules in holders, insulation boards, nickel bus plates" width="400"> <img src="../assets/img/modules-welded.jpg" alt="The same pack after spot welding: 14 modules" width="400">

- Cylindrical Li-ion cells in plastic holders, grouped into **14 parallel groups → 14S**
- **Insulation boards** (yellow, glass-epoxy) between the cell ends and the bus plates
- **Perforated nickel bus plates** spot-welded onto every cell
- Lessons learned: works well, but large, many weld points, and the cells warm up at high continuous current

## 4. Battery generation 2: LG pouch cells

- **LG lithium-polymer pouch cells**, the same family of technology as phone batteries, but in high-capacity format
- Flat cells stack densely, so the box is **much smaller** for the same energy
- Large tab area and short current paths: **high current for long periods**, with less heating than 18650 / 21700 cells
- Cells are clamped in a frame to keep the pouches under even pressure

<img src="../assets/img/pouch-cells.jpg" alt="Lithium-polymer pouch cells in their transport tray" width="320">

## 5. Joining: spot welding, copper + nickel, soldering

| Joint | Method | Why |
|---|---|---|
| cell ↔ bus plate | **spot welding** | milliseconds of current, almost no heat reaches the cell |
| high-current paths | **copper + nickel** sandwich (0.30 mm copper strip) | copper carries the current, nickel welds well |
| connectors, power terminals, balance leads | **soldering** in short heat bursts, good flux, large tip | never heat a cell directly: a hot cell degrades or vents |

## 6. Thermal management

- **Passive** in normal operation: the pack barely warms up at typical loads
- **Fans** when charging above about 60 % of the balanced current
- **Fans + liquid loop at maximum** in FAST charge mode (short grid windows)
- Charging **paused above 45 °C** and **forbidden below 0 °C** (see [software](software.md))

## 7. Installations

| # | Where | Notes |
|---|---|---|
| 1 | own home | first build, prototype for all later changes |
| 2 | grandmother's apartment | fully automatic, no user interaction needed |
| 3 | family friend | built on request after seeing system #1 |
| +5 | reworked inverters | sold to DIY builders, each tuned to their pack voltage |
