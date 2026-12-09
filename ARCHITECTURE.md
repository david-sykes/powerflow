# Code architecture

The decisions behind the structure of the `powerflow` package. Change this file when a decision changes.

David writes all the code by hand, including the pandapower comparisons. Claude reviews it, and writes only the demos and diagrams.

## 1. Scope

- **Balanced three-phase networks only.** The model is the one-phase (positive-sequence) equivalent from [notes/03](notes/03_balanced_three_phase.md).
- **Single-phase networks are not supported.** The three-phase assumption is in the per-unit conversion only: $S_{base}$ is a three-phase total, $V_{base}$ is line-to-line, and $I_{base} = S_{base}/(\sqrt{3} V_{base})$. The solvers work in per-unit and never see it.
- **Unbalanced three-phase is a later, separate model.** Each bus then has three voltages, and Ybus is 3n × 3n. It gets its own build step. The solver loop can stay almost the same.
- **Fault analysis is separate.** It needs more data (generator impedances, sequence networks). See [notes/09](notes/09_fault_analysis.md).
- **No dynamics.** Transient stability and harmonics are out of scope.

## 2. Layout

```
powerflow/                 repo root
    powerflow/             the package
        __init__.py        re-exports the public names
        ...                modules, split along the layers below
    examples/              small networks that use the package
    tests/                 pytest tests
    notes/                 the maths
```

Start with few modules. Split a module when it gets long (about 500 lines), along the layers in section 4. The names in `__init__.py` stay the same after a split, so the examples do not change.

`uv sync` installs the package in the uv environment in editable mode (`[build-system]` in `pyproject.toml`). So `examples/` and `tests/` can import it, and they see code changes at once.

## 3. Dependencies

- **Runtime: `numpy` only.** Ybus, the Jacobian and the bus vectors are numpy arrays, with complex numbers where needed. Time-varying values are 1D numpy arrays.
- **No pandas.** Results are numpy arrays on the objects. A user can make a DataFrame from them if they want one.
- **Dev only:** `pandapower` (checking), `matplotlib`, `schemdraw` and `plotly` (diagrams and plots).
- Sparse matrices (`scipy.sparse`) only if large networks get slow. A dense Ybus is fine up to a few hundred buses.

## 4. Three layers

```
1. Model      Network, Bus, Line, Load, ExternalGrid ...
              Real units (kV, MW, Ω). No maths.
                      │
                      ▼  build
2. Arrays     Bus index, Ybus, specified P and Q, bus types, V setpoints.
              Per-unit only. No objects.
                      │
                      ▼
3. Analyses   AC power flow, DC power flow, later contingency, faults, ...
              Functions on arrays. They know nothing about Bus or Line.
                      │
                      ▼
   Results    Converted back to real units and stored on the objects.
```

Rules:

- **The network has no mode.** AC and DC power flow are two functions that take the same network. A new analysis is a new function, and the model does not change.
- **A component touches layers 1 and 2 only.** A new component is a new class plus its contribution to the arrays in the build step. The analyses do not change.
- **Each layer can be tested alone.** Check Ybus by hand without a solver. Test a solver with a hand-made Ybus.
- **Per-unit conversion happens in one place,** the build step. Results are converted back in one place.
- **No base classes or abstractions until two things need them.**

## 5. Timesteps

The same method as [microgrid](https://github.com/david-sykes/microgrid):

- `Network` holds the timesteps. The default is one timestep.
- Static values (line R and X) are numbers. Values that change with time (load P and Q, setpoints) are arrays with one value per timestep. A number given for a time-varying value becomes an array of that number.
- The build step makes:
  - a **static part**, built once: bus index, bus types, Ybus;
  - a **time-varying part**: specified P, Q and V setpoints, with shape (timesteps, buses).
- A solver solves **one timestep**. A loop calls it for each timestep, and starts each one from the previous answer (warm start).
- Results are arrays on the objects, one value per timestep.

Limit: Ybus is static, so the network topology cannot change between timesteps. Contingency analysis removes branches inside its own function.

## 6. Bus types

The devices on a bus set its type:

- A bus with an external grid is the slack bus.
- A bus with a voltage-controlling generator is a PV bus.
- Every other bus is a PQ bus.

Loads and generators can share a bus: the specified P is the sum of all injections. Two voltage setpoints on one bus is an error.

## 7. Testing

- Run the tests with `uv run pytest`.
- Compare results with pandapower. `tests/test_two_bus.py` is an example of how to build and solve a network in pandapower.
- Add unit tests for single functions, with answers worked out by hand.

## 8. Build order

1. Model classes: `Network`, `Bus`, `Line` (R and X only), `Load`, `ExternalGrid`
2. Build step: bus index, per-unit conversion, Ybus
3. P and Q from V and Ybus
4. AC power flow: Newton-Raphson, finite-difference Jacobian, two-bus case against pandapower
5. Meshed and radial cases, analytic Jacobian
6. Components, one feature at a time: PV generators (then Q limits), line capacitance, shunts, transformers
7. IEEE 9, 14 and 30-bus cases
8. Timesteps loop
9. DC power flow, then the other analyses in the README
