#!/usr/bin/env python3
"""CHRONOS 017. Python 3 standard library. Run: python research/scripts/round017_charged_vaidya.py"""
import math, json, sys
qs=(0.3,0.7,0.9); epss=(0.001,0.01,0.05); vs=(0,1,5,10,20); tau=5
rows=[]
for q in qs:
 for epsilon in epss:
  for v in vs:
   m=1+epsilon*(-math.expm1(-v/tau)); mdot=epsilon/tau*math.exp(-v/tau)
   rp=m+math.sqrt(m*m-q*q); rm=q*q/rp
   rprobe=(1-math.sqrt(1-q*q))/2
   K=48*m*m/rprobe**6-96*m*q*q/rprobe**7+56*q**4/rprobe**8
   rows.append(dict(q=q,epsilon=epsilon,v=v,m=m,dm_dv=mdot,r_plus=rp,r_minus=rm,r_probe=rprobe,T_vv_null_dust=mdot/(4*math.pi*rprobe**2),K_at_probe=K))
assert len(rows)==45 and all(math.isfinite(z['K_at_probe']) for z in rows)
assert all(z['dm_dv']>0 and z['r_plus']>z['r_minus']>0 for z in rows)
assert all(rows[i]['m']<=rows[i+1]['m'] and rows[i]['r_minus']>=rows[i+1]['r_minus'] for i in range(45) if i%5!=4)
assert all(abs(z['m']-1)<1e-14 for z in rows if z['v']==0)
assert all(math.isclose(z['K_at_probe'],48/z['r_probe']**6-96*z['q']**2/z['r_probe']**7+56*z['q']**4/z['r_probe']**8,rel_tol=1e-12) for z in rows if z['v']==0)
print(json.dumps({'points':len(rows),'rows':rows,'checks':'7/7 passed'},indent=2))
