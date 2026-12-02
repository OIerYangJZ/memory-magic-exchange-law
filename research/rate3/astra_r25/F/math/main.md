[PROVED] **Lemma 1 (two dyadic differences on the true latitude weights).**
Let \(5/13\le e\le2/5\), \(N=2^t\), \(s=(\sqrt2)^t\), \(J=N^e\), \(M=\lfloor J\rfloor\), \(L=N/M\), \(m=1+\lfloor M/8\rfloor\), \(R=\mathbb Z[\sqrt2]\), \(\mathfrak p=(\sqrt2)\). Put
\[
 j_*=\lfloor M(1/\sqrt3+1/J)\rfloor,\quad
 A_j=\{p\in D_t:j/M\le p_3<(j+1)/M\},\quad
 Z_p=sp_3,\quad \phi_p=\arg(p_1+ip_2).
\]
Let \(g=\lceil\log_2(4L)\rceil\), \(G=R/\mathfrak p^g\), \(V=|G|\). For \(n\in G\) define
\[
 a_h(n)=\sum_{p\in A_j:\,[Z_p]=n} e^{8ih\phi_p},\qquad
 r_n=a_0(n),\qquad B_j=\sum_n r_n,\qquad
 w_h=m^{-1}(1-|h|/m)_+ .
\]
For dyadic shift groups \(U_i=\mathfrak p^{k_i}/\mathfrak p^g\), \(0\le k_i\le g\), \(T_i=|U_i|\), put
\[
 b_{h,u}(n)=a_h(n+u)\overline{a_h(n)},\qquad
 C_{h,u,v}=\sum_n b_{h,u}(n+v)\overline{b_{h,u}(n)},
\]
\[
 Y_{j,h}=\frac V{T_1}\left(\sum_n|a_h(n)|^2+
 \sqrt{\frac V{T_2}}\sum_{u\in U_1\setminus\{0\}}
 \left[C_{h,u,0}+\sum_{v\in U_2\setminus\{0\}}|C_{h,u,v}|\right]^{1/2}\right).
\]
Then for sufficiently large \(t\),
\[
 \left|\sum_{p\in A_j} e^{8ih\phi_p}\right|^2\le Y_{j,h}\quad(0\le j\le j_*),\qquad
 \exists j\le j_*:\quad
 \sum_{h\ne0} w_h\inf_{U_1,U_2}Y_{j,h}
 \ \ge\ L^{3/2}N^{-o(1)} .
 \tag{1}
\]
In particular the lower exponents for this two-step majorant at \(e=2/5,5/13\) are respectively \(9/10,12/13\), against the sufficient exponents \(4/5,10/13\).

*Proof.* Distinct represented latitudes in \(A_j\) have \(0<|\mathrm N(Z-Z')|\le 2s^2/M=2L<V\) by the conjugate sphere equation. Thus reduction into \(G\) is injective on the distinct latitudes. By the norm fibre formula D1.1b–c of round 22,
\[
 R_*:=\max(1,\max_{j,n}r_n)\le N^{o(1)},\qquad B_j\le VR_* .
\]
Clifford symmetry and \(|D_t|=12N-6\) give \(B=B_j\gg L\) for some \(j\), since every point has a coordinate of absolute value at most \(1/\sqrt3\). Fix this \(j\) for the lower bound.

For any \(d:G\to\mathbb C\), \(U\le G\),
\[
 \left|\sum_n d(n)\right|^2
 \le \frac V{|U|}\sum_{c\in G/U}\left|\sum_{n\in c}d(n)\right|^2
 =\frac V{|U|}\sum_{u\in U,n\in G}d(n+u)\overline{d(n)} .
 \tag{2}
\]
Apply (2) first to \(a_h\), extract \(u=0\), then apply (2) to \(b_{h,u}\) for \(u\ne0\) and take absolute values on \(v\ne0\).

Write \(F_m(x)=\sum_h w_h e^{ihx}=m^{-2}|\sum_{d=0}^{m-1}e^{\mathrm i d x}|^2\). By positivity, keeping the coincident state pairs and removing frequency zero gives
\[
 \begin{aligned}
 \sum_{h\ne0} w_h |a_h(n)|^2
   &\ge r_n-r_n^2/m,\\
 \sum_{h\ne0} w_h |a_h(n)a_h(n')|^2
   &\ge r_nr_{n'}-r_n^2 r_{n'}^2/m .
 \end{aligned}                                                   \tag{3}
\]
Indeed the full second sum expands into \(F_m(8(\phi_p-\phi_q+\phi_{p'}-\phi_{q'}))\) over the two fibres, and each \(p=q,\ p'=q'\) contributes one.

Fix \(h\), \(s_h=\sum_n|a_h(n)|^2\). More generally let \(\lambda,\mu_u\) be any probability masses on \(G\), allowed to depend on \(h\), and set \(W_\lambda(u)=\sum_z\lambda(z)\lambda(z+u)\). The corresponding two applications of Cauchy–Schwarz, with the terminal diagonal separated, give the majorant
\[
 \mathscr Y=V\left(W_\lambda(0)s_h+
 \sum_{u\ne0} W_\lambda(u)\sqrt{V\left[W_{\mu_u}(0)C_{h,u,0}
     +\sum_{v\ne0}W_{\mu_u}(v)|C_{h,u,v}|\right]}\right).
\]
Indeed \(|\sum_n d(n)|^2\le V\sum_n|\sum_z\lambda(z)d(n+z)|^2\); uniform subgroup masses recover \(Y_{j,h}\). Now
\[
 W_{\mu_u}(0)\ge1/V,\quad C_{h,0,0}\le R_*^2 s_h,\quad
 C_{h,u,0}\le V R_*^4,\quad
 \sum_uW_\lambda(u)C_{h,u,0}
 =\sum_n\left(\sum_z\lambda(z)|a_h(n+z)|^2\right)^2\ge s_h^2/V .
\]
If \(W_\lambda(0)\ge s_h/(2VR_*^2)\), the first term of \(\mathscr Y\) is at least \(s_h^2/(2R_*^2)\). Otherwise \(\sum_{u\ne0}W_\lambda(u)C_{h,u,0}\ge s_h^2/(2V)\); using \(\sqrt{C_{h,u,0}}\ge C_{h,u,0}/(\sqrt V R_*^2)\) gives \(\mathscr Y\ge s_h^2/(2\sqrt V R_*^2)\). Thus even for adaptive shift measures
\[
 \sum_{h\ne0}w_h\inf_{\lambda,(\mu_u)}\mathscr Y
 \ge\frac{(\sum_{h\ne0}w_hs_h)^2}{2\sqrt V R_*^2}
 \ge\frac{(1-R_*/m)^2 B^2}{2\sqrt V R_*^2}
 \ge L^{3/2}N^{-o(1)}
\]
by (3) and \(\sum_h w_h=1\). \(\square\)

[PROVED] **Lemma 2 (arithmetic-frame completion, NOTES §9).**
Write \(L_0=\log_2(1/\varepsilon)\), \(t=5L_0/2+O(1)\), \(h=2L_0+O(1)\), \(q=2^h\). In the balanced completion of §9 with these parameters, the respective cell, completion, primal and dual scales are
\[
 \varepsilon^{-1}\asymp q^{1/2}\asymp N^{2/5},\qquad
 T_0\asymp N\varepsilon\asymp q^{3/4},\qquad q/T_0\asymp q^{1/4}.
\]
A completion error \(q^{1/2+o(1)}\) permits a full cell count. In the hybrid sum let \(M_0=\mathbb Q(\zeta_8)\), \(F=\mathbb Q(\sqrt2)\), \(\nu(z)=z\bar z\), \(D(z)=2^{k'}-\nu(z)\) and \(A(z)=\psi(z)a_\chi(D(z))\), with \(a_\chi(d)\) the character-weighted relative norm coefficient. For a shift \(b\), on the common summation domain,
\[
 A(z+b)\overline{A(z)}
 =\psi(z+b)\overline{\psi(z)}\,
 a_\chi\!\left(D(z)-\operatorname{Tr}_{M_0/F}(\bar z b)-\nu(b)\right)
 \overline{a_\chi(D(z))}.
 \tag{4}
\]
In particular restricting \(b\) to a high dyadic ideal and linearizing the local character leaves the two norm coefficients in (4).

*Proof.* The scales follow by substitution. Identity (4) follows by expanding \(\nu(z+b)\). For the trivial norm character \(a_1(d)=\#\{w\in\mathbb Z[\zeta_8]:\nu(w)=d\}\), the pullback in (4) can take zero and positive values within a single unit class even with \(D\) totally positive. Indeed let \(k'=2^a\), \(a\ge1\), \(d\ge1\), \(49\cdot2^{\lceil d/2\rceil}<2^{k'/2}\), and \(z_0=1\). Then
\[
 D(z_0)=2^{2^a}-1
 =\prod_{j=0}^{a-1}(1+2^{2^j})
 =\nu\!\left(\prod_{j=0}^{a-1}(1+\mathrm i(\sqrt2)^{2^j})\right).
\]
Choose \(1\le z_1\le 49\cdot2^{\lceil d/2\rceil}\) with \(z_1\equiv1\pmod{2^{\lceil d/2\rceil}}\), \(z_1\equiv2^{k'/2}+7\pmod{49}\). Then \(z_1\equiv z_0\pmod{\mathfrak p^d}\), \(D(z_1)>0\), and \(v_7(D(z_1))=1\). At \(\mathfrak l=(3+\sqrt2)\mid7\), \(v_{\mathfrak l}(D(z_1))=1\); its residue field is \(\mathbb F_7\), so \(\mathfrak l\) is inert in \(F(i)/F\). Every relative norm has even valuation there, hence \(a_1(D(z_1))=0<a_1(D(z_0))\). For the actual angular coefficients on the summation window, (1), (4), (5) of \(\mathtt{angular.md}\) give the absolute approximation error and the first-difference variation. \(\square\)

[PROVED] **Proposition 3 (one difference with the empirical main term).**
With the notation of Lemma 1, take \(0\le k\le g\), \(Q=2^k\), \(B_{j,c}=\sum_{n\equiv c\ (\mathfrak p^k)}r_n\). For \(\chi\in(R/\mathfrak p^k)^\wedge\) put
\[
 V_{j,\chi}=\sum_{h\ne0} w_h\left|\sum_n\chi(n)a_h(n)\right|^2,
 \qquad V_j=V_{j,1},\qquad D_j=\sum_{h\ne0}w_h\sum_n|a_h(n)|^2.
\]
Define the ordered off-diagonal sum
\[
 P_{j,k}=\sum_{\substack{p,p'\in A_j\\ Z_p\ne Z_{p'},\ Z_p\equiv Z_{p'}\ (\mathfrak p^k)}}
 F_m(8(\phi_p-\phi_{p'})),\qquad
 M_{j,k}=\frac{\sum_c B_{j,c}^2-\sum_n r_n^2}{m}.
\]
Then uniformly over the entire mesh,
\[
 \begin{aligned}
 V_j+\sum_{\chi\ne1}V_{j,\chi}
   &=Q\big(D_j+P_{j,k}-M_{j,k}\big),\\
 (1-R_*/m)B_j&\le D_j\le R_*B_j .
 \end{aligned}                                                     \tag{5}
\]
If the zero shift is estimated separately and all further allowances in the first application of (2) are nonnegative, its term \(QD_j\) can satisfy the bound \(N^{2e+o(1)}\) uniformly only if \(Q\le N^{3e-1+o(1)}\).

*Proof.* Additive orthogonality imposes \(Z_p\equiv Z_{p'}\pmod{\mathfrak p^k}\) with multiplier \(Q\). Separate equal latitudes, sum the remaining frequencies by \(F_m\), and subtract the omitted zero frequency for each unequal pair. Equation (3) gives the lower bound on \(D_j\); the upper bound follows from \(\sum_h w_h=1\) and \(\sum_n r_n^2\le R_*B_j\). Use the band with \(B_j\gg N^{1-e}\) in Lemma 1. \(\square\)

[PROVED] **Corollary 4 (admissible depth).**
Let \(k=\lfloor(3e-1)t\rfloor\). Then
\[
 \begin{aligned}
 \max_j(P_{j,k}-M_{j,k})\le N^{1-e+o(1)}
 &\iff \max_j\sum_{\chi\in(R/\mathfrak p^k)^\wedge} V_{j,\chi}\le N^{2e+o(1)}
 \\
 &\Longrightarrow\ \sup_{x\in S^2}\#(D_t\cap B(x,J^{-1}))\le N^{e+o(1)}
 \\
 &\Longrightarrow\ (0,1/e)\subseteq\{\text{two-round exchange rates}\}.
 \end{aligned}                                                      \tag{6}
\]
For any band with \(B_j\gg L\), its off-diagonal main term satisfies
\[
 M_{j,k}=N^{3-6e+o(1)},\qquad
 N^{1-e}/M_{j,k}=N^{-(2-5e)+o(1)} .
\]

*Proof.* In (5), \(D_j\le L N^{o(1)}\), \(Q\asymp N^{3e-1}\). The twist sum includes \(V_j\) and all its terms are nonnegative. The Fejér cap majorant C2 of round 24 A gives the uniform upper bound \(O(\max_j[B_j/m+\sqrt{V_j}])\); \(B_j/m\le N^{1-2e+o(1)}\) and \(1-2e\le e\). For \(\alpha<1/e\) and costs \(t\le \alpha\log_2(1/\varepsilon)+O(1)\), the required angular radius is \(O(2^{-et})\). The at most eight word lifts per state and the convergent Gibbs sum \(\sum_t 2^{-(1/\alpha-e)t+o(t)}\) give the last implication (round 24 A, C3). For the main term, the norm spacing within one residue class is at least \(Q/(2s)\) in the physical embedding. Thus
\[
 B_j^2/Q\le\sum_c B_{j,c}^2\le B_j R_*(1+2L/Q),
 \qquad \sum_n r_n^2\le R_*B_j=o(B_j^2/Q)
\]
on the indicated band. Substitute into \(M_{j,k}\). \(\square\)

[PROVED] **Corollary 5 (scalar controls).**
For \(8\mid t\), the artificial pole measures of \(\widetilde A=2I\) and \(\rho_t\), in state-count normalization, give respectively
\[
 V_0^*=16(1-1/m)b_t^2,qquad
 b_t=\sqrt N\quad\text{or}\quad b_t=1+3c\sqrt N/(t+3),\qquad 0<c<1 .
\]
Thus both violate \(V_0\le N^{2e+o(1)}\) throughout the range of Lemma 1. Indeed their measures are \(6(2N-1-b_t)\sigma+b_t\sum_{i=1}^3(\delta_{e_i}+\delta_{-e_i})\), by round 24 A, C7. Only the four equatorial atoms contribute at nonzero angular frequencies \(8h\) in \(A_0\), giving \(S_{8h}^*(0)=4b_t\). The true orbit uses the atomic norm fibres of Lemma 1.

[PROVED] **Proposition 5a (perturbations preserving every dyadic class mass).**
For every fixed \(0<\gamma<1/26\), at \(e=5/13\), \(k=\lfloor 2t/13\rfloor\), for all sufficiently large \(t\) there are a band \(j\) and positive latitude weights \(c_n\) such that
\[
 \max_n |c_n-1|\le N^{-\gamma},\qquad
 \sum_{n\equiv b\ (\mathfrak p^k)}c_n r_n=B_{j,b}\quad(b\in R/\mathfrak p^k),
 \qquad P^{(c)}_{j,k}-M_{j,k}\ge N^{9/13-2\gamma-o(1)} .
\]
Here \(P^{(c)}_{j,k}\) assigns weight \(c_{[Z_p]}c_{[Z_{p'}]}\) to each ordered pair in \(P_{j,k}\), and \(M_{j,k}\) is the original unweighted main term.

*Proof.* By F.2 in \(\mathtt{angular.md}\) and its Fejér argument choose \(j\), \(1\le h_0\le\lfloor M/16\rfloor\) such that \(A=\sum_n|a_{h_0}(n)|\gg L/R_*\). These coefficients are real by conjugation on every norm fibre. Write \(\epsilon=N^{-\gamma}\). In each nonempty class \(b\), put \(A_b=\sum_{n\in b}|a_{h_0}(n)|\), \(S_b=\sum_{n\in b}a_{h_0}(n)\), \(d_n=\operatorname{sgn}(a_{h_0}(n))\), \(d_b^*=B_{j,b}^{-1}\sum_{n\in b}r_nd_n\). If \(|S_b|\ge A_b/2\), take \(c_n=1\). Otherwise \(A_b-d_b^* S_b\ge A_b/2\), so for one of the signs in \(c_n=1\pm(\epsilon/2)(d_n-d_b^*)\),
\[
 \left|\sum_{n\in b}c_na_{h_0}(n)\right|\ge\epsilon A_b/4 .
\]
Empty classes use \(c_n=1\). Every mass constraint holds. Let \(V^{(c)}_{j,\chi},D^{(c)}_j,M^{(c)}_{j,k}\) be given by (5) with \(a_h(n),r_n\) replaced by \(c_na_h(n),c_nr_n\). Orthogonality at \(h_0\) and \(w_{h_0}\gg1/m\) give
\[
 \sum_\chi V^{(c)}_{j,\chi}
 \gg Q\epsilon^2m^{-1}\sum_b A_b^2
 \ge \epsilon^2 A^2/m\gg N^{11/13-2\gamma-o(1)} .
\]
Now \(D_j^{(c)}\le4R_*B_j\) and \(|M^{(c)}_{j,k}-M_{j,k}|\le3\epsilon R_*B_j/m\), since all class masses are fixed. Divide (5) by \(Q\asymp N^{2/13}\) and subtract these errors, using \(9/13-2\gamma>8/13\). \(\square\)

[PROVED] **Corollary 6.** At \(e=5/13\), \(k=\lfloor2t/13\rfloor\),
\[
 \begin{gathered}
 \max_j QD_j=N^{10/13+o(1)},\quad
 \max_j\sum_{h\ne0}w_h\inf_{U_1,U_2}Y_{j,h}\ge N^{12/13-o(1)},\\
 \max_j(P_{j,k}-M_{j,k})\le N^{8/13+o(1)}
 \ \Longrightarrow\ \sup_{x\in S^2}\#(D_t\cap B(x,N^{-5/13}))\le N^{5/13+o(1)}
 \ \Longrightarrow\ (0,13/5)\subseteq\{\text{two-round exchange rates}\}.
 \end{gathered}
\]
The inequalities follow from (1), (5), (6). For the weight of round 24 A, G3, \(f(h/H)\ne0\) implies \(|h|\le7H/4\), \(H=\lfloor M/16\rfloor\), hence \(w_h\ge1/(8m)\). Thus \(\mathcal A_j\ll V_j\), and the same premise implies G5. At \(\gamma=1/52\), Proposition 5a gives weighted excess \(\ge N^{17/26-o(1)}\) with all \(B_{j,c}\) fixed, whereas the premise requires \(N^{16/26+o(1)}\). On the primitive tree chart of D4a in \(\mathtt{coordinates.md}\), even independent integral analytic characters of conductor norm \(\le 2^{A(t-1)}\) on subballs with \(\ge2^{\delta(t-1)}\) leaves have mean absolute approximation error \(\gg_{A,\delta}1\) for the unwindowed frequency eight. At each band, F.5 of \(\mathtt{angular.md}\) bounds the exceptional fraction of depth-\(\lceil49t/104\rceil\) twists by \(N^{-1/104+o(1)}\). On the cap of radius \(N^{-5/13}\), Q2–Q4 of \(\mathtt{completion.md}\) give an exact quadratic congruence of depth \(m_{\rm patch}=1+\lfloor\log_2(N^2\sin^2(N^{-5/13}))\rfloor=(16/13)t+O(1)\) for large \(t\). At each level \(5\le l\le m_{\rm patch}\) its normalized primitive multiplier has \(\asymp2^{2l}\) frequencies of size \(\asymp2^{-l/2}\), and its absolute sum is \(\asymp2^{3l/2}\).

[OPEN] **Signed first differences at depth \(\lfloor2t/13\rfloor\).** For \(N=2^t\), \(J=N^{5/13}\), \(m=1+\lfloor\lfloor J\rfloor/8\rfloor\), \(k=\lfloor2t/13\rfloor\), is
\[
 \limsup_{t\to\infty}\frac{1}{\log N}
 \log\!\left(1+\max_{0\le j\le j_*}
 \left[
 \sum_{\substack{p,p'\in A_j\\0\ne Z_p-Z_{p'}\in\mathfrak p^k}}
 F_m(8(\phi_p-\phi_{p'}))
 -\frac{\sum_{c\bmod\mathfrak p^k}B_{j,c}^2-\sum_n r_n^2}{m}
 \right]_+\right)\ \le\ \frac8{13}\ ?
\]
