[PROVED] Let \(\mathcal C\) be the great circles in \(S^3/\{\pm1\}\), \(T_r(C)=\{g:d(g,C)\le r\}\), with \(\mu_n,P,D_{n,h}\) as in \(06\). For fixed \(A_0>0\), uniformly in \(N^{-3/8}\le r\le N^{-1/3}\),
\[
 \sup_{C\in\mathcal C}(P\mu_n)(T_{A_0r}(C))\le N^{o(1)}r^2,\qquad
 \sup_{C\in\mathcal C}\int_{T_{A_0r}(C)}PD_{n,r}\,dm\le N^{o(1)}r^2 .
 \tag{1}
\]

*Proof.* Let \(m_n\) be the fixed reduced norm from Appendix E and \(R=\sqrt{m_n^+}\asymp R_-=\sqrt{m_n^-}\asymp N^{1/4}\) its two radii. Represent each word by \(w\) on this shell with nonnegative first-place scalar part, \(2w\in\mathbb Z[\sqrt2]^4\). The normalized scalar coordinate \(t=w_0^+/R\in[0,1]\) has distinct values spaced by \(\gg N^{-1/2}\), since \(|2(w_0-w'_0)^-|\le4R_-\) and each nonzero field norm is a nonzero integer. Write \(s(t)=\sqrt{1-t^2}\). For fixed \(t\), the first imaginary coordinate has first-place width \(O(R s(t))\) and second-place width \(O(R_-)\). The same norm spacing gives \(O(1+\sqrt N s(t))\) values. Each pair of coordinates fixes an affine two-plane, with \(\le N^{o(1)}\) points by E5 (three distinct points span the plane). Therefore the \(\mu_n\)-mass \(m_t\) at trace coordinate \(t\) satisfies
\[
 m_t\le N^{o(1)}(N^{-1}+N^{-1/2}s(t)).
 \tag{2}
\]
Conditioned on \(t\), \(P\mu_n\) is uniform on the image of \((t,s(t)\omega)\), \(\omega\in S^2\), by transitivity of conjugation on pure unit quaternions.

Set \(s_0=N^{-1/2}/r\). For traces with \(s(t)\ge s_0\) choose disjoint intervals \([t,t+cN^{-1/2}]\) for a sufficiently small fixed \(c>0\). Their points have \(s(t')\asymp s(t)\) since \(s_0^2\gg N^{-1/2}\). At fixed \(\omega\), the distance from \((t,s(t)\omega)\) to \((t',s(t')\omega)\) is \(O(N^{-1/2}/s(t))=O(r)\) by differentiation in \(t\). Haar measure in these coordinates is a constant times \(s(t')\,dt'\,d\omega\), with \(d\omega\) normalized. By (2) the mass at \(t\) is at most \(N^{o(1)}\) times the Haar mass of its interval. Integration over the same directions and summation over the disjoint intervals bound this part by \(N^{o(1)}m(T_{O(r)}(C))\ll N^{o(1)}r^2\). Indeed a circle is covered by \(O(r^{-1})\) balls of radius \(r\), each of Haar mass \(O(r^3)\).

The traces with \(s(t)\le r\) cost
\[
 N^{o(1)}(1+\sqrt N r^2)(N^{-1}+N^{-1/2}r)
 \ll N^{o(1)} r^2
\]
by (2) and trace spacing. For \(r\le s=s(t)\le s_0\), the fraction of the \(t\)-sphere lying in \(T_{A_0r}(C)\) is \(\ll_{A_0}(r/s)^{3/2}\). To see this, take a lift of the core with real coordinate \(y_0(u)=A\cos u\), \(0\le A\le1\), parametrized by arclength after a phase shift. If \(q=(t,s\omega)\) is within \(A_0r\) of \(y\), choose the sign of \(y\) giving this distance. Since \(|q-1|\ll s\) and \(2(1-y_0)=|y-1|^2\),
\[
 |A\cos u-t|\ll_{A_0}r s .
\]
Here \(A\ge1/2\) for a nonempty set at large \(n\). On each half-period the preimage of an interval of length \(O(rs)\) has length \(O(\sqrt{rs})\), since a phase interval of length \(v\) on a monotone half-period has cosine range at least \(1-\cos v\). These arcs require \(O(\sqrt{s/r})\) balls of radius \(O(r)\). Each such ball captures an \(O((r/s)^2)\) fraction of the sphere in the imaginary coordinates, by the cap area on \(S^2\). This proves the fraction bound.

On a dyadic interval \(s\asymp S'\), there are \(O(1+\sqrt N (S')^2)\) trace values. Equations (2) and the fraction bound give at most
\[
 N^{o(1)}(1+\sqrt N (S')^2)(N^{-1}+N^{-1/2}S')(r/S')^{3/2}
 \ll N^{o(1)}\big(N^{-1}+N^{-1/2}r+(rs_0)^{3/2}\big).
\]
Here \((rs_0)^{3/2}=N^{-3/4}\le r^2\). There are \(O(\log N)\) intervals. Finally \(PD_{n,r}=(P\mu_n)*K_r\) since \(K_r\) is central. A ball of radius \(r\) meeting the tube is centered in \(T_{(A_0+1)r}(C)\), proving the second inequality. \(\square\)

[PROVED] For \(h=N^{-1/3}\) and every fixed \(1\le p\le\infty\),
\[
 \lim_{\substack{n\to\infty\\4\mid n}}\log_N\|PD_{n,h}\|_p
 =\left(\frac1{12}-\frac5{6p}\right)_+ .
 \tag{3}
\]

*Proof.* For positive even \(n\), the nonzero norm of \(2(R-w_0)\) in \(05\) implies \(d(1,[w])\gg N^{-1/4}\) throughout the shell. Thus \(s(t)\gg N^{-1/4}\gg h\). At an evaluation point of polar angle \(\rho\), a contributing trace satisfies \(|\rho-\arccos t|\ll h\). Consequently \(s(t)\asymp s=\sin\rho\) and \(|t-\cos\rho|\ll hs\). By trace spacing there are \(O(1+\sqrt N hs)\) choices. The fraction of a uniform \(t\)-sphere in the evaluation ball is \(O((h/s)^2)\) by the \(S^2\) cap area. From (2),
\[
 PD_{n,h}(g)
 \ll N^{o(1)}h^{-3}(1+\sqrt N hs)\,N^{-1/2}s\,(h/s)^2
 =N^{o(1)}O(1+N^{-1/6}/s)
\]
on its support, where \(s\gg N^{-1/4}\). This proves the upper exponent at \(p=\infty\) and bounds the density by \(N^{o(1)}\) when \(s\ge N^{-1/6}\).

For \(S'\le s\le 2S'\), \(N^{-1/4}\ll S'\le N^{-1/6}\), the contributing traces lie in a scalar interval of length \(O((S')^2)\). They number \(O(1+\sqrt N (S')^2)=O(\sqrt N (S')^2)\). Each trace contributes on a set of Haar mass \(O((S')^2 h)\) by the radial density. For fixed finite \(p\), the \(p\)-th power integral over this interval of \(s\) is at most
\[
 N^{o(1)}\sqrt N (S')^4 h (N^{-1/6}/S')^p
 =N^{(1-p)/6+o(1)}(S')^{4-p}.
\]
Its largest exponent over the dyadic intervals is at most \(\max(-1/2,p/12-5/6)\) by evaluating the two endpoints. Sum \(O(\log N)\) terms and use \(06\,(1)\) for the matching lower bound at \(4\mid n\). \(\square\)

[CONDITIONAL: Parzanchevski and Sarnak, Super-Golden-Gates for PU(2), (3.10)] Let \(P_v f(g)=\int_{H_v}f(gu)\,du\), \(H_v=\{\exp(tv):t\in\mathbb R\}/\{\pm1\}\), with \(du\) probability Haar measure. Then
\[
 \sup_{v\in S^2}\|P_v(I-P)D_{n,h}\|_2\ll(n+1)N^{-1/2}h^{-1}
 \qquad(0<h\le1/4).
\]
In particular at \(h=4N^{-3/8}\) the bound is \(N^{-1/8+o(1)}\).

*Proof.* Let \(L_\nu f=\nu*f\). The shell is left and right Clifford invariant, so \(L_{\mu_n}\) factors through the orthogonal projection onto left Clifford invariants. On their zero-mean subspace the normalized operator in (R) has norm \(O((n+1)N^{-1/2})\), dividing its counting operator by the number of Clifford cosets. Unitary translation preserves this bound for each conjugate of the operator, and integration preserves the upper bound for their average. The operator \(L_{\mu_n-P\mu_n}\) kills constants and commutes with \(P_v\). Since \(PK_h=K_h\),
\[
 P_v(I-P)D_{n,h}=L_{\mu_n-P\mu_n}(P_vK_h-1).
\]
On its support \(P_vK_h\ll h^{-2}\), since an \(h\)-ball cuts a great circle in an arc fraction \(O(h)\). Its integral equals one. Thus \(\|P_vK_h-1\|_2\ll h^{-1}\). \(\square\)
