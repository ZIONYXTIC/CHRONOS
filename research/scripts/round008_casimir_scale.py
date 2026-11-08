#!/usr/bin/env python3
"""CHRONOS 008: dimensional scale comparison only; not a semiclassical solution."""
import math, json
c=299792458.0; G=6.67430e-11; hbar=1.054571817e-34
radii=[1e-6,1e-3,1,1e3,1e6]
separations=[1e-9,1e-8,1e-7,1e-6,1e-5,1e-4]
rows=[]
for r in radii:
    nec=c**4/(4*math.pi*G*r*r)
    for d in separations:
        cas=math.pi**2*hbar*c/(720*d**4)
        rows.append(dict(r0_m=r,d_m=d,required_radial_nec_magnitude_J_m3=nec,
                         ideal_casimir_energy_magnitude_J_m3=cas,
                         dimensional_magnitude_ratio=cas/nec))
assert len(rows)==30
assert all(row["dimensional_magnitude_ratio"]<1 for row in rows)
print(json.dumps({"run_id":"2026-11-08-casimir-nec-scale-008","n":len(rows),
                  "min_ratio":min(x["dimensional_magnitude_ratio"] for x in rows),
                  "max_ratio":max(x["dimensional_magnitude_ratio"] for x in rows),
                  "results":rows},indent=2))
