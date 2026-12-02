[PROVED] Let \(K=\mathbf Q(\sqrt2),\ O=\mathbf Z[\sqrt2]\), with conjugation \(u\mapsto u'\), and put
\[
 a=2/5,\quad 0<\eta\le1/20,\quad e=N^{-a},\quad B=eN^\eta,
 \quad z=\eta/2,\quad v_0=a-2\eta.
\]
Let \(w\in O^4\) be the doubled numerators of the signed lifts, with \(|w|=R,\ |w'|=R',\ R,R'\asymp N^{1/4}\). Put \(q=w/R\), \(\pi(q)=qk\bar q\), and restrict to \(|\pi(q)-x|\le e\). For \(x=gk\bar g\), \(|g|=1\), write \(\Pi=g\operatorname{span}_{\mathbf R}(1,k)\), with phase \(\theta=\arg P_\Pi q\) relative to \((g,gk)\). Within each interval of the \(\lceil N^{1/3}\rceil\)-partition group its consecutive width-\(\asymp e\) fine intervals \(F\) into packets \(J\) of width \(\asymp B\). For each \(J\) choose at most \(C\) subsets \(E\) of its numerators, each in one affine hyperplane. Then, uniformly in \(x\),
\[
 \sum_J\sum_{E\text{ in }J}|E|^2\ll_C N^{a+\eta-z+o(1)}.                         \tag{1}
\]
For
\[
 D_x(e)=\inf_{0\ne v\in O^3}|v||v'|
       (e+|v\times x|/|v|)>N^{-21/100},
\]
the rank-two normal count in (6) below also satisfies the bound using \(X\ge(\gamma-21/100)_++o(1)\).

*Proof.* Write \(a_F\) for the occupancy of \(F\). The verified fourth moment (26Y) gives
\[
 \sum_F a_F^j\le\sum_F a_F^4\le N^{a+o(1)}\qquad(j=1,2).
\]
There are \(O_C(N^{a-\eta})\) chosen sets. Thus sets with \(|E|\le N^{\eta-z/2}\) cost \(O_C(N^{a+\eta-z})\) in (1). By the fixed-norm plane bound E5 the remaining sets span hyperplanes. Write the hyperplane as \(n\cdot w=m\) with primitive \(n\in O^4\), \(h=|n||n'|\), \(r=\operatorname{rad}(\{n\cdot w=m\}\cap S^3_R)/R\), \(0<r\le1\). Rounding the two rational coefficients of a field element gives norm error at most \(1/2\), so \(O\) is norm Euclidean and such a primitive normal exists.

With \(w_0\in E\), every \(d=w-w_0\) has length \(O(RB)\) and lies within \(O(Re)\) of one common linear line of directions, the phase tangent at \(w_0\)'s projected phase. Indeed \(|P_{\Pi^\perp}q|=|\pi(q)-x|/2\), and \(B^2\ll e\). Hence pair wedges are \(O(R^2Be)\) and triple wedges \(O(R^3Be^2)\). Along the section radius at \(w_0\), the component of \(d\) equals \(-|d|^2/(2Rr)\). Expansion in that direction and contraction of pair wedges under tangent-plane projection bound triple wedges by \(O(R^3B^3e/r)\). By maximal triple determinant the convex hull of all differences has volume at most a constant times the largest triple wedge (its coordinates in a maximal triple have modulus at most one). The three-dimensional fibration estimate F2, equivalently the dual-lattice fibration on \(n^\perp\) with primal covolume \(\asymp h\) and circle fibres E5, gives
\[
 |E|\le N^{o(1)}\left(1+
   \left[N^{3/2}\min(Be^2,B^3e/r)/h\right]^{1/3}\right).                  \tag{2}
\]
Indeed, for doubled coordinates \(O^4\), the projections onto \(n^\perp\) of the integral linear forms have covolume \(\asymp1/h\) in the two embeddings: the kernel \(On\) has covolume \(\sqrt8\,h\) and splits off a module basis. In the first embedding take coordinates of a projected form by its three pairings with a maximal triple, with Jacobian the triple volume \(V\); in the second embedding multiply by \(R'\). In the resulting rank-six lattice of covolume \(\ll V(R')^3/h\) there is a nonzero form of length \(\ll (V(R')^3/h)^{1/6}\), by the volume of an injective ball of half the shortest length in the quotient torus. Its pairings with \(d\) are integral at both places and bounded in modulus there by that length times a constant. Norm spacing bounds the number of distinct values by \(O(1+(V(R')^3/h)^{1/3})\). Each value leaves a plane bounded by E5, proving (2).

Group \(h,\max(r,e), |E|\) in dyadic layers; write their exponents as \(y,-\gamma,\eta-\sigma\). All subsequent exponent inequalities permit \(o(1)\) from rounding. The number of layers is \(N^{o(1)}\), since \(h\ge1\) and (2) bounds \(h\) polynomially on the remaining sets. Here \(\sigma\le z/2+o(1),\ 0\le\gamma\le a\). Formula (2) yields
\[
 y\le T+3\sigma+o(1),\qquad
 T=\min(v_0,\gamma)-1/10.                                                    \tag{3}
\]
For \(r\ge e\) the two terms give \(y\le3/10-2\eta+3\sigma\) and \(y\le\gamma-1/10+3\sigma\), respectively. For \(r<e\), \(\gamma=a\) and the first suffices. In particular \(\gamma\ge1/10-3z/2-o(1)>0\).

Choose the sign of \(\nu=n/|n|\) so that \(\nu\cdot q=\sqrt{1-r^2}=c\) on the section. Then \(|q-\nu|\le\sqrt2 r\), \(|P_{\Pi^\perp}\nu|\ll r+e\), \(\alpha=|P_\Pi\nu|=1-o(1)\). Writing \(\theta_\nu=\arg P_\Pi\nu\), the phases lie in
\[
 J\cap\{\theta:|\alpha\cos(\theta-\theta_\nu)-c|\ll e(r+e)\}.              \tag{4}
\]
Split (4) at cosine extrema into \(O(1)\) intervals, of maximum length \(L\). Further layer \(K_0=1+L/e\) dyadically as \(N^{\eta-u+o(1)}\), \(0\le u\le\eta\) up to \(o(1)\). The intervals meet at most \(O(K_0)\) fine cells. On any layer Hölder's inequality, \(|E|=N^{\eta-\sigma+o(1)}\), and multiplicity at most \(C\) per cell give
\[
 \sum_{J,E\text{ in layer}} |E|^2
 \ll N^{3(\eta-u)-2(\eta-\sigma)+o(1)}\sum_F a_F^4
 \le N^{a+\eta-3u+2\sigma+o(1)}.
\]
Hence \(3u-2\sigma\ge z\) suffices. In the remaining layers,
\[
 \sigma\le z/2+o(1),\qquad u\le (z+2\sigma)/3+o(1)\le 2z/3+o(1).
\]
In particular \(K_0\gg N^{\eta-2z/3-o(1)}\) and some monotone interval of (4) has length \(L=BN^{-u+o(1)}\). The mean-value theorem yields a phase with \(|\sin(\theta-\theta_\nu)|\ll e(r+e)N^{u+o(1)}/B\) and \(\cos(\theta-\theta_\nu)\ge1/2\). For this unoriented normal the eligible packets therefore lie within distance \(O(B+e(r+e)N^{u+o(1)}/B)\) of its two signed phases, simultaneously for all offsets of the layer. Their number is
\[
 \ll N^{[v_0-\gamma+u]_++o(1)}.                                            \tag{5}
\]

Some component of (4) contains \(\gg |E|\) points, since their number of components is bounded. These points have first diameter \(O(RB_*)\), \(B_*=B N^{-u+o(1)}\gg e\), even if the chosen component is shorter than the longest one. They span the original hyperplane by E5, since \(|E|=N^{\eta-\sigma+o(1)}\) and \(\eta-\sigma\ge\eta-z/2-o(1)>0\). Apply (2) to this subset with \(B_*\) in place of \(B\), taking the tangent at one of its phases. This strengthens (3) to
\[
 y\le T_*+3\sigma+o(1),\qquad T_*=\min(v_0-u,\gamma-3u)-1/10.               \tag{3a}
\]
For \(r\ge e\) this follows from the powers \(1,3\) of \(B_*\) in (2); for \(r<e\) the first estimate suffices since \(\gamma=a\) and \(u\le\eta+o(1)\).

Multiplication by powers of \(1+\sqrt2\) balances the two lengths of a primitive representative within a fixed factor of \(\sqrt h\). For the entire layer every representative then belongs to the lattice \(O^4\) in the body
\[
 |P_\Pi u|\ll\sqrt h,\quad |P_{\Pi^\perp}u|\ll\sqrt h N^{-\gamma},
 \qquad |u'|\ll\sqrt h ,
\]
using upper dyadic endpoints and fixed constants. Right multiplication by \(k\) preserves this body and the lattice; its square is \(-1\), so the \(K\)-span \(V\) of the body vectors has dimension \(d=0,2,4\). For \(d>0\) choose \(d\) independent body vectors and their \(\sqrt2\)-multiples. Their fundamental parallelepiped lies in a constant dilate of the sectional body. Counting its translates based at the body vectors in each coset and summing over the lattice index gives a count \(\ll\) sectional volume divided by the covolume of \(V\cap O^4\). In particular no positive part is required in
\[
 \#\{n\}\ll
 \begin{cases}
 N^{4y-2\gamma+o(1)}, &d=4,\\
 N^{2y-X+o(1)}, &d=2,\quad N^X=H_V=|u_1\wedge u_2||u'_1\wedge u'_2|,
 \end{cases}                                                               \tag{6}
\]
where \(u_1,u_2\) form an \(O\)-basis of \(V\cap O^4\); its two-place covolume is \(8H_V\) by that basis and its \(\sqrt2\)-multiples. For \(d=2\), \(V_1=n\operatorname{span}_{\mathbf R}(1,k)\). With appropriate sign, \(v=\pm\operatorname{Im}(u_2\bar u_1)\in O^3\) satisfies \(v/|v|=\pi(\nu)\): write \(u_2\in u_1\operatorname{span}_{\mathbf R}(1,k)\) and use \(\pi(u_1/|u_1|)=\pi(\nu)\). In both embeddings the imaginary length equals the two-fold wedge length. Hence \(H_V=|v||v'|\ge1\) and
\[
 D_x(e)\le H_V(e+|\pi(\nu)-x|)=H_V(e+2|P_{\Pi^\perp}\nu|)
          \ll N^{X-\gamma}.
\]
This proves the claimed additional bound on \(X\).

In the same rank two, project the same \(\gg |E|\) points orthogonally to \(V\). Its images lie on an affine line in \(V\), whose difference lattice has generator of height \(\asymp h/H_V\) (G3(b)). Indeed \(P_VO^4\) is the pairing dual over \(O\) of the direct summand \(O^4\cap V\), of covolume \(8/H_V\). Pairing with primitive \(n\) maps this dual onto \(O\), and the orthogonal projection of the dual onto \(Kn\) has covolume \(\sqrt8/h\). The kernel thus has covolume \(\asymp h/H_V\). The projected first diameter is \(O(RB_*)\), the second \(O(R')\). By norm spacing on the generator line and E5 on each fibre,
\[
 |E|\le N^{o(1)}(1+RR'B_* H_V/h),\qquad
 2y-X\le y+1/10+\sigma-u+o(1)\le\min(v_0-u,\gamma-3u)+4\sigma-u+o(1).              \tag{7}
\]
Since \(\eta-\sigma\ge\eta-z/2-o(1)>0\), the additive one permits the stated implication.

Write \(W=[v_0-\gamma+u]_+\). Multiplication of (5), (6) and \(O_C(N^{2\eta-2\sigma})\) bounds the layer energy. In rank two, 
\[
 W+\min(v_0-u,\gamma-3u)-u\le v_0-2u,
\]
using the first entry of the minimum when \(\gamma\ge v_0+u\) and the second otherwise. Thus (7) gives energy exponent at most \(a-2u+2\sigma+o(1)\le a+z+o(1)\). In rank four, 
\[
 W+4T_*-2\gamma\le 2v_0-2/5=a-4\eta .
\]
Indeed when \(\gamma\ge v_0+u\) the left side is at most \(4v_0-4u-2\gamma-2/5\); otherwise it is at most \(v_0+\gamma-11u-2/5\). Thus (3a) gives energy exponent at most \(a-2\eta+10\sigma+o(1)\le a-2\eta+5z+o(1)\). Both exponents are at most \(a+\eta-z+o(1)\), since \(2z=\eta\). Rank zero is empty. Summing the layers proves (1). \(\square\)

[PROVED] Let \(r=e=N^{-2/5}\), \(w\in\mathcal O\setminus K\), \(v=\operatorname{Im}w\), \(n_j=|\sigma_jw|^2\), \(M=n_1n_2\), \(h\ge|R_wx-x|\), \(d=|v\times x|/|v|\). The localized L1 allowance and the C1 allowance satisfy
\[
 \begin{aligned}
 r^2|v||v'|+h^2 n_1|v'|/|v|
 &\ge |v||v'|(e^2+4d^2)\gg eD_x(e),\\
 h\ll e\quad&\Longrightarrow\quad D_x(e)\ll e\sqrt M.
 \end{aligned}                                                               \tag{8}
\]
In particular on \(D_x(e)>N^{-21/100}\) the first L1 allowance multiplied by \(N\) is \(\gg N^{39/100}\); a return with \(h\ll e\) has \(M\gg N^{19/50}\).

*Proof.* The rotation identity is \(2|v|d=\sqrt{n_1}|R_wx-x|\). Since \(2v\in O^3\), \(D_x(e)\le4|v||v'|(e+d)\), and \(e^2+4d^2\gg e(e+d)\). For \(h\ll e\), use \(|v||v'|\le\sqrt M\) and \(|v||v'|d\le\sqrt{n_1}|v'|h/2\le\sqrt M h/2\). \(\square\)
