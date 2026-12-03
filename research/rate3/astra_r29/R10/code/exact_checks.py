from fractions import Fraction as F
from itertools import product
from math import comb
import json


def positive(x):
    return max(F(0), x)


def widths(u, v, k):
    return min(positive(u-k)/4, positive(v-k)/2)


def profile(a):
    if a <= F(381, 1040):
        return 1-F(619, 381)*a
    if a <= F(27, 64):
        return (31-36*a)/44
    if a <= F(9, 20):
        return F(1, 2)-a/3
    if a <= F(1, 2):
        return F(11, 16)-3*a/4
    return F(5, 16) if a <= F(3, 2) else F(0)


def monomials():
    rows = []
    for degree in (1, 2, 3, 4, 6, 10, 20, 32):
        indices = [(i, j, k, l) for i in range(2) for j in range(degree+1-i)
                   for k in range(degree+1-i-j) for l in range(degree+1-i-j-k)]
        sums = [sum(index[t] for index in indices) for t in range(4)]
        i_sum = comb(degree+2, 3)
        l_sum = (degree+1)*i_sum//2
        assert sums == [i_sum, l_sum, l_sum, l_sum]
        assert len(indices) == sum((r+1)**2 for r in range(degree+1))
        rectangle = sum(i+j for i, j in product(range(degree+1), repeat=2))
        local_sum = sum(r*(r+1)**2 for r in range(degree+1))
        assert rectangle == degree*(degree+1)**2
        assert local_sum == degree*(degree+1)*(degree+2)*(3*degree+5)//12
        rows.append([degree, len(indices), *sums, rectangle, local_sum])
    return rows


def local_degree_sum(count):
    value = 0
    degree = 0
    while count:
        used = min(count, degree+1)
        value += used*degree
        count -= used
        degree += 1
    return value


def blocks():
    rows = []
    for r in (4, 12, 40, 120):
        for j in (1, 2, 3):
            n = sum((v+1)**2 for v in range(r-j+1, r+1))
            target = sum(v*(v+1)**2 for v in range(r-j+1, r+1))
            bound = r*(r+1)**2 if j == 1 else local_degree_sum(n)
            rows.append([r, j, n, bound, target, bound-target])
    return rows


def curve_columns():
    rows = []
    for m in (1, 4, 16, 64):
        for s in (2, 4):
            columns = list(product(range(m+1), range(s)))
            h = len(columns)
            i = sum(a for a, b in columns)
            j = sum(b for a, b in columns)
            det_degree = comb(h, 2)
            assert (i, j) == (s*m*(m+1)//2, (m+1)*s*(s-1)//2)
            rows.append([m, s, h, i, j, det_degree, F(i,det_degree), F(j,det_degree)])
    return rows


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1)**i*x*determinant([row[:i]+row[i+1:] for row in matrix[1:]])
               for i, x in enumerate(matrix[0]))


def valuation(x, p):
    order = 0
    while x and x % p == 0:
        x //= p
        order += 1
    return order


def rectangle_instances():
    rows = []
    for r in (1, 2, 3, 4):
        for p, level in ((3, 1), (5, 2)):
            t = p**level
            vandermonde = determinant([[(t*i)**a for a in range(r+1)] for i in range(r+1)])
            # det(V tensor V) = det(V)^(2(r+1)).
            val = 2*(r+1)*valuation(vandermonde, p)
            if r == 1:
                pts = list(product(range(2), repeat=2))
                rect = [[(t*i)**a*(t*j)**b for a,b in pts] for i,j in pts]
                assert valuation(determinant(rect), p) == val
            baseline = level*r*(r+1)**2
            assert val >= baseline
            rows.append([r, p, level, val, baseline])
    return rows


def paired_determinants():
    def coordinates(a,b,c,d):
        # (a+bk)+i(c+dk) in the basis (1,i,j,k).
        return [a,c,-d,b]

    def right_k(row):
        a,b,c,d = row
        return [-d,c,-b,a]

    cases = [(1,0,0,0,0,0,1,0), (7,0,0,0,0,0,1,0), (7,7,0,0,0,0,7,0),
             (3,-1,2,4,1,5,-4,2), (1,1,2,2,3,3,6,6)]
    result = []
    for a,b,c,d,p,q,s,t in cases:
        n,m = coordinates(a,b,c,d),coordinates(p,q,s,t)
        delta = determinant([n,right_k(n),m,right_k(m)])
        real,imag = a*s-b*t-c*p+d*q,a*t+b*s-c*q-d*p
        assert abs(delta) == real**2+imag**2
        order = valuation(abs(delta),7) if delta else None
        if order is not None:
            assert order % 2 == 0
        result.append([n,m,delta,real,imag,order])
    return result


def terminal_grid():
    rows = []
    for den in (12, 24, 36, 48):
        for k_index in range(0, den//4+1):
            k = F(k_index, den)
            optimum = (1+20*k)/12
            at_u, at_v = (1-k)/3, (1+2*k)/6
            witness = min(2*at_v, 2*k+widths(at_u,at_v,k))
            largest = F(-1)
            count = 0
            for ui in range(den//2+1):
                for vi in range(ui+1):
                    for wi in range(min(vi, den-2*ui-vi)+1):
                        u, v, w = F(ui,den), F(vi,den), F(wi,den)
                        value = min(v+w, 2*k+widths(u,v,k))-v+w
                        largest = max(value, largest)
                        count += 1
            assert largest <= optimum == witness
            rows.append([den, k, count, largest, optimum, at_u, at_v])
    return rows


def parameter_checks():
    rows = []
    for a in (F(381,1040), F(3,8), F(31,80), F(2,5), F(27,64), F(11,25), F(9,20)):
        b0 = 2*a-F(3,4)
        top = min((25*a-9)/11,a/3)
        eta = (max(0,b0)+top)/2
        k = F(2,3)*positive(eta-b0)
        t = 2-5*a+3*eta
        d = F(1,2)-a
        assert F(1,2)-a/4-top/4 == profile(a)
        assert t-10*k == (25*a-9-11*eta)/3
        assert 4*d-t == a-3*eta
        if a < F(9,20):
            assert t-10*k > 0 and 4*d-t > 0 and a-3*eta > 0
        cost = eta+3*(F(3,8)-a)+F(1,80) if a <= F(3,8) else 0
        if a <= F(3,8):
            assert t/4-cost == (7*a-eta-F(51,20))/4 > 0
        dgap_max = F(-1)
        dgap_cases = 0
        for ui in range(37):
            for vi in range(ui+1):
                for wi in range(min(vi,72-2*ui-vi)+1):
                    u,v,w = (t*i/72 for i in (ui,vi,wi))
                    gap = 2*k+widths(u,v,k)-positive(min(v,d)-w)-t/4
                    dgap_max = max(dgap_max, gap)
                    dgap_cases += int(v>d)
        assert dgap_max <= 0
        rows.append([a, b0, top, eta, k, t, t-10*k, 4*d-t, t/4-cost,
                     dgap_cases, dgap_max, profile(a)])
    return rows


def model_rows():
    rows = []
    for a, eta, h, x in ((F(3,8), F(15,536), F(25,536), F(105,536)),
                         (F(3,8), F(3,88), F(5,88), None),
                         (F(31,80), F(1,16), F(3,80), None),
                         (F(2,5), F(28,335), F(1,10)-F(9,8)*F(28,335), None)):
        r, l, d = F(1,2)-2*a+2*eta, F(1,2)-a+eta, F(1,2)-a
        u = d-h
        if x is None:
            w = v = (r+l+2*h)/2
        else:
            w, v = h+max(r,l-x), h+r+x
        k = F(2,3)*positive(eta-2*a+F(3,4))
        t = r+l+2*d
        assert w+v+2*u == t and w <= v <= u <= d
        c = min(v+w, 2*k+widths(u,v,k))-v+w
        unsummed_old = min(v+w,2*k+positive(u-k)/4)
        rows.append([a, eta, r, l, d, h, t, u, u, v, w, k, widths(u,v,k), c,
                     a-eta-v+w, w-v, a-eta+t/4, unsummed_old])
    assert rows[0][14:16] == [F(162,536),F(-24,536)]
    assert rows[-1][-1] == 3*F(28,335)/4
    return rows


def determinant_exponents():
    rows = []
    for a, b in ((F(3,8),F(15,536)),(F(31,80),F(1,16)),(F(2,5),F(28,335)),
                 (F(3,8)+F(1,200),F(0)),(F(9,20),F(3,20))):
        gamma = b-2*a+F(3,4)
        for d in (2,7,29,100):
            i = comb(d+2,3)
            l = F((d+1)*i,2)
            tabulated = (F(3,2)-4*a+2*b)*l+(F(1,2)-a+b)*i
            from_columns = F(3*l+i,2)+(-a+b)*(i+2*l)-2*a*l
            assert from_columns == tabulated == i*((d+1)*gamma+F(1,2)-a+b)
            k = F(2,3)*positive(gamma)+F(1,200)
            local = k*sum(r*(r+1)**2 for r in range(d+1))
            rows.append([a,b,d,tabulated,gamma/6,k/4,local])
    return rows


def endpoints():
    result = []
    s = F(31,80)
    branch_ends = (F(0),F(381,1040),F(3,8),s,F(27,64),F(9,20),F(1,2),F(1),F(3,2))
    for c in branch_ends:
        g = (31-36*c)/44
        f = profile(c)
        test = s if c <= s else 1-(1/s-1)*c
        assert f >= max(0,1-2*c,g) and f >= test
        result.append([c,f,g,f-g,f-(1-2*c),f-test])
    def exponent(n,L):
        return max(0,n-2*L,F(31*n,44)-F(9*L,11))

    for L in range(0,81):
        for n in range(0,81):
            if n:
                assert 0 <= exponent(n,L)-exponent(n-1,L) <= 1
            if L:
                assert 0 <= exponent(n,L-1)-exponent(n,L) <= 2
            if L == (n*s)//1:
                assert exponent(n,L) >= L
    return result


def transverse_model():
    a = F(3,8)
    y = (a-F(1,4))/9
    b = F(3,4)-a-y
    e = a+y
    h = F(4,72)
    r,l,d = F(1,2)-2*b,F(1,2)-b,F(1,2)-e
    z = F(14,72)
    u,v,w = d-h,h+r+z,h+max(r,l-z)
    rotations = [-a-e+2*b,-a-2*b+e]
    assert [72*n for n in (u,u,v,w)] == [4,4,2,0]
    assert 2*u+v+w == r+l+2*d and 72*(w-v) == -2
    assert [72*n for n in rotations] == [-3,-51]
    return [[a,y,b,e,h,r,l,d,z,u,u,v,w,rotations]]


def section_checks():
    # R-exponents satisfy (2), (3), (4) in I8/03.
    rows = []
    for a, xi in ((F(3,2),F(3,22)), (F(31,20),F(1,4)), (F(9,5),F(29,50))):
        h = 8-5*a
        p0 = (h+3*xi)/4
        maxima = [None]*4
        counts = [0,0]
        for gi, ui in product(range(41),range(7)):
            g, u = F(gi,20), xi*ui/6
            if (g > a and u > 0) or (g <= a and g > a-2*u):
                continue
            b = positive(a-g-u-xi) if g <= a else 0
            gamma = min(g,a)
            for pi in range(21):
                p = p0+F(pi,40)
                y = min(6-4*a+g+3*u-3*p,6-3*g-3*p)
                if y < 0:
                    continue
                counts[int(g>a)] += 1
                l0,s0 = (1-a+u,1-a) if g <= a else (1-g,1-g)
                x2 = max(0,p-1-l0+y)
                x3 = max(0,2*p-2-l0-s0+y)
                for i, z in enumerate((0,2*y-x2,3*y-gamma-x3,4*y-2*gamma)):
                    value = z+b+4*p-(a+h+2*xi)
                    assert value <= 0
                    maxima[i] = value if maxima[i] is None else max(maxima[i], value)
        rows.append([a,xi,p0,*counts,*maxima])
    return rows


def main():
    points = [F(1,4), F(381,1040), F(3,8), F(31,80), F(2,5), F(27,64),
              F(9,20), F(1,2), F(1), F(3,2), F(3,2)+F(1,100)]
    assert profile(F(3,8)) == F(35,88) == F(107,268)-F(9,5896)
    assert profile(F(31,80)) == F(31,80)
    assert profile(F(2,5)) == F(83,220)
    assert F(80,31)-F(121,47) == F(9,1457)
    assert F(8,3)-F(80,31) == F(8,93)
    tables = {
        "D,h,I,L1,L2,L3,rectangle,sum_rectangle": monomials(),
        "r,j,n,block_valuation_per_level,telescoping_sum,difference": blocks(),
        "m,s,h,I,J,M,I_over_M,J_over_M": curve_columns(),
        "r,p,level,grid_det_valuation,lower_bound": rectangle_instances(),
        "n,m,paired_determinant,E_det_real,E_det_k,valuation_at_7": paired_determinants(),
        "grid,k,tuples,grid_max,exact_max,u_at_max,v_at_max": terminal_grid(),
        "a,b0,eta_star,eta,k,T,T_minus_10k,4d_minus_T,T_over_4_minus_seed,v_gt_d_samples,max_terminal_excess,f": parameter_checks(),
        "a,eta,r,l,d,h,T,t1,t2,t3,t4,k,Dk,weighted_discard,midpoint_exponent,phase_exponent,base_cost,unweighted_u_only_min": model_rows(),
        "a,b,D,column_exponent,archimedean_D4_coefficient,local_D4_coefficient,all_linear_local_exponent":determinant_exponents(),
        "A,xi,P,g_le_A_samples,g_gt_A_samples,excess_rank1,excess_rank2,excess_rank3,excess_rank4": section_checks(),
        "a,f,g": [[a,profile(a),(31-36*a)/44] for a in points],
        "c,f,g,f_minus_g,f_minus_volume,f_minus_strict_test":endpoints(),
        "a,y,b,e_exponent,h,r,l,d,unit_decay,t1,t2,t3,t4,rotation_exponents":transverse_model(),
        "s,rate,rate_minus_121_over_47,8_over_3_minus_rate":
            [[F(31,80),F(80,31),F(9,1457),F(8,93)]],
    }
    print(json.dumps({"[NUMERICAL]": tables}, default=str, indent=1))


if __name__ == "__main__":
    main()
