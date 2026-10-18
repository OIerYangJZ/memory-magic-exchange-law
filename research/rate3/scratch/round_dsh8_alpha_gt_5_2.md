VERDICT: NO

**Summary (route, key idea, where it stops).** This round attacks the cap count through the **conjugacy-class
(reduced-trace) filtration** of the norm-`M` shell: the non-Archimedean/automorphic decomposition that the Hecke
trace formula, the Weyl character formula and the Eichler–Selberg theory all live on. Key idea: for a state
`psi = u + j t` with `u in Z[zeta_8]` the reduced trace is the **linear** invariant
`trd psi = u + conj(u) = 2a + (b-d) sqrt2` (`u = a+b z+c z^2+d z^3`), and on the norm-`M` shell every
conjugacy-invariant function (every *class function*, i.e. every input of trace-formula/character type) factors
through `tau = trd psi`. So the sharp question is not "does one Hecke trace computation work" but "how large is
the **class-function relaxation** `R(C) = sum_{tau in trd(C)} r_tau` of a cap", `r_tau = |{psi : trd psi = tau}|`.
Two facts pin it down: (i) the fibre size `r_tau` is the class number of the CM *extension* of discriminant
`tau^2 - 4M` (Eichler optimal-embedding count); on the bulk of the traces `|D_tau| = Theta(M)` and the class
number formula gives `r_tau = Theta(M^{1+o(1)})`, measured `r_tau/sqrt(N) = 1.81, 1.82` at `k = 8, 9`, with a
factor-700 spread and the smallest values at special discriminants (`D = -512`, `h = 8`); (ii) a cap meets
`Theta(vol)` of these fibres (the trace of the core circle is `2 Re(lambda u0)`, and the sigma_2 trace is not
geometrically localised). Hence `R(C) = Theta(vol * sqrt N) = 2^{0.7 t}`, which is **strictly larger** than the
determinant bound `1/eps = 2^{0.4 t}`: numerically `R(C)` is 2.4e3 (k=8) and 5.1e3 (k=9) times `vol`, and
1.0e3/1.7e3 times the determinant bound. **Where it stops:** exactly at the class-function relaxation; the cap is
a *transversal* to the foliation by conjugacy classes (it meets `Theta(vol)` classes), so every
trace/character/trace-formula input is structurally blind. The one step that is *not* unconditional is the
per-fibre lower bound (Siegel gives `r_tau >= c|D_tau|^{1-eps}` only away from the sparse set of small-class-number
discriminants), so the rigorous closure reduces to a **class-number-in-short-sets** input; this is stated
precisely in Theorem 4 and is itself a known-hard problem. The constructive residue of the
round is the exact **dual fibration**: the only linear functional constant on a Hopf fibre is the transverse
Plücker coordinate `Delta = u t0 - u0 t`; the cap is precisely the slab `|Delta| <= M eps/2`, the fibre over
`Delta` is a rational circle, and the fibre count is a *binary quadratic form representation number*. This gives
an exact new form of SA as a two-dimensional partial-sum/discrepancy statement. No `alpha > 5/2` is obtained.

---

## 0. The route, and why it is not one of the ruled-out routes

**The route.** The Hecke trace formula decomposes a test function into conjugacy classes; the Weyl character
formula, the Eichler–Selberg trace formula and every "Hecke character" input are functions of the conjugacy class.
Round dsh 1 tested *one* such computation (the traces of the word operators on `V_j^C`) and found its integrality
vacuous. The present round asks the **structural** question that dsh 1 did not:

> On the norm-`M` shell, what is the *best possible* bound that **any** conjugacy-invariant function can give for
> the count of a Bloch `eps`-cap? Equivalently, how large is the class-function relaxation
> `R(C) = sum_{tau in trd(C)} r_tau`?

Why this is not a ruled-out route: it is not the Hecke-trace/integrality computation (dsh 1), not a
determinant/Gram/norm-form statement (dsh 2), not a packing/height argument (dsh 5), not a five-point
metric/Plücker statement (dsh 7), and not any route of HANDOFF §5. It is a **relaxation lower bound**: it does
not try to make a class-function method work, it computes how far *any* of them must fail. The answer
(Theorem 4: the relaxation is `Theta(vol sqrt N)`, a factor `M^{3/5}` above the determinant bound, with the
unconditional part stopped only by the class-number distribution) is new and quantitative, and it converts the
qualitative statement of dsh 1 into a sharp question about class numbers.

**Setting (consistent with dsh 2/5/7 and with `main.tex` App. E).** `K = Q(sqrt2)`, `z = zeta_8`,
`O = Z[z] + Z[z] j` the maximal order of `(-1,-1)_K`, states `psi = u + j t` with `u,t in Z[z]`, reduced norm
`nrd(psi) = |u|^2 + |t|^2 = M` in both real embeddings. Write `x = a + b z + c z^2 + d z^3`,
`|sigma_1 x|^2 = A_x + B_x sqrt2`, `|sigma_2 x|^2 = A_x - B_x sqrt2` with
`A_x = a^2+b^2+c^2+d^2`, `B_x = ab+bc+cd-da`; the state condition is `A_u + A_t = M`, `B_u + B_t = 0`.
The Bloch vector is `z(psi) = (2 u conj(t), |u|^2-|t|^2)/M in R^3`, and the `eps`-cap at `z_0` is
`C(z_0,eps) = {psi : |z(psi)-z_0| <= eps}`. Write `R' = sqrt M`, `N = |X_M| = Theta(R'^4) = Theta(M^2)`,
and put `t = 2 log_2 M` (so that `M = 2^{t/2} = n_t`, `R' = 2^{t/4}`, `N = 2^{t+O(1)}`). At the critical scale
`eps = M^{-4/5} = R'^{-8/5} = 2^{-2t/5}`:

```
   vol := N eps^2 / 4 = Theta(M^{2/5}) = 2^{t/5},     1/eps = M^{4/5} = 2^{2t/5},     sqrt(N) = Theta(M) = 2^{t/2}.
```

A cap bound `N_c <= M^{beta+o(1)}` gives the rate `alpha = 2/beta`; the determinant bound is `beta = 4/5`
(`alpha = 5/2`), the truth `vol` is `beta = 2/5` (`alpha = 5`), and the Ramanujan bound `sqrt N` is `beta = 1`
(`alpha = 2`). Rate `3` at the critical scale needs `beta < 2/3`.

## 1. Proposition 1 (the exact reduced trace)

For `u = a + b z + c z^2 + d z^3 in Z[z]`,

```
   trd(u + j t) = u + conj(u) = 2a + (b-d) sqrt2 .                                              (1.1)
```

*Proof.* `conj(z) = z^{-1} = z^7 = -z^3`, `z^6 = -z^2`, `z^5 = -z` (from `z^4 = -1`), so
`conj(u) = a - b z^3 - c z^2 - d z`, and `u + conj(u) = 2a + b(z-z^3) + d(z^3-z)`. Finally
`z - z^3 = (1+i)/sqrt2 - (-1+i)/sqrt2 = sqrt2`. ∎

Numerically verified on random quadruples (relative error `< 1e-15`, `numerics/trace_fibration.py`). Two
consequences used below: the trace is a **linear** functional of the eight integers, valued in `O_K = Z[sqrt2]`,
with the two embeddings `tau_{1,2} = 2a +- (b-d) sqrt2`; and `|tau_i| <= 2R'` for every state.

## 2. Proposition 2 (class functions factor through the trace)

Let `f` be a conjugacy-invariant function on the norm-`M` shell `X_M` (a class function for the action of
`D^times = (-1,-1)_K^times` by conjugation; equivalently an input of trace-formula / character / Hecke-character
type). Then `f(psi) = F(trd psi)` for some function `F` of one variable.

*Proof.* The conjugacy class of `psi` is determined by its characteristic polynomial `x^2 - (trd psi) x + M`, and
`M` is fixed. ∎

So the whole class-function family is one-parameter, and its best possible cap bound is the relaxation of
Proposition 3.

## 3. Proposition 3 (the relaxation identity)

For a cap `C` let `r_tau := |{psi in X_M : trd psi = tau}|`. For every class function `f` with `f >= 1_C`,

```
   sum_{psi in X_M} f(psi)  >=  R(C) := sum_{tau in trd(C)} r_tau  >=  N_c(C).                    (3.1)
```

*Proof.* On each conjugacy class that meets `C`, `f >= 1`; summing over the class gives `r_tau`, and the classes
are the trace fibres. The last inequality is `N_c = sum_{tau in trd(C)} |C ∩ fibre_tau| <= sum r_tau`. ∎

Hence **no class-function method can prove a cap bound smaller than `R(C)`**. The rest of the round computes
`R(C)`.

## 4. Proposition 4 (fibre sizes are class numbers; `R(C)` is a positive power of `N` times `vol`)

**(a) `r_tau` is a class number of a CM extension.** The elements of `O` with `trd psi = tau`, `nrd psi = M` are
the elements with characteristic polynomial `x^2 - tau x + M`; they are the conjugates of one element lying in
`O`, counted by the number of optimal embeddings of the quadratic order of discriminant `D_tau = tau^2 - 4M` into
`O` (Eichler). Since `|tau_i| <= 2R'`, `D_tau <= 0` in both embeddings, so the order is CM. The relevant class
number is the relative class number of the CM extension `L = K(sqrt(D_tau))/K`. Because `L/K` is a CM extension
of the totally real `K`, the units of `L` are the units of `K` times roots of unity, so the regulator is
`Reg_K = log(1+sqrt2)` (a constant) and `h_K = 1`; the analytic class number formula then gives, on the bulk of
the traces (where the two embeddings of `D_tau` are comparable, `|D_tau| = Theta(M)`),
`r_tau = Theta(N_{K/Q}(D_tau)^{1/2+o(1)}) = Theta(M^{1+o(1)}) = Theta(sqrt N)`. Numerically (exact enumeration,
§5) the *mean* over all traces is `r_tau / sqrt N = 1.81` at `k = 8` and `1.82` at `k = 9`, with a `k`-independent
constant. The fibres are **not** uniformly large: at `k = 8` they range from 8 to 5792, and the smallest ones sit
at special discriminants (`D_tau = -512`, `h(-512) = 8`; `|D_tau| = 2M`, not small). Siegel's theorem gives the
pointwise lower bound `r_tau >= c_eps |D_tau|^{1-eps}` only away from this sparse set of small-class-number
discriminants; this is exactly the gap that keeps Theorem 4 from being unconditional.

**(b) A cap meets `Theta(vol)` fibres.** The cap contains the core circle `C_0 = {lambda psi_0 : |lambda|=1}`
(the Hopf fibre over `z_0`); its trace is `trd(lambda psi_0) = 2 Re(lambda u_0)`, so the `sigma_1` trace image is
the interval `[-2|u_0|, 2|u_0|]`. The tube thickens it by the transverse offsets. The `sigma_2` trace is *not*
localised by the `sigma_1` tube: the nearest point of the real fibre is `lambda psi_0` with `lambda` a complex
scalar not in `K(i)`, so its `sigma_2`-image is undefined and the `sigma_2` trace of a state is free inside
`[-2R', 2R']`. Consequently the trace image is not a `2 delta`-window; numerically (k = 8) the `tau_1` spread of
a cap is 28.7-61.9 (against `2R' = 32`, `2delta = 0.38`), and the number of distinct traces in a cap equals
`N_c` up to the multiplicity 1.1-1.4. So `#trd(C) = Theta(vol)`: the number of fibre arcs a cap occupies is the
volume, not a `delta`-window.

**(c) The relaxation.** Combining (a) and (b),

```
   R(C) = sum_{tau in trd(C)} r_tau = Theta( #trd(C) * sqrt N ) = Theta( vol * sqrt N ) = 2^{0.7 t + o(t)}   (4.1)
```

*on average over the cap's trace set*: `#trd(C) = Theta(vol)` fibres, each with the mean class number
`Theta(M) = Theta(sqrt N)`. Since `sqrt N = M` and `vol = M^{2/5}`, this is `M^{7/5}` versus the determinant bound
`M^{4/5}` and the truth `M^{2/5}`. In rate units (`alpha = 2/beta`, `beta` the `M`-exponent): `R(C)` is
`beta = 7/5`, i.e. `alpha = 10/7`, while the determinant is `beta = 4/5`, `alpha = 5/2`.

**Theorem 4 (class-function relaxation; conditional form).** Let `C` be a Bloch cap at the critical scale and `f`
any conjugacy-invariant majorant of `1_C`.

*Unconditional part.* `sum_{psi in X_M} f(psi) >= R(C) >= max_{tau in trd(C)} r_tau >= 1`, and `R(C) >= N_c`.

*Conditional part.* Suppose the average class number over the cap's trace set is at least `M^{delta}`, i.e.
`R(C) >= #trd(C) * M^{delta}`. Since `#trd(C) >= N_c / maxmult` and, for a cap not already at the determinant level,
`#trd(C) = Omega(vol)` (numerically `#trd(C) = 0.94 vol, 1.02 vol` at `k = 8, 9`), one gets

```
   sum_{psi in X_M} f(psi) >= R(C) >= c M^{2/5+delta} ,                                            (4.2)
```

which beats `1/eps = M^{4/5}` as soon as `delta > 2/5`. Numerically the mean fibre over the cap's trace set is
`1.3` (k=8) and `1.4` (k=9) times the global mean `1.81 sqrt N`, so `R(C)/(vol sqrt N) = 2.4, 2.5` and
`delta ~ 1`; the relaxation is `2.4e3 vol` and `5.1e3 vol`, or `1.0e3` and `1.7e3` times `1/eps` (§5). So the
class-function family is *empirically* 10^3 times too lossy and is capped at rate `~2`.

*What is missing for the unconditional closure.* The only gap is the distribution of the class numbers `h(D_tau)`
over the cap's trace set: the small values (e.g. `h(-512) = 8`) are sparse but not excluded pointwise by Siegel.
Ruling them out uniformly is a **class-number-in-short-sets** statement (`sum` of class numbers over the trace
image of a tube), which is itself a known-hard problem (the analogue over `Q` is the class-number-in-short-interval
problem, open). So the round locates the failure of the class-function route exactly at this class-number
distribution, not at the trace formula itself.

*Remark.* The bound is the precise quantitative form of HANDOFF §5's "Ramanujan gives the two-point level and
nothing more" and of dsh 1's failure. It also explains why the *Clifford* case is provable and the general case is
not: the Clifford cap is a slab in `u`, and its class-function relaxation is still `vol * sqrt N` because the
sigma_2 trace is free — the trace formula cannot even see the provable case.

## 5. Numerics (`numerics/class_function_blind.py`, exact enumeration)

All counts are exact (enumerating `(u,t) in Z[z]^2` with `A_u+A_t = M`, `B_u+B_t = 0`; caps are tested with the
exact Bloch condition `|u conj(t_0) - u_0 conj(t)|^2 <= (M eps)^2/4`). Output:
`scratch/round_dsh8_classfun_out.txt`.

```
k=8: M=256 R'=16 eps=1.1842e-2  N=1,048,648 (16 M^2)  vol=36.76  1/eps=84.4  sqrt(N)=1024
     distinct traces 567,  r_tau mean 1849.5, max 5792,  r_tau/sqrt(N)=1.81
k=9: M=512 R'=22.63 eps=6.8012e-3 N=4,194,376 (16 M^2) vol=48.50  1/eps=147.0 sqrt(N)=2048
     distinct traces 1125, r_tau mean 3728.3, max 11840, r_tau/sqrt(N)=1.82
```

Cap statistics (6 random Haar centres at each k):

| k | `N_c` | `#traces` | max mult | relaxation `R(C)` | `R/vol` | `R/(1/eps)` | `R/N` |
|---|---|---|---|---|---|---|---|
| 8 | 8-112 (mean 46.7) | 5-64 (mean 34.7) | 1-4 | 8.9e3-1.8e5 (mean 8.9e4) | 2.4e3 | 1.05e3 | 0.085 |
| 9 | 8-96 (mean 53.3) | 8-84 (mean 49.3) | 1-2 | 3.5e4-4.8e5 (mean 2.5e5) | 5.1e3 | 1.69e3 | 0.059 |

Three readings. (i) `#traces = N_c` up to the multiplicity 1.1-1.4, i.e. the trace map is essentially injective on a
cap — the cap is a *transversal* to the conjugacy-class foliation. (ii) The fibre sizes are class-number-like with
a factor-700 spread (8 to 5792 at k=8); the mean is `1.81 sqrt N` and the cap's traces have mean `1.3-1.4` times
the global mean, i.e. the cap does *not* preferentially hit the sparse small-class-number discriminants. (iii) The
relaxation is `Theta(vol sqrt N)` with the predicted constant, and is over three orders of magnitude above the
determinant bound; the class function is *maximally* far from the cap.

## 6. What survives: the transverse Plücker fibration (exact new form of SA)

The trace fails because it is not constant on the core circle. The only real-linear functionals constant on the Hopf
fibre `C_0 = C psi_0` are the two components of the **transverse Plücker coordinate**

```
   Delta(psi) := u t_0 - u_0 t  in Z[z] ,        |Delta(psi)|^2 = M^2 |z(psi) - z_0|^2 / 4 .          (6.1)
```

Hence the cap is *exactly* the slab `{|sigma_1 Delta| <= M eps/2}`. This is the correct dual of §1-4 (a
non-class coordinate), and it gives a new exact identity. For `Delta in Z[z]` put
`R(Delta) := #{psi in X_M : Delta(psi) = Delta}`. Then

```
   N_c  =  sum_{Delta in D_delta} R(Delta) ,      D_delta := {Delta in Z[z] : |sigma_1 Delta| <= M eps/2}.   (6.2)
```

and `R(Delta)` is a **binary quadratic form representation number**: the solutions of the complex-linear equation
`u t_0 - u_0 t = Delta` are `u = Delta/t_0 + lambda u_0`, `t = lambda t_0`, and the norm condition is the
rational circle

```
   |lambda + c_Delta|^2  =  1 - |Delta|^2/M^2 ,   c_Delta := conj(Delta) u_0/(M t_0),   lambda in t_0^{-1} Z[z]   (6.3)
```

together with the `sigma_2` (second-embedding) norm condition. So SA at the critical scale is exactly

```
   (SA')   sum_{Delta in D_delta} R(Delta)  <=  2^{o(t)} (1 + vol)      for every cap centre psi_0,         (6.4)
```

a **two-dimensional partial-sum statement**: a disk of radius `M eps/2 = M^{1/5}` in the `Delta`-plane, of area
`vol`, over a measure `R` whose total is `N` and whose support is sparse (only `~vol` of the `~M^{12/5}` lattice
points of `D_delta` are realised). The main term of (6.2)-(6.4) is the volume; the whole difficulty is the
discrepancy of this 2-D sum. The second moment of `R` is trivial (`sum R^2 = N M^{o(1)}`), because the support is
sparse; this is the same barrier as the `S_l`/`M_0` one, now in radial form.

*Why this is the exact complement of §1-4:* the trace is a class function and sees `Theta(vol sqrt N)`; the
Plücker coordinate is the unique non-class linear coordinate and sees exactly the cap. Any proof of `alpha > 5/2`
must bound (6.4); no conjugacy-invariant input can.

## 7. Where the round stops; is it a new barrier?

**Stops at:** Theorem 4 / §4(c). The class-function relaxation is `Theta(vol sqrt N) = 2^{0.7t}` empirically, with
a `k`-independent constant at `k = 8, 9`, against the determinant's `2^{0.4t}`; so the family is empirically 10^3
times too lossy. The unconditional part stops exactly at
the pointwise class-number lower bound: Siegel is defeated by the sparse set of small-class-number discriminants
(`D = -512, h = 8`), and closing the gap is a **class-number-in-short-sets** input, itself a known-hard problem.
This is a conditional closure of the trace/character family and a precise location of its failure; it is *not* a
proof that `alpha <= 5/2`.

**New barrier or known?** It is a *sharpening* of dsh 1: dsh 1 showed one trace computation is vacuous, this round
shows *every* class function is empirically capped at rate `~2`, with the exact reason (the cap meets `Theta(vol)`
conjugacy classes, and each class has `Theta(sqrt N)` elements on average, so the relaxation is `vol sqrt N`), and
it isolates the residual obstruction (the class-number distribution on the trace set of the tube). It is not a new barrier
for the exchange rate; the surviving barrier is unchanged and is now seen from the dual side: the non-class
Plücker sum (6.4), equivalently the `S_l` shifted-convolution sum, equivalently the in-band pair count.

**One positive residue.** Identity (6.2)-(6.3) is new in this exact form and is a usable statement: it turns the
cap count into a **2-D disk sum of binary representation numbers of rational circles**, i.e. a
class-number/divisor-type measure with a *smooth radial cutoff*, and it exposes the two scales: the disk radius
`M^{1/5}` and the support sparsity `M^{-2}`. A future round could try a 2-D Poisson summation in `Delta` with the
modular transformation of the theta series of the norm form; the obstruction there is the same sparsity (the
dual measure is not a lattice measure because `Z[z]` is dense in `C`).

## 8. Files and reproduction

```
scratch/round_dsh8_alpha_gt_5_2.md        this report
scratch/round_dsh8_classfun_out.txt       captured output of the two runs below
numerics/class_function_blind.py          exact enumeration, trace fibres, cap relaxation (k = 8, 9)
numerics/trace_fibration.py               earlier version with the trace-formula check and cap trace spreads
```

Reproduce (both runs < 1 s and < 400 MB):

```
cd research/rate3/numerics
python3 class_function_blind.py 8
python3 class_function_blind.py 9
```

`main.tex` untouched; no file outside `research/rate3` modified.
