#!/usr/bin/env python3
"""CHRONOS 015: fixed-background Kerr-Newman inner-horizon blueshift surrogate.
Not a physical mass-inflation evolution. Python 3 stdlib only.
"""
import math
pairs=[[0,0.5],[0.3,0.5],[0.7,0.5],[0.95,0.2],[0.5,0.85],[0.7,0.7],[0.3,0.9],[0.8,0.55]]
times=[0,1,5,10,20,40]
results=[]
for a,q in pairs:
    d=1-a*a-q*q
    assert d>0
    s=math.sqrt(d)
    rp,rm=1+s,1-s
    k=(rp-rm)/(2*(rm*rm+a*a))
    for v in times:
        results.append((a,q,rm,rp,k,v,k*v,math.exp(k*v)))
        print(f"a={a:.3f} q={q:.3f} v={v:.1f} r-={rm:.9g} r+={rp:.9g} k={k:.9g} logA={k*v:.9g} A={math.exp(k*v):.9g}")
assert len(results)==48
assert all(x[3]>x[2] and x[4]>0 for x in results)
assert all(results[i*6][7]==1.0 for i in range(8))
assert all(results[i*6+j][6]>results[i*6+j-1][6] for i in range(8) for j in range(1,6))
assert math.isclose(results[0][4],math.sqrt(.75)/(1-math.sqrt(.75))**2,rel_tol=1e-12)
print("Checks passed; no perturbation equations or quantum effects solved.")
