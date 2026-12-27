# Preliminary Prototype V1 design

**Procurement only.** [EXP-09](experiment-09.md) selects the 2114-H-RC. Complete [schematic](schematic.md), soft-start and independent [overcurrent protection](protection.md) before testing.

Fabrication and battery-powered operation are pending approval.

## Established requirements

The [design requirements](requirements.md) define the 3.0–4.2 V battery range (3.7 V nominal) and 12 V, 3 W rated operating point (250 mA into 48 Ω) at 100 kHz. They also define the efficiency, ripple and CCM targets. The [verification matrix](verification.md) tracks simulation evidence and outstanding checks.

## Preliminary design decisions

| Parameter | Baseline |
| --- | --- |
| Topology | Non-synchronous boost converter |
| Inductance | 150 µH |
| Input capacitors | 2 × 47 µF, provisional ESR screening at ≤130 mΩ per capacitor |
| Output capacitors | 2 × 100 µF / 25 V |
| Switching frequency | 100 kHz |
| Rated output | 12 V, 3 W |
| Control | STM32-based digital voltage feedback using PWM and ADC sensing |
| Gate drive | Dedicated low-side driver |
| Initial driver supply | Independent regulated 5 V bench rail, subject to datasheet and gate-drive verification |

## Component candidates

See the [BOM and simulation assumptions](bom.md) for the distinction between candidates and models.

| Component | Manufacturer | Part Number | Quantity | Manufacturer review |
| --- | ---: | ---: | ---: | ---: |
| Battery | [Molicel](https://www.molicel.com/wp-content/uploads/INR18650P28A-V1-80093.pdf) | INR-18650-P28A | 1 | 2.8 Ah typical, 20 mΩ DC at 10 A for 1 s |
| Inductor | [Bourns](https://www.bourns.com/docs/product-datasheets/2100_series.pdf) | 2114-H-RC | 1 | 150 µH, 62 mΩ DCR catalog entry |
| MOSFET | [Infineon](https://www.infineon.com/part/IRLZ44N) | IRLZ44N / IRLZ44NPbF | 1 | IRLZ44NPBF ordering code, 55 V |
| Schottky diode | [Diotec](https://diotec.com/request/datasheet/mbr360.pdf) | MBR360 | 1 | 60 V, 3 A under specified conditions |
| Input capacitor | [Nichicon](https://www.nichicon.co.jp/english/series_items/catalog_pdf/e-rns.pdf) | RNS1C470MDS1JX | 2 | RNS series. Exact suffix and 42 mΩ pending |
| Output capacitor | [Panasonic](https://industrial.panasonic.com/cdbs/www-data/pdf/RDF0000/ABA0000C1259.pdf) | EEUFR1E101 | 2 | FR series base code located. Confirm suffix and impedance conditions |
| Gate driver | [Microchip](https://www.microchip.com/en-us/product/tc4420) | TC4420CPA | 1 | TC4420 family. Confirm CPA package and drive ratings |
| MCU development board | [STMicroelectronics](https://www.st.com/en/evaluation-tools/nucleo-f446re.html) | NUCLEO-F446RE | 1 | Board identity confirmed. Power draw pending |

Availability, exact ordering variants, operating conditions, protection and hardware tests remain open. The BOM is preliminary. The [EXP-09 configuration](experiment-09-setup.md) uses 62 mΩ winding resistance, 42 mΩ per input capacitor and 130 mΩ per output capacitor.

## Selected simulation references

| Parameter | Observed value |
| --- | ---: |
| Maximum selected steady-state duty | 77% |
| Minimum selected converter terminal voltage | 2.762095 V |
| Maximum selected steady-state inductor current | 1.249563 A |
| Maximum selected inductor RMS current | 1.180487 A |
| Maximum selected steady-state VDS | 12.472268 V |
| Maximum selected startup inductor current | 5.648852 A |
| Maximum selected startup VDS | 13.312714 V |
| Maximum selected startup output voltage | 12.961478 V |

These [EXP-08](experiment-08.md) observations guide schematic review. Apply tolerance, thermal and transient margins before setting ratings or protection thresholds.

## Component selection preparation

Historical basis. Use the [observed EXP-07 extrema](experiment-07.md#observed-extrema-for-component-screening) to shortlist actual manufacturer part numbers and review their models. At 3.0 V upstream, the converter terminal voltage reached 2.759993 V, with 1.249998 A peak and 1.181588 A RMS in the inductor. Battery-to-load efficiency was 84.618281%, giving a negative auxiliary budget of 15.91 mW at the attained output. Prioritize source impedance and low-loss parts while checking the gate-drive power trade-off. Derive rating and protection margins from the additional tolerance, temperature and transient analysis.

| Function | Datasheet and design checks |
| --- | --- |
| Inductor | Nominal inductance and tolerance, effective inductance under DC bias, saturation and RMS current ratings, DCR, core loss at 100 kHz and temperature rise. |
| MOSFET | Drain-source voltage and drain current ratings, on-resistance at the intended gate voltage, gate charge, switching behavior, safe operating area, thermal resistance and switch-node overshoot margin. |
| Diode | Reverse voltage, average and peak forward current, forward voltage at operating current, reverse leakage, junction capacitance or reverse recovery, and thermal performance. |
| Input and output capacitors | Nominal and effective capacitance, voltage ratings, ESR at switching frequencies, ripple-current rating, temperature performance, lifetime, ESL and layout. |
| Gate driver | Supply range, STM32 logic compatibility, peak source and sink currents, gate charge capability, propagation delay, dissipation and auxiliary input power. |
| Battery and input source | Actual source resistance and load sag, discharge capability, minimum permitted terminal voltage, protection behavior and wiring and connector resistance. |

See [measured branch losses](experiment-08.md#power-accounting) and the [roadmap](roadmap.md).
