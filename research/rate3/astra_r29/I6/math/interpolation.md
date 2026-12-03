[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(Q_n=\{X\cdot X=n\}\), \(n\in K\) totally positive, \(V_D=K[X]_{\le D}/((X\cdot X-n)\cap K[X]_{\le D})\). For \(Z\subset Q_n(K)\), \(|Z|\le15\),
\[
 (D,M)=(67,34),\qquad
 \dim_K\{F\in V_D:\operatorname{ord}_z F\ge M\ (z\in Z)\}\ge34 .
\]

*Proof.* Monic division in \(X_4\) gives \(h_D=\binom{D+3}3+\binom{D+2}3\). At each \(z\), some \(z_i\ne0\); solving for \(X_i-z_i\) by homogeneous degree in the three remaining differences divides by \(2z_i\). Hence order \(m\) imposes at most \(\mu_m=\binom{m+2}3\) linear conditions. For \(D=2m-1\),
\[
 h_D-15\mu_m=\tfrac m6(m^2-33m-28),\qquad h_{67}-15\mu_{34}=34.\qquad\square
\]

[PROVED] For \(t=4s\ge4\), \(b=2^s\), \(n_t=b^2\), the full-affine-rank set \(Z_b=\{(\pm b,\pm b,\pm b,\pm b)\}\) consists of sixteen distinct integral doubled shell numerators of norm \(4n_t\). Over \(k=K\) and over every \(k=O/\mathfrak p\) with \(\mathfrak p\nmid2\),
\[
 \min\{D:\exists\,0\ne F\in V_D(Q_{4b^2}/k),\
                  F\in\mathfrak m_z^m\ (z\in Z_b\bmod k)\}=2m
 \qquad(m\ge1).
\]
For \(D<2m\), the order-\(<m\) jet evaluation has full column rank in each of these fields.

*Proof.* Each \(z/2\in O^4\subset\mathcal O\). Differences along the four edges from one vertex span \(k^4\), since \(2b\ne0\). Put \(U_i=X_i^2-b^2\) for \(1\le i\le3\). The shell ring has basis
\[
 X^e U^\alpha,\qquad e\in\{0,1\}^4,\quad \alpha\in\mathbb Z_{\ge0}^3 .
\]
Indeed over \(k[U_1,U_2,U_3]\) adjoin the four variables by the monic equations \(X_i^2=b^2+U_i\) for \(i\le3\), \(X_4^2=b^2-\sum_iU_i\); eliminating the \(U_i\) recovers the shell ring. With weights \(1\) on \(X_i\), \(2\) on \(U_i\), reduction preserves the upper bound on weight. Thus \(V_D\) has precisely the displayed basis elements with \(|e|+2|\alpha|\le D\). Modulo \(I=(U_1,U_2,U_3)\) each \(X_i^2=b^2\), and \(2b\) is a unit. Hence \(I=\bigcap_z\mathfrak m_z\) with the sixteen maximal ideals pairwise comaximal, so \(\bigcap_z\mathfrak m_z^m=I^m\). Freeness over \(k[U]\) gives the basis restriction \(|\alpha|\ge m\) for \(I^m\); \(U_1^m\ne0\) attains degree \(2m\). \(\square\)

[PROVED] Let \(t=4s\ge4\), \(N=2^t\), \(R=2b\). For arbitrary disjoint finite sets \(S_{=},S_0\) of odd prime ideals of \(O\) and integers \(k_{\mathfrak p}\ge1\), and \(k_2\ge1\), there is a set \(Z'\subset Q_{R^2}(K)\), \(|Z'|=16\), of affine rank four, with
\[
 \max_{z\in Z',\,\sigma=\pm}|z^\sigma/R-e_1|\le N^{-3/8},\qquad
 Z'\subset O_{\mathfrak p}^4\quad(\mathfrak p\in S_=\cup S_0),
\]
\[
 Z'\equiv Z_b\pmod{(\sqrt2)^{k_2}},\qquad Z'\equiv Z_b\pmod{\mathfrak p^{k_{\mathfrak p}}}\quad(\mathfrak p\in S_=),
 \qquad z\equiv-Re_1\pmod{\mathfrak p^{k_{\mathfrak p}}}\quad(z\in Z',\ \mathfrak p\in S_0).
\]
Its least section degree for common order \(m\) is \(2m\) for every \(m\ge1\), and \(Z'\cap O^4=\varnothing\).

*Proof.* Write the unit vertices as \((x,y)=z/R\), \(x=\pm1/2\), \(y\in\{\pm1/2\}^3\). On the projective unit quadric \(X^2+Y\cdot Y=T^2\), take the linear automorphism
\[
 [T:X:Y]\mapsto
 [(L^2+1)T+(L^2-1)X:(L^2-1)T+(L^2+1)X:2LY].
\]
It multiplies the defining form by \(4L^2\). Choose \(L\in O\) by the Chinese remainder theorem with \(L\equiv1\bmod\mathfrak p^{k_{\mathfrak p}}\) on \(S_=\) and \(L\equiv0\bmod\mathfrak p^{k_{\mathfrak p}+v_{\mathfrak p}(3)}\) on \(S_0\). Also impose \(L\equiv1\bmod(\sqrt2)^{k_2+8}\). Add a sufficiently large integer multiple of a positive integer in the product modulus. Both \(L^\sigma\) can thus be arbitrarily large. For \(B=L^2(1+x)+(1-x)\) write the rescaled affine images as \(z'=R(x',y')\), where
\[
 1-x'=2(1-x)/B,\qquad 1+x'=2L^2(1+x)/B,\qquad y'=2Ly/B.
\]
Thus \(|(x',y')^\sigma-e_1|=O(1/L^\sigma)\). Also \(B\equiv2\bmod\mathfrak p^{k_{\mathfrak p}}\) on \(S_=\). On \(S_0\), \(v_{\mathfrak p}(B)=v_{\mathfrak p}(1-x)\le v_{\mathfrak p}(3)\), giving the congruence to \(-Re_1\). At \(\pi=\sqrt2\), \(v_\pi(2)=2\), \(v_\pi(1\pm x)=-2\), \(v_\pi(B)=2\) since \(B=2+(L^2-1)(1+x)\). Now \(x^{\prime}-x=(L^2-1)(1-x^2)/B\) and \(y^{\prime}-y=(2L-B)y/B\) lie coordinatewise in \(\pi^{k_2}O_{(\pi)}\). Homogenization identifies the degree-\(\le D\) affine space of sections with homogeneous degree-\(D\) forms modulo the projective quadric equation. Dehomogenization at an image point multiplies the transformed section by a local unit. Thus for each \(D\) the transformation induces an isomorphism of the two section spaces preserving the order conditions. The projective span stays \(\mathbb P^4\), giving affine rank four. The preceding equality of least degrees applies. Finally take \(L^\sigma\) large enough that \(0<R(1-x')^\sigma<1\) at both places. Then \(0<|\mathrm N_{K/\mathbb Q}(R-z'_1)|<1\); hence \(z'_1\notin O\). \(\square\)
