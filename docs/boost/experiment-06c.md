# EXP-06C — Input capacitor ESR sensitivity

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

**Status:** Completed simulation · December 11, 2026

## Objective

Quantify sensitivity to series resistance and establish an input capacitor ESR screening value against the 30 mVpp input ripple requirement. [EXP-06B](experiment-06b.md) established the 94 µF candidate bank.

## Theoretical background and working hypothesis

For two identical branches and negligible ESL, the bank's resistive impedance at sufficiently high frequency is

$$
R_\mathrm{ESR,eq}=\frac{R_\mathrm{ESR}}{2},\qquad
R_\mathrm{ripple,eq}=R_s\parallel R_\mathrm{ESR,eq}.
$$

When bank reactance and parasitic inductive impedance are small compared with ESR over the important ripple harmonics,

$$
\Delta V_\mathrm{in}\approx\Delta I_L(R_s\parallel R_\mathrm{ESR,eq}).
$$

At low ESR the finite capacitance still produces a voltage swing. The expected transition is from nearly capacitive ripple at very low ESR to greater ESR sensitivity as the resistive drop increases. Per-branch capacitor dissipation is $I_{C,\mathrm{RMS}}^2R_\mathrm{ESR}$ for the constant-ESR model.

The working hypothesis is a retrospective reconstruction of the engineering rationale.

## Configuration

Hold the [EXP-06B setup](experiment-06b.md#configuration) fixed, including 4.2 V upstream, 200 mΩ, 150 µH, 48 Ω, 100 kHz and 65.7222% duty. Use two 47 µF capacitors with equal swept ESR. The linked setup specifies the inherited passive, semiconductor and driver assumptions and transient settings. Separate historical run files for this sweep were unavailable.

### Reconstructed LTspice directives

Replace EXP-06B's capacitance sweep, fixed ESR directive and input voltage measurements with the following. Retain the 50 ms transient and maximum timestep of 20 ns.

~~~spice
.param CIN=47u
.step param ESR_CIN list 1m 10m 25m 50m 100m 130m 200m

.meas tran VIN_AVG AVG V(vin) FROM 40m TO 50m
.meas tran VIN_PP PP V(vin) FROM 40m TO 50m
~~~

## Procedure

Bind both series resistances to `{ESR_CIN}` and measure average and peak-to-peak converter terminal voltage over 40–50 ms at every step.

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

<!-- TODO: Add the original LTspice plot at docs/boost/images/exp-06c-esr-sensitivity.png. -->

## Engineering analysis and requirement verification

The ripple is 2.36845–2.40660 mVpp at 1–10 mΩ, then rises to 11.84034 mVpp at 200 mΩ. Two 130 mΩ branches yield 65 mΩ bank ESR and 49.06 mΩ in parallel with the modeled source. At that step, EXP-06C reports 8.76760 mVpp. EXP-06B reports 8.7576 mVpp at the corresponding 94 µF and 130 mΩ setting. The 0.0100 mVpp difference has an unverified cause. Every reported case meets 30 mVpp under these conditions.

## Design decision

Screen two 47 µF input capacitors at ≤130 mΩ per capacitor. Lower ESR can reduce ripple and dissipation, but its value depends on achieved ripple margin, thermal limits and part cost. Manufacturer verification is pending for effective capacitance, voltage rating, ESR, temperature behavior, ripple-current rating and layout parasitics. [EXP-06D](experiment-06d.md) used 10 mΩ per capacitor as a simulation setting. [EXP-07](experiment-07.md) evaluated the provisional 130 mΩ value at the selected rated points.

## Model limitations

Fixed ESR omits its frequency and temperature dependence. Capacitor ESL and wiring inductance can affect switching harmonics and are outside the simplified RC impedance.
