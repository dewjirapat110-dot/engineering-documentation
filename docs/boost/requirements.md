# Design requirements

[EXP-08](experiment-08.md) meets the provisional band at three selected points. The 85% full-system requirement remains open with 4.74 mW of modeled headroom at minimum battery voltage.

| Parameter | Value | Status |
| --- | --- | --- |
| Input voltage | 3.0 / 3.7 / 4.2 V, min / nominal / max | Design baseline. The battery range applies upstream of source resistance. Supported terminal minimum is TBD. |
| Output voltage | 12 V DC | Design baseline |
| Rated output power | 3 W | Design baseline |
| Rated output current and resistive load | 250 mA and 48 Ω | Derived from the baseline |
| Switching frequency | 100 kHz (10 µs period) | Design baseline |
| Efficiency at rated load | ≥85%, including auxiliary and MCU power | EXP-08 excludes actual auxiliary consumption. Full-system validation is pending. |
| DC output regulation | 12 V target at rated load across the input range | Formal tolerance TBD. EXP-08 evaluates against a provisional ±1% band. |
| Output ripple | ≤120 mV peak-to-peak at rated load | Design target |
| Input ripple | ≤30 mV peak-to-peak at converter terminals | Design target |
| Inductor current ripple | ≤30% of average at rated load across the input range | Design target |
| Operating mode at rated load | CCM | Design target |
| Topology | Non-synchronous boost with planned MCU voltage feedback | Design baseline |
| MCU, ADC reference, PWM resolution, and control update rate | NUCLEO-F446RE candidate, timing TBD | Platform selection pending |
| Gate-driver auxiliary supply and protection thresholds | Regulated 5 V bench rail proposed. Integrated supply and thresholds TBD | Verification pending |
| Ambient range and transient response limits | TBD | Acceptance criteria pending |
| Final schematic, layout, and bill of materials | TBD | Candidate screening under way |

The 85% target is a first-pass sizing assumption for source current and the power-loss budget. Actual duty, efficiency, and thermal behavior depend on the component models and hardware.

See the [roadmap](roadmap.md) for next steps and the [BOM](bom.md) for component assumptions.

## Historical context

[EXP-05](experiment-05.md) met the modeled current ripple, output ripple and CCM criteria across the ±10% inductance sweep at fixed DCR. [EXP-06A](experiment-06a.md) met the ripple criteria at its attained output power of 2.588–2.947 W. With 3.0 V upstream, the converter terminal voltage averaged 2.800–2.947 V. The supported minimum converter terminal voltage and the undervoltage protection threshold still need to be defined.

[EXP-07](experiment-07.md) delivered approximately 3 W into 48 Ω at each modeled battery voltage. The selected cases met the modeled input, output and inductor ripple limits and remained in CCM. EXP-07B and EXP-07C passed a preliminary battery-to-load efficiency check with auxiliary loads excluded.

See the [preliminary design](prototype-v1.md) for implementation decisions. The [verification matrix](verification.md) records the measured operating points and open checks.
