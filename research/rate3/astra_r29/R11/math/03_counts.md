[PROVED] \(\mathbf{C1}.\)
For any based real two-plane, \(|J|\asymp N^{-a+\eta}\), \(0\le3\eta<a,\ T_\eta=2-5a+3\eta\ge0,\ \max_J|\mathcal H_J|\le N^{o(1)}\),
\[
 \sum_{J,H\in\mathcal H_J}|Z_J\cap H|\le N^{a-\eta+T_\eta/4+o(1)}. \tag{C1}
\]
\(\mathit{Proof.}\)
Use undoubled points \(z/2\) and their hyperplanes. Write \(R=\sqrt{n_j^+}\asymp N^{1/4},\ A=4a,\ \xi=4\eta,\ h_0=8-5A,\ P=(h_0+3\xi)/4\). Thus \(3\xi<A<2\), and there are \(O(R^{A-\xi+o(1)})\) pairs. It suffices to bound the sum of fourth powers by \(R^{A+h_0+2\xi+o(1)}\).
Fix \(\varepsilon>0\). Pieces of size \(\le R^{P+\varepsilon}\) cost \(R^{A-\xi+4P+4\varepsilon+o(1)}\). Every larger piece spans its hyperplane by E5. Write \(r=R^{1-g}\) for its section radius, \(R^y=|n^+||n^-|\ge1\) for the height of its primitive integral-dual normal (H1–H2). For \(r\le R^{-1}\), (H3) on doubled coordinate differences gives \(O(1)\) points. Otherwise \(0\le g\le2\). For a piece of size \(R^p\), phase span \(O(R^{-A+u})\), \(0\le u\le\xi\), put \(L_0'=R^{1-A+u},\ S_0'=R^{1-A}\).
First-place differences lie in an \(O(S_0')\)-neighbourhood of a segment of length \(O(L_0')\) since \(2u<A\). Their tangent two-fold wedges are \(O(L_0'S_0')\). Their radial components at a section point equal \(-|z/2-z_0/2|_+^2/(2r)\). A largest absolute triple determinant bounds the convex-hull volume up to a constant by Cramer's rule. Thus the volume is \(\ll\min((L_0')^3 S_0'/r,r^3)\). The checked F2 fibration with E5 bounds the size by \(R^{o(1)}(1+R(\mathrm{vol}/R^y)^{1/3})\). Hence for \(p>P+\varepsilon\)
\[
 y\le6-4A+3u+g-3p+o(1),\qquad y\le6-3g-3p+o(1). \tag{C1a}
\]
In particular \(g\ge(A-3\xi)/4+3\varepsilon-o(1)\), excluding \(r>R/2\) for all large \(N\).

Orient the unit normal \(\nu\) towards the section, put \(\gamma=\min(g,A),\ \theta_n=\arg P_\Pi\nu\), and write \(q=z^+/(2R)\). Then
\[
 |q-\nu|\le\sqrt2R^{-g},\quad |P_{\Pi^\perp}\nu|\ll R^{-\gamma},
 \quad |P_\Pi\nu|\gg1,\quad
 \left||P_\Pi\nu|\cos(\theta-\theta_n)-\sqrt{1-R^{-2g}}\right|
 \ll R^{-A}(R^{-g}+R^{-A}).
\]
Split at cosine extrema and apply the small-piece bound again. For \(g\le A\) let \(u=(A+\log_R\ell)_+\), \(\ell\) the phase diameter (zero diameter gives \(u=0\)). If \(\ell>R^{-A}\), cosine oscillation on the monotone arc is \(\gg\ell^2\), so \(\ell^2\ll R^{-A-g}\). The mean derivative and Lipschitz continuity of sine bound \(|\sin(\theta-\theta_n)|\ll R^{-A-g}/\ell+\ell\ll R^{-g-u}\). For \(\ell\le R^{-A}\) use \(|q-\nu|\). With bin errors \(o(1)\), the number of pairs per direction, including all offsets in the per-\(J\) lists, is \(\le R^{D+o(1)}\), where
\[
 u\le\xi,\quad g+2u\le A,\quad D=(A-\xi-g-u)_+,\quad
 g+D\le A-2u,\quad 2g-A+D\le A-4u.
\]
For \(g>A\) take \(u=D=0\), since the phases for one direction lie within \(O(R^{-g})\) of it modulo \(\pi\).

Bin \(y,g,u,p\) to precision \((\log R)^{-1/2}\). They are bounded by (C1a), (H3) and \(0\le g\le2\). The balanced normals in the bin lie in a body of plus widths \(R^{y/2},R^{y/2},R^{y/2-\gamma},R^{y/2-\gamma}\) and minus radius \(R^{y/2}\), up to \(R^{o(1)}\). In rank \(s\) their direction exponents are bounded by
\[
 P_1=0,\quad P_2=2y-X,\quad P_3=3y-\gamma-X,\quad P_4=4y-2\gamma ,
\]
where \(R^X\) for \(s=2,3\) is the height of the saturated wedge. Indeed the rank-one primitive direction is unique. In higher rank at least \(s-2\) directions at the plus place belong to \(\Pi^\perp\). Divide the resulting sectional volume exponent \(sy-(s-2)\gamma\) by the saturated lattice covolume \(\asymp R^X\) (\(X=0\) in rank four). For the counting inequality, a sublattice of \(s\) independent body points and their \(\sqrt2\)-multiples has a fundamental parallelepiped in a fixed dilate of the body. Pack its translates in each coset and sum over the index. This is G1.02(6) and uses only the displayed widths.

Put \((L_0,S_0)=(L_0',S_0')\) for \(g\le A\) and \((r,r)\) otherwise. In ranks two and three, respectively,
\[
 p\le1+\log_R L_0+X-y+o(1),\qquad
 2p\le2+\log_R(L_0S_0)+X-y+o(1).
\]
The first estimate is the G3(b) line projection of generator height \(\asymp R^{y-X}\) with diameters \(O(L_0),O(R)\), followed by (H3) and E5. In rank three the projected section lies in a rectangle \(O(L_0)\times O(S_0)\), with conjugate radius \(O(R)\) and projected difference covolume \(\asymp R^{y-X}\) by G3(a). F1.01(1) gives the second estimate, using \(p>P+\varepsilon\).

Writing \(P_s+D+4p\le U_s+o(1)\), substitution gives
\[
 \begin{array}{c|cc}
 s&g\le A&g>A\\\hline
 1&A+h_0+2u+(g-A)/3&8-4g\\
 2&A+h_0+2u&8-4g\\
 3&A+2h_0+5u-4p&16-A-8g-4p\\
 4&A+3h_0+8u-8p&24-2A-12g-8p
 \end{array}
\]
For example rank three gives \(P_3\le2y-\gamma+2+\log_R(L_0S_0)-2p\), then (C1a). Rank two gives \(P_2\le y+1+\log_R L_0-p\). Use \(4p\ge h_0+3\xi,\ u\le\xi\) in all four rows. Each exponent is \(\le A+h_0+2\xi\). The \(R^{o(1)}\) bins and the bounded splitting multiplicity preserve the fourth moment exponent upon taking \(\varepsilon\downarrow0\). Hölder gives \(R^{A-\xi+P+o(1)}\), equivalent to (C1). \(\square\)

[PROVED] \(\mathbf{C2}.\quad T=T_b=t_1+u+v+w\le4d,\quad t_1\ge u\ge v\ge w\ge0.\)
With \(\delta=(\min(v,d)-w)_+\),
\[
 \max_i E_i-\delta\le M_b=\max\{2k,\ T/16+7k/4,\ T/10+7k/5,\ T/9+7k/6\}. \tag{C2}
\]
\(\mathit{Proof.}\)
Set \(\Delta=v-w\). For \(v\le d\), \(\Delta=\delta\). For \(v>d\), \(3v+w\le4d\) implies \(v-d\le(d-w)/3\) and \(w<d\). Thus \(\Delta\le4\delta/3\). Also \(4v\le2u+2v\le T+\Delta\).
For \(E_H\) use \(2k\) when \(v\le k\), else \((7k+v)/4\le7k/4+(T+\Delta)/16\). For \(E_L\) use \(2k\) when \(u\le k\), else
\[
 E_L\le v/5+(4/5)(u+7k)/4\le (T+\Delta)/10+7k/5 .
\]
For \(E_S\) use \(3k/2\) when \(u\le3k/4\), else
\[
 E_S\le (v+w)/9+(8/9)(u/4+21k/16)\le T/9+7k/6 .
\]
Subtract \(\delta\). For \(b\ge b_0\) the slopes of the four entries minus \(b\) are \(1/3,17/48,7/30,1/9\), all positive. At \(k=3T/28\) their values before subtracting \(b\) are \(3T/14,T/4,T/4,17T/72\). Hence \(0\le k\le3T/28\Rightarrow M_b\le T/4\), with strict inequality if \(k<3T/28\). Conversely \(k>3T/28\) makes the second entry \(>T/4\). For \(b\ge b_0\)
\[
 84(k-3T/28)=56(b-b_0)-9T=29b-67a+24 .
\]
All uses for measured widths with sum \(T+O(1/\log N)\) incur \(o(1)\), by the same inequalities with that sum and \(3v+w\le4d+o(1)\). \(\square\)

[PROVED] \(\mathbf{C3}.\)
Fix \(3/8<a<9/20\), and put
\[
 b_*=(67a-24)/29,\qquad b_0<\eta<\eta_*=\min(b_*,a/3).
\]
In a nested phase partition seeded at \(b_0-h\) and merged at \(b_0,\ldots,\eta\) in steps \(\le h\), each merging level \(b\) has
\[
 \#\mathrm{new\ discards}(b)
 \le N^{a-b+M_b+O(h)+o(1)}
 \le N^{a-\eta+T_\eta/4+O(h)+o(1)} . \tag{C3}
\]
\(\mathit{Proof.}\)
\[
 b_0>0,\quad b_*-b_0=9(a-1/4)/29>0,\quad a/3-b_0=3/4-5a/3>0,
 \quad T_{b_0}=a-1/4>0,\quad 4d-T_b=a-3b>0 .
\]
Choose \(0<h<b_0/2\) fixed. From equal terminal intervals subdivide each parent into \(\lceil |J|/N^{-a+b'}\rceil\) equal children at the next finer \(b'\). All lengths are \(\asymp N^{-a+b'}\). The number of children is \(O(N^h)\). D3 at \(b_0-h\) supplies bounded initial degree. At each merge full-rank parents take the union of their children's lists. D4–D5 retain a sublist of bounded total degree. Deficient parents use one hyperplane. Every generator degree is at most the fixed seed bound enlarged to at least one. Thus the number of input divisors at any parent is \(O_{a,\eta,h}(N^h)\). The finite number of levels enters constants only.

At full-rank parents use D1. Bin the widths at mesh \(\omega=(\log N)^{-1/2}\). All exponents are bounded, so there are \(N^{o(1)}\) bins. Here \(2b<a\). By P6 the number of parents in a bin is
\[
 \ll N^{a-b-\max\{\delta,(t_1-\max(u,d))_+,\delta_2\}+O(\omega)},
\]
also with the extra Hopf entries when applicable. Multiply by D5, use C2 and the Lipschitz bounds across the bin. This gives the first inequality of (C3), with loss at most \(5h+o(1)\) in the exponent. The function \(a-b+M_b\) is increasing on this entire range and \(k_\eta<3T_\eta/28\). C2 at \(\eta\) proves the second. Previous discards are counted at their own level only. \(\square\)

[PROVED] \(\mathbf{C4}.\)
At scale \(\eta\) the total hyperplane allowance is \(N^{a-\eta+T_\eta/4+o(1)}\). Each full-rank terminal packet has nonlinear allowance \(N^{T_\eta/4+o(1)}\).

\(\mathit{Proof.}\)
Use C1 for the union of the terminal hyperplane lists. A proper fixed-degree cut on a nonlinear surface costs \(N^{u/4+o(1)}\) by D2. Otherwise interpolation gives a polynomial-height generator as in D4. Nonstable components cost the conjugate intersection. For a stable geometrically integral component of geometric degree \(m\ge4\), the hypotheses of F3.06(1) in the D1 coordinates hold, with \(H_i\asymp\max(2,N^{t_i/2})\). Plane occupancy is preserved by the affine change. Put \(S_0=2u+v+w\le T_\eta+o(1)\). For \(m=4\) the bound \(H_2H_4\) has exponent \((u+w)/2\le S_0/4\). For \(m\ge6\), \(W=(H_2H_3)^{1/\sqrt m}\). The two bounds \(H_4^2H_2^{1/2}\) and \(W^2+WH_2^{1/2}\) give, up to \(o(1)\),
\[
 \min\{w+u/4,\ \max((u+v)/\sqrt m,\ (u+v)/(2\sqrt m)+u/4)\}\le S_0/4 .
\]
Indeed if the first entry exceeds \(S_0/4\), \(3w>u+v\), whence \(S_0>(7u+4v)/3\). This last lower bound dominates both \(4(u+v)/\sqrt6\) and \(u+2(u+v)/\sqrt6\) by linearity on \(0\le v\le u\) and evaluation at \(v=0,u\). Sum the bounded lists. Deficient packets are covered by C1. \(\square\)

[PROVED] \(\mathbf{C5}.\)
For fixed \(C>0\), let \(X_j(a)=\sup_\Pi |\{z\in\mathcal S_j:|P_{\Pi^\perp}z^+|\le CR_+N^{-a}\}|\). Then
\[
 X_j(a)\le N^{f(a)+o_a(1)},\qquad
 f(a)=
 \begin{cases}
 (41-48a)/58,&3/8\le a\le18/43,\\
 1/2-a/3,&18/43\le a<9/20 .
 \end{cases} \tag{C5}
\]
\(\mathit{Proof.}\)
There are \(O(N^{a-\eta})\) terminal intervals. C3 and C4 yield a limsup exponent \(\le a-\eta+T_\eta/4+O(h)\). First let \(h\downarrow0\) at fixed \(\eta\), then \(\eta\uparrow\eta_*\). The result is \(1/2-(a+\eta_*)/4\). The equation \(b_*=a/3\) is \(172a=72\). Substitution yields (C5) for \(a>3/8\).

For an orthonormal frame \(p,r\), let \(v=\bar p r\), so the great circle of \(\Pi\) is \(p\exp(\mathbb R v)\). For a unit quaternion \(q\) with transverse length \(t\), its projective chordal distance to that circle is \((2-2\sqrt{1-t^2})^{1/2}\asymp t\). By G1.04(1), its \(CN^{-3/8}\)-tube is covered by \(O_C(N^{2(a'-3/8)})\) tubes of radius \(N^{-a'}\) for each fixed \(a'>3/8\) close to \(3/8\). Equivalently cover the angular cap under \(q\mapsto qv\bar q\) by small caps using the ratio of disk areas. All fibres are great circles. Lifting both signs covers the doubled shell. Therefore
\[
 \limsup_j\log_N X_j(3/8)\le2(a'-3/8)+f(a')\ \longrightarrow\ 23/58 .
\]
\(\square\)

[PROVED] \(\mathbf{C6}.\)
Let \(\mathcal W_j=\{W:t_{\min}(W)=j\}\) be the projective Clifford+\(T\) shell, \(D_j=\mathcal G_j\mathbf k\) its depth-\(j\) state set with parity backtracks, and \(H=\{[\exp(\mathbf k\theta)]\}\). For the cap count \(C_j(r)=\sup_x |D_j\cap B(x,r)|\) and exact-cost coset count \(U_j(r)=\sup_{G_1,G_2}|\mathcal W_j\cap T_r(G_1HG_2)|\), (C5) holds at \(r=CN^{-a}\). In the canonical-sharing model put \(s=41/106,\ K_0=Q-1,\ B_{\rm info}=(1-2\delta)m\log_2 K_0-2mh_2(\delta)-S_{\rm mem}\). Then
\[
 (0,106/41)\subset\mathfrak R_{\rm all}\subseteq\mathfrak R_2,\qquad
 \bar T_i\ge(106/41)(B_{\rm info}-m\,o(L)),\quad 1\le i<r .
\]
\(\mathit{Proof.}\)
By Appendix E and the checked F3 cap lift, each distinct cap state has a disjoint nonempty set of signed shell representatives over its Hopf tube. Distinct projective exact-cost words likewise have disjoint representatives. Every projective coset lifts to a great circle by G1.04. Apply C5 to one representative per object with radius enlarged by a constant. Substitution in (C5) gives
\[
 f(3/8)=23/58=3/8+5/232=35/88-3/2552,\quad
 58s=41-48s,\quad f(2/5)=109/290=2/5-7/290,\quad
 106/41-80/31=6/1271 .
\]
Both branches of \(f\) decrease and agree at \(18/43\), so \(s\) is unique. For \(0<\alpha\le1/s,\ \lambda=1/\alpha\), use \(j_*=\lceil\alpha\log_2 K_0\rceil\). Grid separation gives \(\log_2K_0\le L+O(1)\). At \(j\le j_*\), \(2^{-L}\ll2^{-sj}\). C5 then gives
\[
 Z_\lambda=\sum_{j=0}^{j_*}\max(1,U_j(2^{-L}))2^{-\lambda j}
 \le\sum_{j=0}^{j_*}2^{-(\lambda-s)j+o(j)+O(1)} .
\]
Thus \(\log_2 Z_\lambda=O_\alpha(1)\) for \(\alpha<1/s\), and \(\log_2 Z_s\le O(1)+\log_2(j_*+1)+\max_{j\le j_*}|o(j)|=o(L)\) at equality. Above the cutoff \(I\le\log_2K_0\le\lambda j\). Splitting costs at most one bit. In round \(i<r\), let \(A_l\) be the share at coordinate \(l\), \(M\) the snapshot, \(Z'\) the other shares and tape, and \(W_l\) the projective segment. Conditional on \(M,Z'\), success places \(W_l\) in one coset tube. With \(g_\delta=h_2(\delta)+\delta\log_2K_0\), the canonical-sharing information inequality in \(\mathrm{thm{:}rate52}\) and the success/failure split give
\[
 m(\log_2K_0-g_\delta)-S_{\rm mem}
 \le\sum_{l=1}^m I(A_l;W_l\mid M,Z')
 \le\lambda\bar T_i+m(1+\log_2 Z_\lambda+g_\delta).
\]
The first inequality uses independent shares given \(Z'\), snapshot entropy \(\le S_{\rm mem}\), and decoding on success. For the second, Gibbs on the low-cost success branch and the alphabet bound on the high-cost success branch give the \(1+\log_2 Z_\lambda\) term. Failure costs at most \(\delta\log_2K_0\) per coordinate on average, and its indicator costs at most \(h_2(\delta)\) by concavity. Rearranging gives \(\lambda\bar T_i\ge B_{\rm info}-m(1+\log_2 Z_\lambda)\) uniformly in the grid, \(i,r\). Summing over \(i<r\) multiplies the lower bound by \(r-1\). Restriction to \(r=2\) gives the two-round inclusion. \(\square\)

[PROVED] \(\mathbf{C7}.\quad 8\mid j,\ \mu\in\{\mu_{2I},\mu_{\rho_j}\},\quad a\in\{3/8,41/106\}.\)
\[
 C_j^\mu(\mathbf k,N^{-a})\ge\mu(\{\mathbf k\})\ge N^{1/2-o(1)},\qquad
 1/2-f(3/8)=3/29>0,\quad 1/2-f(41/106)=6/53>0 .
\]
\(\mathit{Proof.}\)
The checked F3.09 atoms are \(2^{j/2}\) and \(1+3c'2^{j/2}/(j+3)\), \(0<c'<1\) fixed. Any positive lift puts their pole mass on the single Hopf fibre in a two-plane. Thus both the weighted E5 plane bound and the claimed exponent of C5 applied to either control fail. \(\square\)
