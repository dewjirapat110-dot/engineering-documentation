# Detailed schematic

**Pending.** The [EXP-08 netlist](experiment-08-setup.md) documents the simulation circuit. A fabrication schematic has yet to be reviewed.

| Circuit block | V1 design input | Decision to document |
| --- | --- | --- |
| Power stage | [Candidate BOM](bom.md) and 48 Ω rated load | Confirm footprints, polarity, ratings and source path |
| Gate drive | TC4420CPA candidate and proposed independent 5 V bench rail | Verify logic levels, rail sequencing and disabled state |
| Sensing | Planned STM32 ADC feedback | Define voltage scaling, current measurement, filtering and sampling points |
| Fault response | [Protection design](protection.md) | Document independent shutdown paths and recovery conditions |

Record the schematic revision alongside the BOM before [hardware implementation](hardware.md).
