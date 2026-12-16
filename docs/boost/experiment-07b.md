# EXP-07B — Nominal battery voltage

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

**Simulation date:** December 12, 2026

## Objective

Determine whether duty adjustment can recover approximately 12 V and 3 W into 48 Ω at 3.7 V upstream and 200 mΩ source resistance. [EXP-06A](experiment-06a.md) showed reduced output with source sag, and [EXP-06D](experiment-06d.md) demonstrated the limits of fixed-duty load regulation. The engineering expectation is that increasing duty can restore output near the design point, with source sag and losses setting the available efficiency headroom.

## Configuration and procedure

Use the [common baseline, PWM, schematic bindings and measurement directives](experiment-07-setup.md) including the additional power measurements. Sweep commanded duty at fixed load and battery voltage, integrate settled measurements over 40–50 ms, and select the step closest to 12 V average output.

~~~spice
.param VBAT=3.7
.step param DUTY 0.70 0.75 0.005
~~~

**Duty mapping unconfirmed.** This proposed sweep contains 11 steps and the supplied results contain 12. Treat step number as the authoritative independent variable. The duty shown for Step 4 is inferred from the start and increment of the proposed sweep. The actual run sequence and endpoint remain unverified.

## Sweep results

Supplied LTspice measurement summary. Efficiency, total loss and auxiliary budget are calculated from the measured powers. [Download the primary sweep CSV](data/exp-07b-sweep.csv).

| Step | Vout avg (V) | Pout (W) | Efficiency (%) | Total loss (W) | Auxiliary budget (W) |
|---:|---:|---:|---:|---:|---:|
| 1 | 11.490978 | 2.750899 | 89.942706 | 0.307603 | 0.177850 |
| 2 | 11.649426 | 2.827286 | 89.752531 | 0.322805 | 0.176128 |
| 3 | 11.811812 | 2.906658 | 89.556847 | 0.338943 | 0.173997 |
| 4 | 11.978127 | 2.989088 | 89.345784 | 0.356440 | 0.171046 |
| 5 | 12.148611 | 3.074781 | 89.124694 | 0.375196 | 0.167413 |
| 6 | 12.323421 | 3.163906 | 88.895629 | 0.395218 | 0.163118 |
| 7 | 12.502494 | 3.256524 | 88.653232 | 0.416804 | 0.157877 |
| 8 | 12.686069 | 3.352858 | 88.398728 | 0.440022 | 0.151658 |
| 9 | 12.874390 | 3.453142 | 88.128957 | 0.465141 | 0.144237 |
| 10 | 13.067499 | 3.557510 | 87.848014 | 0.492109 | 0.135687 |
| 11 | 13.265702 | 3.666247 | 87.553590 | 0.521185 | 0.125800 |
| 12 | 13.469114 | 3.779543 | 87.248174 | 0.552402 | 0.114576 |

<!-- TODO: Add the sweep graph at docs/boost/images/exp-07b-duty-sweep.png. Use step number until commanded duties are verified. -->

## Selected rated operating point — Step 4

| Parameter | Result |
|---|---:|
| Estimated duty | 71.5% |
| Vin average | 3.519160671 V |
| Vin minimum | 3.514715195 V |
| Vin ripple | 8.170366 mVpp |
| Vout average | 11.978126788 V |
| Vout ripple | 82.692146 mVpp |
| Output voltage error | -0.182276767% |
| IL average | 0.904196602 A |
| IL maximum | 0.986445785 A |
| IL minimum | 0.821749687 A |
| IL peak-to-peak | 0.164696097 A |
| IL RMS | 0.905448816 A |
| IL relative ripple | 18.214633530% |
| Output current | 0.249544308 A |
| Battery input power | 3.345527617 W |
| Output power | 2.989087893 W |
| Source resistance loss | 0.163543177 W |
| Converter input power | 3.181984396 W |
| Converter internal loss | 0.192896503 W |
| Total loss | 0.356439723 W |
| Converter-only efficiency | 93.937855152% |
| Battery-to-load efficiency | 89.345784454% |
| Auxiliary power budget | 0.171046375 W |
| Power balance error | 4.30467150814e-8 W |

<!-- TODO: Add selected-point output voltage and inductor current waveforms at docs/boost/images/exp-07b-rated-waveforms.png. -->

## Engineering analysis and verification

The selected point is within the provisional ±1% voltage evaluation band and delivers approximately 3 W. The formal DC regulation tolerance is TBD. Input ripple is below 30 mVpp, output ripple below 120 mVpp and relative inductor current ripple below 30%. Positive minimum inductor current confirms CCM in the measurement window.

At roughly 3 W output, the higher upstream voltage reduces mean source current to about 0.904 A from about 1.181 A in EXP-07A. Lower RMS currents reduce source and winding losses through the squared-current relationship. Measured source loss falls to 163.54 mW, and converter internal loss is 192.90 mW.

The higher converter terminal voltage more than offsets the shorter on-time in the inductor ripple approximation. The absolute current ripple rises from 138.34 to 164.70 mA, and the lower mean current raises the relative ripple from 11.71% to 18.21%. The 89.35% battery-to-load efficiency leaves 171.05 mW for separately supplied auxiliary power at an 85% target. The 43 nW balance residual checks the integration and measurement boundaries within the model. Manufacturer model and hardware accuracy remain unverified.

**Preliminary rated operating point verification passed. Full system efficiency remains unverified.**

See the [consolidated analysis](experiment-07.md) for component selection implications and the [verification matrix](verification.md) for pending checks.
