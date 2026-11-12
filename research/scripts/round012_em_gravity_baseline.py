#!/usr/bin/env python3
"""CHRONOS 012 -- electromagnetic gravity baseline (SI).
Numerical theoretical calculation only; no measurements, spacetime solution or CTC.
Run: python research/scripts/round012_em_gravity_baseline.py
"""
import math
G=6.67430e-11
C=299792458
MU0=1.25663706127e-6
NEC=9.63e42
fields=(0.001,0.01,0.1,1.0,10.0)
results=[]
for B in fields:
    u=B**2/(2*MU0)
    rho=u/C**2
    source=8*math.pi*G*u/C**4
    results.append((B,u,rho,source,u/NEC))
    print(f"{B:.3g} T | {u:.9e} J/m^3 | {rho:.9e} kg/m^3 | {source:.9e} m^-2 | ratio={u/NEC:.9e}")
assert all(row[1]>0 for row in results)
assert all(x[1]<y[1] for x,y in zip(results,results[1:]))
assert math.isclose(results[3][1]/results[2][1],100,rel_tol=1e-12)
assert math.isclose(results[-1][1],3.978873578e7,rel_tol=1e-9)
print("Four numerical checks passed. No physical test or CTC has been performed.")
