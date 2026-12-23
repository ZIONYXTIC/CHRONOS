import numpy as np, scipy, json, platform
from scipy.optimize import brentq
from itertools import product
rows=[]
for a,L in product([2.5,3,6],[.5,1,2]):
 r=brentq(lambda r:2*a*r*(1-r*r)*np.exp(-r*r)-1,2**-.5,1)
 A=a*r*r*np.exp(-r*r); J=A-r; w=(1-r)/2
 arr=2*a*np.exp(-r*r)*(1-5*r*r+2*r**4)
 for p,q in product([0,2,5,10,25],[0,2,5,10,25]):
  def V(x,z):
   u=(x-r)**2+z*z
   b=np.exp(-u/(w*w-u)) if u<w*w else 0
   Q=.5*(p*(x-r)**2+q*z*z)*b
   return (J-a*x*x*np.exp(-x*x-z*z/L**2))**2/x**2-np.exp(-2*Q)
  eig=[-arr/r-p,2*A/(r*L*L)-q]
  errors=[]
  for h in [w/100,w/200]:
   num=[-(V(r+h,0)+V(r-h,0)-2*V(r,0))/(2*h*h),-(V(r,h)+V(r,-h)-2*V(r,0))/(2*h*h)]
   errors.append(max(abs(np.array(num)-eig)))
  rows.append(dict(alpha=a,L=L,r=r,p=p,q=q,width=w,return_ns=2*np.pi*(r-A)*.1/299792458*1e9,eigenvalues=eig,stable=bool(max(eig)<0),nec_witness=-a*(4+2/L**2)/np.e,errors=errors))
print(json.dumps(dict(date='2026-12-22',python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,rows=rows),indent=2))
