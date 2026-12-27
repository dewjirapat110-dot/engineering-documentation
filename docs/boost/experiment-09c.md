# EXP-09C — Minimum battery voltage (3.0 V)

Owner-reported LTspice results · [Setup and step assumptions](experiment-09-setup.md) · [EXP-09 analysis](experiment-09.md)

~~~spice
.param VBAT=3.0
.param LVAL=150u
.param RDCR=62m
.step param DUTY list 0.765 0.770 0.775 0.780
~~~

| Duty | Vout average (V) | Output error (%) | Partial efficiency (%) | Startup current (A) |
|---|---:|---:|---:|---:|
| 0.765 | 11.730786 | -2.243453 | 84.789961 | 5.305459 |
| 0.770 | 11.944164 | -0.465302 | 84.363066 | 5.391251 |
| 0.775 | 12.163737 | 1.364478 | 83.910011 | 5.478568 |
| 0.780 | 12.389528 | 3.246063 | 83.422589 | 5.567546 |

**Select 0.770.** Only this point meets the voltage band. Partial efficiency falls 0.022 percentage point below the 84.385% prediction and already misses 85% before MCU and auxiliary loads.

Of 550.900 mW modeled loss including net gate power, 84.887 mW is winding loss. Using the mean current of 1.16941 A in \(I^2R\) gives approximately 246.15 mW in the assumed external path and 27.35 mW in the cell. These estimates omit ripple and are not RMS loss measurements.

The auxiliary budget is −26.40 mW. At unchanged current, recovering that deficit alone requires about \(26.40\,\mathrm{mW}/(1.16941\,\mathrm A)^2=19.3\,\mathrm{m}\Omega\) less resistance. Actual auxiliaries require additional margin. Keep RPATH at 180 mΩ until installed resistance is measured.
