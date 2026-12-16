# EXP-08B — Nominal battery voltage verification (3.7 V)

!!! info "Component-Based Design Verification"
    EXP-08 uses the selected-component configuration to guide preliminary prototype decisions. Open-loop simulations cannot establish hardware performance or final approval.

**Simulation date:** December 13, 2026

## Objective and hypothesis

Recover 12 V after the initial overshoot in mean voltage. Reducing duty should reduce gain and load power. The ideal CCM relation $V_{out}=V_{in}/(1-D)$ predicts the direction of the change. Source sag and device losses shift the actual operating point.

## Configuration and reproduction

Use the [common LTspice setup](experiment-08-setup.md) at 100 kHz and 48 Ω. Replace the VBAT and DUTY lines with the following settings. Compare the 40–50 ms mean with 11.88–12.12 V and extract startup maxima over 0–50 ms.

~~~spice
.param VBAT=3.7
.step param DUTY list 0.705 0.7075 0.710
~~~

## Measurement results

| Parameter | Step 1 | Step 2 | Step 3 |
| --- | ---: | ---: | ---: |
| Duty (%) | 70.5 | 70.75 | 71 |
| VIN_AVG (V) | 3.52043 | 3.51737 | 3.51422 |
| VIN_MIN (V) | 3.51828 | 3.5152 | 3.51204 |
| VIN_PP (V) | 0.00347424 | 0.00348353 | 0.00349474 |
| VOUT_AVG (V) | 11.9643 | 12.0589 | 12.1549 |
| VOUT_PP (V) | 0.0779734 | 0.0789528 | 0.0800915 |
| IL_AVG (A) | 0.897829 | 0.91317 | 0.928904 |
| IL_MAX (A) | 0.980303 | 0.995828 | 1.01175 |
| IL_MIN (A) | 0.815206 | 0.830357 | 0.845903 |
| IL_RMS (A) | 0.899108 | 0.914434 | 0.930152 |
| IL_RIPPLE_PCT | 18.3885 | 18.1205 | 17.8541 |
| PIN (W) | 3.32197 | 3.37873 | 3.43695 |
| POUT (W) | 2.98217 | 3.02955 | 3.07798 |
| Efficiency (%) | 89.7712 | 89.6653 | 89.5558 |
| PLOSS (W) | 0.339797 | 0.349181 | 0.358961 |
| IL_STARTUP_MAX (A) | 5.64885 | 5.69421 | 5.74031 |
| VOUT_STARTUP_MAX (V) | 12.7037 | 12.7855 | 12.868 |
| VDS_MAX (V) | 12.3521 | 12.4488 | 12.5466 |
| VDS_STARTUP_MAX (V) | 13.0588 | 13.1402 | 13.2237 |
| PGATE_NET (W) | 0.0146834 | 0.0146988 | 0.0147144 |
| PAUX_BUDGET (W) | 0.186468 | 0.185445 | 0.184213 |

[Full-precision CSV](data/exp-08b-sweep.csv). Efficiency uses battery power alone. Percentages, power differences and budgets are calculated from the reported LTspice measurements.

## Verification and decision

Select step 1 (70.5%). Steps 1 and 2 meet the band. Step 1 misses the target by only 35.7 mV versus 58.9 mV for step 2. Step 3 exceeds 12.12 V.

Every listed case meets the 30 mVpp input, 120 mVpp output and 30% current ripple limits. Positive minimum current confirms CCM. Battery efficiency exceeds 85% before auxiliary loads. Fixed duty and nominal components with a resistive source cannot establish regulation, startup safety or hardware performance.

See the [combined loss and startup analysis](experiment-08.md) and [verification matrix](verification.md).

<!-- Reserved for images/exp-08b-output-voltage.png -->
<!-- Reserved for images/exp-08b-inductor-current.png -->
<!-- Reserved for images/exp-08b-startup-current.png -->
