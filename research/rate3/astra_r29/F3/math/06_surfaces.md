[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\). In \(\mathbb P^4_K\) with homogenizing coordinate \(x_0\), let \(S=V(F,G)\) be a geometrically integral complete intersection, \(\deg F=2,\ \deg G=m/2\ge2\), \(m\) fixed. Suppose \(F=0\) is nonsingular, \(F(0,x)\) is positive definite at both real embeddings, and \(F,G\) have integral coefficients of absolute values at most \(N^C\) at both places. Let \(P\) be a finite subset of the affine \(O\)-points with
\[
 |x_i^\sigma|\le H_i,\qquad N^C\ge H_1\ge H_2\ge H_3\ge H_4\ge2,\qquad
 \sup_{\dim_{\mathbb R}\Pi=2}\#(P\cap\Pi)\le N^{o(1)} .
\]
Then
\[
 \begin{aligned}
 m=4:\quad &\#P\le N^{o(1)} H_2 H_4,\\
 m\ge6:\quad &\#P\le N^{o(1)}
 \min\{H_4^2 H_2^{1/2},\,W^2+W H_2^{1/2}\},\qquad
 W=(H_2H_3)^{1/\sqrt m}.
 \end{aligned} \tag{1}
\]
In particular \(H_i=N^{t_i/2}\) with \(\sum_i t_i\le3\eta+o(1)\) gives \(\#P\le N^{3\eta/4+o(1)}\).

*Proof.* Write \(S_\infty=S\cap V(x_0)\). The binary linear system spanned by \(x_3,x_4\) has as its common zeros at infinity the line \(x_0=x_3=x_4=0\), which is defined over \(\mathbb R\) and is not contained in \(F=0\). Thus when \(m\ge6\) some \(u=x_3+a x_4,\ a=O_m(1)\) integral, contains no component of \(S_\infty\) in its zero set. Indeed each of the at most \(m\) components excludes at most one \(a\). When \(m=4\) take \(u=x_4\). If it vanishes on a component of \(S_\infty\), that component is the conic \(x_0=x_4=F=0\), by its nonsingular ternary form. Each proper hyperplane section \(x_4=b x_0\) then has residual affine curves of total degree at most two, each in a plane. These sections are proper since the ideal of \(S\) has no linear form. There are \(O(H_4^2)\) values of \(b\) by the two-place integer norm spacing, proving (1) in this case.

Otherwise \(S_\infty\cap V(u)\) has at most \(m\) geometric points. Some \(v=x_2+b x_3+b^2 x_4,\ 0\le b\le 2m\) integral, misses all of them. The common base point of its coefficient forms would be \([0:1:0:0:0]\), outside \(F=0\). Thus the affine map \((u,v)\) has no fibre points at infinity. A projective generic fibre of \([x_0:u:v]\) in its plane is cut out by two forms of degrees \(2,m/2\) with no common component. In fact any curve in the affine fibre would acquire a point at infinity, and the intersection of the two forms in a projective plane has length \(m\) by the Hilbert series \((1-T^2)(1-T^{m/2})/(1-T)^3\), from multiplication successively by the forms. The map is dominant, and the generic affine algebra is a domain by localization. It is a separable field of degree \(m\) over \(K(u,v)\). An integral form \(y=x_1+c x_2+c^2 x_3+c^3 x_4,\ 0\le c\le 3{m\choose2}\) separates the \(m\) geometric generic points, by excluding roots of their pairwise differences. Thus \(y\) has degree \(m\) over \(K(u,v)\).

Set \(H_u=H_4\) for \(m=4\) and \(H_u=H_3\) for \(m\ge6\). Put \(W=(H_uH_2)^{1/\sqrt m}\) in both cases. Use the independent evaluation columns
\[
 u^i v^j y^l,\qquad i+j+l\le D,\quad l<m .
\]
Their number \(h=mD^2/2+O_m(D)\), the sums of \(i,j\) each equal \(mD^3/6+O_m(D^2)\), and the sum of \(l\) is \(O_m(D^2)\). Let \(E(n)\) be the sum of the \(n\) least total degrees of distinct monomials in two variables. Counting by level yields \(E(n)=c_2 n^{3/2}+O(n)\), \(c_2=2\sqrt2/3\), \(E(h)=m^{3/2}D^3/3+O_m(D^2)\). For \(D\ge 2m\) the determinant on any \(h\) points, if nonzero, satisfies
\[
 \frac{\log|N_{K/\mathbb Q}\Delta|}{E(h)}
 \le\log W+O_{m,C}\big(1+D^{-1}\log N\big).                     \tag{2}
\]
Indeed at each place \(|u|\ll_m H_u,\ |v|\ll_m H_2,\ |y|\ll_m H_1\), and the logarithm of the Hadamard factorial loss is \(O(h\log h)\).

Fix \(0<\epsilon<1\). For any fixed \(\theta>0\), the finite-field estimate of \(\texttt{07_reduction.md}\) gives \(b\ne0,\ \log|N_{K/\mathbb Q}b|\ll_{m,C,\theta}\log N\), excluding also a bounded list of small primes, such that \(\#S_{\rm aff}(\mathbb F_q)\le(1+\theta)q^2\) away from \(b\). Singularity is contained in a proper section by a Jacobian minor of bounded degree. Such a minor exists since the generic fibre just computed is separable and cut out scheme-theoretically by the two equations in its two dependent coordinates. The bounded-degree curve estimate of \(\texttt{02_packets.md}\), including the plane hypothesis, bounds the singular points by \(N^{o(1)}H_2^{1/2}\). At each other point \(z\) fix a nonzero affine Jacobian minor \(b_z\in O\) with \(\log|N_{K/\mathbb Q}b_z|=O_{C,m}(\log N)\).

For any \(c\in O\setminus0\) of this logarithmic height, (1) of \(\texttt{01_global_determinant.md}\) gives
\[
 \sum_{\mathfrak p\mid c}\frac{\log q_{\mathfrak p}}{q_{\mathfrak p}}
 \le 2\log\log N+O(1).
\]
Indeed split at \(q=(\log N)^2\), using \(\sum_{\mathfrak p\mid c}\log q\le\log |N_{K/\mathbb Q}c|\) above the split. Consequently every smooth point can be assigned a prime \(\mathfrak l\nmid bb_z,\ L=N\mathfrak l\le(\log N)^4\). There are \(N^{o(1)}\) choices. Fix one and retain only the points assigned to it.

For a smooth class at \(\mathfrak p\), about any actual point in that class, the two dependent coordinates are integral power series in the two free differences over the completed local ring. Equating homogeneous terms determines successive coefficients by the same invertible Jacobian minor. For inputs in \(\mathfrak p\) convergence follows by degree. Uniqueness follows by subtracting the equations, whose matrix of coefficients in the dependent differences is invertible modulo \(\mathfrak p\). For \(r\) rows congruent modulo \(\mathfrak p^k,\ k\ge1\), at this smooth class, row expansion through finite precision gives order at least \(kE(r)\) for every \(r\)-rowed integral polynomial evaluation minor. Repeated parameter monomials give proportional rows. A fixed smooth class modulo \(\mathfrak l\) has at most \(L^{2(k-1)}\) occupied lifts modulo \(\mathfrak l^k\) by the free coordinates.

For \(h\) rows in a single \(\mathfrak l^k\)-class put \(M=L^k\), also allowing the root \(k=0\). At \(\mathfrak p\nmid b,\ \mathfrak p\ne\mathfrak l\), let \(h_{\mathfrak p}\) count the rows with \(\mathfrak p\nmid b_z\). Block expansion by smooth classes, the finite-field estimate and convexity give
\[
 v_{\mathfrak p}(\Delta)\ \ge\
 \frac{c_2 h_{\mathfrak p}^{3/2}}{\sqrt{1+\theta}\,q_{\mathfrak p}}-O(h).
\]
With \(s=h_{\mathfrak p}/h\), \(s^{3/2}\ge1-3(1-s)/2\). Sum over \(q_{\mathfrak p}\le D\), averaging the excluded-prime deficits row by row with \(c=bb_z\) in the preceding logarithmic bound. The \(O(h)\) errors cost \(O(hD)\) by (1) of \(\texttt{01_global_determinant.md}\). Add the \(\mathfrak l\)-term \(E(h)\log M\). For a nonzero determinant this gives
\[
 \frac{\log|N_{K/\mathbb Q}\Delta|}{E(h)}
 \ge\log M+(1+\theta)^{-1/2}\log D-O_{m,C,\theta}(1+\log\log N).
 \tag{3}
\]
The relative error \(O_m(D^{-1})\) in replacing \(c_2h^{3/2}\) by \(E(h)\) costs \(O_m((\log D)/D)\).

At modulus \(M\) take \(D=\max(D_0,\lceil W N^\epsilon/M\rceil)\). Choose \(D_0=D_0(m,C,\epsilon)\) so the \(D^{-1}\log N\) term of (2) is at most \(\epsilon\log N/4\). Choose \(\theta=\theta(m,C,\epsilon)>0\) so \([1-(1+\theta)^{-1/2}]\log D\le\epsilon\log N/4\) uniformly, since \(D\le N^{2C+2}\) for large \(N\). Then (2) and (3) are incompatible for large \(N\). At each occupied node a nonzero combination of the columns therefore vanishes at all its points. It restricts nontrivially to \(S\) by independence. Its curve components have total degree at most \(mD\). Multiplication by the homogenized equation is injective on the graded surface ring, so its Hilbert-series difference has linear Hilbert-polynomial coefficient at most \(mD\). Passing to the reduced union of curves only decreases dimensions, and the degrees of distinct curves add by the exact sequence for their union and finite intersection. Every smooth sample point of the section lies on one of these curves. Indeed its completed local ring on \(S_{\bar K}\) is \(\bar K[[s,t]]\) by the invertible minor. An isolated zero of the section \(f\) there would imply that the quotient by \(f\) has finite length \(A\), since a power of the maximal ideal would vanish in it. As \(f\) is a nonunit and a nonzero series, the quotient by \(f^k\) would then have length \(kA\) by multiplication. It surjects onto the quotient by \((s,t)^k\) of length \(k(k+1)/2\), a contradiction. The zero formal series also has infinite quotient length.

Start at \(M_0=1\), advance by steps of \(\max(1,\lfloor\epsilon\log N/\log L\rfloor)\) in \(k\), truncating the last step at the first \(L^k\ge W N^\epsilon\). There are \(O_{m,C,\epsilon}(1)\) levels, \(M_j/M_{j-1}\le N^\epsilon,\ M_J\le W N^{\epsilon+o(1)}\), and \(D(M_J)=O_{m,C,\epsilon}(1)\). There are \(O_\theta(M_j^2)\) occupied nodes by the smooth lift bound and the count modulo \(\mathfrak l\). In each child, points belonging to distinct geometric component curves from the parent and child sections cost \(O_m(D(M_{j-1})D(M_j))\) in total, by the degree product intersection bound for distinct curves. For distinct irreducible curves \(C_1,C_2\) a generic plane projection separates their finite intersections and maps a chosen point of \(C_1\setminus C_2\) outside the image of \(C_2\), since its fibre through that point has codimension two and misses \(C_2\) generically. The image degrees are at most the original degrees by hyperplane sections. The plane resultant therefore bounds the number of intersections by \(\deg C_1\deg C_2\). Summing these products over distinct parent-child component pairs gives the asserted cost even if their two lists have common components. Since
\[
 D(M_j)\ll_{m,C,\epsilon}N^{o(1)}W N^\epsilon/M_j
\]
through the last level, the sum of these costs is \(O_{m,C,\epsilon}(W^2 N^{3\epsilon+o(1)})\). At each edge of the path of a surviving point, the nonempty parent and child lists of components through the point have no distinct pair. Both are therefore the same singleton throughout the path. There are \(O_{m,C,\epsilon}(W N^\epsilon)\) candidate root components and each surviving component has bounded degree by the leaf bound. By \(\texttt{02_packets.md}\) each costs \(N^{o(1)}H_2^{1/2}\), uniformly in its coefficients. Including the singular points and summing over \(\mathfrak l\), then letting \(\epsilon\downarrow0\), gives
\[
 \#P\le N^{o(1)}(W^2+W H_2^{1/2}).
\]
For \(m=4,\ W=(H_2H_4)^{1/2}\ge H_2^{1/2}\). For \(m\ge6\) slicing also at each \(x_4=b\) costs \(O(H_4^2)\) values times \(N^{o(1)}H_2^{1/2}\) by the same bounded-degree curve estimate. This proves (1).

Finally put \(u_2=t_2,\ v_3=t_3,\ w_4=t_4,\ T=2u_2+v_3+w_4\le3\eta+o(1)\). For \(m=4\) the exponent in (1) is \((u_2+w_4)/2\le T/4\). For \(m\ge6\), if \(w_4+u_2/4>T/4\), then \(3w_4>u_2+v_3\) and
\[
 T>(7u_2+4v_3)/3\ge4(u_2+v_3)/\sqrt6,\qquad
 T\ge u_2+2(u_2+v_3)/\sqrt6 .
\]
The first non-strict inequality follows from \(u_2\ge v_3\) and \(11/3>8/\sqrt6\). Otherwise the slicing exponent is at most \(T/4\). This proves the asserted packet exponent. \(\square\)
