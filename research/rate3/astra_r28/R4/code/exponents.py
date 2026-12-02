import math
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

from tables import numerical_table


def solve(rows):
    matrix = [list(map(Q, row)) for row in rows]
    size = len(matrix)
    for col in range(size):
        pivot = next((i for i in range(col, size) if matrix[i][col]), None)
        if pivot is None:
            return None
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        scale = matrix[col][col]
        matrix[col] = [entry / scale for entry in matrix[col]]
        for i in range(size):
            if i != col:
                scale = matrix[i][col]
                matrix[i] = [x - scale * y for x, y in zip(matrix[i], matrix[col])]
    return tuple(row[-1] for row in matrix)


def vertices(rows):
    dimension = len(rows[0]) - 1
    result = set()
    for active in combinations(rows, dimension):
        x = solve(active)
        if x is not None and all(
            sum(a * b for a, b in zip(row, x)) <= row[-1] for row in rows
        ):
            result.add(x)
    return sorted(result)


def moment():
    # Coordinates (g,u,p), half-spaces A x <= b.
    a = Q(8, 5)
    for side in (0, 1):
        if side == 0:
            rows = [(-1, 0, 0, 0), (1, 0, 0, a), (-1, 3, 0, -Q(2, 5))]
        else:
            rows = [(-1, 0, 0, -a), (1, 0, 0, 2), (3, 3, 0, 6)]
        rows.extend([(0, -1, 0, 0), (0, 0, -1, 0), (0, -1, 1, 0)])
        points = vertices(rows)
        for rank in range(1, 5):
            values = []
            for g, u, p in points:
                y = g - Q(2, 5) - 3 * u if side == 0 else 6 - 3 * g - 3 * u
                gamma = min(a, g)
                m = max(a, g)
                w = max(a - g, 0)
                h = max(g - a, 0)
                projection = (0, y + 2 - m - p, 2*y - gamma + 4 - 2*m - p, 4*y - 2*gamma)
                if side == 0:
                    table = (0, g - 3*u - p, g - 6*u - p, 2*g - a - 12*u)
                    offset_maximum = max((a - g)/2, y + 2 - 2*g)
                else:
                    table = (0, a - 4*h - 3*u - p, a - 8*h - 6*u - p, a - 12*h - 12*u)
                    offset_maximum = max(0, y + 2 - 2*a)
                assert projection == table
                assert offset_maximum <= w
                values.append((w + 4*p, w + 4*p + table[rank-1]))
            zero, positive = map(max, zip(*values))
            assert max(zero, positive) <= a
            emit("moment", {"g": "<=a" if side == 0 else ">=a", "rank": rank},
                 vertices=len(points), zero_branch=zero, signed_branch=positive, supremum=max(zero, positive))


def sections():
    # Coordinates (g,y,w), with xi fixed.
    a = Q(8, 5)
    xi = Q(1, 25)
    for divisor in (20, 16):
        delta = xi / divisor
        s = xi - 2*delta
        rows = [(-1, 0, 0, 0), (1, 0, 0, a), (0, -1, 0, 0),
                (-1, 1, 0, -Q(2, 5) + 3*delta), (1, 0, 2, a), (0, 0, -1, -s)]
        points = vertices(rows)
        for rank in range(1, 5):
            costs = []
            for g, y, w in points:
                offset = max(w, y + 2 - 2*g - w)
                assert offset <= a - g - xi + 5*delta
                normal = (0, y + 2 - a + delta, 2*y - g + 4 - 2*a + delta, 4*y - 2*g)
                bound = (0, g + 4*delta, g + 7*delta, 2*g - a + 12*delta)
                assert normal[rank-1] <= bound[rank-1]
                costs.append(max(0, normal[rank-1]) + offset + delta)
            heavy, small, large = a - 3*delta, a - delta, max(costs)
            assert max(heavy, small, large) <= a - delta
            emit("sections", {"xi": xi, "xi/delta": divisor, "rank": rank}, vertices=len(points),
                 heavy_exponent=heavy, small_exponent=small, large_exponent=large)


def constants():
    a, xi = Q(8, 5), Q(1, 25)
    monomials = sorted(e for e in product(range(3), repeat=4)
                       if sum(e) <= 2 and e != (0, 2, 0, 0))
    sums = tuple(map(sum, zip(*monomials)))
    assert (len(monomials), sums) == (14, (6, 4, 6, 6))
    emit("monomials", {}, dimension=len(monomials), degree_sum=sum(sums),
         radial_degree=sums[0], tangent_degree=sums[1], u_degree=sums[2], v_degree=sums[3])
    emit("det_exponents", {"a": a, "xi": xi}, affine_constant=8-5*a, affine_v=-3-2*2,
         lambda_power=2*sums[0]+sums[1], transverse_power=sum(sums[2:]),
         norm_exponent=44-28*a+16*xi, critical_xi=Q(1, 20))
    for degree in (2, 10, 50, 100, 200):
        h = [1] + [(j+1)**2 - (j-1)**2 for j in range(1, degree+1)]
        total = sum(j * (h[j]-h[j-1]) for j in range(1, degree+1))
        pairs = comb(h[-1], 2)
        assert total == 2*degree*(degree+1)-1
        emit("curve", {"D": degree}, H=h[-1], degree_sum=total, vandermonde_power=pairs,
             threshold=Q(2*total, pairs), norm_exponent=2*total-Q(51, 100)*pairs)
    for b in (Q(53, 200), Q(13, 50), Q(1, 4)):
        coefficient = Q(3, 4) * (1 + b)
        emit("packet", {"b": b}, xi_term=3*b, t4_term=1-3*b, coefficient=coefficient,
             saving_coefficient=1-coefficient, exponent_at_xi=xi*coefficient)
    d = xi / 20
    s = a - d/3
    assert a-d+2*(a-s) == s
    emit("rate", {"d": d}, narrow_exponent=a-d, wider_exponent=s, mesh_exponent=2*(a-s),
         T_exponent=s/4, rate=4/s, product_2501_2399=2501*2399)
    tau = Q(1, 1280)
    for d in (Q(1, 921), Q(1, 768), Q(1, 10)):
        direct = (Q(5, 2)+3*d/2)*(Q(6, 5)-tau)-2
        split = 1+3*d/2-5*tau/2
        coef = split-(Q(5, 2)+d)/2
        assert direct == 1-Q(1, 512)+Q(921, 512)*d
        emit("mixed", {"d": d}, covering=direct, splitting=split, coefficient=coef,
             target=-Q(1, 4)-d/2, beta=Q(5, 2)+d)
    emit("lift", {}, fourth_moment=8-3*a, mixed_tau=Q(1, 80)/16, mixed_tau_from_R=Q(1, 20)/64,
         cap_saving=Q(5, 2)*tau, limiting_d=Q(5, 3)*tau, two_round_rate=Q(5, 2)+Q(1, 768))
    pi_bound = 16*(Q(1, 5)-Q(1, 3*5**3))-Q(4, 239)
    assert pi_bound > Q(157, 50) and Q(157, 50)**4 > 96
    emit("ideal_ball", {}, pi_lower=pi_bound, pi_fourth_lower=Q(157, 50)**4, threshold=96)


def entropy(counts):
    total = sum(counts)
    return sum(-n/total * math.log2(n/total) for n in counts if n)


def information():
    for order in (1, 2, 3):
        contexts = defaultdict(Counter)
        for x in product(range(1, 5), repeat=2):
            for first, second in product(product(range(5), repeat=2), repeat=2):
                third = tuple((v-a-b) % 5 for v, a, b in zip(x, first, second))
                shares = [first, second, third]
                a = shares.pop(order-1)
                contexts[tuple(shares)][a] += 1
        assert all(len(v) == 16 and set(v.values()) == {1} for v in contexts.values())
        emit("sharing", {"Q": 5, "m": 2, "r": 3, "i": order}, contexts=len(contexts),
             conditional_support=16, conditional_entropy=entropy(next(iter(contexts.values())).values()))
    costs = (0, 1, 2, 4, 8, 11)
    joint = ((9, 3, 0, 0, 1, 0), (0, 2, 5, 1, 0, 1), (1, 0, 1, 3, 0, 4))
    rows = [sum(row) for row in joint]
    cols = list(map(sum, zip(*joint)))
    mut = entropy(rows) + entropy(cols) - entropy([v for row in joint for v in row])
    expected_cost = Q(sum(k*n for k, n in zip(costs, cols)), sum(cols))
    for lam in (Q(2, 5), Q(1), Q(3, 2)):
        cut = math.ceil(math.log2(len(rows))/lam)
        low_partition = sum(2**(-float(lam)*k) for k in costs if k <= cut)
        bound = float(lam * expected_cost) + 1 + math.log2(max(1, low_partition))
        assert mut <= bound
        emit("gibbs", {"lambda": lam}, cutoff=cut, expected_cost=expected_cost,
             mutual_information=mut, truncated_partition=low_partition, upper_bound=bound)


if __name__ == "__main__":
    emit = numerical_table()
    moment()
    sections()
    constants()
    information()
