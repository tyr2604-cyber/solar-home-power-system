# 1. The BMS owns the battery limits, not the inverter

**Status:** accepted

## Context
Stock hybrid inverters derate from about 48 V. A 14S NMC pack is only empty at 42 V, so a third of the energy was available at reduced power, and the inverter, which cannot see individual cells, decided when the house went dark.

## Decision
Re-tune the inverter's voltage sensing and cut-off to sit *below* the BMS cut-off (42 V). The BMS, which measures every cell, is the only component that ends a discharge.

## Consequences
- Full rated power until the pack is almost empty.
- Protection quality now depends entirely on the BMS, so its MOSFETs were upgraded (ADR 2) and the EMS keeps an 8 % planning reserve on top.
