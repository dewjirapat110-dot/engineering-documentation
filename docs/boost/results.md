# Experimental results

[EXP-08](experiment-08.md) reports simulation results only. Bench measurements remain pending.

All bench measurements for the documented revision are **Pending**. The criteria below are design targets or proposed checks. See the [simulation experiment log](experiments/index.md) for LTspice results.

| Test | Conditions and data to record | Status |
| --- | --- | --- |
| DC regulation | 3.0, 3.7, and 4.2 V at 48 Ω. Record output mean and duty. Target: 12 V. Formal tolerance TBD. | Pending |
| Input and output ripple | Record peak-to-peak voltages at the converter terminals and across the output capacitor. Record probe setup and bandwidth. Limits: 30 and 120 mV peak-to-peak, respectively. | Pending |
| Efficiency | Measure average output power and total input power, including controller and auxiliary rails. Design target: ≥85% at rated load. | Pending |
| Electrical stress | Record inductor peak current, maximum drain-source voltage, and gate extrema. Compare with approved ratings and margins. | Pending |
| Thermal behavior | Record component temperatures and ambient after steady operation at rated load. Limits TBD. | Pending |
| Startup and transients | Record overshoot, undershoot, settling time, and response to input and load steps. Limits TBD. | Pending |
| Protection | Record overcurrent, undervoltage and overvoltage trip behavior and post-fault recovery. Thresholds TBD. | Pending |

For each run, record the board and firmware revisions, instrument settings, input and load conditions, and links to raw data and scope captures. Calculate efficiency from measured power after the operating point settles.
