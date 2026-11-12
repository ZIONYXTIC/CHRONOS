#!/usr/bin/env python3
"""CHRONOS 013. Reissner-Nordstrom analytical metric sampled numerically.
Units G=c=4*pi*epsilon0=M=1. No physical measurements or CTC demonstration.
"""
import json, math, platform
qs=[0,0.5,0.9,1.0,1.1]
rs=[0.1,0.5,1.0,2.0,3.0]
rows=[]
for q in qs:
    for r in rs:
        f=1-2/r+q*q/r**2
        K=8*(6*r*r-12*q*q*r+7*q**4)/r**8
        rows.append(dict(q=q,r=r,f=f,g_phiphi_equator=r*r,
                         em_null_contraction_scale=q*q/r**4,
                         K=K,static_t_timelike=f>0))
horizons=[dict(q=q,r_plus=1+math.sqrt(1-q*q) if q<=1 else None,
               r_minus=1-math.sqrt(1-q*q) if q<=1 else None) for q in qs]
assert len(rows)==25
assert all(x['g_phiphi_equator']>0 for x in rows)
assert all(x['em_null_contraction_scale']>=0 for x in rows)
assert all(x['K']>=0 for x in rows)
assert math.isclose(next(x['K'] for x in rows if x['q']==0 and x['r']==2),48/2**6)
assert math.isclose(next(x['f'] for x in rows if x['q']==1 and x['r']==1),0,abs_tol=1e-12)
print("Python",platform.python_version(),"25 configurations, 5 checks passed")
for h in horizons: print("horizons",h)
print("static Killing timelike",sum(x['static_t_timelike'] for x in rows))
print("positive NEC proxy",sum(x['em_null_contraction_scale']>0 for x in rows))
print("negative g_phi_phi",sum(x['g_phiphi_equator']<0 for x in rows))
print(json.dumps(rows,indent=2))
