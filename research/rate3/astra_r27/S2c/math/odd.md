[PROVED] Set \(F=\mathbb Q(\sqrt2)\), \(E=F(k)\), \(k^2=-1\), \(z=k\). Let \(C\) be the rotational Clifford group of order \(24\) and put \(B_{x,h}=\Pi_C\mathbf1_{B(x,h)}\) for chord distance on \(S^2\). For every nonzero odd integral ideal \(\mathfrak a\) of \(F\), define
\[
 q_{\mathfrak l}=\mathrm N\mathfrak l,\qquad
 D_{\mathfrak a}=\prod_{\mathfrak l^e\parallel\mathfrak a}
 (q_{\mathfrak l}+1)q_{\mathfrak l}^{e-1},\qquad
 k_{\mathfrak a}=
 \begin{cases}
 2^{\omega(\mathfrak a)},&\text{all }\mathfrak l\mid\mathfrak a\text{ split in }E/F,\\
 0,&\text{otherwise}.
 \end{cases}
\]
Then \(H_{\mathfrak a}1=D_{\mathfrak a}\) and, for every \(0<h<1/4\),
\[
 H_{\mathfrak a} B_{z,h}\ge k_{\mathfrak a} B_{z,h},\qquad
 8h\sqrt{\mathrm N\mathfrak a}<1
 \ \Longrightarrow\ 
 \langle B_{z,h},H_{\mathfrak a}B_{z,h}\rangle
 =k_{\mathfrak a}\|B_{z,h}\|_2^2.                                      \tag{1}
\]
*Proof.* The distance \(e\ge1\) sphere of the \((q+1)\)-regular tree has size \((q+1)q^{e-1}\). In the primitive numerator sum \(48^{-1}\sum_w\pi(R_w)\) of 24B L3, \(R_w z=z\iff w\in E\). By 24B B6, \(\mathcal O\cap E=\mathcal O_E=\mathbb Z[\zeta_8]\). Every ideal of \(\mathcal O_E\) of relative norm \(\mathfrak a=(m)\) has eight generators of reduced norm \(m\) for totally positive \(m\). Primitivity at \(\mathfrak l\) excludes \(w\in\mathfrak l\mathcal O_E\), since \(\mathfrak l\) is principal in \(F\) and \(\mathcal O\cap E=\mathcal O_E\). An inert factor has no primitive choice. For \(\mathfrak l^e=\mathfrak L^e\bar{\mathfrak L}^e\) after extension at a split prime, the primitive choices are \(\mathfrak L^e,\bar{\mathfrak L}^e\). The odd primes are unramified in \(E/F\) since the relative discriminant divides \((4)\). Thus precisely \(8k_{\mathfrak a}\) numerators fix \(z\). The bi-invariant numerator sum gives \(H_{\mathfrak a}B_{z,h}=48^{-1}\sum_w\mathbf1_{B(R_wz,h)}\). Each of the six points of \(Cz\) has weight \(k_{\mathfrak a}/6\) from exact coincidences, proving the inequality. If \(8h\sqrt{\mathrm N\mathfrak a}<1\), 24B B1 applied with \(k\) gives \(R_wz=z\) whenever \(|R_w z-z|\le2h\). Clifford invariance applies this at every point of \(Cz\), proving the equality. \(\square\)

[PROVED] For \(0<d\le1/10\), \(t\in\mathbb N\), \(J=2^{t/(5/2+d)}\), \(r=J^{-1}<1/4\), \(L=J^{d/4}\), take \(A,b,S_t\) of 24B L3–L5 with \(b>0\), \(m_r=r^2/4\), and
\[
 K_t(x)=\frac{\langle B_{x,2r},A^2S_t B_{z,r}\rangle}{bm_r}.
\]
For every odd \(\mathfrak a\) and every \(x\in S^2\), counting Hecke branches on \(C\backslash S^2\) with multiplicity,
\[
 \sum_{y\in H_{\mathfrak a}x}K_t(y)=(H_{\mathfrak a}K_t)(x)
 \ge k_{\mathfrak a}K_t(x),\qquad
 \max_{y\in H_{\mathfrak a}x}K_t(y)\ge \frac{k_{\mathfrak a}}{D_{\mathfrak a}}K_t(x).       \tag{2}
\]
*Proof.* Integration on chord caps commutes with rotations. On \(C\)-invariant functions all the indicated spherical Hecke operators commute and preserve nonnegativity. Hence \(H_{\mathfrak a}K_t(x)=\langle B_{x,2r},A^2S_t H_{\mathfrak a}B_{z,r}\rangle/(bm_r)\). Apply (1) and the branch degree \(D_{\mathfrak a}\). \(\square\)

[PROVED] For every \(Q\ge2\), let \(I_Q=\{\mathfrak a:\ (\mathfrak a,2)=1, \mathrm N\mathfrak a\le Q\}\). Then
\[
 \max_{\substack{c_{\mathfrak a}\ge0\\
        \sum_{I_Q}c_{\mathfrak a}^2D_{\mathfrak a}=1}}
 \sum_{I_Q}c_{\mathfrak a} k_{\mathfrak a}
 =\left(\sum_{I_Q}\frac{k_{\mathfrak a}^2}{D_{\mathfrak a}}\right)^{1/2}
 \asymp\log(2Q).                                                       \tag{3}
\]
On the restricted product of the local odd trees with root \(o=(o_{\mathfrak l})_{\mathfrak l}\), the denominator norm in (3) equals the counting-measure \(\ell^2\) norm of the corresponding row. There exists a single \(f\in\{0,1\}^{\prod'_{\mathfrak l}\mathcal T_{\mathfrak l}}\) with \(f(o)=1\), \(H_{\mathfrak a} f\ge k_{\mathfrak a} f\) everywhere and \(H_{\mathfrak a} f=k_{\mathfrak a} f\) on \(\{f=1\}\) for every odd \(\mathfrak a\).

*Proof.* Distinct distances in the product of trees have disjoint rows. Every nonzero entry of the primitive row is one. Cauchy–Schwarz gives equality at \(c_{\mathfrak a}\propto k_{\mathfrak a}/D_{\mathfrak a}\). Write \(B(\mathfrak a)=\#\{\mathfrak A\subseteq\mathcal O_E:\mathrm N_{E/F}\mathfrak A=\mathfrak a\}\). By 24B B6,
\[
 \sum_{I_Q}u(\mathfrak a)\asymp(\log(2Q))^2,\qquad
 u(\mathfrak a)=B(\mathfrak a)^2/\mathrm N\mathfrak a.
\]
The multiplicative \(v(\mathfrak a)=k_{\mathfrak a}^2/D_{\mathfrak a}\) satisfies \(0\le v\le u\). Put \(h(1)=1\) and \(h(\mathfrak l^e)=u(\mathfrak l^e)-v(\mathfrak l^e)\) for \(e\ge1\), extending multiplicatively. Then \(u\le v*h\) by positivity at each prime power. For \(q=\mathrm N\mathfrak l\) the difference at \(e=1\) is either zero or \(4/q-4/(q+1)\ll q^{-2}\). At \(e\ge2\) it is at most \((e+1)^2q^{-e}\). Thus \(\sum_{e\ge1}h(\mathfrak l^e)\ll q^{-2}\). Since at most two prime ideals lie over each rational prime, \(\sum_{(\mathfrak a,2)=1}h(\mathfrak a)<\infty\). Consequently \(\sum_{I_Q}u\le(\sum h)\sum_{I_Q}v\), proving (3). Choose in each split local tree a bi-infinite geodesic through its root, and in each inert tree the root singleton. Let \(f\) be the indicator of their restricted product. From a point in this product, a positive split distance has two choices in the product and a positive inert distance none. \(\square\)

[PROVED] For any finite nonempty set \(\mathcal P\) of distinct odd prime ideals let \(A=\sum_{\mathfrak l\in\mathcal P}H_{\mathfrak l}\), \(b=\sum_{\mathfrak l\in\mathcal P}(1+q_{\mathfrak l})\) and \(R_A=A^2-bI\). On nonnegative functions,
\[
 R_A A^2\ge(b-1)A^2,\qquad
 \frac{(R_AK_t)(x)}{b(b-1)}\ge\frac{K_t(x)}{b}
 \quad(x\in S^2) .                                                     \tag{4}
\]
For \(K_t\) in (4) use the same \(A,b\). On the product of the trees for \(\mathcal P\), with \(F_o=A^2\delta_o\),
\[
 \frac1b\le
 \frac{(R_A F_o)(o)}{b(b-1)F_o(o)}
 \le\frac{2}{b}.
\]
*Proof.* On the product of trees, \(R_A\) has zero diagonal and row entries \(c(o,v)\in\{0,1,2\}\). A nonreturning two-step path uses the same prime by a unique geodesic or two different primes in either order. Thus \(\sum_v c(o,v)=b(b-1)\) and \(b(b-1)\le(R_A^2)(o,o)=\sum_v c(o,v)^2\le2b(b-1)\). All other spherical coefficients of \(R_A^2\) are nonnegative. The same product formula holds in the spherical Hecke algebra by 24B L3. It gives \(R_A A^2=bR_A+R_A^2\ge(b-1)(R_A+bI)\). Commuting rotations with cap integration gives (4). Finally \(F_o(o)=b\) and \((R_A F_o)(o)= (R_A^2)(o,o)\). \(\square\)
