#!/usr/bin/env python3
"""CHRONOS 021 exact exterior RN double-null constraint benchmark; no evolution."""
import math,json,platform
rows=[]
for q in (0,.3,.6,.9,.99):
 for s in (1.05,1.2,1.5,2,4,10):
  r=s*(1+math.sqrt(1-q*q)); f=1-2/r+q*q/r**2; fp=2/r**2-2*q*q/r**3
  ru=-f/2;rv=f/2;su=-fp/4;sv=fp/4;ruu=f*fp/4;rvv=ruu;ruv=-ruu
  rhs=-f/(4*r)-ru*rv/r+f*q*q/(4*r**3)
  mass=r/2*(1+4*ru*rv/f)+q*q/(2*r)
  rows.append(dict(q=q,r_over_rplus=s,r=r,f=f,constraint_u=ruu-2*su*ru,
   constraint_v=rvv-2*sv*rv,mixed_residual=ruv-rhs,charged_mass=mass,mass_error=mass-1))
keys=('constraint_u','constraint_v','mixed_residual','mass_error')
maximum={k:max(abs(x[k]) for x in rows) for k in keys}
assert len(rows)==30 and all(x['f']>0 for x in rows)
assert all(v<1e-12 for v in maximum.values())
print(json.dumps({'python':platform.python_version(),'samples':len(rows),'maxima':maximum},indent=2))
