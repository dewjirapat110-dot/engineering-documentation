# MCU firmware

**Preliminary architecture.** Implementation and bench verification are pending.

The [Prototype V1](prototype-v1.md) candidate is NUCLEO-F446RE. Measure board input power separately to evaluate the 4.74 mW remaining at 3.0 V.

The firmware generates timer-based PWM and reads the output through the ADC. ADC triggering should occur at a repeatable phase of the PWM cycle, away from switching edges. The PWM compare value should latch at the timer update boundary to avoid altering a pulse mid-cycle.

| Interface | Design plan |
| --- | --- |
| PWM timer | 100 kHz design baseline. Timer clock, timer mode, compare limits, and pin mapping are TBD. |
| ADC feedback | Timer-triggered samples from the output divider. ADC reference, acquisition time, scaling and trigger offset are TBD. |
| Output enable | Gate held inactive through reset; enable only after checks and a valid driver rail. |
| Fault input | Independent hardware overcurrent path for immediate PWM blocking. Firmware records the fault and holds the controller disabled. |
| Telemetry | Log input and output readings, duty command and fault reason outside the fast loop. Transport is TBD. |

Start with fixed-duty commissioning, then add soft start and regulation. The platform-neutral C-style sketch defines the intended control flow. MCU drivers and board-level behavior are pending.

```c
void control_tick(void)
{
    if (hardware_fault_latched() || !feedback_sample_is_valid()) {
        pwm_disable();
        controller_reset();
        enter_fault_state();
        return;
    }

    if (state == STATE_SOFT_START || state == STATE_REGULATING) {
        float vout = feedback_sample_volts();
        float target = advance_reference_ramp();
        float duty = voltage_loop_update(target, vout);
        pwm_write_shadow(clamp_duty(duty));
    }
}
```

Record the timer configuration, register or HAL mapping, measured PWM timing, interrupt execution time, and ADC calibration for the selected target. Firmware hardware testing is pending.
