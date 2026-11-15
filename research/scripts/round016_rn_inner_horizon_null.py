#!/usr/bin/env python3
"""CHRONOS 016: exact RN fixed-background outgoing null coordinate diagnostic.
Run: python3 research/scripts/round016_rn_inner_horizon_null.py
"""
import math,sys
qs=[0.3,0.5,0.7,0.9,0.99]
eps=[1e-2,1e-3,1e-4,1e-5]
for q in qs:
    d=math.sqrt(1-q*q); rm=1-d; rp=1+d; km=(rp-rm)/(2*rm*rm)
    def K(r): return 48/r**6-96*q*q/r**7+56*q**4/r**8
    def rstar(r):
        return r+rp**2/(rp-rm)*math.log(abs(r-rp))-rm**2/(rp-rm)*math.log(abs(r-rm))
    rows=[(rm*(1+e),2*rstar(rm*(1+e))) for e in eps]
    dv=rows[-1][1]-rows[0][1]; leading=math.log(eps[0]/eps[-1])/km
    assert all(1-2/r+q*q/r**2<0 for r,v in rows)
    assert all(b[1]>a[1] for a,b in zip(rows,rows[1:]))
    assert math.isfinite(K(rm))
    assert abs(dv/leading-1)<0.1
    assert math.isclose(rm*rp,q*q,rel_tol=1e-12)
    print(f"q={q:.2f} r-={rm:.9f} kappa-={km:.9f} K(r-)={K(rm):.9g} delta_v={dv:.9f} leading={leading:.9f} ratio={dv/leading:.9f}")
print("Five families of checks passed; 20 numerical evaluations. No dynamic Einstein equations solved.")
