#!/usr/bin/env python3
"""CHRONOS 005: Israel thin-shell Schwarzschild junction; standard-library-only."""
import math, json
c=299792458.0; G=6.67430e-11; solar_mass=1.98847e30
rs=2*G*solar_mass/c**2
xs=[1.01,1.1,1.25,1.49,1.5,1.51,2,3,5,10]
etas=[-1,0,0.5,1,2]
rows=[]
for x in xs:
    f=1-1/x
    S=-math.sqrt(f)/(2*math.pi*x)
    P=(1-1/(2*x))/(4*math.pi*x*math.sqrt(f))
    for eta in etas:
        vpp=-2/x**3-8*math.pi**2*((S+2*P)**2+2*S*(S+P)*(1+2*eta))
        rows.append(dict(x=x,eta=eta,nec=S+P,nec_pass=(S+P)>=-1e-14,
                         sigma=S,p=P,Vpp=vpp,stable=vpp>0))
assert len(rows)==50
assert sum(r["nec_pass"] for r in rows)==20
assert sum(r["stable"] for r in rows)==3
assert all(r["sigma"]<0 for r in rows)
assert abs(next(r["nec"] for r in rows if r["x"]==1.5))<1e-12
print(json.dumps({"rs_m":rs,"cases":len(rows),"NEC_nonnegative":20,"radial_stable":3,"rows":rows},indent=2))
