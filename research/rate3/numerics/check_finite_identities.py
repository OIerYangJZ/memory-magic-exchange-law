# Copied from research/rate3/Astra/ on 2026-10-07; only data/output paths changed (see ASTRA_README.md).
"""Finite independent consistency checks. They do not test the endpoint conjecture."""
from pathlib import Path
import json
import math
import numpy as np
from scipy.special import eval_legendre
from exact_rotations import shells, transpose, mul, I
from kernel_reference import kernel_plus


def float_matrix(g):
    k,*v=g
    a=np.asarray(v[::2],dtype=float).reshape(3,3)
    b=np.asarray(v[1::2],dtype=float).reshape(3,3)
    return (a+math.sqrt(2)*b)/2**k


def poisson(u,r):
    return (1-r*r)/((1-r)**2+2*r*(1-np.asarray(u)))**1.5


def run():
    sh=shells(9)
    matrix_rows=[]
    total=0
    for t, ss in enumerate(sh):
        kbound=(t+1)//2
        D=1<<kbound
        for g in ss:
            k,*c=g
            assert k<=kbound
            a=[v<<(kbound-k) for v in c[::2]]
            b=[v<<(kbound-k) for v in c[1::2]]
            assert all(v*v<=D*D for v in a)
            assert all(2*v*v<=D*D for v in b)
            assert mul(g,transpose(g))==I
        total+=len(ss)
        matrix_rows.append(dict(t=t,shell_size=len(ss),common_denominator=D))
    rng=np.random.default_rng(20261006)
    rows=[]
    cutoff=256
    for t in (2,3,4):
        G=sorted(set().union(*sh[t::-2]))
        mats=np.stack([float_matrix(g) for g in G])
        q=(1<<(t+1))-1
        assert len(G)==24*q
        J=max(2.,2**(t/3))
        r=math.exp(-1/J)
        H=.5*((1+r)/(1-r)**2+(1-r)/(1+r)**2)-1
        for case in range(3):
            if case==0:
                x=y=np.array([0.,0.,1.])
            else:
                x=rng.normal(size=3); x/=np.linalg.norm(x)
                y=rng.normal(size=3); y/=np.linalg.norm(y)
            u=np.einsum('i,gij,j->g',x,mats,y)
            u=np.clip(u,-1,1)
            pair=float(kernel_plus(u[:,None],u[None,:],r).sum()/24**2-q*q)
            spectral=0.; linear=0.
            for j in range(2,cutoff+1,2):
                K=(2*j+1)*float(eval_legendre(j,u).sum())/24
                spectral+=r**j*K*K/(2*j+1)
                linear+=r**j*K
            direct_linear=float((poisson(u,r)+poisson(-u,r)).sum())/48-q
            pair_error=abs(pair-spectral)/max(1.,abs(pair),abs(spectral))
            linear_error=abs(linear-direct_linear)/max(1.,abs(linear),abs(direct_linear))
            assert pair_error<2e-10
            assert linear_error<2e-11
            assert linear*linear <= (pair+1e-9)*H+1e-9
            cap_mass=float(np.count_nonzero(u>=math.cos(1/J)))/24
            positive_majorant=8*(q+direct_linear)/J**2
            cs_majorant=8*q/J**2+16*math.sqrt(max(0.,pair))/J
            assert cap_mass<=positive_majorant+1e-10
            assert positive_majorant<=cs_majorant+1e-10
            rows.append(dict(t=t,J=J,axes_case=case,parity_ball_size=len(G),
                             pair_square_function=pair,legendre_square_function=spectral,
                             scaled_pair_discrepancy=pair_error,
                             scaled_linear_discrepancy=linear_error,
                             cap_mass=cap_mass,poisson_majorant=positive_majorant,
                             cauchy_schwarz_majorant=cs_majorant))
    # Majorant constant on a finite grid, including the large-J stable formula.
    lower_ratios=[]
    for J in (2.,3.,5.,10.,100.,10000.):
        h=-math.expm1(-1/J);r=1-h
        theta=np.linspace(0,1/J,201)
        denominator=h*h+4*r*np.sin(theta/2)**2
        p=h*(2-h)/denominator**1.5
        lower_ratios.append(float(np.min(p/J**2)))
    assert min(lower_ratios)>.25
    return dict(exact_matrix_checks=True,matrices_checked=total,matrix_rows=matrix_rows,
                kernel_checks_floating_point_only=True,
                warning='Neither the microscopic sampling theorem nor the asymptotic supremum was numerically certified.',
                number_of_kernel_cases=len(rows),
                max_scaled_pair_discrepancy=max(a['scaled_pair_discrepancy'] for a in rows),
                max_scaled_linear_discrepancy=max(a['scaled_linear_discrepancy'] for a in rows),
                min_grid_poisson_to_J_squared_ratio=min(lower_ratios),
                kernel_rows=rows)

if __name__=='__main__':
    out=run()
    (Path(__file__).resolve().parent/'data'/'astra_endpoint'/'finite_identity_results.json').write_text(json.dumps(out,indent=2)+'\n')
    summary={k:v for k,v in out.items() if k not in ('matrix_rows','kernel_rows')}
    print(json.dumps(summary,indent=2))
