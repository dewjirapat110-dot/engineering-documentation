# EXP-07 — Rated operating point verification

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

**Simulation date:** December 12, 2026

[EXP-06A](experiment-06a.md) established how source sag reduces delivered power at a battery-based duty command. [EXP-06D](experiment-06d.md) quantified fixed-duty droop across resistive loads. EXP-07 adjusts duty independently at 3.0, 3.7 and 4.2 V upstream to recover approximately 12 V and 3 W into 48 Ω with 200 mΩ modeled source resistance. The cases use the same [passive baseline and measurement window](experiment-07-setup.md).

## Selected operating points

| Parameter | EXP-07A | EXP-07B | EXP-07C |
|---|---:|---:|---:|
| Battery voltage (V) | 3.0 | 3.7 | 4.2 |
| Source resistance (mΩ) | 200 | 200 | 200 |
| Selected step | 5 | 4 | 3 |
| Duty (%) | 78 estimated | 71.5 estimated | 67 |
| Vin average (V) | 2.763818 | 3.519161 | 4.043622 |
| Vin minimum (V) | 2.759993 | 3.514715 | 4.038860 |
| Vout average (V) | 11.995561 | 11.978127 | 11.991918 |
| Output power (W) | 2.997802 | 2.989088 | 2.995972 |
| Input ripple (mVpp) | 6.860733 | 8.170366 | 8.893967 |
| Output ripple (mVpp) | 102.524757 | 82.692146 | 78.104019 |
| IL average (A) | 1.180912 | 0.904197 | 0.781889 |
| IL peak (A) | 1.249998 | 0.986446 | 0.871342 |
| IL RMS (A) | 1.181588 | 0.905449 | 0.783600 |
| IL minimum (A) | 1.111655 | 0.821750 | 0.692256 |
| IL ripple (%) | 11.714870 | 18.214634 | 22.904174 |
| Source resistance loss (mW) | 278.91 estimated | 163.543177 | 122.304412 |
| Converter internal loss (mW) | 266.02 estimated | 192.896503 | 165.659550 |
| Total loss (mW) | 544.933562 | 356.439723 | 287.963813 |
| Battery-to-load efficiency (%) | 84.618281 | 89.345784 | 91.231138 |
| Converter-only efficiency (%) | Approximately 91.85 | 93.937855 | 94.760315 |
| Auxiliary budget (mW) | -15.909768 | 171.046375 | 240.737157 |

See [EXP-07A](experiment-07a.md), [EXP-07B](experiment-07b.md) and [EXP-07C](experiment-07c.md) for the complete primary sweeps and selected-point measurements. Voltages, currents and average powers are LTspice results. Ratios, loss differences and auxiliary budgets are derived from those measurements. EXP-07A's loss partition and converter-only efficiency are estimates based on mean source current. Step numbers identify the EXP-07A and EXP-07B runs because each reported sweep has 12 rows and its proposed command would produce 11. The EXP-07C log confirms the Step 3 command.

<!-- TODO: Add the battery-to-load efficiency comparison at docs/boost/images/exp-07-efficiency-comparison.png. -->
<!-- TODO: Add the loss split at docs/boost/images/exp-07-loss-comparison.png. Label the EXP-07A partition as estimated. -->

## Duty, terminal voltage and inductor current

In ideal steady-state CCM, volt-second balance gives

$$
V_\mathrm{out}=\frac{V_\mathrm{in}}{1-D},\qquad
D=1-\frac{V_\mathrm{in}}{V_\mathrm{out}}.
$$

The modeled series resistor lowers the instantaneous converter terminal voltage.

$$
v_\mathrm{in}=v_\mathrm{bat}-i_sR_s
$$

Using the upstream voltages gives ideal duties of 75.0%, 69.17% and 65.0% for 12 V. Using the simulated mean terminal voltages raises those estimates to 76.97%, 70.67% and 66.30%. Winding and switch drops during conduction and the rectifier forward drop during energy transfer require further duty adjustment.

During the on-time, approximate the inductor voltage by the mean terminal voltage and integrate over $D/f_s$.

$$
\Delta I_L\approx\frac{V_\mathrm{in}D}{Lf_s},\qquad
r_L=\frac{\Delta I_L}{I_{L,\mathrm{avg}}}\times100\%.
$$

The product $V_\mathrm{in}D$ rises across the three selected points, increasing the inductor ramp amplitude. At approximately constant output power, the required average source current falls as battery voltage rises. The 3.0 V case therefore has the greatest peak and RMS current, while the 4.2 V case has the greatest relative ripple. Positive minimum inductor currents establish CCM across the three measurement windows.

<!-- TODO: Add the cross-condition inductor current comparison at docs/boost/images/exp-07-inductor-current-comparison.png. -->

## Power and efficiency boundaries

For a resistive branch, average dissipation is $P_R=I_\mathrm{RMS}^2R$. The decrease in RMS current at higher battery voltage reduces winding and source losses. The battery and load powers average instantaneous power over the same 40–50 ms interval.

$$
P_\mathrm{bat}=\langle v_\mathrm{bat}i_s\rangle,\qquad
P_\mathrm{out}=\left\langle\frac{v_\mathrm{out}^2}{R_\mathrm{load}}\right\rangle.
$$

$$
\eta_\mathrm{bat-load}=\frac{P_\mathrm{out}}{P_\mathrm{bat}},\qquad
\eta_\mathrm{conv}=\frac{P_\mathrm{out}}{P_\mathrm{conv,in}}.
$$

$P_\mathrm{conv,in}$ is the power after the series resistor. Converter internal loss is $P_\mathrm{conv,in}-P_\mathrm{out}$. When auxiliary power is supplied separately and excluded from battery power, system efficiency is

$$
\eta_\mathrm{system}=\frac{P_\mathrm{out}}{P_\mathrm{bat}+P_\mathrm{aux}}.
$$

For an integrated battery-powered system, measure complete upstream power once, including the auxiliary branches and their supply losses. Rearranging $\eta_\mathrm{system}\ge\eta_\mathrm{target}$ gives

$$
P_\mathrm{aux,max}=\frac{P_\mathrm{out}}{\eta_\mathrm{target}}-P_\mathrm{bat}.
$$

With $\eta_\mathrm{target}=0.85$, a positive budget is the maximum additional separately supplied power the measured point can accommodate. A negative budget is the input power reduction required even at zero auxiliary draw. At exactly 3 W, the permitted total system loss is $P_\mathrm{loss,max}=3/0.85-3\approx529.4\,\mathrm{mW}$. The 3.0 V point exceeds the efficiency budget before MCU and driver consumption. The 3.7 and 4.2 V points pass the preliminary battery-to-load check. Full system efficiency remains pending.

## Observed extrema for component screening

| Parameter | Worst observed value at selected rated points | Condition |
|---|---:|---|
| Required duty | Approximately 78% | 3.0 V |
| Minimum converter terminal voltage | 2.759993 V | 3.0 V |
| Peak inductor current | 1.249998 A | 3.0 V |
| RMS inductor current | 1.181588 A | 3.0 V |
| Output voltage ripple | 102.524757 mVpp | 3.0 V |
| Input voltage ripple | 8.893967 mVpp | 4.2 V |
| Relative inductor current ripple | 22.904174% | 4.2 V |
| Total battery-to-load loss | 544.933562 mW | 3.0 V |
| Minimum battery-to-load efficiency | 84.618281% | 3.0 V |

These extrema apply to the three selected nominal-component operating points with the same modeled source resistance. Use them as inputs to [component selection](prototype-v1.md#component-selection-preparation). Derive the inductor saturation rating and hardware current-limit threshold from bias, thermal, tolerance, transient and protection checks with justified margin. The observed 1.25 A peak is a steady-state reference. The observed terminal minimum also leaves the supported input limit and undervoltage threshold open.

## Verification status

All three points deliver approximately 3 W, meet the provisional 12 V ±1% evaluation band and pass the modeled ripple and CCM targets. Formal DC regulation tolerance is TBD. The [verification matrix](verification.md) records the minimum-battery efficiency failure and pending component, startup, overload, tolerance, control and hardware tests.
