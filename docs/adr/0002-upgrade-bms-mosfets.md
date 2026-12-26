# 2. Upgrade the BMS MOSFETs instead of buying a larger BMS

**Status:** accepted

## Context
At high load the stock BMS heated up and limited current below the inverter's rating.

## Decision
Replace the MOSFET bank by hand with lower-R<sub>DS(on)</sub>, higher-current parts (hot-air rework with controlled preheating).

## Consequences
- About 1.5× continuous current (≈100 A → ≈150 A) and less heat at the same load.
- Requires SMD rework skills; every board is load-tested before use.
