# Development roadmap

| Milestone | Status | Scope |
| --- | --- | --- |
| [Learning and design exploration](experiments/index.md) | Initial phase complete | Requirements, equations, LTspice methods and EXP-01 through EXP-07 |
| [Component-based steady-state verification](experiment-08.md) | Preliminary checks complete at the selected points | Candidate selection, MOSFET model integration and EXP-08B–D |
| [EXP-09](experiment-09.md) | Complete for this iteration | Mathematical design, initial selection, cost optimization and selected steady-state simulations |
| Component procurement | **Next** | Confirm variants and order preliminary parts |
| [Detailed schematic](schematic.md) and [protection](protection.md) | Planned | Review ratings and BOM, document the power stage, gate drive and supply, voltage and current sensing, independent overcurrent protection, overvoltage and undervoltage limits, soft-start and shutdown |
| [Open-loop hardware prototype](hardware.md) | Pending | Review PCB layout or prototype construction, then perform controlled bring-up on a current-limited supply. Measure gain, ripple, efficiency and temperature and compare with simulation before digital feedback development |
| [Control modeling and digital controller design](digital-control.md) | Implementation and verification pending | Model the plant, choose timing and gains, assess stability |
| [MCU firmware](firmware.md) | Preliminary architecture only | Implement PWM, ADC timing, feedback and fault handling |
| [Closed-loop hardware validation](results.md) | Pending | Measure line and load response, protection, temperature and complete system efficiency |

The [verification matrix](verification.md) tracks the outstanding evidence for each milestone.
