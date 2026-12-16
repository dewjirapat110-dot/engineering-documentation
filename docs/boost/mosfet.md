# MOSFET selection

These calculations and early candidates document exploratory sizing. See the [Prototype V1 BOM](bom.md) for current candidates and model assumptions.

The low-side N-channel MOSFET carries inductor current while on and blocks roughly the output voltage plus the diode's forward drop while off. The blocking rating also needs margin above the measured switch-node overshoot.

| Criterion | Selection check |
| --- | --- |
| Drain-source voltage | Measure peak $V_\mathrm{DS}$ during switching and transients; account for parasitic ringing. |
| On resistance | Use the maximum $R_\mathrm{DS(on)}$ at the actual gate-drive voltage and expected junction temperature. Threshold voltage describes the onset of conduction at a small test current. |
| Gate charge | Use $Q_g$ for driver power and $Q_{gd}$ to compare transition demands over the Miller plateau. |
| Thermal and fault stress | Check pulsed current, safe operating area, junction temperature, and the package's actual thermal path. |

$$
P_\mathrm{cond}\approx I_{Q,\mathrm{rms}}^2R_\mathrm{DS(on)},\qquad
P_\mathrm{sw}\approx\tfrac12 V_\mathrm{DS}I_\mathrm{sw}(t_r+t_f)f_s,\qquad
P_\mathrm{gate}\approx Q_g V_\mathrm{drive}f_s.
$$

The switching expression is a first-order overlap estimate. Output capacitance, diode commutation, and ringing can contribute additional loss.

The [Infineon IRLZ44N](https://www.infineon.com/part/IRLZ44N) is a 55 V TO-220 candidate. Evaluate it at the actual driver voltage and 100 kHz; final selection is TBD. The [Microchip TC4420](https://www.microchip.com/en-us/product/TC4420) is a candidate gate driver. Its 4.5 V minimum supply exceeds the single-cell range, so the design needs a separate driver rail that is available at startup.
