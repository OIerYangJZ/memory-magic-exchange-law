[PROVED] Put \(s=4n_t\), \(Q=X\cdot X-s\), \(K=\mathbb Q(\sqrt2)\), \(V_d=K[X]_{\le d}/((Q)\cap K[X]_{\le d})\). For the distinct doubled shell points \(Z_J\) of `sections.md` let
\[
 \mathcal V_{d,m}(Z)=\{F\in V_d: F\in\mathfrak m_z^m\ (z\in Z)\},
 \qquad W=\mathcal V_{2,1}(Z_J).
\]
Each of the following implies \(\mathcal V_{67,34}(Z_J)\ne0\):
\[
\begin{aligned}
 &|Z_J|\le15;\\
 &\exists\text{ affine hyperplane }H:\ |Z_J\setminus H|\le1;\\
 &\exists\,L:K^4\to K^2\text{ affine of rank two}:\quad |L(Z_J)|\le3;\\
 &\exists\,1\le j\le34:\quad
 \dim_K\operatorname{im}\big(\operatorname{Sym}^j W\longrightarrow V_{2j}\big)>(2j+1)^2 .
\end{aligned}                                                              \tag{1}
\]
In particular the last condition holds if four elements of \(W\), homogenized in degree two, define a dominant rational map of the projective shell to \(\mathbb P^3\).

*Proof.* The first assertion is the dimension calculation in `interpolation.md`. For the second take a \(K\)-hyperplane \(L=0\) through the indicated subset, using its affine \(K\)-span. If \(P\) is the exception, \(L^{34}(P\cdot X-s)^{17}\) has degree at most 51 and order at least 34 everywhere on \(Z_J\); use \(L^{34}\) when there is no exception. For the projection criterion, enlarge the image set to three points in \(K^2\). Pull back the product of the three lines joining pairs. It is a nonzero cubic section of order at least two at each point of \(Z_J\); take its 17th power. For the last criterion, \(\dim V_{2j}/V_{2j-1}=(2j+1)^2\) by monic division. Some nonzero linear combination of the products drops to degree at most \(2j-1\). It belongs to \(\mathfrak m_z^j\) for every \(z\in Z_J\). Multiply by the \((34-j)\)-th power of any nonzero element of \(W\); the shell ring is a domain. Under dominance, the \(\binom{j+3}{3}\) monomials in the four homogenized sections are linearly independent, since a homogeneous relation would contain their image in a proper hypersurface. Homogeneous degree \(2j\) sections dehomogenize injectively on the affine dense open. At \(j=19\), \(1540>1521\). \(\square\)

[PROVED] Let \(d,m\) be fixed, \(2m>d\), and let \(Z=Z_J\) have affine rank four. Put \(\sigma=1/8+3\eta\). If \(\mathcal V_{d,m}(Z)\ne0\), then at least one of
\[
 \begin{split}
 &Z\subset\Gamma,\quad \Gamma\text{ a union of projective curves on the shell of total degree }O(d^2),
 \quad |Z|\le N^{\sigma/8+o(1)};\\
 &|Z\setminus H|=1 \quad\text{for a }K\text{-hyperplane }H,\qquad 3m\le2d
 \end{split}                                                                  \tag{2}
\]
holds.

*Proof.* Homogenize a nonzero section in the factorial homogeneous coordinate ring of the smooth projective shell over \(\overline K\), and factor it into distinct homogeneous primes \(G_i\) with exponents \(b_i\) and generator degrees \(j_i\). Then \(\sum b_i j_i=d\). Take the pairwise divisor intersections and the singular loci of the reduced divisors. These are contained in curves of total degree \(O(d^2)\): the pairwise cuts cost \(2j_i j_k\); on each reduced divisor a Jacobian minor of the quadric and \(G_i\) of degree \(j_i\) cuts properly and contains its singular locus. Such a minor exists by generic smoothness of the prime complete intersection in characteristic zero (the differentials of its fraction field have dimension its transcendence degree). These degree and divisor calculations are those of the checked S4al divisor lemma. Outside these curves a zero has order equal to the exponent of its unique smooth prime. If all exponents are less than \(m\), the first alternative follows, by the packet minima and the checked affine curve bound used in `congruences.md`. If \(b_i\ge m\) then \(j_i=1\) and this factor is unique, so its hyperplane descends to \(K\). A hyperplane at infinity of exponent at least \(m\) would leave a residual section of degree \(d-b_i<m\) with order \(m\) at every affine point.

For any two distinct real shell points \(P_1,P_2\) and nonzero section \(G\) of degree \(d'\), choose a third real sphere point outside its zero set and the line \(P_1P_2\). Such points exist since stereographic parametrization makes the real locus Zariski dense. Their affine plane cuts out a smooth real circle. Its projective parametrization by three binary quadratics pulls \(G\) back to a nonzero binary form of degree at most \(2d'\) after homogenization. The two orders sum to at most \(2d'\); in particular a single order is at most \(2d'\). Apply this to the section left after division by the \(b_i\)-th power of the linear factor. Two points off the corresponding hyperplane would require \(2m\le2(d-b_i)<2m\). This excludes the hyperplane at infinity by full rank. Rank four supplies one exception for an affine hyperplane and its order gives \(m\le2(d-b_i)\le2(d-m)\). \(\square\)

[PROVED] Write \(\mathcal P_{\eta,d,m}(t,\Pi)\) for the packets of affine rank four with \(\mathcal V_{d,m}(Z_J)=0\). At \(3/40<\eta<3/8\), for fixed \(d/2<m\le4d/5\),
\[
 \sup_\Pi\sum_{J\notin\mathcal P_{\eta,d,m}(t,\Pi)} |Z_J|
 \le N^{3/8-\tau_\eta+o(1)},\qquad
 \tau_\eta=\min\left\{\frac{\eta-3/40}{4},\frac5{128}\right\}.                       \tag{3}
\]
For \(\eta=37/160\), the proved hyperplane saving is \(\delta_H=5/128\), the off-hyperplane saving is \(33/256\), and
\[
 \big[\ \forall t\gg1,\ \forall\Pi:\ \mathcal P_{37/160,d,m}(t,\Pi)=\varnothing\ \big]
 \ \Longrightarrow\ (0,133/48)\subset\mathfrak R_{\rm all}.
                                                                            \tag{4}
\]
More generally, at \(\eta=37/160\),
\[
 \sup_\Pi\sum_{J\in\mathcal P_{\eta,d,m}(t,\Pi)}|Z_J|\le N^{3/8-\epsilon+o(1)}
 \quad\Longrightarrow\quad
 (0,\tfrac83(1+\min\{\epsilon,5/128\}))\subset\mathfrak R_{\rm all}
 \qquad(\epsilon>0).
\]
Restricting the premises to Hopf cap planes gives the corresponding inclusions in \(\mathfrak R_2\).
Without that premise the checked F3 and G1 inclusions are
\[
 (0,171/67)\subset\mathfrak R_2,\qquad (0,28/11)\subset\mathfrak R_{\rm all}.
\]

*Proof.* Rank at most three gives one hyperplane. By (2) each remaining counted packet is covered by bounded-degree curves or one hyperplane and at most one additional point. Sum over \(O(N^{3/8-\eta})\) packets. The curve sum has saving
\[
 \eta-\sigma/8=5\eta/8-1/64 .
\]
It exceeds \((\eta-3/40)/4\) for \(\eta>3/40\); the single-point allowance also suffices. Apply (7) of `sections.md` to the hyperplanes. At the stated parameters the two savings follow by substitution. Under the premise of (4), the count includes the whole tube. The shell lifts dominate the exact word counts by Appendix E. The checked split and Gibbs criterion of G1 (04_exchange) at \(c=3/8\), \(f=c-\tau\), gives
\[
 \ell_c=\min\{c/(1+\tau),c-\tau/3\}=c/(1+\tau)
 \quad(0\le\tau\le1/8).
\]
For the Hopf counts use the same cap splitting, cover and truncated Gibbs sum for two rounds. Taking \(\tau=5/128\) gives \(1/\ell_c=(8/3)(133/128)=133/48\). The checked unrestricted inclusions use F3 (09_rate, with cutoff) and G1 (05_rates) with the checked S4al input. \(\square\)

[PROVED] For \(8\mid t\), the conclusion of a uniform whole-tube estimate (3) with empty exceptional families fails on the positive controls \(\widetilde A=2I\) and \(\rho_t\). Even (7) of `sections.md` fails for their positive lifts of the pole atom with the pole-fibre plane contained in each chosen hyperplane.

*Proof.* The two pole masses are \(\sqrt N\) and \(1+3c\sqrt N/(t+3)\), \(0<c<1\), respectively, by the checked S4ga pole calculation. All lifts of this atom lie on the pole fibre; its real two-plane belongs to an affine hyperplane through the origin. Summing the mass in that hyperplane over the phase partition gives at least \(N^{1/2-o(1)}\). The integral point counts in (1) of `congruences.md`, the section lattice covolumes and the E5 plane-fibre estimate in `sections.md` concern distinct shell numerators. \(\square\)

[OPEN] Put \(\eta_0=5/16-71\log_2(1+\sqrt2)/1464\). Take \(d,m\in\mathbb Z_{\ge1}\) independent of \(t,\Pi,J\). At rank at most three let \(H_J\) contain \(Z_J\); in full rank let \(H_J\) be the affine linear divisor of exponent \(\ge m\) of a chosen section when present, and a hyperplane disjoint from \(Z_J\) otherwise. With packet lengths \(\asymp N^{-3/8+\eta}\) and unrestricted fixed width constants, the unresolved alternatives are
\[
\begin{array}{c|l}
 1/40<\eta\le3/40 &
 \exists\ d/2<m\le4d/5,\ \delta>0:\quad
 \mathcal P_{\eta,d,m}(t,\Pi)=\varnothing, \sup_\Pi\sum_J\#(Z_J\cap H_J)\le N^{3/8-\delta+o(1)}
 \\
 3/40<\eta<\eta_0 &
 \exists\ d/2<m\le4d/5:\quad \mathcal P_{\eta,d,m}(t,\Pi)=\varnothing
\end{array}
 \quad(t\gg1,\ \forall\Pi).
\]
In particular at \((\eta,d,m)=(37/160,67,34)\) it suffices to decide
\[
 \ker\!\left(V_{67}\longrightarrow\bigoplus_{z\in Z_J}
          \mathcal O_{Q,z}/\mathfrak m_z^{34}\right)\ne0
\]
on the full-rank packets with \(|Z_J|\ge16\), at least two points outside every hyperplane, at least four images under every rank-two affine projection over \(K\), and \(\dim\operatorname{im}(\operatorname{Sym}^j W\to V_{2j})\le(2j+1)^2\) for all \(1\le j\le34\). For the rate implication alone, the weaker missing estimate at these parameters is
\[
 \sup_\Pi\sum_{J\in\mathcal P_{37/160,67,34}(t,\Pi)}|Z_J|
 \le N^{3/8-\epsilon+o(1)}\qquad(\epsilon>0).
\]

[FALSE: the sixteen primitive shell numerators in `integral_obstruction.md`] For any fixed \(\eta_0\le\eta<3/8\), there exist fixed integers \(D,M\) with \(D/2<M\le4D/5\) such that every full-rank packet of length \(O(N^{-3/8+\eta})\) in every sufficiently large shell satisfies \(\mathcal V_{D,M}(Z_J)\ne0\).
