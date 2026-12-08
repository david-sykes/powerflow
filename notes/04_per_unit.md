# Per-unit system

Per-unit removes the units, the factor 3 and the $\sqrt{3}$ from the power flow equations in [02_power_flow_equations.md](02_power_flow_equations.md). It builds on the one-phase model in [03_balanced_three_phase.md](03_balanced_three_phase.md).

Per-unit is a change of units. Each quantity is divided by a base value that we choose, so every quantity in the model has no units:

$$\text{value in per-unit} = \frac{\text{actual value}}{\text{base value}}$$

For example, a bus at 10.8 kV on an 11 kV network is at $10.8 / 11 = 0.982$ pu.

## 1. The two bases we choose

**Rule 1: power.** $S_{base}$ is one value for the whole network, in MVA, counted for all three phases. 100 MVA is a common choice for transmission.

$$\boxed{S_{3\phi} = S_{pu} S_{base}}$$

**Rule 2: voltage.** $V_{base}$ is one value for each voltage level, in kV, line-to-line. Use the nominal voltage of that level: 132 kV, 11 kV or 0.4 kV. The model uses line-to-neutral voltages ([03_balanced_three_phase.md](03_balanced_three_phase.md)), so:

$$\boxed{V_{LN} = V_{pu} \frac{V_{base}}{\sqrt{3}}}$$

$S_{base}$ and $V_{base}$ are real numbers. So a per-unit value has the same angle as the actual value: only the size changes.

## 2. How the other bases follow

Every other base comes from these two, by a choice we make. The maths alone does not fix the other bases: $\frac{1}{6}$ can be split as $\frac{1}{2} \cdot \frac{1}{3}$ or as $2 \cdot \frac{1}{12}$. So we use two rules:

1. A base contains only $S_{base}$ and $V_{base}$.
2. We choose each base so that the equations keep the same form in per-unit as in real units.

For example, a current base of twice the value below would give $S_{pu} = 2 V_{pu} I_{pu}^{\ast}$. The values would still be correct, but every equation would carry the 2. The sections below find the one base that removes such factors.

## 3. Current

Start from the complex power of one phase, with $I$ the line current:

$$S_{1\phi} = V_{LN} I^{\ast}$$

One phase carries a third of the total, so $S_{1\phi} = S_{3\phi}/3 = S_{pu} S_{base}/3$. Substitute both rules:

$$\frac{S_{pu} S_{base}}{3} = V_{pu} \frac{V_{base}}{\sqrt{3}} I^{\ast}$$

Rearrange for $I^{\ast}$. Use $\frac{\sqrt{3}}{3} = \frac{1}{\sqrt{3}}$:

$$I^{\ast} = \frac{S_{pu}}{V_{pu}} \cdot \frac{S_{base}}{\sqrt{3} V_{base}}$$

The second fraction contains only base values. Call it the current base:

$$\boxed{I_{base} = \frac{S_{base}}{\sqrt{3} V_{base}}} \qquad I = I_{pu} I_{base}$$

Then $I_{pu}^{\ast} = S_{pu}/V_{pu}$, which is:

$$S_{pu} = V_{pu} I_{pu}^{\ast}$$

This is the same equation as $S = V I^{\ast}$. The factor 3 and the $\sqrt{3}$ have gone.

**Example.** With $S_{base} = 100$ MVA and $V_{base} = 11$ kV, $I_{base} = 100 / (\sqrt{3} \times 11) = 5.25$ kA.


## 4. Impedance

Start from Ohm's law for one phase:

$$V_{LN} = Z I \quad \Rightarrow \quad Z = \frac{V_{LN}}{I}$$

Substitute $V_{LN} = V_{pu} V_{base}/\sqrt{3}$ and $I = I_{pu} I_{base}$:

$$Z = \frac{V_{pu}}{I_{pu}} \cdot \frac{V_{base}}{\sqrt{3} I_{base}}$$

The second fraction contains only base values. Call it the impedance base, and call the first fraction the per-unit impedance:

$$Z_{base} = \frac{V_{base}}{\sqrt{3} I_{base}} \qquad Z_{pu} = \frac{V_{pu}}{I_{pu}}$$

Substitute $I_{base} = S_{base}/(\sqrt{3} V_{base})$. The two $\sqrt{3}$ factors cancel:

$$Z_{base} = \frac{V_{base}}{\sqrt{3} \cdot \frac{S_{base}}{\sqrt{3} V_{base}}} = \frac{V_{base}}{S_{base}/V_{base}}$$

So:

$$\boxed{Z_{base} = \frac{V_{base}^2}{S_{base}}} \qquad Z = Z_{pu} Z_{base}$$

No $\sqrt{3}$ survives. One-phase values give the same base, because $(V_{base}/\sqrt{3})^2 / (S_{base}/3) = V_{base}^2 / S_{base}$.

In per-unit, Ohm's law keeps its form: $V_{pu} = Z_{pu} I_{pu}$.

**Example.** With $S_{base} = 100$ MVA and $V_{base} = 11$ kV, $Z_{base} = 11^2 / 100 = 1.21$ Ω.

## 5. Admittance

Define $Y = Y_{pu} Y_{base}$. Start from $Y = 1/Z$ and substitute $Z = Z_{pu} Z_{base}$:

$$Y = \frac{1}{Z_{pu} Z_{base}} = \frac{1}{Z_{pu}} \cdot \frac{1}{Z_{base}}$$

Choose the base so that $Y_{pu} = 1/Z_{pu}$, the same form as $Y = 1/Z$. Then:

$$\boxed{Y_{base} = \frac{1}{Z_{base}} = \frac{S_{base}}{V_{base}^2}} \qquad Y_{pu} = \frac{1}{Z_{pu}}$$

So you can convert an impedance to per-unit and then invert it, or invert it in siemens and then divide by $Y_{base}$. Both orders give the same number.

**Example.** With $S_{base} = 100$ MVA and $V_{base} = 11$ kV, $Y_{base} = 1/1.21 = 0.826$ S.

## 6. Power flow equations in per-unit

Do the power flow equations from [02_power_flow_equations.md](02_power_flow_equations.md) keep their form in per-unit? Take the P equation:

$$P_i = |V_i| \sum_k |V_k| \left( G_{ik}\cos\theta_{ik} + B_{ik}\sin\theta_{ik} \right)$$

This equation is for one phase, with line-to-neutral voltages. Substitute:

- $P_i = P_{i,pu} S_{base}/3$, because one phase carries a third of the power
- $\lvert V_i \rvert = \lvert V_{i,pu} \rvert V_{base}/\sqrt{3}$, and the same for $\lvert V_k \rvert$
- $G_{ik} = G_{ik,pu} Y_{base}$ and $B_{ik} = B_{ik,pu} Y_{base}$. $Y_{base}$ is real, so it scales $G$ and $B$ separately
- $\theta_{ik}$ does not change, because per-unit does not change angles

Every bus is on one voltage level, so the bases do not depend on $k$. Move them to the front of the sum:

$$P_{i,pu} \frac{S_{base}}{3} = \left(\frac{V_{base}}{\sqrt{3}}\right)^2 Y_{base} \cdot |V_{i,pu}| \sum_k |V_{k,pu}| \left( G_{ik,pu}\cos\theta_{ik} + B_{ik,pu}\sin\theta_{ik} \right)$$

Substitute $Y_{base} = S_{base}/V_{base}^2$. The bases in front become:

$$\frac{V_{base}^2}{3} \cdot \frac{S_{base}}{V_{base}^2} = \frac{S_{base}}{3}$$

This matches the left side, so the bases cancel:

$$P_{i,pu} = |V_{i,pu}| \sum_k |V_{k,pu}| \left( G_{ik,pu}\cos\theta_{ik} + B_{ik,pu}\sin\theta_{ik} \right)$$

The Q equation has the same bases, so it also keeps its form. **The power flow equations work in per-unit without change.** The solver never sees a base, a 3 or a $\sqrt{3}$.

With three-phase power and line-to-line voltages, the bases in front are $V_{base}^2 \cdot S_{base}/V_{base}^2 = S_{base}$, which matches $P_{i,pu} S_{base}$. The result is the same, because per-unit values are the same for one phase or three.

This works because every bus uses the $V_{base}$ of its own voltage level. A branch between two voltage levels is a transformer. [07_transformers.md](07_transformers.md) shows what per-unit does to it.

## 7. Equipment data

Each item of equipment comes with data in its own units. This table shows what the data means in the real network, and how to convert it to per-unit on the system base. Use $S_{base}$ for the network, and the $V_{base}$ and $Z_{base}$ of the voltage level where the item connects.

| Item | Data given | What it means in real units | Convert to per-unit |
| --- | --- | --- | --- |
| Voltage level, bus | Nominal voltage, for example 11 kV | RMS, line-to-line. Each phase is at $V_{LN} = 11/\sqrt{3} = 6.35$ kV | $V_{base}$ = the nominal voltage.<br>A measured voltage: $V_{pu} = V / V_{base}$ |
| Load | P in MW and Q in Mvar.<br>Sometimes MVA and a power factor | The total of all three phases. One phase draws $P/3$ and $Q/3$.<br>With power factor pf: $P = S \cdot \text{pf}$, $Q = S\sin(\arccos \text{pf})$, positive for a lagging (inductive) load | $S_{pu} = (P + jQ) / S_{base}$ |
| Generator | P in MW, voltage setpoint in kV or pu, Q limits in Mvar | Three-phase totals. The setpoint is line-to-line | $P / S_{base}$, $V / V_{base}$, $Q / S_{base}$ |
| External grid (slack) | Voltage setpoint, usually already in pu, and angle 0 | The connection to a larger network that supplies the rest of the power | Use the pu value as it is |
| Line or cable | $r$ and $x$ in Ω/km, capacitance $c$ in nF/km, length in km.<br>A current rating in A | Per phase, positive-sequence (see [03](03_balanced_three_phase.md)).<br>$Z = (r + jx) \cdot \text{length}$.<br>The rating is the line current that heats the conductor to its limit | $z_{pu} = Z / Z_{base}$.<br>Shunt: $B = \omega c \cdot \text{length}$ in S, $b_{pu} = B / Y_{base}$.<br>Rating: $I / I_{base}$. See [06](06_lines_and_shunts.md) |
| Transformer | Rated power $S_{rated}$ in MVA, rated voltages (for example 132/11 kV), impedance in %, copper losses in kW, vector group, tap range | The impedance in % is the voltage that drives rated current through the transformer with the other side short-circuited, as a percentage of rated voltage. It is per-unit on the transformer's own base. The copper losses give the R part | Change base from $S_{rated}$ to $S_{base}$ (section 8). See [07](07_transformers.md) |
| Shunt capacitor or reactor | Q in Mvar at rated voltage | Three-phase total. A capacitor injects Q, a reactor absorbs Q.<br>Q changes with $V^2$ | At rated voltage equal to $V_{base}$: $b_{pu} = Q / S_{base}$. See [06](06_lines_and_shunts.md) |

## 8. Changing base

### Why equipment data is in per-unit

Manufacturers do not give a transformer's impedance in ohms. They give it in per-unit (or percent) on the transformer's **own rating**, for example "10% on 50 MVA". That means $0.10$ pu, with $S_{base}$ = 50 MVA (the transformer's rating) and $V_{base}$ = its rated voltage. Percent is per-unit times 100.

They use per-unit for two reasons:

- **It has a physical meaning.** At rated current, a 10% impedance drops 10% of the rated voltage.
- **Similar equipment has similar values.** Most power transformers are between 5% and 15%, whatever their size. In ohms, a 1 MVA and a 500 MVA transformer have very different values.

Generators and motors are given the same way.
