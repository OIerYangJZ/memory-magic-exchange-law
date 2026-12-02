import math
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
import mpmath as mp
import numpy as np
from scipy.spatial import cKDTree
from compute import CODE, DATA, Z, I16, F64, compile_c, ctypes, energy, fold, unit, write_csv

SQ2 = math.sqrt(2)
MAX_HEIGHT = 16
KS = (0., .25, .5, 1., 2., 4., 8., 16.)
TIMES = tuple(range(12,31))
CURVES = {3:(1,3), 5:(2,5)}
OFFSETS = np.geomspace(1.e-4, 1., 25)
T = np.array([[1/SQ2,-1/SQ2,0],[1/SQ2,1/SQ2,0],[0,0,1]])
H = np.array([[0,0,1],[0,-1,0],[1,0,0]])
S = np.array([[0,-1,0],[1,0,0],[0,0,1]])
HT, SHT = H@T, S@H@T


def scales(t, curve):
    num, den = CURVES[curve]
    j = 2**(t*num/den)
    return min(j,2000.), int(j > 2000)


def canon(triple):
    pos = [(a,b) if a+SQ2*b >= 0 else (-a,-b) for a,b in triple]
    return tuple(sorted(pos,key=lambda v: -(v[0]+SQ2*v[1])))


@lru_cache(maxsize=1)
def shell_keys():
    level = {((1,0),(0,0),(0,0))}
    result = []
    for h in range(MAX_HEIGHT+1):
        result.append(sorted(level))
        if h == MAX_HEIGHT:
            break
        next_level = set()
        for v in level:
            for i in range(3):
                a,b = v[i]
                c,d = v[(i+1)%3]
                e,f = v[(i+2)%3]
                child = ((2*b,a),(c+e,d+f),(c-e,d-f))
                if any(m%2 for m,n in child):
                    next_level.add(canon(child))
        level = next_level
    return result


@lru_cache(maxsize=1)
def shells():
    return [unit(np.array([[(a+b*SQ2)*2**(-h/2) for a,b in v] for v in keys]))
            for h,keys in enumerate(shell_keys())]


def distances(points):
    folded = fold(points)
    chord = np.array([cKDTree(level).query(folded)[0] for level in shells()])
    chord[chord < 3e-14] = 0
    return 2*np.arcsin(np.minimum(1,chord/2))


def ray(p, d, phi):
    u = np.cross(p,np.eye(3)[np.argmin(abs(p))])
    u = unit(u)
    v = np.cross(p,u)
    return unit(math.cos(d)*p + math.sin(d)*(math.cos(phi)*u+math.sin(phi)*v))


def design():
    points, pairs, ht = [], [], []
    point_map, pair_map = {}, {}
    def index(p):
        p = unit(p)
        key = tuple(np.round(p,14))
        if key not in point_map:
            point_map[key] = len(points)
            points.append(p)
        return point_map[key]
    def add(x,y,family):
        key = (index(x), index(y))
        if key not in pair_map:
            pair_map[key] = len(pairs)
            pairs.append((*key, family))
    add(Z,Z,0)
    radii = set(OFFSETS)
    for t in TIMES:
        for curve in CURVES:
            j,_ = scales(t,curve)
            for k in KS[1:]:
                for side in (0.96875,1.03125):
                    d = side*k/j
                    if 1e-4 <= d <= 1:
                        radii.add(d)
    for angle in (.071, .386, .735):
        for d in sorted(radii):
            add(Z,ray(Z,d,angle),1)
    arithmetic = [p for level in shells()[:9] for p in level]
    for p in arithmetic:
        add(Z,p,2)
        add(p,p,3)
    for p in arithmetic:
        for d in (.0001,.002,.02,.2):
            q = ray(p,d,.223)
            add(Z,q,5)
            add(p,q,6)
            add(q,q,7)
    for p,q in combinations_with_replacement(arithmetic,2):
        add(p,q,4)
    p = Z.copy()
    path = []
    for cost in range(9):
        path.append(p)
        ht.append((cost,index(p)))
        add(Z,p,2)
        add(p,p,3)
        p = unit(HT@p)
    for h, level in enumerate(shells()[:9]):
        p = level[len(level)//2]
        for a in (p, path[h]):
            for d in sorted(set([.0001,.0004,.001,.004,.01,.04,.1,.4,1.] +
                                [1.03125*k/2**v for v in (4,6,8,10)
                                 for k in (1,2,4,8)])):
                q = ray(a,d,.17 + .035*h)
                s = ray(a,d,1.19)
                add(Z,q,5)
                add(a,q,6)
                add(q,q,7)
                add(q,s,12)
    rng = np.random.default_rng(20261130)
    for i, (p,q) in enumerate(unit(rng.normal(size=(64,2,3)))):
        add(p,q,8)
        add(Z,q,9)
        add(arithmetic[i%len(arithmetic)],q,10)
        add(p,p,11)
    return np.array(points),np.array(pairs),ht


def pair_distances(one, left, right):
    balls = np.minimum.accumulate(one,axis=0)
    out = []
    for h in range(MAX_HEIGHT+1):
        out.append(np.min(np.maximum(balls[:h+1,left],balls[h::-1,right]),axis=0))
    return np.array(out)


def membership_radii(points,one):
    trees = [cKDTree(level) for level in shells()]
    folded = fold(points)
    def field_point(h,idx):
        v = shell_keys()[h][idx]
        rt = mp.sqrt(2)
        return [(a+b*rt)/rt**h for a,b in v]
    def high_axis(i):
        hits = np.flatnonzero(one[:,i]==0)
        if len(hits):
            h = int(hits[0])
            idx = trees[h].query(folded[i])[1]
            return field_point(h,idx)
        v = list(map(mp.mpf, sorted(abs(points[i]),reverse=True)))
        length = mp.sqrt(mp.fdot(v,v))
        return [x/length for x in v]
    def calculate(t,curve,k):
        j,_ = scales(t,curve)
        r = k/j
        inside = one <= r
        if k:
            num,den = CURVES[curve]
            with mp.workdps(75):
                rad = mp.mpf(k)/min(mp.power(2,mp.mpf(t*num)/den),mp.mpf(2000))
                cosine = mp.cos(rad)
                for h,i in zip(*np.nonzero(abs(one-r) <= 6e-14)):
                    candidates = trees[h].query_ball_point(folded[i],2*math.sin(r/2)+2e-13)
                    axis = high_axis(i)
                    margin = max(mp.fdot(axis,field_point(int(h),a)) for a in candidates)-cosine
                    if abs(margin) < mp.mpf("1e-60"):
                        raise ArithmeticError((t,curve,k,i,h))
                    inside[h,i] = margin > 0
        any_hit = np.any(inside,axis=0)
        return np.where(any_hit,np.argmax(inside,axis=0),MAX_HEIGHT+1)
    return calculate


def run_energy(tmp):
    points, pairs, ht = design()
    left, right, family = pairs.T
    one = distances(points)
    dist = pair_distances(one, left, right)
    height_in_radius = membership_radii(points,one)
    cuts = {(t,math.floor(scales(t,c)[0])) for t in TIMES for c in CURVES}
    results, errors = energy(points,left,right,cuts,compile_c(tmp,"zonal",True))
    write_csv("axes.csv","axis x y z",((i,*v) for i,v in enumerate(points)))
    write_csv("pairs.csv","pair x_axis y_axis family "+' '.join(f"d{h}" for h in range(MAX_HEIGHT+1)),
              ((i,*p,*dist[:,i]) for i,p in enumerate(pairs)))
    write_csv("ht.csv","word_cost axis state_height",
              ((cost,i,int(np.flatnonzero(one[:,i]==0)[0])) for cost,i in ht))
    write_csv("projectors.csv","j projector_error cached_operator_error",errors)
    minor_rows = []
    raw = []
    all_peaks = {}
    for curve in CURVES:
        for t in TIMES:
            j,clipped = scales(t,curve)
            cutoff = math.floor(j)
            norm = results[t,cutoff]*(cutoff/j)
            raw.extend((t,curve,j,cutoff,clipped,i,u*2**t*j,u) for i,u in enumerate(norm))
            permitted = {k:height_in_radius(t,curve,k) for k in KS}
            for h in range(MAX_HEIGHT+1):
                for k in KS:
                    r = k/j
                    boundary = abs(dist[h]-r) <= 4e-14
                    mask = permitted[k][left]+permitted[k][right] > h
                    if np.any((mask != (dist[h]>r)) & ~boundary):
                        raise ArithmeticError((t,curve,k,h))
                    ids = np.flatnonzero(mask)
                    count = len(ids)
                    peak = norm[ids].max() if count else None
                    winner = ids[np.argmax(norm[ids])] if count else None
                    close = np.flatnonzero(dist[h] >= r-4e-14)
                    upper = norm[close].max() if r > 0 and len(close) else peak
                    all_peaks[t,curve,h,k] = peak
                    minor_rows.append((t,curve,j,clipped,h,k,len(norm),count,int(boundary.sum()),
                                       winner,peak,upper))
    write_csv("energy.csv","t curve J cutoff clipped pair E E_over_NJ",raw)
    write_csv("minor.csv","t curve J clipped h K n_pairs n_minor n_boundary argmax max_E_over_NJ boundary_inclusive_upper",
              minor_rows)
    growth = []
    for curve in CURVES:
        ts = np.array([t for t in TIMES if not scales(t,curve)[1]])
        for h in range(MAX_HEIGHT+1):
            for k in KS:
                selection = [(t,all_peaks[t,curve,h,k]) for t in ts if all_peaks[t,curve,h,k] is not None]
                if len(selection) < 2:
                    continue
                tvec,m = np.array(selection).T
                b, a = np.polyfit(np.log2(tvec),np.log2(m),1)
                slope, c = np.polyfit(tvec,np.log2(m),1)
                rmsp = np.mean((a + b*np.log2(tvec) - np.log2(m))**2)**.5
                rmse = np.mean((c + slope*tvec - np.log2(m))**2)**.5
                growth.append((curve,h,k,len(m),int(tvec[0]),int(tvec[-1]),m[0],m[-1],
                               max(m),b,rmsp,slope,rmse,
                               max(0.,max(np.log(m)/np.log(tvec))),max(m/tvec)))
    write_csv("growth.csv","curve h K n t0 t1 M0 M1 max_M power_t rms_log2_power power_N rms_log2_exp min_unit_power_t max_M_over_t",
              growth)
    fit_parameters(all_peaks,results,dist)


def fit_parameters(peaks, results, dist):
    thresholds, pars, continuous = [], [], []
    for include_clipped in (0,1):
        cases = [(t,c) for t in TIMES for c in CURVES if include_clipped or not scales(t,c)[1]]
        for C in (.5,1.,2.,3.,4.,6.,8.):
            for B in (0,1,2):
                candidates = []
                for k in KS:
                    heights, allowed = [], []
                    for t in TIMES:
                        values = [max_or_empty([peaks[t,c,h,k] for u,c in cases if u==t])
                                  for h in range(MAX_HEIGHT+1)]
                        hs = {h for h,v in enumerate(values) if v is not None and v <= C*(t/12)**B}
                        allowed.append(hs)
                        h = min(hs) if hs else None
                        heights.append(h)
                        thresholds.append((include_clipped,C,B,t,k,h))
                    common = set.intersection(*allowed)
                    const = min(common) if common else None
                    slope = None
                    if all(h is not None for h in heights):
                        frac = max(Fraction(h,t) for h,t in zip(heights,TIMES))
                        if all(int(t*frac) in hs for t,hs in zip(TIMES,allowed)):
                            slope = frac
                    candidates.append((k,const,slope))
                for k,h,s in candidates:
                    pareto = h is not None and not any(l<k and v is not None and v<=h
                                                       for l,v,_ in candidates)
                    pars.append((include_clipped,C,B,k,h,s.numerator if s is not None else None,
                                 s.denominator if s is not None else None,int(pareto)))
                lower = np.zeros(MAX_HEIGHT+1)
                upper = np.full(MAX_HEIGHT+1,np.inf)
                lower_key = [None]*(MAX_HEIGHT+1)
                for t,c in cases:
                    j,_ = scales(t,c)
                    m = math.floor(j)
                    vals = results[t,m]*(m/j)
                    bad = np.flatnonzero(vals > C*(t/12)**B)
                    upper = np.minimum(upper,j*np.max(dist,axis=1))
                    if len(bad):
                        for h in range(MAX_HEIGHT+1):
                            wi = bad[np.argmax(dist[h,bad])]
                            k = j*dist[h,wi]
                            if k > lower[h]:
                                lower[h] = k
                                lower_key[h] = (t,c,wi)
                for h,(lo,hi) in enumerate(zip(lower,upper)):
                    t,c,w = lower_key[h] or (None,None,None)
                    continuous.append((include_clipped,C,B,h,lo,hi,int(lo < hi-1e-10),t,c,w))
    write_csv("height_thresholds.csv","include_clipped C B t K min_h",thresholds)
    write_csv("parameters.csv","include_clipped C B K min_constant_h min_kappa_num min_kappa_den pareto_constant",pars)
    write_csv("radius_thresholds.csv","include_clipped C B h min_K max_K_exclusive feasible witness_t witness_curve witness_pair",
              continuous)


def max_or_empty(values):
    return max(values) if all(v is not None for v in values) else None


def run(mode,tmp):
    if mode == "energy":
        run_energy(tmp)
    elif mode == "caps":
        from cap_scan import run_caps
        run_caps(tmp)
    else:
        raise ValueError(mode)
