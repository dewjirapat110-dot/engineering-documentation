# EXP-01 — Initial open-loop simulation

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

## Objective

Verify that the asynchronous boost stage raises 3.7 V to a higher DC voltage and quantify its initial operating point at the rated 48 Ω resistance.

## Theoretical background

Inductor volt-second balance gives the ideal CCM conversion ratio. Use the 85% efficiency target as a first-pass correction to estimate duty:

$$
G_v=\frac{V_{o,\mathrm{avg}}}{V_\mathrm{in}},\qquad D_\mathrm{est}=1-\frac{\eta V_\mathrm{in}}{V_o}.
$$

For 3.7 V input and a 12 V target, this approximation gives a duty of 73.7917%. The correction assumes the boost current ratio can be combined with a lumped efficiency factor. Actual losses vary with duty, current and device models.

## Hypothesis

The initial duty should produce boost operation in CCM. Model losses determine how closely the output approaches 12 V.

## Simulation configuration

Use the [common LTspice setup](simulation.md) at 3.7 V input, 82 µH, 48 Ω, 100 kHz and 73.79% commanded duty. The original page recorded the following approximate MOSFET model:

```spice
.model IRLZ44N_APPROX VDMOS (
+ Vto=1.5 Kp=20
+ Rd=15m Rs=5m Rg=2
+ Cgs=1500p Cgdmax=1000p
+ Cgdmin=100p Cjo=400p
+ Is=1n Bv=55 Ibv=250u
+ )
```

<!-- TODO: Insert the LTspice circuit schematic.
Suggested filename: exp-01-schematic.png -->

## Experimental procedure

1. Apply the fixed duty to the open-loop PWM source and run the 50 ms transient.
2. Use the [common measurement directives](simulation.md#transient-and-measurements) over 40–50 ms to record output voltage and inductor current.
3. Calculate voltage gain, deviation from 12 V and approximate power using the simulated averages.

![graph results](images/exp-01-circuit.png)

## Measurement results

| Quantity | LTspice measurement |
| --- | ---: |
| Mean output voltage | 13.7494913152 V |
| Output voltage ripple | 0.102730751038 Vpp |
| Mean inductor current | 1.13802659087 A |
| Maximum inductor current | 1.30069601536 A |
| Minimum inductor current | 0.974992394447 A |
| Inductor current ripple | 0.325703620911 App |
| Relative inductor current ripple | 28.6200360803% |

<!-- TODO: Insert the EXP-01 output voltage waveform.
Suggested filename: exp-01-vout-waveform.png -->

<!-- TODO: Insert the EXP-01 inductor current waveform.
Suggested filename: exp-01-inductor-current.png -->

## Engineering analysis

The measured voltage gain is 3.7161 V/V. The output is 1.749491 V high (14.579%). The 85% sizing assumption drove the duty above the operating point needed by this model. The power-stage efficiency estimate at this simulated point is 93.54%, calculated from approximately 4.211 W in and 3.939 W out. It is consistent with the model requiring a smaller duty correction. The estimate uses averaged measurements and excludes unmodeled auxiliary consumption.

At fixed resistance, output power rises with the square of voltage. The resistive load draws about 286.45 mA at the measured voltage, so its output power exceeds the 3 W rating.

The ideal on-time slope gives an estimated ripple of 0.332955 App. LTspice gives 0.325704 App, about 2.18% lower. Winding and switch voltage drops reduce the voltage applied to the ideal inductance during the on interval.

## Requirement verification

- **Output voltage — Preliminary.** The output overshoots the target by 1.749 V. The formal voltage tolerance is pending.
- **Output voltage ripple — Pass at tested conditions.** 102.731 mVpp is below 120 mVpp at the initial operating point.
- **CCM — Pass at tested conditions.** The minimum inductor current remained positive throughout the measurement window.
- **Rated inductor current ripple — Not verified.** The observed 28.620% uses an elevated average current at about 3.94 W output. At 12 V and the same resistance, the average current can fall faster than absolute ripple, increasing the normalized ripple.

## Limitations

The [common model limitations](simulation.md#model-limitations) apply. These measurements cover one input voltage and fixed duty. Input ripple, auxiliary power and hardware behavior remain unverified.

## Conclusion

The stage stepped up the input voltage and operated in CCM. The initial duty produced an output well above 12 V.

## Next experiment

[EXP-02](experiment-02.md) sweeps duty to establish a near-rated nominal operating point.
