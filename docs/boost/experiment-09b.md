# EXP-09B — Maximum battery voltage (4.2 V)

Owner-reported LTspice results · [Setup and step assumptions](experiment-09-setup.md) · [EXP-09 analysis](experiment-09.md)

~~~spice
.param VBAT=4.2
.param LVAL=150u
.param RDCR=62m
.step param DUTY list 0.655 0.660 0.665 0.670
~~~

| Duty | Vout average (V) | Output error (%) | Partial efficiency (%) | Startup current (A) |
|---|---:|---:|---:|---:|
| 0.655 | 11.705312 | -2.455729 | 90.860909 | 5.287021 |
| 0.660 | 11.868625 | -1.094792 | 90.730756 | 5.369453 |
| 0.665 | 12.036135 | 0.301126 | 90.592356 | 5.453116 |
| 0.670 | 12.208022 | 1.733518 | 90.446779 | 5.538228 |

**Select 0.665.** Only this point falls within 11.88–12.12 V. Its 36.1 mV deviation is the smallest tested.
