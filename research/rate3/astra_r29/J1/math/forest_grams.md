[PROVED] Use the doubled integral lifts \(z\), radii \(R_\pm\), Hopf plane \(\Pi_x\), and norm \(W\) of \(\texttt{rank_three.md}\). For \(3/8\le a\le2/5\), \(e=N^{-a}\), fixed \(C>0\), uniformly in real affine hyperplanes \(H\subset\mathbb R^4\) and \(x\in S^2\),
\[
 A_H=\#\{z:z^+\in H,\ |P_{\Pi_x^\perp}z^+|\le C R_+ e\}
 \le N^{1/2-18a/29+o(1)} .                                          \tag{1}
\]

*Proof.* Unless the lifts affinely span \(H\), E5 gives \(N^{o(1)}\). Otherwise write \(H\) as \(n\cdot z=k_H\), \(n\in O^4\) primitive, \(k_H\in O\). Put \(h=|n^+||n^-|=N^y\), \(\nu=n^+/|n^+|\), \(s=k_H^+/(|n^+|R_+)\), \(r=\sqrt{1-s^2}\), \(\alpha=|P_{\Pi_x}\nu|\), \(\beta=-\log_N\max(e,\alpha)\). Then \(0\le y\le3/2+O(1/\log N)\) by forming the wedge of three independent differences. For signed phases \(\theta\),
\[
 z^+/R_+=\sqrt{1-|v|^2}\,u(\theta)+v,\qquad
 v\perp\Pi_x,\quad |v|\le Ce,\qquad
 \nu\cdot u(\theta)=\alpha\cos(\theta-\theta_n)
\]
with any \(\theta_n\) if \(\alpha=0\).

For \(r\ge1/2\) the section lattice and determinant calculation of \(\texttt{rank_three.md}\) (1) applies with \(a\) as above. Indeed the difference module is still \(O^4\cap n^\perp\) and in coordinates translated by any section point \(z_0\) the equation remains \((z_0+\sum_i c_iY_i)^2_{\rm Eucl}=W\). The coefficients of its quadratic part give the same content bound \(g\mid2\). The radial axis inside \(H\) now points from the section centre to \(z_0^+\); every difference has component along it equal to minus its squared length divided by \(2R_+r\). Since \(1/r\le2\), the same three widths \(O(R_+B^2,R_+B,R_+e)\) hold on phase intervals of length \(B=N^{-b}\), \(a/2\le b\le a\). Thus the two-place evaluation determinant is \(\ll_D N^{(1-2b-a-y)L+(1/2-b)I}\) with \(I/L=3/(2D+1)\). For \(2b>1-a-y\) by a fixed margin it vanishes at sufficiently large fixed \(D\). Applying the integral form coordinates and the two curve bounds of that proof gives \(N^{[3/2-3b-a-y]_+/10+o(1)}\) points per such interval.

The section condition gives \(|\alpha\cos(\theta-\theta_n)-s|\ll e\). Its solutions lie in \(O(1)\) arcs of total length \(O((e/\max(\alpha,e))^{1/2})\): on each monotone half-period the variation of cosine on an interval of length \(l\) is at least \(1-\cos l\). Use \(b\downarrow b_*=\max(a/2,(1-a-y)/2)\), with a fixed positive margin before the limit. For \(p=\log_N\max(1,A_H)\) the preceding interval estimate gives
\[
 p\le b_*-(a-\beta)/2+[3/2-3b_*-a-y]_+/10+o(1).
\]
For \(y\le1-2a\) this is \(1/2-9(a+y)/20-(a-\beta)/2+o(1)\). For \(y\ge1-2a\) it is at most \((1+9a)/20+o(1)\).

The radius of the projection of the core onto \(\langle\nu,\nu\mathbf k\rangle\) is \(\alpha\) by the right complex structure. The norm of the projection of \(z^+/R_+\) differs from \(\alpha\) by \(O(e)\). Its first component \(s\) is fixed, so its second component squared is in an interval of length \(O(e(e+\alpha))\). Thus \((n\mathbf k)\cdot z\) takes values at the first place in two intervals of lengths \(O(|n^+|R_+\sqrt{e(e+\alpha)})\), at the second in an interval of length \(O(|n^-|R_-)\). The two forms \(n,n\mathbf k\) are independent. Integral norm spacing and E5 on their common level sets give \(p\le 1/2+y-(a+\beta)/2+o(1)\), since the displayed exponent is positive. When \(y\le1-2a\), using the first bound alone and averaging it with this last bound gives
\[
 p\le\min\{1/2-9(a+y)/20,\ 1/2-29a/40+11y/40\}+o(1).
\]
At their intersection \(y=11a/29\) the branches equal \(1/2-18a/29\). The large-\(y\) bound \((1+9a)/20\) is smaller throughout the stated \(a\)-interval.

For \(0<r<1/2\) choose the sign of \(\nu\) with \(s>0\). Then \(|z^+/R_+-\nu|^2=2(1-s)=2r^2/(1+s)\), so \(|P_{\Pi_x^\perp}\nu|=O(r+e)\) and \(\alpha\gg1\) uniformly, the latter also following from \(s>\sqrt3/2\) and \(|v|\le Ce\). Consequently \(|\alpha\cos(\theta-\theta_n)-s|\ll e(r+e)\). If \(r\ge e\), cover these phases by \(O(1+\sqrt{r/e})\) arcs of length \(e\). In such an arc every difference has length \(O(R_+e)\) and radial component \(O(R_+e^2/r)\). The convex hull in \(H\) has three-volume \(O(R_+^3e^4/r)\). F2 gives an arc mass
\[
 \ll N^{o(1)}(1+(N^{3/2}e^4/(rh))^{1/3})\ll N^{o(1)}(1+r^{-1/3}).
\]
Equivalently the integral form lattice in the proof of \(\texttt{rank_three.md}\) has scaled covolume \(O(N^{3/2}e^4/(rh))\). In affine rank three its shortest form gives at most one plus the cube root of this quantity up to constants in integral levels by two-place spacing, with E5 fibres. Summing arcs costs \(O(N^{o(1)}e^{-1/2})\) since \(r\ge e\). For \(r<e\) use all three widths \(O(R_+r)\) in the same lattice bound to get \(N^{o(1)}(1+N^{1/2}r)\le N^{1/2-a+o(1)}\); \(r=0\) costs one. Both exponents \(a/2,\ 1/2-a\) are smaller than \(1/2-18a/29\). \(\square\)

[PROVED] Put \(a_1=2/5,\ a_7=3/8\),
\[
 p_j=1/2-18a_j/29,\quad
 (p_1,p_7)=(73/290,31/116),\quad
 (q_1,q_7)=(679/2400,131/480),\quad B=251/96 .
\]
Take the seven slots of the I2 endpoint \(j=1\) or \(7\), with their doubled lifts \(z_1,\dots,z_7\) chosen once per state, and put \(z_0=0\). Take any forest with four edges on the vertex set \(\{0,\ldots,7\}\), allowing isolated vertices. Root its components, with root \(0\) in the component containing \(0\). Order its four directed edges \((s_l,i_l)\), from parent to child, so that \(s_l\) is a root or an earlier child. Put \(d_l=z_{i_l}-z_{s_l}\). Define
\[
 h_F=
 \begin{cases}
 0,&\dim_K\langle d_1,d_2,d_3\rangle<3,\\
 |\mathrm N_{K/\mathbb Q}(n\cdot d_4)|,
    &O^4\cap\langle d_1,d_2,d_3\rangle^\perp=On,\quad n\text{ primitive}.
 \end{cases}
\]
In the second case, if \(I\) is the ideal of coordinates of \(d_1\wedge d_2\wedge d_3\), then
\[
 h_F^2=
 \frac{\big|\mathrm N_{K/\mathbb Q}\det(d_k\cdot d_l)_{k,l\le4}\big|}
      {(\mathrm NI)^2}.
\]
For \(u\ge0\) fixed, the count \(E_j(u)\) of endpoint septuples with their parent cap, admitting such a rooted ordered forest with \(h_F\le N^u\), satisfies
\[
 E_j(u)\ll N^{B+o(1)}+N^{-(q_j-p_j-u)+o(1)}M_7(3/8).
                                                                        \tag{2}
\]
In particular \(u=1/240\) gives \(E_1(u)+E_7(u)\ll N^{251/96+o(1)}+N^{-7/4640+o(1)}M_7(3/8)\). Tuples supported on at most three parallel affine hyperplanes satisfy \(h_F=0\) for some such forest.

*Proof.* A basis of \(O^4\) fixes a volume form. In the independent case the Hodge dual of the triple wedge is \(g n\), \((g)=I\), and the Gram determinant equals \((g\,n\cdot d_4)^2\). The absolute norm is independent of the unit choice of \(n\). For \(j=7\) group the points by parent cap and let \(m\) be its mass. For \(j=1\) group by parent cap and nearest-centre critical cell inside that parent, with mass \(m\). Then \(\sum m^7\le M_7(3/8)\), and \(\sum m^2\ll N^{2-2a_j+o(1)}\) by the distinct-pair estimate in the proof of \(\texttt{mixed_minors.md}\) (5) and the diagonal bound \(O(N)\). Each state belongs to boundedly many parents and one critical cell. The groups with \(m\le N^{q_j}\) contribute at most \(N^{2-2a_j+5q_j+o(1)}=N^{B+o(1)}\).

For a fixed heavier group and forest expose the nonzero roots first, then the children in the chosen edge order. Each unrestricted nonzero slot has \(m\) choices. If independence first fails at \(l\le3\), its child lies in the translate by \(z_{s_l}\) of the span of at most two previous differences. E5 bounds the choices by \(N^{o(1)}\). Otherwise form \(n\) after the first three edges, and balance it by a unit. The wedge of these differences has both-place coordinate bounds \(O(R_\pm^3)\), so \(h(n)\ll N^{3/2}\) and the balanced normal has polynomial height. For \(\lambda=n\cdot d_4\), both embedding magnitudes are polynomially bounded. For \(0<|\mathrm N\lambda|\le N^u\), the principal ideal \((\lambda)\) divides one of \((b),1\le b\le N^u\), giving \(N^{u+o(1)}\) possible ideals by E5's divisor bound. For one ideal there are \(O(\log N)\) generators in the required ranges, by the norm lower bound and two-place unit spacing. Include \(\lambda=0\). Each fixes the affine section \(n\cdot z_{i_4}=n\cdot z_{s_4}+\lambda\); its mass in the group is at most \(N^{p_j+o(1)}\) by (1), since the group lies in an \(O(N^{-a_j})\) Hopf cap. Thus the heavy-group cost is \(\ll m^6 N^{p_j+u+o(1)}\). Sum over the groups and the boundedly many forests, root choices and edge orders. Here \(q_1-p_1=2171/69600\), \(q_7-p_7=79/13920\). For at most three parallel hyperplanes partition the seven slots among them and connect the slots within each nonempty part by a tree. At least \(7-3=4\) edges are available, with all differences in one linear three-plane. Take any four edges and root and order their forest as above. If the real span has dimension at most three, the \(K\)-rank is at most three since the four-by-four determinant is in \(K\). This gives \(h_F=0\). \(\square\)
