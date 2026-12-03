[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(h=(\sqrt2)^t\), \(\Sigma=X_1^2+X_2^2+X_3^2-h^2\), and
\[
 Z=\{X=hp:p\in D_t,\ p\in B(x,cN^{-s}),\ p^\bullet\in B(y,cN^{-b})\},
 \qquad s,b\ge0,\quad v=s+b .
\]
Here \(X\in O^3\), \(\Sigma(X)=0\) at both places, \(|h|=|h^\bullet|=\sqrt N\).
If \(v>(4d+5)/(6d+6)\), \(d\ge1\), then
\[
 Z\subseteq V(\Sigma,G),\qquad G\in O[X_1,X_2,X_3]_{\le d},\quad
 \Sigma\nmid G,\quad \max_{\sigma,\alpha}|\sigma(G_\alpha)|\le N^{O_d(1)} .
 \tag{F1}
\]
In particular \(v>2/3\) suffices for some fixed \(d=d(v)\).

*Proof.* Clifford rotations are signed permutations and \(\sqrt2 R_z(\pi/4)\in M_3(O)\). Thus \(h p\in O^3\) for words of length at most \(t\); orthogonality gives \(\Sigma(hp)=0\). Use the reduced monomials of degree \(\le d\) with exponent of \(X_1\) at most one modulo the monic \(\Sigma\). At either real place normalize the radius and rotate the cap centre to the first axis. Write the resulting coordinates as \((1-U,T,Y)\), with
\[
 T^2=2U-U^2-Y^2,\qquad |T|+|Y|\ll_c r,\quad |U|\ll_c r^2,
 \qquad r=N^{-s}\ \text{or}\ N^{-b}.
\]
After extracting column radii in the original basis, both unit basis changes to \(T^iY^jU^l\), \(i\le1\), \(i+j+l\le d\), and their inverses have bounded entries by orthogonal substitution, translation and monic reduction. The degree sums are
\[
 I=\sum i=\frac{d(d+1)}2,\qquad L=\sum j=\sum l
 =\frac{d(d+1)(2d+1)}6 .
\]
Every full evaluation minor in the original integral columns has absolute norm
\[
 \ll_{d,c} N^{I+2L-v(I+3L)}=o(1).
\]
Thus the column rank is deficient. A maximal nonsingular minor and one additional column give a nonzero kernel vector by signed minors, including the empty minor for rank zero. Its entries are in \(O\) of both-place height \(N^{O_d(1)}\); independence of the reduced monomials modulo \(\Sigma\) gives (F1). \(\square\)

[PROVED] Uniformly in the two centres, for fixed \(v\ge 2/3\),
\[
                         |Z|\le N^{(3-4v)_+/10+o(1)} .
 \tag{F2}
\]

*Proof.* Assume first \(v>2/3\). For \(X\mapsto(X,0)\) the common squared norm is \(N\) and all coordinates are integral of both-place height \(O(\sqrt N)\). In a plane spanned by three such points the Cramer's-rule and binary norm argument of E5 therefore gives \(N^{o(1)}\) points; a line meets the sphere at most twice. Thus affine rank \(<3\) suffices. Otherwise fix \(P_0\in Z\). In normal and tangent coordinates at the respective cap centres, differences have widths \(O(\sqrt N r^2),O(\sqrt N r),O(\sqrt N r)\) at each place. Apply these scale factors to the corresponding coordinates of the Minkowski lattice of forms \(l\in O^3\). Its covolume is \(\asymp N^{3-4v}\). If \(\mu_1\le\cdots\le\mu_6\) are the successive Euclidean minima, choose orthonormal coordinates along a flag of independent minimal vectors. Division by \(\mu_i\) in coordinate \(i\) gives a lattice of minimum \(\ge1\), since a vector with last nonzero coordinate \(i\) had length \(\ge\mu_i\). Packing disjoint radius-\(1/2\) balls gives \(\prod_i\mu_i\ll N^{3-4v}\). Among \(2i-1\) real independent vectors at least \(i\) are independent over \(K\). Choose three independent forms successively of scaled lengths \(\lambda_i\le\mu_{2i-1}\). Their pairings with \(X-P_0\) at both places are \(O_c(\lambda_i)\). Full affine rank gives a nonzero integral pairing for each form, hence \(\lambda_i\gg_c1\). Relabel in decreasing order and set \(z_i=l_i(X-P_0)\), \(N^{t_i}=\max(2,\lambda_i)^2\). Then
\[
       t_1\ge t_2\ge t_3\ge0,\qquad
       t_1+t_2+t_3\le 3-4v+O_c(1/\log N).
\]
Thus full rank is impossible for fixed \(v>3/4\). All widths and coordinate heights in the transformed system are \(N^{O_{s,b}(1)}\), by the scale factors, the bounds on the \(\lambda_i\), and adjugates. The transformed sphere is a nonsingular ellipsoid with definite quadratic part at the first place.

By (F1) the points lie on curves of total degree \(\le2d\) in this ellipsoid. The component and section degree bounds of S4al, algebra (A)–(C), give \(O_d(1)\) points on a component not defined over \(K\) by intersecting with its distinct conjugate. Each geometrically integral component defined over \(K\) has even degree since the section at infinity has no real points and its degree counts conjugate pairs with equal multiplicities. A planar component costs \(N^{o(1)}\) by E5. On every other component \(C\), \(m=\deg C\ge4\). Applying the checked curve estimate S4al, algebra (B), in the slice \(z_4=0\) of the ellipsoid obtained by adding \(z_4^2\) to its equation gives
\[
                         |Z_C|\le N^{t_2/m+o(1)} .
\]
For the third width put \(L=z_3\), nonconstant by nonplanarity, and \(n=[K(C):K(L)]\le m\). In characteristic zero the generic fibre has \(n\) distinct geometric points. Only finitely many fibres fail this count or meet the points at infinity on the smooth projective model where \(L\) is finite. For a real regular value beyond the bounded real affine ellipsoid all points in the fibre are nonreal and conjugate-paired. Hence \(n\ge2\). A bounded integral linear form \(Y\) separates the \(n\) generic points: each pair excludes one coefficient hyperplane, and a grid of side \(1+\binom m2\) avoids their union by polynomial interpolation. The monomials \(L^iY^j\), \(j<n,\ i+j\le D\), are independent, with
\[
 H=nD+O_m(1),\qquad \sum i=nD^2/2+O_m(D),\qquad \sum j=O_m(D).
\]
Use the smooth residue classes in the proof of S4al, algebra (B), for this curve in \(z_4=0\). Interpolation there either puts the points in a proper section, costing \(O_m(1)\), or supplies integral equations with a generically nonzero Jacobian minor; its zero locus costs \(O_m(1)\). For each remaining point that proof selects a prime \(p\le(\log N)^3\) avoiding the norm of the minor, and a power \(P=p^j\) in \([N^{t_3/(2n)+\delta},pN^{t_3/(2n)+\delta}]\), \(\delta>0\) fixed. There are \(N^{t_3/n+2\delta+o(1)}\) classes and in each the norm of a nonzero \(H\)-column determinant is at least \(P^{H(H-1)}\) by the one-parameter integral power series. The archimedean norm of the displayed monomial determinant is at most \(O_{D,m}(1)N^{t_3nD^2/2+O_{m,s,b}(D)}\), using the third width for \(L\). For \(D\) sufficiently large in terms of \(m,s,b,\delta\) all these determinants vanish. Independence gives a proper curve section of degree \(O_{D,m}(1)\) per class. Sending \(\delta\downarrow0\) gives
\[
 |Z_C|\le N^{\min(t_2/4,t_3/2)+o(1)},\qquad
 10\min(t_2/4,t_3/2)\le 2t_2+t_3 .
\]
This proves (F2) for \(v>2/3\). For \(v=2/3\) cover the second cap by \(O_c(N^{2\delta})\) caps of radius \(N^{-b-\delta}\), by area comparison for a maximal separated set. Sum (F2) there and let \(\delta\downarrow0\). \(\square\)

[PROVED] Fix \(v>2/3\), \(d\) as in (F1), \(\gamma>0\), \(M=N^\gamma\). A common list of \(O_d(1+\log N)\) odd rational primes \(p\asymp\sqrt M\) contains, for every joint cap patch \(Z\), a prime with
\[
                 \#\{X\bmod pO:X\in Z\}\ll_d p^2\asymp M .
 \tag{F3}
\]
At \(v=2/3\) the same assertion applies separately to the \(O_c(N^{2\delta})\) subpatches of (F2), with \(d=d(2/3+\delta)\).

*Proof.* Divide \(G\) in (F1) by the monic sphere in \(X_3\), obtaining remainder \(A(X_1,X_2)+X_3 B(X_1,X_2)\ne0\) with degrees \(O_d(1)\) and both-place coefficients \(N^{O_d(1)}\). Put
\[
       W=A^2-(h^2-X_1^2-X_2^2)B^2 .
\]
This is nonzero: the factor \(h^2-X_1^2-X_2^2\) defines a nonsingular projective conic after homogenization and has odd valuation at its own prime divisor. Let \(a\in O\setminus\{0\}\) be a coefficient of \(W\); at most \(O_d(\log N)\) rational primes divide \(|\operatorname N(a)|\le N^{O_d(1)}\).

Indeed \(\vartheta(u)=\sum_{p\le u}\log p\asymp u\): the product of primes in \((n,2n]\) divides \(\binom{2n}n\le4^n\), giving the upper bound by dyadic summation, while
\[
 2n\log2-\log(2n+1)\le\log\binom{2n}n
 \le\sum_{p^j\le2n}\log p=\vartheta(2n)+O(\sqrt n\log^2 n)
\]
by factorial valuations. Thus \([u,Cu]\) contains \(\gg u/\log u\) primes for an absolute sufficiently large \(C\). Choose a list exceeding the uniform bound on prime divisors of \(|\operatorname N(a)|\), with \(u=\sqrt M\).

For a list prime \(p\nmid\operatorname N(a)\) and any \(\mathfrak p\mid p\) put \(q=|O/\mathfrak p|\). The reduction of \(W\) is a nonzero polynomial of bounded degree. It has \(O_d(q)\) zeros in \(\mathbb F_q^2\): outside the zeros of one nonzero coefficient as a polynomial in the second variable each first coordinate has \(O_d(1)\) continuations, and the exceptional \(O_d(1)\) first coordinates each cost \(q\). Above each zero the sphere gives at most two choices for \(X_3\). For odd \(p\), \(O/pO=\mathbb F_p[T]/(T^2-2)\) is a product of residue fields of cardinalities multiplying to \(p^2\). Multiplication of the bounds proves (F3). \(\square\)
