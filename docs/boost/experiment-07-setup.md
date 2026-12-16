# EXP-07 LTspice configuration

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

[EXP-07](experiment-07.md) uses a fixed-duty, non-synchronous boost model at each battery voltage. The settings below are the documented experimental baseline. The recovered EXP-07C generated netlist confirms the topology, passive values, PWM settings and measurement directives for that run. Separate run files for EXP-07A and EXP-07B were unavailable. Component specifications and models remain subject to manufacturer verification.

| Parameter | Value |
|---|---:|
| Topology | Non-synchronous boost converter |
| Battery voltage | 3.0, 3.7, and 4.2 V |
| Source resistance | 200 mΩ |
| Target output voltage | 12 V |
| Rated output power | 3 W |
| Rated output current | 250 mA |
| Load resistance | 48 Ω |
| Inductance | 150 µH |
| Inductor DCR | 70 mΩ |
| Input capacitor bank | 2 × 47 µF |
| Input capacitor ESR | 130 mΩ per capacitor |
| Output capacitor bank | 2 × 100 µF |
| Output capacitor ESR | 130 mΩ per capacitor |
| Switching frequency | 100 kHz |
| PWM amplitude | 5 V |
| PWM rise time | 50 ns |
| PWM fall time | 50 ns |
| Simulation duration | 50 ms |
| Measurement window | 40–50 ms |
| Maximum timestep | 20 ns |
| MOSFET | IRLZ44N approximate VDMOS model |

The 200 mΩ resistor represents the highest resistance investigated in [EXP-06A](experiment-06a.md). It is an assumed source condition. Real battery and interconnect impedance remains to be characterized. EXP-07C used the LTspice MBRS360 diode model and a 10 Ω gate series resistor with a 10 kΩ pull-down. Its log records 27 °C, the normal solver and trapezoidal integration.

## Schematic bindings

| Component | Value | Series resistance |
|---|---|---|
| Battery V1 | `{VBAT}` | — |
| Source resistor | `{RS}` | — |
| L1 | `{LVAL}` | `{DCR}` |
| Cin1, Cin2 | `{CIN}` | `{ESR_CIN}` |
| Cout1, Cout2 | `{COUT}` | `{ESR_COUT}` |
| Load resistor | `{RLOAD}` | — |
| MOSFET | IRLZ44N_APPROX | — |

Place V1 from `vbat` to ground, the source resistor between `vbat` and `vin`, and both input capacitor branches at `vin`. Orient L1 from `vin` to the switch node for positive input-direction inductor current. Place the load and both output capacitors at `vout`. Use one ESR representation per capacitor branch and one DCR representation for L1. The recovered EXP-07C netlist used literal series resistance values equivalent to the parameter bindings above.

Configure the PWM voltage source with

~~~spice
PULSE(0 5 0 50n 50n {DUTY/FS} {1/FS})
~~~

## Common parameters and measurements

Use the battery and sweep settings on the individual experiment page. Replace the baseline `VBAT` setting and apply the corresponding `.step` directive to `DUTY`. These directives require a schematic and diode model.

~~~spice
; Fixed parameters
.param VBAT=3.0
.param RS=200m

.param LVAL=150u
.param DCR=70m

.param CIN=47u
.param ESR_CIN=130m

.param COUT=100u
.param ESR_COUT=130m

.param RLOAD=48
.param FS=100k
.param DUTY=0.78

; MOSFET model
.model IRLZ44N_APPROX VDMOS(
+ Vto=1.5 Kp=20
+ Rd=15m Rs=5m Rg=2
+ Cgs=1500p Cgdmax=1000p
+ Cgdmin=100p Cjo=400p
+ Is=1n Bv=55 Ibv=250u
+ )

; Transient analysis
.tran 0 50m 0 20n

; Input voltage
.meas tran VIN_AVG AVG V(vin) FROM 40m TO 50m
.meas tran VIN_MIN MIN V(vin) FROM 40m TO 50m
.meas tran VIN_PP PP V(vin) FROM 40m TO 50m
.meas tran VIN_RIPPLE_PCT PARAM 100*VIN_PP/VIN_AVG

; Output voltage
.meas tran VOUT_AVG AVG V(vout) FROM 40m TO 50m
.meas tran VOUT_PP PP V(vout) FROM 40m TO 50m
.meas tran VOUT_RIPPLE_PCT PARAM 100*VOUT_PP/VOUT_AVG
.meas tran VOUT_ERROR_PCT PARAM 100*(VOUT_AVG-12)/12

; Inductor current
.meas tran IL_AVG AVG I(L1) FROM 40m TO 50m
.meas tran IL_MAX MAX I(L1) FROM 40m TO 50m
.meas tran IL_MIN MIN I(L1) FROM 40m TO 50m
.meas tran IL_PP PP I(L1) FROM 40m TO 50m
.meas tran IL_RMS RMS I(L1) FROM 40m TO 50m
.meas tran IL_RIPPLE_PCT PARAM 100*IL_PP/IL_AVG

; Output current
.meas tran IOUT_AVG AVG (V(vout)/{RLOAD}) FROM 40m TO 50m

; Power analysis
.meas tran PIN AVG (-V(vbat)*I(V1)) FROM 40m TO 50m
.meas tran POUT AVG (V(vout)*V(vout)/{RLOAD}) FROM 40m TO 50m
.meas tran EFFICIENCY PARAM 100*POUT/PIN
.meas tran PLOSS PARAM PIN-POUT

; Auxiliary power budget
.meas tran PAUX_BUDGET PARAM POUT/0.85-PIN
~~~

LTspice defines `I(V1)` as current entering V1's positive terminal. When V1 delivers power, the current flowing toward the converter is `-I(V1)`. These power boundaries assume V1 supplies the series resistor without a parallel upstream load branch. The converter input boundary includes the input capacitor bank. The independent PWM source and unmodeled MCU and driver supplies are outside the measured battery power boundary.

## Additional measurements for EXP-07B and EXP-07C

~~~spice
; Source resistance power loss
.meas tran PSOURCE_LOSS AVG (I(V1)*I(V1)*{RS}) FROM 40m TO 50m

; Converter terminal input power
.meas tran PCONV_IN AVG (-V(vin)*I(V1)) FROM 40m TO 50m

; Converter internal loss
.meas tran PCONV_LOSS PARAM PCONV_IN-POUT

; Converter-only efficiency
.meas tran EFF_CONV PARAM 100*POUT/PCONV_IN

; Power balance error
.meas tran POWER_BALANCE PARAM PIN-PSOURCE_LOSS-PCONV_IN
~~~

The balance residual compares integrated power on both sides of the modeled source resistor. An approximately zero residual checks measurement consistency within this model. Physical accuracy depends on the circuit and component models.
