[PROVED] **Lemma LS.** Let \(R=\mathbb Z[\pi],\ \pi=\sqrt2,\ F=\mathbb Q(\sqrt2),\ \mathfrak p=(\pi),\ t\ge2,\ s=\pi^t,\ N=2^t\). Write \(h'\) for the second real embedding, \(R_\ell\) for the completion at a prime ideal \(\ell\), and \(dz\) for its Haar probability measure. For odd \(\ell\), put \(Q=\mathrm N\ell,\ \chi_\ell=(-1)^{(Q-1)/2}\),
\[
 a_\ell(e)=\sum_{k=0}^e\chi_\ell^k,\quad
 B_\ell(z)=a_\ell(v_\ell(s-z))a_\ell(v_\ell(s+z)),\quad
 G_\ell=B_\ell/\!\int B_\ell\,dz.
\]
Values at \(z=\pm s\) in \(R_\ell\) are immaterial. Set
\[
 b_v=(t+v+\mathbf1_{v=t-1})\bmod 2,\qquad
 C_v=\pi^v(1+b_v\pi)+\pi^{v+2}R_{\mathfrak p}\quad(0\le v<t),
\]
\[
 G_{\mathfrak p,t}(z)=\tfrac23(1+\mathbf1_{\pi\mid z})
   \left(2\sum_{v<t,\ v\ge0}\mathbf1_{C_v}(z)+\mathbf1_{\pi^t\mid z}\right).
\]
Define \(D_\ell(h)=\int G_\ell(z)G_\ell(z+h)\,dz\), using \(G_{\mathfrak p,t}\) for \(\ell=\mathfrak p\). For \(h\notin\{0,2s,-2s\}\), let \(\mathfrak S_t(h)=\prod_\ell D_\ell(h)\). For each \(C,\epsilon>0\), uniformly over axis-parallel rectangles \(B\subset[-Cs,Cs]^2\), with arbitrary endpoint conventions,
\[
 \sum_{\substack{h\in R,\ (h,h')\in B\\h(h-2s)(h+2s)\ne0}}\mathfrak S_t(h)
   =\frac{|B|}{2\sqrt2}+O_{C,\epsilon}(N^\epsilon). \tag{LS}
\]
The same bound holds with \(G_{\mathfrak p,t}(z)=\frac23(1+\mathbf1_{\pi\mid z})\). Both versions have \(\int G_{\mathfrak p,t}\,dz=1\): \(C_v\) has half the measure of \(v_{\mathfrak p}(z)=v\). For the proof of (LS), use (1)–(4) below.

[PROVED] **1.** For a nonpolar represented latitude \(z/s\), \(|z|,|z'|<s\), and \(v=v_{\mathfrak p}(z)<t\),
\[
  f_t(z)>0\quad\Longrightarrow\quad z\in C_v. \tag{1}
\]
Indeed \(f_t(z)=4(1+\mathbf1_{\pi\mid z})\prod_{\ell\nmid2}B_\ell(z)\) by D1.1b–c. The two odd ideal parts of \((s\pm z)\) have quadratic characters \(+1\), since every inert prime has even valuation in each. Each character is \(\chi_4(|\mathrm N u_\pm|)\), with \(u_\pm=(s\pm z)/\pi^v\), \(\chi_4(n)=(-1)^{(n-1)/2}\) on odd integers. The sign of \(\mathrm N u_\pm\) is \((-1)^{t+v}\). For \(u=A+B\pi\) with odd \(A\), \(\chi_4(\mathrm N u)=(-1)^B\). Both \(u_\pm\) modulo \(2\) have \(\pi\)-coefficient \(\mathbf1_{v=t-1}+B_z\pmod2\), where \(z/\pi^v=A_z+B_z\pi\). Thus \(B_z\equiv b_v\pmod2\). If \(\pi^t\mid z\) and \(|z|,|z'|\le s\), then \(z/s\in\{0,\pm1\}\) by the norm and the embedding bounds.

[PROVED] **2.** For \(\ell\nmid2\), let \(x=\chi_\ell/Q\) and let \(\psi\) be an additive character of conductor \(\ell^k,\ k\ge1\). Then
\[
 \int B_\ell\,dz=(1+x)/(1-x),\qquad
 \int G_\ell(z)\psi(z)\,dz=\frac{x^k}{1+x}(\psi(s)+\psi(-s)).
\]
Indeed \(\ell\nmid2s\) gives \(B_\ell=1+\sum_{j\ge1}\chi_\ell^j(\mathbf1_{\ell^j\mid z-s}+\mathbf1_{\ell^j\mid z+s})\) almost everywhere, with convergence in \(L^2\). Put
\[
 \alpha_\ell=1-\frac4{(Q+\chi_\ell)^2},\qquad
 \beta_\ell=\frac{1-Q^{-2}}{(1+x)^2},\qquad
 m_0=2,\quad m_{2s}=m_{-2s}=1 .
\]
Then
\[
 D_\ell(h)=\alpha_\ell+\beta_\ell\!
  \sum_{r\in\{0,2s,-2s\}}m_r\sum_{k\ge1}Q^{-k}\mathbf1_{\ell^k\mid h-r}. \tag{2}
\]
Indeed, by orthogonality the sum of conductor-\(\ell^k\) characters at \(u\) is \(c_k(u)=Q^k\mathbf1_{\ell^k\mid u}-Q^{k-1}\mathbf1_{\ell^{k-1}\mid u}\). Fourier inversion of the autocorrelation squares the absolute values of the displayed coefficients. Summing \(Q^{-2k}c_k(u)\) gives \(-Q^{-2}+(1-Q^{-2})\sum_{k\ge1}Q^{-k}\mathbf1_{\ell^k\mid u}\). The product \(\prod_{\ell\nmid2}\alpha_\ell\) converges to a positive real, since \(Q\ge7\) and \(\sum_\ell Q^{-2}<\infty\).

[PROVED] **3.** For each integral ideal \(\mathfrak d\ne0\), each coset \(y+\mathfrak d\), and any axis-parallel rectangle \(B\) of positive side lengths,
\[
 \#\{h\in y+\mathfrak d:(h,h')\in B\}
  =\frac{|B|}{2\sqrt2\,\mathrm N\mathfrak d}
  +O\!\left(1+\log(2+|B|/\mathrm N\mathfrak d)\right). \tag{3}
\]
Indeed \(R\) is norm-Euclidean: rounding the two rational coefficients of \(u\in F\) to integers gives a remainder of absolute norm at most \(1/2\). Divide by a generator of \(\mathfrak d\) and translate. Multiplying by a suitable power of the unit \(1+\pi\) makes the new side lengths comparable to \(V^{1/2}\), \(V=|B|/\mathrm N\mathfrak d\). For \(a+b\pi\) in this rectangle, the admissible real \(a\) at fixed \(b\) form an interval whose length \(l(b)\) is compactly supported, continuous and piecewise affine with \(O(1)\) pieces and slopes of absolute value at most \(2\pi\). Here \(\pi=\sqrt2\). The trapezoid rule on unit intervals gives \(\sum_{b\in\mathbb Z}l(b)=\int l(b)db+O(1)=V/(2\sqrt2)+O(1)\), since only intervals containing breakpoints contribute error. On each piece the rounding of the two endpoints contributes the difference of fractional parts with arguments \(c\pm b\sqrt2\), up to \(O(1)\) endpoint hits by irrationality. For \(M\) consecutive integers and either slope,
\[
 \sup_c\ \left|\sum_{i=1}^M(\{c\pm i\sqrt2\}-1/2)\right|\ll \log(2+M).
\]
For a convergent denominator \(q_n\) of \(\sqrt2=[1;\overline2]\), each length-\(q_n\) block differs termwise before reduction modulo one from a translated permutation of the equally spaced grid by at most \(1/q_n\). Only \(O(1)\) terms cross an integer, so the centered block sum is \(O(1)\). Greedy decomposition into denominator lengths uses \(O(\log(2+M))\) blocks since \(q_{n+1}=2q_n+q_{n-1}\) for \(n\ge1\). There are \(O(1+\sqrt V)\) admissible consecutive \(b\). This proves (3); a degenerate rectangle contributes at most one point.

[PROVED] **4.** Write \(G_{\mathfrak p,t}=\sum_i g_i\mathbf1_{r_i+\pi^{a_i}R_{\mathfrak p}}\) using its displayed classes. Then
\[
 D_{\mathfrak p}(h)=\sum_{i,j}w_{ij}\,
  \mathbf1_{h\equiv r_j-r_i\bmod\pi^{\min(a_i,a_j)}},\quad
 w_{ij}=g_i g_j2^{-\max(a_i,a_j)},\quad \sum_{i,j}w_{ij}\ll1. \tag{4}
\]
Indeed two such cosets intersect exactly under the stated congruence, with measure \(2^{-\max(a_i,a_j)}\). There are at most two classes of each depth, \(0\le g_i\le 8/3\), and \(\sum_{k\ge0}(k+1)2^{-k}<\infty\). For the alternative \(G_{\mathfrak p,t}\) use its two summands directly.

For \(h(h^2-4s^2)\ne0\), (2) is constant \(\alpha_\ell\) at every \(\ell\nmid 2h(h^2-4s^2)\); hence \(\mathfrak S_t(h)\) converges. Expand the product of (2) after extracting \(\prod\alpha_\ell\). A term indexed by \(\mathfrak d=\prod \ell^{e_\ell}\), odd, and \(r_\ell\in\{0,\pm2s\}\) for \(\ell\mid\mathfrak d\) has coefficient
\[
 (\mathrm N\mathfrak d)^{-1}\prod_{\ell\mid\mathfrak d}
 (m_{r_\ell}\beta_\ell/\alpha_\ell) .
\]
Its indicator is one residue class modulo \(\mathfrak d\) and requires \(\mathfrak d\mid(h(h^2-4s^2))\). Thus only \(\mathrm N\mathfrak d\le X=C_1(1+N)^3\) occur, \(C_1=C_1(C)\ge1\). The total coefficient for each \(\mathfrak d\) is \(\ll_\delta(\mathrm N\mathfrak d)^{-1+\delta}\) for every \(\delta>0\), since \(\beta_\ell/\alpha_\ell\) is bounded. There are at most \(\tau(n)\) integral ideals of norm \(n\) in the quadratic field. Apply (3) to each CRT class from (2), (4). Exclusion of \(0,\pm2s\) costs at most three points per class. The sum of all errors is \(O_{C,\epsilon}(N^\epsilon)\). On extending the density sum from \(X\) to infinity the error is \(\ll_{C,\delta}|B|X^{-1+2\delta}\) for \(0<\delta<1/4\). The extended sum factors by positivity; each prime has mean \(\int D_\ell(h)\,dh=(\int G_\ell)^2=1\). This proves (LS).

[PROVED] **5.** For odd ideals put \(\chi(\mathfrak a)=\prod_{\ell^e\parallel\mathfrak a}\chi_\ell^e\), and define
\[
 V(\mathfrak a)=
 \sum_{\substack{\mathfrak d\mid\mathfrak a\\ (\mathrm N\mathfrak d)^2<\mathrm N\mathfrak a}}\chi(\mathfrak d)+
 \tfrac12\sum_{\substack{\mathfrak d\mid\mathfrak a\\ (\mathrm N\mathfrak d)^2=\mathrm N\mathfrak a}}\chi(\mathfrak d).
\]
For \(z\ne0,\ |z|,|z'|<s\), let \(\mathfrak a_\pm\) be the odd part of \((s\pm z)\). Then
\[
 f_t(z)=12G_{\mathfrak p,t}(z)V(\mathfrak a_-)V(\mathfrak a_+),\qquad
 f_t(0)=8,\qquad f_t(\pm s)=1. \tag{5}
\]
Indeed \(v=v_{\mathfrak p}(z)<t\) by (1)'s norm argument. Pairing \(\mathfrak d\mid\mathfrak a\) with \(\mathfrak a/\mathfrak d\) gives \(\sum_{\mathfrak d\mid\mathfrak a}\chi(\mathfrak d)=(1+\chi(\mathfrak a))V(\mathfrak a)\). By the calculation in (1), both \(\chi(\mathfrak a_\pm)\) are \(+1\) on \(C_v\) and \(-1\) off \(C_v\). Multiply the two sums by \(4(1+\mathbf1_{\pi\mid z})\) as in D1.1b–c. At \(z=0\) both odd ideals are trivial; at \(\pm s\) the horizontal norm vanishes.

[PROVED] **6.** Write \(\chi_D\) for the quadratic Dirichlet character of fundamental discriminant \(D\), and \(\zeta_F^{(2)}\) for the Dedekind zeta function with its dyadic Euler factor removed. Then
\[
 \mathcal L=\lim_{u\downarrow1}\prod_{\ell\nmid2}
 \frac{1+\chi_\ell(\mathrm N\ell)^{-u}}{1-\chi_\ell(\mathrm N\ell)^{-u}}
 =\frac{L(1,\chi_{-4})^2 L(1,\chi_{-8})^2}{\zeta_F^{(2)}(2)}
 =\frac1{\sqrt2},\qquad
 \frac{4N}{2\sqrt2}\cdot\frac{12\mathcal L}{6}=2N.
 \tag{6}
\]
Indeed \((1+x)/(1-x)=(1-x^2)/(1-x)^2\); split rational primes contribute two identical factors to \(\prod(1-\chi_\ell(\mathrm N\ell)^{-u})^{-1}\), inert primes have norm \(p^2\) and \(\chi_\ell=1\). Comparing Euler factors gives \(L(u,\chi_{-4})L(u,\chi_{-8})\), since \(\chi_{-8}=\chi_{-4}\chi_8\) on odd integers. Also \(\zeta_F^{(2)}(2)=\tfrac34\zeta(2)L(2,\chi_8)\). The cotangent and cosecant-squared partial fractions give
\[
 L(1,\chi_{-4})=\frac{\pi_0}4,\qquad
 L(1,\chi_{-8})=\frac{\pi_0}8\big(\cot(\pi_0/8)+\cot(3\pi_0/8)\big)=\frac{\pi_0}{2\sqrt2},\qquad
 L(2,\chi_8)=\frac{\pi_0^2}{64}\big(\csc^2(\pi_0/8)-\csc^2(3\pi_0/8)\big)
 =\frac{\pi_0^2}{8\sqrt2},
 \quad \pi_0=\arccos(-1).
\]
Insert \(\zeta(2)=\pi_0^2/6\).

[NUMERICAL] **7.** In \(\mathtt{local.csv}\), \(2\le t\le40,\ J=2^{4t/11},\ U=s/J\), \(B=[-U,U]\times[-s,s]\), \(A=|B|/(2\sqrt2)\), \(T(h)=(1-|h|/U)_+(1-|h'|/s)_+\). For \(\ell\mid2\cdot3\cdot7\cdot17\), put \(k_\ell=8\) if \(\ell\mid 2\) and \(k_\ell=2\) otherwise, \(G_{\ell,k}=\mathbb E(G_\ell\mid z\bmod\ell^k)\), and
\[
 P(h)=\prod_{\ell\mid2\cdot3\cdot7\cdot17}\int G_{\ell,k_\ell}(z)G_{\ell,k_\ell}(z+h)\,dz.
\]
The columns are
\[
 t,\quad J,\quad U,\quad\sum_{h\in B}^*1,\quad A,\quad
 \sum_{h\in B}^*P(h),\quad \sum_{h\in B}^*P(h)-A,\quad
 \sum_{h\in B}^* T(h)P(h),\quad \sum_{h\in B}^* T(h)P(h)-A/4,\quad\mathrm{tag},
\]
with \(\sum_{h\in B}^*=\sum_{h\in R\setminus\{0\},\ (h,h')\in B}\), using \(G_{\mathfrak p,t}\) with \(C_v\).

[PROVED] **8.** In E1, for \(L\ge2J\), let \(k_L\) be the Legendre expansion of \(k_{16}\) through degree \(L\), and
\[
  G_L(v)=\tfrac14\int_{|v|}^2 k_L(2\arcsin(r/2))\,dr,
  \qquad 0\le |v|\le2 .
\]
Then \(\lVert G_J-G_L\rVert_\infty\le (2J)^{16}/(14L^{14})\). Indeed K1 gives \(|b_l|\le 2J/(l+1)\), \(|P_l|\le1\), and
\(\tfrac12\sum_{l>L}(2l+1)(l+1)^{-16}\le\sum_{l>L}(l+1)^{-15}\le L^{-14}/14\).
For \(Z\ge100\), put \(A_Z=\prod_{p\le Z,\,\ell\mid p,\,p\ne2}\alpha_\ell\), with \(p\) rational prime. Then
\[
 0\le1-A_Z^{-1}\prod_{\ell\nmid2}\alpha_\ell
 \le\sum_{p>Z}\frac8{(p-1)^2}\le9/Z .
\]
Indeed \(1-\prod(1-x_i)\le\sum x_i\) for \(0\le x_i\le1\), and \(8/(p-1)^2\le (8(101/100)^2)/p^2\) for integer \(p\ge101\); sum over integers \(p>\lfloor Z\rfloor\).

[NUMERICAL] **9.** In \(\mathtt{radial.csv}\) put \(J=N^{4/11},\ W=N^{16/11},\ q=2N-1,\ L=\lceil24J\rceil,\ Z=10^7,\ r_*=2\sin(\min(16/J,\arccos(-1))/2)\) and
\[
 \mathcal H=\{h\in R:0<|h|\le r_*s,\ |h|<2s,\ |h'|<2s\},\qquad
 d_h=\frac{\sqrt8}{N}T(h'/s)D_{\mathfrak p}(h) A_Z
       \prod_{\ell\mid(h(h^2-4s^2)),\ \ell\nmid2}D_\ell(h)/\alpha_\ell .
\]
For \(\ell^e\parallel(h-r),\ r\in\{0,\pm2s\}\), (2) gives
\[
 D_\ell(h)/\alpha_\ell=
 1+m_r\,\frac{Q^2-1}{(Q+\chi_\ell)^2-4}\,\frac{1-Q^{-e}}{Q-1};
\]
odd \(\ell\) divides at most one of the three factors. With \(\rho=\sum_{h\in\mathcal H}d_hG_L(h/s)\), the columns are
\[
 \mathrm{tag},\quad t,\quad J,\quad L,\quad Z,\quad |\mathcal H|,\quad \rho,\quad
 E_L=\frac{(2J)^{16}}{14L^{14}}\sum_{h\in\mathcal H}d_h,\quad
 E_Z=9(|\rho|+E_L)/Z,\quad U=(\rho-1)q^2/W,\quad
 (\mathtt{unequal\_centered\_trunc\_over\_W})-U
\]
with the last input from \(\mathtt{pole\_r3\_direct.csv}\).
In exact arithmetic \(|M_t(J)/q^2-\rho|\le E_L+E_Z\) by 8 and support. For the integration, \(k_L(2\arcsin(r/2))=\sum_{l\le L}(2l+1)b_l^{16}P_l(1-r^2/2)\) is a polynomial of degree \(2L\) in \(r\). The \(2L+1\) Chebyshev nodes on \([0,2]\) determine its antiderivative up to a constant. 
