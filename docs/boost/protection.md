# Protection design

**Pending.** [EXP-09 startup](experiment-09.md#inductance-margin-and-startup) reached 5.515 A at selected duties and 6.890 A during sensitivity testing. Design soft-start and independent hardware overcurrent protection before testing. Cold start, connection, restart and trip settings remain open.

| Condition | Design decision | Evidence needed |
| --- | --- | --- |
| Overcurrent and overload | Specify independent hardware current limiting and shutdown | Compare peak and RMS stress with reviewed ratings and check the diode path with PWM disabled |
| Undervoltage | Define minimum converter terminal voltage and recovery threshold | Measure cell and wiring drop under load |
| Overvoltage | Define output limit and fault response | Check overshoot during startup and load changes |
| Startup and shutdown | Define drive sequencing, soft-start and restart behavior | Record current, output and switch-node waveforms across operating conditions |

Track [hardware tests](results.md) separately from the [simulation evidence](verification.md).
