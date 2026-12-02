[PROVED] **G1.** Let \(S_d(x),S_\infty(x),J,W\) be as in computation.md, \(d\ge2\) even, \(M=8d\). Set
\[
 x(\theta,\phi)=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta),\qquad
 X_M=\{x(2\arctan(i/M),2\arctan(k/M)):0\le i\le\lceil3M/5\rceil,\ 0\le k\le\lceil M/2\rceil\},\quad i,k\in\mathbf Z .
\]
For \(L=\max_{x\in X_M} S_d(x)/W\),
\[
 L\le\sup_{x\in S^2}S_\infty(x)/W
 \le (1-1/64)^{-2}L + \frac{(t+1)^2(2J)^{16}}{7J^{5/4}d^{14}}. \tag{G1}
\]
Indeed \(D_t=-D_t=C D_t\) for the Clifford group \(C\), by the \(\mathfrak p^t\) state identity M2a. Signed permutations therefore preserve \(S_d\). Each orbit meets \(0\le\theta\le\arccos(1/\sqrt3),\ 0\le\phi\le\pi/4\). There \(\tan(\theta/2)<3/5,\ \tan(\phi/2)<1/2\) (with the same bounds non-strictly on the boundary). Round these parameters to the nearest multiples of \(1/M\). The changes in \(\theta,\phi\) are each at most \(1/M\), and the spherical metric is bounded by \(d\theta^2+d\phi^2\). Thus the mesh radius is at most \(\rho=\sqrt2/M\) modulo signed permutations.

Write \(S_d/W=\|V\|^2\) with \(V_j=\sqrt{(2j+1)/W}\,b_j^8 A_j\), and let \(V(x_0)\) have maximal norm \(B>0\) in the chamber. On the great circle from \(x_0\) to its mesh neighbor, in arc length \(s\), the polynomial \(f(s)=\langle V(x(s)),V(x_0)\rangle/B\) has trigonometric degree \(\le d\), \(f(0)=B\), \(f'(0)=0\), \(\|f\|_\infty\le B\). Bernstein gives \(\|f''\|_\infty\le d^2 B\), so \(\sqrt L\ge (1-d^2\rho^2/2)B\). The case \(B=0\) is immediate. Apply the tail bound of computation.md. \(\square\)

[PROVED] **G2.** For even \(j\), \(m\in4\mathbf N_0,\ k\in2\mathbf N_0,\ m,k\le j\), set
\[
 h_{nk}=[z^n](1+z)^{j+k}(1-z)^{j-k},\qquad
 D_{mk}=2^{-j}h_{j-m,k}\sqrt{\binom{2j}{j+k}/\binom{2j}{j+m}},\qquad c_m=\sqrt{2-\mathbf1_{m=0}} .
\]
Logarithmic differentiation gives \(h_{0k}=1,h_{1k}=2k,\ nh_{nk}=2kh_{n-1,k}+(n-2-2j)h_{n-2,k}\).
In the cosine basis of spectral.md D2.S2 take \(R_{mn}=c_m c_n D_{mn}\), \(T_{mm}=(-1)^{m/4}\), \(e=(1,0,\ldots)^\top\), and
\[
 v_{-1}=0,\quad v_0=(I+2R)e/3,\quad v_{s+1}=2^{-1/2}(I+2R)T v_s-v_{s-1}.
\]
Then
\[
 \frac{A_j(x(\theta,\phi))}{\sqrt N}
  =\sum_{m,k}(2-\mathbf1_{k=0}) c_m(v_t)_m D_{mk}D_{0k}\cos(k\theta)\cos(m\phi). \tag{G2}
\]
Indeed the quarter turn on degree-\(2j\) binary forms in the normalized monomial basis \(\sqrt{\binom{2j}{j+l}}X^{j+l}Y^{j-l}\) gives \(D_{mk}\) by substitution \((X,Y)\mapsto ((X+Y)/\sqrt2,(Y-X)/\sqrt2)\), since \(j-k\) is even. Conjugating a rotation about \(z\) of angle \(\theta\) by a quarter turn about a perpendicular axis gives the polar rotation. In the \((m,0)\) entry the phases converting the quarter turn about \(y\) to one about \(x\) multiply to \(i^{\pm m}=1\); the \(k\) and \(-k\) entries pair to a cosine, and odd \(k\) have zero row-zero factor by parity. Thus the polar column has entries \(\sum_k (2-\mathbf1_{k=0})D_{mk}D_{0k}\cos(k\theta)\). Real cosine projection supplies \(c_m\cos(m\phi)\). Finally \(K_{j,t}=(2j+1)A_j\) and the normalized pole evaluation vector is \(e\); D2.S2 gives G2. The normalized polar evaluation vector has norm at most one, and \(\|v_s\|\le s+1\) by Ramanujan. \(\square\)

[PROVED] **G3.** In the arithmetic of mesh.py, for \(t=8,12\), \(d=2\lceil4J\rceil\), suppose binary64 operations are rounded to nearest with absolute error at most \(2^{-52}|y|+2^{-1074}\) for exact result \(y\), and the scalar interval operations enclose their real values. With \(\widehat L\) the computed mesh maximum,
\[
 |\sqrt{\widehat L}-\sqrt L|<10^{-4}.
\]
Indeed \(j\le166\), \(n=1+\lfloor j/4\rfloor\le42\), \(h=1+j/2\le84\), \(S=2^{112}\). The integer square roots and divisions yield errors \(\le1/S\) in \(D_{mk},\sqrt2\), and \(\le6/S\) per entry in \(R\), since \(|D_{mk}|\le1\). The exact matrix \((I+2R)T/\sqrt2\) has norm at most \(3/\sqrt2\), since \(R\) compresses an orthogonal matrix. Its integer approximation before product rounding has norm below 3 and error at most \((12n+3)/S\). The initial vector error is at most \(5\sqrt n/S\). Each update rounds its vector with error at most \(\sqrt n/S\); hence by induction the error in \(v_s\) is at most \(8000\cdot5^s/S\) for \(0\le s\le12\), using \(\|v_s\|\le13\). The coefficients in G2 have magnitude below 40 and absolute error below \(10^{-14}\) after conversion to binary64. Each mesh cosine is the real part of an integer power of \((M^2-i^2+2iM\sqrt{-1})/(M^2+i^2)\) (respectively with index \(k\)); the one final rounding has absolute error \(\le2^{-52}\).

For \(n'\le84\) the dot-product rounding error is at most \(2n'2^{-52}\sum |a_ib_i|+10^{-300}\) by expanding the successive rounding factors. The inner cosine contraction then has absolute error below \(1.4\cdot10^{-10}\) per entry. In the outer contraction the exact inner entries have magnitude \(\le40h\), giving total error below \(9\cdot10^{-9}\) per mesh value in G2. The scalar factors \(b_j^8\sqrt{(2j+1)/J^{5/4}}\) have magnitude \(<19\); the script checks their enclosing intervals against the rounded values with tolerance \(10^{-14}\). Thus each component error is below \(2\cdot10^{-7}\), using \(|A_j|/\sqrt N\le13\). There are at most 83 components. Nonnegative square summation adds relative norm error below \(200\cdot2^{-52}\) and absolute error below \(10^{-12}\) for subnormals. The reverse triangle inequality proves the bound. \(\square\)

[NUMERICAL] **G4.** In mesh.csv, \((i,k)\in\arg\max_{X_M}\widehat S_d/W\), \(L_{\rm hi}, L_{\rm lo}\) are the endpoints from G1 and G3 rounded outwards to four decimals, and
\[
 \begin{array}{c|cc}
 t& L_{\rm lo}\le\sup_x S_\infty(x)/W&\sup_x S_\infty(x)/W\le L_{\rm hi}\\\hline
 8&0.0080&0.0084\\
 12&0.2284&0.2360
 \end{array}
\]
