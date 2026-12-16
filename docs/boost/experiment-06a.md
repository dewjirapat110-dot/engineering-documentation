# EXP-06A — Input source resistance analysis

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

## Objective

Measure how a finite battery source resistance affects input voltage ripple, DC voltage drop, output regulation, battery current ripple, capacitor current sharing, source loss and preliminary efficiency. This LTspice sweep was completed on December 10, 2026.

## Theoretical background

An ideal voltage source connected directly to the converter input fixes that node at a constant voltage. Switching can still cause input current ripple, but a voltage ripple check at that node requires finite source impedance.

The model places a series resistance $R_s$ between an ideal battery voltage $V_\mathrm{bat}$ and the converter input node. The input capacitor bank and boost stage connect in parallel at that node. Define $i_s$ as current flowing from the source into the node and $i_C$ as current flowing from the node into the capacitor bank. Kirchhoff's laws give

$$
V_{\mathrm{in,avg}} = V_\mathrm{bat} - I_{s,\mathrm{avg}}R_s,\qquad
i_s=i_L+i_C.
$$

The capacitor bank supplies part of the inductor's switching current. For settled ripple, treat the ideal battery as AC ground and use the capacitor bank's equivalent series RC impedance. With fixed $R_s$ and ESR, negligible ESL and wiring inductance, and the inductor ripple modeled as a current drawn by the converter, each ripple harmonic satisfies

$$
Z_C(j\omega)=\mathrm{ESR}+\frac{1}{j\omega C},\qquad
\widetilde V_\mathrm{in}=-\widetilde I_L(R_s\parallel Z_C).
$$

The minus sign follows from the current reference direction. A positive ripple component in the current drawn by the stage pulls the input node voltage down through the equivalent impedance. The battery current ripple is related to the input voltage ripple by $\widetilde I_s=-\widetilde V_\mathrm{in}/R_s$ for the ideal upstream battery and purely resistive source model.

For constant resistances, mean dissipation over the measurement window uses the total RMS current through each resistance. Use bank capacitance and ESR in $Z_C$ and branch current and ESR for the individual capacitor loss.

$$
P_\mathrm{source,loss}=I_{s,\mathrm{rms}}^2 R_s,\qquad
P_{C,\mathrm{ESR}}=I_{C,\mathrm{rms}}^2\mathrm{ESR}.
$$

## Simulation configuration

| Parameter | Setting |
| --- | --- |
| Upstream battery voltage | 3.0, 3.7 and 4.2 V |
| Series source resistance | 50, 100 and 200 mΩ |
| Inductance and DCR | 150 µH and 70 mΩ |
| Input capacitor bank | 2 × 220 µF in parallel, 130 mΩ ESR per capacitor (440 µF and 65 mΩ equivalent) |
| Output capacitor bank | 2 × 100 µF in parallel, 130 mΩ ESR per capacitor |
| Target output voltage and load | 12 V and 48 Ω |
| Switching frequency | 100 kHz |
| Measurement window | 40–50 ms |
| Maximum transient timestep | 20 ns |

The source resistance values are assumptions for a sensitivity sweep. A particular battery, its frequency-dependent impedance and wiring remain to be characterized.

### LTspice configuration

~~~spice
.param FS=100k
.param LVAL=150u
.param DUTY=1-VBAT/12+0.00722222

.step param VBAT list 3 3.7 4.2
.step param RS list 50m 100m 200m

.tran 0 50m 0 20n
~~~

PWM source:

~~~spice
PULSE(0 5 0 50n 50n {DUTY/FS} {1/FS})
~~~

The open-loop duty law uses upstream battery voltage. Converter terminal voltage and output voltage do not enter the command.

Use the [common output and inductor measurements](simulation.md#transient-and-measurements) along with the directives below. These examples use node names `bat` and `vin`, with `Rsource` oriented from `bat` to `vin` and capacitor references `Cin1` and `Cin2`.

~~~spice
Vbat bat 0 {VBAT}
Rsource bat vin {RS}

.meas tran VIN_AVG AVG V(vin) FROM 40m TO 50m
.meas tran VIN_PP PP V(vin) FROM 40m TO 50m
.meas tran IS_AVG AVG I(Rsource) FROM 40m TO 50m
.meas tran IS_RMS RMS I(Rsource) FROM 40m TO 50m
.meas tran IS_PP PP I(Rsource) FROM 40m TO 50m
.meas tran SOURCE_DROP AVG V(bat,vin) FROM 40m TO 50m
.meas tran SOURCE_LOSS PARAM IS_RMS*IS_RMS*RS
.meas tran ICIN1_RMS RMS I(Cin1) FROM 40m TO 50m
.meas tran ICIN2_RMS RMS I(Cin2) FROM 40m TO 50m
.meas tran CIN1_ESR_LOSS PARAM ICIN1_RMS*ICIN1_RMS*0.13
.meas tran CIN2_ESR_LOSS PARAM ICIN2_RMS*ICIN2_RMS*0.13
~~~

## Initial run and engineering debugging

The initial run produced the following mean output voltages in volts.

| Rs (mΩ) | Vbat = 3.0 V | Vbat = 3.7 V | Vbat = 4.2 V |
|---|---|---|---|
| 50 | 9.564813 | 11.855916 | 13.492789 |
| 100 | 9.453906 | 11.718556 | 13.336288 |
| 200 | 9.239758 | 11.452837 | 13.033957 |

<!-- TODO: Add the original LTspice initial run screenshot at docs/boost/images/exp-06a-initial-graph.png. -->

The large change in output voltage with battery voltage at fixed source resistance suggested approximately constant duty. In CCM, a nearly fixed duty gives a roughly fixed voltage conversion ratio as input voltage changes. The inductor current ramp provides a separate diagnostic. For a first-order estimate, use the measured peak-to-peak current ripple and mean converter terminal voltage over the same window.

$$
D_\mathrm{est}\approx\frac{\Delta I_L Lf_s}{V_{\mathrm{in,avg}}}.
$$

The estimate neglects voltage drops in the on-state path and approximates the on-time inductor voltage by the mean input terminal voltage. In the corrected run, the ripple-derived estimates cluster at 73.64–73.66% for 3.0 V, 68.97–68.99% for 3.7 V, and 65.26–65.28% for 4.2 V. This falling trend is consistent with commanded duties of 75.72%, 69.89% and 65.72%, respectively. The supplied initial-run data contain output averages only, so they do not support a numerical duty estimate for that run. The exact cause remains unconfirmed, and direct PWM measurements were unavailable.

## Corrected simulation results

| Step | Vbat (V) | Rs (mΩ) | Vin avg (V) | Vout avg (V) | Vin pp (mV) | Vout pp (mV) | IL ripple (%) |
|---|---|---|---|---|---|---|---|
| 1 | 3.0 | 50 | 2.947386 | 11.744863 | 4.095316 | 94.905853 | 13.752267 |
| 2 | 3.7 | 50 | 3.657517 | 11.855916 | 4.761219 | 79.145432 | 19.798050 |
| 3 | 4.2 | 50 | 4.162717 | 11.892828 | 5.125046 | 75.664520 | 24.292424 |
| 4 | 3.0 | 100 | 2.896629 | 11.538148 | 5.615234 | 93.638420 | 13.760218 |
| 5 | 3.7 | 100 | 3.616020 | 11.718556 | 6.564617 | 78.408241 | 19.797692 |
| 6 | 4.2 | 100 | 4.126105 | 11.785934 | 7.081985 | 75.052261 | 24.292315 |
| 7 | 3.0 | 200 | 2.800298 | 11.145759 | 6.762981 | 88.722229 | 13.768672 |
| 8 | 3.7 | 200 | 3.535856 | 11.452837 | 8.001089 | 79.450607 | 19.809352 |
| 9 | 4.2 | 200 | 4.054820 | 11.577854 | 8.683681 | 74.656487 | 24.309781 |

<!-- TODO: Add the original LTspice corrected sweep screenshot at docs/boost/images/exp-06a-corrected-graph.png. -->

### Additional current and power measurements

| Step | IL avg (A) | IL max (A) | IL min (A) | IL pp (A) | Source avg (A) | Source RMS (A) | Source pp (A) |
|---|---|---|---|---|---|---|---|
| 1 | 1.052287 | 1.124567 | 0.979854 | 0.144713 | 1.052287 | 1.052553 | 0.081906 |
| 2 | 0.849655 | 0.933708 | 0.765492 | 0.168215 | 0.849656 | 0.850100 | 0.095222 |
| 3 | 0.745663 | 0.836164 | 0.655024 | 0.181140 | 0.745663 | 0.746251 | 0.102504 |
| 4 | 1.033714 | 1.104750 | 0.962509 | 0.142241 | 1.033713 | 1.033841 | 0.056153 |
| 5 | 0.839798 | 0.922875 | 0.756615 | 0.166261 | 0.839797 | 0.840011 | 0.065644 |
| 6 | 0.738949 | 0.828626 | 0.649119 | 0.179508 | 0.738950 | 0.739233 | 0.070820 |
| 7 | 0.998509 | 1.067160 | 0.929679 | 0.137481 | 0.998509 | 0.998556 | 0.033814 |
| 8 | 0.820722 | 0.901948 | 0.739368 | 0.162580 | 0.820722 | 0.820803 | 0.040006 |
| 9 | 0.725899 | 0.814082 | 0.637617 | 0.176464 | 0.725899 | 0.726007 | 0.043419 |

| Step | DC voltage drop (mV) | Source loss (mW) | RMS current per Cin (mA) | ESR loss per Cin (µW) |
|---|---|---|---|---|
| 1 | 52.614336 | 55.393344 | 9.085656 | 10.731390 |
| 2 | 42.482783 | 36.133524 | 10.558262 | 14.491997 |
| 3 | 37.283156 | 27.844531 | 11.374295 | 16.818696 |
| 4 | 103.371349 | 106.882626 | 12.449886 | 20.149956 |
| 5 | 83.979732 | 70.561855 | 14.554273 | 27.537491 |
| 6 | 73.894951 | 54.646522 | 15.719580 | 32.123676 |
| 7 | 199.701752 | 199.422990 | 14.990614 | 29.213404 |
| 8 | 164.144400 | 134.743544 | 17.725091 | 40.843249 |
| 9 | 145.179769 | 105.417198 | 19.240115 | 48.123666 |

## Engineering analysis

- At each battery voltage, increasing $R_s$ increases the DC drop and lowers mean output voltage. The worst drop is 199.701752 mV and the maximum source loss is 199.422990 mW. Both occur at 3.0 V and 200 mΩ.
- The input voltage ripple rises with $R_s$ at each battery voltage, while source current ripple falls. For a similar inductor ripple, a larger $R_s$ raises the impedance seen at the input node and routes more of the AC current through the capacitor bank. Maximum input ripple is 8.683681 mVpp, leaving 21.316319 mVpp of margin against 30 mVpp.
- Identical parallel capacitor models share the bank current equally. Each branch sees the same voltage and has the same impedance. The maximum combined input capacitor ESR loss is 96.247332 µW at 4.2 V and 200 mΩ.
- Increasing capacitance can reduce the AC voltage swing. In steady state the capacitor bank has zero mean current, so the resistive DC drop remains $I_{s,\mathrm{avg}}R_s$ for a given mean source current.
- The battery-voltage feedforward command does not adjust to the terminal voltage drop. At 3.0 V and 200 mΩ, the output falls to 11.145759 V, a deviation of −854.241 mV (−7.119%). This operating point motivates closed-loop voltage regulation and a check of available input headroom.

## Preliminary efficiency analysis

Battery-to-load efficiency includes the loss in $R_s$. Estimate load power using the square of the mean output voltage and neglect the output ripple variance. Each power estimate uses the same 40–50 ms window.

$$
P_\mathrm{bat}=V_\mathrm{bat} I_{s,\mathrm{avg}},\qquad
P_\mathrm{out}\approx\frac{V_{\mathrm{out,avg}}^2}{48\,\Omega},\qquad
\eta_\mathrm{est}=\frac{P_\mathrm{out}}{P_\mathrm{bat}}\times100\%.
$$

The converter-only estimate uses $P_\mathrm{bat}-P_\mathrm{source,loss}$ as its denominator. This is the mean power entering the converter and its input capacitor bank after the modeled series resistor.

| Step | Battery power (W) | Estimated load power (W) | Battery-to-load efficiency (%) | Converter-only efficiency (%) |
| --- | --- | --- | --- | --- |
| 1 | 3.1569 | 2.8738 | 91.03 | 92.66 |
| 2 | 3.1437 | 2.9284 | 93.15 | 94.23 |
| 3 | 3.1318 | 2.9467 | 94.09 | 94.93 |
| 4 | 3.1011 | 2.7735 | 89.44 | 92.63 |
| 5 | 3.1072 | 2.8609 | 92.07 | 94.21 |
| 6 | 3.1036 | 2.8939 | 93.24 | 94.92 |
| 7 | 2.9955 | 2.5881 | 86.40 | 92.56 |
| 8 | 3.0367 | 2.7327 | 89.99 | 94.17 |
| 9 | 3.0488 | 2.7926 | 91.60 | 94.88 |

Estimated battery-to-load efficiency spans 86.40–94.09% at 2.588–2.947 W output. The estimates omit MCU power, gate-driver auxiliary power and other unmodeled losses. All operating points deliver less than the nominal 3 W. Direct power integration and rated-load system efficiency verification remain pending.

## Requirement verification

| Check | Result | Status |
| --- | --- | --- |
| Input voltage ripple | Maximum 8.683681 mVpp versus the 30 mVpp limit | Pass at tested conditions |
| Output voltage ripple | Maximum 94.905853 mVpp versus the 120 mVpp limit | Pass at tested conditions |
| Relative inductor current ripple | Maximum 24.309781% versus the 30% limit | Pass at tested conditions |
| CCM | Lowest minimum current was 0.637617 A | Pass at tested conditions |
| DC output and delivered power | Mean output 11.145759–11.892828 V with a 12 V target and formal tolerance TBD. All cases deliver less than 3 W. | Below target |
| Converter terminal voltage | At 3.0 V upstream, terminal voltage averaged 2.800298–2.947386 V. Clarify the minimum supported terminal voltage and undervoltage protection threshold. | Pending |
| Battery-to-load efficiency | Average-based estimate at reduced output power, excluding auxiliary loads | Preliminary |
| Rated-power ripple and hardware validation | Repeat at 12 V and 3 W with representative source impedance. Validate the bench prototype separately. | Pending |

## Next experiment

[EXP-06B](experiment-06b.md) records the input capacitance sweep at 4.2 V and 200 mΩ, the point with the highest measured input ripple in this run.
