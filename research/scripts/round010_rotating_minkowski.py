#!/usr/bin/env python3
"""CHRONOS 010 — rotating coordinates of flat Minkowski (Python 3, stdlib)."""
import json
from math import sqrt
OMEGAS = [0, .1, .5, 1, 2]
RADII = [.25, .5, 1, 2, 4, 8, 16]
def calculate():
    rows = []
    for omega in OMEGAS:
        for r in RADII:
            gtt = -1 + omega**2 * r**2
            gtp = omega * r**2
            gpp = r**2
            disc = gtp**2 - gtt*gpp
            roots = [(-gtp-sqrt(disc))/gpp, (-gtp+sqrt(disc))/gpp]
            expected = [-omega-1/r, -omega+1/r]
            error = max(abs(a-b) for a,b in zip(roots, expected))
            assert gpp > 0 and disc >= 0 and error < 1e-12
            rows.append({"omega_inv_length":omega,"radius_length":r,
                         "g_tt":gtt,"g_tphi":gtp,"g_phiphi":gpp,
                         "angular_null_velocities":roots,
                         "analytic_null_velocities":expected,
                         "roots_max_abs_error":error})
    return rows
if __name__ == "__main__":
    rows = calculate()
    result = {"configurations":len(rows),
              "gtt_positive":sum(x["g_tt"]>0 for x in rows),
              "gtt_zero":sum(x["g_tt"]==0 for x in rows),
              "gtt_negative":sum(x["g_tt"]<0 for x in rows),
              "closed_phi_circle_timelike":sum(x["g_phiphi"]<0 for x in rows),
              "max_null_root_absolute_error":max(x["roots_max_abs_error"] for x in rows)}
    assert result == {"configurations":35,"gtt_positive":13,"gtt_zero":3,
                      "gtt_negative":19,"closed_phi_circle_timelike":0,
                      "max_null_root_absolute_error":0.0}
    print(json.dumps(result, indent=2))
