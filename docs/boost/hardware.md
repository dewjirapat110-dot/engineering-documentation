# Hardware implementation

**Status: Pending.** The final schematic, layout, and prototype assembly are TBD.

| Block | Implementation plan | Open item |
| --- | --- | --- |
| Power stage | Through-hole candidates, short local switching loops, dedicated input and output returns | Final parts and PCB or soldered prototype layout |
| Driver | Candidate TC4420 with a regulated auxiliary supply, local bypass, gate resistor, and gate pulldown | Startup sequencing and logic threshold verification |
| Sensing | Divider and filter at the ADC, with a return routed away from switching current | Divider tolerance, filter, ADC input protection and current-sense circuit |
| Protection | Hardware overcurrent trip, output overvoltage handling and input undervoltage cutoff | Thresholds and shutdown or disconnect behavior |

## Bring-up sequence

1. Check continuity, component polarity, ground connections, and the disabled gate state before applying power. Use a current-limited bench supply for initial bring-up.
2. Verify driver supply and PWM waveforms, then start open-loop at low duty with a known load. Monitor gate voltage, switch-node overshoot, and source current as duty is increased.
3. Verify protection and ADC scaling before enabling closed-loop operation. Confirm the output behavior when PWM is disabled, since the diode path allows input-to-output conduction.
4. Introduce the soft-start ramp and closed-loop control after the open-loop measurements are recorded. Cell protection and the startup-ready auxiliary rail are prerequisites for battery operation.

Keep the diode–output capacitor–MOSFET commutation loop compact. Place driver bypass near the supply pins. Probe switching and ripple voltages with a short ground return and record the probe points and bandwidth. Record all hardware revisions alongside the measurements.
