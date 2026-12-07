# Inductor selection

The inductor sets the slope of the switch current. Too little effective inductance raises ripple and peak current. Excess inductance can add winding loss or size and can reduce the frequency of the boost converter's right-half-plane zero.

For a preliminary ripple fraction $r=0.40$, solve the on-time ripple equation for effective inductance:

$$
L_\mathrm{eff}\geq\frac{V_\mathrm{in}D}{f_s r I_{L,\mathrm{avg}}}.
$$

Using ideal duty and an 85% input-current estimate at 4.2 V, the effective minimum is approximately 81.2 µH. An 82 µH part at −10% tolerance provides 73.8 µH, which gives about 44.0% ripple at that corner. A 100 µH part at −10% tolerance provides 90 µH and gives about 36.1% ripple before DC-bias and temperature effects. Both screening values use ideal duty; repeat the calculation with the simulated duty and effective inductance.

| Candidate | Evaluation |
| --- | --- |
| KEMET SBC8-820-262, 82 µH | Earlier through-hole candidate. Current ratings still need review at the actual temperature and its low-tolerance inductance misses the proposed ripple criterion. |
| KEMET SBC8-101-242, 100 µH | Candidate for the next model. Verify inductance under DC bias, tolerance and temperature before selecting it. |
| Final part | TBD after ripple, saturation, and thermal validation. |

| Candidate | Inductance | Tolerance | Rated Current(@20C) | DCR |
| --- | --- | --- | --- | --- |
|KEMET SBC8-820-262 | 82 uH | $\pm 10\%$ | 2.6A | 0.07 \ohm |



Compare the saturation rating at the manufacturer's specified inductance drop against peak current, including fault-limit overshoot. Compare thermal current rating against RMS current at ambient, and estimate winding loss from $I_{L,\mathrm{rms}}^2R_\mathrm{DCR}$ using hot resistance. Check core loss at the switching frequency and ripple amplitude separately.
