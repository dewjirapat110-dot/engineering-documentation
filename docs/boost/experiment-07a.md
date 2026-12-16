# EXP-07A — Minimum battery voltage

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

**Simulation date:** December 12, 2026

## Objective

Determine whether duty adjustment can recover approximately 12 V and 3 W into 48 Ω at 3.0 V upstream and 200 mΩ source resistance. [EXP-06A](experiment-06a.md) showed reduced output with source sag, and [EXP-06D](experiment-06d.md) demonstrated the limits of fixed-duty load regulation. The engineering expectation is that increasing duty can restore output near the design point, with source sag and losses setting the available efficiency headroom.

## Configuration and procedure

Use the [common baseline, PWM, schematic bindings and measurement directives](experiment-07-setup.md). Sweep commanded duty at fixed load and battery voltage, integrate settled measurements over 40–50 ms, and select the step closest to 12 V average output.

~~~spice
.param VBAT=3.0
.step param DUTY 0.76 0.81 0.005
~~~

**Duty mapping unconfirmed.** This proposed sweep contains 11 steps and the supplied results contain 12. Treat step number as the authoritative independent variable. The duty shown for Step 5 is inferred from the start and increment of the proposed sweep. The actual run sequence and endpoint remain unverified.

<!-- TODO: Add the LTspice schematic screenshot at docs/boost/images/exp-07a-schematic.png. -->

## Sweep results

Supplied LTspice measurement summary. Efficiency, total loss and auxiliary budget are calculated from the measured powers. [Download the primary sweep CSV](data/exp-07a-sweep.csv).

| Step | Vout avg (V) | Pout (W) | Efficiency (%) | Total loss (W) | Auxiliary budget (W) |
|---:|---:|---:|---:|---:|---:|
| 1 | 11.252739 | 2.638019 | 86.187233 | 0.422781 | 0.042752 |
| 2 | 11.431666 | 2.722580 | 85.831212 | 0.449436 | 0.031019 |
| 3 | 11.614946 | 2.810580 | 85.449627 | 0.478586 | 0.017399 |
| 4 | 11.803182 | 2.902418 | 85.052195 | 0.510096 | 0.002095 |
| 5 | 11.995561 | 2.997802 | 84.618281 | 0.544934 | -0.015910 |
| 6 | 12.193126 | 3.097362 | 84.165526 | 0.582722 | -0.036129 |
| 7 | 12.395438 | 3.201000 | 83.690179 | 0.623822 | -0.058939 |
| 8 | 12.602484 | 3.308829 | 83.187375 | 0.668733 | -0.084822 |
| 9 | 12.815178 | 3.421459 | 82.643483 | 0.718564 | -0.114777 |
| 10 | 13.032030 | 3.538232 | 82.068162 | 0.773101 | -0.148708 |
| 11 | 13.254178 | 3.659889 | 81.457179 | 0.833133 | -0.187271 |
| 12 | 13.481201 | 3.786340 | 80.819459 | 0.898596 | -0.230418 |

<!-- TODO: Add the sweep graph at docs/boost/images/exp-07a-duty-sweep.png. Use step number until commanded duties are verified. -->

## Selected rated operating point — Step 5

| Parameter | Result |
|---|---:|
| Estimated duty | 78% |
| Vin average | 2.763817662 V |
| Vin minimum | 2.759992599 V |
| Vin ripple | 6.860733 mVpp |
| Vout average | 11.995560969 V |
| Vout ripple | 102.524757 mVpp |
| Output voltage error | -0.036991929% |
| IL average | 1.180911637 A |
| IL maximum | 1.249997735 A |
| IL minimum | 1.111655474 A |
| IL peak-to-peak | 0.138342261 A |
| IL RMS | 1.181588044 A |
| IL relative ripple | 11.714869846% |
| Output current | 0.249907520 A |
| Battery input power | 3.542735063 W |
| Output power | 2.997801500 W |
| Battery-to-load efficiency | 84.618280712% |
| Total loss | 0.544933562 W |
| Auxiliary power budget | -0.015909768 W |

<!-- TODO: Add selected-point output voltage and inductor current waveforms at docs/boost/images/exp-07a-rated-waveforms.png. -->

## Engineering analysis and verification

The selected point is within the provisional ±1% voltage evaluation band and delivers approximately 3 W. The formal DC regulation tolerance is TBD. Input ripple is below 30 mVpp, output ripple below 120 mVpp and relative inductor current ripple below 30%. Positive minimum inductor current confirms CCM in the measurement window.

Using the fixed 3.0 V upstream source, the mean source current is $I_{s,\mathrm{avg}}=P_\mathrm{bat}/V_\mathrm{bat}=1.180912\,\mathrm{A}$. With no recorded RMS source current, $R_s I_{s,\mathrm{avg}}^2$ gives an estimated 278.91 mW source loss. This neglects the AC variance and is a lower bound for the constant-resistance model. Subtraction gives approximately 266.02 mW converter internal loss and 3.26382 W converter input, or 91.85% converter-only efficiency. Source loss represents roughly 51% of the 544.93 mW battery-to-load loss.

This point gives the largest peak and RMS inductor currents and the lowest converter input voltage in the selected set. The power stage already exceeds the allowed input power by 15.91 mW at this delivered output, before MCU or driver consumption. Source sag and conduction losses are priorities for component selection.

**Rated operating point achieved — efficiency requirement not satisfied.**

See the [consolidated analysis](experiment-07.md) for component selection implications and the [verification matrix](verification.md) for pending checks.
