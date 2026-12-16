# Diode selection

These calculations and early candidates document exploratory sizing. See the [Prototype V1 BOM](bom.md) for current candidates and model assumptions.

The diode blocks the output during the MOSFET on interval. During the off interval it carries the inductor-current pulse. Its cycle average equals the output current and its repetitive peak is approximately $I_{L,\mathrm{pk}}$ in CCM.

| Criterion | Selection check |
| --- | --- |
| Repetitive reverse voltage | Compare $V_\mathrm{RRM}$ with peak reverse voltage including ringing. |
| Current and thermal design | Check average current, repetitive pulse current, and the mounting and temperature conditions of the datasheet. |
| Forward drop | Read $V_F$ at pulse current and representative junction temperatures. |
| Switching and leakage | Compare junction capacitance, reverse recovery where applicable, and hot reverse leakage. |

If forward voltage is approximated as constant over conduction, $P_D\approx V_F I_\mathrm{out}$. An assumed $V_F=0.50\ \mathrm{V}$ gives 0.125 W at 250 mA. This is a comparison estimate. For a refined calculation, average the product $v_D(t)i_D(t)$ over a cycle with a verified model.

An axial MBR360 Schottky diode (60 V / 3 A class) is a through-hole candidate. Final manufacturer, thermal derating, model, and part selection are TBD.
