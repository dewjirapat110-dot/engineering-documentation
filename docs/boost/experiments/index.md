# Simulation experiments

The initial 82 µH model established boost operation. A duty sweep brought the output close to 12 V and exposed excessive inductor current ripple at the near-rated operating point. An inductance sweep identified 150 µH as a candidate, followed by verification at the three specified input voltages. The results below come from the [common open-loop LTspice model](../simulation.md).

## Experiment sequence

| Experiment | Description | Main finding |
| --- | --- | --- |
| [EXP-01](../experiment-01.md) | Initial open-loop simulation | Output voltage exceeded 12 V at the initial duty. |
| [EXP-02](../experiment-02.md) | Duty-cycle optimization | Step 3 approached 12 V. Current ripple exceeded 30% with 82 µH. |
| [EXP-03](../experiment-03.md) | Inductance optimization | 150 µH provided more current ripple margin and advanced to input-voltage testing. |
| [EXP-04](../experiment-04.md) | Input-voltage range verification | Current and output voltage ripple limits were met at 3.0, 3.7 and 4.2 V input. |
| [EXP-05](../experiment-05.md) | Inductance tolerance analysis | The 150 µH candidate meets current and output ripple limits and stays in CCM at all nine ±10% sweep points. |
| [EXP-06A](../experiment-06a.md) | Input source resistance analysis | Input ripple reached 8.684 mVpp, while source drop reduced output voltage and delivered power. |

## Remaining experiments

| Experiment | Scope | Status |
| --- | --- | --- |
| [EXP-06B](../experiment-06b.md) | Input capacitance sweep | Planned |
| EXP-06C | ESR, ESL and wiring parasitics | Pending |
| EXP-06D | Rated-power verification | Pending |
| EXP-07 | Real component model validation | Pending |
| EXP-08 | Detailed efficiency verification | Pending |

## Requirement verification

These results summarize the [design requirements](../requirements.md) across the simulation sequence. EXP-05 uses an ideal source and a 48 Ω load near its nominal power. The same resistor absorbs 2.588–2.947 W in EXP-06A because the mean output voltage falls below 12 V.

| Check | Result or remaining work | Status |
| --- | --- | --- |
| DC output and rated power | EXP-04 achieved 11.959264–12.001643 V with an ideal source. EXP-06A reached a minimum of 11.145759 V and all cases delivered less than 3 W. Formal voltage tolerance is TBD. | Below target in EXP-06A |
| Output voltage ripple | Worst case 96.893 mVpp in EXP-04, 97.078 mVpp in EXP-05 and 94.906 mVpp in EXP-06A, against 120 mVpp. | Pass at tested conditions |
| Input voltage ripple | EXP-06A reached 8.684 mVpp at the converter terminals, below 30 mVpp at the attained load power. | Pass at tested conditions |
| Inductor current ripple, 82 µH baseline | 36.202875% at the selected EXP-02 point, above 30%. | Fail |
| Inductor current ripple, 150 µH candidate | Worst case 24.285538% nominal in EXP-04, 26.980432% with ±10% inductance in EXP-05 and 24.309781% with source resistance in EXP-06A. | Pass at tested conditions |
| CCM operation | All EXP-04, EXP-05 and EXP-06A cases had positive minimum current. The lowest minima in EXP-05 and EXP-06A were 0.650898 A and 0.637617 A. | Pass at tested conditions |
| Peak inductor current | Highest in EXP-04 was 1.145079 A at 3.0 V. EXP-05 reached 1.153213 A at 135 µH and 3.0 V. Physical saturation and current-limit margins remain open. | Preliminary |
| Efficiency | EXP-04 estimated 92.70–94.95% for the ideal-source power stage. EXP-06A estimated 86.40–94.09% battery to load at reduced power. The ≥85% rated system target includes auxiliary consumption. | Preliminary |
| Inductance tolerance | EXP-04 predicted 26.984% worst-case relative ripple at −10%. EXP-05 confirmed the modeled inductance corner at fixed DCR. | Pass at tested conditions |
| Combined component tolerances | Variation in DCR, bias, temperature, capacitance and parasitics is still open. | Pending |
| Minimum input terminal voltage | With 3.0 V upstream, EXP-06A measured means below 3.0 V at the converter. Define the supported terminal minimum and undervoltage protection threshold. | Pending |
| Rated-power verification | Repeat ripple and efficiency checks with source impedance while delivering 12 V and 3 W. | Pending |
| Official component model verification | Validate manufacturer models for selected physical parts. | Pending |
| Hardware validation | Prototype and bench measurements are pending. | Pending |
