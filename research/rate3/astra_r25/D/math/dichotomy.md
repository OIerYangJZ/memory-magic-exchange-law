[PROVED] **Lemma D1.1.** Let \(R=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(N=2^t\), \(s=1/\beta\), \(\beta=5/2+d\), \(d>0\), \(e=N^{-s}\). Write \(\bullet\) for conjugation in \(K\), and put
\[
 H(a)=|a||a^\bullet|,\quad d_x(a)=|a\times x|/|a|,\quad
 D_x(e)=\min_{0\ne a\in R^3}H(a)(e+d_x(a)).
\]
For \(k\ge0\) put \(U=N^{2s-1-k}\), \(T=N^{3s-1-k}=U/e\). Then
\[
 \begin{split}
 \mathcal A_t(k)
 &:=\{x\in S^2:D_x(e)\le U\}\\
 &=\bigcup_{0<H(a)\le T}\{x\in S^2:d_x(a)\le U/H(a)-e\},\qquad (a\in R^3),\\
 \sup_{x\in\mathcal A_t(k)}\#(D_t\cap B(x,e))
 &\le N^{o(1)}(1+N^{s-k}).
 \end{split}                                                    \tag{1}
\]
Put \(\mathcal R_t(k)=S^2\setminus\mathcal A_t(k)\). For \(0<\kappa<s\) and \(k>\kappa\), the last bound is at most \(N^{s-\kappa}\) for all sufficiently large \(t\). For \(v=\operatorname{Im}w\), \(z=(0,0,1)\), define
\[
 \begin{aligned}
 B_1(x)&=1+NeD_x(e),\\
 B_2(x)&=1+N\inf_{w\in\mathcal O\setminus K}|v||v^\bullet|
                        (e^2+4d_x(2v)^2),\\
 B_3(x)&=1+N\inf_{g\in\Gamma}2^{t_{\min}(g)}(e+|x-gz|)^2 .
 \end{aligned}
\]
Then \(\min_iB_i(x)\asymp B_1(x)\) uniformly. For \(0\le\kappa<s\), \(\varnothing\ne S_t\subset S^2\),
\[
 \limsup_{t\to\infty}\frac{\log\sup_{x\in S_t}\min_i B_i(x)}{\log N}<s-\kappa
 \quad\Longleftrightarrow\quad
 \exists k>\kappa\quad S_t\subset\mathcal A_t(k)\quad(t\gg1).
                                                               \tag{2}
\]

*Proof.* Every nonzero coordinate of \(a\) has nonzero integer norm, hence \(H(a)\ge1\). Multiplication by a power of the unit \(1+\sqrt2\) preserves \(H(a),d_x(a)\) and gives \(|a|\asymp|a^\bullet|\asymp\sqrt{H(a)}\). Bounded \(H\) therefore gives finitely many representatives in the Minkowski lattice. Since \(H(a)(e+d_x(a))\ge eH(a)\), the minimum exists. Solving \(H(a)(e+d_x(a))\le U\) gives (1) by C1.

For L1 take \(v=\operatorname{Im}w\), \(a=2v\in R^3\), \(n_1=\sigma_1(\operatorname{nrd}w)\), \(h=|R_w x-x|=2|v|d_x(a)/\sqrt{n_1}\). Its smaller bound has nonconstant term
\[
 N\left(e^2|v||v^\bullet|+h^2 n_1\frac{|v^\bullet|}{|v|}\right)
 =\tfrac14NH(a)(e^2+4d_x(a)^2)
 \gg NeD_x(e)
\]
by \(e d\le(e^2+d^2)/2\). Thus the quaternion-axis certificates are explicitly \(H(a)(e^2+4d_x(a)^2)\ll N^{s-1-k}\) at margin \(k\), up to constant factors. For the coarser L1 bound with \(M=|N_{K/\mathbb Q}\operatorname{nrd}w|\), the tests are \(\sqrt M\ll T\) and \(h^2M\ll N^{s-1-k}\).

For the translated Clifford bound at \(y=gz\), \(z=(0,0,1)\), \(j=t_{\min}(g)\), \(\rho=|x-y|\), recenter the chord ball in \(B(y,e+\rho)\). Angular and chord radii agree up to absolute factors at small radii. The nonconstant term is \(\asymp N2^j(e+\rho)^2\); the condition is
\[
 2^j\le T,\qquad \rho\le 2^{-j/2}N^{(s-1-k)/2}-e
\]
up to absolute radius constants. By the integral state identity at depth \(j\), \(a=(\sqrt2)^j y\in R^3\), \(|a^\bullet|=|a|=(\sqrt2)^j\). Thus \(H(a)=2^j\), \(d_x(a)\le\rho\), and \(NeD_x(e)\le N2^j(e+\rho)^2\). Allowing an additional translate at the source only increases the total cost and the recentering radius for the fixed Clifford source \(z\). On the displayed Clifford certificates \(j=O(t)\), so the divisor and polynomial factors are \(N^{o(1)}\). C1 itself gives \(1+NeD_x(e)\); the other expressions dominate it up to an absolute factor. Finally \(NeU=N^{s-k}\), giving (2). \(\square\)

[PROVED] **D1.1a (cap coverings).** Set \(G(y,r)=1+NrD_y(r)\). For chord caps and all \(0<e\le1\),
\[
 \inf_{\substack{\lambda_i\ge0,\ 0<r_i\le1\\
 \sum_i\lambda_i\mathbf1_{B(y_i,r_i)}\ge\mathbf1_{B(x,e)}}}
       \sum_i\lambda_i G(y_i,r_i)\asymp G(x,e).
\]
Thus (2) also holds after arbitrary finite nonnegative cap coverings by the three bounds.

*Proof.* Take a cap \(B(y,r)\) meeting \(B(x,e)\). For each \(a\ne0\), \(d_x(a)\le d_y(a)+e+r\), hence
\[
 e+d_x(a)\le 3\max(1,e/r)(r+d_y(a)),\qquad
 G(y,r)\ge \tfrac13\min(1,r^2/e^2)\,G(x,e).
\]
Since \(\sigma(B(y,r))=r^2/4\), integration of the covering inequality on this single cap \(B(x,e)\) gives \(\sum_{i:B(y_i,r_i)\cap B(x,e)\ne\varnothing}\lambda_i\min(1,r_i^2/e^2)\ge1\). Taking \(B(x,e)\) itself gives the upper bound. \(\square\)

[PROVED] **Lemma D1.1b.** For the maximal quaternion order \(\mathcal O\) of \(\mathrm{clifford}\), define
\[
 F_x(e)=\inf_{w\in\mathcal O\setminus K}\sqrt{M(w)}\left(e+\tfrac12|R_wx-x|\right),\qquad
 M(w)=N_{K/\mathbb Q}\operatorname{nrd}(w).
\]
Uniformly in \(x\) and \(e\),
\[
 F_x(e)\le D_x(e)\le 4F_x(e).
\]
In particular, for fixed \(C\ge0\), any return \(|R_wx-x|\le Ce\) with \(M(w)\le T^2/(4+2C)^2\) implies \(x\in\mathcal A_t(k)\). Conversely, on \(\mathcal R_t(k)\) all \(w\in\mathcal O\setminus K\) satisfy
\[
 |R_wx-x|>\frac{U}{2\sqrt{M(w)}}-2e .
\]

*Proof.* For \(v=\operatorname{Im}w\), \(h=|R_wx-x|\), use \(2v\in R^3\) and
\[
 H(2v)(e+d_x(2v))=4|v||v^\bullet|e+2\sqrt{n_1}|v^\bullet|h
 \le 4\sqrt M(e+h/2).
\]
For \(0\ne a\in R^3\) the pure quaternion \(w=a_1i+a_2j+a_3k\) belongs to \(\mathcal O\), since \(i,j,k\in\mathcal O\). Then \(M=H(a)^2\) and \(h=2d_x(a)\). Take infima. \(\square\)

[PROVED] **D1.2.** With \(s,k,U,T\) as in (1), the normalized area \(\sigma\) and \(\mathcal R_t(k)=S^2\setminus\mathcal A_t(k)\) satisfy
\[
 \begin{aligned}
 \mathcal R_t(k)
 &=\{x:\forall a\in R^3,\ 0<H(a)\le T\ \Longrightarrow             d_x(a)>U/H(a)-e\},\\
 \sigma(\mathcal A_t(k))&\ll U^2T=N^{7s-3-3k}\qquad(T\ge1),\\
 \sigma\big(\{x:x\in\mathcal R_t(k)\text{ for all }t\gg_x1\}\big)&=1 .
 \end{aligned}
\]
If \(T\ge1\), then also
\[
 \#\Big(D_t\cap\bigcup_{x\in\mathcal A_t(k)}B(x,e)\Big)
 \le N^{o(1)}(T^3+NU^2T^2)
 =N^{o(1)}(N^{9s-3-3k}+N^{10s-3-4k})=o(N).
\]
The same \(o(N)\) holds for \(\beta=5/2\) when \(k>0\).
If \(k>3s-1\), \(\mathcal A_t(k)=\varnothing\) for \(t>0\). At \(k=3s-1\) it consists exactly of the directions of vectors of height one and their antipodes. For \(\beta\ge3\), \(\sup_x\#(D_t\cap B(x,e))\gg N^{1-2s}\ge N^s\).

*Proof.* Up to powers of \(1+\sqrt2\), the number of vectors with \(H(a)\le Q\) is \(O(Q^3)\) for \(Q\ge1\), by the balanced representatives in the six-dimensional lattice. For \(h\le H(a)<2h\) each pair of caps in (1) has area \(\ll(U/h)^2\), since \(\sigma\{d_x(a)\le v\}=1-\sqrt{1-v^2}\le v^2\) for \(0\le v\le1\). Summing the dyadic bounds \(O(U^2h)\) for \(1\le h\le T\) gives the area bound. Now \(s<2/5\), hence \(7s-3-3k<-1/5\); sum over \(N=2^t\) and apply Borel--Cantelli.

If \(p\in B(x,e)\), then \(d_p(a)\le d_x(a)+e\). A witness from (1) therefore gives \(d_p(a)\le U/H(a)\). For each \(a\), all such \(p\) lie in the chord caps of radii \(r=\sqrt2 U/H(a)\) around \(y=\pm a/|a|\), with \(D_y(r)\le H(a)r\). By C1 these two caps contain \(\le N^{o(1)}(1+NU^2/H(a))\) states. Summing over the same height layers proves the state bound. The height cutoffs follow from \(H(a)\ge1\). Covering \(S^2\) by \(O(e^{-2})\) caps gives the lower bound from \(|D_t|=6(2N-1)\). \(\square\)

[PROVED] **D1.3.** For \(0\le k<3s-1\) put
\[
 W=\frac{s}{3s-1-k}=\frac1{3-\beta-\beta k}.
\]
For \(x\) outside the projective \(K\)-directions define
\[
 \omega(x)=\limsup_{H(a)\to\infty}\frac{-\log d_x(a)}{\log H(a)},\qquad a\in R^3.
\]
Then
\[
 \begin{array}{rcl}
 \omega(x)<W&\Longrightarrow& x\in\mathcal R_t(k)\quad(t\gg_x1),\\
 \omega(x)>W&\Longrightarrow& x\in\mathcal A_t(k)\quad\text{infinitely often},\\
 x\in\mathbb P^2(K)\text{ up to sign}&\Longrightarrow&x\in\mathcal A_t(k)\quad(t\gg_x1).
 \end{array}                                                     \tag{3}
\]
At \(\omega=W\), (1) gives the finite-scale criterion.
Moreover
\[
 \omega(x)=\tfrac32,\qquad D_x(e)=e^{1/3+o_x(1)}\quad(e\downarrow0)
 \qquad\text{for }\sigma\text{-almost all }x.
\]

*Proof.* If \(x\in\mathcal A_t(k)\) infinitely often, its witnesses must have unbounded height by finiteness at bounded height and \(U\to0\). Since \(H\le N^{3s-1-k}\), \(d_x(a)\le N^{-(1-2s+k)}/H\le H^{-W}\). Conversely choose \(w>W\) with \(d_x(a)\le H^{-w}\) at unbounded height, and \(t\) with \(e\asymp H^{-w}\). Then \(H(e+d_x(a))/U\ll H^{1-w(3s-1-k)/s}\to0\). At a \(K\)-direction take a fixed \(a\) with \(d_x(a)=0\) and use \(T\to\infty\).

For \(h=2^j\), \(w>3/2\), the area of \(\bigcup_{h\le H(a)<2h}\{d_x(a)\le H(a)^{-w}\}\) is \(O(h^{3-2w})\) by D1.2. Borel--Cantelli gives \(d_x(a)\gg_{x,w} H(a)^{-w}\) almost everywhere. Thus
\[
 D_x(e)\gg_{x,w}\inf_{H\ge1}(He+H^{1-w})
 \gg_w e^{1-1/w}.
\]
By C1, \(D_x(e)\ll e^{1/3}\) for every \(x\). At a minimizing \(a\) this gives \(H(a)\ll e^{-2/3}\) and \(H(a)d_x(a)\ll e^{1/3}\ll H(a)^{-1/2}\). Outside the countable \(K\)-directions such witnesses have unbounded height. Hence \(\omega(x)\ge3/2\); letting \(w\downarrow3/2\) gives both metric assertions. \(\square\)

[PROVED] **D1.4.** Let \(b^3-b-1=0\), \(b\in\mathbb R\), and \(x_*=(b^2-1,b,1)/|(b^2-1,b,1)|\). For every \(d>0\), \(k\ge0\), \(x_*\in\mathcal R_t(k)\) for \(t\gg1\). At this centre the optimized C1 allowance has exponent \(1-4s/3\), exceeding \(s\) by \(1-7s/3>1/15\).

*Proof.* By C1, \(D_{x_*}(e)\asymp e^{1/3}\). Thus \(D_{x_*}(e)/U\asymp N^{1-7s/3+k}\to\infty\). \(\square\)
