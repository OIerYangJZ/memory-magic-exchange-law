import csv
import math
import os
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
for var in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','OMP_THREAD_LIMIT','MKL_NUM_THREADS',
            'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[var] = '1'
import numpy as np
from scipy.sparse import csr_matrix
from angular_pole import contains,bump
from fejer import move,band,is_square
from moduli import ideal_data
from pole import box_rows,latitude_ideal

HERE = Path(__file__).resolve().parent
DATA = HERE.parent/'data'


def state_shells():
    pts = {tuple((sgn*int(i==j),0) for i in range(3)) for sgn in (-1,1) for j in range(3)}
    for t in range(13):
        assert len(pts) == 12*(1<<t)-6
        if t>=11:
            yield t,pts
        if t<12:
            pts = ({tuple((2*b,a) for a,b in p) for p in pts}
                   | {move(p,i) for p in pts for i in range(3)})


def marks(t, pts, modes):
    a,b = box_rows(t)
    nonzero = (a!=0)|(b!=0)
    a,b = np.r_[a,-a[nonzero]],np.r_[b,-b[nonzero]]
    A,B = (1<<t)-a*a-2*b*b,-2*a*b
    valid = (A!=0)|(B!=0)
    a,b,A,B = [v[valid] for v in (a,b,A,B)]
    ids = {(int(x),int(y)):k for k,(x,y) in enumerate(zip(a,b))}
    fibers = np.zeros((len(a),len(modes)))
    for x,y,z in pts:
        if z in ids:
            phi = math.atan2(y[0]+math.sqrt(2)*y[1],x[0]+math.sqrt(2)*x[1])
            fibers[ids[z]] += np.cos((8*phi)*modes)
    return a,b,A,B,fibers


def ell_matrix(data, D, P, m, A, B, c, full):
    modes = np.arange(1,m)
    weights = (2/m)*(1-modes/m)
    selected = {I for I,(n,_,_) in data.items() if D<n<=P}
    chosen = sorted(selected)
    idx = {I:k for k,I in enumerate(chosen)}
    use = np.zeros((len(chosen),len(chosen)),bool)
    coeff = np.stack([data[I][2][:m-1] for I in chosen])
    membership = np.zeros((len(A),len(chosen)),bool)
    low = np.zeros_like(full)
    for I,(n,proper,v) in data.items():
        if n>P:
            break
        hits = contains(I,A,B)
        if n<=D:
            low[hits] += v[:m-1]
        else:
            membership[:,idx[I]] = hits
            family = [idx[K] for K in proper if K in selected]+[idx[I]]
            use[np.ix_(family,family)] = True
    gram = ((coeff*weights)@coeff.T)*use
    return full-c[:,None]*low,csr_matrix(membership,dtype=np.float64),csr_matrix(gram)


def measure(t,pts,data,reference,local):
    N = 1 << t
    J = math.exp2(5*t/13)
    M = int(J)
    m = 1+M//8
    modes = np.arange(1,m)
    weights = (2/m)*(1-modes/m)
    D,P = math.exp2(79*t/208),math.exp2(79*t/104)
    lam,X,Y = math.exp2(-15*t/104),math.exp2(15*t/104),math.exp2(49*t/104)
    assert X<7
    a,b,A,B,F = marks(t,pts,modes)
    n = A*A-2*B*B
    c = 8-4*(a%2)
    u = (a+math.sqrt(2)*b)/math.sqrt(N)
    bands = np.array([band((int(aa),int(bb)),t,M) for aa,bb in zip(a,b)])
    R,H,gram = ell_matrix(data,D,P,m,A,B,c,F)
    for j in range(1+math.floor(M*(1/math.sqrt(3)+1/J))):
        g = (bands==j).astype(float)-bump((u-(j+0.5)/M)/lam)/(M*lam)
        active = np.flatnonzero(g)
        h = H[active]
        left = h@gram
        A0,B0,n0,c0,g0 = [v[active] for v in (A,B,n,c,g)]
        residue = R[active]
        weighted_r = (g0@residue)
        raw = (weighted_r*weights)@weighted_r
        joint = square = common = kept = 0.
        pairs = 0
        for start in range(0,len(active),128):
            rows = slice(start,min(start+128,len(active)))
            aa,bb,nn,cc,gg = [v[rows,None] for v in (A0,B0,n0,c0,g0)]
            mm = nn*n0
            root = np.rint(np.sqrt(mm)).astype(np.int64)
            small = np.zeros_like(mm,bool)
            for i,k in zip(*np.nonzero(root*root==mm)):
                r = start+i
                small[i,k] = is_square(int(A0[r]*A0[k]+2*B0[r]*B0[k]),
                                       int(A0[r]*B0[k]+B0[r]*A0[k]),int(mm[i,k]))
            gcd = np.gcd(np.gcd(nn,n0),np.gcd(aa*B0-bb*A0,aa*A0-2*bb*B0))
            big = (gcd//(gcd&-gcd)>=Y)&~small
            mask = ~small & ~big
            correction = (left[rows]@h.T).toarray()*(cc*c0)*(gg*g0)
            matrix = ((residue[rows]*weights)@residue.T)*(gg*g0)-correction
            joint += correction.sum()
            square += matrix[small].sum()
            common += matrix[big].sum()
            kept += matrix[mask].sum()
            pairs += np.count_nonzero(mask)
        S = F[bands==j].sum(axis=0)
        V = (S*weights)@S
        ref = local[t,j]
        assert abs(V-(J*float(ref['local_true_seminorm_over_J']))**2)<1e-6
        assert abs(raw-(J*float(ref['tail_seminorm_over_J']))**2)<1e-6
        assert abs(joint-reference[t,j])<1e-6
        assert abs(raw-joint-square-common-kept)<1e-6
        yield ('[NUMERICAL]',t,j,J,D,P,lam,X,Y,len(active),pairs,
               V,raw,joint,square,common,kept,kept/J**2,
               abs(math.sqrt(V)-math.sqrt(max(kept,0)))/D)


def main():
    with (DATA/'moduli.csv').open() as f:
        ref = {(int(r['t']),int(r['j'])):float(r['signed_sum']) for r in csv.DictReader(f)}
    with (DATA/'angular_pole.csv').open() as f:
        local = {(int(r['t']),int(r['j'])):r for r in csv.DictReader(f) if float(r['lambda'])}
    with tempfile.TemporaryDirectory(dir=HERE) as build:
        build = Path(build)
        os.environ['TMPDIR'] = os.environ['CLANG_MODULE_CACHE_PATH'] = str(build)
        data = ideal_data(int(math.exp2(79*12/104)),np.arange(1,int(math.exp2(60/13))//8+1),
                          latitude_ideal(build))
    with (DATA/'tail_check.csv').open('w') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(('tag','t','j','J','D','P','lambda','X','Y','active_latitudes',
                         'retained_ordered_pairs','V','raw_residual','small_lcm','small_squareclass',
                         'additional_large_gcd','T','T_over_J_squared','root_difference_over_D'))
        for t,pts in state_shells():
            writer.writerows(measure(t,pts,data,ref,local))


if __name__=='__main__':
    main()
