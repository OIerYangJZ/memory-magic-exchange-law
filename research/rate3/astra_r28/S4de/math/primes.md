[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(v'=\sigma_2(v)\), \(\epsilon>0\) fixed, and let \(q=\operatorname N\mathfrak p=[O:\mathfrak p]\) for each nonzero prime ideal. For \(X\to\infty\),
\[
 \sum_{q\le X}\frac{\log q}{q}=\log X+O(1),\qquad
 \#\{\mathfrak p:X<q\le X^{1+\epsilon}\}\gg_\epsilon X.                  \tag{1}
\]
Each such ideal has a generator \(\pi\) with \(|\pi|,|\pi'|\asymp\sqrt q\). For \(0\ne M\in\mathbb Z\), excluding \(\mathfrak p\mid(M)\) removes \(O(\log(2|M|)/\log X)\) ideals. In particular for \(N^\delta\le X\), \(0<|M|\le N^C\), it removes \(O_{C,\delta}(1)\).

*Proof.* Rounding both rational coefficients of \(w\in K\) to the nearest integers gives \(a\in O\) with \(|\operatorname N(w-a)|\le1/2\). Hence \(O\) is norm Euclidean, so all ideals are principal and factor uniquely into prime ideals by Euclidean division and prime factorization of elements. The norm of \((a)\) is \(|aa'|\) by the determinant of multiplication on \(O\). Put \(\lambda=1+\sqrt2\). The units are \(\{\pm\lambda^m:m\in\mathbb Z\}\): reduce any unit using this subgroup to \(1\le u<\lambda\) in the first place. Then \(u'=\pm1/u\) and \(b=(u-u')/(2\sqrt2)\in\mathbb Z\) satisfies \(0\le b<1\), using \(\lambda+\lambda^{-1}=2\sqrt2\). Thus \(b=0\), \(u=1\).

Every nonzero ideal has exactly one generator in the sector
\[
 x=\sigma_1(a)>0,\qquad 1\le x/\sqrt{|xy|}<\lambda,\qquad y=\sigma_2(a).
\]
In particular both absolute values are comparable to the square root of the ideal norm. The sector truncated by \(0<|xy|\le Y\) is a dilation by \(\sqrt Y\) of two bounded regions with piecewise smooth boundary. Its area is \(2Y\log\lambda\) by \((x,y)=(\sqrt t\,u,\pm\sqrt t/u)\), \(0<t\le Y,\ 1\le u<\lambda\), with absolute Jacobian \(1/u\). The lattice \((a,a')\) has covolume \(2\sqrt2\). Tiles by its fixed fundamental parallelogram give a count differing from area divided by covolume by \(O(1+\sqrt Y)\): only tiles within bounded distance of the boundary contribute to the difference, and that neighborhood has area \(O(1+\sqrt Y)\) by covering arcs of unit length by balls of fixed radius. Thus
\[
 A(Y)=\#\{0\ne I\subset O:[O:I]\le Y\}=cY+O(1+\sqrt Y),\qquad
 c=\frac{\log\lambda}{\sqrt2}.
\]

Every prime ideal lies over a rational prime \(p\) because its quotient is a finite field. There are at most two above \(p\), with \(q=p^f,\ 1\le f\le2\), by \(O/(p)=\mathbb F_p[U]/(U^2-2)\). Write \(\psi(Y)=\sum_{p^b\le Y,b\ge1}\log p\). For \(n\ge1\),
\[
 \psi(2n)-\psi(n)\le\log{2n\choose n}\le2n\log2,
\]
since each prime power in \((n,2n]\) contributes one to the corresponding prime valuation of the binomial coefficient, by the factorial floor differences, all nonnegative. Dyadic summation gives \(\psi(Y)\ll Y\). Consequently
\[
 \Psi(Y)=\sum_{q^b\le Y,b\ge1}\log q\le4\psi(Y)\ll Y.
\]
Using the factorization of ideals and multiplicativity of the principal ideal norm,
\[
 \sum_{\operatorname NI\le X}\log\operatorname NI
 =\sum_{q^b\le X,b\ge1}\log q\, A(X/q^b)
 =cX\sum_{q^b\le X,b\ge1}\frac{\log q}{q^b}+O(X).
\]
Indeed the error is \(O(\Psi(X)+\sqrt X\int_{1^-}^X t^{-1/2}\,d\Psi(t))=O(X)\) by partial summation. The left side equals \(A(X)\log X-\int_1^X A(t)\,dt/t=cX\log X+O(X)\). The terms \(b\ge2\) in the weighted sum have bounded total by comparison with \(\sum_{n\ge2}(\log n)/n^2\), since there are at most two primes above each rational prime. This proves the first equality of (1).

Subtracting at \(X,X^{1+\epsilon}\) gives \(\epsilon\log X+O(1)\), with each summand at most \((1+\epsilon)(\log X)/X\). This proves the count. For \(\mathfrak p\mid(M)\) in that interval one has \(p\mid M\), \(p>\sqrt X\), giving the exclusion bound by multiplying the distinct such \(p\). \(\square\)
