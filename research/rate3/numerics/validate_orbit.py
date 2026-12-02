# Copied from research/rate3/Astra/ on 2026-10-06; unchanged (see ASTRA_README.md).
"""Independent Matsumoto-Amano orbit check of spectral shell polynomials."""
import itertools, json, math
import numpy as np
from scipy.special import eval_legendre
from hecke_spectral import build, harmonics_D4, sphere_polynomial


def cliffords():
    out=[]
    for p in itertools.permutations(range(3)):
        for ss in itertools.product((-1.,1.),repeat=3):
            a=np.zeros((3,3))
            a[np.arange(3),p]=ss
            if np.linalg.det(a)>0:out.append(a)
    return np.array(out)


def ma_shells(phi,tmax):
    r=1/math.sqrt(2)
    T=np.array([[r,-r,0],[r,r,0],[0,0,1.]])
    H=np.array([[0.,0,1],[0,-1,0],[1,0,0]])
    S=np.array([[0.,-1,0],[1,0,0],[0,0,1]])
    ht=H@T;sht=S@ht
    level=np.einsum('kij,j->ki',cliffords(),phi)
    yield level
    for t in range(1,tmax+1):
        extra=level@T.T
        level=np.concatenate([level@ht.T,level@sht.T])
        shell=np.concatenate([level,extra])
        assert len(shell)==36*2**t
        yield shell


def validate():
    rng=np.random.default_rng(20261005)
    targets=rng.normal(size=(5,3));targets/=np.linalg.norm(targets,axis=1)[:,None]
    sources=np.vstack([[0.,0.,1.],rng.normal(size=(1,3))])
    sources/=np.linalg.norm(sources,axis=1)[:,None]
    degrees=[0,4,6,8,12,20,40,100]
    models={j:build(j) for j in degrees}
    records=[];worst=0
    for i,phi in enumerate(sources):
        Fp={j:models[j]['F'].T@harmonics_D4(j,phi)[:,0] for j in degrees}
        Fz={j:models[j]['F'].T@harmonics_D4(j,targets) for j in degrees}
        for t,pts in enumerate(ma_shells(phi,10)):
            dots=np.clip(targets@pts.T,-1.,1.)
            for j in degrees:
                direct=(2*j+1)*np.sum(eval_legendre(j,dots),axis=1)/24
                spectral=(sphere_polynomial(models[j]['lam'],t)*Fp[j])@Fz[j]
                # Scale by the natural sqrt(number of words)*(2j+1) to avoid
                # reporting enormous relative errors at an exactly zero sum.
                abs_err=float(np.max(abs(direct-spectral)))
                scaled=abs_err/max(1.,(2*j+1)*math.sqrt(len(pts)/24))
                worst=max(worst,scaled)
                if scaled>1e-9:raise AssertionError((i,t,j,direct,spectral))
                records.append({'source':i,'t':t,'j':j,'max_abs_error':abs_err,'scaled_error':scaled})
    print(json.dumps({'sources':2,'targets':5,'degrees':degrees,'depths':[0,10],
                      'comparisons':len(records)*5,'max_scaled_error':worst,
                      'max_absolute_error':max(x['max_abs_error'] for x in records),
                      'records':records},indent=2))

if __name__=='__main__':validate()
