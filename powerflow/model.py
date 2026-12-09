"""The network model.

Components in real units (kV, MW, Mvar, ohms).

Static values are numbers. Values that change with time are numpy arrays with one
value per timestep. A number given for a time-varying value becomes an array.
"""

import numpy as np


def as_series(value, n_timesteps: int) -> np.ndarray:
    """Return value as a float array of length n_timesteps.

    A number becomes an array of that number. An array must already have the right
    length, or raise ValueError.
    """
    raise NotImplementedError


class Network:
    """A balanced three-phase network.

    Args:
        name: a label.
        s_base_mva: the power base for the whole network (notes/04, section 1).
        timesteps: labels for the timesteps. Default: one timestep.

    Attributes to set:
        name, s_base_mva, timesteps
        buses, lines, loads, ext_grids: lists that each component adds itself to
    """

    def __init__(self, name: str, s_base_mva: float = 100.0, timesteps=None):
        raise NotImplementedError


class Bus:
    """A node with one voltage.

    Args:
        name: a label.
        network: the Network this bus belongs to. The bus adds itself to network.buses.
        v_base_kv: nominal line-to-line voltage of this bus's voltage level (notes/04).

    Attributes to set:
        name, network, v_base_kv
        loads, ext_grids: the devices connected here (each device adds itself)
        Results, filled by the solver, one value per timestep:
            vm_pu, va_deg
    """

    def __init__(self, name: str, network: Network, v_base_kv: float):
        raise NotImplementedError


class Line:
    """A line or cable between two buses. First version: series R + jX only.

    Args:
        name: a label.
        from_bus, to_bus: the two Bus objects. Both must have the same v_base_kv.
        r_ohm, x_ohm: total series resistance and reactance, per phase (positive sequence).

    Later: shunt capacitance (notes/06).
    """

    def __init__(self, name: str, from_bus: Bus, to_bus: Bus, r_ohm: float, x_ohm: float):
        raise NotImplementedError


class Load:
    """A load at a bus. P and Q are three-phase totals, positive for consumption.

    Args:
        name: a label.
        bus: the Bus it connects to. The load adds itself to bus.loads and network.loads.
        p_mw, q_mvar: a number, or an array with one value per timestep.
    """

    def __init__(self, name: str, bus: Bus, p_mw, q_mvar):
        raise NotImplementedError


class ExternalGrid:
    """The connection to a larger network. Its bus is the slack bus.

    Args:
        name: a label.
        bus: the Bus it connects to.
        vm_pu: voltage magnitude setpoint, per-unit.
        va_deg: voltage angle setpoint, degrees. Usually 0: the reference angle.

    Results, filled by the solver: p_mw, q_mvar (what the grid supplies), per timestep.
    """

    def __init__(self, name: str, bus: Bus, vm_pu: float = 1.0, va_deg: float = 0.0):
        raise NotImplementedError
