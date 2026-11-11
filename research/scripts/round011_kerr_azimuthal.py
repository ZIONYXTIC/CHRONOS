#!/usr/bin/env python3
"""CHRONOS 011: exact Kerr metric coefficient scan; Python 3 stdlib only."""
import json, math, platform
from pathlib import Path
spins = [0.2, 0.5, 0.9, 1.1]
radii = [-2., -1., -0.5, -0.1, 0.1, 0.5, 1., 2., 3.]
rows = []
for a in spins:
    for r in radii:
        gp = r*r + a*a + 2*a*a/r
        rp = 1 + math.sqrt(1-a*a) if a <= 1 else None
        rows.append(dict(a=a, r=r, delta=r*r-2*r+a*a,
            g_phi_phi=gp, g_tt=-(1-2/r), azimuthal_timelike=gp<0,
            positive_r_exterior=(r>rp if rp is not None else None),
            K=48/r**6))
assert len(rows) == 36
assert sum(x["azimuthal_timelike"] for x in rows) == 8
assert all(x["g_phi_phi"]>0 for x in rows if x["r"]>0)
assert all(x["r"]<0 for x in rows if x["azimuthal_timelike"])
print(json.dumps({"python":platform.python_version(),
    "cases":len(rows),"negative_gphiphi":sum(x["azimuthal_timelike"] for x in rows),
    "positive_r_negative_gphiphi":sum(x["r"]>0 and x["azimuthal_timelike"] for x in rows),
    "rows":rows},indent=2))
