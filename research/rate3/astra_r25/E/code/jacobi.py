import csv
import functools
import itertools
import math
import os
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'

import numpy as np
from scipy.special import eval_jacobi, roots_legendre, expit
from angular_pole import build_states
from pole import RATE
from fejer import move
sys.path.insert(0,str(RATE/'astra_r24'/'C'/'code'))
from mesh import rotation, S

HERE = Path(__file__).resolve().parent
PARAMS = tuple(itertools.product((8,16,24),(0,2,4)))


@functools.lru_cache(None)
def recurrence(order,degree):
    j = order+degree
    mat = np.array(rotation(j),dtype=np.float64)[:,::2]/S
    c = np.full(len(mat),math.sqrt(2))
    c[0] = 1
    R = mat*c[:,None]*c[None,:]
    proj = (np.eye(len(R))+2*R)/3
    op = 3*proj*((-1.)**np.arange(len(R)))[None,:]/math.sqrt(2)
    v = proj[:,0]
    prev = np.zeros_like(v)
    fac = 6*2**order*math.factorial(j)/math.sqrt(2*math.factorial(degree)*math.factorial(j+order))
    result = {}
    for t in range(41):
        result[t] = fac*v[order//4]
        prev,v = v,op@v-prev
    return result


def theta(t):
    h = 1 << ((t+1)//2)
    s = math.exp2(t/2)
    phases = {}
    root = math.isqrt(2*h)
    w = complex(math.sqrt(.5),math.sqrt(.5))
    for i,j,k,l in itertools.product(range(-root,root+1), repeat=4):
        a = i*i+j*j+k*k+l*l
        if a==0 or a>2*h:
            continue
        b = i*j+j*k+k*l-l*i
        if 2*b*b >= (2*h-a)**2:
            continue
        z = i+j*w+1j*k+l*1j*w
        power = (z/abs(z))**8
        row = phases.setdefault((a,b),[0j,0j,0j])
        row[0] += power
        row[1] += power*power
        row[2] += power*power*power
    levels, coeffs = [],[]
    for (a,b),val in phases.items():
        other = phases.get((2*h-a,-b))
        if other is None or (t%2 and a%2):
            continue
        levels.append((h-a-b*math.sqrt(2))/h)
        second = b%2==0 if t%2 else a%2==0
        coeffs.append((1+second)*np.real(np.array(val)*np.array(other))/16)
    u = np.array(levels)
    A = np.array(coeffs)
    return {(m,d):np.dot(A[:,m//8-1],(1-u*u)**(m//2)*eval_jacobi(d,m,m,u))/s
            for m,d in PARAMS}


def direct_inputs():
    points = {tuple((int(i==j)*sgn,0) for i in range(3))
              for j in range(3) for sgn in (-1,1)}
    tables = {}
    for t in range(13):
        if t>=2:
            s = math.exp2(t/2)
            assert len(points)==12*(1<<t)-6
            p = np.array([[(a+math.sqrt(2)*b)/s for a,b in pt] for pt in points])
            u = p[:,2]
            phi = np.arctan2(p[:,1],p[:,0])
            states = {(m,d):np.dot(np.cos(m*phi),(1-u*u)**(m//2)*eval_jacobi(d,m,m,u))/s
                      for m,d in PARAMS}
            tables[t] = theta(t),states
        if t<12:
            points = ({tuple((2*b,a) for a,b in p) for p in points}
                      | {move(p,i) for p in points for i in range(3)})
    return tables


def step(x):
    value = np.zeros_like(x)
    value[x>=1] = 1
    mid = (x>0)&(x<1)
    value[mid] = expit(1/(1-x[mid])-1/x[mid])
    return value


def cutoff(v):
    return step(2*v+1)*step(3-2*v)


def mesh_table():
    x,wx = roots_legendre(64)
    knots = (-.5,0.,1.,1.5)
    v = np.concatenate([a+(b-a)*(1+x)/2 for a,b in zip(knots,knots[1:])])
    weights = np.concatenate([wx*(b-a)/2 for a,b in zip(knots,knots[1:])])*cutoff(v)
    with tempfile.TemporaryDirectory(dir=HERE) as build, (HERE.parent/'data'/
            'jacobi_mesh.csv').open('w',newline='') as f:
        build = Path(build)
        os.environ['TMPDIR'] = os.environ['CLANG_MODULE_CACHE_PATH'] = str(build)
        states_at = build_states(build)
        wr = csv.writer(f,lineterminator='\n')
        wr.writerow(('tag','t','j','degree','mass','true_norm','projected_norm','diff_norm'))
        for t in range(11,17):
            N = 1 << t
            J = math.exp2(t*5/13)
            M,m = int(J),1+int(J)//8
            degree = math.ceil(math.exp2(t*41/104))
            orders = 8*np.arange(1,m)
            fejer = (2/m)*(1-orders/(8*m))
            def size(vec):
                return math.sqrt(np.dot(fejer,vec*vec))
            count = 12*N-6
            points = np.empty((count,3))
            assert states_at(t,count,points,np.empty(count,dtype=np.int16))==count
            for j in range(1+math.floor(M*(1/math.sqrt(3)+1/J))):
                z = points[:,2]
                keep = (M*z>j-.5)&(M*z<j+1.5)
                W = cutoff(M*z[keep]-j)
                phi = np.arctan2(points[keep,1],points[keep,0])
                direct = np.cos(phi[:,None]*orders).T @ W
                projected = np.zeros(len(orders))
                for k,order in enumerate(orders):
                    ell = int(order)
                    y = (j+v)/M
                    for d in range(0,degree-ell+1,2):
                        jac = (1-y*y)**(ell//2)*eval_jacobi(d,ell,ell,y)
                        normsquared = (2**(2*ell+1)*math.factorial(d+ell)**2 /
                            ((2*d+2*ell+1)*math.factorial(d)*math.factorial(d+2*ell)))
                        coeff = np.dot(weights,jac)/(M*normsquared)
                        projected[k] += coeff*math.sqrt(N)*recurrence(ell,d)[t]
                wr.writerow(('[NUMERICAL]',t,j,degree,W.sum(),size(direct),size(projected),
                             size(direct-projected)))


def main():
    small = direct_inputs()
    with (HERE.parent/'data'/'jacobi.csv').open('w',newline='') as f:
        wr = csv.writer(f,lineterminator='\n')
        wr.writerow(('tag','t','order','d','hecke_over_s','theta_over_s','states_over_s'))
        for order,d in PARAMS:
            v = recurrence(order,d)
            for t in range(2,41):
                values = [table[order,d] for table in small.get(t,())]
                for value in values:
                    assert abs(value-v[t]) < 1e-9*(1+abs(v[t])), (order,d,t,value,v[t])
                wr.writerow(('[NUMERICAL]',t,order,d,v[t],*(values or ('',''))))


if __name__=='__main__':
    main()
    mesh_table()
