# LTspice simulation

[EXP-09](experiment-09.md) retains the EXP-08 MODPEX subcircuit and changes winding resistance. See the [reproduction setup](experiment-09-setup.md) for model dependencies and measurement directives.

The [experiment log](experiments/index.md) covers exploratory tests through EXP-07C. See the [EXP-07 setup](experiment-07-setup.md) for the rated-point baseline and integrated power measurements. The table below summarizes the earlier baseline. Each experiment records overrides to source, capacitance, ESR, duty and load. Reviewed LTspice project files, startup and transient checks, and system efficiency verification remain pending.

## Common configuration

| Parameter | Setting |
| --- | --- |
| Simulator and topology | LTspice, asynchronous DC-DC boost |
| Control | Open-loop PWM at 100 kHz |
| Source | Ideal DC source set to `{VIN}` for EXP-01 to EXP-05. EXP-06A through EXP-07C add a series source resistance to the upstream `{VBAT}` source. |
| Inductor | Initial 82 µH, revised candidate 150 µH, assumed DCR 70 mΩ |
| Input capacitor bank | 2 × 220 µF in parallel (440 µF nominal in the baseline) |
| Output capacitor bank | 2 × 100 µF in parallel (200 µF effective) |
| Capacitor ESR | 130 mΩ per capacitor, approximately 65 mΩ per bank |
| MOSFET | `IRLZ44N_APPROX` VDMOS |
| Diode | MBRS360 model; MBR360 was the original candidate |
| PWM and gate network | 5 V amplitude, 50 ns rise and fall, 10 Ω series resistor, 10 kΩ pull-down |
| Timing | 50 ms transient, maximum timestep 20 ns, measurements from 40 to 50 ms |

## Transient and measurements

The PWM source receives the commanded duty ratio `DUTY`, with `FS=100k`. Each experiment supplies its own sweep settings. The early output node is `out`, and the inductor reference is `L1`. EXP-06D and EXP-07 use `vout`.

```spice
.tran 0 50m 0 20n
PULSE(0 5 0 50n 50n {DUTY/FS} {1/FS})
```

```spice
.meas tran VOUT_AVG AVG V(out) FROM 40m TO 50m
.meas tran VOUT_PP PP V(out) FROM 40m TO 50m
.meas tran IL_AVG AVG I(L1) FROM 40m TO 50m
.meas tran IL_MAX MAX I(L1) FROM 40m TO 50m
.meas tran IL_MIN MIN I(L1) FROM 40m TO 50m
.meas tran IL_PP PP I(L1) FROM 40m TO 50m
.meas tran IL_RIPPLE_PCT PARAM 100*IL_PP/IL_AVG
```

## Derived quantities

For each settled measurement window, inductor current ripple is the difference between the maximum and minimum currents. Normalize it by the mean inductor current to compare operating points.

$$
\Delta I_L=I_{L,\max}-I_{L,\min},\qquad
r_L=\frac{\Delta I_L}{I_{L,\mathrm{avg}}}\times 100\%.
$$

For the ideal-source experiments, the power estimates use the DC input voltage, mean input current (approximated by mean inductor current), and mean output voltage at the resistive load. Squaring the mean output neglects ripple variance. The efficiency estimate excludes unmodeled gate-driver and controller consumption.

$$
P_\mathrm{in}\approx V_\mathrm{in}I_{L,\mathrm{avg}},\qquad
P_o\approx\frac{V_{o,\mathrm{avg}}^2}{R_\mathrm{load}},\qquad
\eta_\mathrm{est}\approx\frac{P_o}{P_\mathrm{in}}\times100\%.
$$

$$
e_v=\frac{V_{o,\mathrm{avg}}-V_{o,\mathrm{target}}}{V_{o,\mathrm{target}}}\times100\%.
$$

For EXP-06A, the [efficiency estimate](experiment-06a.md#preliminary-efficiency-analysis) uses mean upstream source power and reports battery-to-load efficiency separately from the converter-only estimate. The modeled source resistor dissipates part of the upstream power.

## Model limitations

- The MOSFET is approximate. The simulated MBRS360 is a substitute for the originally selected MBR360. Manufacturer model validation remains pending.
- The inductance sweep holds the assumed 70 mΩ DCR constant. Inductor saturation and core loss are not fully modeled.
- Capacitor impedance is used as an ESR approximation. The model omits capacitor ESL and PCB parasitic inductance.
- EXP-06A measures input ripple with assumed source resistances. EXP-07 checked rated-point ripple with 200 mΩ. Battery and wiring impedance characterization remains pending.
- Gate-driver and MCU power are not fully represented. The numerical results are simulations, and bench measurements remain pending.
- Input-range checks cover three discrete points at a static 48 Ω load. EXP-06D varies static load at 3.7 V. Load transients, startup and operation beyond the tested load range remain pending.

For future runs, keep measuring `PP V(vin)` at the converter terminals and use representative source and wiring impedance at rated output power. Check switch-node peak voltage and repeat with a smaller maximum timestep to assess numerical convergence. For direct efficiency verification, average instantaneous load power and total source power over the same settled window. When using a series source impedance, measure source power at the upstream source terminals and include the auxiliary supply inputs.
