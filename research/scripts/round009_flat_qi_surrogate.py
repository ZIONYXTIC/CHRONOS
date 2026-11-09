#!/usr/bin/env python3
"""CHRONOS 009: Minkowski QI SURROGATE, not curved-space QFT."""
import json,math,platform
c=299792458.;G=6.67430e-11;hbar=1.054571817e-34
radii=[1e-30,1e-25,1e-20,1e-15,1e-9,1e-3,1.,1e3]
epsilons=[0.1,0.01,0.001,0.0001]
rows=[]
for r in radii:
    rho=-(c**4)/(8*math.pi*G*r*r)
    for e in epsilons:
        tau=e*r/c
        bound=3*hbar/(32*math.pi**2*c**3*tau**4)
        ratio=abs(rho)/bound
        rows.append(dict(r0_m=r,epsilon=e,tau_s=tau,rho_at_throat_J_m3=rho,
                         qi_bound_abs_J_m3=bound,ratio_required_to_bound=ratio,
                         violates_flat_QI_surrogate=ratio>1))
assert len(rows)==32
assert sum(x["violates_flat_QI_surrogate"] for x in rows)==30
print(json.dumps(dict(run_id="2026-11-09-flat-qi-surrogate-009",python_version=platform.python_version(),results=rows),indent=2))
