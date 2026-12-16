# EXP-06D — Load sweep

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

**Status:** Completed simulation · December 11, 2026

## Objective

Test the load regulation of the fixed-duty boost stage at nominal battery voltage. [EXP-06A](experiment-06a.md) found reduced output as source resistance increased, and [EXP-06B](experiment-06b.md) established the preliminary 94 µF input bank.

## Theoretical background and working hypothesis

At a fixed resistive load, instantaneous output current and average load power follow

$$
i_\mathrm{out}=\frac{v_\mathrm{out}}{R_\mathrm{load}},\qquad
P_\mathrm{out}=\left\langle\frac{v_\mathrm{out}^2}{R_\mathrm{load}}\right\rangle.
$$

The source resistor dissipates

$$
P_\mathrm{source,loss}=I_{s,\mathrm{RMS}}^2R_s.
$$

A heavier load draws more source current, increasing source sag and conduction drops in the winding, switch and diode. The fixed duty command cannot compensate. The expectation is lower output voltage, higher current stress, higher output ripple and lower efficiency at lower load resistance.

The working hypothesis is a retrospective reconstruction of the engineering rationale.

## Configuration

The recovered schematic labeled EXP-06D confirms 3.7 V upstream, 200 mΩ, 150 µH with 70 mΩ DCR, 2 × 47 µF with a separate 10 mΩ resistor in each input branch, 2 × 100 µF with 130 mΩ ESR per output capacitor, the approximate VDMOS and the MBRS360 diode models, and 100 kHz fixed duty. The PWM source uses 5 V amplitude, 50 ns edges, a 10 Ω gate resistor and a 10 kΩ pull-down. The historical expression for duty was `1-VBAT/12+0.00722222`, approximately 69.8889%. The source confirms the load steps, 50 ms duration, 20 ns maximum timestep and 40–50 ms integration window. The recovered generated netlist and log correspond to EXP-07C.

### LTspice reproduction example

This equivalent excerpt substitutes the evaluated duty for the historical expression. Use the [shared PWM, MOSFET and measurement blocks](experiment-07-setup.md#common-parameters-and-measurements) for the historical common input and output voltage, relative ripple, inductor and output current, battery and load power, efficiency and total loss commands. Omit `VIN_MIN`, `PAUX_BUDGET` and the later EXP-07B/C power-partition block for a match to the recovered EXP-06D directives.

~~~spice
.param VBAT=3.7
.param RS=200m
.param LVAL=150u
.param CIN=47u
.param ESR_CIN=10m
.param COUT=100u
.param FS=100k
.param DUTY=0.69888889

.step param RLOAD list 144 72 48 36 24 18 12

.tran 0 50m 0 20n
~~~

## Procedure

Hold the upstream voltage and duty fixed and step the load from 144 Ω through 12 Ω. Use the same fully settled window for voltage, current and integrated powers. Compare the 48 Ω point to the 12 V and 3 W design targets and use lower-resistance cases to observe stress trends.

## Results

| Rload (Ω) | Vin avg (V) | Vout avg (V) | Vout ripple (mVpp) | IL avg (A) | IL peak (A) | IL RMS (A) | Actual Pout (W) | Efficiency (%) | Loss (W) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 144 | 3.642089 | 12.086253 | 49.718 | 0.289556 | 0.374622 | 0.293710 | 1.014428 | 94.6862 | 0.056930 |
| 72 | 3.587583 | 11.755148 | 67.756 | 0.562085 | 0.645184 | 0.564137 | 1.919219 | 92.2827 | 0.160497 |
| 48 | 3.535860 | 11.452872 | 80.153 | 0.820699 | 0.901922 | 0.822043 | 2.732685 | 89.9920 | 0.303901 |
| 36 | 3.486699 | 11.170315 | 92.552 | 1.066503 | 1.145923 | 1.067493 | 3.466026 | 87.8350 | 0.480037 |
| 24 | 3.395209 | 10.649994 | 123.659 | 1.523957 | 1.600095 | 1.524593 | 4.726017 | 83.8148 | 0.912625 |
| 18 | 3.311848 | 10.180732 | 151.426 | 1.940761 | 2.013886 | 1.941222 | 5.758366 | 80.1910 | 1.422448 |
| 12 | 3.165188 | 9.360699 | 199.356 | 2.674062 | 2.741919 | 2.674350 | 7.302411 | 73.8062 | 2.591620 |

<!-- TODO: Add the original LTspice plot at docs/boost/images/exp-06d-load-sweep.png. -->

## Engineering analysis and requirement verification

Across the sweep the output drops from 12.086 V to 9.361 V, average inductor current rises from 0.290 A to 2.674 A, peak current from 0.375 A to 2.742 A, and RMS current from 0.294 A to 2.674 A. Total loss rises from 0.057 W to 2.592 W and efficiency falls from 94.69% to 73.81%. Efficiency includes modeled source loss and excludes independent PWM, MCU and gate-driver supply consumption. At 12 Ω, mean source current gives an estimated 1.43 W source loss, about 55% of net loss.

Output ripple increases from 49.718 to 199.356 mVpp and exceeds 120 mVpp at 24 Ω and below. All points remain in CCM. Absolute inductor ripple falls from 170.275 mA to 135.821 mA, consistent with falling converter terminal voltage and increasing conduction drops. At 48 Ω, the 80.153 mVpp output ripple meets its target, but 11.452872 V and 2.732685 W are below the intended rated point.

## Design implications

Implement STM32 voltage feedback to compensate for load-dependent droop within the power stage's operating envelope. Provide independent hardware overcurrent protection so excessive current can be interrupted during a firmware fault or before the voltage loop can respond. [EXP-07](experiment-07.md) independently adjusts open-loop duty at each battery voltage with a 48 Ω load. Closed-loop regulation and hardware protection remain pending.

## Model limitations

The lower-resistance points are exploratory stress observations. The 12 Ω case delivers 7.302411 W with 9.360699 V at the load. Operation at 12 V into 12 Ω would deliver 12 W and would require separate electrical and thermal validation. Startup, overload transients and device limits remain open.
