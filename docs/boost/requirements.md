# Design requirements

| Parameter | Value | Status |
| --- | --- | --- |
| Input voltage | 3.0 / 3.7 / 4.2 V, min / nominal / max | Design baseline |
| Output voltage | 12 V DC | Design baseline |
| Rated output power | 3 W | Design baseline |
| Rated output current and resistive load | 250 mA and 48 Ω | Derived from the baseline |
| Switching frequency | 100 kHz (10 µs period) | Design baseline |
| Efficiency at rated load | ≥85%, including auxiliary and MCU power | Target; validation pending |
| DC output regulation | ±2% at rated load across the input range | TBD; preliminary acceptance target |
| Output ripple | ≤120 mV peak-to-peak at rated load | TBD; preliminary acceptance target |
| Input ripple | ≤100 mV peak-to-peak at converter terminals | TBD; preliminary acceptance target |
| Inductor current ripple | ≤40% of average at rated load across the input range | TBD; preliminary sizing criterion |
| Topology | Non-synchronous boost with planned MCU voltage feedback | Design baseline |
| MCU, ADC reference, PWM resolution, and control update rate | TBD | Platform selection pending |
| Gate-driver auxiliary supply and protection thresholds | TBD | Prototype design decisions pending |
| Ambient range and transient response limits | TBD | Acceptance criteria pending |
| Final schematic, layout, and bill of materials | TBD | Candidate screening under way |

The 85% target is a first-pass sizing assumption for source current and the power-loss budget. Actual duty, efficiency, and thermal behavior depend on the component models and hardware.
