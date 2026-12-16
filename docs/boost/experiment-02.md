# EXP-02 — Duty-cycle optimization

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

## Objective

Find the tested duty that brings the 82 µH design closest to 12 V at nominal input.

## Theoretical background

In CCM, increasing duty raises the ideal boost gain because the source charges the inductor for a larger fraction of each period. Conduction and switching losses shift the duty required in simulation. The ideal reference at 3.7 V is:

$$
D_\mathrm{ideal}=1-\frac{3.7}{12}=0.691667.
$$

## Hypothesis

Reducing the duty from 73.79% should lower the output toward 12 V. The relative inductor ripple can rise as the mean current falls.

## Simulation configuration

Use the [common setup](simulation.md) with 3.7 V input, 82 µH, 48 Ω and 100 kHz. Sweep duty from 69% to 73% at ten equally spaced points, including both endpoints. The spacing is 0.444444 percentage points.

```spice
.step param DUTY list 0.69 0.6944444444 0.6988888889 0.7033333333 0.7077777778
+ 0.7122222222 0.7166666667 0.7211111111 0.7255555556 0.73
```

## Experimental procedure

1. Run the ten transient cases with duty as the only swept parameter.
2. Apply the common 40–50 ms measurement window to every case.
3. Rank the measured mean output voltages by absolute deviation from 12 V.

![graph results](images/exp-02-graph.png)

## Measurement results

| Commanded duty (%) | Mean output (V) | Output ripple (Vpp) | Mean current (A) | Peak current (A) | Minimum current (A) | Current ripple (App) | Relative current ripple (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 69.000000 | 11.654326 | 0.084009 | 0.810549 | 0.964290 | 0.656471 | 0.307818 | 37.976543 |
| 69.444444 | 11.822644 | 0.085804 | 0.834634 | 0.989197 | 0.679733 | 0.309464 | 37.077789 |
| 69.888889 | 11.995785 | 0.087999 | 0.859790 | 1.015256 | 0.703987 | 0.311269 | 36.202875 |
| 70.333333 | 12.173711 | 0.089714 | 0.886083 | 1.042370 | 0.729419 | 0.312952 | 35.318574 |
| 70.777778 | 12.356785 | 0.087563 | 0.913578 | 1.070652 | 0.756159 | 0.314493 | 34.424289 |
| 71.222222 | 12.545069 | 0.089525 | 0.942310 | 1.100246 | 0.784037 | 0.316209 | 33.556744 |
| 71.666667 | 12.739090 | 0.096309 | 0.972472 | 1.131258 | 0.813298 | 0.317960 | 32.696006 |
| 72.111111 | 12.938491 | 0.093738 | 1.004033 | 1.163603 | 0.844116 | 0.319486 | 31.820296 |
| 72.555556 | 13.144340 | 0.101253 | 1.037124 | 1.197667 | 0.876304 | 0.321364 | 30.986061 |
| 73.000000 | 13.356265 | 0.103591 | 1.071911 | 1.233090 | 0.910200 | 0.322890 | 30.122843 |

<!-- TODO: Insert the EXP-02 LTspice duty-cycle sweep.
Suggested filename: exp-02-duty-cycle-sweep.png -->

## Engineering analysis

Step 3 (69.888889% duty) was closest to 12 V. Its deviation was -4.215 mV (-0.03513%). Its duty was 0.722222 percentage points above the ideal reference, reflecting the modeled losses and switching behavior.

Compared with EXP-01, the shorter on-time lowered absolute ripple from 0.325704 to 0.311269 App. The average dropped from 1.138027 to 0.859790 A as output power fell from roughly 3.939 to 2.998 W. Since the average fell proportionally more than the ripple amplitude, the ratio rose from 28.620% to 36.203%.

## Requirement verification

| Check | Result | Status |
| --- | --- | --- |
| Output voltage | 11.995785 V at step 3 | Preliminary |
| Output voltage ripple | 87.999 mVpp at step 3, below 120 mVpp | Pass at tested conditions |
| Inductor current ripple | 36.202875% at step 3, above 30% | Fail |
| CCM | Minimum current of 0.703987 A at step 3 | Pass at tested conditions |

## Limitations

The sweep resolves ten discrete duty points at one input voltage and one load. The closest sampled voltage approximates the nominal target. A formal voltage tolerance and realistic input ripple data remain pending. See the [common model limitations](simulation.md#model-limitations).

## Conclusion

The duty sweep established a near-rated 12 V operating point, where the 82 µH inductance exceeded the 30% current ripple limit.

## Next experiment

[EXP-03](experiment-03.md) tests whether a higher inductance can reduce the current ripple with margin.
