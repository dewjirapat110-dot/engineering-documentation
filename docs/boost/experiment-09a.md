# EXP-09A — Inductance sensitivity

Owner-reported LTspice results · [Setup and step assumptions](experiment-09-setup.md) · [EXP-09 analysis](experiment-09.md)

~~~spice
.param VBAT=4.2
.param DUTY=0.69
.param RDCR=62m
.step param LVAL list 71.655u 84.3u 127.5u 150u
~~~

| Parameter | 71.655 µH | 84.3 µH | 127.5 µH | 150 µH |
|---|---:|---:|---:|---:|
| Vout average (V) | 12.940683 | 12.941159 | 12.942094 | 12.942372 |
| Vin average (V) | 4.015590 | 4.015602 | 4.015613 | 4.015615 |
| Vin ripple (mV) | 8.067 | 6.855 | 4.534 | 3.854 |
| Vout ripple (mV) | 86.444 | 84.653 | 81.449 | 80.509 |
| Inductor RMS current (A) | 0.928795 | 0.926867 | 0.924069 | 0.923468 |
| Inductor peak current (A) | 1.114182 | 1.085313 | 1.029949 | 1.013741 |
| Inductor ripple (%) | 41.732 | 35.473 | 23.457 | 19.938 |
| Partial efficiency (%) | 89.747 | 89.760 | 89.778 | 89.783 |
| Copper loss (mW) | 53.485 | 53.263 | 52.942 | 52.873 |
| Startup peak current (A) | 6.890249 | 6.672987 | 6.113956 | 5.892996 |
| Startup maximum Vout (V) | 12.994780 | 13.049484 | 13.441444 | 13.653679 |
| Startup maximum Vds (V) | 13.348668 | 13.403116 | 13.795872 | 14.009269 |

Across the sweep the mean output moved just 1.689 mV. At 69% duty the converter delivered about 3.49 W into 48 Ω and exceeded the 12.12 V upper limit throughout. Lower inductance increased peak current and ripple. The 127.5 µH tolerance floor passed at this point. Both lower values exceeded 30%.

![Current ripple versus linear inductance](data/exp-09-ripple.svg)

84.3 µH and its lower tolerance bound (71.655 µH) are constant-L sensitivity cases. Neither reproduces nonlinear saturation. The 6.890 A startup peak warrants separate protection review.
