# Preliminary Prototype V1 design

**Preliminary rated operating points demonstrated in simulation. Detailed component selection is the next phase. Efficiency at the minimum battery voltage and assumed 200 mΩ source resistance remains an open design issue.**

Fabrication and battery-powered operation are pending approval.

## Established requirements

The [design requirements](requirements.md) define the 3.0–4.2 V battery range (3.7 V nominal) and 12 V, 3 W rated operating point (250 mA into 48 Ω) at 100 kHz. They also define the efficiency, ripple and CCM targets. The [verification matrix](experiments/index.md#requirement-verification) tracks simulation evidence and outstanding checks.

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

## Simulation assumptions

The inductor model uses 70 mΩ DCR. Open-loop simulations use fixed PWM and approximate semiconductor models. Each [experiment](experiments/index.md) records its own source impedance, capacitor values and ESR.

## Component candidates

| Function | Candidate |
| --- | --- |
| MOSFET | IRLZ44N |
| Diode | MBR360 |
| Low-side gate driver | TC4420 |
| MCU platform | STM32 NUCLEO, exact model TBD |

Final selections, schematic, layout and BOM are TBD. See [hardware implementation](hardware.md) for the gate-drive architecture and [the roadmap](experiments/index.md#roadmap) for the checks required before bench bring-up.

## Component selection preparation

Use the [observed EXP-07 extrema](experiment-07.md#observed-extrema-for-component-screening) to shortlist actual manufacturer part numbers and review their models. At 3.0 V upstream, the converter terminal voltage reached 2.759993 V, with 1.249998 A peak and 1.181588 A RMS in the inductor. Battery-to-load efficiency was 84.618281%, giving a negative auxiliary budget of 15.91 mW at the attained output. Prioritize source impedance and low-loss parts while checking the gate-drive power trade-off. Derive rating and protection margins from the additional tolerance, temperature and transient analysis.

| Function | Datasheet and design checks |
| --- | --- |
| Inductor | Nominal inductance and tolerance, effective inductance under DC bias, saturation and RMS current ratings, DCR, core loss at 100 kHz and temperature rise. |
| MOSFET | Drain-source voltage and drain current ratings, on-resistance at the intended gate voltage, gate charge, switching behavior, safe operating area, thermal resistance and switch-node overshoot margin. |
| Diode | Reverse voltage, average and peak forward current, forward voltage at operating current, reverse leakage, junction capacitance or reverse recovery, and thermal performance. |
| Input and output capacitors | Nominal and effective capacitance, voltage ratings, ESR at switching frequencies, ripple-current rating, temperature performance, lifetime, ESL and layout. |
| Gate driver | Supply range, STM32 logic compatibility, peak source and sink currents, gate charge capability, propagation delay, dissipation and auxiliary input power. |
| Battery and input source | Actual source resistance and load sag, discharge capability, minimum permitted terminal voltage, protection behavior and wiring and connector resistance. |

## Planned loss characterization

**Pending.** Characterize component-level losses alongside manufacturer component selection. These proposed directives cover source and winding resistance and the capacitor ESR branches. Verify instance names, branch currents and resistance bindings against the schematic before use. MOSFET, diode, magnetic core and gate-drive losses still need separate characterization.

~~~spice
.meas tran PSOURCE_LOSS AVG (I(V1)*I(V1)*{RS}) FROM 40m TO 50m

.meas tran PL_COPPER AVG (I(L1)*I(L1)*{DCR}) FROM 40m TO 50m

.meas tran PCIN1 AVG (I(Cin1)*I(Cin1)*{ESR_CIN}) FROM 40m TO 50m
.meas tran PCIN2 AVG (I(Cin2)*I(Cin2)*{ESR_CIN}) FROM 40m TO 50m

.meas tran PCOUT1 AVG (I(Cout1)*I(Cout1)*{ESR_COUT}) FROM 40m TO 50m
.meas tran PCOUT2 AVG (I(Cout2)*I(Cout2)*{ESR_COUT}) FROM 40m TO 50m

.meas tran PCAP_LOSS PARAM PCIN1+PCIN2+PCOUT1+PCOUT2
~~~
