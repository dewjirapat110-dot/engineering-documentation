# Inductor selection

These calculations and early candidates document exploratory sizing. See the [Prototype V1 BOM](bom.md) for current candidates and model assumptions.

The inductor sets the slope of the switch current. Too little effective inductance raises ripple and peak current. Excess inductance can add winding loss or size and can reduce the frequency of the boost converter's right-half-plane zero.

For the design ripple limit $r=0.30$, solve the on-time ripple equation for effective inductance:

$$
L_\mathrm{eff}\geq\frac{V_\mathrm{in}D}{f_s r I_{L,\mathrm{avg}}}.
$$

Using ideal duty and an 85% input-current estimate at 4.2 V, the effective minimum is approximately 108.3 µH. With a −10% inductance tolerance, an 82 µH part provides 73.8 µH and a 100 µH part provides 90 µH, both below that first-pass minimum. Evaluate current ripple using the simulated operating point and effective inductance under DC bias and temperature.

| Candidate | Evaluation |
| --- | --- |
| KEMET SBC8-820-262, 82 µH | Earlier through-hole candidate. Current ratings still need review at the actual temperature and its low-tolerance inductance misses the proposed ripple criterion. |
| KEMET SBC8-101-242, 100 µH | Earlier through-hole candidate. The 100 µH simulation left only 0.307 percentage points of nominal current ripple margin. |
| 150 µH simulation candidate | Met the ripple criterion at the three tested input voltages. See [EXP-04](experiment-04.md). |
| Final part | TBD after ripple, saturation, and thermal validation. |

| Candidate | Inductance | Tolerance | Rated Current(@20C) | DCR |
| --- | --- | --- | --- | --- |
|KEMET SBC8-820-262 | 82 uH | $\pm 10\%$ | 2.6A | 0.07 \ohm |



Compare the saturation rating at the manufacturer's specified inductance drop against peak current, including fault-limit overshoot. Compare thermal current rating against RMS current at ambient, and estimate winding loss from $I_{L,\mathrm{rms}}^2R_\mathrm{DCR}$ using hot resistance. Check core loss at the switching frequency and ripple amplitude separately.
