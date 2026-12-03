[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(d=67,\ m=34,\ \mu=\binom{36}{3}=7140,\ B=d\mu=478380\). Let \(E\subset S^3\) be finite. Write \(V_b^{\mathbb R}=\mathbb R[X]_{\le b}/((X\cdot X-1)\cap\mathbb R[X]_{\le b})\). Then
\[
 \ker(V_B^{\mathbb R}\longrightarrow\mathbb R^E)=0
 \ \Longrightarrow\
 \exists\,Y\subset E,\quad |Y|=16,\quad
 \ker\!\left(V_{67}^{\mathbb R}\longrightarrow
       \bigoplus_{y\in Y}\mathcal O_{S^3,y}/\mathfrak m_y^{34}\right)=0 ,
 \tag{1}
\]
where \(S^3\) in the local rings denotes the real affine quadric. Sixteen is minimal.

*Proof.* Take \(Y_0=\{(\pm\tfrac12,\pm\tfrac12,\pm\tfrac12,\pm\tfrac12)\}\). Put \(U_i=X_i^2-\tfrac14\) for \(1\le i\le3\). Over \(\mathbb R[U_1,U_2,U_3]\) the shell ring has basis \(X^\beta,\ \beta\in\{0,1\}^4\), by the monic square relations, the fourth being \(X_4^2=\tfrac14-\sum_{i=1}^3 U_i\). Eliminating the \(U_i\) gives the shell ring, and the reductions preserve the degree bound with weights \((\deg X_i,\deg U_j)=(1,2)\). Modulo \(I=(U_1,U_2,U_3)\) all four squares equal \(1/4\), so the quotient is the product of the sixteen residue fields. Comaximality gives \(\bigcap_{y\in Y_0}\mathfrak m_y^{34}=I^{34}\), also after contracting the local conditions. The basis monomials \(U^\alpha X^\beta\) of \(I^{34}\) have \(|\alpha|\ge34\); none has weight \(\le67\).

Write \(H=\dim V_d^{\mathbb R}=\binom{d+3}{3}+\binom{d+2}{3}=107134\), using the monic basis with \(X_4\)-exponent at most one. For \(1\le i\le3\) put \(T_i=X_4\partial_i-X_i\partial_4\), and for \(|\nu|<m\) put \(T^\nu=T_1^{\nu_1}T_2^{\nu_2}T_3^{\nu_3}\). These tangent operators preserve the degree bound. At each \(y\in Y_0\), \(X_1,X_2,X_3\) are local coordinates and the principal term of \(T^\nu\) in that chart is \(X_4^{|\nu|}\partial^\nu\). Induction on order identifies their common vanishing with jet vanishing there.

For sixteen variable sites form the matrix with columns the monic basis, rows evaluation of \(T^\nu\) at each site. At \(Y_0\) an \(H\)-row minor \(P\) is nonzero by the calculation of \(I^{34}\). It has degree at most \(d\mu\) in the four coordinates of each site. Its class is a nonzero element of \((V_B^{\mathbb R})^{\otimes16}\). Under the premise of (1), tensoring the injective evaluation sixteen times is injective (tensor its linear left inverse). Hence \(P\) is nonzero on some tuple from \(E^{16}\). A section of order at least \(m\) at its sites has every indicated derivative zero, so it is zero. If the tuple had at most fifteen distinct sites its matrix would have rank \(\le15\mu=107100<H\). At any smooth point the order-\(<34\) jet space has dimension \(\mu\), by solving locally in a coordinate with nonzero partial derivative; thus even the full jet map at fifteen sites has a kernel of dimension at least \(34\). \(\square\)

[PROVED] Fix \(1/8<\eta<3/8\) and a phase partition of lengths \(\asymp N^{-3/8+\eta}\). For every sufficiently large \(t\), some packet of the fixed Hopf map \(q\mapsto q\mathbf k\bar q\) contains sixteen distinct doubled primitive shell numerators with injective \((67,34)\) jet evaluation over \(K\). For both Haar \(\mathrm{SO}(4)\) frames and Haar left translates of the based pole-fibre plane,
\[
 \mathbb E_{\Pi}\sum_{J:\ Z_J\ \mathrm{contains\ such\ a\ sixteen\!-\!point\ subset}} |Z_J|
 \gg N^{1/4}.
 \tag{2}
\]
For either frame law and each fixed \(J\) of the partition, the probability that \(Z_J\) contains such a subset and \(|Z_J|\gg N^{\eta-1/8}\) is at least \(N^{-o(1)}\).

*Proof.* Take \(B=478380\) in \(03\_\mathrm{rotated\_packets}\) (2), using \(02\mathrm b\_\mathrm{hopf\_pairs}\) for the left translates. On \(\mathcal D_J^c\) apply (1) to \(E=A_J\); lift the sixteen selected signed words by \(02\_\mathrm{pair\_count}\). Real scaling by \(2\sqrt{n_t^+}\) is an isomorphism of the real quadrics preserving degrees and orders. Extension from \(K\) under its first embedding preserves nonzero sections by the monic basis. Sum as in \(03\_\mathrm{rotated\_packets}\) (3). For the probability bound write \(T=|A_J|\), \(M=\lfloor N^{(\eta-1/8)/3}\rfloor\). The microbox counts \(T_i\) satisfy \(\mathbb E T_i^2\le N^{o(1)}\), so
\[
 \mathbb E T^2\le M^3\sum_i\mathbb E T_i^2\ll M^6 N^{o(1)}.
\]
For a sufficiently small fixed \(b>0\), (2) of \(03\_\mathrm{rotated\_packets}\) gives \(\mathbb E[T1_{\mathcal D_J^c}1_{T\ge bM^3}]\gg M^3\). Cauchy–Schwarz gives the asserted probability. \(\square\)

[PROVED] Fix \(0<\kappa<(\eta-1/8)/45\), and put \(u=\lfloor N^\kappa\rfloor\). In (2) one may require the same sixteen-point subset \(Y\subset Z_J\) to satisfy
\[
 \bigcap_{y\in Y}\ker\!\left(V_{2s-1}\longrightarrow
              \mathcal O_{Q_t,y}/\mathfrak m_y^{s}\right)=0
 \qquad(1\le s\le u).
\]
At \(\eta=37/160\) this holds for every fixed \(\kappa<17/7200\) with \(\kappa>0\).

*Proof.* At the cube \(Y_0\) the same filtered basis shows that \(I^s\) has least degree \(2s\) for every \(s\ge1\). For each \(s\le u\) use the minor construction of (1) in degree \(2s-1\) and order \(s\). The product of these minors is nonzero at \(Y_0\). Its degree in each site is at most
\[
 B_u=\sum_{s=1}^u(2s-1)\binom{s+2}{3}=O(u^5).
\]
Choose \(5\kappa<\beta<(\eta-1/8)/9\); then \(B_u\le N^\beta\) for all sufficiently large \(t\). Apply the degree-uniform estimate \(03\_\mathrm{rotated\_packets}\) (2) or its fixed-source version in \(02\mathrm b\_\mathrm{hopf\_pairs}\). Tensor injectivity at \(B_u\) gives a tuple on which every selected minor is nonzero. The factor for \(s=34\) forces its sites distinct when \(u\ge34\). Sum over the partition as in (2). \(\square\)
