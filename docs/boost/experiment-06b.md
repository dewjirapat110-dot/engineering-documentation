# EXP-06B — Input capacitance sweep

!!! note "Learning and Design Exploration"
    This investigation develops design intuition and simulation methods. Numerical results depend on the models and conditions used here. See [EXP-08](experiment-08.md) for preliminary Prototype V1 verification.

**Status:** Completed simulation · December 11, 2026

## Objective

Determine how much input capacitance is needed to meet the 30 mVpp terminal ripple target at the highest ripple condition observed in [EXP-06A](experiment-06a.md).

## Theoretical background and working hypothesis

At switching frequencies, the input bank supplies part of the inductor ripple current. With the ideal upstream source treated as AC ground, a linear series RC branch gives

$$
Z_C(j\omega)=R_\mathrm{ESR}+\frac{1}{j\omega C},\qquad
\widetilde V_\mathrm{in}=-\widetilde I_L(R_s\parallel Z_C).
$$

Use bank equivalents for $Z_C$. Two identical parallel capacitors double nominal capacitance and halve equivalent ESR. Larger capacitance lowers reactance, but the branch impedance approaches an ESR floor once reactance is small. In steady state the bank has zero average current, so the DC source drop for a given mean current still follows $I_{s,\mathrm{avg}}R_s$. The expected result is a declining AC ripple with diminishing benefit at large capacitance and little change in DC output.

The working hypothesis is a retrospective reconstruction of the engineering rationale.

## Configuration

The documented fixed settings are 4.2 V upstream, 200 mΩ source resistance, 150 µH, 48 Ω, 100 kHz, 65.7222% duty and 130 mΩ ESR per input capacitor. Two identical input branches are swept together. The reconstruction inherits the approximate semiconductor models, 70 mΩ DCR, 2 × 100 µF output bank with 130 mΩ per branch and the 5 V PWM and gate network from the preceding [EXP-06A baseline](experiment-06a.md#simulation-configuration) and [common setup](simulation.md). Separate historical run files for this sweep were unavailable.

### Reconstructed LTspice directives

~~~spice
.param VBAT=4.2
.param RS=200m
.param LVAL=150u
.param FS=100k
.param DUTY=0.65722222
.param ESR_CIN=130m
.param RLOAD=48

.step param CIN list 10u 22u 47u 100u 150u 220u 330u 470u

.tran 0 50m 0 20n

.meas tran VIN_AVG AVG V(vin) FROM 40m TO 50m
.meas tran VIN_PP PP V(vin) FROM 40m TO 50m
.meas tran VOUT_AVG AVG V(vout) FROM 40m TO 50m
~~~

## Procedure

Bind both input capacitors to `{CIN}` and both series resistances to `{ESR_CIN}`. At each sweep step, the total capacitance is twice the listed value. Simulate through 50 ms, then record input ripple and DC averages over 40–50 ms.

## Results

| Total Cin (µF) | Vin ripple (mVpp) | Vout average (V) |
|---:|---:|---:|
| 20 | 11.0445 | 11.577840 |
| 44 | 9.0418 | 11.577861 |
| 94 | 8.7576 | 11.577892 |
| 200 | 8.6961 | 11.577869 |
| 300 | 8.6889 | 11.577872 |
| 440 | 8.6837 | 11.577854 |
| 660 | 8.6832 | 11.577859 |
| 940 | 8.6699 | 11.577881 |

<!-- TODO: Add the original LTspice plot at docs/boost/images/exp-06b-input-capacitance-sweep.png. -->

## Engineering analysis and requirement verification

Reducing the bank from 440 µF to 94 µF removes 346 µF (78.64%) and raises input ripple by 0.0739 mVpp (0.85%). The reported output averages span only 52 µV. Average input and output were reported effectively unchanged. All eight input ripple results pass 30 mVpp at the tested condition, with a maximum of 11.0445 mVpp. Output remained near 11.578 V, so the sweep's evidence applies at the attained operating point.

## Design decision

Use 2 × 47 µF as a preliminary balance of capacitance, footprint, cost and ripple. Size and cost depend on actual parts. [EXP-06C](experiment-06c.md) sweeps ESR at this capacitance. [EXP-07](experiment-07.md) carries the bank into rated-point verification.

## Model limitations

Identical linear capacitor models simplify current sharing. DC bias, temperature, ESL and interconnect geometry still need to be evaluated for actual parts.
