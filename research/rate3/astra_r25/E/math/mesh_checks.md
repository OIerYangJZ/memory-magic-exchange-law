[PROVED] **Q1.** Let \(D\in\{1,15\}\), \(\varpi=\sqrt2\), \(s=\varpi^t\), and \(b_z=2^t-z^2\gg0\). Then \([b_z]=[D]\) if and only if \(z^2+Dy^2=2^t\) for some \(y\in R\). Indeed the ideal \((D)\) is squarefree and \(Dy^2\in R,\ y\in F\) implies \(y\in R\) by valuations. Write \(z=a+b\varpi,\ y=c+e\varpi\). All solutions have
\[
 (a,c)=k(r,l),\quad (b,e)=j(Dl/g,-r/g),\quad
 \gcd(r,l)=1,\quad g=\gcd(r,D),\quad q_0=r^2+Dl^2,
 \qquad (kg)^2+2Dj^2=2^t g^2/q_0.
\]
Indeed \(ab+Dce=0\) by the irrational coefficient equation. If \((a,c)=0\), take \((r,l)\) primitive perpendicular to \((b,De)\). The rational coefficient gives the last equation, which also suffices. Necessarily \(q_0=2^i d\), \(i\le t,\ d\mid D\): an odd prime dividing \(q_0\) divides \(g\), hence divides \(r,D\), does not divide \(l\), and has valuation one in \(r^2+Dl^2\).

[NUMERICAL] **Q2.** For \(2\le t\le40,\ D\in\{1,15\}\), put \(S_D=\{z:b_z\gg0,[b_z]=[D]\}\). In \(\mathtt{squareclass.csv}\) the columns after \(t,D\) are
\[
 |S_D|,\quad \#\{z\in S_D:f_t(z)>0\},\quad \sum_{z\in S_D} f_t(z),
 \quad \max_{j\le j_*}\sum_{z\in S_D:\,z/s\in I_j}f_t(z),\quad12(2t+1).
\]
The ellipse enumeration is Q1, with direct comparison to \(z^2+Dy^2=2^t\) on the two integer coefficient boxes for \(t\le12\). The values of \(f_t\) use D1.1c and \(\mathtt{r22/fibre\_sample.c}\).
At \(t=40,\ D=15\), the row after \(t,D\) is \((38,38,8800,864,972)\).

[PROVED] **Q3.** For \(u=a+b\sqrt2,\ v=c+d\sqrt2\) in \(R\setminus\{0\}\),
\[
 \mathrm N((u),(v))
   =\gcd(\mathrm N_{F/\mathbb Q}u,\mathrm N_{F/\mathbb Q}v,ad-bc,ac-2bd).
\]
Indeed the index of the lattice with columns \((a,b),(2b,a),(c,d),(2d,c)\) is the gcd of its order-two minors. For \(A+B\sqrt2\gg0\) to be a square in \(F\), it is necessary and sufficient that \(A^2-2B^2=n^2\) and for at least one choice of sign
\[
 2x^2=A\pm n,\qquad x^2+2y^2=A,\qquad 2|xy|=|B|,
 \qquad x,y,n\in\mathbb Z .
\]
Indeed its square root is integral by integral closedness. Expanding \((x+y\sqrt2)^2\) gives the necessity and choosing the sign of \(y\) gives the sufficiency. At \(11\le t\le14\), \(X=N^{15/104}<7\). Only the dyadic prime has norm below seven and its valuations in \(b_z\) are even for all \(|z|,|z'|<s\) by S1. Thus \(\mathrm N\operatorname{sf}((b_z b_w))\le X\) is equivalent to \(b_z b_w\in F^{\times2}\).

[NUMERICAL] **Q4.** In \(\mathtt{fejer.csv}\), \(11\le t\le14,\ 0\le j\le j_*\), the columns after \(t,j\) are \(B_j,|Z_j|\), the numbers of ordered pairs excluded successively by squareclass and common ideal in E6a, \(V_j,U_j,U_j/N^{10/13}\). The enumeration uses \(\mathtt{r22/spectral.py:move}\), Q3 and
\[
 F_z(8r)=\sum_{p:\,sp_3=z}\cos(8r\phi_p),\qquad
 V_j=\left\|\sum_{z\in Z_j}(F_z(8r))_{1\le r<m}\right\|_m^2 .
\]
At \(t=14,\ j=11\), \((V_j,U_j)\simeq(35081.035684,25369.267359)\).

[NUMERICAL] **Q5.** For E9, \(11\le t\le16\), define
\[
 \begin{aligned}
 K_j&=\sum_{\substack{\min(\mathrm N\mathfrak a,\mathrm N\mathfrak b)>D\\
                     \mathrm N[\mathfrak a,\mathfrak b]\le P}}
  \Gamma_j(\mathfrak a)\Gamma_j(\mathfrak b)B_m(\mathfrak a,\mathfrak b),\\
 H_j&=\sum_{\mathrm N\mathfrak l\le P}
    \left(\sum_{\mathfrak a\mid\mathfrak l:\,\mathrm N\mathfrak a>D}
              \tau_R(\mathfrak a)^2|\Gamma_j(\mathfrak a)|\right)^2
       \qquad(\mathfrak a,\mathfrak b,\mathfrak l\ {\rm odd}).
 \end{aligned}
\]
In \(\mathtt{moduli.csv}\) the columns after \(t,D,\lfloor P\rfloor\) are
\[
 \sum_{\mathrm N\mathfrak l\le P}
 \#\{\mathfrak a\mid\mathfrak l:\ \mathrm N\mathfrak a>D\}^2,\quad
 \max_{j,\,D<\mathrm N\mathfrak a\le P}|\Gamma_j(\mathfrak a)|,\quad j,\ H_j,\ K_j .
\]
The ideal coefficients use AC1 in \(\mathtt{angle\_calibration.md}\). For \(K_j\), inversion on divisors of \(\mathfrak l\) applied to \(\|\sum_{\mathfrak a\mid\mathfrak l:\,\mathrm N\mathfrak a>D}(d_r(\mathfrak a))_r\Gamma_j(\mathfrak a)\|_m^2\) selects \([\mathfrak a,\mathfrak b]=\mathfrak l\). At \(t=16,\ j=16\), \(K_j\simeq106301.127240\).

[PROVED] **Q6.** Let \(n=\ell+d,\ \ell=8r>0,\ n\) even, and let \(v_t\) be the degree-\(n\) cosine vector of round 22, D2.S2, indexed by \(m=0,4,\ldots\). For the latitude sum \(A\) on the right of (S7a,c),
\[
 A/\sqrt N=\frac{6\,2^\ell n!}{\sqrt{2d!(n+\ell)!}}\,(v_t)_{\ell}.
\]
Indeed the order-\(\ell\) normalized real harmonic is
\(\sqrt{2(2n+1)d!/(n+\ell)!}\,P_n^\ell(p_3)\cos(\ell\phi_p)\).
D2.S2 and the fourfold lift give its sum as \(6\sqrt{N(2n+1)}(v_t)_\ell\); use S7b's associated Legendre formula.

[NUMERICAL] **Q7.** In \(\mathtt{jacobi.csv}\), \(2\le t\le40,\ \ell\in\{8,16,24\},\ d\in\{0,2,4\}\), the columns after \(t,\ell,d\) are Q6, the theta coefficient of S7c divided by \(16(2h_0)^d h_0^\ell\sqrt N\), and \(A/\sqrt N\) from \(\mathtt{r22/spectral.py:move}\). The latter two columns have \(t\le12\). For the theta coefficient use \(\sum_{j=0}^3u_j\omega^j,\ \omega=e^{\pi\sqrt{-1}/4},\ u_j\in\mathbb Z,\ \sum_j u_j^2\le2h_0\) in AC1. For \((t,\ell,d)=(40,24,4)\), \(A/\sqrt N\simeq-10.0354892531\).

[NUMERICAL] **Q8.** In E8a take
\[
 \rho(v)=\mathbf1_{v>0}e^{-1/v}\ (v\ne0),\quad \rho(0)=0,\quad
 S(v)=\rho(v)/(\rho(v)+\rho(1-v)),\quad \Phi(v)=S(2v+1)S(3-2v).
\]
For \(11\le t\le16,\ 0\le j\le j_*\), the columns of \(\mathtt{jacobi\_mesh.csv}\) after \(t,j,K_0\) are
\[
 \sum_{p\in D_t}\Phi_j(p_3),\quad \|v\|_m,\quad \|\mathcal H_j\|_m,\quad
 \|v-\mathcal H_j\|_m,\qquad
 v_r=\sum_{p\in D_t}\Phi_j(p_3)e^{8ir\phi_p}.
\]
The Jacobi projection uses Q6 and 64-node Gauss–Legendre quadrature on each subinterval of \([-\tfrac12,0,1,\tfrac32]\) in the coordinate \(Mu-j\). The denominator in E8a is \(2^{2\ell+1}(d+\ell)!^2/((2d+2\ell+1)d!(d+2\ell)!)\).
