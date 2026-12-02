[PROVED] Let \(M,Z\) be as in (L5), \(R=R_1\), \(a=8/5\), \(e=C R^{-a}\), \(\Pi\in\operatorname{Gr}_{\mathbb R}(2,4)\), \(\mathcal C=\Pi\cap\mathbb S^3\). For \(q=z_1/R\) write \(s(q)=\arg P_\Pi q\), \(u=P_{\Pi^\perp}q\). Let \(A_F\) count \(z\) with \(|u|\le e\) and \(s(q)\in F\) for a partition with \(|F|\asymp R^{-a}\). Then
\[
 \sup_{\Pi,(F)}\sum_F A_F^4\le R^{8/5+o(1)} .                  \tag{M}
\]
The same bound holds with \(\operatorname{dist}(q,\mathcal C)\le e\).

*Proof.* Write \(q=\sqrt{1-|u|^2}\,c(s)+u\), \(c(s)\) the unit circle parametrization. Put \(v=1/\sqrt{\log R}\), \(\ell=R^{-a-v},\ j=R^{-a-2v}\). Subdivide each \(F\) into equal arcs of length \(\asymp\ell\), and the transverse disc by squares of side \(j\). If \(b_B\) counts a box, there are \(O(R^{5v})\) boxes per \(F\), \(O(R^{a+5v})\) overall, and \(\sum A_F^4\ll R^{15v}\sum b_B^4\) by Hölder. At a subarc midpoint, differences in the radial, tangent and transverse coordinates of \(q\) have widths
\[
 O(\ell^2+ej),\quad O(\ell),\quad O(j),\quad O(j).
\]
Here \(ej\asymp\ell^2\). An affine five-point determinant lies in \(2^{-4}S\) and has two-place absolute norm \(O(R^8\ell^3j^2)=O(R^{-7v})<2^{-8}\). Thus the affine rank of the box is at most three, over \(K\) as well as over \(\mathbb R\) in the first place. For affine dimension \(\le2\), (L5) applies.

For affine dimension three write \(n\) for the primitive normal in \(M^*\), \(h(n)=R^y\), \(r=R^{1-g}>0\) for the section radius, \(b_B=R^p\). The Hodge star of three independent doubled differences is integral, of height \(O(R^6)\), and twice it belongs to \(M^*\cap Kn=Sn\). Nonzero integral scalars have absolute norm \(\ge1\). Thus \(0\le y\le6+o(1)\). If \(g\ge2\), the doubled coordinate ranges have widths \(O(R^{-1}),O(R)\), giving \(b_B=O(1)\) by (H3). Otherwise \(0\le g\le2\), and \(0\le p\le8+o(1)\) by (H3) on all coordinates. Partition \((g,y,p)\) at mesh \(v\), separating \(g\le a\) from \(g\ge a\). There are \(R^{o(1)}\) classes. Along any sequence of largest class contributions take a subsequence of convergent exponents and constant body rank. For a finite-level exponent \(t_R\), its class endpoint \(\widehat t_R\) and subsequential limit \(t\), \(|t_R-\widehat t_R|\le v\) and \(R^{t_R}=R^{t+o(1)}\). Use the actual values in geometric identities and their limits in exponent comparisons. The case \(p=0\) costs \(R^{a+o(1)}\) by the box count.

Let \(p>0\), \(m=\max(a,g),\ \gamma=\min(a,g),\ D=R^{1-a}\). The patch diameter is \(O(\min(D,r))\). Within the hyperplane, for any point \(x_0\) of the section with centre \(o\),
\[
 (x-x_0)\cdot(x_0-o)/r=-|x-x_0|^2/(2r).
\]
The two tangent widths are \(O(D)\). Hence \(V_3\ll D^4/r\) for \(g\le a\), and \(V_3\ll r^3\) for \(g\ge a\). Equation (L5) gives
\[
 0<p\le u_0=\begin{cases}(g-2/5-y)/3&g\le a,\\2-g-y/3&g\ge a.\end{cases}       \tag{M1}
\]
In particular \(r\le R/2\) eventually.

Choose the sign so that the physical section equation is \(\nu\cdot x=c\ge0\), \(|\nu|=1\), \(c=\sqrt{R^2-r^2}\). Put \(A=R|P_\Pi\nu|,\ \Delta=A-c,\ d'=C'(e^2R+er)\). Then \(|q-\nu|^2=2(1-c/R)\le2(r/R)^2\), so \(|P_{\Pi^\perp}\nu|\ll r/R+e\), \(A\asymp R\), and the phase satisfies
\[
 |A\cos(s-\phi)-c|\le d',\qquad -d'\le\Delta\le R-c\le r^2/R .
\]
There are at most two phase intervals of total length \(O(\sqrt{d'/R})\). If \(\Delta\ge2d'\), the derivative on each has modulus \(\gg\sqrt{R\Delta}\), giving length \(O(d'/\sqrt{R\Delta})\). For a fixed signed normal, an interval of depths of width \(h\) gives \(O(1+R^{1+y}h)\) offsets by (H3) applied to ranges of widths \(|n_1|h, O(R|n_2|)\). These are F4(i),(iii) with their constants independent of \(\Pi\).

For \(g\le a\), put \(k=(a-g)/2\). At \(\Delta\le2d'\) set \(w=k\). Otherwise layer \(w=(1-2g-\log_R\Delta)/2\) at mesh \(v\). In the limit \(0\le w\le k\), the angular length is \(O(R^{-a+w+o(1)})\), and the depth interval has width \(O(R^{1-2g-2w+o(1)})\), also at tangency. Counting refined arcs and all transverse squares costs \(R^{w+o(1)}\) per offset. The exponent per normal is at most
\[
 \max_{0\le w\le k}\max(w,y+2-2g-w)=\max(k,y+2-2g)\le a-g .
\]
For \(g\ge a\), the diameter meets \(R^{o(1)}\) boxes per offset and \(|\Delta|\ll R^{1-2a}\). Since \(y\le6-3g\le2a-2\), the offset count is \(R^{o(1)}\). Thus one can use \(W=(a-g)_+\) in both regimes.

Balance the normals by (H1). In (L2) use the upper height and lower angular-exponent endpoints of the class, including fixed dilations, so \(H=R^{y+o(1)},\ \psi=R^{-\gamma+o(1)}\). Take \(V\) to be the \(K\)-span of all dual lattice points in that body. Thus the independence hypothesis of (L2) holds in its own span, independent of whether the counted normals themselves span it. Rank zero is empty. A wedge of \(d\) independent body vectors in \(V\cap M^*\) is a nonzero integral multiple of the saturated wedge of \(V\cap S^4\). Hence \(1\le H_V\ll H^d\), so \(X=\log_R H_V\) also has a convergent subsequence. The normal count in rank \(d\) has exponent \(\le[P_d]_+\), where
\[
 P_1=0,\quad P_2=2y-X,\quad P_3=3y-\gamma-X,\quad P_4=4y-2\gamma .
\]
Here (L1) gives \(X=0\) in rank four. In rank three \(V=\mathfrak m^\perp\) with \(h(\mathfrak m)=R^X\), and (L3) gives the projected covolume \(\asymp R^{y-X}\). Equation (L4) with projected diameter \(O(R^{1-m})\) and area \(O(R^{2(1-m)})\) gives, since \(p>0\),
\[
 p\le 2-m+X-y\ (d=2),\qquad p\le4-2m+X-y\ (d=3).
\]
In particular a rank-deficient set of projected differences contributes only \(R^{o(1)}\) in rank three.

Substitution of \(y=g-2/5-3u_0\) and \(y=6-3g-3u_0\) in the respective regimes, with \(h_0=(g-a)_+\), gives
\[
 \begin{array}{c|cc}
 &g\le a&g\ge a\\\hline
 P_1 &=0&=0\\
 P_2 &\le g-3u_0-p&\le a-4h_0-3u_0-p\\
 P_3 &\le g-6u_0-p&\le a-8h_0-6u_0-p\\
 P_4 &=2g-a-12u_0&=a-12h_0-12u_0
 \end{array}
\]
For the zero branch of \([P_d]_+\), \(W+4p\le a-g+4(g-2/5)/3\le a\) on the left, and \(4p\le4(2-g)\le a\) on the right. After adding \(W+4p\) on the positive branches, the left-hand rank \(2,3,4\) bounds become \(a-3u_0+3p, a-6u_0+3p, g-12u_0+4p\). On the right they become \(a-4h_0-3u_0+3p,a-8h_0-6u_0+3p,a-12h_0-12u_0+4p\). Every entry is \(\le a\). These bound the fourth-power sum per class, including both signs. The number of classes and the refinement factor are \(R^{o(1)}\). Finally \(|P_{\Pi^\perp}q|\le\operatorname{dist}(q,\mathcal C)\). \(\square\)
