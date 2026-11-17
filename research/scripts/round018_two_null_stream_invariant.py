#!/usr/bin/env python3
"""CHRONOS 018: local two-null-stream stress invariant; not an Einstein solver."""
import math
rho=(0.0,1e-6,1e-4,1e-2)
boost=(1,10,100,1000)
rows=[]
for x in rho:
 for y in rho:
  for b in boost:
   value=2*x*y*b*b
   rows.append((x,y,b,value))
   print(f"{x:.6g},{y:.6g},{b},{value:.12g}")
assert len(rows)==64
assert all(z>=0 for _,_,_,z in rows)
assert all(z==0 for x,y,_,z in rows if x==0 or y==0)
assert math.isclose(next(z for x,y,b,z in rows if x==1e-4 and y==1e-2 and b==100),.02)
assert math.isclose(rows[-1][-1],200)
print("4 checks passed; no gravitational evolution or experimental evidence")
