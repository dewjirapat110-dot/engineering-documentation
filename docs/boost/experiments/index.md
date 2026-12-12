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
| [EXP-07](../experiment-07.md) | Rated operating point verification | Approximately 3 W at all three battery voltages. Minimum-battery efficiency failed at 200 mΩ. |
| [EXP-07A](../experiment-07a.md) | Minimum battery voltage | 2.997802 W and 84.618281% battery-to-load efficiency. Duty mapping unconfirmed. |
| [EXP-07B](../experiment-07b.md) | Nominal battery voltage | 2.989088 W and 89.345784% battery-to-load efficiency. Duty mapping unconfirmed. |
| [EXP-07C](../experiment-07c.md) | Maximum battery voltage | 2.995972 W and 91.231138% battery-to-load efficiency. Log confirms 67% duty. |

## Roadmap

1. **Mathematical modeling.** Completed at preliminary design level.
2. **Preliminary component sizing.** Completed.
3. **Exploratory open-loop simulation.** Completed at current scope.
4. **Rated operating point verification.** Completed for the selected simulation points. Efficiency at 3.0 V with 200 mΩ remains unresolved.
5. **Actual component selection and manufacturer model verification.** Next phase. [Component selection preparation](../prototype-v1.md#component-selection-preparation)
6. **Detailed schematic and BOM.** Pending.
7. **Startup, protection, electrical stress and tolerance verification.** Pending.
8. **Prototype V1.0 open-loop bench testing.** Pending.
9. **Prototype V1.1 STM32 PWM, ADC and closed-loop regulation.** Pending.
10. **Prototype V1.2 integrated protection and auxiliary power.** Pending.
11. **Hardware validation.** Pending.

## Requirement verification

The [design requirements](../requirements.md) define the targets. The latest evidence covers the three selected 48 Ω operating points with 200 mΩ assumed source resistance. See [EXP-07](../experiment-07.md) for the operating-point table and boundaries.

| Check | Result or remaining work | Status |
| --- | --- | --- |
| DC output voltage, target 12 V | 11.978127–11.995561 V. All three are within the provisional ±1% evaluation band. Formal tolerance is TBD. | Pass against provisional criterion in simulation |
| Rated output power, target 3 W | 2.989088–2.997802 W into 48 Ω. Approximately rated output demonstrated at the three tested voltages. Earlier EXP-06D reached 2.732685 W at 48 Ω. | Demonstrated in simulation |
| Output voltage ripple ≤120 mVpp | Maximum 102.524757 mVpp at 3.0 V. EXP-06D's exploratory cases at 24 Ω and below exceed the limit. | Pass at selected rated points |
| Input voltage ripple ≤30 mVpp | Maximum 8.893967 mVpp at 4.2 V. | Pass at selected rated points |
| Inductor current ripple ≤30%, initial 82 µH baseline | 36.202875% at the selected EXP-02 point. | Fail for initial baseline |
| Inductor current ripple ≤30%, 150 µH candidate | Maximum 22.904174% at 4.2 V in EXP-07. EXP-05 reached 26.980432% across its ideal-source ±10% inductance sweep at fixed DCR. | Pass at tested conditions |
| CCM at rated load | Minimum currents of 1.111655, 0.821750 and 0.692256 A at 3.0, 3.7 and 4.2 V. | Pass at selected rated points |
| Peak and RMS inductor current | Maximum 1.249998 A peak and 1.181588 A RMS at 3.0 V. Physical saturation, thermal and protection margins remain open. | Preliminary |
| Battery-to-load efficiency | 84.618281% at 3.0 V and 200 mΩ. 89.345784% at 3.7 V and 91.231138% at 4.2 V. | Fail at 3.0 V. Preliminary pass at 3.7 and 4.2 V. |
| Full system efficiency ≥85%, including auxiliaries | Measure MCU, gate driver and supply losses in the complete system. Resolve the 3.0 V deficiency. | Pending |
| Minimum input terminal voltage | Observed 2.759993 V at 3.0 V upstream. Define the supported terminal minimum and undervoltage threshold. | Pending |
| Manufacturer model and combined tolerance verification | Verify parts and model interactions across capacitance, ESR, inductance, bias, DCR, temperature and parasitics. | Pending |
| Startup, overload, electrical stress and protection | Verify drive, startup current and overshoot, switch-node peaks, overload, protection thresholds and direct diode conduction with PWM disabled. | Pending |
| Closed-loop regulation and hardware validation | Implement the loop and validate on the bench, including line and load response and all pending requirements. | Pending |
