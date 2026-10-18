VERDICT: NO

**Summary.** Route: the *Hecke-shell / arithmetic-frame reduction* of the height-uniform (rounds ≥ 3) problem —
restrict the cap family to a single T-count shell of height `h ≈ 2L` (a finite `ε`-net of the Bloch sphere) and ask
whether the discrete shell moments `Σ_{G∈Γ_h}N(G)^k` can replace the full cap moments. Key idea: relativise the frame
(`W ≈ G ⇔ G^{-1}W ≈ I`) to the proven Clifford-point volume law, and interpolate between the shell and all caps. Where
it stops: (i) the relativisation meets the target `2^{T/α}` only for `h ≤ (3−α)L`, while covering forces `h ≳ 2L` — a
shortfall of exactly `2^{3L/2}` at `α = 5/2`; (ii) the ε-net interpolation is *vacuous*: the variation of the cap count
between two centres at distance `δ` is a thin-shell count, and the determinant bound for that shell is
`R'^{8/3-a₀+m/3}` (`δ = R'^{-m}`), which equals the cap bound at `δ = ε` and is *strictly larger* for every finer net;
using the volume law for the shell instead would be an SA-type input at a nearby scale (circular). (iii) The shell
`k`-th moment is the same `k`-point statistic restricted to a sub-family (self-duality), so no new arithmetic appears.
No `α > 5/2` is obtained.

---

## 1. The route, and why it is not one of the ruled-out routes

All previous rounds treated the *height* of the source/frame as a penalty to be paid (dsh2, dsh5, dsh11, dsh13) or as an
external hypothesis ("uniformly in height"). No round has asked the reverse question:

> The adversary's frame is free, but by NOTES §8(a) it may be taken to be an *arithmetic* great circle of height `≈2L`,
> and the corresponding frame states form a *single T-count shell* `Γ_h`. A shell of `2^h` points with `h ≈ 2L` is an
> `ε`-net of the Bloch sphere. Does restricting the cap family to this finite `ε`-net *weaken* the cap-count target,
> i.e. can `Σ_{G∈Γ_h} N(G)^k` (a discrete Hecke sum) be bounded where the full moment `Σ_{caps}N_c^k` cannot?

This is genuinely new relative to the ruled-out list: it is not a determinant/Gram/norm-form input (dsh2, dsh7, dsh13),
not a trace/class-function input (dsh, dsh8), not a spectral/convolution estimate (dsh4, dsh9, dsh10, dsh11, dsh12),
and not the `O_h` symmetry computation (dsh14). It uses the *arithmetic-frame reduction* of NOTES §8(a) quantitatively,
the *tree/zonal self-duality* of the cap count, and the *ε-net interpolation* between a single shell and the full cap
family. It is the natural "height-aspect" route, i.e. exactly the direction the problem statement flags for rounds ≥ 3.

Throughout: `Λ_T` is the set of Clifford+T states of T-count ≤ T (Bloch points `z_W = W·north`), `|Λ_T| = 2^{T+o}`,
`R' = 2^{T/4}`, the critical cap radius is `ε = R'^{-8/5} = 2^{-2T/5}` (so `L := log₂(1/ε) = 2T/5`), the volume is
`vol = |Λ_T|ε²/4 = 2^{T/5+o}` and the cell count (the determinant bound of Theorem rate52 / App. E) is `1/ε = 2^{2T/5}`.
A cap `C(c,ε) = {z: |z-c| ≤ ε}` (chord distance), `N_c = #{W∈Λ_T : z_W∈C(c,ε)}`, and for a frame `G` we write
`N(G,T) = N_{z_G}`. Constants from the Haar measure (`π`, `4π`) are suppressed; every statement below is up to `2^{o(T)}`.

---

## 2. Relativisation and the exact height threshold

**Theorem 1 (relativisation).** Let `G` be a Clifford+T unitary of T-count `h` and let `C_G = C(z_G,ε)` be the cap
centred at its Bloch state. Then for every `T ≥ 0` and every `ε`,
```
   #{W ∈ Λ_T : z_W ∈ C(z_G,ε)}  ≤  #{V ∈ Λ_{T+h} : z_V ∈ C(z_I,ε)} .
```
*Proof.* The map `W ↦ V = G^{-1}W` is injective, `t(V) ≤ t(G)+t(W) ≤ T+h`, and the action of `G^{-1}` on `S²` is an
isometry carrying `z_W` to `z_V` and `z_G` to `z_I`. ∎

**Corollary 1 (relativised volume law).** By Theorem clifford of the paper (the volume law at a Clifford coset — `C(z_I,ε)` is the Bloch image of the tube around the Clifford great
circle, the `S²` chord radius and the `S³` tube radius differing by an absolute constant that is absorbed in the
`2^{o}`, and the word/state multiplicity also being `2^{o}`),
```
   N(G,T)  ≤  2^{O((T+h)/log(T+h))} (T+h+1 + 2^{T+h} ε²) .                                       (2.1)
```
Combining with Theorem 2 below, for every cap centre `c` and every `δ`-net of frame states containing `G` with
`|c-z_G| ≤ δ`, `N_c ≤ N(G,T) + (lens count)`, so (2.1) bounds the *state-centred* part of the worst cap.

At the critical scale `T = αL`, `ε = 2^{-L}`, the right side is `2^{o}(1+2^{(α-2)L+h})`; the target `2^{T/α} = 2^L` is met
iff
```
   h  ≤  (3-α)L .                                                                            (2.2)
```
For `α = 5/2` this is `h ≤ L/2`; for `α = 3` it is `h ≤ 0`. **The covering forces `h` to be much larger.**

**Theorem 2 (covering-radius obstruction).** Let `Γ_h` be the states of T-count exactly `h` (`2^{h+o}` points on `S²`,
`|Λ_h| = 2^{h+o}`). There is a cap of radius `c 2^{-h/2}` (with `c` a small absolute constant) containing no point of
`Λ_h`; hence a cap centre within `ε = 2^{-L}` of an element of `Λ_h` needs `h ≥ 2L - O(1)`. (For the great-circle
Grassmannian `Gr(2,4)` the frame count is `2^{2h+o}` and the same argument gives the same threshold.)

*Proof.* If the caps of radius `r` around the `2^{h+o}` points covered `S²`, then `2^{h+o}·πr² ≥ 4π`; for
`r = c2^{-h/2}` with `c` small this fails. So some cap of that radius is empty. ∎

**Consequence (the sharp height barrier).** Combining (2.2) with `h ≳ 2L`, at `α = 5/2`:
```
   N(G,T)  ≤  2^{(α-2)L+h+o}  =  2^{3L/2+o} · 2^{T/α}         (α = 5/2, h = 2L),
```
i.e. the relativisation is short of the target `2^{T/α}` by exactly `2^{(α-1)L} = 2^{3L/2}`. This is a *sharpening* of
the known "height loss" of NOTES §2 (which records the loss `2^h` without the threshold): the loss is not a vague
penalty — it is `2^{h-(3-α)L}`, and the admissible heights `h ≤ (3-α)L` are *disjoint* from the forced heights `h ≳ 2L`
for every `α > 5/2`. In particular the relativisation route can never give any `α > 5/2`; it meets the edge only in the
degenerate balance `h = L/2`, and loses for every larger `h`.

---

## 3. Why the ε-net cannot replace the continuum of caps

Let `E ⊂ S²` be a `δ`-net of frame states (`|E| ≍ δ^{-2}`), `δ = R'^{-m}`; for `c ∈ S²` choose `c' ∈ E` with
`|c-c'| ≤ δ`. The first thing the net gives is an *identity with an error*:

**Lemma 3 (the interpolation error is a shell count).** The symmetric difference `C(c,ε) Δ C(c',ε)` is contained in
the transverse shell
```
   S(c;ε,δ) := { z : ε-2δ ≤ d(z,c) ≤ ε+2δ }
```
of the tube `T_ε(C_c)`, and
```
   N_c  ≤  N_{c'}  +  #{W ∈ Λ_T : z_W ∈ S(c;ε,δ)} .                                               (3.1)
```
*Proof.* If `d(z,c) ≤ ε−2δ` then `d(z,c') ≤ ε`, so `C(c,ε-2δ) ⊂ C(c',ε)`; if `d(z,c) ≥ ε+2δ` then `d(z,c') ≥ ε`, so
`C(c',ε) ⊂ C(c,ε+2δ)`. Hence the symmetric difference lies in `{ε-2δ < d(z,c) < ε+2δ}`. ∎

**Lemma 4 (determinant bound for the shell).** For `m ≥ a₀` (i.e. `δ ≤ ε`),
```
   #{W ∈ Λ_T : z_W ∈ S(c;ε,δ)}   ≤   R'^{8/3 - a₀ + m/3 + o(1)} .                                 (3.2)
```
At `δ = ε` (`m = a₀`) this is exactly the cap bound `R'^{(8-2a₀)/3} = R'^{8/5}`, and it is *strictly larger* for every
finer net (`m > a₀`).

*Proof.* Cover the shell by determinant boxes: `R'^b` core intervals of angular length `λ = R'^{-b}`, and, in the
normal disk, by squares of side `≍ δR' = R'^{1-m}`; the number of squares is
`≍ εR'/(δR') = R'^{m-a₀}`. The box has `a = m`, so Lemma E1 forces `2a+3b > 8`, i.e. `b > (8-2m)/3`; take
`b = (8-2m)/3 + ϖ` with `ϖ → 0` (absorbed in the `o(1)`). Its side condition `a₀+a ≥ 2b` reads `7m ≥ 16-3a₀-6ϖ`,
i.e. `m ≥ 8/5` (true since `m ≥ a₀`). Each box contains `≤ 2^{O(T/log T)}` points by
Lemma E5. Hence the shell contains `≤ R'^{b+m-a₀+o} = R'^{8/3-a₀+m/3+o}` points. ∎

**Consequence 5 (the net is vacuous).** Since `8/3-a₀+m/3 ≥ a₀` for every `m ≥ a₀` (equality at `m = a₀`, derivative
`1/3 > 0`), the interpolation error is *at least the cap bound itself*:
```
   N_c  ≤  N_{c'}  +  (a quantity ≥ R'^{a₀+o}) .
```
So the count at an arbitrary cap centre is not controlled by the counts on an `ε`-net beyond the trivial cap bound: the
cap-count function is *not* Lipschitz at scale `ε`, and its variation between `ε`-separated centres can be as large as
the cap count itself. Equivalently, the covering needs `≍ ε/δ = R'^{m-a₀}` determinant boxes across the shell, so a *finer* net
costs *more* boxes and the bound degrades.

**Remark 6 (the volume-law shell bound is circular).** If one replaces (3.2) by the *volume* prediction for the shell,
`|Λ_T|·area(S)/4π ≍ vol·δ/ε`, the interpolation becomes powerful: balancing `δ^{-2/k}vol` against `vol·δ/ε` gives
`m = a₀/(1+2/k)` and the exponent `E = 4-a₀-a₀/(1+2/k)` (e.g. `E = 1.257` at `a₀ = 8/5`, `k = 5`). But that "shell
volume law" is a cap-type statement at the *same* scale `ε+δ`: the shell is a full annulus around the boundary circle,
its count is not the volume law but the cap count at radius `ε+δ`, for which the determinant method gives `R'^{a₀+o}`
and SA predicts `vol`. So the optimistic bound is exactly an SA-type input at a nearby scale, and the net reduction is
circular, not a proof.

---

## 4. Self-duality: the shell moment is the same statistic

**Proposition 7 (self-duality of the cap-count function).** For `ε` fixed, the function
`F_T(G) := #{W∈Λ_T : z_W ∈ C(z_G,ε)}` on `S²` is the restriction of the zonal cap-count function to the frame states;
equivalently, for every `k`,
```
   Σ_{G∈Γ_h} F_T(G)^k  =  Σ_{W_1,…,W_k ∈ Λ_T}  #{G∈Γ_h : z_{W_i} ∈ C(z_G,ε)  ∀i} ,
```
and the inner count is a cap count *at the frame level*: it equals `|Γ_h|` times the measure of the intersection
`∩_i C(W_i,ε)` divided by `4π` (up to `2^{o}`). Hence the shell k-th moment is the *same k-point statistic* as the
direct k-th moment, restricted to the sub-family `Γ_h` of caps.

*Proof.* `z_{W_i} ∈ C(z_G,ε) ⇔ z_G ∈ C(z_{W_i},ε)` (the chord distance is symmetric), and the second display is the
definition of `F_T`; the measure statement is the local density of the shell (`Γ_h` is equidistributed at scale
`≥ 2^{-h/2}`). ∎

**Consequence.** The k-th shell moment is *not* a new arithmetic object: it is the k-point correlation with the cap
family restricted to a single Hecke shell, and the inner intersection measure is the same Archimedean geometry as
before. In particular the shell `k=5` moment is the 5-point correlation (the `13/5` target), not a weaker object; and
the fact that `Γ_h` is a *finite* set makes the *hypothesis* easier only by the factor `|Γ_h|/|caps|`, which
Lemma 4 / Consequence 5 show is not repaid at all.

This is the precise reason why the height direction cannot be separated from the r = 2 direction: the zonal function is
the same, only its domain (all of `SU(2)` vs the shell `Γ_h`) is restricted, and Lemma 4 / Consequence 5 show that restricting the
domain cannot be used at all.

---

## 5. Numerics (`numerics/hecke_shell.py`, output `scratch/round_dsh15_shell_out.txt`)

State sets: Bloch points of the word shells generated by the `SO(3)` recursion of `hecke_spectral.word_rotations`
(deduplicated at `1e-9`). Sizes: `t = 8, 10, 12` give `3732, 16386, 72102` distinct Bloch points (the `t = 8` value
reproduces dsh14's `3732`). The recursion sets agree with the Matsumoto--Amano count `72·2^t-48` up to `t = 3`
(24, 96, 240, 528) but then grow slightly faster (`≈2.1^t`), because the normal form `C_0 T C_1 ... T C_t` contains some
words of lower minimal `T`-count; the deduplicated *state* set differs from the paper's numerator set by the
Hopf/stabiliser multiplicity. The numerical exponents are therefore only qualitative (they are shifted by a few per
cent in the base), and the asymptotic regime needs `T ≳ 21`, where the constant `324` in `vol² = 324/ε` disappears.

**(a) Covering radii of the frame shells** (geodesic distance on `S²`, 4000 random centres):

```
   h   |Γ_h|   median     90%      max     sqrt(log M/M)
   5     414   0.0814   0.1382   0.1957   0.1207
   6     846   0.0583   0.1078   0.1571   0.0893
   7    1836   0.0413   0.0681   0.0991   0.0640
   8    3732   0.0296   0.0524   0.0759   0.0469
   9    7698   0.0204   0.0388   0.0656   0.0341
  10   16386   0.0148   0.0272   0.0588   0.0243
```
The covering radius tracks `√(log M/M) = 2^{-h/2}√h`, confirming Theorem 2: a shell is an `ε = 2^{-L}` net only for
`h ≈ 2L` (up to `O(log L)`).

**(b) Frame-shell cap statistics** (`N(G)` for `G` in the shell `h = 2L`, `vol = Nε²/4`, `cells = 1/ε`):

```
  k=4 T=8 : N=3732,  ε=0.1088, vol=11.05, cells=9.19,  h=6:
            mean 9.63, var/mean 0.50, max 14, E[N^4]^{1/4}=10.3, (ΣN^4)^{1/4}=55.7
  k=5 T=10: N=16386, ε=0.0625, vol=16.00, cells=16.00, h=8:
            mean 17.77, var/mean 2.37, max 37, E[N^4]^{1/4}=21.7, (ΣN^4)^{1/4}=169.2
  k=6 T=12: N=72102, ε=0.0359, vol=23.23, cells=27.86, h=10 (2500 sampled frames):
            mean 25.06, var/mean 2.29, max 50, E[N^4]^{1/4}=28.4, (ΣN^4)^{1/4}=200.9
```
The mean tracks `vol`, `var/mean` is of order 1 (Poisson, as in Test B of `numerics/RESULTS.md`), and the maximum is of
order `vol` — far below the determinant bound `cells` and far below the shell-l⁴ bound `(ΣN^4)^{1/4}`. The
single-shell l⁴ quantity is a factor `2^{L}` above its target at these finite sizes, as expected: the interpolation mechanism is asymptotic.

**(c) ε-net check.** At `k=5` the shell maximum is 37 and the maximum over 300 random cap centres is 38. So
*descriptively* the shell captures the full maximum; but the *provable* interpolation error is the shell count, and
Lemma 4 bounds it only by `≥` the cap bound. The numerics show the truth is much smaller (the shell is thin), which is
exactly the gap between Lemma 4 and the volume prediction of Remark 6.

**(d) Relativisation.** `T=4,h=4`: `max_G N(G)=9`, `N_id(8)=215`; `T=6,h=4`: `7` vs `273`; `T=6,h=6`: `10` vs `1083`.
All satisfy Theorem 1; the inequality is very loose at these heights (the Clifford-point tube is much larger than the
frame tube), which is the finite-size shadow of the loss `2^{h}`.

---

## 6. Where the round stops, and whether it is a new barrier

**Stopping point.** Lemma 4 + Consequence 5 + Proposition 7. The single-shell/arithmetic-frame reduction is a
genuine reduction of the *family* of caps (a finite `2^{2L}`-point ε-net instead of a continuum), but it fails at the
*interpolation*: the error of comparing two nearby caps is a thin-shell count, and the determinant bound for the shell
is `R'^{8/3-a₀+m/3}`, which is no better than the cap bound (equality at `δ = ε`, larger for finer nets). Using the
volume law for the shell instead is an SA-type input (circular). Moreover the shell k-th moment is the same k-point
statistic restricted to a sub-family (self-duality), so no new arithmetic input appears. The height-uniform problem is
*no easier* than the r = 2 critical problem.

**Is it a new barrier?** It is a *new precise form* of two known barriers, with one genuinely new sharp threshold.
- *New:* the relativisation threshold `h ≤ (3-α)L` (Corollary 1) and its sharpness against the forced covering height
  `h ≳ 2L` (Theorem 2). This pins the height loss to the exact exponent `3L/2` and shows that relativisation to the
  Clifford volume law can never reach any `α > 5/2`. The known statement was only "SA for one source loses `2^h`".
- *New:* the shell interpolation bound (Lemma 4) and its consequence: the determinant method bounds the variation of
  the cap count between `ε`-separated centres by `R'^{8/3-a₀+m/3} ≥ R'^{a₀}`, so no `ε`-net can replace the continuum of
  caps (and the volume-law replacement is circular). This closes the "arithmetic-frame / ε-net / Hecke-shell" family at
  the *interpolation* step, not at the moment hierarchy.
- *Reduces to a known barrier:* the final obstruction is the same `k`-point correlation (`k ≥ 5` for `13/5`, `k=4` for
  `5/2`), unproved beyond `k=2`; the black-box insufficiency model of NOTES §16(c) is consistent with a single rich cap
  and does not distinguish the shell from the full family.

**What a proof of `α > 5/2` would still need.** A genuinely new input for the *direct* `k`-point correlation
(`k ≥ 5`) at the critical scale — equivalently, by Proposition 7, for the same correlation restricted to any Hecke
shell. The height aspect adds nothing: it is the same zonal function.

**Files.** `numerics/hecke_shell.py` (new), `scratch/round_dsh15_shell_out.txt` (captured output). `main.tex`
untouched; no file outside `research/rate3` modified.
