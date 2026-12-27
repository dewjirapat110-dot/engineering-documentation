# Component selection and BOM

**Preliminary.** The [Prototype V1 component table](prototype-v1.md#component-candidates) records quantities, ordering references and datasheet links. No release for fabrication has been issued.

| Candidate | Representation in [EXP-09](experiment-09-setup.md) | Review still needed |
| --- | --- | --- |
| Molicel INR-18650-P28A | DC source with 20 mΩ cell estimate and assumed 180 mΩ path | Cell and installed path impedance under load |
| [Bourns 2114-H-RC](experiment-09.md#component-decision) | 150 µH with 62 mΩ DCR | Bias, saturation, core loss and temperature |
| IRLZ44N | MODPEX SPICE3 subcircuit replaces the EXP-07 approximate VDMOS | Manufacturer provenance unconfirmed. Check switching and conduction at the intended drive |
| Diotec MBR360 | LTspice MBRS360 proxy | Forward drop, pulse ratings and thermal margin |
| Nichicon RNS1C470MDS1JX | 2 × 47 µF with 42 mΩ each | Exact suffix and ESR |
| Panasonic EEUFR1E101 | 2 × 100 µF with 130 mΩ each | Catalog impedance treated as resistance. Check frequency dependence |
| TC4420CPA | Ideal PWM source with series resistance | Supply, logic compatibility and actual driver losses |
| STM32 NUCLEO-F446RE | Controller and board consumption excluded | Timing and auxiliary power measurements |

Commercial identities describe candidate hardware. The available records establish no manufacturer provenance for the MOSFET subcircuit. Review [rating checks](prototype-v1.md#component-selection-preparation) before approving substitutions or ordering variants.
