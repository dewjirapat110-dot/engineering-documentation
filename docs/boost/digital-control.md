# Digital feedback control

**Proposed design.** Plant modeling, implementation and stability verification remain pending.

The [EXP-08](experiment-08.md) commands are steady-state references only. Verify a ramped startup and fault recovery separately.

[EXP-06D](experiment-06d.md) shows output voltage droop as load increases at fixed duty. [EXP-07](experiment-07.md) demonstrates near-rated output with duty adjusted at each tested battery voltage. Prototype V1.1 will implement PWM and ADC-based feedback on the candidate STM32 NUCLEO platform. NUCLEO-F446RE is the preliminary candidate. See [gate-drive architecture](hardware.md#gate-drive-architecture) for the power-stage interface.

The voltage loop compares the ADC-derived output voltage with a ramped reference and updates PWM duty. A 39 kΩ top resistor and 10 kΩ bottom resistor would produce about 2.45 V at the ADC for a 12 V output. The divider is a candidate for a 3.3 V ADC. Check input range during overshoot, acquisition time, tolerance, and filtering against the chosen MCU.

## Discrete PI starting point

One candidate implementation integrates the voltage error with a fixed update period $T_c$:

$$

e[k] = V_\mathrm{ref}[k]-V_\mathrm{out}[k],\qquad
u[k] = d_\mathrm{ff}[k]+K_pe[k]+x[k],\qquad
d[k]=\operatorname{clamp}(u[k],D_\min,D_\max).

$$

Update the integrator by $K_iT_c e[k]$ when the command is within its limits or when the error drives it back from saturation. Hold it otherwise to reduce windup. Optional input-voltage feedforward can start from $d_\mathrm{ff}=1-V_\mathrm{in}/V_\mathrm{ref}$ when the reference is valid, with startup and duty bounds applied.

## Bandwidth constraint

A positive duty step initially shortens the interval during which the diode supplies the output. The inductor current takes time to rise, so the output can move down first and then rise. This inverse response appears as a right-half-plane zero in the averaged ideal CCM model:

$$
f_\mathrm{RHPZ}\approx\frac{R_\mathrm{load}(1-D)^2}{2\pi L}.
$$

Evaluate the lowest predicted zero frequency over input and load, choose a crossover well below it, and account for ADC filtering, sample-to-update delay, PWM quantization, and the LC dynamics. Verify phase and gain margin against a small-signal model and confirm operation with input and load steps. Light-load DCM needs separate assessment.

Control constraints, sample rate, PI gains, crossover, phase margin, and recovery policy are TBD. Closed-loop validation is pending.
