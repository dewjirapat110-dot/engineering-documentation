# EXP-06B — Input capacitance sweep

**Status:** Completed simulation · December 11, 2026

## Configuration

The sweep uses the highest input-ripple source condition from [EXP-06A](experiment-06a.md): 4.2 V upstream, 200 mΩ series source resistance, 150 µH inductance, 100 kHz PWM, 48 Ω load and 65.7222% duty. Two identical capacitors are in parallel, each with 130 mΩ ESR. Measurements cover 40–50 ms.

## Results

| Total Cin (µF) | Vin ripple (mVpp) | Vout average (V) |
|---:|---:|---:|
| 20 | 11.0445 | 11.577840 |
| 44 | 9.0418 | 11.577861 |
| 94 | 8.7576 | 11.577892 |
| 200 | 8.6961 | 11.577869 |
| 300 | 8.6889 | 11.577872 |
| 440 | 8.6837 | 11.577854 |
| 660 | 8.6832 | 11.577859 |
| 940 | 8.6699 | 11.577881 |

<!-- LTspice screenshot placeholder: EXP-06B input ripple across the capacitance sweep. -->

## Design decision

Ripple improvement tapers around 94 µF. Reducing the bank from 440 µF to 94 µF reduces nominal capacitance by 78.64% and raises input ripple by 0.85%. Average input and output voltages are effectively unchanged over the sweep. The ripple floor is consistent with the combined source and capacitor ESR impedance.

Use 2 × 47 µF for the [preliminary design](prototype-v1.md). Rated-power verification with real components remains pending. See [EXP-06C](experiment-06c.md) for ESR sensitivity.
