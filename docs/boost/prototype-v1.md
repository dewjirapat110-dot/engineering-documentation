# Preliminary Prototype V1 design

**Review status:** Prototype V1 has passed preliminary design review only. Fabrication and battery-powered operation are pending approval.

## Established requirements

The [design requirements](requirements.md) define the 3.0–4.2 V battery range (3.7 V nominal) and 12 V, 3 W rated operating point (250 mA into 48 Ω) at 100 kHz. They also define the efficiency, ripple and CCM targets. The [verification matrix](experiments/index.md#requirement-verification) tracks simulation evidence and outstanding checks.

## Preliminary design decisions

| Parameter | Baseline |
| --- | --- |
| Topology | Non-synchronous boost converter |
| Inductance | 150 µH |
| Input capacitors | 2 × 47 µF, provisional ESR screening at ≤130 mΩ per capacitor |
| Output capacitors | 2 × 100 µF / 25 V |
| Control | Digital voltage feedback using MCU PWM and ADC sensing |
| Initial driver supply | Independent regulated 5 V bench rail, subject to datasheet and gate-drive verification |

## Simulation assumptions

The inductor model uses 70 mΩ DCR. Open-loop simulations use fixed PWM and approximate semiconductor models. Each [experiment](experiments/index.md) records its own source impedance, capacitor values and ESR.

## Component candidates

| Function | Candidate |
| --- | --- |
| MOSFET | IRLZ44N |
| Diode | MBR360 |
| Low-side gate driver | TC4420 |
| MCU platform | STM32 NUCLEO, exact model TBD |

Final selections, schematic, layout and BOM are TBD. See [hardware implementation](hardware.md) for the gate-drive architecture and [the roadmap](experiments/index.md#roadmap) for the checks required before bench bring-up.
