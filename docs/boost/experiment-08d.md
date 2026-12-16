# EXP-08D — Maximum battery voltage verification (4.2 V)

!!! info "Component-Based Design Verification"
    EXP-08 uses the selected-component configuration to guide preliminary prototype decisions. Open-loop simulations cannot establish hardware performance or final approval.

**Simulation date:** December 13, 2026

## Objective and hypothesis

Test the highest upstream voltage. A shorter on-time should suffice, but lower average current can increase relative ripple. The ideal CCM relation $V_{out}=V_{in}/(1-D)$ predicts the direction of the change. Source sag and device losses shift the actual operating point.

## Configuration and reproduction

Use the [common LTspice setup](experiment-08-setup.md) at 100 kHz and 48 Ω. Replace the VBAT and DUTY lines with the following settings. Compare the 40–50 ms mean with 11.88–12.12 V and extract startup maxima over 0–50 ms.

~~~spice
.param VBAT=4.2
.step param DUTY list 0.655 0.660 0.665
~~~

## Measurement results

| Parameter | Step 1 | Step 2 | Step 3 |
| --- | ---: | ---: | ---: |
| Duty (%) | 65.5 | 66 | 66.5 |
| VIN_AVG (V) | 4.0505 | 4.04604 | 4.04138 |
| VIN_MIN (V) | 4.0483 | 4.04381 | 4.03913 |
| VIN_PP (V) | 0.00369024 | 0.00371647 | 0.00374508 |
| VOUT_AVG (V) | 11.7523 | 11.9177 | 12.0874 |
| VOUT_PP (V) | 0.0688019 | 0.0703239 | 0.0719242 |
| IL_AVG (A) | 0.747522 | 0.769823 | 0.793114 |
| IL_MAX (A) | 0.836263 | 0.859091 | 0.882913 |
| IL_MIN (A) | 0.658635 | 0.680405 | 0.703167 |
| IL_RMS (A) | 0.749298 | 0.771568 | 0.794828 |
| IL_RIPPLE_PCT | 23.7622 | 23.2113 | 22.6633 |
| PIN (W) | 3.13959 | 3.23326 | 3.33108 |
| POUT (W) | 2.87744 | 2.95898 | 3.04385 |
| Efficiency (%) | 91.65 | 91.5172 | 91.3774 |
| PLOSS (W) | 0.262156 | 0.274272 | 0.287226 |
| IL_STARTUP_MAX (A) | 5.47967 | 5.56707 | 5.65581 |
| VOUT_STARTUP_MAX (V) | 12.8115 | 12.9615 | 13.1141 |
| VDS_MAX (V) | 12.1217 | 12.2892 | 12.4615 |
| VDS_STARTUP_MAX (V) | 13.161 | 13.3127 | 13.4656 |
| PGATE_NET (W) | 0.0145409 | 0.0145698 | 0.0145989 |
| PAUX_BUDGET (W) | 0.245627 | 0.247902 | 0.249925 |

[Full-precision CSV](data/exp-08d-sweep.csv). Efficiency uses battery power alone. Percentages, power differences and budgets are calculated from the reported LTspice measurements.

## Verification and decision

Select step 2 (66.0%). Its 82.3 mV absolute error is smaller than step 3’s 87.4 mV. Both meet the band. The selected minimum current of 0.680 A gives the smallest CCM margin of the three battery cases.

Every listed case meets the 30 mVpp input, 120 mVpp output and 30% current ripple limits. Positive minimum current confirms CCM. Battery efficiency exceeds 85% before auxiliary loads. Fixed duty and nominal components with a resistive source cannot establish regulation, startup safety or hardware performance.

See the [combined loss and startup analysis](experiment-08.md) and [verification matrix](verification.md).

<!-- Reserved for images/exp-08d-output-voltage.png -->
