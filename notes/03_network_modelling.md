# Network modelling

How real network equipment and conventions map onto the power flow equations in [02_power_flow_equations.md](02_power_flow_equations.md). Both solvers use these models: [04_ac_power_flow.md](04_ac_power_flow.md) uses all of each model, and [05_dc_power_flow.md](05_dc_power_flow.md) uses part of it.

## 1. Balanced three-phase modelling

In the power flow equations we modelled a set of lines and buses fed by a sinusoidal voltage relative to ground. In reality, power systems are built around generators that produce three phases, 120° apart.

### Balanced systems

Rather than model all three phases, we assume the system is **balanced**: the three phase voltages have the same size and are 120° apart, and each phase carries the same load. Then each phase carries the same power, and the three phase currents are also 120° apart. So the power flow equations describe one phase, and the total power is 3 times the power of that phase.

The usual phase order is a, then b, then c. Phase b is 120° behind phase a, and phase c is 120° ahead of phase a:

$$v_a(t) = \sqrt{2}V\cos(\omega t) \qquad v_b(t) = \sqrt{2}V\cos\left(\omega t - \tfrac{2\pi}{3}\right) \qquad v_c(t) = \sqrt{2}V\cos\left(\omega t + \tfrac{2\pi}{3}\right)$$

### The neutral

The three phases meet at the star point. By KCL, the current in the neutral is the sum of the three phase currents. In a balanced system these add to zero:

$$i_n(t) = I_m\cos(\omega t) + I_m\cos\left(\omega t - \tfrac{2\pi}{3}\right) + I_m\cos\left(\omega t + \tfrac{2\pi}{3}\right)$$

Expand the last two terms with $\cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$. Use $\cos\frac{2\pi}{3} = -\frac{1}{2}$ and $\sin\frac{2\pi}{3} = \frac{\sqrt{3}}{2}$:

$$\cos\left(\omega t - \tfrac{2\pi}{3}\right) + \cos\left(\omega t + \tfrac{2\pi}{3}\right) = \left(-\tfrac{1}{2}\cos\omega t + \tfrac{\sqrt{3}}{2}\sin\omega t\right) + \left(-\tfrac{1}{2}\cos\omega t - \tfrac{\sqrt{3}}{2}\sin\omega t\right) = -\cos\omega t$$

The sin terms cancel, and what is left cancels the first phase:

$$i_n(t) = I_m\cos\omega t - I_m\cos\omega t = 0$$

This is true at every instant. So in a balanced system the neutral carries no current, and the star point stays at 0 V. The same working shows that the three phase voltages also add to zero.

Where the neutral is in a real network:

- **Distribution (LV):** the neutral is a real wire, connected to the point where the three phases join in a star connection. See the transformer section.
- **Transmission and MV:** there is no neutral wire, so the neutral is a notional point. By symmetry it still sits at 0 V.
- **Earth:** the neutral is usually connected to earth at the transformer, through a rod or plate in the ground. So in a balanced system, neutral and earth are both at 0 V, and the "ground" in the power flow equations is the neutral.

### Phase and line voltages

There are two ways to measure a voltage in a three-phase system:

| Name | Symbol | Measured between |
| --- | --- | --- |
| Phase voltage (line-to-neutral) | $V_{LN}$ | one phase wire and the neutral |
| Line voltage (line-to-line) | $V_{LL}$ | two phase wires |

Networks without a neutral wire can only measure between two wires, so voltages are quoted line-to-line. The insulation between phases must also withstand the line-to-line voltage.

To find how the two relate, use phasors. With $\lvert V_a \rvert = \lvert V_b \rvert = V_{LN}$:

$$V_a = V_{LN}e^{j0} \qquad V_b = V_{LN}e^{-j\frac{2\pi}{3}}$$

The line voltage between phases a and b is the difference:

$$V_{ab} = V_a - V_b$$

In the time domain this is $v_{ab}(t) = \text{Re}\lbrace \sqrt{2}(V_a - V_b)e^{j\omega t} \rbrace$. Write both phasors in rectangular form:

$$V_a = V_{LN} \qquad V_b = V_{LN}\left(\cos\tfrac{2\pi}{3} - j\sin\tfrac{2\pi}{3}\right) = V_{LN}\left(-\tfrac{1}{2} - j\tfrac{\sqrt{3}}{2}\right)$$

Subtract. Every part of $V_b$ changes sign:

$$V_{ab} = V_{LN}\left(1 + \tfrac{1}{2} + j\tfrac{\sqrt{3}}{2}\right) = V_{LN}\left(\tfrac{3}{2} + j\tfrac{\sqrt{3}}{2}\right)$$

The size and the angle:

$$|V_{ab}| = V_{LN}\sqrt{\tfrac{9}{4} + \tfrac{3}{4}} = \sqrt{3} V_{LN} \qquad \angle V_{ab} = \text{atan2}\left(\tfrac{\sqrt{3}}{2}, \tfrac{3}{2}\right) = 30^\circ$$

So in a balanced system:

$$\boxed{V_{LL} = \sqrt{3} V_{LN}}$$

and the line voltage is $30^\circ$ ahead of the phase voltage. For example, an 11 kV feeder has $V_{LN} = 11/\sqrt{3} = 6.35$ kV, and a 400 V supply has $V_{LN} = 230$ V.

The power flow equations use $V_{LN}$, because every bus voltage is measured to the neutral.

Try it: [demos/three_phase.html](../demos/three_phase.html).

### From the real system to the model

![A real three-phase system and its one-phase model](diagrams/real_to_model.svg)

In a real system, the voltages and currents of the 3 phases interact in a complex way. Introducing delta transformers essentially crosses phases causing phase shifts across the transformer. Any load imbalance across phases also shifts currents and voltages. 

It is in our interests to simplify this as much as possible. We therefore assume all phases are balanced and we model one phase and multiply it by a factor of 3.


- We model the generator voltage as the line to neutral voltage of the generator
- Line impedance and admittance: use the per-phase values from the line data sheet as they are (see the note on positive-sequence impedance below)
- We model load and generation as 1/3rd of the 3-phase active and reactive power at each bus
- Using these assumptions, current comes out as the current we'd expect in each line (so not total current)

#### Why one phase is enough

1. **Phases b and c are copies of phase a.** In a balanced system, every phase b voltage and current is the phase a one rotated by $-120°$. Phase c is rotated by $+120°$. The circuit equations are linear, so rotating every quantity by the same angle changes nothing. Solve phase a and you have the other two.
2. **The neutral carries no current.** The three phase currents add to zero, so no current flows in the neutral or the earth. Nothing drops voltage there, so each phase sees the neutral at exactly 0 V. The phase a equations then contain only phase a quantities.

**Power check.** Use the size of the complex power, $\lvert S \rvert$, with $V$ and $I$ as RMS values and $I$ the line current.

1. One phase carries:

$$|S_{1\phi}| = V_{LN} I$$

2. The three phases carry the same power each, so the total is three times larger:

$$|S_{3\phi}| = 3 V_{LN} I$$

3. Write this in terms of the quoted line-to-line voltage. Substitute $V_{LN} = V_{LL}/\sqrt{3}$, and use $3/\sqrt{3} = \sqrt{3}$:

$$|S_{3\phi}| = 3 \cdot \frac{V_{LL}}{\sqrt{3}} \cdot I = \sqrt{3} V_{LL} I$$

Both forms give the same number. Engineers often use $\sqrt{3} V_{LL} I$, because $V_{LL}$ is the voltage they are given. With the power factor, the real power is $P_{3\phi} = \sqrt{3} V_{LL} I \cos\varphi$.

**Example.** A 400 V feeder carries a line current of 10 A.

- One phase: $V_{LN} = 400/\sqrt{3} = 230.9$ V, so $\lvert S_{1\phi} \rvert = 230.9 \times 10 = 2.31$ kVA.
- Three phases: $3 \times 2.31 = 6.93$ kVA.
- From the quoted voltage: $\sqrt{3} \times 400 \times 10 = 6.93$ kVA. The same result.

So the model calculates one phase, 2.31 kVA, and the real system carries three times that.

**Positive-sequence impedance.** The three wires sit close together, so the magnetic field of each wire affects the others. The per-phase impedance on a line data sheet already includes this effect. It is called the **positive-sequence impedance**. Use it as it is.


## 2. Per-unit system

Per-unit is a change of units. Each quantity is divided by a base value that we choose, so every quantity in the model has no units:

$$\text{value in per-unit} = \frac{\text{actual value}}{\text{base value}}$$

For example, a bus at 10.8 kV on an 11 kV network is at $10.8 / 11 = 0.982$ pu.

### The two bases we choose

**Rule 1: power.** $S_{base}$ is one value for the whole network, in MVA, counted for all three phases. 100 MVA is a common choice for transmission.

$$\boxed{S_{3\phi} = S_{pu} S_{base}}$$

**Rule 2: voltage.** $V_{base}$ is one value for each voltage level, in kV, line-to-line. Use the nominal voltage of that level: 132 kV, 11 kV or 0.4 kV. The model uses line-to-neutral voltages (section 1), so:

$$\boxed{V_{LN} = V_{pu} \frac{V_{base}}{\sqrt{3}}}$$

$S_{base}$ and $V_{base}$ are real numbers. So a per-unit value has the same angle as the actual value: only the size changes.

Everything else follows from these two rules.

### Current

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


### Impedance
V_LN = Z I => Z = V_LN / I

V_LN = V_pu * V_base / sqrt(3)
I = I_pu I_base

Z = V_pu * V_base / I_pu I_base sqrt(3)

Z = V_pu / I_pu * V_base / I_base sqrt(3)

So Z_base = V_base / I_base sqrt(3) and Z_pu =  V_pu / I_pu 

### To cover next

- Impedance: start from $V_{LN} = Z I$ and substitute the bases. What is $Z_{base}$? Does a $\sqrt{3}$ survive?
- Admittance: what is $Y_{base}$?
- Do Ybus and the P and Q equations change in per-unit?
- Worked example: an 11 kV line of $2 + j4$ Ω and a load of 3 MW and 1 Mvar, on 100 MVA
- A transformer at its nominal ratio, with $V_{base}$ on each side equal to its rated voltage. What ratio is left in per-unit?
- Nameplate impedances, for example "10% on 50 MVA": how to move them to the system base
- Why voltages near 1.0 make errors easy to see, and the LV trap (a 0.1 Ω cable at 400 V on 100 MVA)
- Converting the results back to kV, MW and A

## 3. Lines: the pi model

To cover:

- Which parts of a real line give R, X and capacitance
- How the pi model places each part between the two buses and ground
- Line data in ohms and farads per km, times the length
- When the capacitance matters (long lines, cables) and when it can be ignored
- What the pi model adds to Ybus

## 4. Shunts

To cover:

- A shunt is a branch from a bus to ground. What is the voltage at ground?
- So what does a shunt add to KCL, and to Ybus?
- Examples: capacitor banks, reactors, line capacitance

## 5. Transformers

To cover:

- Star and delta windings: what voltage each winding sees
- Vector groups (for example Dyn11) and the 30° phase shift
- Why parallel transformers need matching vector groups
- Phase-shifting transformers: adjust the angle to steer power flow
- The ideal transformer: voltage ratio and current ratio
- The series impedance, from the nameplate data
- Off-nominal tap ratio and phase shift
- The transformer as a pi model, and its Ybus entries
- What per-unit does to it

## 6. Conventions in the field

To cover:

- Quoted voltages: RMS and line-to-line (11 kV, 400 V, 230 V)
- Quoted power: the total of all three phases (MW, Mvar)
- Insulation ratings: in kV peak
- Load sign: data tables enter loads as positive consumption, but the equations use injections
