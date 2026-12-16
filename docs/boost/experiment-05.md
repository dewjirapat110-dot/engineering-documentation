# EXP-05 — Inductance tolerance analysis

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

## Objective

Evaluate the 150 µH candidate at nominal inductance and at ±10% across the three specified input voltages. This LTspice sweep was completed on December 10, 2026.

## Theoretical background

During the MOSFET on-time, the inductor sees approximately the input voltage. Integrating $v_L=L\,di_L/dt$ over the interval $D/f_s$ gives

$$
\Delta I_L \approx \frac{V_\mathrm{in} D}{L f_s}, \qquad
r_L = \frac{\Delta I_L}{I_{L,\mathrm{avg}}}\times 100\%.
$$

The approximation assumes CCM and neglects the switch and winding drops during the on-time. With input voltage, duty and switching frequency fixed, reducing $L$ steepens the current ramp. If average current also remains nearly constant, relative ripple scales approximately as $1/L$.

## Simulation configuration

The sweep uses the [EXP-04 setup](experiment-04.md#simulation-configuration), including the ideal input source and the same open-loop duty law.

| Parameter | Setting |
| --- | --- |
| Input voltage | 3.0, 3.7 and 4.2 V |
| Target output voltage | 12 V |
| Resistive load | 48 Ω |
| Switching frequency | 100 kHz |
| Inductance | 135, 150 and 165 µH |
| Inductor DCR | 70 mΩ, held constant |
| Measurement window | 40–50 ms |

~~~spice
.param DUTY=1-VIN/12+0.00722222
.step param VIN list 3 3.7 4.2
.step param LVAL list 135u 150u 165u
~~~

## Measurement results

| Step | L (µH) | Vin (V) | Vout avg (V) | Vout pp (V) | IL avg (A) | IL max (A) | IL min (A) | IL pp (A) | IL ripple (%) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 135 | 3.0 | 11.959175 | 0.097078 | 1.071460 | 1.153213 | 0.989513 | 0.163700 | 15.278221 |
| 2 | 135 | 3.7 | 11.996371 | 0.080419 | 0.859723 | 0.954166 | 0.765156 | 0.189010 | 21.984995 |
| 3 | 135 | 4.2 | 12.001501 | 0.076790 | 0.752477 | 0.853919 | 0.650898 | 0.203022 | 26.980432 |
| 4 | 150 | 3.0 | 11.959264 | 0.096893 | 1.071487 | 1.145079 | 0.997711 | 0.147369 | 13.753667 |
| 5 | 150 | 3.7 | 11.996520 | 0.079920 | 0.859731 | 0.944819 | 0.774574 | 0.170245 | 19.802151 |
| 6 | 150 | 4.2 | 12.001643 | 0.076185 | 0.752471 | 0.843768 | 0.661026 | 0.182742 | 24.285538 |
| 7 | 165 | 3.0 | 11.959330 | 0.096560 | 1.071479 | 1.138409 | 1.004409 | 0.134000 | 12.506062 |
| 8 | 165 | 3.7 | 11.996660 | 0.079391 | 0.859729 | 0.937014 | 0.782311 | 0.154703 | 17.994430 |
| 9 | 165 | 4.2 | 12.001715 | 0.075711 | 0.752459 | 0.835479 | 0.669325 | 0.166154 | 22.081530 |

<!-- TODO: Add the original LTspice inductance-tolerance sweep screenshot at docs/boost/images/exp-05-graph.png. -->

## Engineering analysis

At 4.2 V, the [EXP-04 prediction](experiment-04.md#predicted-10-inductance-tolerance) scales the 150 µH result by $150/135$ to give 26.98393% at 135 µH. The sweep measured 26.980432%. Taking the simulated value as the reference, the relative prediction error is

$$
\frac{|26.983931-26.980432|}{26.980432}\times 100\%
\approx 0.01297\%.
$$

At the same voltage, duty, frequency and approximate average current, the minimum effective inductance predicted by the 30% ripple criterion is

$$
L_\mathrm{min} \approx (150\,\mu\mathrm{H})\frac{24.285538}{30}
= 121.43\,\mu\mathrm{H}.
$$

This analytical estimate applies at the modeled operating point. A physical part's minimum usable inductance still requires validation under current bias and temperature.

## Requirement verification

| Check | Worst result in the sweep | Status |
| --- | --- | --- |
| Relative inductor current ripple | 26.980432% at 135 µH and 4.2 V, below 30% | Pass at tested conditions |
| Output voltage ripple | 97.078 mVpp at 135 µH and 3.0 V, below 120 mVpp | Pass at tested conditions |
| CCM | Lowest minimum current was 0.650898 A at 135 µH and 4.2 V | Pass at tested conditions |
| Peak inductor current | 1.153213 A at 135 µH and 3.0 V | Preliminary |

The 150 µH nominal inductor remains the design candidate. DCR variation, saturation, DC bias, temperature, capacitor tolerance and ESR variation remain pending, along with combined worst-case tolerance analysis and hardware validation.

## Next experiment

[EXP-06A](experiment-06a.md) adds source resistance to study ripple and voltage drop at the converter terminals.
