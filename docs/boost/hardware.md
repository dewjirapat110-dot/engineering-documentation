# Hardware implementation

[EXP-09](experiment-09.md#inductance-margin-and-startup) sets the preliminary stress references. Next, design independent current limiting, undervoltage and overvoltage protection, sensing, the TC4420CPA supply and controlled startup and shutdown.

See the [Prototype V1 preliminary review status](prototype-v1.md). The final schematic, layout and assembly are TBD.

| Block | Implementation plan | Open item |
| --- | --- | --- |
| Power stage | Through-hole candidates, short local switching loops, dedicated input and output returns | Final parts and PCB or soldered prototype layout |
| Driver | Dedicated low-side gate driver | Logic thresholds, sequencing and switching behavior |
| Sensing | Divider and filter at the ADC, with a return routed away from switching current | Divider tolerance, filter, ADC input protection and current-sense circuit |
| Protection | Hardware overcurrent trip, output overvoltage handling and input undervoltage cutoff | Thresholds and shutdown or disconnect behavior |

## Gate-drive architecture

The STM32 NUCLEO generates PWM and closes the voltage loop from ADC samples. The dedicated low-side driver supplies transient current to charge and discharge the MOSFET gate. Keep the dedicated driver for the 100 kHz baseline. Direct STM32 GPIO drive of the IRLZ44N requires further verification.

The TC4420 remains a candidate. Its minimum supply exceeds the 3.0–4.2 V battery range. Use an independent regulated 5 V driver rail for bench development, subject to datasheet review and gate-drive verification. A battery-powered auxiliary rail is a later integration requirement.

Initial gate-network values are 10 Ω series resistance, a 10 kΩ gate pulldown, and 100 nF plus 1 µF local supply bypass. Confirm these values through datasheet review, decoupling design and switching waveform verification.

## Bring-up sequence

1. Check continuity, component polarity, ground connections, and the disabled gate state before applying power. Use a current-limited bench supply for initial bring-up.
2. Verify basic protection, driver supply and PWM waveforms, then start open-loop at low duty with a known load. Monitor gate voltage, switch-node overshoot, and source current as duty is increased.
3. Verify protection and ADC scaling before enabling closed-loop operation. Confirm the output behavior when PWM is disabled, since the diode path allows input-to-output conduction.
4. Introduce the soft-start ramp and closed-loop control after the open-loop measurements are recorded. Connect a lithium-ion battery only after verifying startup behavior, protection and the auxiliary rail.

Keep the diode–output capacitor–MOSFET commutation loop compact. Place driver bypass near the supply pins. Probe switching and ripple voltages with a short ground return and record the probe points and bandwidth. Record all hardware revisions alongside the measurements.
