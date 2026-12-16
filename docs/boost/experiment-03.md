# EXP-03 — Inductance optimization

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

## Objective

Identify an inductance that satisfies the 30% ripple criterion with margin at nominal input and rated load.

## Theoretical background

The inductor current rises while the MOSFET conducts. Starting from the inductor law and approximating its on-interval voltage as the input voltage gives:

$$
v_L=L\frac{di_L}{dt},\qquad
\Delta I_L=\frac{1}{L}\int_0^{D/f_s} v_L(t)\,dt
\approx\frac{V_\mathrm{in}D}{Lf_s}.
$$

At fixed input voltage, duty and frequency, the swing is approximately proportional to $1/L$.

## Hypothesis

Increasing inductance should reduce peak-to-peak and relative ripple. Mean output voltage and input current should change only slightly with load, duty, input voltage and winding resistance held fixed.

## Simulation configuration

Use the [common setup](simulation.md) with 3.7 V input, duty 0.6988888889, 48 Ω and 100 kHz. Hold inductor DCR at 70 mΩ and step the ideal inductance:

```spice
.step param LVAL list 82u 100u 120u 150u
```

## Experimental procedure

1. Run the four inductance cases and extract measurements over 40–50 ms.
2. Use the 82 µH case as the reference and scale its measured current ripple by $82/L$ with $L$ expressed in µH.
3. Compare the predicted and simulated ripple and assess the margin below 30%.

![graph results](images/exp-03-graph.png)

## Measurement results

| Inductance (µH) | Mean output (V) | Output ripple (Vpp) | Mean current (A) | Peak current (A) | Minimum current (A) | Current ripple (App) | Relative current ripple (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 82 | 11.995835 | 0.087848 | 0.859782 | 1.015227 | 0.704066 | 0.311160 | 36.190627 |
| 100 | 11.996035 | 0.082362 | 0.859749 | 0.987289 | 0.732001 | 0.255288 | 29.693364 |
| 120 | 11.996254 | 0.080962 | 0.859722 | 0.965954 | 0.753330 | 0.212624 | 24.731754 |
| 150 | 11.996547 | 0.079852 | 0.859731 | 0.944747 | 0.774582 | 0.170165 | 19.792791 |

<!-- TODO: Insert the EXP-03 inductor current comparison.
Suggested filename: exp-03-inductor-current-comparison.png -->

## Engineering analysis

| Inductance (µH) | Predicted ripple (App) | Simulated ripple (App) | Simulation relative to prediction (%) |
| --- | --- | --- | --- |
| 82 | 0.311160 | 0.311160 | 0.0000 |
| 100 | 0.255151 | 0.255288 | 0.0536 |
| 120 | 0.212626 | 0.212624 | -0.0009 |
| 150 | 0.170101 | 0.170165 | 0.0377 |

The load and fixed duty keep average power transfer nearly constant. In steady-state CCM, the mean load current is approximately $(1-D)I_{L,\mathrm{avg}}$. The ideal conversion ratio is independent of inductance, and the small changes in modeled losses leave the mean output within 0.712 mV across this sweep.

Output ripple drops by about 9.1%, while current ripple amplitude drops by about 45.3%. Capacitive droop depends mainly on load current and on-time. The output-capacitor ESR also sees commutation steps set by the full inductor current at turn-off and turn-on, so reducing the current swing only reduces part of the output ripple.

## Requirement verification

- **82 µH — Fail.** Relative ripple is 36.190627%.
- **100 µH — Pass at tested conditions.** The 29.693364% result leaves 0.307 percentage points of margin. At −10% inductance and fixed average current, simple inverse-inductance scaling predicts about 32.99%, above the limit.
- **120 µH and 150 µH — Pass at tested conditions.** Relative ripple falls to 24.731754% and 19.792791%, respectively. The 150 µH case provides 10.21 percentage points of nominal-input margin.
- **Output ripple and CCM — Pass at tested conditions.** All four runs remain below 120 mVpp and have positive minimum inductor current.

## Limitations

DCR was fixed to isolate inductance. Physical parts can differ in DCR, thermal behavior, DC-bias characteristics and core loss. The tolerance example is a prediction at fixed operating conditions. See the [common model limitations](simulation.md#model-limitations).

## Conclusion

Use 150 µH as the next simulation candidate. Physical part selection remains pending.

## Next experiment

[EXP-04](experiment-04.md) checks the 150 µH candidate at minimum, nominal and maximum input voltage.
