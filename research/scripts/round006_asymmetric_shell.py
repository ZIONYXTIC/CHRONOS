#!/usr/bin/env python3
"""CHRONOS 006: asymmetric Schwarzschild Israel junction (standard library only)."""
import math, json
xs=[1.05,1.1,1.25,1.5,2,3,5,10]
qs=[0.25,0.5,0.75,1]
rows=[]
for q in qs:
    for x in xs:
        f1=1-1/x; f2=1-q/x
        S=-(math.sqrt(f1)+math.sqrt(f2))/(4*math.pi*x)
        P=((1-1/(2*x))/math.sqrt(f1)+(1-q/(2*x))/math.sqrt(f2))/(8*math.pi*x)
        h=1e-5*x
        def sigma(z):
            return -(math.sqrt(1-1/z)+math.sqrt(1-q/z))/(4*math.pi*z)
        residual=x*(sigma(x+h)-sigma(x-h))/(2*h)+2*(S+P)
        rows.append(dict(q=q,x=x,S=S,P=P,NEC=S+P,NEC_pass=S+P>=-1e-12,conservation_residual=residual))
assert len(rows)==32
assert all(r["S"]<0 for r in rows)
assert sum(r["NEC_pass"] for r in rows)==11
assert max(abs(r["conservation_residual"]) for r in rows)<1e-7
assert abs(next(r["NEC"] for r in rows if r["q"]==1 and r["x"]==1.5))<1e-12
print(json.dumps({"cases":len(rows),"NEC_nonnegative":11,"max_conservation_residual":max(abs(r["conservation_residual"]) for r in rows),"rows":rows},indent=2))
