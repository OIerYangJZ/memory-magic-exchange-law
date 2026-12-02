[PROVED] Let \(N=2^t,\ e=N^{-2/5},\ m=\lceil N^{1/3}\rceil\). Use the signed lifts \(\mathscr S_x\), the phase \(s\), and the intervals \(I_i\) of D0.3–D0.4 (25D). Subdivide every \(I_i\) into equal intervals \(F\) of length \(\asymp e\), with \(\lceil |I_i|/e\rceil\) subdivisions. Put \(a_F=\#\{q\in\mathscr S_x:s(q)\in F\}\) and \(n_i=\sum_{F\subset I_i}a_F\). Then
\[
 \sup_{x\in S^2}\sum_F a_F^4\le N^{2/5+o(1)},\qquad
 \sup_x\sum_i n_i^2\le N^{7/15+o(1)}.                                      \tag{1}
\]

*Proof.* Put \(R=\sqrt{\sigma_1(n_t)}\asymp N^{1/4}\), \(a=8/5\), \(v=(\log R)^{-1/2}\), \(K=\mathbb Q(\sqrt2)\). By D0.3 all numerators have the same norm \(n_t\), with second radius \(\asymp R\). For \(x=g_0k\bar g_0\), \(|g_0|=1\), the core plane is \(\Pi=g_0\operatorname{span}_{\mathbb R}(1,k)\), and \(|P_{\Pi^\perp}q|=|\pi(q)-x|/2\le e/2\). Partition each \(F\) into equal intervals of width \(\asymp R^{-a-v}\) and the normalized transverse coordinates \(P_{\Pi^\perp}q\) into half-open squares of side \(R^{-a-2v}\). For the resulting boxes \(B\) put \(b_B=\#(B\cap\mathscr S_x)\). Then
\[
 \#B\ll R^{a+5v},\qquad
 \#\{B:s(B)\subset F\}\ll R^{5v},\qquad
 \sum_F a_F^4\ll R^{15v}\sum_B b_B^4.
\]
The five-point determinant of Appendix E, Lemma E1, has norm
\(\ll R^{8-2(a+2v)-3(a+v)}=R^{-7v}\), since \(a+(a+2v)=2(a+v)\). Hence every occupied box has affine span of dimension \(\le3\). Dimension \(\le2\) gives \(b_B\le R^{o(1)}\) by the fixed-norm circle lemma E5.

For dimension three let \(Y\) be the section of radius \(R^{1-g}\), \(n\) the primitive normal in \(\mathcal O^*\), \(h(n)=|n|\,|n^\bullet|=R^y\), and \(b_B=R^\tau\). Then \(y\ge0\), \(R^y\ll R^6\) by the three-fold wedge of integral differences. Twice the integral normal lies in \(\mathcal O^*\) and is an integral multiple of its primitive generator. If \(g\ge2\), each numerator coordinate is restricted to intervals of lengths \(O(R^{-1}),O(R)\) in the two embeddings, hence has \(O(1)\) possible values by (H3) of Appendix E. Thus \(g\in[0,2]\) suffices. Group \((g,y,\tau)\) in intervals of width \(v\). All exponent inequalities below allow \(O(v)+o(1)\) and the number of layers is \(R^{o(1)}\). Pass to a subsequence of maximal layers on which \((g,y,\tau)\) converges, using the same letters for the limits. For \(\tau=0\) the contribution is \(R^{a+o(1)}\). Assume \(\tau>0\).

Write \([d]_+=\max(0,d)\). The fibration and volume bounds F2–F3 of Appendix E give \(\tau\le u+o(1)\), with
\[
 u=\begin{cases}
    [(g-2/5-y)/3]_+,&0\le g\le a,\\
    [2-g-y/3]_+,&a\le g\le2.
    \end{cases}                                                        \tag{2}
\]
Indeed for \(g\le a\) a box has diameter \(O(R^{1-a})\). Its tetrahedra in \(Y\) have volume
\(\ll (R^{1-a})^4/R^{1-g}\) by the sphere sagitta bound F3(a) (at comparable radii use the diameter bound). For \(g\ge a\) the volume is \(O(R^{3(1-g)})\). The convex hull satisfies the same volume bound \(V\) up to constants. F2 gives \(b_B\ll R^{o(1)}(1+R(V/R^y)^{1/3})\).

For a fixed primitive normal, let \(R^{W+o(1)}\) bound the number of occupied boxes of the layer with that normal. We may take
\[
 W=a-g\quad (g\le a,\ u>0),\qquad W=0\quad(g\ge a,\ u>0).              \tag{3}
\]
For \(g\le a,\ u>0\) put \(k_0=(a-g)/2\), so \(g>2/5\). In F4, \(\Delta=R|P_\Pi(n/|n|)|-c\) with section equation \(\langle n/|n|,z\rangle=c\ge0\). The offset uncertainty at tangency is \(\ll R^{-3/5-g}\), and all crossing offsets \(\Delta\) satisfy \(\Delta\ll R^{1-2g}\). For \(\Delta\asymp R^D\) set \(w=(1-2g-D)/2\), so \(0\le w\le k_0\) up to \(o(1)\). At tangency set \(w=k_0\). F4(i),(iii) give respectively \(O(R^{w+o(1)})\) boxes met by each section and \(O(R^{[y+2-2g-2w]_++o(1)})\) offsets per normal. Indeed the intersected phase length is \(\ll R^{-a+w}\) and the entire transverse disc meets \(O(R^{4v})\) squares. Thus
\[
 W\le\max_{0\le w\le k_0}\{w+[y+2-2g-2w]_+\}
 =\max(k_0,y+2-2g)\le 2k_0
\]
by \(y\le g-2/5+o(1)\). If \(g\ge a\), the section diameter is \(O(R^{1-a})\), and F4 gives \(|\Delta|\ll R^{1-2a}\) and \(O(R^{[y+2-2a]_++o(1)})\) offsets. By (2), \(u>0\) implies \(y\le6-3g\le6/5=2a-2\).

Put \(\gamma=\min(g,a)\). Balanced representatives of the normals in the layer lie in the F5 body
\[
 \mathcal K=\{(z,z'):\ |P_\Pi z|\le C\sqrt h,\quad
 |P_{\Pi^\perp}z|\le C\sqrt h\,R^{-\gamma+O(v)},\quad
 |z'|\le C\sqrt h\},\qquad h=R^{y+O(v)} .
\]
Right multiplication by \(k\) preserves \(\Pi,\Pi^\perp,\mathcal O^*,\mathcal K\), hence \(d=\dim_K\operatorname{span}_K(\mathcal K\cap\mathcal O^*)\in\{0,2,4\}\) (D0.2). For \(d=4\) the exponent of the normal count is at most \([4y-2\gamma]_+\). For \(d=2\) let \(V_0\) be this plane and \(R^X\) its saturated Plücker height. The exponent is at most \([2y-X]_+\). Indeed for the rank-\(2d\) real lattice in its span one can choose \(2d\) independent vectors in \(C'\mathcal K\) using \(d\) independent vectors and their \(\sqrt2\)-multiples. The fundamental parallelepiped of the generated sublattice lies in \(C''\mathcal K\). Counting its translates per coset and multiplying by the index bounds the count by the body's sectional volume divided by the full covolume, up to a constant. In rank four these quantities are \(O(h^4 R^{-2\gamma+O(v)})\) and \(\asymp1\). In rank two they are \(O(h^2)\) and \(\asymp R^X\) by the saturated wedge formula in F5.

In rank two, the projection bound G3(b) of Appendix E applied to \(n\in V_0\) gives
\[
 \tau\le [2-\max(a,g)+X-y]_++o(1),
\]
since the patch diameter is \(O(R^{1-\max(a,g)})\). Equivalently, projection onto \(V_0\) restricts the images to one affine \(K\)-line of lattice generator height \(\asymp R^{y-X}\). Each fibre is a circle (E5). Thus, since \(\tau>0\),
\[
 2y-X\le
 \begin{cases}
   g-3u-\tau,&g\le a,\\
   8-4g-3u-\tau\le a-3u-\tau,&g\ge a .
 \end{cases}
\]
For \(g\le a\), \(W+4u\le a-g+4(g-2/5)/3\le a\). For \(g\ge a\), \(W+4u\le4(2-g)\le a\). The exponents of the layer sums of \(b_B^4\) thus satisfy
\[
\begin{array}{c|c|c}
 &d=2&d=4\\ \hline
 g\le a&
 [2y-X]_++W+4\tau\le\max(a,g+W-3u+3\tau)\le a&
 [4y-2g]_++W+4\tau\le\max(a,g-8u)\le a\\
 g\ge a&
 [2y-X]_++4\tau\le\max(a,a-3u+3\tau)\le a&
 [4y-2a]_++4\tau\le\max(a,a-8u)\le a .
\end{array}
\]
Rank zero is empty. Summation gives \(\sum_B b_B^4\le R^{a+o(1)}\). Each \(I_i\) contains \(O(N^{1/15})\) intervals \(F\). Since \(a_F^2\le a_F^4\),
\[
 \sum_i n_i^2\le O(N^{1/15})\sum_F a_F^2\le N^{1/15+2/5+o(1)}.\qquad\square
\]

[PROVED] For \(P_t,M_t,A_x\) of D0.4, \(0<\eta<1/15\), and
\(h_i=\sum_{F\subset I_i}a_F\mathbf1_{a_F\ge N^\eta}\),
\[
 \sup_x\left(P_t(x)-\frac{2M_tA_x-M_t^2}{m}\right)\le N^{7/15+o(1)},\qquad
 \sup_x\sum_i h_i\le N^{2/5-3\eta+o(1)},\qquad
 \sup_x\sum_i h_i^2\le N^{7/15-2\eta+o(1)}.
\]
*Proof.* \(P_t\le\sum_i n_i^2,\ M_t^2/m\ll N^{1/15}\), and for \(j=1,2\),
\(a_F^j\mathbf1_{a_F\ge N^\eta}\le N^{-(4-j)\eta}a_F^4\). Apply (1) and Cauchy–Schwarz in each \(I_i\). \(\square\)

[PROVED] Let \(8\mid t\), \(z=k\), and let \(\nu_t\) be any positive lift to \(S^3\) of either pole control in D0.4a. With \(b_t=\sqrt N\) or \(b_t=1+3c\sqrt N/(t+3)\), \(0<c<1\), write \(a_F^*=\nu_t\{q:|\pi(q)-z|\le e,\ s(q)\in F\}\). Then
\[
 \sum_F(a_F^*)^4\ge \frac{(\sum_F a_F^*)^4}{(\# F)^3}
 \gg b_t^4 N^{-6/5}\gg_c N^{4/5}(t+3)^{-4},
\]
by the pole atom in D0.4a and \(\#F\asymp N^{2/5}\).
