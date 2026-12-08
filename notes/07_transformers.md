# Transformers

How a transformer becomes entries in Ybus ([02_power_flow_equations.md](02_power_flow_equations.md)). It uses the three-phase model in [03_balanced_three_phase.md](03_balanced_three_phase.md) and the per-unit system in [04_per_unit.md](04_per_unit.md).

To cover:

- Star and delta windings: what voltage each winding sees
- Vector groups (for example Dyn11) and the 30° phase shift
- Why parallel transformers need matching vector groups
- Phase-shifting transformers: adjust the angle to steer power flow
- The ideal transformer: voltage ratio and current ratio
- The series impedance, from the nameplate data
- Off-nominal tap ratio and phase shift
- The transformer as a pi model, and its Ybus entries
- A transformer at its nominal ratio in per-unit. Use an ideal 132/11 kV transformer (ratio 12), with $V_{base}$ = 132 kV on one side and 11 kV on the other
  1. In real units: if the 132 kV side is at 130 kV, what is the 11 kV side at? Convert both to pu
  2. Do the same for current. How do $I_{base}$ on the two sides compare?
  3. An impedance moved across a transformer changes by the ratio squared. Does its pu value change?
  4. So what ratio is left in per-unit?
- Nameplate impedance: convert it to the system base with the method in [04_per_unit.md](04_per_unit.md)
