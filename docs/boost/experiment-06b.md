# EXP-06B — Input capacitance sweep

**Status: Planned**

## Objective

Sweep input capacitance to see how much it reduces converter terminal voltage ripple at the worst input-ripple point measured in [EXP-06A](experiment-06a.md#corrected-simulation-results).

## Planned simulation

| Parameter | Setting |
| --- | --- |
| Upstream battery voltage | 4.2 V |
| Series source resistance | 200 mΩ |
| Inductance | 150 µH |
| Input capacitor arrangement | Two identical parallel capacitors |
| Input capacitor ESR | 130 mΩ per capacitor, held constant |
| Other settings | Same as EXP-06A |

Set both input capacitor values to `{CIN}`. Each step changes the capacitance per branch. The bank capacitance is $2C_\mathrm{IN}$ and the equivalent ESR remains 65 mΩ.

~~~spice
.step param CIN list 10u 22u 47u 100u 150u 220u 330u 470u
~~~

Record terminal voltage ripple, source current ripple and RMS current in each input capacitor over 40–50 ms. Compare the 220 µF per-capacitor case with EXP-06A and assess how quickly the change in terminal ripple tapers off.

## Hypothesis

Increasing capacitance lowers the capacitive reactance $1/(\omega C)$ at a given switching harmonic. The benefit should diminish once the bank's 65 mΩ ESR dominates its impedance and the parallel combination with the source resistance approaches a floor. ESR, ESL and wiring parasitics are the subject of EXP-06C. See the [remaining roadmap](experiments/index.md#remaining-experiments).
