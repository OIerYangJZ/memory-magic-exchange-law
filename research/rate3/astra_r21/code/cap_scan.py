import math
from itertools import permutations, product
import numpy as np
from scipy.spatial import cKDTree
from compute import F64, I16, Z, compile_c, ctypes, unit, write_csv
from samples import HT, SHT, T, distances, ray, shells


def state_count(t):
    return 12*(1 << t)-6


def spinor_ball(lib, t):
    n = state_count(t)
    xyz = np.empty((n,3))
    heights = np.empty(n,dtype=np.int16)
    lib.cap_states.restype = ctypes.c_int64
    lib.cap_states.argtypes = [ctypes.c_int,ctypes.c_int64,F64,I16]
    obtained = lib.cap_states(t,n,xyz,heights)
    if obtained != n:
        raise ArithmeticError((t,n,obtained))
    for h in range(t+1):
        if np.count_nonzero(heights <= h) != state_count(h):
            raise ArithmeticError(h)
    if np.max(abs(np.einsum("ij,ij->i",xyz,xyz)-1)) > 1e-11:
        raise ArithmeticError("norm")
    return xyz,heights


def cosets(depth):
    syllables = np.eye(3)[None,:,:]
    previous = syllables[:0]
    yield syllables
    for s in range(1,depth+1):
        previous,syllables = syllables,np.concatenate((HT@syllables,SHT@syllables))
        yield np.concatenate((syllables, T@previous))


def centres(eps):
    ar = [p for level in shells()[:9] for p in level]
    points = list(ar)
    for p in ar:
        for a in (.198,.613):
            for d in (.17,.42,.83,1.37,2.8,5.7,11.3):
                points.append(ray(p,d*eps,a))
    points.extend(unit(np.random.default_rng(20261130).normal(size=(48,3))))
    return np.array(points)


def counts_mitm(points, eps, cost, b, trees, low_dist, nearest_query=True):
    a = cost-b
    radius = 2*math.sin(eps/2)
    count = np.zeros(len(points),dtype=np.int64)
    # low_dist[h] is the nearest chord distance in the exact shell h.
    nearest = list(low_dist[:b+1])
    if a == 0:
        return trees[b].query_ball_point(points,radius,return_length=True),np.array(nearest)
    for s, rotations in enumerate(cosets(a)):
        if (a-s)%2 == 0:
            tree,weight = trees[b],1
        else:
            tree,weight = trees[b-1],-2
        shell_min = np.full(len(points),np.inf)
        for start in range(0,len(points),32):
            p = points[start:start+32]
            # (w^{-1}p)^T=p^T w.
            q = p[None,:,:]@rotations
            flat = q.reshape(-1,3)
            n = tree.query_ball_point(flat,radius,return_length=True).reshape(-1,len(p))
            count[start:start+len(p)] += weight*n.sum(axis=0)
            if s and nearest_query:
                d = trees[b].query(flat)[0].reshape(-1,len(p))
                shell_min[start:start+len(p)] = d.min(axis=0)
        if s and nearest_query:
            nearest.append(shell_min)
    if np.any(count < 0):
        raise ArithmeticError(cost)
    return count,np.array(nearest)


def nearest_labels(shell_distances):
    best = np.min(shell_distances,axis=0)
    h = np.argmax(shell_distances <= best+3e-14,axis=0)
    return best,h


def run_caps(tmp):
    lib = compile_c(tmp,"caps",True)
    bmax = 18
    xyz,h = spinor_ball(lib,bmax)
    by_cost = (7,8,10,11,12,13,14,15,16,17,18)
    trees = {b:cKDTree(xyz[h<=b]) for b in sorted(by_cost)}
    exact = [cKDTree(xyz[h==b]) for b in range(bmax+1)]
    # D_8 from signed permutations, independently of spinor enumeration.
    check_set = set()
    for lev in shells()[:9]:
        for p in lev:
            for v in permutations(p):
                for sign in product((-1,1),repeat=3):
                    check_set.add(tuple(np.round(np.asarray(v)*sign,12)))
    norm_set = {tuple(x) for x in np.round(xyz[h<=8],12)}
    if norm_set != check_set:
        raise ArithmeticError(len(norm_set ^ check_set))
    bins = np.array([0.,.25,.5,1.,2.,4.,8.,16.,np.inf])
    raw, maxima, checks = [], [], []
    for cost in (12,15,18,21,24,27,30):
        eps = 2**(-2*cost/5)
        points = centres(eps)
        b = min(cost,bmax)
        low_dist = [tr.query(points)[0] for tr in exact[:b+1]]
        counts, near = counts_mitm(points,eps,cost,b,trees,low_dist)
        alt = b-4 if cost <= bmax else 17
        diffs = []
        distance_check = 0.
        height_check = 0
        for offset in (-2.e-13,2.e-13):
            second,other = counts_mitm(points,eps+offset,cost,alt,trees,low_dist,offset>0)
            diffs.append(int(max(abs(second-counts))))
            if offset > 0:
                d0,h0 = nearest_labels(near)
                d1,h1 = nearest_labels(other)
                distance_check = float(np.max(abs(d0-d1)))
                height_check = int(np.count_nonzero(h0!=h1))
        if max(diffs) or height_check or distance_check > 1e-12:
            raise ArithmeticError((cost,diffs,height_check,distance_check))
        sym = 2*np.sin(distances(points)/2)
        for lim in (4,8,min(16,cost)):
            d0,h0 = nearest_labels(near[:lim+1])
            d1,h1 = nearest_labels(sym[:lim+1])
            if np.max(abs(d0-d1)) > 1e-12 or np.any(h0!=h1):
                raise ArithmeticError((cost,lim))
        checks.append((cost,state_count(cost),b,alt,len(points),2.e-13,*diffs,
                       distance_check,height_check))
        vol = state_count(cost)*math.sin(eps/2)**2
        for cutoff in sorted({4,8,16,cost}):
            if cutoff > cost:
                continue
            ds = near[:cutoff+1]
            best,nearest_h = nearest_labels(ds)
            best[best<3e-14] = 0.
            d = 2*np.arcsin(np.minimum(best/2,1))
            xi = d/eps
            binid = np.searchsorted(bins,xi,side="right")-1
            for i,p in enumerate(points):
                raw.append((cost,eps,cutoff,i,*p,nearest_h[i],d[i],xi[i],binid[i],
                            int(counts[i]),vol,counts[i]/vol))
            for height in range(cutoff+1):
                for bi in range(len(bins)-1):
                    ids = np.flatnonzero((nearest_h==height)&(binid==bi))
                    winner = ids[np.argmax(counts[ids])] if len(ids) else None
                    maxima.append((cost,eps,cutoff,height,bi,bins[bi],bins[bi+1],len(ids),winner,
                                   int(counts[winner]) if len(ids) else None,vol,
                                   float(counts[winner]/vol) if len(ids) else None))
    write_csv("cap_samples.csv","tau epsilon H sample x y z h distance distance_over_epsilon bin count volume ratio",raw)
    write_csv("cap_max.csv","tau epsilon H h bin lo hi n_sample argmax max_count volume max_ratio",maxima)
    write_csv("cap_checks.csv","tau states base_b check_b compared radius_change minus_max_difference plus_max_difference max_nearest_chord_difference nearest_height_mismatches",checks)
