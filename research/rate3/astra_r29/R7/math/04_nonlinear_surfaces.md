[PROVED] For \(X=V(f_1,\ldots,f_s)\subset\mathbb A^4_K\) geometrically irreducible of dimension two, \(s,\deg f_i\le d,\ f_i\in O[x],\ \|f_i\|_\pm\le R^C,\ R\ge2\), every \(\theta>0\) admits
\[
 1\le b\le R^{O_{d,C,\theta}(1)},\qquad
 \mathfrak p\nmid b\ \Longrightarrow\
 \#V(\bar f_1,\ldots,\bar f_s)(\mathbb F_q)\le(1+\theta)q^2,\quad q={\rm N}\mathfrak p.       \tag{7}
\]

*Proof.* Put \(I=(f_1,\ldots,f_s)\). Use degree-compatible monomial division over \(K\) to compute a Gröbner basis \(g_1,\ldots,g_v\) of \(I\), tracking identities \(g_j=\sum_i c_{ji}f_i\). For the fixed numbers of variables, degrees and initial supports the number of arithmetic operations and zero tests is bounded in terms of \(d\). Indeed each division decreases the leading monomial. Each nonzero reduced pair remainder adjoins a leading monomial outside the previous monomial ideal. An infinite sequence of such additions is impossible by successive nondecreasing subsequence extraction in each coordinate of the exponent vectors. With deterministic choices the finitely branching tree of leading-term decisions thus has finite height. At termination reduction of each pair difference to zero gives the basis property by minimizing the largest monomial among representations and cancelling ties. All degrees are consequently \(O_d(1)\). Coefficients and identity coefficients are quotients of algebraic integers of both-place size \(R^{O_{d,C}(1)}\).

For \(g\in I\), division gives \(g=\sum a_jg_j\) with \(\deg(a_jg_j)\le\deg g\). Homogenization shows \(g^h\in J=(g_j^h)\). Thus \(J\) is the full homogenization of \(I\), equivalently the contraction of the homogenized affine ideal from \(X_0\ne0\), with homogeneous pieces obtained by dehomogenizing and rehomogenizing. A homogeneous polynomial vanishing on the affine set dehomogenizes to an element of \(\sqrt{I_{\bar K}}\), so a power lies in \(J_{\bar K}\) after rehomogenization and multiplication by the requisite power of \(X_0\). Thus the support is the projective closure of \(X_{\bar K}\). Division and homogenization commute with scalar extension here. The support is an irreducible surface, also for nonradical input equations. Clear all denominators. Away from the norms of the clearing factors, \(f_i(x)=0\) modulo \(\mathfrak p\) implies \(g_j^h(1,x)=0\) by the tracked identities. The checked projective S4al (R1) applies to those boundedly many integral forms of bounded degree and both-place height \(R^{O_{d,C}(1)}\). Multiplying its excluded integer by the clearing norms proves (7) for the given affine equations. \(\square\)

[PROVED] Let \(S=V(F,G)\subset\mathbb P^4_K\) be a geometrically integral complete intersection of degree \(m=2\deg G\ge4\), with \(F\) a nonsingular quadric, \(F(0,x)\) positive definite at both places, integral coefficient heights \(\le N^C\). For affine \(P\subset S\cap O^4\) with \(|x_i^\pm|\le H_i,\ N^C\ge H_1\ge H_2\ge H_3\ge H_4\ge2\) and plane occupancy \(N^{o(1)}\),
\[
 \begin{array}{ll}
 m=4:& |P|\le N^{o(1)} H_2 H_4,\\
 m\ge6:& |P|\le N^{o(1)}\min\{H_4^2H_2^{1/2},\,W^2+WH_2^{1/2}\},
 \qquad W=(H_2H_3)^{1/\sqrt m}.
 \end{array}                                                        \tag{8}
\]
In (1), each such surface costs \(N^{3\eta/4+o(1)}\).

*Proof.* We may suppose \(S\) meets the affine chart. Its hyperplane section at infinity has degree \(m\). For \(m=4\), set \(U=x_4\). An infinity component in \(V(U)\) must equal the nonsingular conic \(X_0=x_4=F=0\), since \(F\) restricts to a definite ternary form. In this case every proper section \(x_4=cX_0\) contains that conic, and the ideal of \(S\) has no linear element. Its affine section components have total degree at most two, hence lie on planes. The \(O(H_4^2)\) values of \(c\) suffice. Otherwise \(S_\infty\cap V(U)\) is finite. For \(m\ge6\), take \(U=x_3+a'x_4\) missing the generic points of all infinity components. The base line in \(X_0=0\) is not contained in \(F=0\), by definiteness. Each component excludes at most one \(a'\), so \(0\le a'\le m\) suffices. Choose \(V=x_2+b'x_3+(b')^2x_4\) missing the \(\le m\) remaining points, with \(0\le b'\le2m\), since the common base point is outside \(F\).

The three forms \(X_0,U,V\) have no common base point on \(S\). In a target affine fibre the two plane forms of degrees \(2,m/2\) have no common point at infinity. They therefore have no common curve component, and successive multiplication gives eventual Hilbert function \(m\) in the plane. Each such fibre has affine length \(m\), giving dominance and generic degree \(m\) (equivalently S4al (A2), with \(S\not\subseteq V(X_0)\)). Localizing the affine domain gives a separable field. Take \(Y=x_1+c'x_2+(c')^2x_3+(c')^3x_4\) separating its \(m\) generic tuples, \(0\le c'\le3\binom m2\).

Put \(H=H_4\) in the quartic case and \(H=H_3\) otherwise, \(Z=(HH_2)^{1/\sqrt m}\). The independent columns \(U^iV^jY^\ell,\ i+j+\ell\le D,\ \ell<m\), have, for \(D\ge2m\),
\[
 h=\sum_{\ell<m}\binom{D-\ell+2}{2}=\tfrac m2D^2+O_m(D),\quad
 \sum i=\sum j=\sum_{\ell<m}\binom{D-\ell+2}{3}=\tfrac m6D^3+O_m(D^2),\quad
 \sum\ell=O_m(D^2),
\]
where \(\ell\ge0\). Thus \(E_2(h)=m^{3/2}D^3/3+O_m(D^2)\). Hadamard, \(|U^\pm|\ll_m H,\ |V^\pm|\ll_m H_2,\ |Y^\pm|\ll_m H_1\) give
\[
 \log|{\rm N}\Delta|/E_2(h)\le \log Z+O_{m,C}(1+D^{-1}\log N).       \tag{9}
\]
By the two-equation derivation calculation in (5), some affine Jacobian minor is nonzero generically. The singular points cost \(N^{o(1)}H_2^{1/2}\) by (2). At every other point \(x\) choose a nonzero minor \(b_x\) of polynomial height. For every nonzero polynomial-height integer \(\beta\in O\), (4) below \(q=(\log N)^2\) and \(\sum_{\mathfrak p\mid\beta}\log q\le\log|{\rm N}\beta|\) above give
\[
 \sum_{\mathfrak p\mid\beta}q^{-1}\log q\le2\log\log N+O(1).
\]
With \(b\) from (7), assign each smooth row a prime \(\mathfrak l\nmid bb_x\) with \(L={\rm N}\mathfrak l\le(\log N)^4\), using (4) through this larger bound. Fix one of the \(N^{o(1)}\) choices.

In one \(\mathfrak l^k\)-class let \(M=L^k\), including the root \(M=1\). For \(\mathfrak p\nmid b,\ \mathfrak p\ne\mathfrak l\), put \(h_{\mathfrak p}=\#\{x\text{ among the }h\text{ rows}:\mathfrak p\nmid b_x\}\). Expansion by smooth classes, the two-free-coordinate series, (7), and convexity yield
\[
 v_{\mathfrak p}(\Delta)\ge
 \tfrac{2\sqrt2}{3}\,\frac{h_{\mathfrak p}^{3/2}}{q\sqrt{1+\theta}}-O(h).
\]
Treat the other rows as singletons. At \(\mathfrak l\) add \(k E_2(h)\). Use \(s^{3/2}\ge1-\tfrac32(1-s)\) and sum the missing \(q^{-1}\log q\) per row with \(\beta=bb_x\). Omitting \(\mathfrak l\) costs \(O(1)\). The \(O(h)\) losses through \(q\le D\) cost \(O(hD/E_2(h))=O_m(1)\) after normalization. For \(\Delta\ne0\),
\[
 \log|{\rm N}\Delta|/E_2(h)\ge\log M+(1+\theta)^{-1/2}\log D-O_{m,C,\theta}(1+\log\log N).
 \tag{10}
\]
Fix \(\epsilon>0\) small, \(X=ZN^\epsilon\), \(D=\max(D_*,\lceil X/M\rceil)\). Take \(D_*\) large so the height error in (9) is \(\le(\epsilon/4)\log N+O(1)\). Take \(\theta>0\) small so \((1-(1+\theta)^{-1/2})\log D\le(\epsilon/4)\log N\) throughout \(D\le N^{2C+2}\). Since \(MD\ge X\), (9) contradicts (10). There is a proper cut of degree \(\le D\) through the rows of each node, with curve degree sum \(\le mD\), including nodes with fewer than \(h\) rows. Purity follows from the length inequality in the proof of (5).

Increase \(k\) from zero by \(\lfloor\epsilon\log N/\log L\rfloor\ge1\), truncating at \(\lceil\log_L X\rceil\). At the \(O_{m,C,\epsilon}(1)\) levels, \(M_j/M_{j-1}\le N^\epsilon,\ M_jD_j\ll_{m,C,\epsilon}XL\), and \(D_{\rm last}=O_{m,C,\epsilon}(1)\). Smooth lifts and (7) give \(O_\theta(M_j^2)\) nodes. Every pair of distinct geometric curves through a point in consecutive cuts costs at most the product of their degrees by the curve intersection bound. Summed over pairs and nodes this costs
\[
 O_m\left(\sum_{j\ge1}M_j^2D_{j-1}D_j\right)\ll_{m,C,\epsilon} Z^2N^{3\epsilon+o(1)} .
\]
At every remaining point the sets of components through it at consecutive levels contain no distinct pair, hence are identical singletons. The component occurs at the root and has bounded terminal degree. The \(O_{m,C,\epsilon}(X)\) root components of bounded terminal degree cost \(O(XN^{o(1)}H_2^{1/2})\) by (2). Sum over the assigned primes and let \(\epsilon\downarrow0\) after the limsup. This gives \(N^{o(1)}(Z^2+ZH_2^{1/2})\). For \(m=4,\ Z^2=H_2H_4,\ H_2^{1/2}\le Z\). For \(m\ge6\), every \(x_4=c\) cuts properly, so (2) also gives \(N^{o(1)}H_4^2H_2^{1/2}\).

Finally let \(T=2u+v+s\le3\eta+O(1/\log N)\). For quartics, \((u+s)/2\le T/4\). For \(m\ge6\) the slicing exponent is \(s+u/4\). If this exceeds \(T/4\), then \(3s>u+v\) and
\[
 T>(7u+4v)/3\ge 4(u+v)/\sqrt6,\qquad (7u+4v)/3\ge u+2(u+v)/\sqrt6 ,
\]
using \(u\ge v\ge0\). Both exponents of \(W^2+WH_2^{1/2}\) are therefore at most \(T/4\). \(\square\)
