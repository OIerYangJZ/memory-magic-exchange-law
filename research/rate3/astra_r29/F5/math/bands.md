[PROVED] Let \(N=2^t\), \(D_t=\mathcal G_t z\), \(z=e_3\), \(n=|D_t|=6(2N-1)\), and let \(\sigma\) be spherical probability area. Put
\[
 \mathcal T_t=\left\|\frac1{24}\sum_{g\in\mathcal G_t}U_g\right\|_{L^2_0(S^2)\to L^2_0(S^2)},\qquad U_g f(p)=f(g^{-1}p).
\]
For sufficiently large \(t\), let \(J=N^{5/13}\), \(r=J^{-1}\), \(H=\lfloor\lfloor J\rfloor/16\rfloor\). For the latitude bands \(A_j\), masses \(B_j\), frequency weight \(f\) and azimuths \(\phi_p\) of G3–G5 put
\[
 S_m(j)=\sum_{p\in A_j}e^{im\phi_p},\qquad
 \mathcal A_j=H^{-1}\sum_{h\ne0}f(h/H)|S_{8h}(j)|^2.
\]
For \(0<v\le r/4\),
\[
 \sum_{j=0}^{j_*}\mathcal A_j\ll
    \mathcal T_t^2\,r/v+n^2v^2.                                      \tag{1}
\]
In particular, at \(v=(NJ)^{-1/3}\),
\[
 \begin{gathered}
 \mathcal T_t\le N^{1/2+o(1)}
 \quad\Longrightarrow\quad
 \sum_j\mathcal A_j\le N^{14/13+o(1)},\qquad
 \#\{j:\mathcal A_j>N^{10/13-\eta}\}\le N^{4/13+\eta+o(1)}
 \quad(0\le\eta<1/13).                                               \tag{2}
 \end{gathered}
\]
Under the same operator bound, for every fixed \(0<\eta<1/156\), off a set of \(N^{4/13+\eta+o(1)}\) bands,
\[
 P_j^{\rm far}-B_j^2/H\le N^{10/13-\eta+o(1)}.                       \tag{3}
\]
Here \(P_j^{\rm far}\) deletes the closest-lift pairs of (4) of \(\mathtt{packets.md}\) from G5.

*Proof.* Set \(\nu=\sum_{p\in D_t}\delta_p\). Let \(C_s\) average over a geodesic \(s\)-cap, normalized to preserve constants. By the fourfold word multiplicity and commutation of cap averages with rotations,
\[
 \|C_s\nu-n\|_2=6\left\|24^{-1}\sum_g U_g(C_s\delta_z-1)\right\|_2
 \ll \mathcal T_t/s .
\]
Choose dyadic lengths \(s_i=r2^{-i}\), \(0\le i\le m\), with \(s_m\asymp v\), and let \(F_i=C_{s_i}C_{s_{i+1}}\cdots C_{s_m}\nu\). Then \(\|F_i-n\|_2\ll\mathcal T_t/s_i\), by commutation and contraction. In the chart \((p_3,\phi)\), let \(T\) range over the rectangles formed by the G5 bands and \(M=\lceil32J\rceil\) equal longitude intervals on the circle with any common shift. The chart metric is uniformly comparable to the Euclidean metric on a fixed neighbourhood of these bands; \(d\sigma=dp_3\,d\phi/(4\pi)\). The \(s\)-neighbourhoods \(V_T(s)\) of the tile boundaries have area \(O(rs)\) and bounded overlap for \(s\le r\). The tiles have area \(O(r^2)\). Hence
\[
 \sum_T\left|\int_T(F_0-n)d\sigma\right|^2\ll \mathcal T_t^2 .
\]
For \(i<m\), \(C_{s_i}{\bf1}_T-{\bf1}_T\) has mean zero, modulus at most one and support in \(V_T(s_i)\). Cauchy–Schwarz gives
\[
 \sum_T\left|\int_T(F_i-F_{i+1})d\sigma\right|^2
 \ll rs_i\,\|F_{i+1}-n\|_2^2\ll \mathcal T_t^2r/s_i .
\]
Let \(T^+,T^-\) be the enlargement and erosion by \(s_m\), with boundary conventions giving
\(\int_{T^-}F_m\,d\sigma\le\nu(T)\le\int_{T^+}F_m\,d\sigma\).
Then
\[
 \left|\nu(T)-\int_TF_m\,d\sigma\right|\le
 O(nrv)+\int_{V_T(s_m)}|F_m-n|\,d\sigma .
\]
Summing squares costs \(O(n^2v^2+\mathcal T_t^2r/v)\) since there are \(O(r^{-2})\) tiles. The triangle inequality in \(\ell^2(T)\), with \(\sum_{i<m}s_i^{-1/2}\ll v^{-1/2}\), gives the same bound for \(\sum_T|\nu(T)-n\sigma(T)|^2\).

Let \(L_{j}(a)\) count band points in \([a,a+2\pi/M)\) modulo \(2\pi\). Its nonconstant Fourier coefficients have absolute value \(|S_k(j)\sin(\pi k/M)/(\pi k)|\). For \(0<|k|\le14H\) this is \(\gg |S_k(j)|/M\). Averaging the tile estimate over the grid shift and using Parseval bounds \(\sum_j M^{-1}\sum_{0<|k|\le14H}|S_k(j)|^2\) by its right hand side. Since \(0\le f\le1\), \(f(h/H)=0\) for \(8|h|>14H\), and \(M\asymp H\), this proves (1). In (2), \(Nr/v=N^2v^2=N^{14/13}\). G3 and the absolute packet deletion give
\[
 |P_j^{\rm far}-B_j^2/H-\mathcal A_j|
 \le N^{79/104+o(1)}+N^{119/156+o(1)},\qquad
 119/156=10/13-1/156 ,
\]
which proves (3). \(\square\)

[PROVED] Let \(\mathcal E_t(\eta)\) be the set in (2), \(0<\eta<1/156\), and assume \(\mathcal T_t\le N^{1/2+o(1)}\). There are subsets \(\Omega_t\subset S^2\) of area \(\ll N^{-1/13+\eta+o(1)}\) such that
\[
 \sup_{x\notin\Omega_t}|D_t\cap B(x,J^{-1})|
 \le N^{5/13-\eta/2+o(1)} .                                         \tag{4}
\]

*Proof.* In each signed coordinate chamber use a Clifford isometry with \(0\le x_3\le1/\sqrt3\), taking a coordinate of least magnitude. Exclude points whose \(|x_3|\) lies within \(2/J\) of a band in \(\mathcal E_t(\eta)\); include reflected bands at zero. Each such strip has area \(O(J^{-1})\), also after rotation. At a remaining centre the cap meets \(O(1)\) good bands, up to reflection. Its azimuths differ from the centre's by \(<2/J\). For \(m=H+1\), \(F_m(s)=m^{-2}|\sum_{b=0}^{m-1}e^{ibs}|^2\) is \(\gg1\) on \(|s|\le\pi/m\). The Fourier expansion and Cauchy–Schwarz give
\[
 \sum_{p\in A_j} F_m(8(\phi_p-a))
 \le B_j/m+O(\sqrt{\mathcal A_j})
 \le N^{3/13+o(1)}+O(N^{5/13-\eta/2}).
\]
Here \(f=1\) on \([-1,1]\), and \(B_j\le N^{8/13+o(1)}\) follows by integral norm separation of ordinates and the binary norm fibre bound. Summation gives (4). \(\square\)

[PROVED] Write \(\tau=31/4520\), \(\mathfrak R_2\) for the set of two-round rates, and \(L=N/J\). In the G5 normalization,
\[
 \begin{aligned}
 \max_j |P_j^{\rm far}|&\ll N^{o(1)}(\mathcal T_t^2+N^2J^{-3}),&
 \max_j|P_j^*-P_j^{\rm far}|&\le N^{119/156+o(1)},\qquad
 119/156<10/13.                                                     \tag{5}
 \end{aligned}
\]
With \(\mathcal T_t\le N^{1/2+o(1)}\) the first exponent is \(1\). The exponents of the prefix bound for \(C_t((\log N)/J)\), and of its product with \(L\), are respectively
\[
 c_G=1-\tfrac{25}{26}(\tfrac35+\tau)=\tfrac{753}{1808},
 \qquad c_G+\tfrac8{13}=1+\tfrac{749}{23504}.
\]
The resulting uniform Fejér bound for caps using the first exponent in (5) is \(N^{1/2+o(1)}\); the checked cap bound gives \((0,4551/1808)\subseteq\mathfrak R_2\).

*Proof.* For one fixed band and its longitude tiles of side \(\asymp r\), put \(n_T=\nu(T)\). An \(r\)-enlargement \(T^+\) has area \(O(r^2)\); all such enlargements have bounded overlap. Positivity, followed by Cauchy–Schwarz, gives
\[
 \sum_{T\text{ in band}}n_T^2
 \le \sum_T\left(\int_{T^+} C_r\nu\,d\sigma\right)^2
 \ll Jn^2r^4+r^2\|C_r\nu-n\|_2^2 .
\]
For pairs in \(\mathcal R_j\), the two longitude tiles differ by one of \(O(\log N)\) tile offsets modulo the eight rotations. Sum \(n_T n_{T'}\le(n_T^2+n_{T'}^2)/2\); the kernel is bounded. The packet estimate is (4) of \(\mathtt{packets.md}\). At \(k=\lfloor(5/2)\log_2 J\rfloor\) the critical cap has radius comparable to \(J^{-1}\). The prefix cover of S4ga gives \(O(2^{t-k})\) rotations of \(D_k\); a logarithmic enlargement costs \(O((\log N)^2)\) caps. This gives \(c_G\). The Fejér inequality in (4) of the present file uses the square root of the centered pair error. The convergence condition for that estimate alone is \(\alpha<2\), and for the S4ga estimate it is \(\alpha<5/2+5\tau/2\) by its critical-depth split and the Gibbs lemma. \(\square\)
