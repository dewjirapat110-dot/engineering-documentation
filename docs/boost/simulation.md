# LTspice simulation

Four open-loop power-stage experiments are documented in the [experiment log](experiments/index.md). The simulations use a 48 Ω resistive load and a 12 V target. The reviewed LTspice project files, transients and detailed loss measurements remain pending.

## Common configuration

| Parameter | Setting |
| --- | --- |
| Simulator and topology | LTspice, asynchronous DC-DC boost |
| Control | Open-loop PWM at 100 kHz |
| Source | Ideal DC source set to `{VIN}` |
| Inductor | Initial 82 µH, revised candidate 150 µH, assumed DCR 70 mΩ |
| Input capacitor bank | 2 × 220 µF in parallel (440 µF effective) |
| Output capacitor bank | 2 × 100 µF in parallel (200 µF effective) |
| Capacitor ESR | 130 mΩ per capacitor, approximately 65 mΩ per bank |
| MOSFET | `IRLZ44N_APPROX` VDMOS |
| Diode | MBRS360 model; MBR360 was the original candidate |
| PWM and gate network | 5 V amplitude, 50 ns rise and fall, 10 Ω series resistor, 10 kΩ pull-down |
| Timing | 50 ms transient, maximum timestep 20 ns, measurements from 40 to 50 ms |

## Transient and measurements

The PWM source receives the commanded duty ratio `DUTY`, with `FS=100k`. Each experiment supplies its own sweep settings. The output node is `out`, and the inductor reference is `L1`.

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

The power estimates use the DC input voltage, mean input current (approximated by mean inductor current), and mean output voltage at the resistive load. Squaring the mean output neglects ripple variance. The efficiency estimate excludes unmodeled gate-driver and controller consumption.

$$
P_\mathrm{in}\approx V_\mathrm{in}I_{L,\mathrm{avg}},\qquad
P_o\approx\frac{V_{o,\mathrm{avg}}^2}{R_\mathrm{load}},\qquad
\eta_\mathrm{est}\approx\frac{P_o}{P_\mathrm{in}}\times100\%.
$$

$$
e_v=\frac{V_{o,\mathrm{avg}}-V_{o,\mathrm{target}}}{V_{o,\mathrm{target}}}\times100\%.
$$

## Model limitations

- The MOSFET is approximate. The simulated MBRS360 is a substitute for the originally selected MBR360. Manufacturer model validation remains pending.
- The inductance sweep holds the assumed 70 mΩ DCR constant. Inductor saturation and core loss are not fully modeled.
- Capacitor impedance is used as an ESR approximation. The model omits capacitor ESL and PCB parasitic inductance.
- The ideal source omits source and wiring impedance. Realistic input voltage ripple remains unverified.
- Gate-driver and MCU power are not fully represented. The numerical results are simulations, and bench measurements remain pending.
- The input check covers three discrete points at a static 48 Ω load. Load transients, startup behavior and light-load operation remain pending.

For future runs, use a realistic source and measure `PP V(vin)` at the converter terminals. Check switch-node peak voltage and repeat with a smaller maximum timestep to assess numerical convergence. For direct efficiency verification, average instantaneous load power and total source power over the same settled window. When using a series source impedance, measure source power at the upstream source terminals and include the auxiliary supply inputs.
