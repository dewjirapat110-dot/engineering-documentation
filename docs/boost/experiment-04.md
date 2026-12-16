# EXP-04 — Input-voltage range verification

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

## Objective

Check voltage, ripple and CCM for the 150 µH candidate at 3.0, 3.7 and 4.2 V input under a 48 Ω load.

## Theoretical background

Lower input voltage requires more input current for similar output power. By contrast, inductor ripple amplitude follows the product of input voltage and duty:

$$
I_{L,\mathrm{avg}}\approx \frac{P_o}{\eta V_\mathrm{in}},\qquad
\Delta I_L\approx\frac{V_\mathrm{in}D}{Lf_s},\qquad
r_L=\frac{\Delta I_L}{I_{L,\mathrm{avg}}}\times100\%.
$$

## Hypothesis

Peak inductor current and output voltage ripple should be greatest at low input. Relative inductor ripple may worsen at high input as the average current falls.

## Simulation configuration

Use the [common setup](simulation.md) at 150 µH, 48 Ω and 100 kHz.

```spice
.param LVAL=150u
.param DUTY=1-VIN/12+0.00722222
.step param VIN list 3 3.7 4.2
```

The duty law adds an empirical offset of 0.722222 percentage points to the ideal CCM duty. The offset comes from the difference between the [EXP-02](experiment-02.md) selected duty and its ideal reference at 3.7 V. This feedforward approximation uses input voltage only. The simulated output does not enter the duty calculation.

## Experimental procedure

1. Set the input source to `{VIN}` and run the three transient cases with the corresponding feedforward duty.
2. Measure output voltage and inductor current over 40–50 ms.
3. Compare the results with the ripple limits and estimate the effect of reducing effective inductance by 10%.

![graph results](images/exp-04-graph.png)

## Measurement results

| Input voltage (V) | Mean output (V) | Output ripple (Vpp) | Mean current (A) | Peak current (A) | Minimum current (A) | Current ripple (App) | Relative current ripple (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.0 | 11.959264 | 0.096893 | 1.071487 | 1.145079 | 0.997711 | 0.147369 | 13.753667 |
| 3.7 | 11.996520 | 0.079920 | 0.859731 | 0.944819 | 0.774574 | 0.170245 | 19.802151 |
| 4.2 | 12.001643 | 0.076185 | 0.752471 | 0.843768 | 0.661026 | 0.182742 | 24.285538 |

<!-- TODO: Insert the EXP-04 LTspice input-voltage sweep.
Suggested filename: exp-04-input-voltage-sweep.png -->

## Engineering analysis

| Input (V) | Commanded duty (%) | Output deviation (mV) | Relative output error (%) | Estimated power-stage efficiency (%) |
| --- | --- | --- | --- | --- |
| 3.0 | 75.722222 | -40.736 | -0.3395 | 92.70 |
| 3.7 | 69.888889 | -3.480 | -0.0290 | 94.26 |
| 4.2 | 65.722222 | 1.643 | 0.0137 | 94.95 |

- **Peak inductor current** is highest at 3.0 V (1.145079 A). The similar output power of approximately 3 W requires higher average input current at the lower input voltage, which outweighs the smaller ripple amplitude.
- **Relative current ripple** is highest at 4.2 V (24.285538%). The product $V_\mathrm{in}D$ increases across the three cases despite falling duty, so absolute ripple rises while average current falls.
- **Output voltage ripple** is highest at 3.0 V (96.893 mVpp). Higher duty lengthens the interval during which the capacitor alone supports the load. The higher inductor current also increases the ESR voltage step when current commutates into the output.

Efficiency estimates use averaged electrical quantities as defined in the [common analysis](simulation.md#derived-quantities). Direct power integration and auxiliary consumption remain pending.

### Predicted −10% inductance tolerance

Scaling measured current ripple by $150/135$ assumes unchanged duty, input voltage, switching frequency and average current. This calculation isolates inductance tolerance.

| Input (V) | Predicted ripple at 135 µH (App) | Predicted relative ripple (%) |
| --- | --- | --- |
| 3.0 | 0.163743 | 15.282 |
| 3.7 | 0.189161 | 22.002 |
| 4.2 | 0.203047 | 26.984 |

The worst predicted relative ripple is 26.984% at 4.2 V. These values are analytical predictions. A tolerance sweep must also check variation in DCR, effective inductance under DC bias, other components and temperature.

## Requirement verification

| Check | Result | Status |
| --- | --- | --- |
| Output voltage | 11.959264–12.001643 V; formal tolerance TBD | Preliminary |
| Output voltage ripple | 76.185–96.893 mVpp, below 120 mVpp at all three inputs | Pass at tested conditions |
| Inductor current ripple | 13.753667–24.285538%, below 30% at all three inputs | Pass at tested conditions |
| CCM | The smallest reported minimum is 0.661026 A | Pass at tested conditions |
| Component tolerance | −10% estimate remains below 30% ripple | Preliminary |

## Limitations

The three discrete input points cover one static load and preliminary component models with an ideal source. Input ripple, component and temperature corners, load transients and light-load operation need additional runs. See the [common model limitations](simulation.md#model-limitations).

## Conclusion

The 150 µH model satisfies the inductor current ripple and output voltage ripple limits and remains in CCM at all three tested input voltages. Formal voltage regulation, tolerance and hardware validation remain pending.

## Next experiment

EXP-05 will run explicit component tolerance cases and compare them with the analytical estimates. See the [experiment sequence](experiments/index.md).
