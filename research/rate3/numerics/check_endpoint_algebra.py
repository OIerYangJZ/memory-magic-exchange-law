# Copied from research/rate3/Astra/ on 2026-10-07; only data/output paths changed (see ASTRA_README.md).
"""Exact bookkeeping checks, not a proof of the unproved endpoint estimate."""
from fractions import Fraction as F
from pathlib import Path
import json


def minimum_gap_exponent(t: int) -> int:
    """A conservative integer upper bound for -log2(m_{8,6,tau}).

    Basu--Leroy--Roy, Theorem 2.16. Each half-log is replaced by a
    full integer bit length, increasing the bound. The simplex coefficient
    bit size is bounded by 2*t+64 in the accompanying proof.
    """
    k, d, tau = 8, 6, 2*t+64
    bit = int.bit_length
    D = 2*d*(2*d-1)**(k-1)
    tau_prime = 2*tau+(2*d+2)*bit(k)+(k+3)*bit(d)+5
    rho = D*(2*k*d-2*k+2)*(tau_prime+2*bit(2*k*d-2*k+3)+3*bit(D)+bit(k))
    rho_prime = d*(rho+bit(D+1))+tau+d*bit(k)+d+k+1
    return D*(rho_prime+1+bit(d*D+1))+d*D*(rho+bit(D+1))


def run() -> dict:
    k, d = 8, 6
    D = 2*d*(2*d-1)**(k-1)
    B = minimum_gap_exponent(0)
    A = minimum_gap_exponent(1)-B
    assert all(minimum_gap_exponent(t)==A*t+B for t in (0,1,2,5,20,100))
    micro = (max(A+2, B+10)+1)//2+1
    assert 2*micro > max(A+2, B+10)
    assert micro < 10**24
    # Residual is at most 2^(2t+10) * 2^(-2*micro*(t+1)).
    for t in (0,1,2,10,100,10000):
        assert 2*t+10-2*micro*(t+1) < -minimum_gap_exponent(t)
    jexp = F(1,3)
    sexp = F(2,9)
    exponents = {
        'N_2S': 1+sexp,
        'NJ': 1+jexp,
        'error_1': F(1,2)+F(3,2)*jexp+F(3,2)*sexp,
        'error_2': F(1,2)+2*jexp+F(1,2)*sexp,
        'centered_far': 1+F(13,16)*jexp,
        'diagonal_spectral_error': F(1,2)+2*jexp,
    }
    assert max(exponents.values()) == F(4,3)
    assert exponents['error_1'] == F(4,3)
    assert exponents['error_2'] == F(23,18)
    assert exponents['centered_far'] == F(61,48)
    # A concrete eta with a positive geometric Gibbs-series margin.
    examples=[]
    for alpha in (F(5,2),F(11,4),F(29,10),F(299,100)):
        eta=1/alpha-F(1,3)
        beta=F(1,3)+eta/2
        assert beta<1/alpha
        examples.append(dict(alpha=str(alpha),eta=str(eta),beta=str(beta),
                             margin=str(1/alpha-beta)))
    return dict(exact_arithmetic=True,
                warning='No endpoint or near-pair upper bound is assumed proved.',
                polynomial_variables=k, polynomial_degree=d, sampler_degree_parameter=D,
                minimum_gap_exponent_slope=A, minimum_gap_exponent_intercept=B,
                sufficient_micro_exponent=micro,
                round_micro_exponent=10**24,
                endpoint_power_budget={a:str(b) for a,b in exponents.items()},
                conditional_rate_margins=examples)

if __name__=='__main__':
    out=run()
    p=(Path(__file__).resolve().parent/'data'/'astra_endpoint'/'endpoint_algebra_results.json')
    p.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
