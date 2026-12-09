"""Example test: a two-bus network solved in pandapower.

Slack bus and one load, joined by an 11 kV line of 0.4 + j0.7 ohm.
"""

import numpy as np
import pandapower as pp


def test_two_bus_pandapower():
    net = pp.create_empty_network(sn_mva=100)
    b0 = pp.create_bus(net, vn_kv=11)
    b1 = pp.create_bus(net, vn_kv=11)
    pp.create_ext_grid(net, b0, vm_pu=1.0)
    pp.create_line_from_parameters(net, b0, b1, length_km=1, r_ohm_per_km=0.4, x_ohm_per_km=0.7,
                                   c_nf_per_km=0, max_i_ka=0.4)
    pp.create_load(net, b1, p_mw=3.0, q_mvar=1.0)

    pp.runpp(net, numba=False)

    vm = net.res_bus.vm_pu.values
    assert vm[0] == 1.0
    assert np.isclose(vm[1], 0.98394, atol=1e-5)
