[PROVED] For \(m\ge2\), \(b\in(\mathbb Z/m)^\times\),
\[
 \lim_{\sigma\downarrow1}\sum_{\ell\ {\rm prime},\ \ell\equiv b\ (m)}
 \ell^{-\sigma}=+\infty .
\]

*Proof.* Write \(H=(\mathbb Z/m)^\times,\ v=|H|\). The characters of a cyclic group are its roots-of-unity characters. Taking products over cyclic factors of \(H\) gives character orthogonality and, for an element of order \(f\), each \(f\)-th root of unity as a character value \(v/f\) times. For \(\Re s>1\), unique factorization gives
\[
 Z(s)=\prod_{\chi\in\widehat H} L(s,\chi)
 =\prod_{\ell\nmid m}(1-\ell^{-f_\ell s})^{-v/f_\ell}
 =\sum_{j\ge1} a_j j^{-s},\qquad f_\ell=\operatorname{ord}_H(\ell).
\]
Here \(a_j\ge0,\ a_{j^v}\ge1\) for \((j,m)=1\). For \(\chi\ne1\) the periodic partial sums of \(\chi\) are bounded. Partial summation continues \(L(s,\chi)\) holomorphically to \(\Re s>0\). The principal factor is \(\zeta(s)\prod_{\ell\mid m}(1-\ell^{-s})\), with a simple pole at one and holomorphic elsewhere in this half-plane, by
\(\zeta(s)=s/(s-1)-s\int_1^\infty\{x\}x^{-s-1}\,dx\).
If any nonprincipal \(L(1,\chi)=0\), then \(Z\) is holomorphic on \(\Re s>0\). Its Taylor series at 2 converges at \(1/v\). Positivity and termwise differentiation at 2 give
\[
 Z(1/v)=\sum_{k\ge0}\frac{(2-1/v)^k}{k!}\sum_j a_j j^{-2}(\log j)^k
 =\sum_j a_j j^{-1/v}\ge\sum_{(u,m)=1}u^{-1}=+\infty .
\]
Thus each nonprincipal Euler logarithm stays bounded as \(\sigma\downarrow1\), by a local holomorphic logarithm near 1 and continuity along the real interval. The prime powers of exponent at least two contribute \(O(1)\). Orthogonality gives
\[
 v\sum_{\ell\equiv b\ (m)}\ell^{-\sigma}
 =\sum_{\chi}\overline{\chi(b)}\log L(\sigma,\chi)+O_m(1)
 =\log(1/(\sigma-1))+O_m(1). \qquad\square
\]

[PROVED] Put \(F=\mathbb Q(\sqrt2)\), \(A=\mathbb Z[\sqrt2]\), \(\mathfrak d=(\sqrt2)\), \(S=2^k,\ k\ge1\). Let \(T\in A\setminus\mathfrak d\) and let \(d=4S^2-T^2\) be totally positive. There is a quaternion algebra \(B/F\) containing \(E=F(\sqrt{-d})\), definite at both real places and isomorphic to \(M_2(F_v)\) at every finite place \(v\).

*Proof.* \(D=\mathrm N_{F/\mathbb Q}d\) is a positive odd integer. By the first assertion and the Chinese remainder theorem choose a rational prime \(\ell\equiv3\bmod8,\ \ell\equiv-1\bmod D\). For every odd prime \(q\mid D\),
\[
 \left(\frac q\ell\right)
 =(-1)^{(q-1)(\ell-1)/4}\left(\frac\ell q\right)
 =(-1)^{(q-1)/2}\left(\frac{-1}q\right)=1 .
\]
Indeed for odd primes \(u\ne v\), multiplication of the residues \(vj\bmod u,\ 1\le j\le(u-1)/2\), folded to \([1,(u-1)/2]\) up to sign, gives
\((v/u)=(-1)^e\), where \(e\) is the number of sign changes. This follows by multiplying the residues and using \(v^{(u-1)/2}=(v/u)\bmod u\) (the nonzero squares are precisely the roots of \(X^{(u-1)/2}-1\)). Summing residues modulo two gives \(e\equiv\sum_{j\le(u-1)/2}\lfloor vj/u\rfloor\bmod2\) for \(v\) odd. Interchanging \(u,v\) partitions the rectangle of \((u-1)(v-1)/4\) lattice points by its diagonal line, giving the displayed reciprocity sign. For multiplier 2 the same folding counts \((\ell-1)/2-\lfloor\ell/4\rfloor\) sign changes, an odd number. Thus \(A/(\ell)=\mathbb F_{\ell^2}\). In this field a nonzero element is a square exactly when its norm to \(\mathbb F_\ell\) is a square, by raising to \((\ell^2-1)/2\). Hence \(-d\bmod\ell\) is a square.

Take \(B=(-d,-\ell)_F=E\oplus E J,\ J^2=-\ell,\ Jz=\bar zJ\). Both entries are negative at each real place. At an odd prime above \(\ell\), the first entry is a square locally. At an odd prime dividing \(d\), the second entry is \(1\) in the residue field, since the rational prime below it divides \(D\). Simple square roots lift by successive linear correction modulo prime powers. At \(\mathfrak d\), \(X^2-TX+S^2\bmod\mathfrak d=X(X-\bar T)\) has distinct roots, which lift by the same correction. Its discriminant \(-d\) is therefore a local square. When one entry \(s^2\) is a nonzero square, represent its generator by \(\operatorname{diag}(s,-s)\) and the other by \(\left(\begin{smallmatrix}0&b\\1&0\end{smallmatrix}\right)\) for its square \(b\). These matrices and their product with the identity span \(M_2\).

At every remaining place the residue characteristic is odd and both entries are units. If \(-d\) is a nonsquare residue, \(x^2+d y^2=-\ell\) has a solution modulo the prime since the sets of residues \(x^2\) and \(-\ell-d y^2\) each have size \((q_v+1)/2\). At least one coordinate is nonzero, so the solution lifts. Multiplication by \(E_v\) and the operator \(z\mapsto(x+y\sqrt{-d})\bar z\) on \(E_v\) give the required matrix algebra, by linear independence of multiplication and conjugate multiplication. \(\square\)
