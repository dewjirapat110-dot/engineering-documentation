# Simulation experiments

The initial 82 µH model established boost operation. A duty sweep brought the output close to 12 V and exposed excessive inductor current ripple at the near-rated operating point. An inductance sweep identified 150 µH as a candidate, followed by verification at the three specified input voltages. The results below come from the [common open-loop LTspice model](../simulation.md).

## Experiment sequence

| Experiment | Description | Main finding |
| --- | --- | --- |
| [EXP-01](../experiment-01.md) | Initial open-loop simulation | Output voltage exceeded 12 V at the initial duty. |
| [EXP-02](../experiment-02.md) | Duty-cycle optimization | Step 3 approached 12 V. Current ripple exceeded 30% with 82 µH. |
| [EXP-03](../experiment-03.md) | Inductance optimization | 150 µH provided more current ripple margin and advanced to input-voltage testing. |
| [EXP-04](../experiment-04.md) | Input-voltage range verification | Current and output voltage ripple limits were met at 3.0, 3.7 and 4.2 V input. |
| EXP-05 | Component tolerance analysis | Pending |
| EXP-06 | Input source impedance and ripple | Pending |
| EXP-07 | Real component model validation | Pending |
| EXP-08 | Detailed efficiency verification | Pending |

## Requirement verification

The table summarizes the [design requirements](../requirements.md) for the 150 µH model at the three EXP-04 test points unless an earlier configuration is listed.

| Check | Result or remaining work | Status |
| --- | --- | --- |
| Output voltage | 11.959264–12.001643 V against a 12 V target. Formal tolerance TBD. | Preliminary |
| Output voltage ripple | Worst case 96.893 mVpp at 3.0 V input, below 120 mVpp. | Pass at tested conditions |
| Input voltage ripple | 30 mVpp limit. The ideal source prevents meaningful validation at the converter input terminals. | Not verified |
| Inductor current ripple, 82 µH baseline | 36.202875% at the selected EXP-02 point, above 30%. | Fail |
| Inductor current ripple, 150 µH candidate | Worst case 24.285538% at 4.2 V input, below 30%. | Pass at tested conditions |
| CCM operation | Minimum current remained positive in all three test cases. | Pass at tested conditions |
| Peak inductor current | Highest measured value was 1.145079 A at 3.0 V input. Physical saturation and current-limit margins remain open. | Preliminary |
| Efficiency | Average-based power-stage estimates span 92.70–94.95%. The ≥85% system target includes auxiliary consumption. | Preliminary |
| Component tolerance | The −10% inductance estimate gives up to 26.984% relative ripple. Combined corners remain to be simulated. | Preliminary |
| Official component model verification | Validate manufacturer models for selected physical parts. | Pending |
| Hardware validation | Prototype and bench measurements are pending. | Pending |
