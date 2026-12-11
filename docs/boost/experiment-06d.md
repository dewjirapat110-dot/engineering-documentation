# EXP-06D — Load sweep

**Status:** Completed simulation · December 11, 2026

## Configuration

Use 3.7 V upstream, 200 mΩ source resistance, a 150 µH inductor, 2 × 47 µF input capacitors with 10 mΩ ESR each, and 2 × 100 µF output capacitors. PWM is fixed at 100 kHz and 69.8889% duty. Measurements cover 40–50 ms.

## Results

| Rload (Ω) | Vin avg (V) | Vout avg (V) | Vout ripple (mVpp) | IL avg (A) | IL peak (A) | IL RMS (A) | Actual Pout (W) | Efficiency (%) | Loss (W) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 144 | 3.642089 | 12.086253 | 49.718 | 0.289556 | 0.374622 | 0.293710 | 1.014428 | 94.6862 | 0.056930 |
| 72 | 3.587583 | 11.755148 | 67.756 | 0.562085 | 0.645184 | 0.564137 | 1.919219 | 92.2827 | 0.160497 |
| 48 | 3.535860 | 11.452872 | 80.153 | 0.820699 | 0.901922 | 0.822043 | 2.732685 | 89.9920 | 0.303901 |
| 36 | 3.486699 | 11.170315 | 92.552 | 1.066503 | 1.145923 | 1.067493 | 3.466026 | 87.8350 | 0.480037 |
| 24 | 3.395209 | 10.649994 | 123.659 | 1.523957 | 1.600095 | 1.524593 | 4.726017 | 83.8148 | 0.912625 |
| 18 | 3.311848 | 10.180732 | 151.426 | 1.940761 | 2.013886 | 1.941222 | 5.758366 | 80.1910 | 1.422448 |
| 12 | 3.165188 | 9.360699 | 199.356 | 2.674062 | 2.741919 | 2.674350 | 7.302411 | 73.8062 | 2.591620 |

<!-- LTspice screenshot placeholder: EXP-06D settled output voltage and inductor current across the load sweep. -->

All seven points remain in CCM. As load resistance decreases, the average, peak and RMS inductor currents rise. Absolute inductor ripple falls from 170.275 mA to 135.821 mA, consistent with input sag and increasing resistive drops.

Efficiency includes modeled source resistance loss and excludes separate PWM, MCU and gate-driver supply power. At 12 Ω, estimated source loss is about 1.43 W, at least 55% of the 2.592 W net loss.

## Design implications

Fixed-duty open-loop operation cannot maintain 12 V across the sweep. The 48 Ω case delivers 11.453 V and 2.733 W. The higher-power points are exploratory stress observations. The rated target remains 3 W, pending verification at approximately 12 V into 48 Ω across the battery range. The 12 Ω case delivers 7.302 W and does not validate 12 W operation.
