[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(\bullet(\sqrt2)=-\sqrt2\), \(\mathfrak p=(5+2\sqrt2)R\), \(u=(1+\mathbf k)/\sqrt2\). For \(120\mid t\), put
\[
 N=2^t,\quad r=N^{1/4},\quad e=N^{-2/5},\quad H=N^{2/5},\quad
 m=N^{1/3},\quad h=H/m,\quad v=\lfloor\log N/(96\log17)\rfloor,\quad
 D=|R/\mathfrak p^v|=17^v\asymp N^{1/96},\qquad D_*=17^{\lfloor(\log_{17}N)/65\rfloor}.
\]
For each sufficiently large such \(t\) there exist \(x=x_t\in S^2\), \(g\in S^3\) with \(g\mathbf k\bar g=x\), and distinct \(q_j\in S^3(K)\), \(j\in\mathbb Z/H\mathbb Z\), with
\[
\begin{gathered}
 D_x(e)>N^{-21/100},\qquad |\pi(q_j)-x|<e,
 \qquad |s_g(q_j)-2\pi(j+1/2)/H|_{2\pi}<1/(10H),\\
 q_{j+H/8}=q_j u,\quad q_{j+H/8}^\bullet=q_j^\bullet u^5,\quad
 |\{\pi(q_j)\}|=H/8,\quad
 |r q_j|^2=|(r q_j)^\bullet|^2=N^{1/2},\\
 q_j\in R_{\mathfrak p}^4,\quad r q_j\notin(\tfrac12 R)^4 .
\end{gathered}                                                    \tag{1}
\]
Here \(s_g\) is the phase in the basis \((g,g\mathbf k)\), and \(\pi(q)=q\mathbf k\bar q\). There is \(g_0\in S^3(K)\cap R[1/2]^4\) of numerator and denominator size \(N^{O(1)}\) such that, for \(0\le j<H/8\) and \(0\le b<8\),
\[
 q_{j+bH/8}\equiv g_0u^b\pmod{\mathfrak p^vR_{\mathfrak p}},\qquad
 q_{j+bH/8}\in V_b=g_0\operatorname{span}_{\mathbb R}(1,\mathbf k,\mathbf j)u^b .
                                                                    \tag{2}
\]
Each of the \(m\) phase intervals starting at \(0\) contains \(h\) points in one residue class and one hyperplane \(V_b\). Its linear equation on the common-norm numerators has coefficients in \(R\) of size \(N^{O(1)}\) in both embeddings and does not vanish identically on the norm shell. Every affine plane contains at most \(24\) of the numerators. With \(s=|j-j'|_H\) the least cyclic index distance,
\[
\begin{aligned}
 1\le s\le 2h &\implies |q_j^\bullet-q_{j'}^\bullet|>10D_* N^{-41/600},\\
 1\le s\le H/2 &\implies |q_j-q_{j'}|\,|q_j^\bullet-q_{j'}^\bullet|>D N^{-1/2}.
\end{aligned}                                                       \tag{3}
\]

*Proof.* By the supplied D0.5 choose \(x\in D_t\) with \(D_x(e)\asymp N^{-2/15}\). Choose a signed parity-ball lift \(g=g_0\) above \(x\). Its common numerator norm at \(120\mid t\) is \(N^{1/2}\); hence \(g_0\in (2r)^{-1}R^4\), and both embeddings of \(2r g_0\) are \(O(r)\).

Put \(S= S^3\cap\operatorname{span}_{\mathbb R}(1,\mathbf k,\mathbf j)\) and \(\theta_j=2\pi(j+1/2)/H\). For \(0\le j<H/8\) the first target for \(q_j\) is \(g_0\exp(\mathbf k\theta_j)\). Choose its conjugate target \(z_j\) successively in the unit two-sphere \(g_0^\bullet S\), taking even and odd seed indices in two open patches of fixed positive area at mutual chord distance \(>1/2\), extending each chosen target by \(z_{j+bH/8}=z_j u^{5b}\). For every previously chosen index \(j'\), including its translates, with \(s=|j-j'|_H\), exclude a closed ball of radius \(10 D N^{-1/2}H/s\) about \(z_{j'}\); for \(s\le2h\) also exclude one of radius \(20D_* N^{-41/600}\). A chord ball of radius \(c<1\) cuts area \(O(c^2)\) from any unit great two-sphere, by comparison with a chord ball of radius \(2c\) centred on that two-sphere. The excluded area is
\[
 \ll D^2 N^{-1}H^2\sum_{s\ge1}s^{-2}+h D_*^2N^{-82/600}
 \ll N^{-43/240}+N^{-7/100+2/65}=o(1).
\]
Right multiplication by \(u^{5b}\) preserves the separations. The different translates of one seed have mutual second distance at least \(2\sin(\pi/8)\). Thus all inequalities persist on open neighbourhoods of the targets, omitting the chart pole \(-g_0^\bullet\).

For \(y=(y_1,y_2)\) set
\[
 Z(y)=\frac{1-y_1^2-y_2^2+2y_1\mathbf k+2y_2\mathbf j}{1+y_1^2+y_2^2}.
\]
The pairs \((y,y^\bullet)\) with \(y\in K^2\) integral at \(5,17\), \(y\equiv((j\bmod2)17^v,0)\bmod\mathfrak p^{v+1}\), \(y\equiv(j\bmod2,0)\bmod\mathfrak p^\bullet\), \(y\equiv(2,0)\bmod5\), are dense in \(\mathbb R^2\times\mathbb R^2\). Indeed take \(y=a/d'\) with \(d'\to\infty\), \(d'\equiv1\bmod(5\cdot17^{v+1})\), and \(a\) in any lift of the indicated residue coset modulo \(5\cdot17^{v+1} R^2\). The same proof permits arbitrary additional residues for \(y\) modulo any integer \(V\) prime to \(85\), using the Chinese remainder theorem and \(d'\equiv1\bmod(5\cdot17^{v+1}V)\). The two-embedding lattice has finite covering radius at fixed \(t,V\). Choose \(q_j=g_0Z(y)\) within \(N^{-3}\) of its first target and with \(q_j^\bullet\) in the specified second neighbourhood. In the first neighbourhood omit all preceding seed Hopf fibres and affine planes through triples of preceding seeds. Each intersects \(g_0 S\) in a closed subset of empty relative interior. Three distinct points on a sphere are noncollinear. Thus at most three seeds in each sector belong to any affine plane. Extension by \(u^b\) gives (2), with linear normal \(g_0\mathbf i u^b\); clear its denominators. At a prime above \(5\), \(1+y_1^2+y_2^2\) has positive valuation and \(2y_1\) is a unit. The maps given by multiplication by \(g_0,u,r\) have integral inverses there. This proves the nonintegrality in (1). Unit norm, \(u^\bullet=u^5\), the phase estimate and \(|q_j-q_{j'}|\ge 2s/H\) for large \(t\) give (1) and (3). \(\square\)

[PROVED] For (1)–(3), put \(B_{jj'}=\max(e,|s_g(q_j)-s_g(q_{j'})|_{2\pi})\). In a common coarse interval at any origin, the count of neighbours of any one point satisfying
\[
|q_j^\bullet-q_{j'}^\bullet|B_{jj'}^{2/3}\le D_* N^{-67/200}
\]
is exactly one. Every conjugate ball of radius \(D_* N^{-67/200}b^{-2/3}\), in a phase arc of length \(b\in[e,2\pi/m]\), contains at most one point. Indeed the cyclic index difference is at most \(h+1\), and \(D_*N^{-67/200}e^{-2/3}=D_*N^{-41/600}\). The diagonal has distance zero. \(\square\)

[PROVED] Write \(I_i=[2\pi i/m,2\pi(i+1)/m)\), let \(F\) be their equal subdivisions of length at most \(e\) as in the checked fourth-moment bound, and put \(M_t=8(12N-6)e^2/4\). For (1)–(3), \(A=H\), \(n_i=h\); the ordered retained pair count and all fixed positive fine-cell moments satisfy
\[
 \sum_F a_F^k=H\quad(k>0),\qquad
 \sum_i(n_i-A/m)^2=0,\qquad
 P=m h(h-1),\qquad
 P-\frac{2M_tA-M_t^2}{m}=\frac{(H-M_t)^2}{m}-H\sim N^{7/15}.
\]
Indeed adjacent phases are separated by more than \(e\), and (3) retains every distinct pair of a common interval for the D0.3 cutoff \(c_0N^{-67/200}\) at large \(t\). For every finite family of positive semidefinite kernels on the phase, Hopf image, residue or conjugate coordinate, their pointwise product on these data is positive semidefinite: tensor the Gram vectors. \(\square\)

[PROVED] In (1)–(3) one can simultaneously impose the following finite-level bounds. Put
\[
 \mathcal L=\{N^{1/50}\le n\le2N^{1/50}:n\equiv1\bmod170\},\quad
 L=|\mathcal L|,\quad G=\lfloor N^{1/25}\rfloor,\quad X_j=2r q_j .
\]
All \(X_j\) are integral at every prime dividing \(\prod_{n\in\mathcal L}n\). For arbitrary \(E_{i,n}\subset(R/nR)^4\) of size at most \(G\), define
\[
 T_i=\{j:s_g(q_j)\in I_i,\ \#\{n\in\mathcal L:X_j\bmod nR\in E_{i,n}\}\ge L/2\}.
\]
Then \(\sum_i|T_i|^2\ll N^{11/25+o(1)}\), \(\sum_i |T_i|\ll H N^{-1/75+o(1)}\), and each residue occurs at most \(39\) times per \((i,n)\). Put \(V=\operatorname{lcm}(\mathcal L)\), \(\mathcal P=\{\mathfrak l:\mathfrak l\mid17VR\}\) with \(\mathfrak l\) prime, and for distinct indices write
\[
 c^{(\mathcal P)}_{jj'}=\prod_{\mathfrak l\in\mathcal P}(\mathrm N\mathfrak l)^{\min_a v_{\mathfrak l}(X_{j,a}-X_{j',a})},\qquad
 \Lambda^{(\mathcal P)}_{jj'}
   =(m B_{jj'})^2|q_j^\bullet-q_{j'}^\bullet|^4/(c^{(\mathcal P)}_{jj'})^3.
\]
Uniformly in all selections \(E_{i,n}\),
\[
 \sum_i\#\{(j,j'):s_g(q_j),s_g(q_{j'})\in I_i,\quad j,j'\notin T_i,\quad
   B_{jj'}\asymp m^{-1},\quad |q_j^\bullet-q_{j'}^\bullet|\asymp1,\quad
   c^{(\mathcal P)}_{jj'}=D,\quad \Lambda^{(\mathcal P)}_{jj'}\gg N^{-1/32}\}
 \asymp N^{7/15}.                                                  \tag{4}
\]

*Proof.* For each seed choose independently the additional residue of \(y\) in (1)–(3), uniformly from
\[
 U_V=\{y\in(R/VR)^2:1+y_1^2+y_2^2\in(R/VR)^\times\}.
\]
For \(n\mid V\) its image is uniform in \(U_n\), by reduction at each prime power and the Chinese remainder theorem. For a prime ideal \(\mathfrak l\mid n\) of norm \(Q\), at most \(2Q\) pairs solve \(1+y_1^2+y_2^2=0\) modulo \(\mathfrak l\). Therefore
\[
 |U_n|\ge n^4\prod_{\mathfrak l\mid n}(1-2/\mathrm N\mathfrak l)\ge n^{4-o(1)} .
\]
Indeed each factor is at least \(1/3\), there are at most \(2\omega(n)\) factors, and \(\omega(n)!\le n\) implies \(\omega(n)=o(\log n)\). Every common bin is in one sector, so its distinct seeds have independent labels. On that sector the map \(y\mapsto 2r g_0 Z(y)u^b\) is injective modulo \(nR\): its linear factors are invertible and the two parameters of \(Z\) are recovered by dividing its \(\mathbf k,\mathbf j\) coordinates by \(1+\operatorname{Re}Z=2/(1+y_1^2+y_2^2)\). Thus two distinct labels in a bin coincide modulo \(nR\) with probability \(|U_n|^{-1}\).

Let \(b_{i,n,a}\) count the indices in \(I_i\) of residue \(a\) modulo \(nR\). By the collision probability,
\[
 \mathbb E\left[L^{-1}\sum_{n,i,a} b_{i,n,a}^2-H\right]
 \ll mh^2 N^{-4/50+o(1)}=o(H).
\]
Thus \(L^{-1}\sum b_{i,n,a}^2\le 2H\) with probability \(1-o(1)\). The probability of any common residue for \(40\) indices of any bin at any \(n\in\mathcal L\) is at most
\[
 Lm\binom h{40}\sup_{n\in\mathcal L}|U_n|^{-39}
 \le N^{1/50+1/3+40/15-156/50+o(1)}=o(1).
\]
For each opposite-parity pair from the first and last index quarters of a bin, its probability of different labels modulo every prime ideal dividing \(VR\) is
\[
 \prod_{\mathfrak l\mid VR}(1-|U_{\mathfrak l}|^{-1})
 \ \ge\prod_{k=3}^\infty\left(1-\frac1{k(k-2)}\right)^2>0 .
\]
Here \(U_{\mathfrak l}\) uses the same unit condition on \((R/\mathfrak l)^2\). The equality for the probability follows from CRT independence, and the inequality uses \(|U_{\mathfrak l}|\ge Q(Q-2)\), \(Q=\mathrm N\mathfrak l\ge p\) for \(\mathfrak l\mid p\), with at most two primes over \(p\). The product is positive by summability of \(1/[k(k-2)]\). There are \(\asymp mh^2\) such candidate pairs. Their expected surviving count is \(\gg mh^2\), and the two exceptional events of probability \(o(1)\) contribute \(o(mh^2)\) to this expectation. Choose an assignment outside both events with \(\gg mh^2\) survivors. For this assignment Cauchy–Schwarz gives
\[
 \sum_i |T_i|^2\le (4G/L)\sum_{n,i,a}b_{i,n,a}^2\ll GH,\qquad
 \sum_i |T_i|\le\sqrt{m\sum_i|T_i|^2}.
\]
The additional residues preserve both real approximations in (1)–(3).

For opposite parities in one bin, the first parameter difference has exact \(\mathfrak p\)-valuation \(v\) by its imposed value modulo \(\mathfrak p^{v+1}\), since \(v_{\mathfrak p}(17)=1\). The second parameter difference lies in \(\mathfrak p^{v+1}\). The map \(Z\) and its inverse on the chart have unit denominators at \(\mathfrak p\), so the minimum coordinate valuation of the difference is \(v\); the factors \(2r,g_0,u^b\) preserve it. Modulo \(\mathfrak p^\bullet\) the two parameter vectors are \((0,0)\) and \((1,0)\), giving distinct chart images with unit denominators. Hence every surviving pair has \(c^{(\mathcal P)}_{jj'}=D\). The two second patches yield distance \(\gg1\). The index quarters give \(mB_{jj'}\asymp1\), and at most \(2h\sum_i |T_i|=o(mh^2)\) pairs are lost over all bins. Now \(mh^2=N^{7/15}\), \(D^3\asymp N^{1/32}\). \(\square\)
