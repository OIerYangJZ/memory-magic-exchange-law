[PROVED] Write \(T\preceq a\) for \(T_+\ll_\eta N^{a+\eta}\ (\forall\eta>0)\), uniformly over the indices of \(T\). For a rate \(5/2+\epsilon\) put
\[
 s=(5/2+\epsilon)^{-1},\qquad \delta=2/5-s .
\]
Use the following normalization of the exponent distance. If the applicable estimate gives \(T\preceq b\), the sufficient estimate is \(T\preceq a\), and the cap estimate contains \(N^c T_+^{\,v}\), put \(\Delta=v(b-a)\). For a conjunction take the maximum of the component distances and for a disjunction the minimum. The exponents \(b\) are those of the estimates below. Thus \(\Delta\) ranks the power improvements in these bounds, with \(v=1\) for the matrix coefficient and \(v=1/2\) for the pair sums. The optimal unconditional exponent satisfies \(\inf\{b':T\preceq b'\}\le b\).

[PROVED] For S4 let \(e=N^{-2/5},\ h=N^{-1/3}\), and use the occupancies \(n_i(x)\), signed mass \(A_x\), mean \(M\), and centered count \(U\) of 25D D0.3–4. Then
\[
 \max_{x,i}n_i(x)\le N^{11/45+o(1)},\qquad
 \sup_x U(x)\le N^{29/45+o(1)}.                                    \tag{8}
\]
Indeed split each word at depth \(t-k\) as in (1) of \(\mathtt{endpoint.md}\), with \(k=\lfloor34t/45\rfloor-C\) and \(C\) a sufficiently large absolute integer. There are \(O(2^{t-k})\) possible left factors. Undo one such rotation on the signed unit quaternions of a single cell by quaternion left multiplication. Before this isometry all the points are within distance \(O(e)\) of a unit great-circle arc of length \(O(h)\). Relative to the tangent line at its midpoint the differences have length \(O(h)\) and perpendicular components \(O(e+h^2)=O(e)\). The same bounds hold after the isometry. Lift the resulting points at common depth \(k\) to numerators, of radii \(\asymp2^{k/4}\) in the two embeddings. Every minor of three differences belongs to \(8^{-1}R\), and its absolute field norm is at most \(C_1 2^{3k/2}he^2<1/64\), since \((3/2)(34/45)=17/15\). Every such minor vanishes. Each left factor therefore contributes \(N^{o(1)}\) by the affine-plane binary norm bound (Appendix E, E5). Both signs cost at most a constant. Now \(A_x\le N^{2/5+o(1)}\) (25D D0.5) and
\[
 U\le \sum_i n_i^2+M^2/m\le A_x\max_i n_i+O(N^{1/15}),\qquad
 2/5+11/45=29/45 .
\]

[PROVED] Use \(G=P_j^*-B_j^2/H\), \(T=\mathcal T_j\), \(F=P_{j,k}-M_{j,k}\), \(X=X_j^*\) from \(\mathtt{mesh.md}\) and 25G §3. Write \(R=R_t^*(x)-(2N-1)^2\) on \(S^2\setminus\mathcal M_t\), \(E=\sum_h(C_t(h)-L_t(h))\) at the pole, and \(D=M_x(T_\ell)-C(T_\ell)\) on \(S^2\setminus\mathcal M_t\), where \(T_\ell(a)=2\mathbf1_{a=0}+\mathbf1_{a=2}+\mathbf1_{a=-2}\), \(\ell=N^{1/22+o(1)}\) as in 25G §6. The respective unconditional positive-part exponents are
\[
 \begin{array}{c|cccccccc}
       &G&T&F&X&U&R&E&D\\ \hline
 b     &1&1&1&1&29/45&19/11&19/11&2 .
 \end{array}
\]
The first four follow from M2–M4, the fifth from (8). For \(R,E\) apply 24C R1–R3 and 25E E1–E2, using \(15/11<16/11<19/11\). For \(D\), positivity gives \(M_x(T_\ell)\le2M_x(1)\ll N^2\). For S2, (1) gives \(b=(-1/4+d)/\beta\) in base \(N\).

[PROVED] Define the following \(\epsilon\)-weakenings. In S1, S5 (uniform), S6 and S7 (angular), use \(J=N^s\), the cutoffs M4, and \(k=\lfloor(3s-1)t\rfloor\); in S7 retain \(m_0=\lceil N^{3/8}\rceil\). The upper bounds are respectively \(G\preceq2s,\ T\preceq2s,\ F\preceq1-s,\ X\preceq2s\). For S2 take \(d=\epsilon\) in P4. For S3, S5 (pole) and S7 (congruence) retain \(J_C=N^{4/11}\), the original geometric cutoffs and the prime size. Use
\[
 R\preceq 2s+8/11,\qquad E\preceq 2s+8/11,\qquad
 D\preceq 2s+15/22 .
\]
Indeed 24C R1, R4 give \(C_t(N^{-4/11})\ll N^{4/11+o(1)}+N^{-4/11}\sqrt{\sup R_+ +N^{16/11+o(1)}}\), and 25G gives \(0\le S(x)\le\ell D/4\) for the full kernel excess. For \(4/11\le s<2/5\) the smaller cap of radius \(N^{-s}\) inherits the bound \(N^{s+o(1)}\). The pole inequality alone supplies no all-centre conclusion: \(e_3\in\mathcal M_t\). In S4 retain all the original parameters and use \(U\preceq p(s)=7/15-6\delta\), \(0\le\delta\le1/300\). By (4) of \(\mathtt{quotients.md}\), \(C_t(N^{-2/5})\le N^{2/5-3\delta+o(1)}\); covering costs \(N^{2\delta}\) at radius \(N^{-s}\). The remaining cap implications are M5, (24B P4) and (25G §3), with \(3/8<s\) and deletion cost \(N^{2s-1/104+o(1)}\) in the last implication.

[PROVED] In the following table the component before the semicolon is the original target and the component after it is the \(\epsilon\)-target. \(\mathsf a(d)\) denotes \(\sup_{\mathcal R} a_t\le J^{-1/4-d/2+o(1)}\). Mesh indices and permitted centres are quantified uniformly. Equal ranks denote equal \(\Delta\). The common \(\epsilon\)-column uses \(0<\epsilon\le5/238\), i.e. \(0<\delta\le1/300\).

| Full rank | \(\epsilon\)-rank | Constraint | Target exponents or inequalities (full; weakened) | \(\Delta_{\rm full}\) | \(\Delta_\epsilon\) | Inputs |
|---:|---:|---|---|---:|---:|---|
| 1 | 1 | S2 | \(\mathsf a(1/10);\ \mathsf a(\epsilon)\) | \(3/52\) | \(3\epsilon s/2\) | Iwaniec–Sarnak; (1), (2), (6), (7) |
| 2 | 2 | S4 | \(U\preceq67/150;\ U\preceq7/15-6\delta\) | \(89/900\) | \(4/45+3\delta\) | Bombieri–Pila, Heath-Brown, Walsh; (8), 25D D0.4 |
| 3 | 3 | S7 | \((X\preceq10/13)\lor(D\preceq31/22);\ (X\preceq2s)\lor(D\preceq2s+15/22)\) | \(\min(3/26,13/44)=3/26\) | \(\min(1/2-s,29/44-s)=1/2-s\) | Bourgain–Rudnick–Sarnak, Deshouillers–Iwaniec; M3, 25G §§3,6 |
| 3 | 3 | S1 | \(G\preceq10/13;\ G\preceq2s\) | \(3/26\) | \(1/2-s\) | Duke–Friedlander–Iwaniec, Hilbert Poincaré coefficients; M2, M4 |
| 5 | 3 | S3 | \(R\preceq16/11;\ R\preceq2s+8/11\) | \(3/22\) | \(1/2-s\) | Bourgain–Rudnick–Sarnak, Matthiesen; 24C R1, R4 |
| 5 | 3 | S5 | \((E\preceq16/11)\land(T\preceq10/13);\ (E\preceq2s+8/11)\land(T\preceq2s)\) | \(\max(3/22,3/26)=3/22\) | \(1/2-s\) | Shiu, Deligne, Blomer–Harcos; 25E E1, E2, E10, M4 |
| 7 | 7 | S6 | \(F\preceq8/13;\ F\preceq1-s\) | \(5/26\) | \(s/2\) | Milićević; M4, M5, 25F Lemma 1 |

\[
 \frac{3}{52}<\frac{89}{900}<\frac3{26}<\frac3{22}<\frac5{26},
 \qquad \frac32\epsilon s<\frac4{45}+3\delta<\frac12-s<\frac s2 .
\]
For S5 uniform alone the full distance is \(3/26\). The normalized main-term error already proved at the pole is \(O(N^{-7/11+o(1)})\) for the local model; the required error for the arithmetic correlation is \(O(N^{-6/11+o(1)})\).

[PROVED] At the original mesh,
\[
 \begin{aligned}
 \mathrm{S6}&\Rightarrow (V_j\preceq10/13)_{j}
 \iff \mathrm{S5}_{\rm uniform},\\
 (V_j\preceq10/13)_{j}&\Rightarrow\mathrm{S1}
 \Rightarrow\mathrm{S7}_{\rm angular},\qquad
 \mathrm{S7}_{\rm congruence}\Rightarrow\mathrm{S3}.
 \end{aligned}
\]
The first line and first arrow of the second line are M4–M5. The other arrows are 25G §6 and \(S(x)\le\ell D/4\), \(1/22+31/22=16/11\). For the literal frequency cutoff in G5, \(\mathcal A_j\ll V_j\); E10 is the equivalence for the \(V_j\) version. The angular implication also holds with the weakened parameters by M4 and the oversize-cell Fejér estimate of 25G §3. On general unit-weight angle configurations, the reverse implication from the tail to the Fourier bound fails: for \(B=\lfloor N^{8/13}\rfloor\), take the inverse quantiles of \(y+N^{-1/52}\sin(2\pi y)/(2\pi)\). Each length-\(1/H\) arc has fewer than \(N^{3/8}\) points, but the first exponential sum is \(BN^{-1/52}/2+O(1)\) by bounded-variation quadrature. Thus \(X=0\) and \(\mathcal A_j\gg N^{21/26}\).

[PROVED] For \(1/3<a<2/5\), the cap premise \(C_t(N^{-a})\le N^{a+o(1)}\) implies \(\mathrm{S2}(d)\) whenever
\[
 d\le\min\left(1/10,\frac{1-5a/2}{a+1/2}\right).
\]
Indeed \(a\le1/(5/2+d)\) then, and a bounded covering at radius \(3/J\) followed by \(K_t\ll b C_t(3/J)\) gives \(K_t\le J^{(5/2+d)a+d/2+o(1)}\). For \(a=4/11,5/13\) the fractions are \(2/19,1/23\). Consequently S3 implies full S2; each of S1, S5 uniform, S6 and S7 angular implies \(\mathrm{S2}(d)\) for \(d\le1/23\). S4 implies \(\mathrm{S2}(d)\) for \(d\le1/60\) by (7). In particular every full statement and every rate-improving weakening above implies \(\exists d>0:\mathrm{S2}(d)\).

[PROVED] For the two scalar pole models and \(8\mid t\), their equatorial atom gives \(V_0\gg N/(1+t)^2\) and \(X_{m_0}\gg N/(1+t)^2\) (25E E7, 25G §4). On the \(N^{-2/11}\) polar annulus meeting \(S^2\setminus\mathcal M_t\), the lower bounds in 25G §5a for the full and the congruence excesses are
\[
 S^*(x)\gg N^{17/11}/(1+t)^2,\qquad
 M_x^*(T_\ell)-C^*(T_\ell)\gg N^{33/22}/(1+t)^2 .
\]
Here \(17/11-(2s+8/11)=33/22-(2s+15/22)=9/11-2s\ge1/55\). In (6) of \(\mathtt{endpoint.md}\) the pointwise deletion uses the two coprime numerator norms, and (8) uses the integral cubic minors as well as the fixed sphere equation. The all-latitude perturbations of 24A G4 give excess \(N^{21/26-o(1)}\) at relative weight change \(N^{-1/52}\); the estimates M2 and M3 alone allow such an excess since \(21/26<1\).
