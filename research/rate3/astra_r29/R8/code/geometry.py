import json
from collections import defaultdict
from itertools import product
from math import acos, asin, ceil, cos, floor, pi, sin, sqrt
import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.integrate import quad


def mass(r):
    return r * r * (1 - r * r / 4) if r < sqrt(2) else 1.0


def beta(r):
    return 4 * asin(min(r, sqrt(2)) / 2)


def multiply(a, b):
    a, b = np.asarray(a), np.asarray(b)
    real = a[..., 0] * b[..., 0] - np.sum(a[..., 1:] * b[..., 1:], axis=-1)
    imag = a[..., :1] * b[..., 1:] + b[..., :1] * a[..., 1:] + np.cross(a[..., 1:], b[..., 1:])
    return np.concatenate((real[..., None], imag), axis=-1)


def conjugate(q):
    return np.asarray(q) * [1, -1, -1, -1]


def quaternion(u, theta, psi):
    return np.stack((np.sqrt(1 - u) * np.cos(theta), np.sqrt(u) * np.cos(psi),
                     np.sqrt(u) * np.sin(psi), np.sqrt(1 - u) * np.sin(theta)), axis=-1)


def hopf_and_covers():
    k = np.array([0, 0, 0, 1.0])
    left = np.array([2, 3, -1, 4]) / sqrt(30)
    right = np.array([3, -2, 2, 1]) / sqrt(18)
    v = multiply(multiply(conjugate(right), k), right)
    x = multiply(multiply(left, k), conjugate(left))
    count = 16384
    u = (np.arange(count) + 0.5) / count
    q = quaternion(u, pi * u * 37, pi * u * 83)
    z = multiply(multiply(left, q), right)
    y = multiply(multiply(z, v), conjugate(z))
    phi = np.arccos(np.clip(y @ x, -1, 1))
    dist = np.sqrt(u + (1 - np.sqrt(1 - u))**2)
    max_error = float(np.max(np.abs(dist - 2 * np.sin(phi / 4))))
    assert max_error < 1e-11
    mass_rows = []
    for r in (1 / 16, 1 / 4, 0.7, 1, sqrt(2)):
        observed = int(np.sum(dist <= r))
        assert abs(observed / count - mass(r)) <= 1 / count
        mass_rows.append([r, beta(r), mass(r), count, observed])
    cover_rows = []
    for r, s in ((0.25, 0.1), (0.7, 0.25), (1, 0.3), (sqrt(2), 0.3)):
        br, bs = beta(r), beta(s)
        centers = []
        rings = ceil(2 * br / bs)
        for theta in np.linspace(0, br, rings + 1):
            size = max(1, ceil(2 * pi * sin(theta) / bs))
            for phi_j in 2 * pi * np.arange(size) / size:
                centers.append([sin(theta) * cos(phi_j), sin(theta) * sin(phi_j), cos(theta)])
        zz = 1 - (1 - cos(br)) * u[:2048] * (count / 2048)
        yy = 2 * pi * np.arange(2048) * (sqrt(5) - 1) / 2
        directions = np.stack((np.sqrt(1 - zz**2) * np.cos(yy),
                               np.sqrt(1 - zz**2) * np.sin(yy), zz), axis=-1)
        worst = acos(float(np.min(np.clip(np.max(directions @ np.array(centers).T, axis=1), -1, 1))))
        assert worst <= bs and len(centers) >= mass(r) / mass(s) - 1e-10
        cover_rows.append([r, s, (r / s)**2, mass(r) / mass(s), len(centers), worst, bs])
    return {"hopf_max_error": max_error,
            "Haar": {"columns": ["r", "beta", "mass", "size", "count"], "rows": mass_rows},
            "covers": {"columns": ["r", "s", "ratio_squared", "mass_ratio", "centers",
                                   "max_sample_angle", "small_cap_angle"], "rows": cover_rows}}


def grid_in_balls(n, rng):
    e = 2**(-3 * n / 8)
    size = floor(1 / (1024 * e))
    theta = pi * np.arange(size) / size
    rot = quaternion(np.zeros(size), theta, np.zeros(size))
    axis = rng.normal(size=(size, 3))
    axis /= np.linalg.norm(axis, axis=1, keepdims=True)
    tmax = 2 * asin(e / 4)
    angles = []
    while len(angles) < size:
        t = tmax * rng.random()**(1 / 3)
        if rng.random() < (sin(t) / t)**2:
            angles.append(t)
    t = np.array(angles)
    perturb = np.column_stack((np.cos(t), np.sin(t)[:, None] * axis))
    points = multiply(rot, perturb)
    errors = []
    for shift in (0, 1, size // 2, size - 1):
        moved = multiply(rot[shift], points)
        target = (np.arange(size) + shift) % size
        decoded = np.rint(np.arctan2(moved[:, 3], moved[:, 0]) * size / pi).astype(int) % size
        assert np.all(decoded == target)
        errors.append(np.max(np.minimum(np.linalg.norm(moved - rot[target], axis=1),
                                         np.linalg.norm(moved + rot[target], axis=1))))
    assert max(errors) <= e / 2 and e < sin(pi / (2 * size))
    return points, [n, e, size, sin(pi / (2 * size)), float(max(errors)), float(np.log2(size - 1))]


def ball_phase(u, h):
    m = mass(h)
    if u >= m:
        return 0.0
    return 2 * asin(sqrt((m - u) / (1 - u))) / pi


def centered_count(n, fraction, offset):
    return min(n, max(0, floor(n * fraction / 2 - offset) - ceil(-n * fraction / 2 - offset) + 1))


def binned_counts(cuts, exponent, hball, arc, sample_size, rng):
    probabilities = []
    for lo, hi in zip(cuts, cuts[1:]):
        a, b = lo**exponent, hi**exponent
        def fraction(v):
            return ball_phase((a + (b - a) * v)**(1 / exponent), hball)
        ball = quad(fraction, 0, 1, epsabs=1e-12)[0]
        both = quad(lambda v: min(arc, fraction(v)), 0, 1, epsabs=1e-12)[0]
        # Categories (ball,arc) = (1,1),(1,0),(0,1),(0,0).
        probabilities.extend((b - a) * max(0, x) for x in (both, ball - both, arc - both, 1 - ball - arc + both))
    probabilities = np.array(probabilities)
    assert abs(probabilities.sum() - 1) < 1e-12
    return rng.multinomial(sample_size, probabilities / probabilities.sum()).reshape(-1, 4)


def joint_counts(rng):
    grids, shells, windows = [], [], []
    for n in (32, 40, 48):
        g, row = grid_in_balls(n, rng)
        grids.append(row)
        e = row[1]
        h = 2**(-2 * n / 5)
        width = 2**(-7 * n / 20)
        hb = 2**(-n / 4)
        arc = width / pi
        radii = sorted(set((e / 8, e / 2, e, hb, 0.5, 1.0, sqrt(2))))
        cut_switch = (mass(hb) - sin(width / 2)**2) / cos(width / 2)**2
        cuts = sorted(set([0, 1, h * h, mass(hb), max(0, cut_switch)] + [mass(r) for r in radii]))
        grid_u = g[:, 1]**2 + g[:, 2]**2
        grid_phase = (np.arctan2(g[:, 3], g[:, 0]) + pi / 2) % pi - pi / 2
        grid_ball = np.minimum(np.linalg.norm(g - [1, 0, 0, 0], axis=1),
                               np.linalg.norm(g + [1, 0, 0, 0], axis=1)) <= hb
        grid_arc = np.abs(grid_phase) <= width / 2
        a_n = min(2**n, (2**20) * (n + 1))
        p_count = 2**(3 * n // 4)
        offset = (sqrt(2) * (n + 1)) % 1
        for twice_rho in (2, 3):
            uniform = twice_rho * 2**(n - 1)
            cells = binned_counts(cuts, 1, hb, arc, uniform, rng)
            cells += binned_counts(cuts, 0.5, hb, arc, p_count, rng)
            total = a_n + len(g) + int(cells.sum())
            assert total == a_n + len(g) + uniform + p_count
            for r in radii:
                m = mass(r)
                selected = cells[:cuts.index(m)]
                count = a_n + int(np.sum(grid_u <= m)) + int(selected.sum())
                W = a_n + 2**n * m + p_count * sqrt(m)
                assert W / 3 <= count <= 5 * W
                shells.append([n, twice_rho, r, total, count, W, 3 * 2**(n - 1) * m])
            det_ball = centered_count(a_n, ball_phase(0, hb), offset)
            det_arc = centered_count(a_n, arc, offset)
            ball = det_ball + int(cells[:, :2].sum()) + int(grid_ball.sum())
            both = det_ball + int(cells[:cuts.index(mass(e)), :2].sum()) + int(np.sum(grid_ball & (grid_u <= mass(e))))
            packet = det_arc + int(cells[:cuts.index(h * h), ::2].sum()) + int(np.sum(grid_arc & (grid_u <= h * h)))
            expanded = min(mass(2 * hb), mass(2 * e))
            mu_plus = expanded * quad(lambda v: ball_phase(expanded * v, 2 * hb), 0, 1)[0]
            ball_bound = n + 1 + 2**n * hb**3 + p_count * hb**2 + hb / e
            int_bound = n + 1 + 2**n * mu_plus + p_count * sqrt(mu_plus)
            arc_bound = n + 1 + 2**n * width * h**2 + p_count * width * h
            windows.append([n, twice_rho, ball, ball_bound, both, int_bound, packet, arc_bound])
    return {"grid": {"columns": ["n", "e", "Q", "sin_half_spacing", "max_error", "information"], "rows": grids},
            "shell": {"columns": ["n", "twice_rho", "r", "total", "center_count", "W", "word_Haar_lower"],
                      "rows": shells},
            "joint": {"columns": ["n", "twice_rho", "ball", "ball_RHS", "intersection", "intersection_RHS",
                                  "packet", "packet_RHS"], "rows": windows}}


def ambient_boxes(rng):
    size = 131072
    e = 0.25
    u, theta, psi = rng.random((3, size))
    theta, psi = 2 * pi * theta, 2 * pi * psi
    sphere = quaternion(u, theta, psi)
    tube = quaternion(u * e**2, theta, psi)
    rows = []
    for angle in (0, pi / 7, pi / 3):
        axes = np.array([[0, 0, 0, 1], [sin(angle), cos(angle), 0, 0],
                         [cos(angle), -sin(angle), 0, 0], [0, 0, 1, 0]])
        for widths in ((0.8, 0.5, 0.25, 0.125), (0.6, 0.2, 0.2, 0.06)):
            center = np.array([0.96, 0.08, 0.04, 0.1])
            counts = [int(np.sum(np.all(np.abs((z - center) @ axes) <= np.array(widths) / 2, axis=1)))
                      for z in (sphere, tube)]
            d = float(np.prod(widths[1:]))
            rows.append([angle, widths, size, counts[0], counts[1], min(widths[0]**3, d**0.75), sqrt(d) / e])
    return {"columns": ["angle", "widths", "size", "absolute_count", "relative_count",
                        "absolute_RHS", "relative_RHS"], "rows": rows}


def canonical_shares():
    identity = np.array([1.0, 0, 0, 0])
    grid = np.array([[cos(pi * a / 4), 0, 0, sin(pi * a / 4)] for a in range(4)])
    turns = [np.array(x) / sqrt(2) for x in ([1, 1, 0, 0], [1, 0, 1, 0], [1, -1, 0, 0])]
    rows = []
    for r in (2, 3, 4):
        frames = [identity] + turns[:r - 1] + [identity]
        contexts = [defaultdict(set) for _ in range(r - 1)]
        errors = [[] for _ in range(r - 1)]
        for aggregate, first in product(range(3), product(range(4), repeat=r - 1)):
            shares = first + ((aggregate - sum(first)) % 4,)
            words = [multiply(multiply(frames[j + 1], grid[a]), conjugate(frames[j]))
                     for j, a in enumerate(shares)]
            for i in range(r - 1):
                others = shares[:i] + shares[i + 1:]
                contexts[i][others].add(shares[i])
                past, future = identity, identity
                for w in words[:i]:
                    past = multiply(w, past)
                for w in words[i + 1:]:
                    future = multiply(w, future)
                full = multiply(multiply(future, words[i]), past)
                decoded = int(np.argmax(np.abs(grid @ full)))
                assert (decoded - sum(others)) % 4 == shares[i]
                errors[i].append(min(np.linalg.norm(full - grid[aggregate]), np.linalg.norm(full + grid[aggregate])))
        for i in range(r - 1):
            assert len(contexts[i]) == 4**(r - 1)
            assert all(v == {(a - sum(z)) % 4 for a in range(3)} for z, v in contexts[i].items())
            rows.append([r, i + 1, len(contexts[i]), len(errors[i]), max(errors[i]), float(np.log2(3))])
    return {"columns": ["r", "i", "other_share_tuples", "decodes", "max_error", "conditional_information"],
            "rows": rows}


if __name__ == "__main__":
    rng = np.random.default_rng(290803)
    data = {**hopf_and_covers(), **joint_counts(rng), "boxes": ambient_boxes(rng),
            "canonical_shares": canonical_shares()}
    print(json.dumps({"[NUMERICAL]": data}, indent=1))
