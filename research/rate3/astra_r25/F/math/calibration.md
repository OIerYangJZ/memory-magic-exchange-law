[PROVED] Let \(J=2^{5t/13},\ M=\lfloor J\rfloor,\ b=1+\lfloor M(1/\sqrt3+1/J)\rfloor,\ m=1+\lfloor M/8\rfloor,\ 8\le t\le30\). For \(0\le j<b\), set
\[
 A_j=\{p\in D_t:j\le Mp_3<j+1\},\quad
 \nu_j=\sum_{p\in A_j}\delta_{\arg(p_1+i p_2)},\quad
 K_m(u)=m^{-2}\left|\sum_{d=0}^{m-1}e^{8idu}\right|^2.
\]
For any positive measure \(\nu\) on the circle set
\[
 B(\nu)=\nu(\mathbb T),\quad
 F(\nu)_r=\sqrt{2(1-r/m)/m}\int e^{8ir\phi}\,d\nu(\phi)\quad(1\le r<m).
\]
For \(\nu_j=\sum_c\nu_{jc}\), put
\[
 V_j=\|F(\nu_j)\|^2,\quad
 P_j=\sum_c\|F(\nu_{jc})\|^2,\quad
 D_j=m^{-1}\sum_c B(\nu_{jc})^2,\quad X_j=V_j-P_j.
\]
Then
\[
 P_j=\sum_c\iint K_m(\phi-\psi)\,d\nu_{jc}(\phi)d\nu_{jc}(\psi)-D_j,
\quad
 X_j=\sum_{c\ne d}\iint (K_m(\phi-\psi)-1/m)\,d\nu_{jc}(\phi)d\nu_{jd}(\psi).
\]
Indeed expand \(K_m(u)=m^{-1}\sum_{|r|<m}(1-|r|/m)e^{8iru}\).

[PROVED] Write \(s=\sqrt2,\ R=\mathbb Z[s]\). For the latitude partition take \(\nu^{\rm lat}_{jkc}\) to be the restriction of \(\nu_j\) by the state condition \(s^t p_3\equiv c\pmod {s^k R}\) before projection to the circle. For \(a+bs\in R\), its label in \(\{0,\ldots,2^k-1\}\) is
\[
 \sum_{i=0}^{k-1} 2^i\left(\left\lfloor\frac{a\mathbf1_{2\mid i}+b\mathbf1_{2\nmid i}}{2^{\lfloor i/2\rfloor}}\right\rfloor\bmod 2\right).
\]
Indeed \(s^kR=2^{\lceil k/2\rceil}\mathbb Z+s2^{\lfloor k/2\rfloor}\mathbb Z\).
For the binary tree partition let \(d=t-3\), \(G_d=\mathbb Z/2^d\mathbb Z\), and let \(\sigma_{jh}(a)\) be the angular measure of the signed-permutation orbit in \(A_j\) at height \(h\ge3\) with binary address \(a\bmod 2^{h-3}\). Its initial vertex is \((T_0(1,1,s)/2,0)\); at axis \(i\) bit \(b'\) selects axis \((i+1+b')\bmod3\) of the rotation by \(\pi/4\), earliest bit least significant. Write \(\sigma_{j,<3}\) for the measure at heights below three. Put
\[
 \mu_j(n)=2^{-d}\sigma_{j,<3}+\sum_{h=3}^t2^{h-t}\sigma_{jh}(n\bmod 2^{h-3}),\quad
 \nu^{\rm tree}_{jkc}=\sum_{n\equiv c\bmod 2^k}\mu_j(n).
\]
Then \(\sum_{n\in G_d}\mu_j(n)=\nu_j\) by the disjoint orbit parametrization of round 24A, \(\mathtt{numerics.md}\), since every address at height \(h\) has \(2^{t-h}\) extensions. For \(f_j(n)=F(\mu_j(n))\) and \(H_k=2^kG_d\), the prefix statistic is
\[
 U_{jk}=2^kP_{jk}^{\rm tree}
 =2^d\,\mathbb E_{u\in H_k}\sum_{n\in G_d}
            \langle f_j(n+u),f_j(n)\rangle.
\]
Indeed the double sum over \(u,n\) with counting measure is \(\sum_c\|F(\nu^{\rm tree}_{jkc})\|^2\).
For either partition, with \(F_{jkc}=F(\nu_{jkc})\),
\[
 2^{k+1}P_{j,k+1}-2^k P_{jk}
 =2^k\sum_{0\le c<2^k}\|F_{j,k+1,c}-F_{j,k+1,c+2^k}\|^2,
 \qquad V_j\le2^kP_{jk}.
\]
The identity follows from the parallelogram law and \(P_{j0}=V_j\).

[PROVED] For \(u=4\arctan(\min(|p_1|,|p_2|)/\max(|p_1|,|p_2|))\) the signed-permutation orbit averages of \(e^{8ir\phi}\) at fixed latitude equal \(\cos(2ru)\). Let \(\widetilde F_{jkc}\) use the degree-seven interpolant of \(\cos(2ru)\) on the eight consecutive nodes \((\lfloor Gu/\pi\rfloor+i)\pi/G\), \(-3\le i\le4\). In exact arithmetic, for either partition,
\[
 \eta=\frac{(4!)^2}{8!}\left(\frac{2(m-1)\pi}{G}\right)^8,\quad
 \|\widetilde F_{jkc}-F_{jkc}\|\le \eta B(\nu_{jkc}),\quad
 \big|\widetilde P_{jk}-P_{jk}\big|\le
 e_{jk}:=\sum_c\left(2\|\widetilde F_{jkc}\|\eta B(\nu_{jkc})+
                             \eta^2 B(\nu_{jkc})^2\right).
\]
Indeed the product of the eight nodal distances is at most \((4!)^2(\pi/G)^8\), the eighth derivative has supremum at most \((2r)^8\), and \(\sum_{r=1}^{m-1}2(1-r/m)/m<1\). Consequently
\[
 |\widetilde X_{jk}-X_{jk}|\le e_{j0}+e_{jk}\quad(k>0),\qquad X_{j0}=0.
\]

[NUMERICAL] For \(t\in\{8,12,16,20,24,27,30\}\), let \(\widetilde{P},\widetilde{X},\widetilde{U}\) denote the binary64 results of \(\mathtt{prefix.py}\). The columns of \(\mathtt{prefix.csv}\) following \((t,M,b,m-1,G,k)\) are
\[
 \arg\max_j\widetilde U_{jk},\quad\max_j\widetilde U_{jk},\quad
 N^{-10/13}\max_j\widetilde U_{jk},\quad
 \arg\max_j I_{jk},\quad\max_j I_{jk},\quad
 \arg\max_j T_{jk},\quad\max_j T_{jk},\quad 2^k\max_j e_{jk},\quad\delta_t,
\]
where \(I_{jk}=\widetilde U_{jk}-\widetilde U_{j,k-1},\ \widetilde U_{j,-1}=0,\ T_{jk}=\widetilde P_{jk}/D_{jk}\) with \(0/0=0\).
For the latitude partition, the columns of \(\mathtt{latitude.csv}\) following \((t,M,b,m-1,G,\lfloor2t/13\rfloor,k)\) are
\[
 j_P,\quad \widetilde P_{j_P k},\quad D_{j_Pk},\quad
 2^k N^{-10/13}\widetilde P_{j_P k},\quad
 \arg\max_j\widetilde X_{jk},\quad\max_j\widetilde X_{jk},\quad
 \arg\min_j\widetilde X_{jk},\quad\min_j\widetilde X_{jk},\quad
 \arg\max_j T_{jk},\quad\max_j T_{jk},\quad\max_j e_{jk},\quad
 \mathbf1_{k>0}\max_j(e_{j0}+e_{jk}),\quad \delta_t,\quad \delta^{\mathrm{lat}}_8\ (t=8),
\]
where \(j_P=\arg\max_j\widetilde P_{jk}\). Here \(\delta_t\) is the maximum absolute discrepancy over \(j\) of the unweighted RMS of the computed total angular sums at \(8r\), \(1\le r<m\), against round 24A \(\mathtt{angular\_bands.csv}\); \(\max_t\delta_t<1.83\cdot10^{-12}\) in both partitions, with identical total band counts. At \(t=8,k=4\), direct enumeration of \(X^2+Y^2+Z^2=2^8\) in \(R^3\) gives identical class counts and maximum unweighted individual mode discrepancy \(\delta^{\mathrm{lat}}_8<7.26\cdot10^{-7}\).

[NUMERICAL] In the notation \(D_j,P_{j,k},M_{j,k}\) of Proposition 3 in \(\mathtt{main.md}\), take \(k=\lfloor2t/13\rfloor\). Let \(v_{Z\ell}\) be the weight of the \(\ell\)-th signed-permutation contribution at exact latitude numerator \(Z\), and \(u_{Z\ell}=\arctan(\min(|p_1|,|p_2|)/\max(|p_1|,|p_2|))\) its folded angle. The direct binary64 computations of \(\mathtt{diagonal.py}\) use
\[
 d_{Zr}=\sum_\ell v_{Z\ell}\cos(8r u_{Z\ell}),\quad g_r=2(1-r/m)/m,
 \quad D_j=\sum_Z\sum_{r=1}^{m-1}g_r d_{Zr}^2,\quad
 P_{j,k}-M_{j,k}=\sum_{r=1}^{m-1}g_r\sum_c
     \Big(\sum_{Z\equiv c}d_{Zr}\Big)^2-D_j,
\]
with \(Z\) ranging over the represented latitudes of \(A_j\). The columns of \(\mathtt{diagonal.csv}\) are
\[
 (t,j,k,m,B_j,\#\{Z\},\sum_Z d_{Z0}^2,mM_{j,k},M_{j,k},D_j,
 D_j+P_{j,k}-M_{j,k},P_{j,k}-M_{j,k},(P_{j,k}-M_{j,k})/N^{8/13},\delta_{tj}),
\]
where \(\delta_{tj}\) is the unweighted RMS discrepancy against round 24A. For \(t\in\{8,12,16,20\}\), \(I_t=\{0,\ldots,b-1\}\); for \(t=30\), \(I_t=\{263,758,1543,1715\}\). All \(B_j\) agree with round 24A and \(\max_{t,j\in I_t}\delta_{tj}<7.22\cdot10^{-6}\).
