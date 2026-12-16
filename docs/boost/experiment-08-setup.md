# EXP-08 LTspice configuration

!!! info "Component-Based Design Verification"
    EXP-08 uses the selected-component configuration to guide preliminary prototype decisions. Open-loop simulations cannot establish hardware performance or final approval.

**Simulation date:** December 13, 2026

Reconstruct the four open-loop cases for [EXP-08](experiment-08.md). The working hypothesis is that retuning duty can recover near-rated output with updated losses. The available records are measurement tables and netlist text. Original run files (.asc, .raw and .log) were unavailable for independent replay. No simulation was rerun for this report.

## Model integration

Replace the EXP-07 IRLZ44N_APPROX VDMOS element with the author-supplied MODPEX SPICE3 NMOS equivalent circuit by Symmetry Design Systems (April 24, 1996). Obtain a licensed copy separately and keep irlz44n.lib beside the local netlist. The original download source and manufacturer provenance are unconfirmed. Redistribution permission is unresolved.

Check `.SUBCKT irlz44n 1 2 3` for drain, gate and source in that order. Use prefix X to call a subcircuit. The generated instance `X§M1 sw gate 0 irlz44n` appears as XM1 below. The source, drain and gate resistance parameters are 14.066 mΩ, 1.79971 mΩ and 2.4114 Ω respectively. Threshold (2.08819 V) and body diode breakdown (55 V) are model parameters only.

Load MBRS360 from the local LTspice diode library as a proxy for Diotec MBR360. An ideal PWM source with series resistance approximates the TC4420 output. The 130 mΩ per output capacitor approximates catalog impedance as a resistance. Actual ESR and frequency dependence remain unverified.

## Source approximation

$$
R_s=R_{cell}+R_{path}=20\,\mathrm{m}\Omega+180\,\mathrm{m}\Omega=200\,\mathrm{m}\Omega,
\qquad v_{in}(t)=V_{bat}-i_s(t)R_s
$$

The cell term approximates the [candidate data](prototype-v1.md#component-candidates). The assumed path preserves EXP-07 total resistance. Holder, wiring, protection and connector resistances have yet to be measured. For illustration at 1.2 A,

$$
Q=2.8\times3600=10080\,\mathrm C,\qquad
\Delta SOC=\frac{1.2\times0.05}{10080}\times100\%\approx0.000595\%.
$$

Charge depletion is negligible over 50 ms. The model omits SOC-dependent open-circuit voltage, polarization, temperature-dependent impedance and electrochemical dynamics.

## Reproduction

LTspice 24.1.9 for Windows used the following baseline.

| Parameter | Value |
| --- | ---: |
| Inductance | 150 µH |
| Inductor series resistance | 40 mΩ |
| Input capacitor bank | 2 × 47 µF |
| Input capacitor ESR | 42 mΩ each |
| Output capacitor bank | 2 × 100 µF |
| Output capacitor series resistance | 130 mΩ each |
| Total source resistance | 200 mΩ |
| Gate-driver output resistance | 2.5 Ω |
| External gate resistance | 10 Ω |
| Gate pull-down resistance | 10 kΩ |
| Gate-drive voltage | 5 V |
| Switching frequency | 100 kHz |
| Rated load | 48 Ω |
| Temperature | 27°C |
| Simulation duration | 50 ms |
| Steady-state measurement window | 40–50 ms |
| Maximum timestep | 5 ns |

Use the reconstructed circuit below with the local libraries. The last confirmed netlist has 50 ns edges. A proposed 25 ns change lacks a subsequent netlist, so the executed edges remain uncertain. Replace the two case parameters per [EXP-08A](experiment-08a.md), [EXP-08B](experiment-08b.md), [EXP-08C](experiment-08c.md), [EXP-08D](experiment-08d.md). Run the transient and read the measurement log. Positive delivered source power uses the negative of LTspice current entering the positive terminal.

~~~spice
* EXP-08 - Selected Component Verification
* Reconstructed portable netlist from LTspice schematic
* Requires the externally obtained irlz44n.lib
* Requires an available MBRS360 diode model

Cin2 vin 0 {CIN} Rser=0.042
L1 vin sw {LVAL} Rser=0.04

XM1 sw gate 0 irlz44n

D1 sw vout MBRS360

Cout1 vout 0 {COUT} Rser=0.130
Cin1 vin 0 {CIN} Rser=0.042
Cout2 vout 0 {COUT} Rser=0.130

R1 vout 0 {RLOAD}

V2 pwm 0 PULSE(0 {VDRV} 0 50n 50n {DUTY/FS} {1/FS})

R2 gate N001 {RGATE}
R3 gate 0 {RPULL}

Rsource vin vbat {RS}
V1 vbat 0 {VBAT}

R4 N001 pwm {RDRV}

.param VBAT=3.7
.param RCELL=20m
.param RPATH=180m
.param RS={RCELL+RPATH}

.param LVAL=150u
.param CIN=47u
.param COUT=100u

.param VDRV=5
.param RDRV=2.5
.param RGATE=10
.param RPULL=10k

.param RLOAD=48
.param FS=100k
.param DUTY=0.715

.include "irlz44n.lib"

.temp 27
.tran 0 50m 0 5n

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
.meas tran IL_RMS RMS I(L1) FROM 40m TO 50m
.meas tran IL_PP PP I(L1) FROM 40m TO 50m
.meas tran IL_RIPPLE_PCT PARAM 100*IL_PP/IL_AVG

; Output current
.meas tran IOUT_AVG AVG (V(vout)/{RLOAD}) FROM 40m TO 50m

; MOSFET voltage stress
.meas tran VDS_MAX MAX V(sw) FROM 40m TO 50m
.meas tran VGS_MAX MAX V(gate) FROM 40m TO 50m
.meas tran VGS_MIN MIN V(gate) FROM 40m TO 50m

; Startup stress
.meas tran IL_STARTUP_MAX MAX I(L1) FROM 0 TO 50m
.meas tran VOUT_STARTUP_MAX MAX V(vout) FROM 0 TO 50m
.meas tran VDS_STARTUP_MAX MAX V(sw) FROM 0 TO 50m

; Main power analysis
.meas tran PIN AVG (-V(vbat)*I(V1)) FROM 40m TO 50m
.meas tran POUT AVG (V(vout)*V(vout)/{RLOAD}) FROM 40m TO 50m
.meas tran EFFICIENCY PARAM 100*POUT/PIN
.meas tran PLOSS PARAM PIN-POUT

; Source losses
.meas tran PCELL_LOSS AVG (I(V1)*I(V1)*{RCELL}) FROM 40m TO 50m
.meas tran PPATH_LOSS AVG (I(V1)*I(V1)*{RPATH}) FROM 40m TO 50m
.meas tran PSOURCE_LOSS PARAM PCELL_LOSS+PPATH_LOSS

; Converter power
.meas tran PCONV_IN AVG (-V(vin)*I(V1)) FROM 40m TO 50m
.meas tran PCONV_LOSS PARAM PCONV_IN-POUT
.meas tran EFF_CONV PARAM 100*POUT/PCONV_IN
.meas tran POWER_BALANCE PARAM PIN-PSOURCE_LOSS-PCONV_IN

; Inductor copper loss
.meas tran PL_COPPER AVG (I(L1)*I(L1)*0.04) FROM 40m TO 50m

; Capacitor ESR losses
.meas tran PCIN1 AVG (I(Cin1)*I(Cin1)*0.042) FROM 40m TO 50m
.meas tran PCIN2 AVG (I(Cin2)*I(Cin2)*0.042) FROM 40m TO 50m
.meas tran PCOUT1 AVG (I(Cout1)*I(Cout1)*0.130) FROM 40m TO 50m
.meas tran PCOUT2 AVG (I(Cout2)*I(Cout2)*0.130) FROM 40m TO 50m
.meas tran PCAP_LOSS PARAM PCIN1+PCIN2+PCOUT1+PCOUT2

; Diode loss
.meas tran PDIODE AVG (V(sw,vout)*I(D1)) FROM 40m TO 50m

; Net gate-drive source power
.meas tran PGATE_NET AVG (-V(pwm)*I(V2)) FROM 40m TO 50m

; Auxiliary power budget
.meas tran PAUX_BUDGET PARAM POUT/0.85-PIN

.end
~~~

<!-- Reserved for images/exp-08-schematic.png -->
<!-- Reserved for images/exp-08-mosfet-gate-waveform.png -->
<!-- Reserved for images/exp-08-switch-node-waveform.png -->
