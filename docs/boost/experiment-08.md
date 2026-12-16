# EXP-08 — Selected component verification

!!! info "Component-Based Design Verification"
    EXP-08 uses the selected-component configuration to guide preliminary prototype decisions. Open-loop simulations cannot establish hardware performance or final approval.

**Simulation date:** December 13, 2026

Can the preliminary parts sustain near-rated operation at the three battery voltages? The working hypothesis was that adjusting duty for source sag and revised device drops would restore the 12 V target while preserving CCM and ripple margin.

## Selected operating points

Follow the [common setup](experiment-08-setup.md) and replace the initial [EXP-08A](experiment-08a.md) command with the sweeps in [EXP-08C](experiment-08c.md), [EXP-08B](experiment-08b.md) and [EXP-08D](experiment-08d.md), respectively. Select the mean closest to 12 V within the provisional ±1% band. Results cover nominal components, 200 mΩ source resistance, 48 Ω and 27 °C only. The 40–50 ms averages and extrema come from LTspice. Startup maxima cover 0–50 ms. Errors and efficiencies are calculated.

| Parameter | Minimum | Nominal | Maximum |
| --- | ---: | ---: | ---: |
| Battery voltage (V) | 3 | 3.7 | 4.2 |
| Selected step | 2 | 1 | 2 |
| Duty (%) | 77 | 70.5 | 66 |
| VIN_AVG (V) | 2.76404 | 3.52043 | 4.04604 |
| VIN_MIN (V) | 2.76209 | 3.51828 | 4.04381 |
| VOUT_AVG (V) | 12.0501 | 11.9643 | 11.9177 |
| Output error (%) | 0.417295 | -0.297857 | -0.686148 |
| Input ripple (mVpp) | 2.99525 | 3.47424 | 3.71647 |
| Output ripple (mVpp) | 96.8294 | 77.9734 | 70.3239 |
| IL_AVG (A) | 1.17979 | 0.897829 | 0.769823 |
| IL_MAX (A) | 1.24956 | 0.980303 | 0.859091 |
| IL_RMS (A) | 1.18049 | 0.899108 | 0.771568 |
| IL_MIN (A) | 1.10987 | 0.815206 | 0.680405 |
| IL_RIPPLE_PCT | 11.8405 | 18.3885 | 23.2113 |
| IOUT_AVG (A) | 0.251043 | 0.249255 | 0.248285 |
| PIN (W) | 3.53937 | 3.32197 | 3.23326 |
| POUT (W) | 3.02511 | 2.98217 | 2.95898 |
| PLOSS (W) | 0.514257 | 0.339797 | 0.274272 |
| Battery-to-load efficiency (%) | 85.4704 | 89.7712 | 91.5172 |
| Converter-only efficiency (%) | 92.7669 | 94.3503 | 94.9999 |
| IL_STARTUP_MAX (A) | 5.64296 | 5.64885 | 5.56707 |
| VOUT_STARTUP_MAX (V) | 12.3038 | 12.7037 | 12.9615 |
| VDS_STARTUP_MAX (V) | 12.6663 | 13.0588 | 13.3127 |

[Selected data](data/exp-08-selected.csv) · [Power data](data/exp-08-power.csv)

The highest peak and RMS currents occur at 3.0 V, where the converter draws more current for similar power. At 4.2 V the larger on-time voltage product and lower mean current increase relative ripple. All minimum currents remain positive. Worst input ripple (3.716 mVpp), output ripple (96.829 mVpp) and current ripple (23.211%) meet the respective 30 mVpp, 120 mVpp and 30% limits.

## Power accounting

Reported powers in watts include integrated branch powers and calculated sums, differences and allowances.

| Loss component | 3.0 V | 3.7 V | 4.2 V |
| --- | ---: | ---: | ---: |
| PCELL_LOSS | 0.0278385 | 0.0161226 | 0.0118533 |
| PPATH_LOSS | 0.250547 | 0.145103 | 0.10668 |
| PSOURCE_LOSS | 0.278385 | 0.161226 | 0.118533 |
| PCONV_IN | 3.26098 | 3.16074 | 3.11472 |
| PCONV_LOSS | 0.235872 | 0.178571 | 0.155739 |
| PL_COPPER | 0.055742 | 0.0323358 | 0.0238127 |
| PCIN1 | 1.41025e-05 | 1.96607e-05 | 2.30065e-05 |
| PCIN2 | 1.41025e-05 | 1.96607e-05 | 2.30065e-05 |
| PCOUT1 | 0.00756446 | 0.00525834 | 0.00422354 |
| PCOUT2 | 0.00756446 | 0.00525834 | 0.00422354 |
| PCAP_LOSS | 0.0151571 | 0.010556 | 0.00849309 |
| PDIODE | 0.0898211 | 0.0843092 | 0.0815718 |
| PGATE_NET | 0.0148463 | 0.0146834 | 0.0145698 |
| PAUX_BUDGET | 0.0195863 | 0.186468 | 0.247902 |
| POWER_BALANCE | -1.27782e-11 | 4.27974e-08 | -1.46777e-07 |

$$
P_{source}=I_{s,RMS}^2R_s,\quad P_{L,copper}=I_{L,RMS}^2R_{DCR},\quad
P_{C,ESR}=I_{C,RMS}^2R_{ESR},\quad P_D=\langle v_D i_D\rangle
$$

$$
P_{unallocated}=P_{in}-P_{out}-P_{source}-P_{L,copper}-P_{cap}-P_D
$$

The 180 mΩ path accounts for 90% of modeled source loss. At minimum battery voltage this path alone consumes 251 mW, more than the entire converter loss on the battery boundary. Measure path resistance before relying on the efficiency margin.

The source balance checks only the split between source resistance and converter input. The independent PWM source also supplies energy. Complete modeled terminal loss equals $P_{in}+P_{gate,net}-P_{out}$ in steady state. The battery residual cannot isolate MOSFET dissipation.

$$
\eta_{bat-load}=\frac{P_{out}}{P_{in}},\quad
\eta_{conv}=\frac{P_{out}}{P_{conv,in}},\quad
\eta_{partial}=\frac{P_{out}}{P_{in}+P_{gate,net}}
$$

$$
P_{aux,max}=\frac{P_{out}}{0.85}-P_{in},\qquad
P_{remaining}=P_{aux,max}-P_{gate,net}
$$

Run `python scripts/check_exp08.py` from the repository root to recalculate from both CSVs. Output error is $100(V_{out,avg}-12)/12$ percent.

| Derived metric | 3.0 V | 3.7 V | 4.2 V |
| --- | ---: | ---: | ---: |
| Output error (%) | 0.417295 | -0.297857 | -0.686148 |
| Battery-to-load efficiency (%) | 85.470375 | 89.771209 | 91.517158 |
| Converter-only efficiency (%) | 92.766852 | 94.350341 | 94.999912 |
| Partial efficiency (%) | 85.113358 | 89.376159 | 91.106612 |
| PAUX_BUDGET (W) | 0.019586 | 0.186468 | 0.247902 |
| Remaining budget (mW) | 4.739983 | 171.784819 | 233.331880 |
| Unallocated loss (mW) | 75.151443 | 51.370127 | 41.861163 |

Both battery and partial efficiencies exceed 85% at these points. At 3.0 V only 4.74 mW remains, likely insufficient for the NUCLEO board and auxiliary electronics. Full-system verification must count actual MCU, driver and supply conversion losses once at the system boundary.

## Comparison with EXP-07

Each cell shows [EXP-07](experiment-07.md) → EXP-08. Changes use percentage points (pp) for duties and efficiencies and relative change from EXP-07 elsewhere. The earlier 3.0 and 3.7 V duties and 3.0 V converter efficiency are estimates, including their associated changes.

| Metric | 3.0 V | 3.7 V | 4.2 V |
| --- | ---: | ---: | ---: |
| Duty (%) | 78 → 77 (-1.000 pp) | 71.5 → 70.5 (-1.000 pp) | 67 → 66 (-1.000 pp) |
| Output power (W) | 2.9978 → 3.02511 (+0.91%) | 2.98909 → 2.98217 (-0.23%) | 2.99597 → 2.95898 (-1.23%) |
| Input ripple (mVpp) | 6.86073 → 2.99525 (-56.34%) | 8.17037 → 3.47424 (-57.48%) | 8.89397 → 3.71647 (-58.21%) |
| Output ripple (mVpp) | 102.525 → 96.8294 (-5.56%) | 82.6921 → 77.9734 (-5.71%) | 78.104 → 70.3239 (-9.96%) |
| IL peak (A) | 1.25 → 1.24956 (-0.03%) | 0.986446 → 0.980303 (-0.62%) | 0.871342 → 0.859091 (-1.41%) |
| IL RMS (A) | 1.18159 → 1.18049 (-0.09%) | 0.905449 → 0.899108 (-0.70%) | 0.7836 → 0.771568 (-1.54%) |
| Total loss (mW) | 544.934 → 514.257 (-5.63%) | 356.44 → 339.797 (-4.67%) | 287.964 → 274.272 (-4.75%) |
| Battery-to-load efficiency (%) | 84.6183 → 85.4704 (+0.852 pp) | 89.3458 → 89.7712 (+0.425 pp) | 91.2311 → 91.5172 (+0.286 pp) |
| Converter-only efficiency (%) | 91.85 → 92.7669 (+0.917 pp) | 93.9379 → 94.3503 (+0.412 pp) | 94.7603 → 94.9999 (+0.240 pp) |

Maximum input ripple fell 58.21% and maximum output ripple fell 5.56%. The duty commands, attained powers and multiple model parameters changed together. These near-rated comparisons cannot isolate the effect of any one component.

## Startup and overshoot

At fixed duty the low initial output reduces the opposing off-time voltage. Positive net volt-seconds can accumulate current across cycles because $v_L=L\,di_L/dt$. The largest selected current was 5.649 A at nominal battery voltage. The highest selected output and drain peaks occurred at 4.2 V (12.961 V and 13.313 V). Across B–D sweeps the corresponding maxima reached 5.740 A, 13.114 V and 13.466 V. The separate initial A case reached 5.833 A.

The author visually estimated less than about 2.5 ms of elevated nominal current. No automatic duration measurement was supplied. Assuming the nominal peak persists throughout that interval gives a conditional winding heating bound.

$$
E_{copper}=\int i_L^2(t)R_{DCR}\,dt
\le (5.64885234833)^2(0.04)(2.5\times10^{-3})\,\mathrm J
\approx 3.19\,\mathrm{mJ}
$$

This estimate excludes core loss, semiconductor heating and temperature dependence. Normal LTspice initialization does not establish battery connection, cold-start or restart behavior. Review saturation and current ratings, MOSFET pulse current and safe operating area, repetitive diode pulse current, source and battery protection limits and overshoot. Design soft-start and independent hardware overcurrent protection before assessing startup safety.

## Design decision

EXP-08 demonstrates preliminary near-rated steady-state operation at the three selected battery voltages using the updated component models. The results support proceeding to detailed schematic and protection design. Full-system efficiency, component rating approval, startup protection, and hardware performance remain unverified.

See the [Prototype V1 baseline](prototype-v1.md) and [verification matrix](verification.md).

<!-- Reserved for images/exp-08-efficiency-comparison.png -->
<!-- Reserved for images/exp-08-power-loss-distribution.png -->
<!-- Reserved for images/exp-08-auxiliary-power-budget.png -->
