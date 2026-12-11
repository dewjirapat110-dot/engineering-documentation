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
| [EXP-06B](../experiment-06b.md) | Input capacitance sweep | Completed. Supports the preliminary input bank. |
| [EXP-06C](../experiment-06c.md) | Input capacitor ESR sensitivity | Completed. All tested ESR values met the input ripple limit at the tested point. |
| [EXP-06D](../experiment-06d.md) | Fixed-duty load sweep | Completed. Output droop across load supports adding feedback. |

## Roadmap

The project is moving from exploratory simulation to implementation. See the [preliminary Prototype V1 design](../prototype-v1.md). Run further sweeps when they address a specific requirement or engineering risk.

1. **Rated operating point verification.** Determine duty cycles for approximately 12 V across 48 Ω at upstream battery voltages of 3.0, 3.7 and 4.2 V. Verify ripple, CCM, peak current and total efficiency. Define the supported minimum converter terminal voltage. Retain the 3 W target unless a change is explicitly approved.
2. **Real component verification.** Select manufacturer part numbers and check datasheets for effective inductance under DC bias, saturation current, DCR, ESR, voltage and ripple-current ratings, and thermal limits. Substitute manufacturer models where suitable. Develop the preliminary schematic and BOM.
3. **Startup, protection and electrical stress verification.** Check gate drive, MOSFET voltage stress, startup current and output overshoot. Define overcurrent, overvoltage and undervoltage protection. Account for direct diode conduction with PWM disabled. Establish basic protection and current-limited bring-up before enabling switching. Connect a lithium-ion battery only after the relevant startup and protection checks pass.

### Prototype milestones

1. **V1.0** — Open-loop bench power stage.
2. **V1.1** — STM32 PWM, ADC sensing and closed-loop voltage regulation.
3. **V1.2** — Integrated protection and auxiliary power.
4. **Hardware validation** — Verify the assembled converter against the design requirements.

## Requirement verification

These results summarize the [design requirements](../requirements.md) across the simulation sequence. EXP-05 uses an ideal source and a 48 Ω load near its nominal power. The same resistor absorbs 2.588–2.947 W in EXP-06A because the mean output voltage falls below 12 V.

| Check | Result or remaining work | Status |
| --- | --- | --- |
| DC output and rated power | EXP-04 achieved 11.959264–12.001643 V with an ideal source. EXP-06A reached a minimum of 11.145759 V and all cases delivered less than 3 W. Formal voltage tolerance is TBD. EXP-06D reached 11.452872 V and 2.732685 W at 48 Ω. | Rated verification pending |
| Output voltage ripple | Worst case 96.893 mVpp in EXP-04, 97.078 mVpp in EXP-05 and 94.906 mVpp in EXP-06A, against 120 mVpp. EXP-06D measured 80.153 mVpp at 48 Ω and exceeded 120 mVpp at 24 Ω and below. | Rated verification pending |
| Input voltage ripple | EXP-06A reached 8.684 mVpp at the converter terminals, below 30 mVpp at the attained load power. EXP-06B and EXP-06C peaked at 11.0445 and 11.84034 mVpp respectively. | Rated verification pending |
| Inductor current ripple, 82 µH baseline | 36.202875% at the selected EXP-02 point, above 30%. | Fail |
| Inductor current ripple, 150 µH candidate | Worst case 24.285538% nominal in EXP-04, 26.980432% with ±10% inductance in EXP-05 and 24.309781% with source resistance in EXP-06A. | Pass at tested conditions |
| CCM operation | All EXP-04, EXP-05 and EXP-06A cases had positive minimum current. The lowest minima in EXP-05 and EXP-06A were 0.650898 A and 0.637617 A. All seven EXP-06D cases also remained in CCM. | Rated verification pending |
| Peak inductor current | Highest in EXP-04 was 1.145079 A at 3.0 V. EXP-05 reached 1.153213 A at 135 µH and 3.0 V. Physical saturation and current-limit margins remain open. | Preliminary |
| Efficiency | EXP-04 estimated 92.70–94.95% for the ideal-source power stage. EXP-06A estimated 86.40–94.09% battery to load at reduced power. EXP-06D measured 89.9920% at 48 Ω with source loss included and auxiliary power excluded. The ≥85% rated system target includes auxiliary consumption. | Preliminary |
| Inductance tolerance | EXP-04 predicted 26.984% worst-case relative ripple at −10%. EXP-05 confirmed the modeled inductance corner at fixed DCR. | Pass at tested conditions |
| Combined component tolerances | Variation in DCR, bias, temperature, capacitance and parasitics is still open. | Pending |
| Minimum input terminal voltage | With 3.0 V upstream, EXP-06A measured means below 3.0 V at the converter. Define the supported terminal minimum and undervoltage protection threshold. | Pending |
| Rated-power verification | Repeat ripple and efficiency checks with source impedance while delivering 12 V and 3 W. | Pending |
| Official component model verification | Validate manufacturer models for selected physical parts. | Pending |
| Startup, protection and electrical stress | Verify gate drive, switch stress, startup current, overshoot and protection behavior before battery operation. | Pending |
| Hardware validation | Prototype and bench measurements are pending. | Pending |
