# EXP-06C — Input capacitor ESR sensitivity

**Status:** Completed simulation · December 11, 2026

## Configuration

Use the [EXP-06B setup](experiment-06b.md#configuration) with 94 µF total input capacitance (2 × 47 µF). Sweep ESR per capacitor and measure over 40–50 ms.

## Results

| ESR per capacitor (mΩ) | Vin ripple (mVpp) |
|---:|---:|
| 1 | 2.36845 |
| 10 | 2.40660 |
| 25 | 2.81096 |
| 50 | 4.14705 |
| 100 | 7.18307 |
| 130 | 8.76760 |
| 200 | 11.84034 |

<!-- LTspice screenshot placeholder: EXP-06C input ripple across the per-capacitor ESR sweep. -->

## Design decision

ESR is a major contributor to the input ripple floor. At sufficiently low ESR, finite capacitance dominates. With high capacitance and negligible ESL, the resistive ripple approximates $\Delta V_\mathrm{in}\approx\Delta I_L (R_s\parallel\mathrm{ESR}_\mathrm{eq})$. Two 130 mΩ branches give 65 mΩ equivalent ESR. In parallel with the 200 mΩ source resistance, this gives 49.06 mΩ.

The reported 130 mΩ point differs from EXP-06B’s corresponding 94 µF point by 0.0100 mVpp. The cause is unverified.

All tested values meet the 30 mVpp input ripple target at this operating point. Screen candidates at ≤130 mΩ per capacitor provisionally, pending rated-power verification. The 10 mΩ value used in [EXP-06D](experiment-06d.md) is a simulation setting. See [capacitor selection](capacitors.md#input-capacitor) for the remaining selection criteria.
