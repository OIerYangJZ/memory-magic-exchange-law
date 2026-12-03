import csv
import sys
from collections import Counter
from itertools import product
from math import isqrt


def sign_at_plus(a, b):
    if not b:
        return (a > 0) - (a < 0)
    if b < 0:
        return -sign_at_plus(-a, -b)
    if a >= 0:
        return 1
    return 1 if 2 * b * b > a * a else -1


def unit_for_radius(radius):
    a, b = 1, 0
    while True:
        next_a, next_b = 3 * a + 4 * b, 2 * a + 3 * b
        if sign_at_plus(next_a - radius, next_b) > 0:
            return a, -b
        a, b = next_a, next_b


def coordinate_candidates(d_a):
    for a in range(-isqrt(d_a), isqrt(d_a) + 1):
        limit_b = isqrt((d_a - a * a) // 2)
        for b in range(-limit_b, limit_b + 1):
            yield a, b


def signed_roots(value):
    root = isqrt(value)
    if root * root == value:
        yield root
        if root:
            yield -root


def gaussian_norm(norm):
    limit = isqrt(norm)
    for real in range(-limit, limit + 1):
        for imag in signed_roots(norm - real * real):
            yield real, imag


def binary_representations(e, f):
    # beta = p + sqrt(2) q, p*conjugate(q) = H + iG.
    if e == 0 and f == 0:
        yield 0, 0, 0, 0
        return
    if e <= 0 or e * e <= 2 * f * f or f % 2:
        return
    half_f = f // 2
    if half_f == 0:
        for real, imag in gaussian_norm(e):
            yield real, imag, 0, 0
    discriminant = e * e - 8 * half_f * half_f
    limit = isqrt(discriminant // 8)
    for g in range(-limit, limit + 1):
        for v in signed_roots(discriminant - 8 * g * g):
            if (e + v) % 4 or e + v <= 0:
                continue
            norm_q = (e + v) // 4
            for x, y in gaussian_norm(norm_q):
                real = half_f * x - g * y
                imag = half_f * y + g * x
                if real % norm_q == 0 and imag % norm_q == 0:
                    yield real // norm_q, imag // norm_q, x, y


def trace_counts(n):
    radius = 1 << (n // 4)
    inv_h = 1 << (3 * n // 8 - 2)
    u_a, u_b = unit_for_radius(radius)
    t_a, t_b = 2 * radius - u_a, -u_b
    d_a = 4 * radius * radius - t_a * t_a - 2 * t_b * t_b
    d_b = -2 * t_a * t_b
    total = pole = 0
    for z_a, z_b in coordinate_candidates(d_a):
        if z_a % 2 != t_a % 2:
            continue
        e, f = d_a - z_a * z_a - 2 * z_b * z_b, d_b - 2 * z_a * z_b
        # (e + f sqrt(2)) h^(-4) <= S^2 (4 h^(-2) - 1).
        in_tube = sign_at_plus(e * inv_h**4 - radius**2 * (4 * inv_h**2 - 1),
                               f * inv_h**4) <= 0
        for a, b, x, y in binary_representations(e, f):
            if (a - z_a) % 2 or (b - z_a) % 2 or (t_b - x - y + z_b) % 2:
                continue
            total += 1
            pole += in_tube
    return n, u_a, u_b, total, pole


def exhaustive_ternary(n):
    # (S, T_a, T_b, d_a, d_b, h^(-1)), d = 4 S^2 - T^2.
    parameters = {8: (4, 7, 0, 15, 0, 2), 16: (16, 29, 2, 175, -116, 16)}
    radius, t_a, t_b, d_a, d_b, inv_h = parameters[n]
    rows = []
    for a, b in coordinate_candidates(d_a):
        e, f = d_a - a * a - 2 * b * b, d_b - 2 * a * b
        if e >= 0 and e * e >= 2 * f * f:
            rows.append((a, b))
    counts = Counter()
    for (a, x), (b, y), (z, w) in product(rows, repeat=3):
        if a * a + b * b + z * z + 2 * (x * x + y * y + w * w) != d_a:
            continue
        if 2 * (a * x + b * y + z * w) != d_b:
            continue
        if (z - a) % 2 or (z - b) % 2 or (t_a - a - b + z) % 2 or (t_b - x - y + w) % 2:
            continue
        counts["total"] += 1
        # (T^2 + z_+^2)/(4 S^2) >= (1 - h^2/2)^2.
        scalar = (t_a * t_a + 2 * t_b * t_b + z * z + 2 * w * w) * inv_h**4
        radical = 2 * (t_a * t_b + z * w) * inv_h**4
        threshold = radius**2 * (2 * inv_h**2 - 1)**2
        counts["pole"] += sign_at_plus(scalar - threshold, radical) >= 0
    return counts["total"], counts["pole"]


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("n", "u_a", "u_b", "trace_words", "pole_tube_words"))
    for depth in (8, 16, 24, 32, 40):
        row = trace_counts(depth)
        if depth in (8, 16):
            assert row[-2:] == exhaustive_ternary(depth)
        writer.writerow(row)
