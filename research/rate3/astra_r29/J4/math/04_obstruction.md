[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(A=\mathbb Z[\sqrt2]\),
\(R_\pm=\sqrt{n_t^\pm}\), \(N=2^t\), \(M=|\mathcal W_t|\asymp N\),
\(r=N^{-3/8}\), \(h=4r\). For \(w\cdot w=n_t\) put
\(q^\pm(w)=[w^\pm/R_\pm]\), \(t_\pm(w)=|\operatorname{Re}w^\pm|/R_\pm\).
Let \(W\subset\mathcal O/\{\pm1\}\) be the numerator set of \(\mathcal W_t\)
at norm \(n_t\), \(\mu=M^{-1}\sum_{w\in W}\delta_{q^+(w)}\).
For all sufficiently large \(t\) there exist
\[
 W'\subset\{w\in K^4:w\cdot w=n_t\}/\{\pm1\},\qquad
 \phi:W\xrightarrow{\sim} W',\qquad
 \nu=M^{-1}\sum_{w\in W'}\delta_{q^+(w)}
\]
such that, choosing signs compatibly,
\[
 (\phi(w)_0,\phi(w)_3,\phi(w)_1^2+\phi(w)_2^2)=(w_0,w_3,w_1^2+w_2^2),\qquad
 \#\{w:\phi(w)\ne w\}=\lfloor N^{3/8}\rfloor,\qquad
 \#\{w:t_+(w)=z,\ \phi(w)\ne w\}\le1\quad(0\le z\le1),
\]
\[
 \max(t_+(w),t_-(w))>2^{-1/2}\ \Longrightarrow\ \phi(w)=w,\qquad
 \phi(w)\ne w\ \Longrightarrow\ \phi(w)\notin\mathcal O/\{\pm1\}.
\]
With \(\widehat\xi(\pi)=\int\pi(q)\,d\xi(q)\) for any unitary representation,
\[
 P\nu=P\mu,\qquad
 \sup_{\pi}\|\widehat\nu(\pi)-\widehat\mu(\pi)\|_{\rm op}
 \le 2\lfloor N^{3/8}\rfloor/M,\qquad
 \sup_{\pi\ {\rm irred.},\,\pi\ne1}\|\widehat\mu(\pi)\|_{\rm op}\le B_t
 \ \Longrightarrow\
 \sup_{\pi\ {\rm irred.},\,\pi\ne1}\|\widehat\nu(\pi)\|_{\rm op}
 \le B_t+O(N^{-5/8}).
\]
For \(p=8,\infty\), \(1/\infty=0\),
\[
 \|P_k(I-P)(\nu*K_h)\|_p\gg N^{\,1/8-3/(4p)}.
 \tag{1}
\]

*Proof.* Among the four absolute coordinates of each \(w^\pm/R_\pm\)
at most one exceeds \(2^{-1/2}\) at each place. Left multiplication by
\(1,i,j,k\) permutes \(W\) and takes the four coordinates to the scalar
coordinate up to sign. Thus at least \(M/2\) words have
\(\max(t_+,t_-)\le2^{-1/2}\). Fix the scalar \(w_0\) up to sign.
By \(2w_1\in A\), \(|w_1^\pm|\le R_\pm\) and
\(|{\rm N}_{K/\mathbb Q}(2w_1-2u_1)|\ge1\) for \(u_1\ne w_1\),
there are \(O(1+R_+R_-)\) choices for \(w_1\).
Each resulting affine plane has at most \(N^{o(1)}\) shell points by E5.
Thus each scalar class has at most \(N^{1/2+o(1)}\) words. The same bound holds with the third imaginary coordinate fixed. Remove from the \(M/2\) words those with \(|w_3^+|\le R_+\kappa\), \(\kappa=N^{-1/32}\). There are \(O(1+\sqrt N\kappa)\) such third coordinates by norm spacing, hence \(o(M)\) removed words. Remove also \(w_1=w_2=0\), costing \(N^{o(1)}\) by E5.

Write \(\vartheta(w)=\angle(p_k(q^+(w)),k)\in(0,\pi)\), so that
\[
 \cos^2(\vartheta(w)/2)=((w_0^+)^2+(w_3^+)^2)/R_+^2.
\]
Partition \([0,\pi]\) into \(O(1/r)\) intervals of length \(\le r/16\). Some interval contains \(\gg Nr\) retained words. For each scalar up to sign, \((w_3^+/R_+)^2\) ranges over an interval of length \(O(r)\) there. Since \(|w_3^+|/R_+>\kappa\), this gives two intervals of lengths \(O(r/\kappa)\) for \(w_3^+/R_+\). Fixing \(w_0,w_3\) costs at most \(N^{o(1)}\) by E5. The occupancy per scalar class is therefore
\[
 \ll N^{o(1)}(1+\sqrt N r/\kappa)=N^{5/32+o(1)}.
\]
The interval contains \(\gg N^{15/32-o(1)}\) distinct scalar classes. Choose \(L=\lfloor N^{3/8}\rfloor\) words in distinct such classes, and \(x\in S^2\) of colatitude the interval midpoint. Take \(C=p_k^{-1}(x)\).

For each chosen \(w\) set \(\phi(w)=bwb^{-1}\) with \(b\in\mathbb Q+\mathbb Q k,\ b\ne0\). This preserves \(w_0,w_3,w_1^2+w_2^2\) in \(K\), hence both real and conjugate colatitudes exactly, as well as the reduced norm. These rotations are dense in the rotations about \(k\) by density of rational pairs in the plane. Since the projected point is off the poles, an open arc of choices gives \(\angle(p_k(q^+(\phi(w))),x)<r/8\), hence \(q^+(\phi(w))\in T_{r/8}(C)\). Infinitely many distinct images lie in this tube. Avoid the finite subset of \(\mathcal O/\{\pm1\}\) on the two-place norm shell. Distinct chosen scalar classes stay distinct. Take \(\phi(w)=w\) elsewhere.
Class averaging gives \(P\nu=P\mu\). Unitarity gives the operator estimate
by summing \(L\) differences of norm at most \(2/M\).

For \(g\in T_{r/8}(C)\) the Hausdorff distance from \(gH_k\) to \(C\)
is at most \(r/8\), by right invariance. A ball of radius \(h\) about a
point of \(T_{h/2}(gH_k)\) cuts an arc of length \(\gg h\) on \(gH_k\), and
every such ball cuts length \(O(h)\). Since \(m(B_h)\asymp h^3\),
\[
 P_k(\nu*K_h)(g)\gg h^{-2}L/M,\qquad
 P_k((P\mu)*K_h)(g)\ll h^{-2}(P\mu)(T_{2h}(C)).
\]
By 01_trace_axes (5), \((P\mu)(T_{2h}(C))\le h^2 N^{o(1)}\), uniformly in \(C\).
The central \(K_h\) commutes with conjugacy averaging. On \(T_{r/8}(C)\)
the difference is \(\gg N^{1/8}\). Its measure is \(\asymp N^{-3/4}\),
giving (1). \(\square\)

[PROVED] Let \(U\) be the projective Clifford group and \(X\subset G\).
Then
\[
 UX=X,\qquad
 \{|\operatorname{Re}q|:[q]\in X\}\subseteq t_+(W)
 \quad\Longrightarrow\quad
 X\subseteq\{q^+(w):w\in\mathcal O,\ w\cdot w=n_t\}.
 \tag{2}
\]
For a single \(t\ge1\), let \(\nu\) be a left-\(U\)-invariant probability on \(G\) with \(P\nu=P\mu\). Then
\[
 \operatorname{supp}\nu\subseteq\mathcal W_t,\qquad
 \nu=M^{-1}\sum_{q\in X}\delta_q,\quad |X|=M
 \quad\Longrightarrow\quad X=\mathcal W_t.                       \tag{3}
\]

*Proof.* For \(B(u,v)=2u\cdot v\) take
\[
 (e_1,e_2,e_3,e_4)
 =\left(1,\frac{1+i}{\sqrt2},\frac{1+j}{\sqrt2},
              \frac{1+i+j+k}{2}\right).
\]
These are norm-one Clifford units of the order. Their coordinate matrix
has determinant \(1/4\), and their Gram matrix for \(B\) is integral over \(A\)
with determinant \(2^4(1/4)^2=1\). Hence \(L=\sum_jAe_j\) equals its
\(B\)-dual. Since \(L\subseteq\mathcal O\) and \(B(\mathcal O,e_j)\subset A\) by integrality of reduced trace and \(\overline e_j=e_j^{-1}\in\mathcal O\), one has \(L=\mathcal O\).
For \([q]\in X\), \([q']=[e_j^{-1}q]\in X\), so
\[
 B(R_+q,e_j^+)=2R_+\operatorname{Re}((e_j^+)^{-1}q)\in A^+
\]
by the scalar support and \(2w_0\in A\). The inverse Gram matrix is over
\(A\), whence \(R_+q=w^+\) for \(w\in L\).
Now \((w\cdot w)^+=R_+^2=n_t^+\) implies \(w\cdot w=n_t\).
For (3), equality of the conjugation averages gives the same law of \(|\operatorname{Re}q|\), whose support is finite. By (2) all atoms lift to the order at norm \(n_t\). Set \(\varpi=\sqrt2\) and write \([w]_\varpi\) for reduction in \(\mathcal O/\varpi\mathcal O=M_2(\mathbb F_2)\) from checked R4 (A1). Since \(t\ge1\), the reduction has rank zero or one. The norm-one Clifford units map onto \({\rm GL}_2(\mathbb F_2)\), since \(e_2,e_3\) reduce to its upper and lower elementary transvections. In rank one write \([w]_\varpi=ab^{\mathsf T}\), \(a,b\ne0\). For a uniform Clifford unit \(u\), \([u]_\varpi a\) is uniform on the three nonzero vectors. Hence
\[
 \Pr_u\{\operatorname{trd}(uw)\notin\varpi A\}
   =\Pr_u\{b^{\mathsf T}[u]_\varpi a=1\}=2/3 .
\]
In rank zero the probability is zero. The trace-unit test is a function of the absolute real scalar on this shell: the field element \(\operatorname{trd}w\) is recovered up to sign from its first embedding. By 01_trace_axes (1), every atom of \(\mu\) has rank one. Its trace-unit probability is \(2/3\) by left Clifford invariance, hence so is that of \(\nu\). Averaging the same test over left Clifford translates of \(\nu\) gives \((2/3)\nu\{[w]_\varpi\ne0\}=2/3\). Primitivity and 01 (1) give (3). \(\square\)
