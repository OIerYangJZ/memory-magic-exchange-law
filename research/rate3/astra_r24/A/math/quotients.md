[PROVED] **Q1.** Use C1–C2 of \(\mathtt{calibration.md}\). Write \(z=e_3,\ u=t+1,\ \Gamma=\langle C,T\rangle,\ T=R_z(\pi/4)\), and \(\ell(g)=d_{\mathcal T}(v,gv)\) for the Clifford vertex \(v\) of the trivalent tree at \(P=(\sqrt2)\). Set
\[
 G_b=\{g\in\Gamma:\ell(g)\le b,\ \ell(g)\equiv b\bmod2\},\qquad
 d_u(p,q)=\min_{\substack{g,h\in G_u\\gz=p,\ hz=q}}\ell(g^{-1}h)\quad(p,q\in D_u).
\]
For \(p,p'\in A_j\), choose \(i=i(p,p')\in\{0,\ldots,7\}\) minimizing the circular distance
\(\Delta=|\phi_p-\phi_{p'}-i\pi/4|_{2\pi}\), breaking ties by the least index. Put \(q=T^i p'\). Then
\[
 q\in D_u,\qquad d(p,q)\ll J^{-1}+\Delta,\qquad
 F_m(8(\phi_p-\phi_{p'}))\ll(1+J\Delta)^{-2}.
\]
Indeed \(\ell(T^i)\le1\), the latitude difference is at most \(1/M\), and \(1-p_3^2,1-q_3^2\gg1\). The last inequality follows from \(0\le8\Delta\le\pi\) and the geometric sum. D1.1a of \(\mathtt{latitude.md}\) gives exactly four lifts in \(G_u\) for each point of \(D_u\). For \(\ell(k)=2s\le2u\), choose \(av\) at the midpoint of \([v,kv]\). Then
\[
 \{g\in G_u:gk\in G_u\}=\{w^{-1}a^{-1}:w\in G_{u-s}\}.
\]
Indeed the two conditions on \(g^{-1}v\) are distances \(\le u\) to \(v,kv\), of parity \(u\). The maximum of the two distances is \(s+d_{\mathcal T}(g^{-1}v,av)\). Odd relative lengths give an empty set. This midpoint formula and \(6Q_u(A)\Pi_C\delta_z=\sum_{p\in D_u}\delta_p\) are the \(P^u\) Hecke word identities used below.

[PROVED] **Q2.** Uniformly in \(b\le u,\ y\in S^2,\ j\le j_*\),
\[
 \#\{w\in G_b:(w y)_3\in W_j\}
 \ll 2^b/J+(b+1)2^{b/2}J^{1/2}.
\]
Take \(f(p)=\chi(J(p_3-j/M))\) with \(0\le\chi\in C_c^\infty(\mathbb R)\), \(\chi\ge1\) on \([0,2]\). Then \(\int f\,d\sigma\ll J^{-1}\),
\(\|f\|_2+J^{-2}\|\Delta_{S^2}f\|_2\ll J^{-1/2}\) by the zonal Laplacian. For the degree-\(l\) projection \(f_l\),
\[
 \sum_{l\ge1}\sqrt{2l+1}\|f_l\|_2
 \le\left(\sum_{l\ge1}\frac{2l+1}{1+[l(l+1)/J^2]^2}\right)^{1/2}
       \big(\|f\|_2^2+J^{-4}\|\Delta_{S^2}f\|_2^2\big)^{1/2}
 \ll J^{1/2}.
\]
Apply \(24Q_b(A)\Pi_C\) degree by degree at \(y\), using \(\|\operatorname{ev}_y|_{\mathcal H_l}\|=\sqrt{2l+1}\) and \(\|Q_b(A)|_{\mathcal H_l^C}\|\le(b+1)2^{b/2}\) for \(l\ge1\).

[PROVED] **Q3.** For \(s\le u,\ S=2^s,\ 0<r\le\pi\),
\[
 \#\{k:\ell(k)=2s,\ 0<d(z,kz)\le r\}\ll N^{o(1)}S^2r^2 .
\]
Indeed \(kz=(X,Y,Z)/S\) with \(X,Y,Z\in\mathbb Z[\sqrt2]\) and \(|Z^\bullet|\le S\). At distinct latitudes \(Z\) the physical values differ by \(\ge (2S)^{-1}\), including the comparison with \(Z=S\). The allowed \(Z\ne S\) lie in \([S-Sr^2/2,S)\). Hence there are \(O(S^2r^2)\) such \(Z\). Each fibre has \(N^{o(1)}\) points by the relative norm equation at depth \(2s\) (the south pole has one), and at most eight words per point by \(\operatorname{Stab}_\Gamma(z)=\langle T\rangle\).

[PROVED] **Q4.** For \(1\le S_0\le 2^u\), uniformly in \(j\le j_*\),
\[
 \sum_{\substack{p,p'\in A_j\\ 2^{d_u(p,T^{i(p,p')}p')/2}\le S_0}}
 F_m(8(\phi_p-\phi_{p'}))
 \ll N^{o(1)}
 \left[B_j+\frac{N S_0}{J^3}
                    +\frac{\sqrt N\,S_0^{3/2}}{J^{3/2}}\right].
\]
The terms \(p=T^i p'\) contribute \(\le8 B_j\). Fix \(i\) in the other terms and use a minimizing pair of lifts from Q1, with \(h=gk,\ \ell(k)=2s,\ S=2^s\). If \(J\Delta\le 2^a\) for \(a\ge0\), then \(0<d(z,kz)\ll 2^a/J\). Q3 bounds the number of quotients by \(N^{o(1)}S^2(2^a/J)^2\), also for \(2^a/J\gg1\). For each \(k\), Q1–Q2 at \(b=u-s,\ y=a_k^{-1}z\) for a midpoint representative \(a_k\) bound the number of lifts with \((gz)_3\in W_j\) by
\[
 O\!\left(N/(SJ)+(t+2)\sqrt{N/S}\,J^{1/2}\right).
\]
Every counted lift pair determines \(p,p'\) for fixed \(i\). Sum over \(J\Delta\le1\) and the dyadic annuli \(2^{a-1}<J\Delta\le2^a\), weighting the latter by \(O(2^{-2a})\). There are \(O(\log(2J))\) annuli. Sum the two resulting geometric series over \(S\le S_0\).

[PROVED] **Q5.** With \(J=N^{5/13},\ S_0=N^{29/52}\), let \(U_j\) be the sum in Q4. Then
\[
 0\le \max_j U_j\le N^{79/104+o(1)},\qquad
 \frac{79}{104}=\frac{10}{13}-\frac1{104}.
\]
Indeed \(B_j\le N^{8/13+o(1)}\), \(NS_0/J^3=N^{21/52}\), and \(\sqrt N\, S_0^{3/2}/J^{3/2}=N^{79/104}\). For the two scalar controls of C7, the identity in Q1 already fails on the exact equatorial fibre, whose point count is \(N^{o(1)}\) for \(D_u\) and whose mass in \(6\mu^*\) grows as \(\gg 2^{u/2}/(u+3)\) along \(8\mid u\). The quotient decomposition in Q4 uses the actual pairs in \(G_u^2\).

[PROVED] **Q6.** Put \(R=\mathbb Z[\sqrt2]\), \(h(a)=|a|\,|a^\bullet|\) for \(0\ne a\in R^3\), and
\[
 g_e(x)=\inf_{0\ne a\in R^3} h(a)(e+|\sin\angle(a,x)|),\qquad 0<e\le1/2 .
\]
Then
\[
 \#(D_t\cap B(x,e))\ll N^{o(1)}(1+Ne\,g_e(x)),\qquad
 \sup_{x\in S^2}g_e(x)\asymp e^{1/3}.
\]
Indeed \(w=(\sqrt2)^t a\cdot p\in R\) has \(|w^\bullet|\le\sqrt N\,|a^\bullet|\). In \(B(x,e)\) its first coordinate lies in an interval of length \(O(\sqrt N\,|a|e(e+|\sin\angle(a,x)|))\), by writing \(p=x\cos d+v\sin d,\ v\perp x,\ |v|=1\). Integral norm separation bounds the number of such levels by \(O(1+Ne\,h(a)(e+|\sin\angle(a,x)|))\). The exact fibre theorem of \(\mathtt{astra\_longpair.md}\) gives \(N^{o(1)}\) states on each level.

For \(D\ge1\), Minkowski's theorem for the rank-six lattice \((a,a^\bullet)\) gives a nonzero \(a\) with
\[
 |a\cdot x|\le C D,\qquad |a-(a\cdot x)x|\le C D^{-1/2},\qquad |a^\bullet|\le C,
\]
since this symmetric convex body's volume is independent of \(D,x\) and exceeds \(2^6\) times the covolume for \(C\) large enough. Hence \(g_e(x)\ll De+D^{-1/2}\). Take \(D=e^{-2/3}\).

Conversely \(h(a)\ge1\) by the norm of a nonzero coordinate. The directions with \(D\le h(a)<2D\) number \(O(D^3)\). Multiplication by a power of \(1+\sqrt2\) balances both embeddings to \(O(\sqrt D)\), and a fixed rank-six lattice has \(O(D^3)\) points in that ball. If \(g_e(x)<V<1\), some such direction has \(D\le V/e\) and \(|\sin\angle(a,x)|\le V/D\). Thus
\[
 \sigma\{x:g_e(x)<V\}\ll
 \sum_{\substack{D=2^b,\ b\ge0\\D\le V/e}}D^3(V/D)^2\ll V^3/e .
\]
Use \(V=c e^{1/3}\) with sufficiently small \(c\). At \(e=N^{-5/13}\) the worst single-linear-form majorant \(1+Ne\sup_x g_e(x)\) is \(\asymp N^{19/39}\), whereas the cap exponent in C4 is \(5/13=15/39\).
