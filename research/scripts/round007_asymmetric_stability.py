#!/usr/bin/env python3
"""CHRONOS 007: reproducible radial linear stability, Python standard library."""
import math,json
qs=[0.25,0.5,0.75,1.0]
xs=[1.05,1.1,1.25,1.5,2.0,3.0,5.0,10.0]
etas=[-2.0,-1.0,0.0,0.5,1.0,2.0]
rows=[]
for q in qs:
 for x in xs:
  for eta in etas:
   f1=1-1/x; f2=1-q/x
   A=math.sqrt(f1); B=math.sqrt(f2)
   S=-(A+B)/(4*math.pi*x)
   P=((1-1/(2*x))/A+(1-q/(2*x))/B)/(8*math.pi*x)
   m=-(A+B); mp=4*math.pi*(-S-2*P)
   mpp=8*math.pi*(1+2*eta)*(S+P)/x
   fb=1-(1+q)/(2*x); fbp=(1+q)/(2*x*x); fbpp=-(1+q)/x**3
   d=(q-1)/x; dp=-d/x; dpp=2*d/x**2
   V=fb-m*m/4-d*d/(4*m*m)
   Vp=fbp-m*mp/2-d*dp/(2*m*m)+d*d*mp/(2*m**3)
   Vpp=fbpp-(mp*mp+m*mpp)/2-(dp*dp+d*dpp)/(2*m*m)+2*d*dp*mp/m**3+d*d*mpp/(2*m**3)-3*d*d*mp*mp/(2*m**4)
   rows.append(dict(q=q,x=x,eta=eta,S=S,P=P,NEC_tangential=S+P,V=V,Vprime=Vp,Vsecond=Vpp,stable_linear=Vpp>1e-10))
assert len(rows)==192
assert all(r["S"]<0 for r in rows)
assert max(abs(r["V"]) for r in rows)<1e-12
assert max(abs(r["Vprime"]) for r in rows)<1e-12
assert sum(r["stable_linear"] for r in rows)==30
assert sum(r["stable_linear"] for r in rows if 0<=r["eta"]<=1)==0
print(json.dumps({"run_id":"2026-11-07-asymmetric-shell-linear-stability-007","cases":len(rows),"stable_count":30,"rows":rows},indent=2))
