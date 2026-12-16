# Protection design

**Pending.** [EXP-08 startup observations](experiment-08.md#startup-and-overshoot) include a simulated inductor peak of about 5.65 A. Normal simulator initialization leaves cold starts, battery connection and restart unverified. The peak is a review input. Trip settings remain TBD.

| Condition | Design decision | Evidence needed |
| --- | --- | --- |
| Overcurrent and overload | Specify independent hardware current limiting and shutdown | Compare peak and RMS stress with reviewed ratings and check the diode path with PWM disabled |
| Undervoltage | Define minimum converter terminal voltage and recovery threshold | Measure cell and wiring drop under load |
| Overvoltage | Define output limit and fault response | Check overshoot during startup and load changes |
| Startup and shutdown | Define drive sequencing, soft-start and restart behavior | Record current, output and switch-node waveforms across operating conditions |

Track [hardware tests](results.md) separately from the [simulation evidence](verification.md).
