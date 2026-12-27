# DC-DC Boost Converter

The project aims to supply 12 V at 250 mA from a 3.0–4.2 V cell using a non-synchronous boost stage and planned digital voltage feedback.

**Current status.** [EXP-09](experiment-09.md) meets the provisional voltage band at three selected duties. At 3.0 V, partial efficiency is 84.363% and the auxiliary budget is −26.40 mW.

## [Part I — Learning & Design Exploration](learning.md)

First-principles calculations predicted voltage gain and ripple. [EXP-01 through EXP-07](experiments/index.md) explored sensitivity to duty, component values, source resistance and load. Their approximate models helped identify what to measure and which parts to investigate. The [lessons learned](lessons.md) explain which findings transfer to a new model.

## [Part II — Product Engineering Design](requirements.md)

[Prototype V1](prototype-v1.md) retains the 2114-H-RC for procurement. Complete the [schematic](schematic.md) and [protection design](protection.md) before testing. The [verification matrix](verification.md) tracks open requirements.

Follow the [roadmap](roadmap.md) from component review to [bench testing](results.md).
