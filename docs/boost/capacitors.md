# Capacitor selection

These calculations and early candidates document exploratory sizing. See the [Prototype V1 BOM](bom.md) for current candidates and model assumptions.

## Output capacitor

During the MOSFET on interval, the output capacitor supplies the load and loses charge $I_\mathrm{out}DT_s$. Using $\Delta Q=C\,\Delta V$ gives

$$
\Delta V_{C,\mathrm{out}}\approx\frac{I_\mathrm{out}D}{f_s C_\mathrm{eff}}.
$$

For a worked allocation of 40 mV to capacitive droop at 3.0 V input and ideal duty of 0.75, the required effective capacitance is about 46.9 µF. The output capacitor current steps by about the instantaneous inductor current when the diode commutates, so a conservative first-pass ESR ripple term is $I_{L,\mathrm{pk}}\,\mathrm{ESR}$. Wiring and capacitor ESL add faster spikes. Budget space for all three terms.

The capacitor current is diode current minus load current. Since its average is zero, the RMS stress in CCM is approximately

$$
I_{C,\mathrm{out,rms}}
\approx\sqrt{(1-D) I_{L,\mathrm{rms}}^2-I_\mathrm{out}^2}.
$$

Use a self-consistent operating point that satisfies $I_\mathrm{out}=(1-D)I_{L,\mathrm{avg}}$ for this estimate. Check the result against temperature- and frequency-adjusted ripple current ratings.

## Input capacitor

If the source supplies the average current and the input capacitor absorbs all the triangular ripple, the positive half of that ripple delivers charge $\Delta I_L T_s/8$. This gives

$$
\Delta V_{C,\mathrm{in}}\approx\frac{\Delta I_L}{8 f_s C_\mathrm{eff}},
\qquad I_{C,\mathrm{in,rms}}\approx\frac{\Delta I_L}{\sqrt{12}}.
$$

Check the ESR term $\Delta I_L\,\mathrm{ESR}$ and the ESL term $L_\mathrm{ESL}\,di_C/dt$ as well. Source and cable impedance determine how much ripple actually enters the capacitor.

The [capacitance sweep](experiment-06b.md) supports a preliminary 2 × 47 µF bank. Apply the [provisional ESR screening criterion](experiment-06c.md#design-decision) alongside availability, cost, voltage rating, effective capacitance, ripple-current rating and temperature characteristics.

| Position | Through-hole candidate | Remaining checks |
| --- | --- | --- |
| Input | Manufacturer part number TBD for 2 × 47 µF | Source impedance, current sharing, ESR and local ceramic bypass |
| Output | Two Panasonic EEU-FR1E101, 100 µF / 25 V each | ESR/impedance, ripple rating, effective capacitance, load-step droop and overshoot |

Final capacitors and bypass values are TBD. The [Panasonic FR series datasheet](https://industrial.panasonic.com/cdbs/www-data/pdf/RDF0000/ABA0000C1259.pdf) specifies the conditions for its impedance and ripple-current ratings.
