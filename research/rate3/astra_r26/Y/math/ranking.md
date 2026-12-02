[PROVED] Write \(s=(5/2+\varepsilon)^{-1}\), \(p=5/13\), \(k=2/13\), \(c=4/11\), \(l=1/22\), \(N=2^t\). For a one-sided statistic \(T\), use exponents \(T_+\le N^{b+o(1)}\) (available upper bound), \(T_+\le N^{a+o(1)}\) (sufficient bound), and gap \(\Delta=b-a\). For S2 use \(T_+=\max(0,\sup_{\mathcal R}a_t)\) directly, without adding 1. For S7 write \(7_X\) for OPEN 7 and \(7_T\) for the congruence statistic. For S5 write \(5_u\) for E11 and \(5_z\) for E3. In a conjunction take \(\max\) of the component gaps, in a disjunction take \(\min\). All powers in the tables are powers of \(N\), including the negative powers.

[PROVED] At the original cutoffs and with the original right hand sides, the following exponent comparisons hold.

| statistic | \(b\) | \(a\) | \(\Delta\) | exponent identity or implication |
|---|---:|---:|---:|---|
| S4 | \(7/15\) | \(67/150\) | \(1/50\) | \((1/3+67/150)/2=39/100\), 25D D0.4 |
| S2, \(d=1/10\) | \(-3/52\) | \(-3/26\) | \(3/52\) | (1) in `endpoint.md`, \(b=(-1/4+d)/\beta\) |
| S1 | \(1\) | \(10/13\) | \(3/13\) | \(2p=10/13>79/104\), 24A G3 |
| \(5_u\) | \(1\) | \(10/13\) | \(3/13\) | 25E E9b–E10, \(p>79/208\) |
| \(7_X\) | \(1\) | \(10/13\) | \(3/13\) | \(X_j^*\le X_j\ll\mathcal A_j\), 25G (4) |
| S3 | \(19/11\) | \(16/11\) | \(3/11\) | \(1+2c=19/11,\ 4c=16/11\), 24C K2, R1–R6 |
| \(5_z\) | \(19/11\) | \(16/11\) | \(3/11\) | 25E E1–E2, \(1+c=15/11<16/11\) |
| S6 | \(1\) | \(8/13\) | \(5/13\) | \(2p-k=8/13\), 25F (5) |
| \(7_T\) | \(43/22\) | \(31/22\) | \(6/11\) | \(2-l=43/22,\ 4c-l=31/22\), 25G (10), `residue.md` |

[PROVED] With S5 read as \(5_z\land5_u\) and S7 as \(7_X\lor7_T\), the original order by \(\Delta\) is
\[
 S4\prec S2\prec S1=S7\prec S3=S5\prec S6.
\]
For the rate-implying component \(5_u\) alone, \(\Delta(5_u)=\Delta(S1)\). E3 tests the pole counterpart of the shifted sum; the pole belongs to the major set in R4. E3 alone gives no uniform implication in R4. The comparisons are comparisons of sufficient power savings, with \(\mathrm{S6}\Rightarrow\mathrm{G5}\Rightarrow 7_X\) and \(5_u\Longleftrightarrow\{\max_j V_j\le N^{10/13+o(1)}\}\) by 25F Cor. 6, 25G §6 and 25E E10.

[PROVED] For \(0<\varepsilon\le5/238=300/119-5/2\), retain the fixed statistics, moduli and cutoff sets in S1, S3–S7. In S2 use the specified P4 family \((\beta,\theta)=(5/2+\varepsilon,\varepsilon/4)\). The right hand exponents below suffice for every rate \(\alpha<5/2+\varepsilon\) in each rate-implying row. For \(5_z\) the right hand exponent is the pole specialization of the square-function budget only.

| statistic | \(b\) | \(a(\varepsilon)\) | \(\Delta(\varepsilon)\) | derivation |
|---|---:|---:|---:|---|
| S2 | \(s(-1/4+\varepsilon)\) | \(s-1/2\) | \(3s\varepsilon/2\) | \(\sqrt N N^a=J\), (1) in `endpoint.md` |
| S4 | \(7/15\) | \(7/15-4\varepsilon/5\) | \(4\varepsilon/5\) | \(\varepsilon+(5/2)(a+1/3)/2=1\) |
| S1 | \(1\) | \(2s\) | \(1-2s\) | \(B_j/H\ll N^{1-2p+o(1)},\ 79/104<2s\) |
| \(5_u\) | \(1\) | \(2s\) | \(1-2s\) | \(79/208<s\), E9b |
| \(7_X\) | \(1\) | \(2s\) | \(1-2s\) | \(3/8<s,\ 79/104<2s\), 25G (4) |
| S3 | \(1+2c\) | \(2c+2s\) | \(1-2s\) | \(N^{-c}N^{a/2}=N^s\), R4 |
| \(5_z\) | \(1+2c\) | \(2c+2s\) | \(1-2s\) | \(1+c<2c+2s\), E1–E2 |
| S6 | \(1\) | \(2s-k\) | \(1-2s+k\) | \(Q=N^{k+o(1)},\ QD_j\le N^{2p+o(1)}\), 25F (5) |
| \(7_T\) | \(2-l\) | \(2c+2s-l\) | \(2-2c-2s\) | \(S(x)\le(\ell/4)(M_x(T)-C(T))\), 25G (10) |

[PROVED] In particular, for the seven \(\varepsilon\)-weakenings as \(\varepsilon\downarrow0\),
\[
 S2\prec S4\prec S1=S3=S5=S7\prec S6,
 \qquad \frac{\Delta_2}{\varepsilon}\to\frac35,
 \quad \frac{\Delta_4}{\varepsilon}=\frac45,
 \quad 1-2s\to\frac15.
\]
The full and weakened rankings need not agree at the original row's rate if the original reduction gives a stronger rate than stated. For the original 24B L6 bound alone, \(b_{2,\rm L6}=s(-1/4+6\varepsilon/5)\), \(\Delta_{2,\rm L6}=17s\varepsilon/10\), equal to \(17/260\) at \(\varepsilon=1/10\); (1) saves \(\varepsilon s/5\). With P3 fixed even in the weakening, the corresponding pair \((a,\Delta)\) is \((s-1/2,23/52-s)\). Replacing P4's amplifier by \(L=J^{\theta'}\) gives the distinct gap \(s(\varepsilon+2\theta')\) by the same proof when \(0<\theta'<(3-\beta)/2\).

[PROVED] For S4, D0.4 gives \(C_t(N^{-2/5})\le N^{v+o(1)}\) from a bound \(N^{a+o(1)}\) on D0.6's centered statistic, for \(v=\max(39/100,(1/3+a)/2)\), \(a\ge2/5\). The upper baseline \(7/15\) is proved in `phase.md`. At the fixed critical radius, ordinary covering at cost \(N^{2(2/5-s)}\) requires
\[
 a=7/15-6(2/5-s),\qquad \Delta_{4,\rm cover}=6(2/5-s)=\frac{24\varepsilon}{25+10\varepsilon}.
\]
Instead split \(t=u+h\) as in (1) of `endpoint.md`. From \(D_t\subseteq\bigcup_{g\in G_h} gD_u\),
\[
 C_t(J^{-1})\ll 2^h C_u(2^{-2u/5})\le J^{\varepsilon+(5/2)v+o(1)} .
\]
Thus \(v=(2/5)(1-\varepsilon)\) suffices, as in the table. At \(a=67/150\) the resulting endpoint is \(5/2+1/40=101/40\). Both implications use a uniform cap estimate only after the separate major-centre bound of D0.4 is included.

[PROVED] The remaining weakened cutoffs follow by bounding the cap count by \(N^{s+o(1)}\) at its *original* radius \(N^{-p}\) or \(N^{-c}\), larger than \(N^{-s}\). In the angular rows this follows from the square root in 24A C2, G3, 25E E10 or 25G (4). For the S6 row use
\[
 V_j\le Q(D_j+P_{j,k_t}-M_{j,k_t}),\qquad k_t=\lfloor2t/13\rfloor,
 \quad D_j\ll N^{1-p+o(1)},\quad k+1-p=2p.
\]
If the mesh and depth are both retuned as in 25F Cor. 4, \(J=N^s,\ k_t=\lfloor(3s-1)t\rfloor\), the corresponding \((b,a,\Delta)\) is \((1,1-s,s)\). The empirical main term on a rich band on this ray has exponent \(3-6s\); its difference \(2-5s\) from the target exponent is a relative precision, not an upper estimate for the centered error. For S3, R1 and R4 give \(C_t(N^{-c})\ll N^{1-2c}+N^{-c}(N^{4c+o(1)}+N^{a+o(1)})^{1/2}\) on the minor set and \(N^{c+o(1)}\) on the major set. For \(7_T\) use the additional factor \(\ell=N^{l+o(1)}\) in the energy bound. A uniform cap exponent \(s\) at radius \(N^{-s}\) suffices since \(\sum_t2^{-t(1/\alpha-s)+o(t)}<\infty\) for \(\alpha<1/s\) (24A C3).

[PROVED] For \(J=N^v\), \(1/3<v\le2/5\), on each mesh band \(A_j\) with \(0\le p_3\le3^{-1/2}+O(J^{-1})\), the uncentered Fejér pair sum and the absolute smooth-kernel pair sum in 24A F4 are \(\ll N^{1+o(1)}\). In particular \(b=1\) applies to S1, \(5_u\), S6 and \(7_X\).

*Proof.* Subdivide the folded angle circle into \(H\asymp J\) equal cells. Each preimage in \(A_j\) consists of at most eight patches of diameter \(O(J^{-1})\). In the physical band choose a centre for each patch at the corresponding mesh midpoint. Their chord-\(c_0/J\) discs have bounded overlap for fixed small \(c_0>0\). With \(n_i\) a physical patch mass and \(C(y)=\#(D_t\cap B_{c_1/J}(y))\), one has \(C(y)\ge n_i\) on its disc for fixed large \(c_1\). By the fourfold parity-ball identity, \(C(y)=6(S_t B_{z,c_1/J})(y)\); hence \(\bar C\ll N/J^2\) and \(\int|C-\bar C|^2d\sigma\ll (1+t)^2N/J^2\) by the supplied Ramanujan bound. Integration over the discs gives
\[
 \sum_i n_i^2\ll J^2\!\int|C-\bar C|^2d\sigma+J\bar C^2\ll (1+t)^2 N+N^2/J^3\ll N^{1+o(1)}.
\]
Folding costs at most eight by Cauchy–Schwarz. Between folded cells at circular index distance \(h\), the Fejér kernel is \(O((1+h)^{-2})\), and \(2n_i n_{i+h}\le n_i^2+n_{i+h}^2\). For F4 use its \(O(1)\) bound for \(h=O(1+\log N)\) and \(O(N^{-3})\) tail. Positive Fejér summands majorize the congruence-restricted sum in S6, with \(M_{j,k_t}\ge0\). G3, E9b and 25G (4) transfer the corresponding upper bounds. The argument preserves the true orbit measure in the \(L^2\) identity; the individual-frequency subset lower bound in 24A F3 does not supply an upper bound of main-term size. \(\square\)

[PROVED] Alternatively set the angular or spherical mesh itself to \(J=N^s\), with \(5/13\le s<2/5\). Retain the numerical powers of \(N\) in the G3, E9, R6 and OPEN 7 deletions, the major set of 24C R4 at its original radius, and \(\ell=N^{l+o(1)}\) in the congruence test. For the first-difference test use its prescribed admissible depth at this mesh. The corresponding moving-mesh exponents are

| statistic | \(b\) | \(a\) | \(\Delta\) |
|---|---:|---:|---:|
| S1, \(5_u\), \(7_X\) | \(1\) | \(2s\) | \(1-2s\) |
| S3, \(5_z\) | \(1+2s\) | \(4s\) | \(1-2s\) |
| S6, depth \(\lfloor(3s-1)t\rfloor\) | \(1\) | \(1-s\) | \(s\) |
| \(7_T\) | \(2-l\) | \(4s-l\) | \(2-4s\) |

*Proof.* In 24A G3 the deletion costs \((N/J)(1+U),\ N/J+(N/J)^2/Y,\ NS_0/J^3,\ \sqrt N(S_0/J)^{3/2},\ N^2\lambda^2/J^2\) all decrease with \(J\). Thus the \(N^{79/104+o(1)}\) error still fits inside \(N^{2s}\). In 25E E9c–d the small divisors and small least common multiples cost \(N^{79/208+o(1)}\) in norm and \(N^{79/104+o(1)}\) in squared norm, respectively. The smoothed norm costs \((1+t)\sqrt{N/(J\lambda_E)}\), \(\lambda_E=N^{-15/104}\); the final deletions cost \(N^{o(1)}(N/J+(N/J)^2/Y+(N/J)X)\), all bounded by the original errors. In 25G (4) the baseline occupancy \(B_j/H\ll N^{1-2s+o(1)}\) stays below \(N^{3/8}\); the cap and tail arguments therefore still apply. Use the preceding cell bound and 25F Cor. 4.

For \(R_t^*\), 24C M3, V1 and V3 bound the deleted mass by
\[
 N^{o(1)}(NJ+N^3J N^{-21/11}+N^2J N^{-10/11})\ll N^{4s+o(1)}.
\]
The angular cut discards zero mass, and \(J\le\sqrt N,\ N^{-21/11}\le J^{-2}\). The R4 major caps shrink. K2 gives \(b=1+2s\), and the energy term in the cap bound is \(J^{-1}N^{a/2}\). E1's local-term error is \(N^{1+s+o(1)}\). At the pole the deleted equal-folded fibres also cost \(N^{1+s+o(1)}\) by the relative norm multiplicity, K1 and \(\sum_p J/\max(J^{-1},\sqrt{1-p_3^2})\ll(1+t)NJ\) (24C V1). For \(7_T\), the proved bound in \(\texttt{residue.md}\) is \(b=\max(1+2s+l,2-l)=2-l\); the transfer factor costs \(N^l\). \(\square\)

[PROVED] In state-count normalization, either scalar control on \(8\mid t\) has equatorial mass \(4b_t\), with \(b_t=\sqrt N\) or \(1+3a\sqrt N/(t+3)\), \(0<a<1\). Hence \(V_0=16(1-1/m)b_t^2\gg_a N/(1+t)^2\), by 25F Cor. 5. For the true orbit the equatorial fibre has \(N^{o(1)}\) points (24A F1). In S6 the implication uses precisely the bound \(D_j\ll N^{1-p+o(1)}\) on the equal-latitude part as well as the off-diagonal hypothesis. In S3 the pole atom also contradicts the R4 major-centre cap bound. In \(7_X\) the mass-coordinate tail of 25G §4 is \(\gg_a N/(1+t)^2\). The modeled tail exceeds \(N^{2s+o(1)}\) since \(2s<1\).
