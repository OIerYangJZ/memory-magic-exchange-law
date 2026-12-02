[PROVED] **V1.** Use the signed kernel \(H_J\) of K1, with \(2\le J\le\sqrt N\) arbitrary. Let \(v=p-p'\ne0\), \(d=|v|,\ d'=|v^\bullet|\), \(u=x\cdot p\), \(\eta=|x\cdot v|\), and \(R_p=\max(J^{-1},\sqrt{1-u^2})\). Write
\[
 \mathfrak c_v=((sv)_1,(sv)_2,(sv)_3)=\mathfrak p^k\mathfrak b,\qquad
 \mathfrak p=(\sqrt2),\qquad (\mathfrak p,\mathfrak b)=1,\qquad
 B=\mathrm N\mathfrak b,\qquad
 L_x(p,p')=\frac{\eta\,d^2(d')^3}{R_p\,2^{3k} B^2}.
\]
Set \(L_x(p,p)=0\). For every \(h>0\),
\[
 \sup_{x\in S^2}\frac1{36}\sum_{p,p'\in D_t\,:\, L_x(p,p')\le h}
 H_J(x\cdot p,x\cdot p')
 \ll N^{o(1)}\big(NJ+N^3Jh\big).                                      \tag{V1}
\]

*Proof.* The support of \(H_J(u,u')\) satisfies \(|\arccos u-\arccos u'|\le16/J\), hence \(R_{p'}\asymp R_p\) by the Lipschitz bound for sine. The bound \(|u-u'|\le16/J\) and the two perpendicular components of \(p,p'\) give \(d\ll R_p\). By K1, M3 and Cauchy–Schwarz on the Poisson coefficients,
\[
 H_J(u,u')\ll J/R_p,\qquad \sum_p J/R_p\ll (1+t)NJ
 \quad (J\le\sqrt N).
\]
This bounds \(v=0\). Partition the remaining pairs by \(k\) and dyadic intervals \([r,2r),[l,2l),[l',2l'),[b,2b)\) for \(R_p,d,d',B\), respectively. A nonzero coordinate \(v_i\) satisfies \(|v_i v_i^\bullet|\ge N^{-1}\), while \(d,d'\le2\). Also \(2^k B\le |\mathrm N_{K/\mathbb Q}(sv_i)|\le 4N\). Thus there are \(O((1+t)^5)\) cells.

Rounding the two rational coefficients leaves \(|u_0|,|u_1|\le1/2\) and \(|u_0^2-2u_1^2|\le1/2\), so \(R\) is norm-Euclidean. Fix one generator \(c_{\mathfrak b}\) of each \(\mathfrak b\) with both absolute values \(\asymp\sqrt B\), using the unit \(1+\sqrt2\). The embedding lattice of \(R\) in the box with both absolute values \(\ll\sqrt b\) has \(O(b)\) elements for \(b\ge1\). Hence there are \(O(b)\) such generators in this cell.

Put \(A=2^{k/2}\sqrt b\) and \(z=v/((\sqrt2)^kc_{\mathfrak b})\). For every admissible pair, \(z\in s^{-1}R^3\), and all such \(z\) lie in the same body in the two embeddings,
\[
 |z|\le C l/A,\qquad |z^\bullet|\le C l'/A,\qquad
 |x\cdot z|\le C e/A,\qquad
 e=\frac{h r\,2^{3k} b^2}{l^2(l')^3}
\]
with an absolute \(C\). If the lattice points of this body span a proper \(K\)-subspace then *all* original \(v\) in the cell lie in that subspace, since each restoring multiplier belongs to \(K\). M2c bounds the row multiplicity by \(N^{o(1)}\) simultaneously over all generators. The contribution is \(\ll N^{o(1)}\sum_p J/R_p\).

In full \(K\)-rank the fundamental-parallelepiped argument of M1 applies to this body, which is invariant under sign changes of either entire real factor. Its volume is \(\ll l^2 e(l')^3/A^6\). Restoring the \(O(b)\) generators and applying M2b to each nonzero \(v\) bounds the number of ordered pairs by
\[
 N^{3+o(1)} b\,l^2e(l')^3/A^6 = N^{3+o(1)}hr.
\]
Multiplication by \(O(J/r)\) and summation over the cells prove V1. \(\square\)

[PROVED] **V2.** For \(J=N^{4/11}\), let \(w_0=N^{-21/11}\). The union of \(L_x(p,p')\le w_0\) and \(\big||x\cdot p|-|x\cdot p'|\big|\le w_0\) contributes \(\ll N^{16/11+o(1)}\) to the positive kernel sum of K2. This follows from V1 and M3, since \(w_0=N^{-2}J^{1/4}\le J^{-2}\). On the support of \(H_J\) one also has
\[
 L_x(p,p')\ll J^{-1}2^{-3k}B^{-2}
 \quad(p\ne p')
\]
by \(d\ll R_p\le1,\ d'\le2\). Thus all supported pairs with \(2^{3k}B^2\ge C N^{17/11}\) may be deleted at this cost for a suitable fixed \(C\), for the entire range \(0\le\eta\le16/J\).

[PROVED] **V3.** For \(p\ne p'\), use \(\eta,d,d'\) of V1 and define
\[
 \Phi_x(p,p')=d'\inf_{a\in R^3\setminus\{0\}}
 |a^\bullet|\big(|a\cdot x|\eta+|a-(a\cdot x)x|d\big),\qquad
 \Phi_x(p,p)=0.
\]
For \(z>0,\ 2\le J\le\sqrt N\), uniformly in \(x\),
\[
 \frac1{36}\sum_{\Phi_x(p,p')\le z}H_J(x\cdot p,x\cdot p')
 \ll N^{o(1)} NJ(1+Nz).
                                                                    \tag{V3}
\]
Indeed fix dyadic ranges \(l\le d<2l,\ l'\le d'<2l'\). Among the retained supported pairs in a nonempty range choose one with maximal gap \(\eta_*\). Its infimum gives a single \(a\in R^3\setminus\{0\}\) with
\[
 l' |a^\bullet| (|a\cdot x|\eta_*+|a-(a\cdot x)x|l)\le 2z.
\]
For every retained pair in that range the level \(y=s\,a\cdot v\in R\) satisfies
\[
 |y|\le s(|a\cdot x|\eta_*+2|a-(a\cdot x)x|l),\qquad
 |y^\bullet|\le 2s l'|a^\bullet|.
\]
Different levels are separated by at least \((4s l'|a^\bullet|)^{-1}\), hence their number is \(O(1+Nz)\). For fixed \(p\) and level \(y\), the equation \(a\cdot p'=a\cdot p-y/s\) costs \(N^{o(1)}\) by M2. Apply the row weight \(O(J/R_p)\) from V1, sum over rows, then sum over \(O((1+t)^2)\) dyadic ranges. The diagonal has the same row bound.

In particular \(z_0=N^{-1}J^{1/4}=N^{-10/11}\) at \(J=N^{4/11}\) costs \(N^{16/11+o(1)}\). For \(x=\pm a/|a|\) one has \(\Phi_x(p,p')\le d'H(a)\eta\); hence on each fixed projective \(K\)-axis the whole signed strip \(\eta\le N^{-10/11}/(2H(a))\) has positive mass \(\ll N^{16/11+o(1)}\). The estimate for general \(x\) uses the infimum separately in each chord range. \(\square\)
