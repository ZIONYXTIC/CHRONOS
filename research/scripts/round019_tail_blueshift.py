#!/usr/bin/env python3
"""CHRONOS 019: fixed-background tail vs blueshift diagnostic, no Einstein evolution."""
import json, math, platform
qs=[0.5,0.7,0.9,0.99]; ps=[2,4,8]; vs=[10,20,40,80,160,320]
rows=[]
for q in qs:
 s=math.sqrt(1-q*q); rm=1-s; k=s/(rm*rm)
 for p in ps:
  for v in vs:
   rows.append(dict(q=q,p=p,v=v,r_minus=rm,kappa=k,
     log_amplification=k*v-p*math.log1p(v),
     instantaneous_log_slope=k-p/(1+v)))
checks={
 "count":len(rows)==72,
 "kappa_positive":all(x["kappa"]>0 for x in rows),
 "log_formula":all(math.isclose(x["log_amplification"],x["kappa"]*x["v"]-x["p"]*math.log1p(x["v"]),rel_tol=1e-12,abs_tol=1e-12) for x in rows),
 "late_slope_positive":all(x["instantaneous_log_slope"]>0 for x in rows if x["v"]>x["p"]/x["kappa"]-1),
 "kappa_decreases_with_q":all(math.sqrt(1-qs[i]**2)/(1-math.sqrt(1-qs[i]**2))**2 > math.sqrt(1-qs[i+1]**2)/(1-math.sqrt(1-qs[i+1]**2))**2 for i in range(3))
}
assert all(checks.values()), checks
print(json.dumps({"python":platform.python_version(),"checks":checks,
 "positive_logA":sum(x["log_amplification"]>0 for x in rows),
 "positive_slope":sum(x["instantaneous_log_slope"]>0 for x in rows),"rows":rows},indent=2))
