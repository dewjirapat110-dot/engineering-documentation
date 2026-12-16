# Development roadmap

| Milestone | Status | Scope |
| --- | --- | --- |
| [Learning and design exploration](experiments/index.md) | Initial phase complete | Requirements, equations, LTspice methods and EXP-01 through EXP-07 |
| [Component-based steady-state verification](experiment-08.md) | Preliminary checks complete at the selected points | Candidate selection, MOSFET model integration and EXP-08B–D |
| [Detailed schematic](schematic.md) and [protection](protection.md) | **Next** | Review ratings and BOM, document the power stage, gate drive and supply, voltage and current sensing, independent overcurrent protection, overvoltage and undervoltage limits, startup and shutdown |
| [Open-loop hardware prototype](hardware.md) | Pending | Assemble V1 after design review and characterize it on a current-limited bench supply |
| [Control modeling and digital controller design](digital-control.md) | Implementation and verification pending | Model the plant, choose timing and gains, assess stability |
| [MCU firmware](firmware.md) | Preliminary architecture only | Implement PWM, ADC timing, feedback and fault handling |
| [Closed-loop hardware validation](results.md) | Pending | Measure line and load response, protection, temperature and complete system efficiency |

The [verification matrix](verification.md) tracks the outstanding evidence for each milestone.
