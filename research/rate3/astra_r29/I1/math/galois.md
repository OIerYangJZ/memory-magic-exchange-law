[PROVED] Let \(K=\mathbb Q(\sqrt2),\ A=\mathbb Z[\sqrt2],\ \tau(\sqrt2)=-\sqrt2\). Write \(\mathbb H(B)=B+B\mathbf i+B\mathbf j+B\mathbf k\) with Hamilton multiplication, quaternion conjugation \(q\mapsto\bar q\), \(\nu(q)=q\bar q\), and \(h(q)=q\mathbf k\bar q\) for \(q\in S^3\). For the doubled numerators put
\[
 N=2^j,\quad m=4n_j,\quad m\tau(m)=16N,\quad
 X=\{z\in\mathbb H(A):\nu(z)=m\},\quad
 x_+(z)=h(z^+/\sqrt{m^+}),\quad x_-(z)=h(z^-/\sqrt{m^-}).
\]
For \(z\in X\),
\[
 L(z)=\overline{\tau(z)}z
 =u+\sqrt2(v_1\mathbf i+v_2\mathbf j+v_3\mathbf k),\qquad
 (u,v_1,v_2,v_3)\in\mathbb Z^4,\quad u^2+2|v|^2=16N .
\]
Every fibre of \(L|_X\) has size at most \(24\). Uniformly for intervals \(I\subset[0,4]\),
\[
 \#\{z\in X:|x_+(z)-x_-(z)|^2\in I\}
 \le (1+N|I|)N^{o(1)}.                                      \tag{1}
\]
In particular, intersecting any Hopf cap or coset tube with
\(\min_{s=\pm1}|x_+(z)-s x_-(z)|\le N^{-d}\) gives at most
\((1+N^{1-2d})N^{o(1)}\) points. The exponents at
\(d=17/50,3/8,2/5\) are \(8/25,1/4,1/5\), respectively.

*Proof.* \(\tau L=\bar L\) and \(\nu(L)=\tau(m)m\).
For \(L(z')=L(z)\), set \(g=z'z^{-1}\).
Then \(\overline{\tau(g)}g=1=\bar g g\), so \(\tau(g)=g\).
Since \(m^{-1}=\tau(m)/(16N)\),
\[
 g\in\mathbb H(A[1/2])\cap\mathbb H(\mathbb Q)=\mathbb H(\mathbb Z[1/2]).
\]
If \(2^r g\in\mathbb Z^4\) with \(r\ge0\) minimal, its squared length is \(4^r\).
Four squares summing to \(0\bmod8\) must all be even squares, since modulo four the number of odd entries is zero or four, and four odd squares sum to four modulo eight.
Thus \(r\le1\). The unit solutions are the eight signed coordinate vectors and the sixteen half-vectors with entries \(\pm1/2\). Denote this group by \(U\).

The chordal identity \(|h(q)-\mathbf k|^2=4(q_{\mathbf i}^2+q_{\mathbf j}^2)\) gives
\[
 |x_+(z)-x_-(z)|^2
   =|h(L^+/\sqrt{16N})-\mathbf k|^2
   =(v_1^2+v_2^2)/(2N).
\]
For each \(k=v_1^2+v_2^2\), the possible labels number at most
\[
 r_{1,1}(k)\ r_{1,2}(16N-2k),\qquad
 r_{1,b}(s)=\#\{(f,g)\in\mathbb Z^2:f^2+bg^2=s\}.
\]
For \(s=0\) each factor is one. For \(1\le s\le16N\), the rings \(\mathbb Z[\sqrt{-b}]\), \(b=1,2\), are Euclidean by rounding both coefficients, with norm error at most \((1+b)/4<1\).
An element of norm \(s\) divides \(s\). A rational prime has at most two prime factors with multiplicity in the ring, by multiplicativity of norm and \(\nu(p)=p^2\). The units number at most four, hence
\[
 r_{1,b}(s)\le4\prod_{p^a\parallel s}(2a+1)^2\ll_\epsilon s^\epsilon.
\]
Indeed \((2a+1)^2\le 9^a\), and for \(p<9^{1/\epsilon}\) the supremum of \((2a+1)^2p^{-a\epsilon}\) over \(a\ge0\) is finite. There are at most \(1+2N|I|\) admissible integers \(k\). For antipodes use \(|x+y|^2=4-|x-y|^2\). \(\square\)

[PROVED] If \(4\mid j,\ j\ge4\), then
\[
 \#(X\cap\mathbb H(\mathbb Q))=24 .
\]
For every rational shell family \(P\subset\mathbb H(\mathbb Q)\) of squared norm \(R^2\), \(R=2^{j/4}\), including the two H2 obstruction families, at most \(24\) elements have \(2w\in A^4\). More generally, for \(z_s\in X\), \(q_s\in\mathbb H(\mathbb Q)\), \(\nu(q_s)=1\), set \(y_s=q_s z_s\) and fix an index \(0\). Then
\[
 \overline{\tau(y_0)}y_s\in\mathbb H(A[1/2])
 \quad\Longleftrightarrow\quad q_s\in q_0 U.                     \tag{2}
\]
If (2) holds for every \(s\) with distinct \(z_s\), every radius-\(e\) cap (respectively coset tube) contains at most \(24\) times the supremal cap (respectively coset tube) count for \(X\) at radius \(e\).

*Proof.* For \(4\mid j\), \(m=4R^2\). A rational \(z\in X\) has integral coordinates and \(z/(2R)\in U\). Conversely \(2R U\subset X\cap\mathbb H(\mathbb Q)\). For (2),
\[
 \overline{\tau(y_0)}y_s=\overline{\tau(z_0)}(\bar q_0q_s)z_s.
\]
Both outer factors have inverses in \(\mathbb H(A[1/2])\) since their norms divide \(16N\) in \(A\). Thus \(\bar q_0q_s\in\mathbb H(A[1/2])\) is necessary and sufficient. Its rational coordinates and norm one give \(\bar q_0q_s\in U\). Each left multiplier \(q_0u\), \(u\in U\), acts isometrically on \(S^3\) and on the Hopf base. \(\square\)

[PROVED] Fix \(D\ge1\), let \(4\mid j\), and put \(e=N^{-2/5}<E=N^{-3/8}\). For every \(x\in S^2\), all sufficiently large \(j\) admit \(M=\lfloor N^{3/8}\rfloor\) points \(y_s=q_s z_s\) of coordinate heights \(N^{O_D(1)}\), with \(z_s\in X\), \(q_s\in\mathbb H(\mathbb Q)\), \(\nu(q_s)=1\), such that
\[
 \nu(y_s)=m,\quad x_+(y_s)\in B(x,e)\subset B(x,E),\quad L(y_s)=L(z_s),\quad
 s\ne t\ \Longrightarrow\ \big(L(z_s)\ne L(z_t)\ \land\ x_+(y_s)\ne x_+(y_t)\big).
\]
For \(Q=V(\nu-m)\) and \(H_D=\binom{D+4}{4}-\binom{D+2}{4}\) (zero for a binomial coefficient with upper index below four),
\[
 \sup_{\substack{\deg F\le D\\ F|_Q\ne0}}
 \#\{s:F(y_s^+)=0\}< H_D .                                     \tag{3}
\]
Consequently, for every fixed \(D\), the shell equations, polynomial heights, exact integral labels with distinct integral representatives, and (1) on these labels admit a coarse cap with
\[
 M-O_D(N^{1/16})=N^{3/8}(1-o(1))
\]
points outside every union of at most \(N^{7/160}\) hyperplanes and \(N^{1/16}\) geometric nonlinear surface divisors of degrees \(\le D\). The critical subcap \(B(x,e)\) has at least \(M-N^{o(1)}\) points outside any \(N^{o(1)}\) such components.

*Proof.* For an axis \(a\in\{1,2,3\}\), let \(R_a\) be rotation through \(\pi/4\) about axis \(a\) on the Bloch sphere, and let \(b_a\in\mathbb F_2^3\) have zero entry at \(a\) and ones elsewhere. The two-dimensional rotation matrix on the complementary coordinates gives
\[
 \sqrt2 R_a\bmod(\sqrt2)= b_a b_a^{\mathsf T},\qquad
 b_a^{\mathsf T} b_{a'}=1\quad(a\ne a').
\]
For an axis sequence \(a_1,\ldots,a_j\) with distinct consecutive entries, the reduction of \((\sqrt2)^j R_{a_1}\cdots R_{a_j}\) is \(b_{a_1} b_{a_j}^{\mathsf T}\ne0\). Its image recovers \(a_1\). Cancellation and induction recover the sequence. Its minimal cost is \(j\), since Clifford matrices are signed permutations and each costly gate adds at most one power of \(\sqrt2\) to the denominator. Each axis rotation is a Clifford conjugate of one costly gate. Appendix E therefore gives at least \(3\cdot2^{j-1}\) distinct doubled numerators in \(X\). The fibre bound gives \(M\) distinct labels for large \(j\).

Choose one \(z_s\) per selected label. For \(p\in S^3\) with \(h(p)=x\), the real unit quaternion \(q^*=p\overline{z_s^+}/\sqrt{m^+}\) satisfies \(x_+(q^*z_s)=x\). Up to sign, \(q^*\) lies in the hemisphere of nonnegative real part, with stereographic parameter \(t^*\in[-1,1]^3\). Use
\[
 q(t)=\frac{1-|t|^2+2(t_1\mathbf i+t_2\mathbf j+t_3\mathbf k)}{1+|t|^2}.
\]
Throughout \(|t-t^*|_\infty\le ce\) one has \(x_+(q(t)z_s)\in B(x,e)\) for an absolute \(c>0\), by bounded derivatives and \(h(-p)=h(p)\).

Use the \(H_D\) evaluation columns of degree \(\le D\) modulo the shell equation (division by one monic square). At step \(s\), for each set of fewer than \(H_D\) prior rows choose a nonzero polynomial class annihilating their span. For each prior Hopf image also take a nonzero linear form vanishing on the plane of its fibre. Each pullback to \(q(t)z_s^+\), multiplied by \((1+|t|^2)^D\), is a nonzero polynomial of degree \(\le2D\), since the chart covers the real sphere except one point and its real points are Zariski dense (division by the monic square and evaluation on both hemispheres). In the above cube take a product grid from \(N^{-B}\mathbb Z^3\), with an equal number \(J\gg N^{B-2/5}\) of coordinates in each interval, for an integer \(B>2H_D+3\). A nonzero polynomial of degree \(d\) vanishes on at most \(d J^2\) grid points, by induction on the number of variables using the leading coefficient in the last variable. There are at most \(2(M+1)^{H_D}\) such classes, hence \(4D(M+1)^{H_D}<J\) eventually. Choose the lexicographically first grid point avoiding all their zeros. By induction each subset of at most \(H_D\) selected rows is independent. This proves (3) over \(\mathbb R\) and \(\mathbb C\). Rational \(q_s=q(t)\) give the asserted heights and \(L(q_s z_s)=L(z_s)\). By the checked quadric divisor lemma each degree-\(\le D\) surface divisor is cut by a form of degree \(\le D\) nonzero on \(Q\). Multiplication of the component count by \(H_D-1\) gives the claimed remainder. \(\square\)

[PROVED] For \(D,j,x,e,E\) as in (3), there are \(I\asymp N^{1/20}\) points \(b_i\in B(x,E/2)\) with pairwise distances \(>8e\), and sets \(P_i\) of \(l=\lfloor N^{13/40}\rfloor\) points of the form \(y=qz,\ z\in X,\ q\in\mathbb H(\mathbb Q),\ \nu(q)=1\), such that for \(P=\bigsqcup_i P_i\),
\[
 \begin{gathered}
 x_+(P_i)\subset B(b_i,e^2),\qquad
 |x_+(P)|=|L(P)|=|P|=Il\asymp N^{3/8},\qquad L(y)=L(z),\\
 H(y)\le N^{O_D(1)},\qquad \sup_{\substack{\deg F\le D\\F|_Q\ne0}}|P^+\cap V(F)|<H_D,
 \qquad\sup_{\dim_{\mathbb R}W=2}|P^+\cap W|\le3
 \quad(W\text{ affine}).
 \end{gathered}                                                     \tag{4}
\]
Here \(H(y)\) is the largest of the four coordinate heights. For \(a\in S^3\) and \(y\in P\), set \(p_y=y^+/\sqrt{m^+}\), \(\theta_a(p_y)=\arg P_{\langle1,\mathbf k\rangle}(\bar a p_y)\) wherever this projection is nonzero. Uniformly for \(0\le\eta\le3/10\), phase intervals \(J\) of length \(\le C eN^\eta\) and \(a\in S^3\),
\[
 \#\{y\in P:x_+(y)\in B(h(a),e),\ \theta_a(p_y)\in J\}
 \ll_C 1+N^{\eta-3/40}\ll_C N^{3\eta/4}.                            \tag{5}
\]
For each fixed \(0\le\eta<1/20\), every such packet is contained in a single proper affine hyperplane of polynomial coefficient height over \(A\). For \(0\le\eta<28/335\), the empty list of hyperplanes leaves \(O_C(N^{3\eta/4})\) points in each packet. For every real great circle and every radius-\(Ce\) tube about it partitioned into phase cells \(F\) of core length \(\asymp e\),
\[
 \sum_F\big|\{y\in P:p_y\in F\}\big|^4\ll_C N^{2/5}.               \tag{6}
\]
For unions \(V\) of bounded-degree geometric surface divisors of degrees \(\le D\), writing \(M_1(V),M_2(V)\) for the numbers of linear-section and nonlinear components,
\[
 \begin{aligned}
 M_1(V)+M_2(V)=N^{o(1)}&\implies |P_i^+\setminus V|\ge l-N^{o(1)}
       =N^{13/40+o(1)},\qquad 13/40-8/25=1/200,\\
 M_1(V)\le N^{7/160},\ M_2(V)\le N^{1/16}&\implies
 |P^+\setminus V|\ge Il-O_D(N^{1/16})\asymp N^{3/8}.
 \end{aligned}                                                       \tag{7}
\]
For any designated \(y_0\in P\) one can impose
\(\overline{\tau(y_0)}y\notin\mathbb H(A[1/2])\) for every other \(y\in P\).

*Proof.* Take a maximal \(9e\)-separated set in \(B(x,E/2)\). The disjoint \(9e/2\)-balls and covering \(9e\)-balls give \(I\asymp (E/e)^2\). Choose \(c_i\in S^3\) with \(h(c_i)=b_i\), and take \(t_v=v/(4l)\), \(1\le v\le l\). Assign \(Il\) distinct labels \(L(z)\), \(z\in X\), one per pair \((i,v)\), as in the proof of (3). For
\[
 p^*=c_i\exp(\mathbf k t_v),\qquad q^*=p^*\overline{z^+}/\sqrt{m^+},
\]
choose \(s\in\{\pm1\}\) so that \(s q^*\) has nonnegative real part. In the stereographic chart approximate \(s q^*\) by \(q(t)\) and use \(q=s q(t)\). In a parameter cube of side \(c e^2\) at the target parameters, \(|p_y-p^*|\le e^2/4\) for sufficiently small absolute \(c\). Use the product grids of (3) with \(J_0\gg N^{B-4/5}\) choices per coordinate, \(B>2H_D+4\). Retain the exclusions of (3), including repeated Hopf images. For every triple of prior points, exclude one real affine hyperplane containing its span. Three distinct points of a sphere span a plane since a line meets a sphere in at most two points. The \(O((Il)^3)\) additional equations pull back to nonzero polynomials of degree at most two. Choose the designated anchor first, and exclude also the at most \(24\) values of \(q\) in \(q_0U\) at every subsequent step. The grid count of (3) still leaves admissible parameters. Taking the first in lexicographic order gives (4), using \(|h(p_y)-h(p^*)|\le2|p_y-p^*|\). Equation (2) gives the assertion at the anchor.

A critical cap meets at most one cluster. Put \(b=\bar a c_i\) for that cluster and \(C_0=\langle1,\mathbf k\rangle\). Then \(|h(b)-\mathbf k|\le e+e^2\), so \(|P_{C_0}b|^2=1-|h(b)-\mathbf k|^2/4\). As \(P_{C_0}(b\exp(\mathbf k t_v))=(P_{C_0}b)\exp(\mathbf k t_v)\),
\[
 \theta_a(p_y)=\arg P_{C_0}b+t_v+O(e^2)\pmod{2\pi}.
\]
The spacing \(1/(4l)\) gives \(O(1+l(|J|+e^2))\) points. This proves (5), since \(\eta-3/40\le3\eta/4\) on \([0,3/10]\). For \(\eta<1/20\), \(|J|+e^2=o(l^{-1})\), so each packet has at most one point for large \(j\). A coordinate slice through that point is a proper hyperplane over \(K\) and clearing its denominator gives polynomial integral height. The empty packet lies in any fixed proper hyperplane. For \(\eta<28/335<3/10\), apply (5).

Each radius-\(Ce\) ball in \(S^3\) meets \(O_C(1)\) clusters by the Lipschitz bound for \(h\) and the separation of the \(b_i\). Within one cluster, chordal distances among \(c_i\exp(\mathbf k t_v)\) are comparable to the parameter distances, hence this ball contains \(O_C(1+le)=O_C(1)\) points. Each phase cell in (6) has diameter \(O_C(e)\), by projection to its core interval, and there are \(O(e^{-1})\) cells. This proves (6). Apply (4) and the quadric divisor lemma componentwise to obtain (7). \(\square\)
