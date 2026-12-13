# DC-DC Boost Converter

**Preliminary Power Stage Steady-State Verification Complete — Detailed Schematic and Protection Design Next**

The project studies a non-synchronous boost converter for a single-cell input. The design goal is to deliver 12 V at 250 mA and eventually regulate it with an MCU. The first prototype prioritizes through-hole candidates and a bench-supply bring-up.

The converter combines a low-side N-channel MOSFET, an inductor, a Schottky rectifier, and input and output capacitors. An external gate driver interfaces with MCU PWM. A voltage divider feeds output voltage to the MCU ADC for closed-loop control.

| Workstream | Status | Start here |
| --- | --- | --- |
| Requirements and analysis | Preliminary design baseline and hand calculations | [Design requirements](requirements.md) |
| Component screening | Preliminary candidates selected. Rating review pending | [Component selection preparation](prototype-v1.md#component-selection-preparation) |
| Circuit simulation | Selected parts evaluated in EXP-08. Efficiency at 3.0 V and 200 mΩ remains open | [Simulation experiments](experiments/index.md) |
| Firmware and control | Architecture and algorithms proposed; target and gains TBD | [MCU firmware](firmware.md) |
| Prototype design | Preliminary rated operating points demonstrated in simulation | [Prototype V1 design](prototype-v1.md) |
| Prototype validation | Assembly and bench experiments pending | [Experimental results](results.md) |

See the [project roadmap](experiments/index.md#roadmap) for pre-hardware verification and prototype milestones.

The baseline follows the 12 V, 3 W project design notes. Values marked **TBD** require a decision. Tests marked **Pending** require execution and a recorded result.
