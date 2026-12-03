[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(q_{\mathfrak p}=\#(O/\mathfrak p)\). Then
\[
 \sum_{q_{\mathfrak p}\le X}\frac{\log q_{\mathfrak p}}{q_{\mathfrak p}}
 =\log X+O(1),\qquad
 \sum_{q_{\mathfrak p}\le X}\log q_{\mathfrak p}=O(X).
 \tag{1}
\]

*Proof.* Rounding the two rational coefficients of an element of \(K\) gives remainder \(u+v\sqrt2\) with \(|u^2-2v^2|\le1/2\). Thus \(O\) is norm-Euclidean. Its units positive at the first embedding are \(\epsilon^k\), \(\epsilon=1+\sqrt2\). Indeed for \(1<z<\epsilon\) a unit, both \((z-z^{-1})/(2\sqrt2)\) and \((z+z^{-1})/(2\sqrt2)\) belong to \((0,1)\), whereas one is the integral coefficient of \(\sqrt2\) in \(z\). Each nonzero ideal has exactly one generator \(z\) with \(z>0,\ 1\le z/|z'|<\epsilon^2\), where \(z'=\sigma_2 z\). The region \(|zz'|\le X\) in this sector is the dilation by \(\sqrt X\) of a bounded region of positive area with piecewise smooth boundary. Tiling by fundamental parallelograms of \(O\) in its two embeddings gives
\[
 I(X)=\#\{\mathfrak a\ne0:N\mathfrak a\le X\}=cX+O(\sqrt X+1),\qquad c>0 .
\]
For rational primes, \(\sum_{n<p\le2n}\log p\le\log {2n\choose n}\le 2n\log2\). Dyadic summation gives \(\sum_{p\le X}\log p=O(X)\). Summing over powers gives \(\sum_{p^k\le X}\log p=O(X)\). For each rational prime the sum of the residue degrees of the prime ideals above it is at most two, so \(\Psi(X)=\sum_{q_{\mathfrak p}^k\le X}\log q_{\mathfrak p}=O(X)\). Partial summation gives \(\sum_{q_{\mathfrak p}^k\le X}q_{\mathfrak p}^{-k/2}\log q_{\mathfrak p}=O(\sqrt X)\). By partial summation with \(I(X)\) and by unique ideal factorization,
\[
 \begin{aligned}
 cX\log X+O(X)
 &=\sum_{N\mathfrak a\le X}\log N\mathfrak a\\
 &=\sum_{q_{\mathfrak p}^k\le X}\log q_{\mathfrak p}\ I(X/q_{\mathfrak p}^k)
 =cX\sum_{q_{\mathfrak p}^k\le X}\frac{\log q_{\mathfrak p}}{q_{\mathfrak p}^k}+O(X).
 \end{aligned}
\]
The terms \(k\ge2\) sum to \(O(\sum_{n\ge2}n^{-2}\log n)=O(1)\). \(\square\)

[PROVED] Put \(N=2^t,\ e=N^{-2/5},\ 1/20<\eta<2/5,\ B=eN^\eta\), and
\[
 c_*=\frac{2}{3\sqrt[3]2},\qquad
 \gamma>c_*(\eta-1/20),\qquad D=\lceil N^\gamma\rceil .
\]
Let \(Z\subset O^4\) consist of the doubled signed fixed-norm numerators in a critical cap and any phase interval of length \(O(B)\). Write \(Q(Z_1,\ldots,Z_4)=\sum_i Z_i^2-4n_t\), where
\[
 n_t=\begin{cases}2^{t/2}&2\mid t,\\
 (2+\sqrt2)2^{(t-1)/2}&2\nmid t.\end{cases}
\]
For all sufficiently large \(N\) there exists \(G\in O[Z_1,\ldots,Z_4]\setminus(Q)\) with
\[
 G|_Z=0,\qquad \deg G\le D,\qquad
 \max_{\sigma,\alpha}\log(2+|\sigma[G]_\alpha|)\ll_\gamma D^4\log N .
 \tag{2}
\]

*Proof.* Use the monomials of degree at most \(D\) with second exponent at most one. Division by the monic quadratic in \(Z_2\) gives a basis modulo \(Q\) through degree \(D\). The dimension \(h\), sum \(I\) of second exponents, sum \(L\) for each other exponent, and sum \(S\) of ordinary degrees are
\[
 h={D+3\choose3}+{D+2\choose3}=\tfrac13D^3+O(D^2),\quad
 I={D+2\choose3},\quad L={D+3\choose4}+{D+2\choose4}
 =\tfrac{D+1}{2}I,\quad S=3L+I .
\]
Consider the evaluation determinant \(\Delta\in O\) of any \(h\) rows. At each place divide rows' point coordinates by \(R_j=2\sqrt{\sigma_j(n_t)}\asymp N^{1/4}\), extracting \(R_j^S\) from the determinant. At the first place rotate the unit sphere to put the phase midpoint at the first coordinate axis and its fibre tangent at the second. In the coordinates \((1+r,s,u,v)\) the Hopf-cap bound gives \(|u|+|v|\ll e,\ |s|\ll B\). The core projection has length \(1+O(e^2)\), hence \(|r|\ll B^2\). The chart basis consists of
\[
 r^\ell s^i u^j v^k,\qquad i\le1,\quad \ell+i+j+k\le D .
\]
The original normalized monomials are combinations of the chart basis with coefficient \(\ell^1\)-norm \(\le C^D\) for an absolute \(C\). Affine rotation contributes at most \(C_1^D\) by multiplicativity of the coefficient norm. Replacing the factors \(s^{2\lfloor m/2\rfloor}\) in \(s^m\) by \((-2r-r^2-u^2-v^2)^{\lfloor m/2\rfloor}\) contributes at most \(5^{D/2}\). The determinant of the change of basis is bounded by \(C^{Dh}\) by the column norm bound. With constants uniform in \(D\), Hadamard's inequality at the two places now gives
\[
 \begin{aligned}
 |\sigma_1\Delta|&\le \exp(O(Dh+h\log h))R_1^S B^{2L+I}e^{2L},\\
 |\sigma_2\Delta|&\le h^{h/2}R_2^S,\\
 \log |N_{K/\mathbb Q}\Delta|
 &\le I[(D+2)\eta-(D-1)/20]\log N+O(Dh+h\log h)\\
 &=\tfrac16(\eta-1/20)D^4\log N+O_\eta(D^3\log N+D^4+D^3\log D)
 \quad(\Delta\ne0).
 \end{aligned} \tag{3}
\]

Fix an odd prime ideal \(\mathfrak p\), put \(q=q_{\mathfrak p}\). The shell reduces to a smooth affine quadric since \(4n_t\) is a unit there. It has at most \(q^3+O(q^2)\) residue classes. Indeed \(x^2+y^2=s\ne0\) has \(q\pm1\) solutions. If \(-1\) is a square, factor into two independent linear forms. Otherwise this is the norm on \(\mathbb F_{q^2}^\times\), with kernel of size \(q+1\) and full image since the multiplicative group is cyclic. For \(s=0\) there are at most \(2q\) solutions. In fixing the first two coordinates only \(O(q)\) pairs make the residual target zero, since the shell level is nonzero.

For a class with \(n\ge1\) selected rows let \(E_3(n)\) be the sum of the \(n\) least total degrees of distinct monomials in three variables. Define \(E_3(0)=0\). Counting \({j+2\choose2}\) terms of degree \(j\) gives
\[
 E_3(n)=\tfrac34\sqrt[3]6\,n^{4/3}+O(n).
 \tag{4}
\]
In this class some partial of \(Q\) is a unit. Around one selected integral row the corresponding coordinate is a power series over the completed local ring in the other three coordinate differences. Each homogeneous coefficient is determined inductively by division by that unit partial. The series converges on differences in \(\mathfrak p\), and uniqueness there follows by subtracting two solutions in the given residue class and factoring their square difference. Expanding the rows of the determinant to any finite \(\mathfrak p\)-adic precision, every nonzero term uses different parameter monomials for the rows within each class, since equal monomials there give proportional rows. Thus with class sizes \(n_j\),
\[
 v_{\mathfrak p}(\Delta)\ge \sum_j E_3(n_j)
 \ge \tfrac34\sqrt[3]6\,h^{4/3}\,(q^{-1}-O(q^{-2}))-O(h).
\]
The second inequality follows from convexity and \(\#\{j\}\le q^3+O(q^2)\). If \(\Delta\ne0\), summing for \(q\le D\), omitting \(\mathfrak p\mid2\), gives by (1)
\[
 \begin{aligned}
 \log |N_{K/\mathbb Q}\Delta|
 &\ge \tfrac34\sqrt[3]6\,h^{4/3}(\log D-O(1))-O(hD)\\
 &=\tfrac{\sqrt[3]2}{4}D^4\log D-O(D^4+D^3\log D).
 \end{aligned} \tag{5}
\]
Here \(\sum_{\mathfrak p}\log(q_{\mathfrak p})/q_{\mathfrak p}^2<\infty\) by (1). As \(\log D=(\gamma+o(1))\log N\), (5) contradicts (3). Thus the evaluation matrix has rank \(k<h\), including when \(\#Z<h\). For \(k>0\) the signed maximal minors on \(k\) independent rows, \(k\) independent columns and one additional column give a nonzero kernel vector extended by zero in the other columns. The rows evaluated in either embedding have entries \(O(N^{1/4})^D\). Hadamard bounds the logarithmic heights of the minors by \(O(Dh\log N+h\log h)\). For \(k=0\) take \(G=1\). Independence modulo \(Q\) proves (2). \(\square\)
