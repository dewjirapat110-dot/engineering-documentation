# Mathematical derivations

Assume periodic steady-state CCM, an approximately constant input and output voltage over a switching period, and ideal devices unless stated otherwise.

## Voltage gain from volt-second balance

The inductor current has to return to the same value each cycle. Integrating $v_L=L\,di_L/dt$ over one period gives zero net inductor volt-seconds. Its on-interval voltage is $V_\mathrm{in}$ and its off-interval voltage is $V_\mathrm{in}-V_\mathrm{out}$.

$$
D V_\mathrm{in}+(1-D)(V_\mathrm{in}-V_\mathrm{out})=0
\quad\Longrightarrow\quad
\frac{V_\mathrm{out}}{V_\mathrm{in}}=\frac{1}{1-D}.
$$

At 3.7 V input and 12 V output, the ideal duty is approximately 69.2%. The ideal input-corner duties are 75.0% at 3.0 V and 65.0% at 4.2 V.

## Current ripple and device stress

During the on interval, the current slope is $V_\mathrm{in}/L$. Integrating that slope over $DT_s$ gives the peak-to-peak ripple.

$$
\Delta I_L = \frac{V_\mathrm{in} D}{Lf_s},\qquad
I_{L,\mathrm{pk}}=I_{L,\mathrm{avg}}+\frac{\Delta I_L}{2}.
$$

The ripple is triangular and centered on the average current. Its mean square is $(\Delta I_L)^2/12$, found by averaging the square of a linear ramp between $-\Delta I_L/2$ and $+\Delta I_L/2$. The cross term vanishes because the ripple has zero mean.

$$
I_{L,\mathrm{rms}} = \sqrt{I_{L,\mathrm{avg}}^2+\frac{(\Delta I_L)^2}{12}}.
$$

The MOSFET carries the ramp for fraction $D$ of the cycle, so $I_{Q,\mathrm{rms}}\approx I_{L,\mathrm{rms}}\sqrt{D}$. The diode carries it for fraction $1-D$, so $I_{D,\mathrm{rms}}\approx I_{L,\mathrm{rms}}\sqrt{1-D}$.

## Power and average current

The output capacitor has zero average current in steady state. Therefore, the diode's average current equals $I_\mathrm{out}$ and, in CCM, $I_\mathrm{out}\approx(1-D)I_{L,\mathrm{avg}}$. Independently, use an efficiency assumption for a first-pass input power budget:

$$
I_\mathrm{out} = \frac{P_\mathrm{out}}{V_\mathrm{out}},\quad
R_\mathrm{load} = \frac{V_\mathrm{out}}{I_\mathrm{out}},\quad
I_{L,\mathrm{avg}}\approx\frac{P_\mathrm{out}}{\eta V_\mathrm{in}}.
$$

At 3 W and 85%, the budget is approximately 3.529 W input and 0.529 W total loss. Using this current and the ideal duty in one sizing calculation is an approximation. A loss-aware circuit model determines a consistent duty and current pair.
