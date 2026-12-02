[PROVED] Let \(X=X(\mathfrak m),\ V=NM,\ \mathcal O,\ C,\ x_*,\ \ell_x\) be as in \(\texttt{mixed.md}\) and \(\texttt{endpoint.md}\), with \(C\) the rotational Clifford group. For \(\alpha,\beta\in X\) retain the ideal
\[
 \mathfrak c_{\alpha\beta}=\operatorname{cont}_{\mathcal O}(\bar\alpha\beta),\qquad
 T_{\mathfrak c}={\rm N}((n)/\mathfrak c).
\]
For all large \(t\) there are probabilities \(\mu_\alpha\) on \(S^2\times S^2\), each uniform on a multiset of at most \(2|C|^2\) points, invariant under \(C\times C\) and interchange of the factors. Put \(\mu_{\mathfrak m}=\sum_{\alpha\in X}\mu_\alpha\). Simultaneously for all entries of \(\mathcal I\),
\[
 \begin{split}
 &\mu_{\mathfrak m}(B(u,h)\times B(v,s))
       \ll \log J+VhsD_{u,v}(h,s)
          &&(u,v\in S^2,\ 0<h,s\le1),\\
 &\sum_{\substack{\beta\in X\\\mathfrak c_{\alpha\beta}=\mathfrak c}}
 \mu_\beta\{(u',v'):|u'-u|\le h,\ |v'-v|^2\in I\}
       \ll\log J+T_{\mathfrak c}^2h^2 |I|
          &&\left(\begin{array}{l}
                \alpha\in X,\ (u,v)\in\operatorname{supp}\mu_\alpha,\\
                0<h\le2,\ I\subset[0,4]\text{ an interval}
                \end{array}\right).
 \end{split}
 \tag{1}
\]
With \(\mathcal K_\mu(x)=(48b)^{-1}\sum_{\mathfrak m}c_{\mathfrak m}\int\ell_x(u)\,d\mu_{\mathfrak m}(u,v)\),
\[
 \mathcal K_\mu(x_*)\asymp\sup_x\mathcal K_\mu(x)
       \asymp J^{1+3d/2} .
 \tag{2}
\]
In records \((\alpha,u,v)\), the true angular assignment is \(\mu_\alpha^{\rm arith}=\delta_{(y_1(\alpha),y_2(\alpha))}\).

*Proof.* Write \(X^+=X\setminus\mathfrak P\mathcal O\), \(X^-=X\cap\mathfrak P\mathcal O\). For a divisor \(\mathfrak c\mid(n)\), put \(j_{\mathfrak l}=v_{\mathfrak l}((n)/\mathfrak c)\). The local tree distance between \(\alpha o_{\mathfrak l}\) and \(\beta o_{\mathfrak l}\) is \(2j_{\mathfrak l}\) at content \(\mathfrak c\): the smaller elementary divisor valuation of \(\bar\alpha\beta\) is \(v_{\mathfrak l}(\mathfrak c)\), and the two valuations sum to \(2v_{\mathfrak l}(n)\).
The tuple of vertices determines \(\beta\in X\) with multiplicity at most \(48\). Indeed equal tuples at fixed norm give a quotient of determinant one locally homothetic to an invertible integral matrix, hence integral with integral inverse at every place. There are \(48\) norm-one units. In a tree of degree \(q+1\) the sphere of radius \(2j\) has size \(\le(1+1/q)q^{2j}\). For two endpoints of equal root depth and at distance \(2j\), their last common ancestor lies \(j\) edges above either endpoint, giving at most \((1+1/q)q^j\) choices given one endpoint. On \(X^+\) all root depths are the valuations of \((n)\), by primitivity at the dyadic and odd primes. There are at most three relevant primes. Consequently
\[
 \#\{\beta\in X:\mathfrak c_{\alpha\beta}=\mathfrak c\}\ll T_{\mathfrak c}^2,\qquad
 \#\{\beta\in X^+:\mathfrak c_{\alpha\beta}=\mathfrak c\}\ll T_{\mathfrak c}
 \quad(\alpha\in X^+)
 \tag{3}
\]
with the first inequality for every \(\alpha\in X\). The dyadic sphere size \(3\cdot2^{t-1}\) and parity-ball size \(2^{t+1}-1\) give \(|X^+|\asymp |X|\asymp V\).

Let \(q_t=2N-1,\ \eta=J^{1+3d/2}/(q_tb)\), so \(J^{-3/2}\ll\eta\ll J^{-3/2+d/2}\ll J^{-4/3}\) by \(1\le b\ll L^2\). Let \(\omega=|C|^{-1}\sum_{g\in C}\mathbf1_{B(gx_*,r)}\sigma/m_r\), and let \(\sigma_0\) be probability area restricted and renormalized on
\[
 S^2\setminus\bigcup_{g\in C,\,\pm} B(\pm gx_*,\delta)
\]
for a fixed \(\delta>0\) sufficiently small that the complement has area at least \(1/2\). Independently for each label choose \(P_\alpha\) from the laws
\[
 \Lambda^-=\sigma_0\otimes\sigma_0,\qquad
 \Lambda^+=(1-\eta)\sigma\otimes\sigma+
                  \tfrac12\eta(\omega\otimes\sigma+\sigma\otimes\omega)
 \qquad (\alpha\in X^-,X^+\ \text{respectively}).
 \tag{4}
\]
Take \(\mu_\alpha\) uniform over the transforms of \(P_\alpha\) by the group \(\mathcal G=(C\times C)\rtimes\mathfrak S_2\). Both laws are invariant under \(\mathcal G\), with densities relative to \(\sigma\otimes\sigma\) of order \(O(J^{2/3})\).
Each product-cap probability is \(O(hsD_{u,v}(h,s))\). Indeed \(H(a)\ge1\) gives this for bounded densities. For \(w=gx_*\) the signed coordinate permutation \(g\) preserves \(D_w(r)=D_{x_*}(r)\gg r^{1/3}\) by (1) of \(\texttt{local.md}\). If \(B(u,h)\) meets \(B(w,r)\), then \(r+|e\times w|\le3\max(1,r/h)(h+|e\times u|)\) for any unit axis \(e\). Thus
\[
 hD_u(h)\gg\min(1,h^2/r^2)\,rD_w(r)
       \gg\eta\min(1,h^2/r^2),\qquad D_{u,v}(h,s)\ge sD_u(h).
\]
This bounds the \(\eta\,\omega\otimes\sigma\) term since the cap of radius \(h\) takes at most the fraction \(\min(1,h^2/r^2)\) of the area in the \(r\)-cap. Interchanging embeddings permutes \(R^3\), giving the same bound for the other term.

Fix \(\alpha\) and condition on \(P_\alpha\). Let \((u,v)\in\mathcal G P_\alpha\), \(G=B(u,h)\times\{v':|v'-v|^2\in I\}\).
The area of the second set is \(|I|/4\). For \(\beta\in X^-\) the probability of \(G\) is \(O(h^2|I|)\). For \(\alpha,\beta\in X^+\) it is both \(O(J^{2/3}h^2|I|)\) and \(O(h^2|I|+\eta)\) when \(\beta\ne\alpha\). Multiply by \(O(T_{\mathfrak c})\) from (3), using the former bound for \(T_{\mathfrak c}\ge J^{2/3}\) and the latter for \(T_{\mathfrak c}<J^{2/3}\).
For \(\alpha\in X^-,\,\beta\in X^+\), the first coordinate of \(\omega\otimes\sigma\) costs \(O_\delta(h^2)\), since a nonempty intersection with \(B(w,r)\) requires \(h\ge\delta-r\). For the term \(\sigma\otimes\omega\), write \(\lambda=v\cdot v'\), \(\varphi=\arg P_{v^\perp}v'\), so \(4\pi\,d\sigma=d\lambda\,d\varphi\). Within \(B(w,r)\) one has \(|v'\times v|\gg_\delta1\). The projection of this cap onto the unit azimuth circle has length \(O_\delta(r)\) by normalization of its perpendicular component. Hence
\[
 \omega\{v':|v'-v|^2\in I\}\ll_\delta |I|/r,\qquad
 \eta/r\le1 .
\]
The probability of \(G\) is \(O_\delta(h^2|I|)\). By (3) the total conditional expectation, including the anchor with weight at most one, is \(O(1+T_{\mathfrak c}^2h^2|I|)\).

For independent Bernoulli variables of sum \(Z\), \(\mathbb E e^Z\le\exp((e-1)\mathbb EZ)\). Thus a polynomial number of tests simultaneously have \(Z\le(e-1)\mathbb EZ+O(\log J)\) with probability \(1-o(1)\), by Markov's inequality and summation of \(J^{-A}\) for large fixed \(A\). Apply this also conditionally on each anchor, with the others independent, and separately for each of the finitely many transforms of the samples.
For the anchored tests take a mesh of step at most \(J^{-12}\) for \(h\) and the endpoints of \(I\), rounding outwards. Since \(T_{\mathfrak c}\le V\ll J^{53/20}\), rounding changes \(T_{\mathfrak c}^2h^2|I|\) by \(O(1)\). All anchors, contents and shells give only polynomially many tests.
For product caps take, in addition, chord-\(J^{-12}\) nets of both spheres of size \(O(J^{24})\) by area packing. If \(h,s\ge J^{-6}\), enlarge the radii by at most \(4J^{-12}\) to cover the original caps at net centers. For any direction \(a\) each enlarged \(h_i+|a_i\times x_i|/|a_i|\) is at most a constant times its original value, by the centre displacement bound. The cap expectation estimate applies also up to radius \(1+4J^{-12}\) by the same proof. For a radius below \(J^{-6}\), a single marginal net cap of radius \(2J^{-6}\) has expected occupancy \(O(VJ^{2/3}J^{-12})\).
These tests prove (1). Net caps of radius \(4r\) in the first sphere have expected occupancy \(O(V(r^2+\eta))\) and their counts are \(O(V\eta+\log J)\); use a chord-\(r\) net here.

At \(x_*\), the samples from \(X^+\) with first coordinate in \(B(x_*,r)\) have expectation \(\gg V\eta\), independently, and variance at most their expectation. Chebyshev's inequality gives at least half this expectation except with probability \(O((V\eta)^{-1})\). The sum of these probabilities over \(O(1+L^2)\) entries tends to zero since \(V\eta\gg J^{1+d}\). Each such sample contributes at least \(1/|\mathcal G|\) after symmetrization. Fix a realization satisfying all the estimates. By (1) of \(\texttt{mixed.md}\), \(\ell_{x_*}=1\) on \(B(x_*,r)\), and \(\sum_{\mathfrak m}c_{\mathfrak m}\#X(\mathfrak m)=48q_t b^2\), \(q_t=2N-1\). The last two cap counts prove (2). \(\square\)
