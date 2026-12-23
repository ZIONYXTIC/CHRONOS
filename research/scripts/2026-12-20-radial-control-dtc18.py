import numpy as np,json,sys
r=.6594607811367337
# smooth radial perturbation in r^2, normalized to second derivative 2 alpha
def metric(x,z,a,d):
 q=np.exp(-x*x/4-4*z*z); A=6*x*x*np.exp(-x*x-z*z)
 f=(x*x-r*r)**2/(4*r*r)*np.exp(-(x*x-r*r)**2-4*z*z)
 N=np.exp(np.exp(-4*x*x-z*z/4)+d*z*z*q)
 E=np.exp(2*(q*(1+d*z*z)+a*f))
 return np.array([[-N*N,N*N*A],[N*N*A,x*x*E-N*N*A*A]]),E
G,E=metric(r,0,0,0); F=-G[1,1]; p=G@np.array([0,-1/np.sqrt(F)])
def V(x,z,a,d): return p@np.linalg.solve(metric(x,z,a,d)[0],p)
rows=[]
for a in [-4,-2,-1,0,1,2,4]:
 for d in [-4,-2,0,2]:
  vals=[]
  for h in [.002,.001,.0005]:
   v=V(r,0,a,d); vals.append([-(V(r+h,0,a,d)-2*v+V(r-h,0,a,d))/(2*E*h*h),-(V(r,h,a,d)-2*v+V(r,-h,a,d))/(2*E*h*h)])
  rows.append(dict(alpha=a,delta=d,lambda2=vals,stable=bool(max(vals[-1])<0)))
base=next(x for x in rows if x['alpha']==x['delta']==0)['lambda2'][-1][0]
# delta F_rr=-4 alpha r² E; inverse metric Hessian difference gives delta lambda²=2 alpha r²/F
err=max(abs(x['lambda2'][-1][0]-base-2*x['alpha']*r*r/F) for x in rows)
out=dict(date='2026-12-20',python=sys.version,numpy=np.__version__,r=r,F=F,E=E,rows=rows,analytic_radial_error=err,max_fine_difference=max(np.max(np.abs(np.subtract(x['lambda2'][-1],x['lambda2'][-2]))) for x in rows))
print(json.dumps(out,indent=2))
