# EXP-09 — Cost-optimized inductor verification

**Documentation date:** 2026-12-27 · Design Simulation Evidence

**Approve Bourns 2114-H-RC for preliminary Prototype V1 procurement only.** The lower price benefits the first educational build. At the three selected open-loop points, output error, ripple and CCM meet the provisional criteria. At 3.0 V, partial efficiency falls to 84.363%, leaving a 26.40 mW deficit before actual auxiliary loads.

!!! warning "Design verification remains open"
    No energization or product release is approved. Design soft-start and independent hardware overcurrent protection before initial power-stage testing. See the [verification matrix](verification.md).

## Component decision

| Parameter | Previous component | New component |
|---|---:|---:|
| Manufacturer | Bourns | Bourns |
| Part number | 1140-151K-RC | 2114-H-RC |
| Nominal inductance | 150 µH | 150 µH |
| Maximum DCR | 40 mΩ | 62 mΩ |
| Rated current | 8.3 A | 3.4 A |
| Saturation current | 16.9 A | Not explicitly specified |
| Price per unit | THB 483.14 | THB 102.11 |

![Historical inductor prices](data/exp-09-cost.svg)

The historical [distributor](https://www.digikey.co.th/en/products/detail/bourns-inc/2114-H-RC/775350) comparison excludes shipping and other purchasing costs. Savings are THB 381.03 per unit (78.86534%, rounded to 78.87%). The original estimate was approximately 78.86%. Confirm current pricing before ordering.

The [Bourns 2100 series](https://www.bourns.com/docs/product-datasheets/2100_series.pdf) horizontal through-hole toroid spans 127.5–172.5 µH at ±15% nominal tolerance. The 3.4 A DC rating corresponds to a maximum 30 °C temperature rise under manufacturer test conditions. It gives no explicit saturation threshold. Inductance at rated current is 84.3 µH ±15%.

## First-order prediction

$$
\Delta R_{\mathrm{DCR}}=62-40=22\ \mathrm{m}\Omega
$$

At unchanged RMS current the winding loss increases by

$$
\Delta P_L=I_{L,\mathrm{RMS}}^2\Delta R_{\mathrm{DCR}}
$$

The EXP-08 RMS currents give the following increases.

| Battery voltage | Previous RMS current | Estimated additional copper loss |
|---|---:|---:|
| 3.0 V | 1.18049 A | 30.66 mW |
| 3.7 V | 0.899108 A | 17.78 mW |
| 4.2 V | 0.771568 A | 13.10 mW |

The corresponding pre-simulation estimates use EXP-08 output power.

| Battery voltage | Estimated efficiency |
|---|---:|
| 3.0 V | 84.385% |
| 3.7 V | 88.902% |
| 4.2 V | 90.740% |


These predictions hold output power, RMS current and other losses approximately constant. The 3.0 V result agrees within 0.022 percentage point. See [minimum-voltage losses](experiment-09c.md) for the source resistance estimate.

## Selected operating points

These are owner-reported LTspice tables. No independent rerun or hardware measurement was performed. The [setup](experiment-09-setup.md) reconstructs EXP-08 with updated winding resistance. [EXP-09A](experiment-09a.md) screened inductance before duty selection at [4.2 V](experiment-09b.md), [3.0 V](experiment-09c.md) and [3.7 V](experiment-09d.md). Each selected duty minimizes absolute output error among its four samples.

![Duty sweeps with shaded provisional voltage band](data/exp-09-duty.svg)

[Selected CSV](data/exp-09-selected.csv) · [Sensitivity CSV](data/exp-09-sensitivity.csv) · [Duty CSV](data/exp-09-duty-sweeps.csv)

DUTY is a command. Voltage and current statistics, source and load powers, net gate power and startup extrema are reported simulator outputs. Error, gain (mean output divided by mean terminal input), ripple fraction, losses, efficiencies and budget are calculated quantities. PP denotes peak-to-peak. Current ripple is peak-to-peak divided by mean current, expressed as a percentage.

| Measurement | 3.0 V | 3.7 V | 4.2 V |
|---|---:|---:|---:|
| DUTY | 0.770 | 0.710 | 0.665 |
| VIN_AVG (V) | 2.766117940 | 3.515267495 | 4.042050899 |
| VIN_MIN (V) | 2.764186621 | 3.513101101 | 4.039808273 |
| VIN_PP (V) | 0.002970219 | 0.003475666 | 0.003730297 |
| VOUT_AVG (V) | 11.944163706 | 12.086548835 | 12.036135115 |
| VOUT_PP (V) | 0.096130371 | 0.079086304 | 0.071674347 |
| VOUT_ERROR_PCT | -0.465302450 | 0.721240289 | 0.301125956 |
| GAIN_ACTUAL | 4.318024020 | 3.438301311 | 2.977729726 |
| IL_AVG (A) | 1.169410226 | 0.923662435 | 0.789745459 |
| IL_MAX (A) | 1.238580465 | 1.006048322 | 0.879164994 |
| IL_MIN (A) | 1.100079894 | 0.841109574 | 0.700162113 |
| IL_RMS (A) | 1.170102818 | 0.924903687 | 0.791452776 |
| IL_RIPPLE_PCT | 11.843625804 | 17.857037561 | 22.665895575 |
| IOUT_AVG (A) | 0.248836744 | 0.251803101 | 0.250752815 |
| PIN (W) | 3.508230900 | 3.417551393 | 3.316930979 |
| POUT (W) | 2.972167099 | 3.043445518 | 3.018106822 |
| PGATE_NET (W) | 0.014835821 | 0.014707559 | 0.014593826 |
| TOTAL_LOSS (W) | 0.550899622 | 0.388813435 | 0.313417983 |
| Battery-to-load efficiency (%) | 84.719825568 | 89.053394314 | 90.990944375 |
| Partial efficiency (%) | 84.363065884 | 88.671791962 | 90.592356326 |
| PL_COPPER (W) | 0.084886718 | 0.053037704 | 0.038836645 |
| PAUX_REMAIN (W) | -0.026399546 | 0.148265186 | 0.219189104 |
| VDS_MAX (V) | 12.365155220 | 12.477546609 | 12.409796715 |
| VGS_MAX (V) | 4.993783474 | 4.993788719 | 4.993793011 |
| IL_STARTUP_MAX (A) | 5.391251087 | 5.515395641 | 5.453116417 |
| VOUT_STARTUP_MAX (V) | 12.088430405 | 12.612162590 | 12.861300468 |
| VDS_STARTUP_MAX (V) | 12.449249268 | 12.965546609 | 13.209376335 |
| EL_STARTUP_0_5MS (J) | 0.002916893 | 0.002206114 | 0.001791244 |

## Power accounting



$$
\eta_{\mathrm{battery}}=100\frac{P_{\mathrm{out}}}{P_{\mathrm{in}}}
$$

$$
\eta_{\mathrm{partial}}=100\frac{P_{\mathrm{out}}}{P_{\mathrm{in}}+P_{\mathrm{gate,net}}}
$$

$$
P_{\mathrm{loss}}=P_{\mathrm{in}}+P_{\mathrm{gate,net}}-P_{\mathrm{out}}
$$

$$
P_{\mathrm{copper}}=I_{L,\mathrm{RMS}}^2R_{\mathrm{DCR}}
$$

$$
P_{\mathrm{aux,remain}}=\frac{P_{\mathrm{out}}}{0.85}-P_{\mathrm{in}}-P_{\mathrm{gate,net}}
$$


Battery power includes the modeled source path. Partial efficiency adds net power delivered by the ideal drive source. Positive headroom at 3.7 and 4.2 V must cover the remaining driver, supply and MCU demand. It cannot establish full-system compliance.

## Comparison with [EXP-08](experiment-08.md)

| Battery voltage | Previous partial efficiency | New partial efficiency | Change |
|---|---:|---:|---:|
| 3.0 V | 85.113% | 84.363% | -0.750 pp |
| 3.7 V | 89.376% | 88.672% | -0.704 pp |
| 4.2 V | 91.107% | 90.592% | -0.514 pp |

Changes in percentage points use unrounded efficiencies. Duty changed from 70.5% to 71% at nominal voltage and from 66% to 66.5% at maximum voltage. At minimum voltage duty stayed at 77%, but output fell from 3.025 W to 2.972 W. These near-rated comparisons cannot isolate DCR.

![Efficiency and system threshold](data/exp-09-efficiency.svg)

![Winding losses at selected points](data/exp-09-copper.svg)

## Inductance margin and startup

At fixed terminal voltage, duty and frequency, the ideal on-time estimate is

$$
\Delta I_L=\frac{V_{\mathrm{in}}D}{Lf_s}\propto\frac{1}{L}.
$$

At 4.2 V and 66.5% duty, the reported 150 µH ripple is 22.67%. Holding mean current approximately constant gives **estimates** of 26.67% at 127.5 µH and 19.71% at 172.5 µH. These estimates support ending repetitive steady-state sweeps this iteration. The 69% sensitivity sweep used a different operating point.

Startup peaks reached 5.515 A at selected duties and 6.890 A in sensitivity testing. Exceeding the thermal DC rating alone establishes neither pulse failure nor saturation. Current-dependent inductance, core loss, temperature, combined component variation, PCB parasitics, actual path resistance and protected startup remain unverified. Continue with the [roadmap](roadmap.md).
