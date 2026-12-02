[PROVED] **D1.3a.** Put \(F=\mathbb Q(\sqrt2),\ R=\mathcal O_F,\ L=F(i),\ S=\mathcal O_L,\ \pi=\sqrt2,\ s=\pi^t,\ N=2^t\). Write
\[
 r_t(w)=\#\{(x,y)\in R^2:x^2+y^2=s^2-w^2\},\qquad
 b_t(u)=\frac16\sum_{|w/s|=u}r_t(w)\quad(0\le u\le1).
\]
Here and below the sum over \(w\) has \(w\in R,\ |w|\le s,\ |w^\bullet|\le s\), with \(\bullet(\sqrt2)=-\sqrt2\). The state-height identity B1.1 and the parity-ball measure in B3.2 give the latitude weights \(b_t(u)\). For
\[
 H_J(u)=\sum_{2\le j\le J,\ 2\mid j}(2j+1)P_j(u)^2
\]
one has, uniformly for \(J\ge J_0\),
\[
 \frac{E^{\rm diag}}{NJ}=\frac1{NJ}\sum_{u}b_t(u)^2H_J(u)
 \asymp \frac1N\sum_w\frac{r_t(w)^2}{\sqrt{1-(w/s)^2}+J^{-1}}.
\]
Indeed the even Legendre polynomials \(\sqrt{4k+1}\,P_{2k}(\sqrt v)\) are the orthonormal Jacobi system on \([0,1]\) for \(dv/(2\sqrt v)\). The uniform Jacobi Christoffel-function estimate at degree \(n=\lfloor J/2\rfloor\), with exponents \((0,-1/2)\) at \((1,0)\), gives
\[
 H_J(\sqrt v)+1\asymp \frac{n}{(\sqrt{1-v}+1/n)^1(\sqrt v+1/n)^0}.
\]
The minimum of the right side tends to infinity. The folding multiplicity is at most two.

[PROVED] **D1.3b.** Let \(A_L(\mathfrak n)=\#\{\mathfrak a\subset S:N_{L/F}\mathfrak a=\mathfrak n\}\) for nonzero integral ideals, \(\chi=\chi_{L/F}\). For \(\Re z>1\),
\[
 \sum_{\mathfrak n}\frac{A_L(\mathfrak n)^2}{(N_F\mathfrak n)^z}
 =\frac{\zeta_L(z)^2}{\zeta_F(2z)(1+2^{-z})},\qquad
 \sum_{N_F\mathfrak n\le X} A_L(\mathfrak n)^2
 \sim \frac{(\operatorname{Res}_{z=1}\zeta_L(z))^2}{(3/2)\zeta_F(2)}X\log X.
\]
Indeed for \(x=(N_F\mathfrak p)^{-z}\) the Euler factors on the left are \((1+x)/(1-x)^3,\ (1-x^2)^{-1},\ (1-x)^{-1}\) for split, inert, ramified \(\mathfrak p\), respectively. The ramified prime is \((\pi)\), \(\zeta_L=\zeta_F L_F(\cdot,\chi)\), and the double-pole Tauberian theorem applies. For \(M=s^2-w^2\ne0\),
\[
 r_t(w)\le 8A_L((M)),\qquad r_t(w)>0\ \Longrightarrow\ r_t(w)\ge 4A_L((M)).
\]
In fact \(S\) has class number one and every totally positive unit of \(R\) is a square. Hence the norm representations in \(S\) form \(A_L((M))\) orbits of \(\mu_8\). For \(v_{\pi}(M)=0\) exactly four of each orbit belong to \(R[i]\): modulo \(\pi S\), the units are \(1,\omega\), \(\omega^2=1\), and \(R[i]=R+\pi S\). For \(v_\pi(M)=1\) none belong, and for \(v_\pi(M)\ge2\) all belong, by the unique ramified prime over \((\pi)\).

[PROVED] **D1.3b′.** For \(J_0\le J\le N\), the unshifted fourth ideal moment gives
\[
 E^{\rm diag}/(NJ)\ll (1+t)^{15/2}.
\]
Indeed \(\sum_{\mathfrak n} A_L(\mathfrak n)^4/(N_F\mathfrak n)^z=\zeta_L(z)^8 V(z)\), with the Euler product of \(V\) absolutely convergent for \(\Re z>1/2\): the first coefficients of the unramified Euler factors of both Dirichlet series are \(16,0\) at split, inert primes of \(F\). Thus \(\sum_{N_F\mathfrak n\le X}A_L(\mathfrak n)^4\ll X(1+\log X)^7\) by the pole Tauberian theorem. In the rectangle \(0<m\le H_1,\ 0<m^\bullet\le H_2\), the number of generators of \(\mathfrak n\) is \(O(1+\log(X/N_F\mathfrak n))\) for \(X=H_1H_2\ge N_F\mathfrak n\): multiply any one by totally positive units \((1+\sqrt2)^{2k}\). Partial summation bounds the fourth moment in that rectangle by \(O(X(1+\log X)^7)\).
Promote to the next even denominator if necessary and put \(D=2^{\lceil t/2\rceil},\ X=4D^2,\ m=D-|w|,\ n=2D-m\), with numerator \(w\) at denominator \(D\). For \(m\ne0\), \((m),(n)\) share only the ramified prime over 2, so \(A_L((mn))=A_L((m)) A_L((n))\). Put \(h=m/D\). In each strip \(\eta/2<h\le\eta\le1\) the fourth moment of \(A_L((m))\) is \(\ll \eta X(1+\log X)^7\) by the rectangle bound. There are \(O(1+\log X)\) nonempty dyadic strips by \(1\le mm^\bullet\le 2D^2h\). The unweighted fourth moment of \(A_L((n))\) is \(\ll X(1+\log X)^7\). Thus
\[
 \sum_{m\ne0}\frac{A_L((mn))^2}{\sqrt h}
 \le\left(\sum_{m\ne0}h^{-1}A_L((m))^4\right)^{1/2}
       \left(\sum_{m\ne0}A_L((n))^4\right)^{1/2}
 \ll X(1+\log X)^{15/2}.
\]
The exact poles contribute \(O(J/N)\) to D1.3a.

[PROVED] **D1.3c.** For \(J_0\le J\le N\),
\[
 \frac{E^{\rm diag}}{NJ}\ll (1+t)^2 .
\]
It suffices to majorize by the full state ball at the smallest even \(t'\ge t\), since \(D_t\subset D_{t'}\), \(2^{t'}\le 2N\). Write \(D=2^{t'/2}\), \(w/D\ge0\), \(m=D-w=a+b\sqrt2\), \(0\le m,m^\bullet\le2D\). For fixed \(b\ne0\) set
\[
 Q_b(X)=(X^2-2b^2)((2D-X)^2-2b^2),\qquad
 \mathcal B_b=\{p:p\mid 2Db(D^2-2b^2)\}.
\]
For \(Q_b(a)\ne0\), \(A_L((m(2D-m)))^2\le f(|Q_b(a)|)\), where \(f\) is multiplicative,
\[
 f(p)=\begin{cases}4&p\equiv1\pmod8,\\0&p\equiv7\pmod8,\\1&\text{otherwise},\end{cases}
 \qquad f(p^k)=(k+1)^8\quad(k\ge2).
\]
Indeed a rational prime of valuation one in the absolute norm has residue degree one, thus splits in \(F\) if odd. Its occupied prime in \(F\) splits in \(L\) for \(p\equiv1\pmod8\) and is inert for \(p\equiv7\pmod8\). At higher valuations, at most two prime ideals above \(p\) occur and each coefficient is at most \(k+1\).

For any interval \(I\subset[-3D,3D]\) with \(D^{3/4}\le |I|\le 3D\), the discriminant-uniform Nair–Tenenbaum inequality (Henriot, *Nair–Tenenbaum bounds uniform with respect to the discriminant*, with erratum) gives
\[
 \sum_{a\in I\cap\mathbb Z} f(|Q_b(a)|)
 \ll |I|(\log(2D))^2\!\prod_{p\in\mathcal B_b}(1+C/p).
 \tag{1}
\]
Translate the integer variable by \(10D\), so \(x\asymp D\), \(y=|I|\gg x^{2/3}\). The two quadratic factors are distinct, irreducible, primitive, monic, of product height \(O(D^4)\), hence \(x\gg \|Q\|^{1/5}\). There is no fixed prime divisor: at \(p=2\) use odd \(a\), at \(p=3\) there are at most two roots, and \(p\ge5\) exceeds the degree. The input \(F(n_1,n_2)=f(n_1 n_2)\) is multiplicative on coprime products with \(f(p^k)\le (k+1)^8\) and \(f(n)\ll_\epsilon n^\epsilon\). For each fixed sufficiently small \(\epsilon>0\), the coprime-product growth condition holds with \(A=2^8\) and \(B=B(\epsilon)\). For the translated polynomials \(R_1,R_2\) the upper bound of the uniform sieve has the form
\[
 \ll y\prod_{p\le x}(1-\rho_b(p)/p)
 \sum_{n_1 n_2\le x} f(n_1 n_2)\,
 \frac{\widehat\rho(n_1,n_2)}
 {\operatorname{lcm}(n_1\operatorname{rad} n_1,n_2\operatorname{rad} n_2)}.
\]
Here the fraction is the density of \(n_i\mid R_i(a),\ \gcd(n_i,R_i(a)/n_i)=1\) for \(i=1,2\). Fixed small-prime factors can be absorbed in the constant. Enlarge the nonnegative divisor sum to its Euler product. For a good prime the local factor is
\[
 (1-\rho_b(p)/p)\left(1+f(p)\rho_b(p)/p+O(p^{-2})\right),
 \quad
 \rho_b(p)=\#\{a\bmod p:Q_b(a)=0\}.
\]
The roots are simple and disjoint, so prime-power densities are at most \(4/p^k\). At a bad prime each valuation tuple of total valuation \(k\ge1\) has density at most \(4p^{-\lceil k/4\rceil}\): factor the monic polynomial over \(\overline{\mathbb Q}_p\) and cover \(v_p(Q_b(a))\ge k\) by the four disks of radius \(p^{-k/4}\). Each nonempty intersection of a disk with \(\mathbb Z_p\) is contained in one class modulo \(p^{\lceil k/4\rceil}\). There are at most \(k+1\) tuples. The sum for \(k\ge1\) after multiplication by \((k+1)^9\) is \(O(1/p)\). For good \(p\equiv1,7\pmod8\), \(\rho_b(p)=4\), and for the other good primes \(\rho_b(p)=0\). Thus the two good first-order terms are \(12/p,-4/p\), giving log exponent \((12-4)/4=2\) by Mertens in progressions. This proves (1), absorbing the missing good factors at excluded primes in the displayed product.

For \(0<|b|\ll D\) that product has bounded average. Indeed choose \(Y=c\log(2D)\) with \(\prod_{p\le Y}p\le D^{1/2}\) for large \(D\). The primes above \(Y\) dividing \(2Db(D^2-2b^2)\) contribute a bounded factor by \(\log |2Db(D^2-2b^2)|\ll\log D\). For odd \(p\le Y\) the polynomial \(b(D^2-2b^2)\) has at most three roots. Expansion of the remaining product over squarefree \(d\mid\prod_{2<p\le Y}p\) gives a normalized sum bounded by \(O(\prod_p(1+3C/p^2))\), since \(d\le D^{1/2}\) and every residue class occurs \(O(D/d)\) times. The prime 2 costs an absolute constant.

Write \(h=1-w/D\), and take dyadic strips \(\eta/2<h\le\eta\le1\). For \(\eta\ge 2D^{-1/4}\), each strip at each \(b\) lies in an interval of length \(\asymp\eta D\) to which (1) applies, after enlarging the interval if necessary. The sum of \(r_{t'}(w)^2\) there is \(\ll \eta D^2(\log(2D))^2\), including \(b=0\) by the pointwise divisor bound \(D^{o(1)}\) at nonzero norms. After the weight in D1.3a the strip costs \(\ll\sqrt\eta(1+t)^2\). For smaller strips, nonzero spacings in the first embedding are at least \(1/(2D^2)\) after division by \(D\), by integrality of the absolute norm. The number of points in a nonempty strip is therefore \(O(D^2\eta)\), since its distance from the exact pole is at least \(1/(2D^2)\). Their total weighted contribution is \(O(D^{-1/8+o(1)})\) by the divisor bound and a geometric sum. The two exact poles cost \(O(J/N)\).

[PROVED] **D1.3d.** Uniformly for \(J_0\le J\le N\),
\[
 \frac{E^{\rm diag}}{NJ}\asymp (1+t)^2 .
\]
Let \(\Gamma_2=\langle CTC TC\rangle\) in \(\mathrm{SO}_3(R[1/2])\), with set products, and let \(S_2=CTCTC\). This is the subgroup of words with an even number of \(T\)'s, since \(T^2\in C\), \(T^{-1}\in CT\), \(C\subset S_2\), and \(TCT^{-1}\subset S_2\). It is infinite and has index at most two in \(\Gamma\). Use the integral restriction of scalars representation in \(\mathrm{GL}_6(\mathbb Z[1/2])\). The identity component of its Zariski closure is perfect. Indeed at either real embedding its closure in \(\mathrm{SO}(3)\) is infinite and contains \(C\). A proper positive-dimensional closed subgroup of \(\mathrm{SO}(3)\) preserves a line (its identity component is a circle), whereas \(C\) preserves none. Thus each algebraic projection is onto \(\mathrm{SO}_3\), also on identity components. The connected solvable radical projects trivially to both simple factors, so is trivial. The squarefree-modulus expansion theorem of Salehi Golsefidy–Varjú (*Expansion in perfect groups*) applies to the fixed symmetric generating set \(S_2\). For squarefree rational \(d\) prime to a fixed integer it gives a uniform gap for the walk on \(\Gamma_2\bmod d\), hence on each transitive quotient set. The same gap up to a fixed factor holds for the walk with law \(\mu_C*\delta_T*\mu_C*\delta_T*\mu_C\), by Dirichlet-form comparison of the positive weights on \(S_2\).

For each \(p\mid d\) choose one \(\mathfrak p_p\mid p\) in \(R\), restricting to \(p\equiv1\pmod8\). Apart from finitely many primes, the image of \(\Gamma_2\) acts transitively on
\[
 \Omega_d=\prod_{p\mid d}\{(x,y,z)\in\mathbb F_p^3:x^2+y^2+z^2=1\}
\]
in the chosen reductions. To see this, identify \(\mathrm{SO}_3(\mathbb F_p)\simeq\mathrm{PGL}_2(\mathbb F_p)\). The order of each local image exceeds 60 eventually: reduce any 61 distinct elements and omit the prime divisors of norms of nonzero differences of matrix entries. The image preserves no isotropic line, since the determinant-one signed permutations are irreducible in three variables in odd characteristic (diagonal signs and cyclic permutations). It cannot be in a dihedral subgroup since \(C\simeq S_4\) has no cyclic subgroup of index at most two. Dickson's subgroup classification over the prime field now gives containment of \(\mathrm{PSL}_2(\mathbb F_p)\). The stabilizer of \((0,0,1)\) is a split maximal torus of order \(p-1\), since \(-1\) is a square. It meets both cosets of \(\mathrm{PSL}_2\) (the determinant on the diagonal torus in \(\mathrm{PGL}_2\)). Witt transitivity for \(\mathrm{SO}_3\) therefore also holds for \(\mathrm{PSL}_2\). For different \(p\), the commutator image maps onto the nonisomorphic simple groups \(\mathrm{PSL}_2(\mathbb F_p)\); their subdirect product is the full product by Goursat's lemma. This proves the simultaneous transitivity.

In normalized counting measure on \(\Omega_d\), let \(P=\Pi_C\), \(A=3P\pi(T)P\) on the range of \(P\). The walk above acts there as \(A^2/9\). Thus every nonconstant eigenvalue of \(A\) has \(|\lambda|\le 3-\gamma\) for fixed \(\gamma>0\), uniformly in \(d\) and the choices. In the Clifford bi-invariant group algebra the radius-one Hecke element is \(3\mu_C*\delta_T*\mu_C\). The shell recurrence on the 3-regular tree gives its parity-ball polynomial \(Q_t\) with convolution identity \(\mu_C\); the finite permutation representation is an algebra homomorphism with \(\mu_C\mapsto P\). Thus normalized parity-ball averaging is \(Q_t(A)P/q_t\). The roots of \(X^2-\lambda X+2\) at such \(\lambda\) have modulus at most \(2-\epsilon\). Consequently
\[
 \left|\frac{\#\{v\in D_t:v\bmod (\mathfrak p_p)\in B\}}{|D_t|}
       -\frac{|B|}{|\Omega_d|}\right|
 \le C e^{-ct}\sqrt{|\Omega_d|}\qquad(B\subset\Omega_d).
\]
Here normalized state counting is normalized parity-ball counting by B3.2. At \(d=1\) take the exact identity. For \(B=\{z\equiv\pm1\bmod\mathfrak p_p\ (p\mid d)\}\) the density equals
\[
 \alpha(d)=\prod_{p\mid d}\alpha_p,\qquad
 \alpha_p=\frac{2(2p-1)}{p(p+1)}.
\]
The two sections \(x^2+y^2=0\) have \(2p-1\) points each and the sphere has \(p(p+1)\) points. Since \(|\Omega_d|\le d^3\), \(\alpha(d)\ge 1/d\), and \(|D_t|=6q_t\), some \(c_0>0\) gives uniformly for \(d\le e^{c_0t}\) at least \(\alpha(d)|D_t|/2\) states satisfying the congruences with the two actual poles removed, for large \(t\).

For a nonpolar represented \(w\), each chosen \(\mathfrak p_p\) with \(w/s\equiv\pm1\) divides \((s^2-w^2)\) and is split in \(L\). Thus D1.3b yields
\[
 r_t(w)\ge4\prod_{p\equiv1\ (8)}\left(1+\sum_{\mathfrak p\mid p}\mathbf1_{w/s\equiv\pm1\ (\mathfrak p)}\right).
\]
Multiply by the state mass at \(w\), sum, expand the product and keep only admissible \(d\le X=e^{c_0t}\). The unweighted moment satisfies
\[
 \frac1N\sum_w r_t(w)^2\gg
 \sum_{\substack{d\le X\ {\rm squarefree}\\p\mid d\Rightarrow p\in\mathcal P}}
     2^{\omega(d)}\alpha(d)\gg (\log X)^2,
\]
where \(\mathcal P\) deletes the finite exceptions from \(p\equiv1\pmod8\). Indeed \(\prod_{p\in\mathcal P,\ p\le Y}(1+2\alpha_p)\asymp (\log Y)^2\). Under its normalized divisor weights the mean of \(\log d\) is \(\sum_{p\le Y,\ p\in\mathcal P}2\alpha_p\log p/(1+2\alpha_p)\ll\log Y\). With \(Y=X^{c_1}\), \(c_1>0\) sufficiently small, at least half the weight has \(d\le X\). D1.3a supplies the lower bound and D1.3c the upper bound.

[OPEN] **D1.3e.** For \(\kappa\in\{1/3,2/5\}\) and \(e\in\{0,1\}\),
\[
 \lim_{t\to\infty,\ t\equiv e\ (2)}
 \frac{E^{\rm diag}_t(2^{\kappa t})}{2^{(1+\kappa)t}t^2}
 =c_{e,\kappa}\in (0,\infty).
\]
