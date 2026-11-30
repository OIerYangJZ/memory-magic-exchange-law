# Copied from research/rate3/Astra/ on 2026-10-07; only data/output paths changed (see ASTRA_README.md).
"""Independent checks for the positive Funk--Poisson diagnostic model.

The theorem is proved in ../PROOF_UPDATE.md. Finite floating-point checks
below do not establish its asymptotic conclusion. No Hecke data are used.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np


def exact_binomial_checks(nmax: int = 1000) -> dict:
    b = Fraction(1)
    for n in range(1, nmax + 1):
        b *= Fraction(2 * n - 1, 2 * n)
        assert Fraction(1, 4 * n) <= b * b <= Fraction(1, n + 1)
        assert (4 * n + 1) * b * b <= 4
        p = b if n % 2 == 0 else -b
        kappa = (1 + 2 * p) / 3
        if n >= 2:
            assert kappa >= Fraction(1, 8)
    return {"nmax": nmax, "all_exact_inequalities_pass": True}


def model_sum(L: int, multiple: int = 40) -> dict:
    if L < 4 or L & (L - 1):
        raise ValueError("L must be a power of two at least four")
    n = np.arange(1, multiple * L // 2 + 1, dtype=float)
    b = np.cumprod((2 * n - 1) / (2 * n))
    p = b * np.where(np.arange(1, len(n) + 1) % 2 == 0, 1.0, -1.0)
    j = 2 * n
    s = j / L
    e = np.exp(-s)
    kappa = (1 + 2 * p) / 3
    multiplier = math.sqrt(L) * p * (e - e * e)
    assert np.max(np.abs(multiplier)) <= math.sqrt(2)
    # S/(a^2 N L^2), where N=L^3 and a=1/16.
    summands = e * (e - e * e) ** 2 * (2 * j + 1) * p * p * kappa * kappa
    ratio = float(np.sum(summands) / L)
    # Omitted even j > M: d_j P_j(0)^2 <= 4, kappa^2 <= 1.
    M = int(j[-1])
    tail_bound = 4 / L * math.exp(-3 * (M + 2) / L) / (-math.expm1(-6 / L))
    limit = 1 / (135 * math.pi)
    return {
        "L": L,
        "N": L ** 3,
        "max_degree": M,
        "S_over_a2_N_L2_partial": ratio,
        "tail_bound_for_ratio": tail_bound,
        "proved_limit": limit,
        "relative_difference_from_limit": ratio / limit - 1,
        "max_abs_nonconstant_multiplier_without_a_sqrtN": float(np.max(np.abs(multiplier))),
    }


def main() -> None:
    # Independent exact evaluation of integral exp(-s)(exp(-s)-exp(-2s))^2.
    integral = Fraction(1, 3) - Fraction(2, 4) + Fraction(1, 5)
    assert integral == Fraction(1, 30)
    results = {
        "scope": "Abstract positive-operator model, NOT the actual Clifford+T Hecke operator.",
        "a": "1/16",
        "exact_checks": exact_binomial_checks(),
        "integral": str(integral),
        "runs": [model_sum(2 ** m) for m in range(3, 14)],
        "status": "Auxiliary model theorem only; EP and equation (13) are not proved or disproved.",
    }
    out = (Path(__file__).resolve().parent/'data'/'astra_endpoint'/'funk_model_results.json')
    out.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
