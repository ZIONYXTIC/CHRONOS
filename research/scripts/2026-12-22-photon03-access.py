import numpy as np,json,platform,scipy
from scipy.optimize import brentq, minimize_scalar
from itertools import product
rows=[]
for a,L in product([2.5,3,6],[.5,1,2]):
 r=brentq(lambda x:2*a*x*(1-x*x)*np.exp(-x*x)-1,2**-.5,1); A=a*r*r*np.exp(-r*r); J=A-r; w=(1-r)/2
 for p,q in product([0,2,5,10,25],repeat=2):
  er=-2*a*np.exp(-r*r)*(1-5*r*r+2*r**4)/r-p; ez=2*A/(r*L*L)-q
  if max(er,ez)>=0: continue
  def V(x):
   u=(x-r)**2; b=np.exp(-u/(w*w-u)) if u<w*w else 0
   return (J-a*x*x*np.exp(-x*x))**2/x**2-np.exp(-p*u*b)
  maxima=[]
  for n in [1001,2001]:
   x=np.linspace(r,r+w,n); y=np.array([V(t) for t in x]); i=y.argmax(); maxima.append(float(y[i]))
  rows.append(dict(alpha=a,L=L,p=p,q=q,r=r,J=J,width=w,radial_mode=er,vertical_mode=ez,barrier=maxima[-1],grid_difference=abs(maxima[1]-maxima[0]),local_ratio=V(r+w/100)/(w/100)**2,expected=-er))
print(json.dumps(dict(date='2026-12-22',python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,rows=rows),indent=2))
