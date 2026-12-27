# EXP-09 LTspice configuration

Start with the [EXP-08 reconstructed netlist](experiment-08-setup.md#reproduction). Retain its IRLZ44N subcircuit (obtain separately under license), MBRS360 proxy, gate network and 5 V drive. The reference uses 50 ns edges. Actual edge times and step order cannot be confirmed without the original schematic or log. No runs were repeated.

Replace the corresponding definitions, L1 and the fixed 40 mΩ copper-loss expression with these lines.

~~~spice
.param LVAL=150u
.param RDCR=62m
.param RLOAD=48
.param FS=100k
L1 vin sw {LVAL} Rser={RDCR}
.meas tran PL_COPPER AVG (I(L1)*I(L1)*{RDCR}) FROM 40m TO 50m
~~~

Apply one case block at a time from [A](experiment-09a.md), [B](experiment-09b.md), [C](experiment-09c.md) or [D](experiment-09d.md). Replace matching parameters and remove any fixed definition of the stepped variable. A assumes ascending LVAL order as supplied. Use the [report equations](experiment-09.md#power-accounting) for total loss including drive. The inherited PLOSS excludes it.

Keep 2 × 47 µF at 42 mΩ each on the input and 2 × 100 µF at 130 mΩ each on the output. Source resistance totals 200 mΩ (20 mΩ cell plus assumed 180 mΩ path). At 27 °C use a 50 ms transient with 5 ns maximum step. Measure steady state over 40–50 ms and startup maxima over 0–50 ms. The reported EL_STARTUP_0_5MS field covers 0–5 ms. Its integrand was unavailable, so retain it without interpreting it as stored energy.
