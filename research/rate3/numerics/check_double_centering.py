# Copied from outreach/mmx_longpair_investigation/ on 2026-10-06; only the output path changed (see ASTRA_README.md).
"""Consistency checks for the doubly-centered off-resonance decomposition.

All quadratures are floating-point diagnostics. No asymptotic assertion or
uniform supremum is inferred from these finite computations.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_legendre
from exact_rotations import shells
from kernel_reference import kernel_plus


def cutoff(q: np.ndarray) -> np.ndarray:
    v = np.abs(np.asarray(q, dtype=float))
    out = np.zeros_like(v)
    out[v >= 2] = 1
    mask = (v > 1) & (v < 2)
    p = v[mask] - 1
    left = np.exp(-1/p)
    right = np.exp(-1/(1-p))
    out[mask] = left/(left+right)
    return out


def far_kernel(u: np.ndarray, v: np.ndarray, r: float, a: float) -> np.ndarray:
    return kernel_plus(u, v, r)*cutoff((u-v)/a)*cutoff((u+v)/a)


def as_float(g: tuple[int, ...]) -> np.ndarray:
    k, *v = g
    pairs = np.array(v, dtype=float).reshape(9, 2)
    return ((pairs[:, 0]+np.sqrt(2)*pairs[:, 1])/2**k).reshape(3, 3)


def kernel_norm_rows(n: int) -> list[dict]:
    x, w = leggauss(n)
    w = w/2
    rows = []
    for J in (4, 8, 16, 32, 64):
        r = np.exp(-1/J)
        a = J**(-.5)
        G = far_kernel(x[:, None], x[None, :], r, a)
        norm2 = float(w @ (G*G) @ w)
        marginal = G @ w
        rows.append({
            'J': J, 'a': a, 'quadrature_nodes': n,
            'L2_norm': np.sqrt(norm2),
            'scaled_L2_norm_J_a_to_3_over_2': J*a**1.5*np.sqrt(norm2),
            'far_mass': float(w @ marginal),
            'largest_sampled_marginal': float(marginal.max()),
            'scaled_max_marginal_J_a': J*a*float(marginal.max()),
        })
    return rows


def decomposition(t: int = 2, J: int = 4, n: int = 700) -> dict:
    sh = shells(t)
    words = sorted(set().union(*sh[t::-2]))
    x = np.array([1., 2., 3.]); x /= np.linalg.norm(x)
    y = np.array([2., -1., 1.]); y /= np.linalg.norm(y)
    u = np.array([x @ as_float(g) @ y for g in words])
    q = len(words)/24
    assert q == 2**(t+1)-1
    r = np.exp(-1/J); a = J**(-.5)
    full = kernel_plus(u[:, None], u[None, :], r)
    far = far_kernel(u[:, None], u[None, :], r, a)
    near = full-far
    z, w = leggauss(n); w /= 2
    mfar = far_kernel(u[:, None], z[None, :], r, a) @ w
    cfar = float(w @ far_kernel(z[:, None], z[None, :], r, a) @ w)
    raw_far = float(far.sum())/24**2
    raw_near = float(near.sum())/24**2
    row_far = float(mfar.sum())/24
    delta_far = raw_far-2*q*row_far+q*q*cfar
    delta_near = raw_near-2*q*(q-row_far)+q*q*(1-cfar)
    S = float(full.sum())/24**2-q*q
    error = abs(S-(delta_far+delta_near))/max(1., abs(S))
    assert error < 1e-11
    spectral = sum((2*j+1)*r**j*(float(np.sum(eval_legendre(j, u)))/24)**2
                   for j in range(2, 242, 2))
    spectral_error = abs(S-spectral)/max(1., abs(S))
    assert spectral_error < 5e-10
    return {
        't': t, 'J': J, 'word_count': len(words),
        'direct_S': S, 'independent_Legendre_S': spectral,
        'spectral_relative_or_absolute_error': spectral_error,
        'raw_far': raw_far, 'raw_near': raw_near,
        'row_far': row_far, 'far_Haar_mass': cfar,
        'centered_far': delta_far, 'centered_near': delta_near,
        'centering_identity_scaled_error': error,
        'quadrature_nodes': n,
    }


def main() -> dict:
    lo = kernel_norm_rows(400)
    hi = kernel_norm_rows(700)
    errors = [abs(a['L2_norm']-b['L2_norm'])/max(1e-12,b['L2_norm'])
              for a,b in zip(lo,hi)]
    check = decomposition()
    return {
        'scope': 'Floating-point consistency checks, not interval certificates.',
        'norm_rows': hi,
        'largest_relative_change_400_to_700_nodes': max(errors),
        'centering_check': check,
    }


if __name__ == '__main__':
    result = main()
    out = (Path(__file__).resolve().parent/'data'/'astra_longpair'/'double_centering_checks.json')
    out.write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))
