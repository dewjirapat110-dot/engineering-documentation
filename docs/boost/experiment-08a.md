# EXP-08A — Initial selected component operating point

!!! info "Component-Based Design Verification"
    EXP-08 uses the selected-component configuration to guide preliminary prototype decisions. Open-loop simulations cannot establish hardware performance or final approval.

**Simulation date:** December 13, 2026

## Objective and hypothesis

Check whether the earlier estimated 71.5% nominal command still delivers 12 V. Changes in conduction drops and switching behavior can shift the duty required for the same gain. The ideal CCM relation $V_{out}=V_{in}/(1-D)$ predicts the direction of the change. Source sag and device losses shift the actual operating point.

## Configuration and reproduction

Use the [common LTspice setup](experiment-08-setup.md) at 100 kHz and 48 Ω. Replace the VBAT and DUTY lines with the following settings. Compare the 40–50 ms mean with 11.88–12.12 V and extract startup maxima over 0–50 ms.

~~~spice
.param VBAT=3.7
.param DUTY=0.715
~~~

## Measurement results

| Parameter | Measured value |
| --- | ---: |
| VIN_AVG | 3.50769 V |
| VIN_MIN | 3.50549 V |
| VIN_PP | 0.00351834 V |
| VOUT_AVG | 12.3511 V |
| VOUT_PP | 0.0823402 V |
| VOUT_ERROR_PCT | 2.92566% |
| IL_AVG | 0.961572 A |
| IL_MAX | 1.04479 A |
| IL_MIN | 0.878194 A |
| IL_RMS | 0.962788 A |
| IL_PP | 0.166594 A |
| IL_RIPPLE_PCT | 17.3251% |
| IOUT_AVG | 0.257314 A |
| VDS_MAX | 12.7469 V |
| VGS_MAX | 4.99379 V |
| VGS_MIN | -1.36755e-05 V |
| IL_STARTUP_MAX | 5.83341 A |
| VOUT_STARTUP_MAX | 13.0366 V |
| VDS_STARTUP_MAX | 13.3939 V |
| PIN | 3.55782 W |
| POUT | 3.17812 W |
| EFFICIENCY | 89.3279% |
| PLOSS | 0.379692 W |
| PCELL_LOSS | 0.0184931 W |
| PPATH_LOSS | 0.166438 W |
| PSOURCE_LOSS | 0.184931 W |
| PCONV_IN | 3.37289 W |
| PCONV_LOSS | 0.194762 W |
| EFF_CONV | 94.2257% |
| POWER_BALANCE | 4.59611e-08 W |
| PL_COPPER | 0.0370784 W |
| PCAP_LOSS | 0.0118228 W |
| PDIODE | 0.0882247 W |
| PGATE_NET | 0.0147457 W |
| PAUX_BUDGET | 0.181153 W |

[Full-precision CSV](data/exp-08a-sweep.csv). Efficiency uses battery power alone. Percentages, power differences and budgets are calculated from the reported LTspice measurements.

## Verification and decision

Reject 71.5%. The mean is 12.351 V (+2.926%), outside the provisional band despite normal boost operation. Several parameters changed together, so the gain shift cannot be attributed to one part. Reduce duty in [EXP-08B](experiment-08b.md).

Every listed case meets the 30 mVpp input, 120 mVpp output and 30% current ripple limits. Positive minimum current confirms CCM. Battery efficiency exceeds 85% before auxiliary loads. Fixed duty and nominal components with a resistive source cannot establish regulation, startup safety or hardware performance.

See the [combined loss and startup analysis](experiment-08.md) and [verification matrix](verification.md).
