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
| [EXP-08](../experiment-08.md) | Selected component verification | Near-rated operation at all three voltages. Only 4.74 mW remains at 3.0 V after modeled gate drive. |

## Roadmap

**Preliminary Power Stage Steady-State Verification Complete — Detailed Schematic and Protection Design Next**

| Phase | Status |
| --- | ---: |
| Phase 01 - Design Requirements | Established |
| Phase 02 - Mathematical Design | Completed |
| Phase 03 - Preliminary Simulation | Completed |
| Phase 04 - Preliminary Component Selection | Completed |
| Phase 05 - MOSFET Model Integration | Completed |
| Phase 06 - Selected Steady-State Verification | Completed |
| Phase 07 - Schematic and Protection Design | Next |
| Phase 08 - Hardware Prototype V1 | Pending |
| Phase 09 - Open-Loop Hardware Verification | Pending |
| Phase 10 - STM32 Digital Closed-Loop Control | Pending |
| Phase 11 - Final System Validation | Pending |

1. Verify exact candidate component datasheets.
2. Complete the preliminary BOM review.
3. Design the complete schematic.
4. Design independent hardware overcurrent protection.
5. Define undervoltage and overvoltage protection.
6. Design voltage and current sensing interfaces.
7. Design the gate-driver supply architecture.
8. Establish safe startup and shutdown behavior.
9. Prepare the hardware prototype.
10. Conduct initial testing using a current-limited bench supply.

## Requirement verification

[EXP-08](../experiment-08.md) covers three selected points at 48 Ω, nominal components and 200 mΩ assumed source resistance. The ±1% band remains provisional. See [requirements](../requirements.md) for the full-system boundary.

| Requirement | EXP-08 status |
| --- | ---: |
| Approximately 12 V at selected rated operating points | Preliminary pass |
| Provisional ±1% DC output tolerance | Pass at selected points |
| Approximately 3 W output | Near-rated demonstrated |
| Input ripple ≤30 mVpp | Simulation pass |
| Output ripple ≤120 mVpp | Simulation pass |
| Inductor current ripple ≤30% | Simulation pass |
| CCM at selected operating points | Simulation pass |
| Battery-to-load efficiency ≥85% | Preliminary pass |
| Efficiency including modeled net gate-drive power ≥85% | Preliminary pass |
| Full-system efficiency ≥85% | Pending |
| Actual battery impedance | Pending |
| Startup protection | Pending |
| Component electrical and thermal ratings | Pending final review |
| Closed-loop voltage regulation | Pending |
| PCB and parasitic validation | Pending |
| Hardware verification | Pending |

### Historical evidence through EXP-07



The [design requirements](../requirements.md) define the targets. The EXP-07 evidence covers the three selected 48 Ω operating points with 200 mΩ assumed source resistance. See [EXP-07](../experiment-07.md) for the operating-point table and boundaries.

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
