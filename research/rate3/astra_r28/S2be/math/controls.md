[PROVED] Let \(F=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(\sigma_1,\sigma_2:F\hookrightarrow\mathbb R\), \(k=ij\), \(n=n_tm\gg0\), \(n_s=\sigma_s(n)\). For the order \(\mathcal O\) of S2b put
\[
 y_s(\gamma)=\sigma_s(\gamma)k\sigma_s(\gamma)^{-1},\qquad
 \mathcal G_n=\{(u,v)\in S^2\times S^2:
 (4n_1u,4n_2v)=(\sigma_1Y,\sigma_2Y)\ \text{for some }Y\in R^3\}.
\]
Then
\[
 \operatorname{nrd}\gamma=n,\quad\gamma\in\mathcal O
 \quad\Longrightarrow\quad
 (y_1(\gamma),y_2(\gamma))\in\mathcal G_n .
\]
For the randomized records \(\mu_\alpha\) in S2b, model (4), put
\[
 E_t=\bigcap_{\mathfrak m,\alpha}
 \{\operatorname{supp}\mu_\alpha\cap\mathcal G_{n_tm}=\varnothing\},\qquad
 B_t=\{\text{S2b model inequalities (1) and (2) hold}\}.
\]
Then \(\Pr(E_t)=1\), \(\Pr(B_t\cap E_t)=\Pr(B_t)=1-o(1)\). In particular the model's \(\mathcal K_\mu(x_*)\asymp J^{1+3d/2}\) at \(x_*\in\mathcal U_t\) is compatible with avoidance of \(\mathcal G_{n_tm}\) by every record.

*Proof.* The displayed order basis \(1,(1+i)/\sqrt2,(1+j)/\sqrt2,(1+i+j+k)/2\) gives \(2\gamma\in R^4\). Thus
\[
 Y=(2\gamma)k\overline{(2\gamma)}\in R^3,\qquad
 \sigma_sY=4n_s y_s(\gamma).
\]
Each \(\mathcal G_n\) is countable. Each sampling law in (4) is absolutely continuous with respect to product area, including area restricted to spherical caps. The Clifford actions and the interchange of factors preserve product area. The union of the inverse images of \(\mathcal G_n\) under these finitely many transformations has product area zero. The number of shells and labels is finite at each \(t\). The simultaneous concentration bounds in S2b, model (1)–(4), give \(\Pr(B_t)=1-o(1)\), and S2b, local (3), gives \(x_*\in\mathcal U_t\). \(\square\)

[PROVED] For \(8\mid t\), \(N=2^t\), \(n_t=2^{t/2}\), the dyadic pole fibre satisfies
\[
 \#\{\gamma\in\mathcal O:\operatorname{nrd}\gamma=n_t,\ y_1(\gamma)=k\}\le8 .
\]
In the fixed-source normalization of D0.4a the two controls satisfy
\[
 \nu_{t,\widetilde A=2I}(\{k\})=\sqrt N,\qquad
 \nu_{t,\rho_t}(\{k\})=1+\frac{3u\sqrt N}{t+3}\quad(0<u<1).
\]
Consequently neither sequence of pole masses is bounded by a fixed constant times the cardinality of the integral pole fibre.
For \(e=N^{-2/5}\) their pole-cap masses exceed the upper bound in (1) of \(\mathrm{mixed.md}\). For any positive lift of either control to the unit quaternion sphere, with fine phase masses \(b_I\) above \(B(k,e)\),
\[
 \sum_I b_I^4\gg_u N^{4/5}/(t+3)^4 .
\]

*Proof.* Commutation with \(k\) in the first embedding implies commutation over \(F\), hence \(2\gamma=(A+B\sqrt2)+(C+D\sqrt2)k\) with integral \(A,B,C,D\). With \(K=t/2+2\),
\[
 AB+CD=0,\qquad A^2+C^2+2(B^2+D^2)=2^K .
\]
Suppose \((A,C)=g(P,Q)\ne(0,0)\), \(g>0\), \(\gcd(P,Q)=1\). Then \((B,D)=h(-Q,P)\) and
\[
 (P^2+Q^2)(g^2+2h^2)=2^K .
\]
Divide \((g,h)\) by its common power of two to obtain \((G,H)\), \(G>0\), with \(G^2+2H^2\) a power of two. For \(G\) odd this value is \(1\), so \(H=0\). For \(G\) even, \(H\) is odd, and the value is \(2\bmod4\), hence equals \(2\), contrary to \(G>0\). Thus either \((B,D)=0\) or \((A,C)=0\). The remaining pair has squared length \(2^K\) or \(2^{K-1}\), respectively. The equation \(p^2+q^2=2^j\) has four solutions for \(j=0,1\). For \(j\ge2\) reduction modulo four forces \(2\mid p,q\) and reduces \(j\) by two.

For the controls, D0.4a gives \(\nu_{t,\lambda}=6(2N-1-\lambda)\sigma+\lambda\sum_{y\in\{\pm i,\pm j,\pm k\}}\delta_y\) with the displayed \(\lambda\)'s. Since \(\sigma(\{k\})=0\), their pole masses equal \(\lambda\gg_u \sqrt N/(t+3)\). This exceeds \(N^{2/5-1/1280+o(1)}\). With \(\#I\asymp N^{2/5}\), Hölder gives \(\sum_I b_I^4\ge (\#I)^{-3}(\sum_I b_I)^4\ge(\#I)^{-3}\lambda^4\). \(\square\)
