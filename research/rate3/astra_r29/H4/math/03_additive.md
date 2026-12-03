[PROVED] Let \(N=2^t,\ r=N^{-3/8},\ K=\mathbb Q(\sqrt2),\ A=\mathbb Z[\sqrt2]\), with second embedding \('\). For each \(y\in D_t\) choose one signed parity-ball numerator \(u_y\in\tfrac12 A^4\) of common norm \(n_t\). Write \(R=\sqrt{n_t},\ R'=\sqrt{n_t'}\asymp R\asymp N^{1/4}\), \(q_y=u_y/R\), \(p(v)=v\mathbf k\bar v/|v|^2\), so \(y=p(u_y)\). For a chordal cap \(c=B(x,r)\), put \(S_c=\{u_y:y\in c\}\). For fixed \(h\ge2\), with \(hS=\{u_1+\cdots+u_h:u_i\in S\}\),
\[
 |hS_c|\ll_h N^{5/4}.                                                     \tag{1}
\]
*Proof.* Take the real plane \(\Pi_x=g\operatorname{span}(1,\mathbf k)\), \(p(g)=x\). The chord identity gives \(|P_{\Pi_x^\perp}q_y|=|y-x|/2\). The two-place body of sums has first widths \(O_h(R,R,Rr,Rr)\) along \(\Pi_x,\Pi_x^\perp\), and second widths \(O_h(R')\) in four coordinates. Choose a power \(v\) of the unit \(1+\sqrt2\) with \(|v|\asymp Rr\), \(|v'|=|v|^{-1}\ll R'\), since \(RR'r\asymp N^{1/8}\). The translates of a fundamental parallelepiped of \(v(\tfrac12 A)^4=(\tfrac12 A)^4\) have first diameter \(O(Rr)\), second diameter \(O(R')\) and constant eight-volume. The union over lattice points in the body has volume \(O_h(R^4r^2(R')^4)=O_h(N^{5/4})\). \(\square\)

[PROVED] For finite \(S\subset\tfrac12 A^4\), \(n=|S|\), define
\[
 J_h(S)=\#\{(u_1,\ldots,u_{2h})\in S^{2h}:\textstyle\sum_{i\le h}u_i=\sum_{i>h}u_i\}.
\]
For a symmetric relation \(F\subset S^2\) of maximum degree \(d\) (loops allowed), write \(J_h^F(S)\) for the count with \((u_i,u_j)\notin F\) for every \(i<j\). For \(h\ge2,\ n>0,\ Q\ge|hS|\),
\[
 J_h\ge n^{2h}/Q,\qquad
 J_h-J_h^F\le {2h\choose2}nd\,J_{h-1},\qquad
 \frac{J_h-J_h^F}{J_h}\le {2h\choose2}
       \left(\frac{Q d^{h-1}}{n^h}\right)^{1/(h-1)}.                     \tag{2}
\]
*Proof.* Cauchy applied to sum multiplicities gives the first inequality. Identify \(\tfrac12 A^4\simeq\mathbb Z^8\), take Haar probability on \(\mathbb T^8\), and set \(f(\theta)=\sum_{u\in S}\exp(2\pi i u\cdot\theta)\) in these coordinates. Orthogonality gives \(J_j=\int|f|^{2j}\). For a fixed forbidden pair of values and slots on either side of the equality, the number of completions is an integral of a character times \(f^a\bar f^b\), \(a+b=2h-2\), bounded by \(J_{h-1}\). Sum over the slots and the \(\le nd\) values. Hölder gives \(J_{h-1}\le J_h^{(h-2)/(h-1)}n^{1/(h-1)}\). Substitute the first inequality. \(\square\)

[PROVED] Let \(\mathcal A_h(F)\) count the ordered \(2h\)-tuples from \(\{u_y:y\in D_t\}\) satisfying
\[
 W=\sum_{i\le h}u_i=\sum_{i>h}u_i,\qquad |W|\ge hR/2,\qquad
 |p(u_i)-p(W)|\le 4r,\qquad (u_i,u_j)\notin F\quad(i<j).               \tag{3}
\]
Let \(F_{=}\) be equality and let \(F_1\) be the union of
\[
 |q_y-q_z|\le 4r,\qquad |y'-z'|\le4r .
\]
For maximal \(r/2\)-separated cap centres and \(M_k=\sum_c|S_c|^k\),
\[
 \begin{split}
 M_{10}&\ll N^{13/4+o(1)}+N^{5/4}\mathcal A_5(F_=),\\
 M_{14}&\ll N^{131/28+o(1)}+N^{5/4}\mathcal A_7(F_1).
 \end{split}                                                               \tag{4}
\]
In the second sum every two slots occupy different phase cells in any common \(r\)-cap chart with cells of length \(\le r\).

*Proof.* In each cap partition the projected phases \(\arg P_{\Pi_x}q_y\) into eight equal signed arcs; let \(S\) run over their numerator subsets. Then \(|S_c|^{2h}\le8^{2h-1}\sum_S |S|^{2h}\). Every \(h\)-sum from one such \(S\) has component along the arc midpoint at least \(hR(1-r^2/4)^{1/2}\cos(\pi/8)>hR/2\). Hence \(|P_{\Pi_x^\perp}(W/|W|)|\le r\), \(|p(W)-x|\le2r\), and \(|y-p(W)|\le3r\) for all slots. Each resulting global tuple is counted in \(O(1)\) cap-arc pieces by cap-centre separation and any one slot.

Within one cap a signed radius-\(4r\) quaternion ball restricts the projected unit phases to an interval of length \(O(r)\), since the projected lengths are \(1+O(r^2)\). By (3) of \(\texttt{02\_transverse.md}\) its occupancy is \(N^{1/8+o(1)}\). For the second condition of \(F_1\), cover both Bloch caps by \(O(1)\) subcaps of radii \(ar\), with \(a>0\) sufficiently small. For four integral Bloch rows \(X_i=(\sqrt2)^t y_i\in A^3\) in a joint subpatch put \(D=\det(X_i-X_1)_{i=2,3,4}\). At each place two tangential difference widths are \(O(\sqrt N ar)\) and the radial difference width is \(O(\sqrt N a^2r^2)\); hence \(|DD'|\ll N^3(ar)^8\ll a^8<1\) for sufficiently small \(a\). The integral norm forces \(D=0\), placing the patch on an affine plane. Adjoin a zero fourth coordinate; the binary norm proof of E5 on this common sphere of squared radius \(N\) gives \(N^{o(1)}\) rows. Thus \(d(F_1)\le N^{1/8+o(1)}+N^{o(1)}\). In a common \(r\)-cap, two normalized rows with projected phases in the same length-\(r\) interval differ by at most \(r+O(r^2)+r\le4r\) for large \(N\). For equality \(d=1\). Apply (1) and (2) with \(Q=C_h N^{5/4}\). For \(h=5\), all pieces with \(n>D_h N^{1/4}\) satisfy \(J_h^F\ge J_h/2\) for a sufficiently large fixed \(D_h\). For \(h=7\), the same holds above a threshold \(N^{2/7+o(1)}\) chosen from (2), since \((5/4+6/8)/7=2/7\). Their \(n^{2h}\) sum is bounded by \(O_h(Q\mathcal A_h(F))\). On smaller pieces use \(\sum_S n^2\le M_2\le N^{5/4+o(1)}\) from the integral pair count. The two exponents are \(5/4+8/4=13/4\) and \(5/4+12(2/7)=131/28\). \(\square\)

[PROVED] For \((h,F)=(5,F_=),(7,F_1)\) and \(\delta>0\), the implication
\[
 \mathcal A_h(F)\le N^{3h/4-5/4-\delta+o(1)}
 \quad\Longrightarrow\quad
 M_{2h}(3/8)\le N^{3h/4-\gamma_h+o(1)},\qquad
 \gamma_5=\min(\delta,1/2),\quad\gamma_7=\min(\delta,4/7)
                                                                            \tag{5}
\]
gives every two-round rate \(\alpha<8/3+4\gamma_h/(3h)\).
*Proof.* Apply (4). The \(2h\)-th root gives cap exponent \(g=3/8-\gamma_h/(2h)\). The prefix split and Gibbs bound of \(00\,(1)\) give \(\beta(g)=8/3+4\gamma_h/(3h)\). \(\square\)

[PROVED] The fixed-denominator support bound (1) fails for realizations of the F5a rational quaternion construction. For each fixed \(h\ge4\) one can place \(m=\lfloor N^{31/80}\rfloor\) such rows over one \(N^{-2/5}\)-cap in a fixed short phase arc, with
\[
 |hS|={m+h-1\choose h},\qquad J_h^{F_=}(S)=0,\qquad |hS|/N^{5/4}\longrightarrow\infty .
\]
The scalar and tilted-pole controls violate the sparse conclusion \(M_{2h}(3/8)\le N^{3h/4+o(1)}\) for \(8\mid t\).
*Proof.* In each F5a parameter patch use rational \(u,v\) in
\[
 q(u,v)=\frac{(1-u^2-v^2-u^2v^2,\ 2v,\ 2uv,\ 2u)}{(1+u^2)(1+v^2)} .
\]
Inductively exclude new rows satisfying \(a q_{\rm new}=\sum_i b_i q_i\) with \(0<|a|\le h,\ |b_i|\le h\); only finitely many rows are excluded at each choice. This preserves the F5a choices outside finitely many proper affine spans and previous fibres by rational density. Equality of two different multiset sums would contradict the exclusion at their last noncancelling index. A common nonzero scalar and a common left unit translation preserve all sum relations. Finally \(31h/80>5/4\) for \(h\ge4\). For the controls a cap containing the pole has mass \(\gg N^{1/2}/(t+3)\); thus the \(2h\)-moment is \(\ge N^{h-o(1)}\). Their pole weights also violate the bounded multiplicity of the chosen shell representatives. \(\square\)

[OPEN] For the common integral norm shell and some fixed \(\delta>0\),
\[
 \mathcal A_5(F_=)\le N^{5/2-\delta+o(1)}
 \qquad\text{or}\qquad
 \mathcal A_7(F_1)\le N^{4-\delta+o(1)} .
\]
