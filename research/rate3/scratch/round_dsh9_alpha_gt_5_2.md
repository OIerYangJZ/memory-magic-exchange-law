VERDICT: NO

**Summary (route, key idea, where it stops).** This round attacks the live `S_l` target (a saving
`L^{1/3+delta}` in the short shifted convolution `S_l = sum_m a_l(m) conj(a_l(2^k - m))` implies
`alpha > 5/2`) with the one local input never used before: the *ramified prime*. The shift
`n_t = 2^{t/2}` generates the ideal `(sqrt2)^t`, a pure power of the unique prime above 2, so the
additive constraint `m + m' = n_t` has a purely 2-adic shift. I prove exactly that (i) the 2-adic
valuation of the two summands is forced equal, their odd parts are coprime, and (ii) the local Hecke
factor at the ramified prime is `a_l(2^a) = lambda_l(P)^a = (+-1)^a`, so it *cancels exactly* in
`a_l(m) conj(a_l(n-m))`. Hence `S_l` splits without loss into `<= log_2(n)` odd-variable short shifted
convolutions at shifts `2^{k-a}`. **Where it stops:** the splitting is exactly neutral at the level of
exponents -- the trivial bound is unchanged (`sum_a |W|/2^a = 2|W|`) and the 2-adic factor is worth at
most an absolute constant `2`, not a power of the length. So no exponent can come from the ramified
prime / the 2-adic tree; the residual is a *short-interval binary additive divisor problem over the odd
primes* (in the short regime diagnosed in rounds 11-12, below the classical `x^{1/3}` threshold), and the
`l = 0` term is a sum of positive terms that numerically saturates its trivial size. This is an exact structural theorem and a
precise location of the failure, not a new barrier: it confirms, on the Hecke-character side, the
"P-adic flatness" that rounds 5 and 9 found on the tree side.

New code: `numerics/dyadic_shift.py`; output `scratch/round_dsh9_dyadic_out.txt`. `main.tex` untouched;
no file outside `research/rate3` modified.

---

## 1. The route, and why it is not one of the ruled-out ones

**The target.** Of the four live sufficient conditions listed in `HANDOFF.md` §4 and `NOTES` §14/§16,
the third is purely analytic and has a stated exponent: the cap count is
`main + sum_l c_l e^{-i l a_0} S_l` with `c_l ~ eps`, the shifted convolution

```
    S_l = sum_{m in W} a_l(m) conj(a_l(2^k - m)) ,      |W| ~ eps 4^k ,   l ≡ 0 mod 8 ,
```

`a_l(m) = sum_{N(a)=m} lambda_l(a)` the coefficient of the CM Hilbert Eisenstein series of infinity
type `l`. The dictionary (`NOTES` §10(A)) is: trivial bound `|S_l| <= L := |W|` gives rate 2; a saving
`L^{1/3}` reaches `5/2`; a saving `L^{1/3+delta}` beats it. So the target is `|S_l| <= L^{2/3-delta}`.

**What is new here.** Rounds 5, 9 and 10 used the *geometric* 2-adic structure (prefix classes,
L1 separation, the 3-regular tree) and found it flat at the critical scale. No round has used the
*arithmetic* 2-adic structure of the coefficient `a_l` itself, namely that 2 is totally ramified of
degree 4 in `Q(zeta_8)` with a single prime `P`, that the shift `n_t` is supported only at `P`, and
that the local factor of an unramified Grossencharacter at a ramified prime is a root of unity. That is
a genuinely different input: it is neither the Hecke trace / class function (dsh, dsh8), nor a
determinant / Gram / norm form (dsh2), nor a height or packing argument (dsh5), nor a class-function
relaxation, nor the positivity transfer of round 4, nor a metric/Plucker statement (dsh7). It is an
exact evaluation of a local factor of the very coefficients that enter the live target.

## 2. The exact structure

### 2.1 The shift is a pure power of the ramified prime

`n_t = 2^{t/2}` for even `t` and `(2+sqrt2) 2^{(t-1)/2}` for odd `t` (`main.tex`, App. E); since
`2+sqrt2 = sqrt2 (1+sqrt2)` and `1+sqrt2` is a totally positive unit, in both cases

```
    (n_t) = (sqrt2)^{t} = P_{O_K}^{t} ,      P_{O_K} = (sqrt2) ,   N(P_{O_K}) = 2 ,
```

i.e. **the shift generates a pure power of the unique prime above 2**, and it is a unit multiple of a
power of 2. This is the structural fact that makes the additive problem `m + m' = n_t` 2-adically
diagonal.

### 2.2 The dyadic diagonal (rigorous)

For `n = 2^k` and `0 < m < n`, put `a = v_2(m)`, `m = 2^a u` with `u` odd. Then
`n - m = 2^a (2^{k-a} - u)` and `2^{k-a} - u` is odd (because `k > a` and `u` is odd). Hence

```
   v_2(m) = v_2(n - m) =: a ,    u + u' = 2^{k-a} ,    u, u' odd ,   gcd(u,u') = 1 .
```

The coprimality is immediate: a common odd divisor of `u` and `u'` divides `2^{k-a}`.
In the field version (`m + m' = n_t` with `m, m' in O_K`), the same argument gives: if a prime
`q != (sqrt2)` divides both `m` and `m'`, then `q | n_t`, and `(n_t) = (sqrt2)^t` is supported at
`(sqrt2)`; hence `min(v_q(m), v_q(m')) = 0` for every `q != (sqrt2)`. So the two summands are
**coprime outside the ramified prime**.

### 2.3 The local Hecke factor is a root of unity (rigorous)

Let `P = (1+zeta_8)`, the prime of `Z[zeta_8]` above 2, with `N(P) = 2` and `(2) = P^4`. Numerically
(Part B of the output):

```
   |1+zeta_8|^2 = 2+sqrt2 ,   |sigma_2(1+zeta_8)|^2 = |1-zeta_8|^2 = 2-sqrt2 ,   product = 2 ,
   arg(1+zeta_8) = pi/8 ,      (1+zeta_8)^2 = zeta_8 (1+sqrt2) sqrt2   (exact, diff 0.0e+00).
```

So `P^2 = (sqrt2) * (real positive unit) * (root of unity)`. For the Grossencharacter `lambda_l` of
infinity type `l` with `8 | l` (the condition in `NOTES` §10(A); it makes `lambda_l` well defined on
units of `Z[zeta_8]`), `lambda_l((alpha)) = (alpha/|alpha|)^l`, and `sqrt2` is real positive:

```
   lambda_l(P)^2 = lambda_l((sqrt2)) = 1    ==>    lambda_l(P) = +-1 ,
   a_l(2^a) = lambda_l(P^a) = (+-1)^a       (the ideals of norm 2^a are exactly P^a).
```

In particular `|a_l(2^a)| = 1` for every `a`: **the local factor at the ramified prime is a root of
unity, not a divisor-bounded quantity.** (This is the arithmetic counterpart of "2 is totally
ramified with `f = 1`": there is one geometric term and no Euler-factor complexity.)

## 3. The theorem, and what it is worth

**Theorem.** Let `8 | l`, `n = 2^k`, `W` any set of `m in Z`, and `m = 2^a u` with `u` odd. Then

```
   (i)   a_l(2^a) = (+-1)^a  and  a_l(2^a u) = (+-1)^a a_l(u)          [multiplicativity, u odd]
   (ii)  a_l(m) conj(a_l(n-m)) = a_l(u) conj(a_l(u'))                   [the 2-adic signs cancel]
   (iii) S_l = sum_{a=0}^{k-1} T_l^{(a)} ,   T_l^{(a)} = sum_{u odd, 2^a u in W} a_l(u) conj(a_l(2^{k-a}-u))
```

*Proof.* (i) is 2.3 plus multiplicativity of `a_l`; (ii) uses `v_2(m) = v_2(n-m)` (2.2), so both
coefficients carry the same sign `(+-1)^a`; (iii) is (ii) summed over `m`. `square`

**What (iii) buys, exactly.**

1. *It is lossless.* `sum_a |W|/2^a = 2 |W|`, so the trivial bound is preserved up to the absolute
   constant `2`. If each `T_l^{(a)}` had square-root cancellation then
   `|S_l| <= sum_a |W_a|^{1/2} 2^{o(1)} = O(|W|^{1/2})`, the optimal bound. So the 2-adic splitting
   neither gains nor loses an exponent: **it is exactly neutral.**
2. *It is worth at most an absolute constant.* Even including the 2-adic divisor factor, the naive
   trivial bound is `sum_m d(m) d(n-m) ~ |W| (log n)^2`, while the unitarity gives
   `|a_l(m)| <= d(u)`, hence `<= sum_a (|W|/2^a)(log n)^2 ~ 2|W|(log n)^2`. The 2-adic factor
   `(a+1)(a'+1)` has bounded average `sum_a (a+1)^2 / 2^a = O(1)`. So `|S_l|` is bounded by its
   trivial size times `O(1)`: **no power of `L` can come from the ramified prime.**
3. *The residual is odd.* After (iii), every remaining summand `T_l^{(a)}` has coprime odd variables
   `u + u' = 2^{k-a}`. That is the *binary additive divisor problem in a short interval over the odd
   primes*, at shift `2^{k-a}` and window `|W|/2^a`, with `|W| = L ~ eps 4^k` in the dictionary of
   NOTES §10(A) (so `L / shift = eps 2^k` at the critical scale `eps = 2^{-2 tau/5}`). Whether the
   window sits above or below the classical short-interval threshold `shift^{1/3}` depends on the
   normalisation of §10(A), but in every reading it is the *short* regime diagnosed in rounds 11-12:
   the short-interval divisor problem is open below `x^{1/3}` even for the *first* moment
   `sum_{u in I} d(u)`, and the binary version below the full range.
4. *The `l = 0` term is positive and saturates its trivial size.* For `l = 0` the coefficients are
   non-negative, so `S_0 = sum_m r(m) r(n-m)` is a sum of positive terms: no cancellation is possible,
   and the trivial bound is the truth up to the divisor-sum constants. The model computation below
   confirms `S_0 = n (log n)^2 * (1 + o(1))` with the classical singular series. So the whole needed
   saving has to come from `l != 0`, and it has to be a *power* of `L`.

**Remark (sharpness of the neutrality).** The cancellation in (ii) uses only that `lambda_l` is
*unramified at P*. For a character ramified at P the local factor would be `lambda_l(P^a) = 0` for
`a >= 1`, which would be even better (it would kill the 2-part outright). So the neutrality in (iii) is
the *worst* case, and no modification of the local input can improve it: the 2-adic place is exhausted.

**Conclusion of §3.** The route stops at statement 3: the 2-adic part of `S_l` is exactly computable
and exactly neutral, so **the `S_l` target is equivalent to the same statement with the ramified prime
removed**, i.e. a short-interval binary additive divisor problem over the odd primes. That is a known
barrier (rounds 11, 12), reached here from a new side; it is not a new obstruction.

## 4. Numerics

`numerics/dyadic_shift.py` (pure Python + numpy, < 6 s, < 200 MB); full output in
`scratch/round_dsh9_dyadic_out.txt`.

**(A) The dyadic diagonal,** verified for every `k <= 20` and every `0 < m < 2^k`: `v_2(m) = v_2(2^k-m)`,
the odd parts are odd and coprime, and `u + u' = 2^{k-a}`.

**(B) The ramified prime.** `|1+zeta_8|^2 = 3.414213562373095 = 2+sqrt2`,
`|1-zeta_8|^2 = 0.585786437626905 = 2-sqrt2`, product exactly `2.000000000000000` (= the norm of the
prime), `arg(1+zeta_8) = 0.392699081698724 = pi/8`, and `(1+zeta_8)^2 = zeta_8 (1+sqrt2) sqrt2` to
machine zero. Hence `lambda_l(P)^2 = 1`, `|a_l(2^a)| = 1`.

**(C) The model with positive coefficients (`l = 0` analogue, ordinary `d`).** `S = sum_{m<n} d(m)d(n-m)`
for `n = 2^k`:

| k | S | S/n | S / (sum_m d(m)) |
|---|---|---|---|
| 12 | 3.353e5 | 81.9 | 9.66 |
| 16 | 9.612e6 | 146.7 | 13.04 |
| 20 | 2.413e8 | 230.2 | 16.42 |
| 22 | 1.170e9 | 278.9 | 18.11 |

`S/n` grows like `(log n)^2 * 1.2` (at `k = 22`, `(log 2^22)^2 = 232`), i.e. `S` sits at its trivial
(positive) size with the classical singular series and shows no cancellation. The dyadic classes at
`k = 22` have `#m = 2^{22-a-1}` terms and mean per term growing like the 2-adic divisor factor
`(a+1)^2` (from `61.2` at `a = 0` to `2729.8` at `a = 11`), exactly the factor that the Hecke
unitarity removes -- and removing it changes the sum by an absolute constant only.

## 5. Where the round stops; new barrier or known?

**Stops at §3, statement 3.** The exact computation of the ramified local factor reduces the `S_l`
target to its odd-prime part and shows that this reduction is *exponent-neutral*: the trivial bound is
preserved up to a factor 2, and the required saving `L^{1/3+delta}` is unchanged. Concretely, the
target after the theorem is

```
   for every a = 0,...,k-1 :   | sum_{u odd, 2^a u in W} a_l(u) conj(a_l(2^{k-a} - u)) | <= (|W|/2^a)^{2/3-delta}
```

(a short-interval binary additive divisor problem over the odd primes), and each such sum is of the
known-hard type diagnosed in rounds 11-12: the short-interval divisor problem is open below
`shift^{1/3}` already for the first moment, and the binary version is open below the full range
(Motohashi/Estermann `x^{2/3}` is a full-range statement).

**New barrier or known?** Not a new barrier. It is the sharpest available statement of the *neutrality*
of the 2-adic place for the `S_l` route: on the Hecke-character side it matches what rounds 5, 9, 10
found on the tree/prefix side (the flat tube bound and the loss `2^{3p/5}` from prefix splitting), and
what round 10's black-box model predicted (a killer must be single-norm, single-cap, sub-`sqrt(N)`,
i.e. it cannot be local at 2). The new content is that the neutrality is now *exact* -- the 2-adic
phases and signs cancel identically, not merely "up to a divisor bound" -- so the `S_l` exponent is a
purely odd-prime quantity. This removes the last local (ramified-prime) input from the list of
candidates and leaves the analytic core of the problem untouched.

**What a future round should not do.** Do not look for gains from: the ramified prime, the 2-adic tree,
prefix classes, the local Hecke factor at 2, or any splitting of `S_l` by `v_2`. All of those are now
exactly accounted for.

**What remains.** The only two-sided statement not excluded by the black-box model of `NOTES` §16(c) is
still the same: a power saving in the single-norm, single-cap count. In the language of this round, it
would have to be a genuine cancellation statement for the *odd-prime* short shifted convolution
`T_l^{(a)}`, i.e. a short-interval binary additive divisor theorem at window `X^{1/5}` with a power
saving -- which is far beyond the current technology (`x^{1/3}` threshold for the first moment).

## 6. Files

```
numerics/dyadic_shift.py              new: exact dyadic/ramified-prime checks and the l = 0 model
scratch/round_dsh9_dyadic_out.txt     captured output of the run above
scratch/round_dsh9_alpha_gt_5_2.md    this report
```

Reproduce:

```
cd research/rate3/numerics
python3 dyadic_shift.py 22        # < 6 s, < 200 MB
```
