[PROVED] Let \(b_0=1/20,\ 0<b<2/5,\ B=eN^b\). Let \(\Delta_d\) evaluate the degree-\(\le d\) monomials with \(w_2\)-exponent at most one at \(h_d\) doubled numerators from a packet of length \(O(B)\). For \(\Delta_d\ne0\),
\[
 \begin{aligned}
 h_d&=\binom{d+3}{3}+\binom{d+2}{3}=\sum_{r=0}^d(r+1)^2,\\
 I_d&=\binom{d+2}{3},\qquad L_d=\binom{d+3}{4}+\binom{d+2}{4}=\tfrac{d+1}{2}I_d,\\
 S_d&=3L_d+I_d=\sum_{r=0}^d r(r+1)^2=\tfrac{3d+5}{2}I_d,\\
 \log|{\rm N}\Delta_d|&\le I_d\big[(d+2)b-(d-1)b_0\big]\log N+O(dh_d+h_d\log h_d).
 \end{aligned}                                                        \tag{3}
\]
In particular the upper bound in base \(N\) is \((b-b_0)d^4/6+O(d^3)+o_d(1)\), with \(o_d(1)\to0\) at each fixed \(d\).

*Proof.* Division by the monic equation in \(w_2^2\) gives the indicated normal basis of the filtered quotient. Summing by the two possible \(w_2\)-exponents gives \(h_d\), exponent sum \(I_d\) in \(w_2\), \(L_d\) in each other variable. Normalize each embedding separately by its radius, extracting \(R_\sigma^{S_d}\). At the first place rotate to the midpoint frame, translate to coordinates \((1+r,s,y,z)\), and use
\[
 |r|\ll B^2,\quad |s|\ll B,\quad |y|+|z|\ll e,\qquad
 s^2=-2r-r^2-y^2-z^2 .
\]
Orthogonal substitution, translation and the monic substitution for \(s^2\) have coefficient \(\ell^1\)-cost at most \(C^d\) per column, uniformly in the frame. The resulting square transition determinant costs \(C^{dh_d}\). The reverse substitution gives an inverse at fixed degree. The chart columns are \(r^\ell s^i y^jz^k,\ i\le1,\ \ell+i+j+k\le d\). Hadamard at the two places gives
\[
 |{\rm N}\Delta_d|\le h_d^{h_d} C^{dh_d}(4\sqrt N)^{S_d} B^{2L_d+I_d}e^{2L_d}.
\]
The exponent of \(N\) is \((I_d-L_d)/10+b(2L_d+I_d)\), which equals (3). \(\square\)

[PROVED] With \(q={\rm N}\mathfrak p\),
\[
 \sum_{q\le X}\frac{\log q}{q}=\log X+O(1),\qquad \sum_{q\le X}\log q\ll X.
                                                                    \tag{4}
\]
For \(b_0<b<2/5,\ \gamma>2(b-b_0)/(3\sqrt[3]2),\ D=\lceil N^\gamma\rceil\), a packet as in (3) has a vanishing \(G\in O[w]_{\le D}\setminus(Q)\) with \(\log(2+\|G\|_\pm)\ll_\gamma D^4\log N\).

*Proof.* Rounding coefficients in \(K\) gives norm error \(\le1/2\), hence Euclidean division. For a positive unit \(1<z<\epsilon=1+\sqrt2\), \(z'=\pm z^{-1}\) would give \(0<(z-z')/(2\sqrt2)<1\) integral. Thus every nonzero ideal has a unique generator with \(z>0,\ 1\le z/|z'|<\epsilon^2\). Intersect this sector with \(|zz'|\le X\). Its area is \(c'\,X\), its piecewise smooth boundary length is \(O(\sqrt X)\). Counting translates of a fundamental parallelogram gives \(I(X)=cX+O(1+\sqrt X)\) ideals. The product of the primes in \((n,2n]\) divides \(\binom{2n}n\le4^n\). Summation over dyadic intervals and then powers gives \(\sum_{p^j\le X}\log p\ll X\). The sum of residue degrees over \(p\) is at most two. Thus \(\Psi(X)=\sum_{q^j\le X}\log q\ll X\) and \(\sum_{q^j\le X}q^{-j/2}\log q\ll\sqrt X\) by partial summation. Factorization of ideals yields
\[
 cX\log X+O(X)=\sum_{{\rm N}\mathfrak a\le X}\log{\rm N}\mathfrak a
 =\sum_{q^j\le X}I(X/q^j)\log q=cX\sum_{q^j\le X}q^{-j}\log q+O(X).
\]
The \(j\ge2\) part of the weighted sum is \(O(1)\), proving (4).

Write \(E_s(n)\) for the sum of the first \(n\) total degrees of monomials in \(s\) variables, starting with the constant. Counting by exact degree gives
\[
 E_s(n)=\frac{s}{s+1}(s!)^{1/s}n^{1+1/s}+O_s(n),\qquad E_s(0)=0.
\]
At each odd \(\mathfrak p\), \(4n_t\) is a unit. All shell points are smooth, and there are at most \(q^3+O(q^2)\) residue points. For \(x^2+y^2=c\ne0\) the count is \(q-1\) in the split case and \(q+1\) in the nonsplit case by the norm on \(\mathbb F_{q^2}^{\times}\). The zero target costs at most \(2q\). Only \(O(q)\) first-coordinate pairs give zero residual target. In one class use the three free differences about a sampled point. The fourth is an integral formal series by recursion with a unit partial, converging on \(\mathfrak p\). Reduction modulo successive powers gives uniqueness. Truncating to arbitrary precision, a determinant term using equal parameter monomials in two rows of that class vanishes by alternation. For \(h=h_D\) rows, convexity gives
\[
 v_{\mathfrak p}(\Delta_D)\ge\sum_c E_3(n_c)
 \ge\tfrac34\sqrt[3]6\,h^{4/3}(q^{-1}-O(q^{-2}))-O(h).
\]
Sum with weights \(\log q\) up to \(D\), omitting \(\mathfrak p\mid2\). By (4),
\[
 \log|{\rm N}\Delta_D|\ge \tfrac{\sqrt[3]2}{4}D^4\log D-O(D^4+D^3\log D).
\]
This exceeds (3) for \(N\) large by the strict hypothesis on \(\gamma\). Evaluation thus has rank \(k<h\), also for fewer than \(h\) rows. On independent rows take the signed \(k\)-minors of \(k\) pivot columns and one free column. They give an integral nonzero kernel element, independent of \((Q)\) by normal form. Each minor costs \(O(Dh\log N+h\log h)\) in logarithmic height. Rank zero allows \(G=1\). \(\square\)
