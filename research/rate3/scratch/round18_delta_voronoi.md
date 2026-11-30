# Round 18: the δ-method + Voronoi + weight-average framework applied to tubes (2026-10-07)

The framework (for balls on S³, Z⁴) reached us in private correspondence; details stay local. Our earlier
Poisson-only analysis is in `research/conditional3/NOTES.md` §2. All exponents below are heuristic bookkeeping, as in
that section. Toy model: x ∈ Z⁴, |x|² = N, R = √N. A tube is the ε-neighbourhood of a great circle C = S³ ∩ Π
(codimension 2). A ball is a cap of radius ε about ξ ∈ S³ (codimension 3).

## Step 1. Summing Voronoi over the degree gives back Poisson

- *The expansion in degrees.* Expanded in degrees, the ball count is Σ_k ω_k a_k(N), where a_k(m) = Σ_{|x|²=m} U_k(x̂, ξ) is
  a coefficient of the weight-(k+2) theta series F_k. For a tube the zonal U_k is replaced by the bi-torus-invariant
  matrix coefficient Φ_n = ⟨π_{n/2}(x)e₀, e₀⟩, with c_n ≍ ε²(n+1) for n ≲ 1/ε.
- *Voronoi.* After the δ-symbol, Voronoi in m with modulus q gives dual terms a_k(m) S(N, m; q) ∫ … J_{k+1}(4π√(xm)/q).
- *Collapse.* The degree average Σ_k ω_k i^k J_{k+1}(w) U_k(ŷ, ξ) is, by the plane-wave (Funk–Hecke) expansion
  e^{iw⟨z,ŷ⟩} = Σ_k i^k (k+1)(2J_{k+1}(w)/w) U_k(⟨z,ŷ⟩), the Euclidean Fourier transform of the region's weight at the
  point wŷ ∈ R⁴.
- **Conclusion.** With all degrees summed, the framework is the Poisson δ-method (Sardari / BKS).
  - Its only extra freedom is to split the degrees into dyadic ranges K and treat each range by its own method.
  - The ILS weight average does one thing: it kills the Bessel range K ≲ w ≪ K². In Poisson language this is the
    statement that a band-limited piece of degree ≈ K has negligible Fourier transform at |ξ| ≪ K².

## Step 2. Where the δ-method error comes from: the dual set

Take Q = εR (as in BKS and Sardari), q ≍ Q. Then I_q(c) is negligible unless:
- |c| ≲ 1/ε, from the radial localisation of width ε²R;
- ĉ lies within about ε of the support, by stationary phase of e(−R⟨c,u⟩/q) on S³, at u = ±ĉ.

| Region | dual vectors c | weight of each \|I_q(c)\|/I_q(0) | weighted count #C_w |
|---|---|---|---|
| Ball (radius ε about ξ) | cone over an ε-cap: ≍ ε^{-4}·ε³ = ε^{-1} (a line, c ∥ ξ) | ≍ 1 | ≍ ε^{-1} |
| Tube (ε about C) | cone over the ε-neighbourhood of a circle: ≍ ε^{-4}·ε² = ε^{-2} | ≍ (ε/\|c\|)^{1/2} (circle FT decay) | ≍ ε^{-1} |

Twisted Linnik (BKS Conj. 1.1) gives square-root cancellation in the q-sum separately for each dual vector c. Then
E/main ≍ #C_w/Q = ε^{-1}/(εR) = 1/(ε²√N), the same for both shapes.

| Region | main | E under twisted Linnik | asymptotic down to |
|---|---|---|---|
| Ball | ε³N | ε√N (= BKS) | ε ≥ N^{-1/4} (covering exponent 4/3, optimal by Sarnak's holes) |
| Tube | ε²N | √N, independent of ε | ε ≥ N^{-1/4}, the same as the Deligne bound (R): rate 2 |

So the framework gives tubes **no** ε-gain, even conditionally. This confirms conditional3 §2. The difference from
balls is now explicit:
- for a ball the dual set is a line (≈ 1/ε vectors of weight 1);
- for a tube it is a 2-parameter family (≈ ε^{-2} vectors of weight ≈ ε).
Without cancellation *across* dual vectors, the tube's larger main term carries the same relative error.

## Step 3. Spectral reading: zonal against toric weights

- *Ball.* Σ_x U_k(⟨x̂, ξ⟩) = Tr(π(ξ^{-1})A_N) = Σ_a λ_a ⟨π(ξ^{-1})v_a, v_a⟩.
  - Deligne bounds it by (k+1)√N. The truth is ≈ √N.
  - The weights ⟨π(ξ^{-1})v_a, v_a⟩ are small (≈ k^{-1/2}) and oscillate with ξ, an *archimedean* oscillation.
  - BKS capture this through stationary phase (only c ∥ ξ survives). That is the "power of ε" for balls.
- *Tube.* Σ_x Φ_n(x̂) = ⟨A_N u, v⟩ = Σ_a λ_a ⟨u, v_a⟩⟨v_a, v⟩.
  - Deligne gives √N. The truth is ≈ √(N/n).
  - When the circle passes through ±1 (u = v), the weights |⟨u, v_a⟩|² are positive. Then all cancellation must
    come from the signs of λ_a: vertical Sato–Tate, i.e. M₀ when u = v = e₀.
  - For a generic circle the weights are signed. But the δ-method sees their oscillation only through the
    2-parameter dual family, and twisted Linnik gives nothing across that family.

## Step 4. What cancellation across dual vectors would need, and why it is the same problem

- *Rewriting the dual sum.* The stationary phase at c is e(−R|c|/q), which depends only on |c|. The Kloosterman factor
  depends on |c|² mod q. So for fixed q the dual sum is Σ_m T*(m) S(N, m; q) g(m, q), where
  T*(m) = #{c ∈ Z⁴ : |c|² = m, ĉ within ε of C}.
  - **T*(m) is our tube count again, at the dual norms m ≲ ε^{-2}, of transverse width ε|c| ≤ 1.**
- *Self-similarity at unit width.* Cancellation across m needs Weyl sums Σ_{c ∈ cone} e(a|c|²/q) over a region of
  transverse width ≤ 1 lattice unit. That leaves no room for Gauss-sum completion modulo q. The δ-method maps the
  tube problem at scale ε to the same tube problem at unit width, where the volume is ≤ 1 and nothing can be averaged.
- *Spectral side.* By Kuznetsov, Σ_q Σ_m r_{Q_Π}(m) S(N, m; q)(…) becomes spectral sums of λ_f(N) weighted by triple
  products ⟨f, θ_Π · E⟩. These are toric periods of f for the torus of Π, i.e. the original spectral problem
  (PROGRESS 14.3; NOTES §13(b)).
- **No standard ("named") conjecture closes this.** One would need a Linnik-type conjecture for Kloosterman sums
  weighted by binary theta coefficients, uniformly in the binary form. That is essentially equivalent to the problem.

## Step 5. Over Q(√2)

Nothing changes in kind. The σ₂ embedding is unconstrained, so the σ₂ box is the whole shell (conditional3 §2:
"Q₂ = R, dual size O(1)"). All of the above happens in σ₁. The modulus q runs over O_K; the units only add the
transition-range bookkeeping already noted in PROGRESS 14.3.

## Verdict

- The δ-method + Voronoi + weight-average framework does not give tubes an ε-gain, conditionally or
  unconditionally. Under twisted Linnik it gives rate 2, below the unconditional 5/2.
- The reason is structural:
  - balls ↔ zonal harmonics ↔ 1-parameter dual set;
  - tubes ↔ toric matrix coefficients ↔ 2-parameter dual set;
  - the dual problem is again our problem, at unit width.
- This explains why the covering-exponent literature (balls) has conditional optimal results while our tube problem
  has none: no named conjecture short of SA is known to imply α > 5/2 (NOTES §9). This now holds for the circle
  method too.
