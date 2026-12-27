# EXP-09D — Nominal battery voltage (3.7 V)

Owner-reported LTspice results · [Setup and step assumptions](experiment-09-setup.md) · [EXP-09 analysis](experiment-09.md)

~~~spice
.param VBAT=3.7
.param LVAL=150u
.param RDCR=62m
.step param DUTY list 0.700 0.705 0.710 0.715
~~~

| Duty | Vout average (V) | Output error (%) | Partial efficiency (%) | Startup current (A) |
|---|---:|---:|---:|---:|
| 0.700 | 11.716826 | -2.359785 | 89.091754 | 5.345589 |
| 0.705 | 11.899160 | -0.840336 | 88.888515 | 5.429771 |
| 0.710 | 12.086549 | 0.721240 | 88.671792 | 5.515396 |
| 0.715 | 12.279180 | 2.326501 | 88.441213 | 5.602497 |

Both 0.705 and 0.710 meet the provisional band. **Select 0.710** because the deviation is 86.55 mV versus 100.84 mV at 0.705, despite slightly lower efficiency.
