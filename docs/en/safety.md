**English** · [Deutsch](../de/safety.md) · [← Back to README](../../README.md)

# Safety

> This is documentation of personal engineering work, **not a building guide**. Lithium batteries store enough energy to start fires that are very hard to extinguish, and inverters work with mains voltage. Work on mains installations must follow local regulations and is often reserved for licensed electricians.

| Risk | How it is handled in this project |
|---|---|
| Cell overheating while assembling | spot welding instead of soldering on cells; soldering only on terminals, in short bursts |
| Over-charge / over-discharge | BMS cell-level cut-offs; inverter cut-off set *below* the BMS so the BMS acts first; 8 % planning reserve in the EMS |
| Over-current | upgraded BMS MOSFETs sized above the inverter rating; fused main battery cable |
| Heat during fast charge | FAST mode only in short windows, 80 % SoC cap, fans + liquid cooling at max, derating from 35 °C, pause at 45 °C |
| Charging when cold | charging blocked below 0 °C (lithium plating) |
| Short circuits during assembly | insulated tools, insulation boards between cell ends and bus plates, pack built with the main path open |
| Mechanical stress on pouch cells | cells clamped in a frame with even pressure, no sharp edges |
