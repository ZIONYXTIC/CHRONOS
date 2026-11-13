#!/usr/bin/env python3
"""CHRONOS 014: Kerr-Newman equatorial azimuthal CTC diagnostic; Python 3 stdlib."""
import math, json
A=[0,.3,.7,.95,1.1]; Q=[0,.3,.7,.95,1.1]; R=[-2,-1,-.5,-.1,.1,.5,1,2]
rows=[]
for a in A:
 for q in Q:
  for r in R:
   d=1-a*a-q*q; sigma=r*r; Delta=sigma-2*r+a*a+q*q
   gphi=sigma+a*a+(2*r-q*q)*a*a/sigma
   gtt=-(1-(2*r-q*q)/sigma); gtphi=-(2*r-q*q)*a/sigma
   det=gtt*gphi-gtphi*gtphi
   rows.append(dict(a=a,q=q,r=r,delta=Delta,gphiphi=gphi,gtt=gtt,determinant=det,det_residual=det+Delta,horizon_outer=1+math.sqrt(d) if d>=0 else None,horizon_inner=1-math.sqrt(d) if d>=0 else None,azimuthal_ctc=gphi<0))
ctcs=[x for x in rows if x["azimuthal_ctc"]]
positive=[x for x in ctcs if x["r"]>0]
assert len(rows)==200 and len(ctcs)==61 and len(positive)==12
assert sum(x["r"]<0 for x in ctcs)==49
assert sum(x["horizon_inner"] is not None for x in positive)==3
assert max(abs(x["det_residual"]) for x in rows)<1e-9
assert all(x["horizon_inner"] is None or x["r"]<x["horizon_inner"] for x in positive)
print(json.dumps({"cases":len(rows),"azimuthal_ctc":len(ctcs),"positive_r_ctc":len(positive),"negative_r_ctc":49,"subextremal_positive_r_ctc":3,"max_det_residual":max(abs(x["det_residual"]) for x in rows)},indent=2))
