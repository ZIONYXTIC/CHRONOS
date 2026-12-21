"""CHRONOS PHOTON-01: null geodesics in DTC-04, independent Christoffel integration.
Run: python 2026-12-21-photon-01.py > 2026-12-21-photon-01.json
Requires Python 3, NumPy, SciPy. No physical hardware or self-gravity simulation.
"""
import json, math, platform, hashlib, sys
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

C=299792458.0
G=6.67430e-11
R=0.1  # meters, illustrative scale only
AC=math.sqrt(2*math.e)
RM=math.sqrt((5-math.sqrt(17))/4)
ALPHAS=[0,1,1.6,2,AC,2.5,3,6]
LAMS=[0.5,1,2]
TOLS=[1e-9,1e-11]

def Ader(r,z,a,l):
    f=a*math.exp(-r*r-(z/l)**2)
    A=f*r*r
    Ar=2*f*r*(1-r*r)
    Az=-2*z*A/l**2
    Arr=2*f*(1-5*r*r+2*r**4)
    Azz=A*(4*z*z/l**4-2/l**2)
    return A,Ar,Az,Arr,Azz

def metric(r,z,a,l):
    A,Ar,Az,_,_=Ader(r,z,a,l)
    g=np.array([[-1,A,0,0],[A,r*r-A*A,0,0],[0,0,1,0],[0,0,0,1]],float)
    dg=np.zeros((4,4,4)) # dg[coordinate, row, col]
    for k,v in [(2,Ar),(3,Az)]:
        dg[k,0,1]=dg[k,1,0]=v
        dg[k,1,1]=(2*r if k==2 else 0)-2*A*v
    return g,dg

def gamma(r,z,a,l):
    g,dg=metric(r,z,a,l)
    Gi=np.linalg.inv(g)
    # Gamma[i,j,k]=1/2*g^{im}(d_j g_mk+d_k g_mj-d_m g_jk)
    tmp=dg.transpose(1,0,2)+dg.transpose(1,2,0)-dg
    return g,0.5*np.einsum('im,mjk->ijk',Gi,tmp)

def rhs(_,y,a,l):
    g,Ga=gamma(y[2],y[3],a,l)
    v=y[4:]
    return np.r_[v,-np.einsum('ijk,j,k->i',Ga,v,v)]

def integrate(r,a,l,tol,perturb=0., duration=None):
    rr=r+perturb
    A,*_=Ader(rr,0,a,l)
    # future unit Killing energy E=dt/ds-A*dphi/ds=1, null tangent
    y0=np.array([0,0,rr,0,1-A/rr,-1/rr,0,0],float)
    smax=duration if duration is not None else 2*math.pi*r*1.05
    sol=solve_ivp(rhs,(0,smax),y0,args=(a,l),method='DOP853',
                  rtol=tol,atol=tol*0.01,max_step=2*math.pi*r/128,
                  dense_output=True)
    # Separate root on dense interpolant: no circular-path constraint in ODE.
    hit=duration is None and sol.success and sol.y[1,-1]<=-2*math.pi
    end=brentq(lambda s:sol.sol(s)[1]+2*math.pi,0,sol.t[-1],xtol=1e-14) if hit else sol.t[-1]
    y=sol.sol(end)
    maxnull=maxE=maxJ=0.
    g0,_=metric(rr,0,a,l)
    j0=float((g0@y0[4:])[1])
    for s in np.linspace(0,end,129):
        p=sol.sol(s)
        g,_=metric(p[2],p[3],a,l)
        cov=g@p[4:]
        maxnull=max(maxnull,abs(float(p[4:]@cov)))
        maxE=max(maxE,abs(float(cov[0])+1))
        maxJ=max(maxJ,abs(float(cov[1])-j0))
    return dict(success=bool(sol.success),hit_turn=bool(hit),affine=float(end),
                dt=float(y[0]),dphi=float(y[1]),dr=float(y[2]-r),z=float(y[3]),
                null_residual=maxnull,killing_E_error=maxE,killing_J_error=maxJ,
                nfev=int(sol.nfev))

def roots(a):
    f=lambda r:Ader(r,0,a,1)[1]-1
    if f(RM)<0:return []
    return [('inner',brentq(f,1e-10,RM,xtol=1e-14)),
            ('outer',brentq(f,RM,1,xtol=1e-14))]

def ricci(r,z,a,l,h):
    # Independent finite differences of connection; only r,z derivatives nonzero.
    g,Ga=gamma(r,z,a,l)
    dGa=np.zeros((4,4,4,4))
    for k in (2,3):
        dp=h if k==2 else 0
        dz=h if k==3 else 0
        dGa[k]=(gamma(r+dp,z+dz,a,l)[1]-gamma(r-dp,z-dz,a,l)[1])/(2*h)
    Ric=np.zeros((4,4))
    for i in range(4):
        for j in range(4):
            Ric[i,j]=sum(dGa[k,k,i,j]-dGa[j,k,i,k]
                         +sum(Ga[k,k,m]*Ga[m,i,j]-Ga[k,j,m]*Ga[m,i,k] for m in range(4))
                         for k in range(4))
    A,*_=Ader(r,z,a,l)
    ks=[np.array([1+s*A/r,s/r,0,0]) for s in (-1,1)]
    return min(float(k@Ric@k) for k in ks)

def main():
    rows=[]; necs=[]
    for a in ALPHAS:
        for l in LAMS:
            exact=-abs(a)*(4+2/l**2)/math.e
            vals=[ricci(1,0,a,l,h) for h in [1e-3,5e-4,2.5e-4]]
            necs.append(dict(alpha=a,lambda_=l,exact_min_Rkk=exact,fd=vals,
                             fine_error=abs(vals[-1]-exact)))
            for branch,r in roots(a):
                A,Ar,Az,Arr,Azz=Ader(r,0,a,l)
                dt=2*math.pi*(r-A)
                radial=-Arr/r; vertical=-Azz/r
                # Hessian of fixed-momenta Hamiltonian V=(j-A)^2/r^2-1
                j=A-r
                def V(x,z):return ((j-Ader(x,z,a,l)[0])/x)**2-1
                h=1e-4
                hess=[-(V(r+h,0)-2*V(r,0)+V(r-h,0))/(2*h*h),
                      -(V(r,h)-2*V(r,0)+V(r,-h))/(2*h*h)]
                ints=[integrate(r,a,l,tol) for tol in TOLS]
                # Perturb only radius at fixed E=1 and local tangential null direction.
                # j differs from circular j by O(delta^2); compare short-time radial response.
                eps=1e-6; duration=min(0.25,0.1*2*math.pi*r)
                p=integrate(r,a,l,TOLS[-1],eps,duration)
                pred=math.cosh(math.sqrt(radial)*duration) if radial>=0 else math.cos(math.sqrt(-radial)*duration)
                rows.append(dict(alpha=a,lambda_=l,branch=branch,r=r,A=A,
                                 Ar_minus_one=Ar-1,dt_exact=dt,dt_seconds=dt*R/C,
                                 causal_class='past' if dt<-1e-10 else ('future' if dt>1e-10 else 'closed_null'),
                                 radial_lambda_squared=radial,vertical_lambda_squared=vertical,
                                 hessian_fd=hess,integrations=ints,
                                 perturbed_radial_ratio=p['dr']/eps,linear_prediction=pred,
                                 perturbation_duration=duration))
    sagnac=[]
    for radius in [.01,.1,1.]:
        for b in [0,.01,.5,.9]:
            Tplus=2*math.pi*radius/(C*(1-b))
            Tminus=2*math.pi*radius/(C*(1+b))
            proper=math.sqrt(1-b*b)
            sagnac.append(dict(radius_m=radius,beta=b,proper_plus_s=Tplus*proper,proper_minus_s=Tminus*proper,
                               difference_s=(Tplus-Tminus)*proper))
    energies=[dict(E_J=E,radius_m=r,mass_equivalent_kg=E/C**2,
                   compactness_surrogate=2*G*E/(C**4*r))
              for E in [1e-3,1,1e3,1e6] for r in [.01,.1,1]]
    # Rounding classification for exact critical value only, numerical counts not probabilities.
    err_dt=max(abs(x['integrations'][-1]['dt']-x['dt_exact']) for x in rows)
    err_radius=max(abs(x['integrations'][-1]['dr']) for x in rows)
    err_null=max(x['integrations'][-1]['null_residual'] for x in rows)
    err_hess=max(max(abs(x['hessian_fd'][i]-x[k]) for i,k in enumerate(['radial_lambda_squared','vertical_lambda_squared'])) for x in rows)
    err_pert=max(abs(x['perturbed_radial_ratio']-x['linear_prediction']) for x in rows)
    err_nec=max(x['fine_error'] for x in necs)
    checks=dict(roots=all(abs(x['Ar_minus_one'])<1e-11 for x in rows),
                all_full_turns=all(y['hit_turn'] and y['success'] for x in rows for y in x['integrations']),
                time_error=err_dt<1e-5,radius_error=err_radius<1e-5,null_constraint=err_null<1e-7,
                conserved_momenta=all(y['killing_E_error']<1e-7 and y['killing_J_error']<1e-7 for x in rows for y in x['integrations']),
                hessian=err_hess<1e-3,perturbation=err_pert<1e-3,
                NEC_fd=err_nec<1e-4,flat_NEC=all(abs(x['fd'][-1])<1e-8 for x in necs if x['alpha']==0),
                flat_return_positive=all(x['proper_plus_s']>0 and x['proper_minus_s']>0 for x in sagnac),
                vertical_instability=all(x['vertical_lambda_squared']>0 for x in rows))
    counts={k:sum(x['causal_class']==k for x in rows) for k in ['past','future','closed_null']}
    output=dict(id='2026-12-21-photon-01',date='2026-12-21',type='theoretical numerical test; no experimental evidence',
                software=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                repository_base='ZIONYXTIC/CHRONOS main',parameters=dict(R_m=R,c=C,G=G,alpha=ALPHAS,lambda_=LAMS,rtol=TOLS,alpha_critical=AC),
                summary=dict(geometry_pairs=len(necs),orbits=len(rows),class_counts=counts,geodesic_integrations=3*len(rows),
                             flat_guided_ring_controls=len(sagnac),energy_scale_cases=len(energies),
                             max_dt_error=err_dt,max_radial_error=err_radius,max_null_residual=err_null,max_hessian_error=err_hess,
                             max_short_radial_ratio_error=err_pert,max_NEC_fd_error=err_nec,
                             max_fine_killing_E_error=max(x['integrations'][-1]['killing_E_error'] for x in rows),
                             max_fine_killing_J_error=max(x['integrations'][-1]['killing_J_error'] for x in rows)),
                checks=checks,orbits=rows,NEC=necs,flat_rotating_ring=sagnac,energy_scale=energies,
                limitations=['prescribed stationary metric, not sourced by laser','backreaction, matter stability, quantum and formation not solved','geometric optics, no wave/polarization or mirror dynamics','counter-rotating branch only; no global exclusion from circular tests'],
                references=['https://doi.org/10.1023/A:1025689110828','https://arxiv.org/abs/gr-qc/0410078','https://arxiv.org/abs/gr-qc/9603012','https://doi.org/10.1103/PhysRevD.46.603'])
    print(json.dumps(output,indent=2,allow_nan=False))
    if not all(checks.values()):sys.exit(1)

if __name__=='__main__':main()
