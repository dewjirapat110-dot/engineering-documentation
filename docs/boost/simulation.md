# LTspice simulation

**Status: Pending.** The following is the verification plan for the documented 12 V design. Model selection and the reviewed LTspice project file are TBD.

1. Start with a fixed-duty open-loop model, the 48 Ω rated load, and a 10 µs PWM period. Use the ideal duty values from [the derivation](derivations.md) as initial sweep points.
2. Introduce separate component losses and a realistic gate drive. Include inductor DCR, capacitor ESR, a manufacturer MOSFET and diode model where available, and source resistance. Record model revisions and source assumptions.
3. Sweep input at 3.0, 3.7, and 4.2 V, duty around each operating point, and load from light load to rated. Check whether inductor current reaches zero.
4. Run startup and load-step cases separately. Determine the measurement window from waveforms and repeat with a smaller maximum time step to check convergence.
5. Save the circuit, model references, run settings, plots, and numerical measurements together.

Example LTspice directives for nodes named `vin`, `out`, and `sw`, inductor `L1`, and source `V1` from `vin` to ground. The example window spans 200 cycles at 100 kHz. Move it to a settled region for each run.

```spice
.step param VIN list 3.0 3.7 4.2
.tran 0 20m 0 50n
.meas tran VOUT_AVG AVG V(out) FROM 18m TO 20m
.meas tran VOUT_PP PP V(out) FROM 18m TO 20m
.meas tran VIN_PP PP V(vin) FROM 18m TO 20m
.meas tran IL_PEAK MAX I(L1) FROM 18m TO 20m
.meas tran IL_MIN MIN I(L1) FROM 18m TO 20m
.meas tran SWITCH_PEAK MAX V(sw) FROM 18m TO 20m
.meas tran PIN_MAIN AVG (-V(vin)*I(V1)) FROM 18m TO 20m
```

Set the source DC value to `{VIN}`. For a model with source series resistance, measure input power using the voltage at the source positive terminal. For efficiency, average instantaneous load power over the same window and include any represented auxiliary rails in total input power.

| Result set | Status |
| --- | --- |
| Steady-state duty, output voltage and ripple | Pending |
| Inductor current, switch-node peak and power loss | Pending |
| Startup, load step, and light-load behavior | Pending |
