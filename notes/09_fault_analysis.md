# Fault analysis

What happens to currents and voltages when a short circuit occurs. Power flow finds the normal operating point. Fault analysis finds the currents that protection and switchgear must handle.

It uses the one-phase model in [03_balanced_three_phase.md](03_balanced_three_phase.md), the per-unit system in [04_per_unit.md](04_per_unit.md), and Ybus from [02_power_flow_equations.md](02_power_flow_equations.md).

## 1. Types of fault

To cover:

- Three-phase, line-to-earth, line-to-line, and line-to-line-to-earth
- Which are most common, and which give the largest current?
- Which types keep the system balanced?

## 2. What power flow does not have

To cover:

- What sets the fault current: the source, or the network impedance?
- Generator internal impedance: subtransient, transient and synchronous reactance. Which one for which time after the fault?
- Why loads are usually ignored

## 3. Balanced three-phase fault

To cover:

- Which Ybus, and what is added to it?
- How to find the fault current at one bus
- How to find the voltages at the other buses during the fault
- Fault level in MVA, and what it says about a bus

## 4. Symmetrical components

To cover:

- Splitting an unbalanced set of three phasors into positive, negative and zero sequence
- Why each sequence has its own network and its own Ybus
- Which equipment has a different impedance in each sequence

## 5. The zero-sequence network

To cover:

- Why zero-sequence current needs a path to earth
- How the transformer vector group and neutral earthing change this path (link to [07_transformers.md](07_transformers.md))

## 6. Unbalanced faults

To cover:

- How the sequence networks connect for each fault type
- Line-to-earth fault current, and how it compares with a three-phase fault

## 7. Checking

To cover:

- pandapower short-circuit calculation (IEC 60909) and how it differs from the simple method
