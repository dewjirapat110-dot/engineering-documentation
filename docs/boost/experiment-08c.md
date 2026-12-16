# EXP-08C — Minimum battery voltage verification (3.0 V)

!!! info "Component-Based Design Verification"
    EXP-08 uses the selected-component configuration to guide preliminary prototype decisions. Open-loop simulations cannot establish hardware performance or final approval.

**Simulation date:** December 13, 2026

## Objective and hypothesis

Test the low end of the battery range. Greater current increases source sag and should require the longest on-time. The ideal CCM relation $V_{out}=V_{in}/(1-D)$ predicts the direction of the change. Source sag and device losses shift the actual operating point.

## Configuration and reproduction

Use the [common LTspice setup](experiment-08-setup.md) at 100 kHz and 48 Ω. Replace the VBAT and DUTY lines with the following settings. Compare the 40–50 ms mean with 11.88–12.12 V and extract startup maxima over 0–50 ms.

~~~spice
.param VBAT=3.0
.step param DUTY list 0.765 0.770 0.775
~~~

## Measurement results

| Parameter | Step 1 | Step 2 | Step 3 |
| --- | ---: | ---: | ---: |
| Duty (%) | 76.5 | 77 | 77.5 |
| VIN_AVG (V) | 2.77366 | 2.76404 | 2.75383 |
| VIN_MIN (V) | 2.77173 | 2.76209 | 2.75187 |
| VIN_PP (V) | 0.00298595 | 0.00299525 | 0.00300312 |
| VOUT_AVG (V) | 11.8306 | 12.0501 | 12.2762 |
| VOUT_PP (V) | 0.0934353 | 0.0968294 | 0.100419 |
| IL_AVG (A) | 1.13169 | 1.17979 | 1.23087 |
| IL_MAX (A) | 1.20135 | 1.24956 | 1.30074 |
| IL_MIN (A) | 1.06189 | 1.10987 | 1.16086 |
| IL_RMS (A) | 1.13242 | 1.18049 | 1.23154 |
| IL_RIPPLE_PCT | 12.3232 | 11.8405 | 11.3641 |
| PIN (W) | 3.39508 | 3.53937 | 3.69262 |
| POUT (W) | 2.91592 | 3.02511 | 3.13969 |
| Efficiency (%) | 85.8867 | 85.4704 | 85.0262 |
| PLOSS (W) | 0.479156 | 0.514257 | 0.552924 |
| IL_STARTUP_MAX (A) | 5.55019 | 5.64296 | 5.73745 |
| VOUT_STARTUP_MAX (V) | 12.1133 | 12.3038 | 12.5017 |
| VDS_MAX (V) | 12.2471 | 12.4723 | 12.7041 |
| VDS_STARTUP_MAX (V) | 12.4732 | 12.6663 | 12.8667 |
| PGATE_NET (W) | 0.0148127 | 0.0148463 | 0.01488 |
| PAUX_BUDGET (W) | 0.0354182 | 0.0195863 | 0.00113963 |

[Full-precision CSV](data/exp-08c-sweep.csv). Efficiency uses battery power alone. Percentages, power differences and budgets are calculated from the reported LTspice measurements.

## Verification and decision

Select step 2 (77.0%). Only this step meets the band. The input falls to 2.762 V at the terminals. The 19.586 mW allowance falls to 4.740 mW after modeled gate drive, leaving system efficiency unresolved.

Every listed case meets the 30 mVpp input, 120 mVpp output and 30% current ripple limits. Positive minimum current confirms CCM. Battery efficiency exceeds 85% before auxiliary loads. Fixed duty and nominal components with a resistive source cannot establish regulation, startup safety or hardware performance.

See the [combined loss and startup analysis](experiment-08.md) and [verification matrix](verification.md).

<!-- Reserved for images/exp-08c-output-voltage.png -->
