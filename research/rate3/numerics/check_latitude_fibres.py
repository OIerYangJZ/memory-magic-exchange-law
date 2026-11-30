# Copied from outreach/mmx_longpair_investigation/ on 2026-10-06; only the output path changed (see ASTRA_README.md).
"""Exact level multiplicities for projective Clifford+T parity balls.

Only matrix and level equality are tested here, not an asymptotic bound.
The direction vectors are normalized implicitly; their normalization is a
common positive factor and therefore does not alter equality of latitudes.
No floating-point comparison is used for grouping or endpoint recognition.
"""
from __future__ import annotations
from collections import Counter
from pathlib import Path
import json
from exact_rotations import shells


def scalar_canonical(k: int, a: int, b: int) -> tuple[int, int, int]:
    while k > 0 and a % 2 == 0 and b % 2 == 0:
        k -= 1
        a //= 2
        b //= 2
    return (k, a, b)


def dot_level(matrix: tuple[int, ...], x: tuple[int, int, int],
              y: tuple[int, int, int]) -> tuple[int, int, int]:
    k, *entries = matrix
    a = b = 0
    for i in range(3):
        for j in range(3):
            z = x[i] * y[j]
            a += z * entries[2 * (3 * i + j)]
            b += z * entries[2 * (3 * i + j) + 1]
    return scalar_canonical(k, a, b)


def fold_sign(key: tuple[int, int, int]) -> tuple[int, int, int]:
    k, a, b = key
    return min(key, (k, -a, -b))


def is_endpoint(key: tuple[int, int, int], x: tuple[int, int, int],
                y: tuple[int, int, int]) -> bool:
    k, a, b = key
    return (2*a*b == 0 and
            a*a + 2*b*b == (sum(v*v for v in x)*sum(v*v for v in y)) * 4**k)


def main(max_t: int = 10) -> dict:
    all_shells = shells(max_t)
    cases = [
        ('Clifford_axis', (0, 0, 1), (0, 0, 1)),
        ('body_diagonal', (1, 1, 1), (1, 1, 1)),
        ('two_general_directions', (1, 2, 3), (2, -1, 1)),
        ('two_other_directions', (1, 2, 4), (2, 3, 7)),
    ]
    rows = []
    for t in range(max_t + 1):
        words = set().union(*all_shells[t::-2])
        assert len(words) == 24 * (2**(t+1) - 1)
        for name, x, y in cases:
            signed = Counter(dot_level(g, x, y) for g in words)
            folded = Counter()
            for key, multiplicity in signed.items():
                folded[fold_sign(key)] += multiplicity
            assert sum(folded.values()) == len(words)
            interior = {k: n for k, n in folded.items() if not is_endpoint(k, x, y)}
            ordered_equal_abs_pairs = sum(n*n for n in folded.values())
            assert ordered_equal_abs_pairs <= max(folded.values()) * len(words)
            rows.append({
                't': t, 'case': name, 'word_count': len(words),
                'signed_level_count': len(signed),
                'absolute_level_count': len(folded),
                'largest_signed_fibre': max(signed.values()),
                'largest_absolute_fibre': max(folded.values()),
                'largest_nonendpoint_absolute_fibre': max(interior.values(), default=0),
                'ordered_equal_abs_pairs': ordered_equal_abs_pairs,
                'ordered_equal_abs_offdiag_pairs': ordered_equal_abs_pairs - len(words),
                'equal_abs_pairs_per_word': ordered_equal_abs_pairs / len(words),
            })
        if t % 2 == 0:
            print('t=', t, 'words=', len(words), 'cases=', len(cases), flush=True)
    return {
        'scope': 'Exact finite checks only. No asymptotic estimate is inferred.',
        'exact_grouping': True,
        'degrees_or_norm_equations_sampled_by_this_script': False,
        'matrices_enumerated_in_all_shells': sum(map(len, all_shells)),
        'rows': rows,
    }


if __name__ == '__main__':
    result = main()
    dest = (Path(__file__).resolve().parent/'data'/'astra_longpair'/'latitude_fibre_checks.json')
    dest.write_text(json.dumps(result, indent=2))
    print(json.dumps({'records': len(result['rows']), 'output': str(dest)}, indent=2))
