[PROVED] Let \(X_t\subset S^3\) be the signed exact-word lifts of \(02\_\mathrm{pair\_count}\), \(N=2^t,\ t\ge1\). Regard \(S^3\) as the unit quaternions. Put \(\Pi_{\mathbf k}=\operatorname{span}_{\mathbb R}(1,\mathbf k)\), \(P_\perp=P_{\Pi_{\mathbf k}^\perp}\). Uniformly for \(0<l\le L\le1/4\),
\[
 \#\{(a,b)\in X_t^2:|\bar a b-1|\le L,\ |P_\perp(\bar a b)|\le l\}
 \ll 2^{O(t/\log(t+2))}(N+N^2Ll^2).
 \tag{1}
\]

*Proof.* For \(|\bar a b-1|\le4l\), the chordal pair bound of \(02\_\mathrm{pair\_count}\) gives \(O(N+2^{O(t/\log(t+2))}N^2l^3)\). For the rest use annuli \(r\le|\bar a b-1|<2r\) with \(r=4l\,2^j,\ j\ge0,\ r\le L\), retaining \(|\bar a b-1|\le L\). Write \(H=\bar a b\) and \(g=[H]\). By the tree count in \(02\_\mathrm{pair\_count}\), \(g\) has cost \(2s,\ 0\le s\le t\), and each \(g\) has at most \(O(2^{t-s})\) ordered pairs of projective preimages of cost \(t\). Each such pair admits at most four sign choices in \(X_t^2\). The \(s=0\) contribution over all annuli is \(O(N)\), since there are 24 projective Cliffords. For \(s\ge1\), \(\Re H\ge1-L^2/2>0\), so the sign of \(H\) is determined by \(g\).

Put \(R=(\sqrt2)^s\in A=\mathbb Z[\sqrt2]\), and choose \(w\) of norm \(R^2=n_{2s}\) with \(H=w^+/R^+\), \(2w\in A^4\). Write \(w_{\mathbf k}\) for its \(\mathbf k\)-coefficient. For \(d=|H-1|\),
\[
 2(1-\Re H)=d^2,\qquad
 |H_{\mathbf k}|^2=d^2(1-d^2/4)-|P_\perp H|^2
 \ge r^2(1-1/64-1/16) .
\]
The nonzero trace difference \(b_0=2(R-w_0)\in A\) satisfies \(0<b_0^+<4R^+r^2,\ |b_0^-|\le4R^+\). The integer norm gives \((R^+)^2r^2\ge1/16\) whenever the annulus is occupied. Distinct elements of \(A\) in a two-place rectangle with conjugate diameter \(D'>0\) have first-place spacing at least \(1/D'\). Thus there are \(O(1+(R^+)^2r^2)\) trace differences.

For fixed \(b_0\), set \(S=\sqrt{(R^+)^2-(w_0^+)^2}\). Then
\[
 0\le S-|w_{\mathbf k}^+|
 =\frac{|P_\perp w^+|^2}{S+|w_{\mathbf k}^+|}
 \le \frac{2R^+l^2}{r}.
\]
Since \(|2w_{\mathbf k}^-|\le2R^+\), the same spacing gives \(O(1+(R^+)^2l^2/r)\) possibilities for \(2w_{\mathbf k}\) on the two sign intervals. At fixed \(w_0,w_{\mathbf k}\) the numerators lie in an affine two-plane, with \(2^{O(s/\log(s+2))}\) points by E5. Since \((R^+)^2=2^s\), the number of \(g\) for this \(s,r\) is
\[
 \ll 2^{O(s/\log(s+2))}
          (2^s r^2+2^{2s}r l^2).
\]
Multiply by \(O(2^{t-s})\), sum \(\sum_r r^2\ll L^2,\ \sum_r r\ll L\), then sum over \(s\). This proves (1). \(\square\)

[PROVED] Use \(e=N^{-3/8},\ \lambda=N^{-3/8+\eta},\
 1/8<\eta<3/8,\ M=\lfloor(N\lambda e^2)^{1/3}\rfloor,\ 
 L=\lambda/M,\ l=e/M,\ V=Ll^2\).
In \(03\_\mathrm{rotated\_packets}\), order the chart coordinates as \((1,\mathbf k,\mathbf i,\mathbf j)\) and replace the random rotation by \(q\mapsto Gq\), \(G\) Haar on \(S^3\). For each chart grid box \(B_i\), phase interval \(J\) of length \(\asymp\lambda\), and simple evaluation degree \(B\ge1\), the quantities of that construction satisfy
\[
 \mathbb E_G |X_t\cap G B_i|^2\ll N^{o(1)},\qquad
 \mathbb E_G T_J\asymp M^3,\qquad
 \mathbb E_G[T_J1_{\mathcal D_J}]\ll B^{3/2}M^{5/2} N^{o(1)}.
 \tag{2}
\]
The last bound is \(o(M^3)\) uniformly for \(B\le N^\beta\), \(\beta<(\eta-1/8)/9\). For every fixed \(d,m\ge1\) and every based phase partition of the indicated lengths,
\[
 \sup_{G\in S^3}
 \sum_{J\in\mathcal P_{\eta,d,m}(t,G\Pi_{\mathbf k})}|Z_J|
 \gg N^{1/4},\qquad
 (G\Pi_{\mathbf k})\cap S^3=\{q:q\mathbf k\bar q=G\mathbf k\bar G\}.
 \tag{3}
\]

*Proof.* For \(q,q'\in B_i\) the chart estimates in \(03\_\mathrm{rotated\_packets}\) give
\[
 |q'-q|\ll L,\qquad |P_\perp(q'-q)|\ll l,\qquad |P_\perp q|\ll e .
\]
The algebra \(\Pi_{\mathbf k}\) preserves \(\Pi_{\mathbf k}\) and \(\Pi_{\mathbf k}^\perp\) under left multiplication. Decompose \(\bar q\) into its components in these two spaces. By multiplicativity of the quaternion norm,
\[
 |P_\perp(\bar q q')|=|P_\perp(\bar q(q'-q))|
 \le |P_\perp(q'-q)|+|P_\perp q|\,|q'-q|
 \ll l+eL\ll l,\qquad |\bar q q'-1|=|q'-q|\ll L ,
\]
since \(eL=\lambda l\). Thus if \(a,b\in G B_i\), \(\bar a b\) satisfies the two bounds in (1) with \(L,l\) multiplied by a common fixed constant. For large \(t\) this longitudinal bound is \(\le1/4\). For each ordered pair the probability of simultaneous membership is at most \(\mathbb P(a\in G B_i)\asymp V\) by Haar invariance and the chart Jacobian. Consequently the second moment is \(\ll NVN^{o(1)}+N^{2+o(1)}V^2\ll N^{o(1)}\).

Left multiplication by \(\exp(\mathbf k\theta)\) shifts the phase of \(\Pi_{\mathbf k}\) by \(\theta\) and preserves the transverse radius. Right invariance of the Haar law of \(G\) therefore reduces every \(J\) to the chart centered at phase zero. The packet has area \(\asymp\lambda e^2\), giving \(\mathbb E T_J\asymp N\lambda e^2\). On \(\mathcal D_J\), the degree-\(2B\) polynomial obtained by stereographic substitution in \(03\_\mathrm{rotated\_packets}\) meets \(O(B^3 M^2)\) grid boxes by its grid lemma. The substitution applies since left multiplication by \(G\) is orthogonal. Cauchy–Schwarz gives \(T_J^2 1_{\mathcal D_J}\ll B^3 M^2\sum_i|X_t\cap G B_i|^2\) in the centered chart. Integrating the second moment and taking square roots proves (2). Dividing by \(M^3\) gives \(O(N^{3\beta/2-(\eta-1/8)/6+o(1)})\).

Take \(B=d\). On \(\mathcal D_J^c\), injective real simple evaluation gives full affine rank and zero \(K\)-kernel for order \(m\) on \(Z_J\), by the scalar substitution \(z=2\sqrt{n_t^+}\,q\) of \(03\_\mathrm{rotated\_packets}\). Sum \(\mathbb E[T_J1_{\mathcal D_J^c}]\gg N\lambda e^2\) over \(\asymp\lambda^{-1}\) intervals to get (3). Finally \(q\mathbf k\bar q=G\mathbf k\bar G\) is equivalent to \(\bar Gq\) commuting with \(\mathbf k\), equivalently to \(\bar Gq\in\Pi_{\mathbf k}\). \(\square\)
