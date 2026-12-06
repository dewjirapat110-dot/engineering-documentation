# Operating principles

The source feeds the inductor before the switch node. The MOSFET connects that node to ground, and the diode connects it to the output. The inductor resists a sudden current change, so opening the MOSFET raises the switch-node voltage until the diode conducts.

| Interval | Current path | Energy transfer |
| --- | --- | --- |
| MOSFET on, duration $DT_s$ | Input → inductor → MOSFET → ground | Inductor current rises. The reverse-biased diode isolates the output and the output capacitor supplies the load. |
| MOSFET off, duration $(1-D)T_s$ | Input → inductor → diode → output | Inductor current falls as the source and inductor deliver energy to the load and replenish the output capacitor. |

In continuous conduction mode (CCM), inductor current stays positive through the cycle. At lighter load it can reach zero before the next on interval. This third interval is discontinuous conduction mode (DCM), where the conversion ratio also depends on load, inductance, and switching frequency.

With PWM disabled, the source can still feed the output through the inductor and diode. Output isolation requires an additional disconnect element if the application needs that behavior.

[Derive the duty ratio and current stresses →](derivations.md)
