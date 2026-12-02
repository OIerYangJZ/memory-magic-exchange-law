[PROVED] **8.** Let \(R=\mathbb Z[\sqrt2]\), \(a^\bullet\) its conjugation, \(\mathsf n\mathfrak d=|R/\mathfrak d|\). For every nonzero ideal \(\mathfrak d\), residue \(b\bmod\mathfrak d\), and bounded rectangle \(I\times V\) with sides parallel to the two real embeddings,
\[
 \#\{z\in b+\mathfrak d:(z,z^\bullet)\in I\times V\}
 =\frac{|I||V|}{2\sqrt2\,\mathsf n\mathfrak d}
 +O\!\left(\log\!\left(2+\frac{|I||V|}{\mathsf n\mathfrak d}\right)\right).
                                                                    \tag{5}
\]
*Proof.* Translating and dividing by a generator of \(\mathfrak d\) reduces to \(R\) and divides the area by \(\mathsf n\mathfrak d\). The norm-Euclidean algorithm follows by rounding both rational coefficients, since \(|x^2-2y^2|\le1/2\) on \([-1/2,1/2]^2\). A power of the unit \(1+\sqrt2\) now scales the second side to length \(w\in[1,1+\sqrt2)\), preserving area \(A\). Write the second interval as \([c,c+w)\), the first of length \(V_1=A/w\). For \(z=a+b\sqrt2\), \(b\in\mathbb Z\), the row has \(a\in[c+b\sqrt2,c+w+b\sqrt2)\) and \(z\in[2b\sqrt2+c,2b\sqrt2+c+w)\). At most \(O(1)\) rows intersect the first interval without lying inside. There are \(V_1/(2\sqrt2)+O(1)\) complete rows, with consecutive \(b\). Each contributes \(\lfloor w\rfloor\) plus the indicator of a circle interval of length \(\{w\}\) along the rotation by \(\sqrt2\). For a convergent denominator \(q\) of \(\sqrt2\), a block of \(q\) consecutive iterates lies within \(1/q\) of the corresponding translated rational grid, point by point. Its count differs from \(q\{w\}\) by \(O(1)\). Since \(\sqrt2=[1;\overline{2}]\), the greedy expansion of the number of rows uses \(O(\log(2+A))\) such blocks. Endpoint conventions change at most four lattice points by injectivity of both embeddings. Null sides also follow by injectivity. \(\square\)

[PROVED] **9.** Write \(s=(\sqrt2)^t,\ N=2^t,\ \mathfrak p=(\sqrt2),\ t\ge2\). Let \(\chi\) be the quadratic ideal character of \(\mathbb Q(\sqrt2,i)/\mathbb Q(\sqrt2)\), zero at \(\mathfrak p\). For \(z\in R\), \(|z|,|z^\bullet|<s\), let \(\sigma_z\) be uniform probability on the circle \(p_3=z/s\). For \(D\ge1\) put
\[
 \lambda_D=\frac16\sum_{z}
 (4+4\mathbf1_{z\in\mathfrak p})\sigma_z
 \sum_{\substack{(\mathfrak d,\mathfrak p)=1,\ \mathsf n\mathfrak d\le D\\
                       z^2\equiv N\bmod\mathfrak d}}
       \chi(\mathfrak d),\qquad
 \rho(\mathfrak d)=\#\{b\bmod\mathfrak d:b^2\equiv N\bmod\mathfrak d\}.
\]
Then
\[
 \sup_{I\subset[-1,1]\ {\rm interval}}
 \left|\lambda_D\{p:p_3\in I\}
 -\frac{N|I|}{\sqrt2}\sum_{\substack{(\mathfrak d,\mathfrak p)=1\\\mathsf n\mathfrak d\le D}}
       \frac{\rho(\mathfrak d)\chi(\mathfrak d)}{\mathsf n\mathfrak d}\right|
 \ll_\epsilon D^{1+\epsilon}\log(2N).                              \tag{6}
\]
The full divisor sum is the true mass of each nonpolar latitude, spread uniformly on that latitude.
Indeed \(d=N-z^2\) is totally positive. By the relative norm formula in round 22, D1.1b–c, its signed-latitude point count is \((4+4\mathbf1_{z\in\mathfrak p})\sum_{\mathfrak d\mid(d)}\chi(\mathfrak d)\). The valuation of \(d\) is zero for \(z\notin\mathfrak p\) and at least two otherwise. For one root class of an odd \(\mathfrak d\), apply (5) with area \(2N|I|\), and again to its unique subclass divisible by \(\mathfrak p\), of index \(2\mathsf n\mathfrak d\), by the Chinese remainder theorem. Since \(2s\) is invertible, \(\rho(\mathfrak d)=2^{\omega(\mathfrak d)}\ll_\epsilon (\mathsf n\mathfrak d)^\epsilon\). There are \(O(D)\) ideals of norm \(\le D\), by balancing a generator with a unit into the box of sidelength \(O(\sqrt D)\) in both embeddings. Summation proves (6). \(\square\)

[PROVED] **10.** For a finite signed measure \(\lambda\) on \(S^2\) write
\[
 \mathcal E_J(\lambda;x)=\sum_{2\le j\le J,\ 2\mid j}
 (2j+1)\left|\int P_j(x\cdot p)\,d\lambda(p)\right|^2 .
\]
Uniformly for \(J\ge2\),
\[
 \sup_{x\in S^2}\sqrt{\mathcal E_J(\lambda_D;x)}
 \ll_\epsilon D^{1+\epsilon}\log(2N)\,J\sqrt{\log(2J)} .        \tag{7}
\]
*Proof.* By the Legendre product formula, the circle integral is \(P_j(x_3)P_j(z/s)\); thus the pole attains the supremum. For the third-coordinate marginal \(\nu\) of \(\lambda_D\), subtract \(\nu([-1,1])\,du/2\). The resulting measure \(\Delta\) has zero mass and by (6) interval discrepancy \(\le A\ll_\epsilon D^{1+\epsilon}\log(2N)\). For \(G(u)=\sum_{j} a_j\sqrt{2j+1}P_j(u)\), \(\sum |a_j|^2=1\), integration by parts gives \(|\int G\,d\Delta|\le A\int |G'|\). Legendre orthogonality and its differential equation give \(\|G\|_{L^2(du/2)}=1\), \(\int (1-u^2)|G'|^2du\le2J(J+1)\). On \(|u|\le1-J^{-2}\), Cauchy–Schwarz gives \(\int |G'|\ll J\sqrt{\log(2J)}\). On the two omitted intervals use \(\|G\|_\infty\le J+1\) and Markov's inequality \(\|G'\|_\infty\le J^2\|G\|_\infty\). Duality proves (7). \(\square\)

[PROVED] **11.** Set \(\mu=\frac16\sum_{p\in D_t}\delta_p\), \(q=2N-1\), and let \(\sigma\) be probability area. For \(D=N^{1/5}\) put
\[
 \nu_t=\mu-q\sigma-\big(\lambda_D-\lambda_D(S^2)\sigma\big).
\]
At \(J=N^{4/11}\) one has
\[
 \sup_{x\in S^2}\!
 \left|E_t(J;\hat z,x)-\mathcal E_J(\nu_t;x)\right|
 \le N^{157/110+o(1)}=o(N^{16/11}).                                \tag{8}
\]
Indeed \(\sqrt{\mathcal E_J(\mu;x)}\ll(1+t)\sqrt N J\) by round 24 C, K2's Ramanujan moment bound. Apply (7) and
\(\big|\|v\|^2-\|v-w\|^2\big|\le2\|v\|\|w\|+\|w\|^2\).
Here \(1/2+1/5+8/11=157/110<160/110\). Orthogonality removes both uniform measures exactly and \(\nu_t(S^2)=0\). Consequently
\[
 \sup_x\mathcal E_J(\nu_t;x)\le N^{16/11+o(1)}
 \ \Longleftrightarrow\ 
 \sup_x E_t(J;\hat z,x)\le N^{16/11+o(1)}
 \ \Longrightarrow\ (0,11/4)\subseteq\mathfrak R_2
\]
by round 24 C, C4. For the two pole controls in main.md, 4, the nonconstant moments at the pole are \(b_t(1+2P_j(0))/3\) at even \(j\). Thus \(\sqrt{\mathcal E_J(\mu^*;\hat z)}\gg_c\sqrt N J/(t+3)\) along \(8\mid t\), using \(P_{2k}(0)=(-1)^k4^{-k}\binom{2k}{k}\). Subtraction of the actual arithmetic \(\lambda_D\) has norm \(\le N^{1/5+o(1)}J\) and preserves this lower bound up to an absolute factor.

[PROVED] **12.** At the pole let \(J=N^\kappa\), \(\kappa\in\{1/3,2/5\}\), \(D=N^{(1-\kappa)/2-1/104}\), and \(\nu=\mu-\lambda_D\). Then
\[
 \left|\sqrt{\mathcal E_J(\nu;\hat z)}-\sqrt{E_t(J;\hat z,\hat z)}\right|
 \le (NJ)^{1/2}N^{-1/104+o(1)} .
\]
This follows from (7) and the reverse triangle inequality. In particular round 22, D1.4d gives
\[
 \mathrm{PC}(\kappa)\quad\Longleftrightarrow\quad
 \exists B,C\quad \mathcal E_J(\nu;\hat z)\le C NJ(1+t)^B .
\]
On every nonpolar latitude the marginal of \(\nu\) is exactly the complementary ideal-divisor sum \(\mathsf n\mathfrak d>D\) of 9, divided by six with its dyadic multiplicity. The two pole masses are each \(1/6\).
