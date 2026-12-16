# DC-DC Boost Converter

The project aims to supply 12 V at 250 mA from a 3.0–4.2 V cell using a non-synchronous boost stage and planned digital voltage feedback.

**Current status.** [EXP-08](experiment-08.md) completed preliminary steady-state checks at three selected open-loop points. [Detailed schematic](schematic.md) and [protection design](protection.md) come next. Hardware tests, closed-loop stability and full-system efficiency remain open.

## [Part I — Learning & Design Exploration](learning.md)

First-principles calculations predicted voltage gain and ripple. [EXP-01 through EXP-07](experiments/index.md) explored sensitivity to duty, component values, source resistance and load. Their approximate models helped identify what to measure and which parts to investigate. The [lessons learned](lessons.md) explain which findings transfer to a new model.

## [Part II — Product Engineering Design](requirements.md)

[Prototype V1](prototype-v1.md) pairs commercial candidates with an updated simulation configuration. The [verification matrix](verification.md) starts with EXP-08 and tracks the evidence still needed. At minimum battery voltage, only 4.74 mW remains for additional losses under the modeled 85% efficiency target.

Follow the [roadmap](roadmap.md) from component review to [bench testing](results.md).
