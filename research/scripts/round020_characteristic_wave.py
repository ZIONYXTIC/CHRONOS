#!/usr/bin/env python3
"""CHRONOS 020: convergence test for characteristic scalar wave with prescribed potential.
Not Einstein-Maxwell-scalar evolution; no gravity, NEC, mass inflation or CTCs.
Requires Python 3 and NumPy. Run: python research/scripts/round020_characteristic_wave.py
"""
import numpy as np
import json, sys

def solve(n, amplitude=0.2):
    h=1/n
    x=np.linspace(0,1,n+1)
    field=np.zeros((n+1,n+1))
    field[:,0]=np.exp(-((x-.30)/.09)**2)
    field[0,:]=np.exp(-((x-.65)/.11)**2)+field[0,0]-np.exp(-((0-.65)/.11)**2)
    for i in range(1,n+1):
        for j in range(1,n+1):
            u=(i-.5)*h
            v=(j-.5)*h
            V=amplitude*np.exp(-((u-.5)**2+(v-.5)**2)/.10)
            a=field[i-1,j]
            b=field[i,j-1]
            c=field[i-1,j-1]
            t=h*h*V/4
            field[i,j]=(a+b-c-t*(a+b+c))/(1+t)
    return field

def run():
    sizes=[40,80,160,320]
    results={}
    for amplitude in (0.0,0.2,1.0):
        fields=[solve(n,amplitude) for n in sizes]
        differences=[float(np.max(np.abs(fields[k][::2,::2]-fields[k-1]))) for k in range(1,4)]
        ratios=[differences[i]/differences[i+1] for i in range(2)] if amplitude else []
        results[str(amplitude)]={"differences":differences,"ratios":ratios,
            "endpoint":float(fields[-1][-1,-1]),"max_abs":float(np.max(np.abs(fields[-1])))}
        if amplitude:
            assert all(3.7<r<4.3 for r in ratios)
        else:
            assert max(differences)<1e-10
        assert np.all(np.isfinite(fields[-1]))
    print(json.dumps({"python":sys.version.split()[0],"numpy":np.__version__,"results":results},indent=2))
if __name__=="__main__":run()
