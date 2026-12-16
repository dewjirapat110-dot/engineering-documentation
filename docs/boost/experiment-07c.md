# EXP-07C — Maximum battery voltage

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

**Simulation date:** December 12, 2026

## Objective

Determine whether duty adjustment can recover approximately 12 V and 3 W into 48 Ω at 4.2 V upstream and 200 mΩ source resistance. [EXP-06A](experiment-06a.md) showed reduced output with source sag, and [EXP-06D](experiment-06d.md) demonstrated the limits of fixed-duty load regulation. The engineering expectation is that increasing duty can restore output near the design point, with source sag and losses setting the available efficiency headroom.

## Configuration and procedure

Use the [common baseline, PWM, schematic bindings and measurement directives](experiment-07-setup.md) including the additional power measurements. Sweep commanded duty at fixed load and battery voltage, integrate settled measurements over 40–50 ms, and select the step closest to 12 V average output.

~~~spice
.param VBAT=4.2
.step param DUTY 0.66 0.71 0.005
~~~

The recovered LTspice netlist and Error Log confirm all 11 duty steps, including 67% at Step 3.

## Sweep results

The primary sweep results below agree with the recovered LTspice Error Log to the displayed precision. Efficiency, total loss and auxiliary budget are calculated from the measured powers. [Download the primary sweep CSV](data/exp-07c-sweep.csv).

| Step | Vout avg (V) | Pout (W) | Efficiency (%) | Total loss (W) | Auxiliary budget (W) |
|---:|---:|---:|---:|---:|---:|
| 1 | 11.665632 | 2.835156 | 91.525323 | 0.262518 | 0.237804 |
| 2 | 11.826867 | 2.914069 | 91.382203 | 0.274811 | 0.239436 |
| 3 | 11.991918 | 2.995972 | 91.231138 | 0.287964 | 0.240737 |
| 4 | 12.161333 | 3.081221 | 91.072445 | 0.302043 | 0.241702 |
| 5 | 12.335193 | 3.169950 | 90.908265 | 0.317027 | 0.242376 |
| 6 | 12.513388 | 3.262199 | 90.732760 | 0.333194 | 0.242488 |
| 7 | 12.696440 | 3.358339 | 90.547447 | 0.350588 | 0.242060 |
| 8 | 12.884332 | 3.458474 | 90.354421 | 0.369201 | 0.241117 |
| 9 | 13.077186 | 3.562783 | 90.153180 | 0.389139 | 0.239588 |
| 10 | 13.275329 | 3.671566 | 89.937868 | 0.410770 | 0.237153 |
| 11 | 13.478579 | 3.784853 | 89.712416 | 0.434020 | 0.233895 |

<!-- TODO: Add the sweep graph at docs/boost/images/exp-07c-duty-sweep.png. -->

## Selected rated operating point — Step 3

| Parameter | Result |
|---|---:|
| Duty | 67% |
| Vin average | 4.043622089 V |
| Vin minimum | 4.038860321 V |
| Vin ripple | 8.893967 mVpp |
| Vout average | 11.991917868 V |
| Vout ripple | 78.104019 mVpp |
| Output voltage error | -0.067351099% |
| IL average | 0.781889412 A |
| IL maximum | 0.871341765 A |
| IL minimum | 0.692256451 A |
| IL peak-to-peak | 0.179085314 A |
| IL RMS | 0.783600035 A |
| IL relative ripple | 22.904174358% |
| Output current | 0.249831622 A |
| Battery input power | 3.283935974 W |
| Output power | 2.995972162 W |
| Source resistance loss | 0.122304412 W |
| Converter input power | 3.161631711 W |
| Converter internal loss | 0.165659550 W |
| Total loss | 0.287963813 W |
| Converter-only efficiency | 94.760314775% |
| Battery-to-load efficiency | 91.231138037% |
| Auxiliary power budget | 0.240737157 W |
| Power balance error | -1.49179574915e-7 W |

<!-- TODO: Add selected-point output voltage and inductor current waveforms at docs/boost/images/exp-07c-rated-waveforms.png. -->

## Engineering analysis and verification

The selected point is within the provisional ±1% voltage evaluation band and delivers approximately 3 W. The formal DC regulation tolerance is TBD. Input ripple is below 30 mVpp, output ripple below 120 mVpp and relative inductor current ripple below 30%. Positive minimum inductor current confirms CCM in the measurement window.

The mean source current declines to approximately 0.782 A at about 3 W output. The reduction in current lowers resistive dissipation, including the 122.30 mW source loss. The converter internal loss is 165.66 mW. The resulting battery-to-load efficiency is 91.23%, with 240.74 mW of modeled auxiliary headroom.

The increase in terminal voltage more than offsets the reduced duty in the on-time current ramp. Absolute ripple rises to 179.09 mA and the lower mean current gives the highest relative ripple (22.90%). The larger switching-current excursion drives a larger terminal voltage excursion through the same modeled source and input bank impedance. Input ripple reaches 8.894 mVpp, the largest of the three selected points. The power balance residual is approximately −149 nW.

**Preliminary rated operating point verification passed. Full system efficiency remains unverified.**

See the [consolidated analysis](experiment-07.md) for component selection implications and the [verification matrix](verification.md) for pending checks.
