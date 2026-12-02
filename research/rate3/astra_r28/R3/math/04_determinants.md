[PROVED] \(\mathbf L_1.\) In the nonlinear case of \(\mathbf D_4\) or \(\mathbf D_5\), given \(P\ge R^\delta,\ \delta>0\) fixed, \(O_{\delta,D_0,C_0}(1)\) rational primes in \([P,8P]\) suffice to assign a prime to each retained smooth integral point. For its assigned \(p\), the point is smooth at every \(\mathfrak p\mid p\), and the total number of occupied classes modulo \(pO\) is \(O_{D_0}(p^4)\).

*Proof.* Clear scalar denominators in \(F,H\), retaining the nonzero \(x_1^2\)-coefficient \(b\) of \(F\). The polynomial \(B={\rm Res}_{x_1}(F,H)\) is nonzero because the irreducible \(F\), primitive with constant leading coefficient, is coprime to the nonzero remainder of \(x_1\)-degree at most one. Fix a nonzero coefficient \(b'\) of \(B\). At a retained point choose a nonzero minor \(J(x)\). The nonzero integer \(N(bb'J(x))\) is \(R^{O_{D_0,C_0}(1)}\) in modulus. At most \(O_{D_0,C_0}(1/\delta)\) primes \(\ge P\) divide it.

For \(\vartheta(s)=\sum_{p\le s}\log p\), \(\vartheta(2n)-\vartheta(n)\le\log\binom{2n}{n}\le2n\log2\). Dyadic summation with roundings gives \(\vartheta(s)\le2s\log2+O(\log^2(2s))\). Also
\[
 2n\log2-\log(2n+1)\le\log\binom{2n}{n}
 \le\sum_{p^i\le 2n}\log p
 \le\vartheta(2n)+O(\sqrt n\log^2(2n)),
\]
since each factorial-valuation difference at \(p^i\) is zero or one. Hence \(\vartheta(8P)-\vartheta(P)\gg P\) and any sufficiently long constant list of distinct odd primes works. Omitting a divisor of the norm omits every prime ideal over it that could annihilate the corresponding factor.

In a residue field of cardinality \(q\), \(B\) remains nonzero. A nonzero bounded-degree polynomial in three variables has \(O_{D_0}(q^2)\) zeros by expanding in one variable, using the root bound where a chosen coefficient is nonzero, and inducting for the exceptional values. Above each zero at most two \(x_1\) solve \(F=0\). Since \(O/pO=\mathbb F_p[s]/(s^2-2)\) is \(\mathbb F_{p^2}\) or \(\mathbb F_p\times\mathbb F_p\), the respective bounds are \(O((p^2)^2)\) and \(O(p^2)^2\). \(\square\)

[PROVED] \(\mathbf L_2.\) For \(H_0\) points in one assigned smooth class and \(H_0\) integral polynomial columns, their determinant \(\Delta\) satisfies
\[
 \Delta\in p^{M_{H_0}}O,\qquad p^{2M_{H_0}}\mid N\Delta,\qquad
 M_{H_0}=\frac{(q-1)q(q+1)}3+qs,\quad
 H_0=\frac{q(q+1)}2+s,\quad 0\le s\le q.
\]

*Proof.* Work in \(A_p=\mathbb Z_p[s]/(s^2-2)\). At a representative among the assigned points, \(\mathbf L_1\) gives a Jacobian minor \(J_0\) with \(p\nmid NJ_0\). Its inverse is \(J_0^\bullet/NJ_0\in A_p\), also when \(p\) splits. Center the two free coordinates there. In each positive total degree in their increments, the equations \(F=H=0\) determine the other two increments by the constant Jacobian matrix of determinant \(J_0\). The resulting series have coefficients in \(A_p\) and converge on \((pA_p)^2\). Two solutions with the same free coordinates and reduction coincide because subtracting their equations multiplies the dependent-coordinate difference by a matrix congruent to that invertible matrix modulo \(p\). Its inverse exists by the geometric series in the complete ring.

Every column now expands in parameter monomials \(s_1^is_2^j\) with entries in \(p^{i+j}A_p\). Modulo any precision only finitely many terms matter, and multilinearity kills repeated monomials. The smallest sum of \(H_0\) distinct monomial degrees, counted with \(i+1\) monomials of degree \(i\), is \(\sum_{i<q}i(i+1)+qs=M_{H_0}\). Thus \(\Delta\in p^{M_{H_0}}A_p\cap O=p^{M_{H_0}}O\), by coefficient comparison in the basis \(1,s\). In particular \(v_{\mathfrak p}(\Delta)\ge M_{H_0}\) for every \(\mathfrak p\mid p\) and \(v_p(N\Delta)\ge2M_{H_0}\) for \(\Delta\ne0\). Finally \(M_{H_0}=(2\sqrt2/3)H_0^{3/2}+O(H_0)\). \(\square\)

[PROVED] \(\mathbf L_3.\) For \(l=x_4,\ m=x_2+k_0x_3\) on the smooth pieces with \([K(X):K(l,m)]\ge4\),
\[
 \log_R(1+\# Z_{\rm sm})\le E_{\rm w}+o(1),\qquad
 E_{\rm w}=\tfrac14 t_1+\tfrac78\sqrt{t_2t_4}.
\]

*Proof.* Over \(K(l,m)\) the coordinate monomials of degree \(\le3\) span a space of dimension at least four. If a degree span stopped growing below four, it would be stable under all coordinates and would contain their algebra, which equals the finite extension field. Select four independent monomials \(b_j\) from this span. All \(b_j l^i m^h\) are independent over \(K\) because \(l,m\) are algebraically independent. Geometric integrality or the binary free basis gives the same independence after extending constants.

For \(0<\epsilon<1\), put \(v=t_4+\epsilon,\ w=t_2+\epsilon\). Take all four sets of columns with \(vi+wh\le n\). Counting unit squares against this triangle gives
\[
 H_0=\frac{2n^2}{vw}+O_\epsilon(n),\qquad
 I=\sum i=\frac{2n^3}{3v^2w}+O_\epsilon(n^2),\qquad
 J=\sum h=\frac{2n^3}{3vw^2}+O_\epsilon(n^2).
\]
Indeed the union of the squares contains the triangle and is contained in the triangle with \(n\) replaced by \(n+v+w\). The integrals of the two coordinates on each square differ from their corner values by \(1/2\). Errors are uniform for bounded widths. Since \(|b_j^\sigma|\ll(1+T_1)^3,\ |l^\sigma|\ll T_4,\ |m^\sigma|\ll_{D_0}T_2\), expansion in each real embedding gives
\[
 \log_R |N\Delta|\le t_4 I+t_2 J+O_\epsilon(n^2)+o_{n,\epsilon}(1)
 \le \frac{4n^3}{3vw}+O_\epsilon(n^2)+o_{n,\epsilon}(1)\qquad(\Delta\ne0).
\]
Choose \(z=\tfrac12\sqrt{vw}+\epsilon,\ P=R^{z/2}\) in \(\mathbf L_1\). By \(\mathbf L_2\),
\[
 M_{H_0}=\frac{8n^3}{3(vw)^{3/2}}+O_\epsilon(n^2),\qquad
 \log_R p^{2M_{H_0}}\ge zM_{H_0}.
\]
The cubic coefficient of the latter exceeds the upper coefficient by \(8\epsilon/(3(vw)^{3/2})\). Take \(n\) sufficiently large in terms of \(\epsilon\) and the degree bounds, then \(R\) sufficiently large. All determinants vanish. The evaluation kernel, including classes of size \(<H_0\), gives an integral polynomial of degree \(O_\epsilon(n+1)\), by minors, vanishing on the class and nonzero on \(X\) by independence. Homogenization cuts \(X\) properly.

By \(\mathbf D_2\) this produces curves of bounded total degree. In each nonempty class take \(x^0\) from the class and use \((x-x^0)/p\in O^4\). Its two-place box size is \(O(1+T_1/p)\), and any plane pulls back to a plane. Thus \(\mathbf C_3\) costs \(O_\epsilon(R^{o(1)}+(1+T_1/p)^{1/2+\epsilon})\) per class. The bounded list and \(O(p^4)\) classes give
\[
 \log_R(1+\# Z_{\rm sm})\le 2z+\tfrac14[t_1-z]_++O(\epsilon)+o_\epsilon(1).
\]
Uniformly, \(z=\tfrac12\sqrt{t_2t_4}+O(\sqrt{\epsilon})\), including \(t_4=0\), and \(\tfrac12\sqrt{t_2t_4}\le t_1\). Taking the upper limit and then \(\epsilon\downarrow0\) proves the assertion. \(\square\)

[PROVED] \(\mathbf L_4.\) With the unweighted columns and the independent plane count one obtains \(11\xi/12+o(1)\) outside the exceptional hyperplanes. With the weighted columns one obtains \(\kappa\xi+o(1)\), \(\kappa=3(2+\sqrt{53})/32\). Both optimizations are sharp for their respective width inequalities.

*Proof.* For four independent basis monomials of bounded degrees \(d_j\), the unweighted family \(b_j l^i m^h,\ i+h\le n-d_j\) has
\[
 H_0=\sum_j\binom{n-d_j+2}{2}=2n^2+O(n),\quad
 I=J=\sum_j\binom{n-d_j+2}{3}=\tfrac23n^3+O(n^2).
\]
Here \(n\ge\max d_j\), and for the binary quadratic pair \(d_j=(0,1,1,2)\) these are exactly \(H_0=2n^2+2n+1,\ I=J=(2n^3+n)/3\). Thus \(q=2n,\ s=n+1\) in \(\mathbf L_2\) and \(M_{H_0}=(8n^3+6n^2+4n)/3\). In general \(M_{H_0}=\tfrac83n^3+O(n^2)\). Take \(z=(t_2+t_4)/4+\epsilon\) in the preceding determinant comparison. The smooth exponent is at most \(E_2=t_1/4+7(t_2+t_4)/16\). Fixing \(x_3,x_4\) gives \(E_1=t_3+t_4\) by H3 and the plane bound. Hence
\[
 \min(E_1,E_2)\le(E_1+8E_2)/9
 =\tfrac{11}{36}\sum t_i-\tfrac1{12}(t_1-t_2)-\tfrac7{36}(t_3-t_4)
 \le11\xi/12+o(1).
\]
Equality in this width estimate occurs at \((25,25,11,11)\xi/24\).

For the weighted exponent put \(\Lambda=(2+\sqrt{53})/32\), so \(\Lambda>1/4\) and \(1024\Lambda^2-128\Lambda-49=0\). The symmetric matrix with diagonal \(1/4,0\) and off-diagonal \(7/16\) has top eigenvalue \(2\Lambda\). On \((\sqrt{t_2},\sqrt{t_4})\) its quadratic form gives
\[
 E_{\rm w}\le(t_1-t_2)/4+2\Lambda(t_2+t_4)\le\Lambda\sum t_i.
\]
At \(q=(2+\sqrt{53})/7\), \((q,1)\) is a top eigenvector, and \((t_i)=3\xi(q^2,q^2,1,1)/(2(1+q^2))\) attains equality. In \(\mathbf D_3,\mathbf D_4\) the proper cuts and the affine slices outside the exceptional hyperplanes have exponents at most \(t_1/4+o(1)\) and \(t_4+o(1)\), respectively, both \(\le3\xi/4+o(1)\). There are at most \(D_0\) prime factors and \(O_{D_0}(1)\) hyperplanes, at most five in \(\mathbf D_5\). This proves both assertions after summation. \(\square\)
