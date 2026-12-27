# Verification matrix

**Overall verification remains open.** [EXP-09](experiment-09.md) meets the provisional voltage band at three selected duties. At 3.0 V, partial efficiency is 84.363% and the auxiliary budget is −26.40 mW.

| Evidence category | Meaning |
| --- | --- |
| Exploratory Evidence | Learning investigations with preliminary models |
| Design Simulation Evidence | Selected-component predictions for [Prototype V1](prototype-v1.md) |
| Hardware Validation Evidence | Physical measurements tied to a hardware revision |

## Exploratory Evidence

[EXP-01–07](experiments/index.md#historical-evidence-through-exp-07) established the ripple screening method and highlighted source losses. EXP-07A reached 84.618281% battery-to-load efficiency against 85% before auxiliaries. These historical checks remain specific to their models.

## Design Simulation Evidence

### EXP-09 selected points

[EXP-09B–D](experiment-09.md#selected-operating-points) use 48 Ω at 27 °C. PASS applies only to these simulated points.

| Requirement | Result at selected operating points | Status |
|---|---|---|
| Provisional output voltage regulation ±1% | Maximum absolute error 0.721% | PASS |
| Input ripple ≤30 mV | Maximum 3.73 mV | PASS |
| Output ripple ≤120 mV | Maximum 96.13 mV | PASS |
| Inductor ripple ≤30% | Maximum 22.67% | PASS |
| CCM operation | Positive minimum current at all selected points | PASS |
| Inductor thermal current screening | Maximum RMS current 1.170 A | Preliminary pass |
| Full-system efficiency ≥85% | Partial efficiency fails at 3.0 V; actual auxiliary load unmeasured | OPEN / FAIL at 3.0 V |
| Startup current protection | Maximum 5.515 A at selected operating points; 6.890 A in sensitivity tests | UNVERIFIED |
| Core saturation | Nonlinear model unavailable | UNVERIFIED |
| Hardware measurements | Not performed | PENDING |

### EXP-08 baseline

Each row uses [EXP-08 selected points](experiment-08.md#selected-operating-points) unless a separate run is identified. See the [configuration](experiment-08-setup.md) for measurement windows.

| Requirement | Criterion | Experiment | Status | Remaining limitation |
| --- | --- | --- | --- | --- |
| Input and switching | 3.0–4.2 V battery, 100 kHz non-synchronous boost | EXP-08B–D | Modeled at three voltages | Terminal minimum and actual impedance TBD |
| DC output | 12 V ±1% provisional | [EXP-08A](experiment-08a.md), then B–D | A outside band at 71.5% duty. Selected B–D points within band | Formal tolerance and feedback regulation open |
| Rated output | 3 W, 250 mA into 48 Ω | EXP-08B–D | Near rated | Exact power varies with voltage |
| Input ripple | ≤30 mVpp | EXP-08B–D | Within limit, maximum 3.71647 mVpp | Installed source path unknown |
| Output ripple | ≤120 mVpp | EXP-08B–D | Within limit, maximum 96.8294 mVpp | ESR approximation |
| Inductor ripple | ≤30% of mean | EXP-08B–D | Within limit, maximum 23.211% rounded | Combined tolerances and bias open |
| CCM | Minimum inductor current above zero | EXP-08B–D | Positive at all three points | Rated load only |
| Efficiency screening | ≥85% battery to load and with modeled net gate power | [EXP-08 power accounting](experiment-08.md#power-accounting) | Both boundaries above target | Converter-only efficiency excludes source loss. Only 4.74 mW remains at 3.0 V after modeled drive |
| Device stress and model fidelity | Within approved ratings across tolerance and temperature | [EXP-08 startup](experiment-08.md#startup-and-overshoot) and [model review](bom.md) | Open | Check model provenance, parasitics, peak and RMS margins, thermal effects and combined corners |

## Hardware Validation Evidence

No physical results are recorded. The [bench plan](results.md) lists measurements for the [requirements](requirements.md).

| Requirement | Acceptance criterion | Supporting test | Status | Remaining limitation |
| --- | --- | --- | --- | --- |
| Rated performance | Meet voltage, power, ripple and CCM criteria above | Open-loop V1 bench tests | Pending | No assembled board measurements |
| Full-system efficiency | ≥85% including MCU, driver and supply losses | Total input and output power | Pending | Auxiliary consumption unknown |
| Source and protection | Respect terminal, current and voltage limits, thresholds TBD | Startup, shutdown, overload and recovery tests | Pending | Independent protection and sensing design open |
| Electrical and thermal ratings | Stay within approved margins | Stress and temperature measurements | Pending | Ambient limits, layout and BOM review open |
| Digital control | Stable feedback with defined regulation and transient limits | Closed-loop line and load steps and stability assessment | Pending | ADC reference, PWM resolution, update rate, firmware, gains and limits TBD |
