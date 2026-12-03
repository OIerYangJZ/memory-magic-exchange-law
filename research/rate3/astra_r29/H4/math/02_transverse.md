[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(A=\mathbb Z[\sqrt2]\), \(\pi=\sqrt2\), \(N=2^t\), \(r=N^{-3/8}\), \(C=13/32\), \(V=Nr^2=N^{1/4}\). Write \(z=\mathbf k\), \(y=g_yz\in D_t\), choosing one projective parity-ball word and one signed lift per state. Write \(y'\) for the conjugate Bloch vector. Let \(\mathcal C\) be the radius-\(r\) caps on a maximal \(r/2\)-separated net, \(n_c=|c\cap D_t|\), \(M_k=\sum_c n_c^k\). For \(y\ne v\) put
\[
  \ell(g_y^{-1}g_v)=2j,\quad S=2^j,\quad
  S(1-y\cdot v)=a_{yv}+b_{yv}\sqrt2,\qquad a_{yv},b_{yv}\in\mathbb Z .
  \tag{1}
\]
For \(B\ge1,\ 0<h\le2\), the numbers of ordered distinct pairs with \(|y-v|\le2r\) satisfy
\[
\begin{split}
 \#\{(y,v): |b_{yv}|\le B\}&\ll N^{1+o(1)}r^2 B,\\
 \sup_y\#\{v: |b_{yv}|\le B\}&\ll N^{1+o(1)}r^2 B,\\
 \#\{(y,v): |y'-v'|\le2h\}&\ll N^{2+o(1)}r^2 h^2 .
\end{split} \tag{2}
\]

*Proof.* Write \(\gamma=g_y^{-1}g_v\). Its tree length is even by parity. A level-\(2j\) word has
\[
 \gamma z=(X,Y,Z)/S,\qquad (X,Y,Z)\in A^3,\quad X^2+Y^2+Z^2=S^2 ,
\]
since \(\pi\) clears each \(T\)-gate Bloch matrix and Clifford matrices are signed permutations. Orthogonality in both embeddings gives \(Z/S=y\cdot v,\ Z'/S=y'\cdot v'\). For fixed \(\gamma\) its representations \(g_y^{-1}g_v=\gamma\) number \(O(N/S)\). Indeed \(w=g_y^{-1}o\) is within \(t\) of both \(o,\gamma o\) in the trivalent word tree. If \(m\) is their midpoint, the larger distance is \(j+d(w,m)\). There are \(O(2^{t-j})\) such vertices and the Clifford vertex stabilizer has bounded order.

For fixed \(Z\), \(X+iY\) has relative norm \(S^2-Z^2\) over \(K\). For nonzero norm its ideal divides the ideal of this element of absolute norm \(N^{O(1)}\), with \(N^{o(1)}\) possible divisors by E5. Generators of that relative norm differ for a fixed ideal by norm-one units, finite by boundedness in both complex places. Zero norm gives \(X=Y=0\). The signed parity-ball stabilizer of a pole state has bounded size (S4al), giving \(N^{o(1)}\) quotients per latitude at this level.

Set \(d=S-Z\), \(x=2Sr^2\). For distinct states \(0<d\le x\). If \(x\ge1\) and \(|b_{yv}|\le B\), summing over integer \(b_{yv}\) gives \(O(Bx)\) values of \(d\). If \(x<1\), then \(|d'|\ll B\). The values together with \(0\) are first-place separated by \(\gg1/B\) by the nonzero integral norm of a difference. Again there are \(O(Bx)\) nonzero values. For the last bound of (2), \(0\le d'\le 2Sh^2\) gives \(O(S^2r^2h^2)\) nonzero values by the same comparison with \(0\). Multiply by the quotient count per latitude and by \(O(N/S)\), and sum \(j\le t\). With \(y\) prescribed each \(\gamma\) specifies \(v\), giving the middle bound. \(\square\)

[PROVED] In each \(c\in\mathcal C\) let the signed Hopf phase be the polar angle of the projection onto its core plane. The occupancy \(n_{c,I}\) of an interval of length \(L\le1\) satisfies
\[
 n_{c,I}\ll (1+L/r)\,N^{1/8+o(1)} .
 \tag{3}
\]

*Proof.* Subdivide into \(O(1+L/r)\) intervals of length \(\le r\). In one such interval the doubled integral numerators in the first embedding have diameter \(O(Rr)\), \(R\asymp N^{1/4}\), by the Hopf projection identity. About the core midpoint the radial width is \(O(Rr^2)\) by the unit sphere equation. In the conjugate embedding all widths are \(O(R')\), \(R'\asymp N^{1/4}\). Affine \(K\)-rank at most two costs \(N^{o(1)}\) by E5. In rank three the first-place three-volume is \(O((Rr)^3)\), and the primitive section normal has height \(\gg1\) by F1. F2 gives \(N^{o(1)}(1+R'Rr)=N^{1/8+o(1)}\).

In rank four scale the real coordinates of integral dual forms by the respective widths \(Rr^2,Rr,Rr,Rr\) and \(R',R',R',R'\). The resulting eight-dimensional lattice has covolume \(\asymp (RR')^4r^5\asymp N^{1/8}\). The successive-minima argument of S4al, packets (2), gives four \(K\)-independent forms with scaled lengths \(\lambda_i\) and \(\prod_i\lambda_i^2\ll N^{1/8}\). Indeed, for the ordered real minima \(\mu_h\), \(2i-1\) real independent vectors have \(K\)-rank at least \(i\), so \(\lambda_i\le\mu_{2i-1}\) can be chosen successively, and \(\prod_h\mu_h\ll N^{1/8}\). On differences each such form takes integral values with both-place sizes \(O(\lambda_i)\). Full rank gives some nonzero value, hence \(\lambda_i\gg1\). The two shortest forms have altogether \(O(N^{1/16})\) possible pairs of values by norm spacing. Each fibre is an affine two-plane, costing \(N^{o(1)}\) by E5. \(\square\)

[PROVED] Partition each cap's phase circle into equal bins of length \(\asymp N^{-1/4}\). For \(k\ge7,\ \theta,\beta\ge0\), let \(T_k(\theta,\beta)\) count ordered cap tuples with all \(k\) bins distinct and with
\[
 |b_{y_i y_j}|> N^\theta,\qquad |y_i'-y_j'|>2N^{-\beta}
 \qquad(i<j).
\]
Put \(E=(k+3)/4\), and
\[
 A_k(\theta)=\tfrac14+\theta+(k-2)C,\qquad
 D_k(\beta)=\tfrac54-2\beta+(k-2)C .
\]
For each fixed \(\xi>0\),
\[
 0\le M_k-T_k(\theta,\beta)
 \ll_k N^{E+(k-1)\xi+o(1)}+N^{-\xi+o(1)}M_k
       +N^{A_k(\theta)+o(1)}+N^{D_k(\beta)+o(1)} . \tag{4}
\]
In (4) the term \(N^{A_k(\theta)+o(1)}\) may instead be replaced by
\(N^{E+(k-1)(\theta+\xi)+o(1)}+N^{-\xi+o(1)}M_k\).

*Proof.* In caps with \(n_c\le V N^\xi\) use \(\sum_c n_c\ll N\). In the other caps, any specified pair of slots agrees in bin in at most
\[
 n_c^{k-2}\sum_I n_{c,I}^2 \le n_c^{k-1}N^{1/4+o(1)}
\]
tuples by (3). Repeated states agree in bin. For each distinct marked pair in (2), there are \(O(1)\) possible net caps by bounded overlap. The other \(k-2\) slots have at most \(N^{(k-2)C+o(1)}\) choices by the endpoint cap bound. Sum over slot pairs. For the alternative use the prescribed-root bound of (2) inside each cap with \(n_c>V N^{\theta+\xi}\). The smaller caps cost \(O(N(V N^{\theta+\xi})^{k-1})\). \(\square\)

[PROVED] For \(k=7\), \(E=5/2\),
\[
\begin{split}
 M_7\le N^{5/2+o(1)}
 &\quad\Longleftrightarrow\quad T_7(7/32,25/64)\le N^{5/2+o(1)},\\
 \limsup_{t\to\infty}\log_N M_7<21/8
 &\quad\Longleftrightarrow\quad
 \limsup_{t\to\infty}\log_N T_7(1/3,1/3)<21/8 .
\end{split} \tag{5}
\]
For every \(k\ge7\) the strict \(3k/8\) equivalence holds whenever
\[
 0\le\theta<
 \max\!\left\{\frac{18-k}{32},\frac{k-6}{8(k-1)}\right\},
 \qquad
 \beta>\frac{14+k}{64}.
 \tag{6}
\]

*Proof.* At the first parameters \(A_7=D_7=5/2\). At the second \(A_7=D_7=251/96<252/96\). In (4) absorb \(N^{-\xi+o(1)}M_k\), then send \(\xi\downarrow0\). In general \(A_k<3k/8\) for \(\theta<(18-k)/32\), \(E+(k-1)\theta<3k/8\) for \(\theta<(k-6)/(8(k-1))\), and \(D_k<3k/8\) for \(2\beta>(14+k)/32\). \(\square\)

[PROVED] For \(8\mid t\) the two pole controls violate the shell bound on rational neighbours per root including the diagonal. The rational-quaternion configurations of F5a and their common left translates cannot satisfy that bound at \(r=N^{-3/8}\).

*Proof.* From (2) with \(B=1\), the mass at distance \(\le2r\) from a fixed state and with rational inner product is at most \(1+N^{1/4+o(1)}\), including that state. In both controls the pole alone has mass \(\gg_c\sqrt N/(t+3)\). The \(\asymp N^{31/80}\) rational unit quaternions of the F5a construction have distinct Bloch states, lie in a common radius-\(N^{-2/5}\) cap and have pairwise rational Bloch inner products. Common left multiplication preserves inner products. On the shell these inner products would give \(b_{yv}=0\) in (1). \(\square\)

[PROVED] For fixed \(k\ge7\) there exist \(m\asymp N^{31/80}\) distinct \(K\)-rational unit quaternions on \((1+q_0)q_2=q_1q_3\), in a single first-place pole cap of radius \(N^{-2/5}\) under the Hopf map, with phases spaced \(\asymp1/m\) along an interval. At least \(\gg_k m^k\) ordered tuples occupy distinct length-\(\asymp N^{-1/4}\) phase bins and satisfy
\[
  |y_i'-y_j'|\gg_k1,\qquad
  |y_i\cdot y_j-y_i'\cdot y_j'|\gg_k1\quad(i<j).
  \tag{7}
\]
All Bloch inner products of distinct selected states may be chosen irrational. With unrestricted denominators, (7) allows
\[
 k=7,\qquad m^7\asymp N^{217/80},\qquad
 \frac{S}{2\sqrt2}|y_i\cdot y_j-y_i'\cdot y_j'|\gg_k S
 \quad (S>0).
\]

*Proof.* Use
\[
 q(u,v)=\frac{(1-u^2-v^2-u^2v^2,\ 2v,\ 2uv,\ 2u)}
 {(1+u^2)(1+v^2)} .
\]
Multiplication verifies the sphere and surface equations. At \(v=0\) the phase is \(2\arctan u\), and the transverse components are \(O(|v|)\) for bounded \(u\). Choose \(m\) disjoint first-place open patches around an evenly spaced phase progression, of widths \(<1/(10m)\) times the length of the progression and \(|v|\ll N^{-2/5}\). In the second embedding assign cyclically \(k\) fixed open patches with pairwise separated Hopf images. Such patches exist since \(u'=0\) and varying \(v'\) trace a nonconstant Bloch circle. The pairs \((u,u'),(v,v')\) with \(u,v\in K\) are dense in \(\mathbb R^2\times\mathbb R^2\) by the invertible Minkowski map on \(\mathbb Q^2\) in each variable. On choosing points successively exclude coincidence of first-place Hopf images and each equation \(y_i\cdot y=y_i'\cdot y'\). These proper algebraic zero sets have empty interior since the Hopf image of the chart contains a two-dimensional patch on the sphere. Indeed, at \((0,v)\) for small nonzero \(v\), its first two Bloch components have derivatives \((12v+O(v^3),0)\) in \(u\) and \((0,-4+O(v^2))\) in \(v\). Thus no nonzero fixed linear functional is constant on an open parameter patch. For tuples using all second-place patches one obtains (7) since \(y_i\cdot y_j=1+O(r^2)\). Each phase bin contains \(O(1+mN^{-1/4})\) points, so at most \(o_k(m^k)\) tuples have a bin coincidence. \(\square\)

[OPEN] For the common dyadic shell,
\[
  \exists\delta>0:\quad T_7(1/3,1/3)\le N^{21/8-\delta+o(1)} .
\]
