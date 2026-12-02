[PROVED] **M1.** Put \(K=\mathbf Q(\sqrt2),\ R=\mathbf Z[\sqrt2],\ s=(\sqrt2)^t,\ N=2^t\); let \(\bullet\) denote conjugation in \(K\). For \(x\in S^2\) put \(u_p=x\cdot p\), and let
\[
 \Lambda=\{(v,v^\bullet):v\in s^{-1}R^3\},\qquad
 B_x(b,w)=\{(v,z):|v|\le b,\ |z|\le2,\ |x\cdot v|\le w\}.
\]
For \(b,w>0\), let \(\lambda_i\) be the real successive minima of \((B_x(b,w),\Lambda)\), and write \(V=\operatorname{span}_K\{v:(v,v^\bullet)\in B_x(b,w)\}\), taking \(v\in s^{-1}R^3\) in this span. Then
\[
 \lambda_{2i}\le\sqrt2\,\lambda_{2i-1}\quad(1\le i\le3),\qquad
 \dim_K V=3\quad\Longrightarrow\quad
 \#(B_x(b,w)\cap\Lambda)\ll N^3 b^2\min(w,b).
 \tag{M1}
\]
Indeed the embedding of a \(K\)-linearly independent family \(v_1,\ldots,v_i\), together with the embeddings of \(\sqrt2 v_1,\ldots,\sqrt2 v_i\), is real-linearly independent. This follows by applying both real embeddings to a nonzero \(i\)-rowed minor. Conversely a \(K\)-subspace of dimension \(i-1\) embeds into the product of two real spaces of dimensions \(i-1\). Hence \(2i-1\) real-linearly independent lattice vectors in \(\lambda_{2i-1} B_x\) supply \(i\) vectors independent over \(K\). Multiplication by \(\sqrt2\) maps their embeddings into \(\sqrt2\lambda_{2i-1}B_x\).

For \(\dim_K V=3\), take three such vectors in \(B_x\) and the three multiples in \(\sqrt2 B_x\). The generated sublattice \(\Lambda_0\) has a fundamental parallelepiped \(P\subset 6\sqrt2 B_x\). For each coset \(\Lambda_0+a\), the translates of \(P\) by \((\Lambda_0+a)\cap B_x\) are disjoint up to null boundaries and contained in \((1+6\sqrt2)B_x\). Sum over the \(\operatorname{vol}(P)/\operatorname{covol}(\Lambda)\) cosets. Now \(\operatorname{covol}(\Lambda)=(2\sqrt2/N)^3\), and \(\operatorname{vol}(B_x)\ll b^2\min(w,b)\). \(\square\)

[PROVED] **M2.** For the pole source the \(\mathfrak p^t\)-word identity (latitude.md D1.1a) is
\[
 \mu_{t,\hat z}=\tfrac16\sum_{p\in D_t}\delta_p,\qquad
 D_t=\{p\in s^{-1}R^3:|p|=|p^\bullet|=1\}.
 \tag{M2a}
\]
For each affine real plane \(L\) one has \(\#(D_t\cap L)\le N^{o(1)}\), uniformly in \(L\), by the exact-fibre theorem (astra_longpair.md, Theorem 1). Consequently for \(0\ne v\in s^{-1}R^3\),
\[
 r_t(v)=\#\{(p,p')\in D_t^2:p-p'=v\}\le N^{o(1)},\qquad
 p\cdot v=|v|^2/2.
 \tag{M2b}
\]
If \(\dim_K V\le2\) in M1, then for each fixed \(p\),
\[
 \#\{p'\in D_t: (p-p',(p-p')^\bullet)\in B_x(b,w)\}\le N^{o(1)}.
 \tag{M2c}
\]
Indeed choose a real plane \(L_0\) through zero containing the first embedding of \(V\); then \(p'\in p+L_0\). If \(\dim_K V=3\), M1 and M2b give
\[
 \#\{(p,p')\in D_t^2:p\ne p',\ (p-p',(p-p')^\bullet)\in B_x(b,w)\}
 \le N^{3+o(1)}b^2\min(w,b).
 \tag{M2d}
\]
In particular
\[
 \sup_{x\in S^2}\#\{(p,p')\in D_t^2:|x\cdot(p-p')|\le w\}
 \le N^{o(1)}(N+N^3w).
 \tag{M2e}
\]
Here \(b=2,\ |D_t|=6(2N-1)\), and the omitted \(v=0\) has \(r_t(0)=|D_t|\). \(\square\)

[PROVED] **M3.** For \(2\le J\le\sqrt N,\ 0<w\le J^{-2}\), set
\[
 F_J(u,v)=\sum_{j\ge0,\ 2\mid j}(2j+1)e^{-j/J}P_j(u)P_j(v),\qquad
 R_p=\max\{J^{-1},\sqrt{1-u_p^2}\}.
\]
For every array \(|H(p,p')|\le F_J(u_p,u_{p'})\),
\[
 \sup_{x\in S^2}
 \sum_{p,p'\in D_t}{\bf1}_{\{||u_p|-|u_{p'}||\le w\}}|H(p,p')|
 \le N^{o(1)}\big[NJ+N^3 Jw\big].
 \tag{M3}
\]
Indeed \(-D_t=D_t\), and \(F_J\) is nonnegative and even in each argument. It suffices to sum \(F_J\) with \(|u_p-u_{p'}|\le w\), and double. Partition the first index by \(R\le R_p<2R\), \(R=2^k/J\), \(0\le k\le\lfloor\log_2 J\rfloor\). Then
\[
 |u_p^2-u_{p'}^2|\le2w,\quad R_{p'}\asymp R_p,\quad
 |p-p'|\le\sqrt{1-u_p^2}+\sqrt{1-u_{p'}^2}+|u_p-u_{p'}|\le 8R .
\]
Thus use M1 for \(B_x(8R,w)\) separately at each \(R\). By Cauchy--Schwarz in the positive-coefficient Legendre series and the diagonal Poisson bound (astra_sf_proof.md (9)),
\[
 0\le F_J(u_p,u_{p'})\le\sqrt{F_J(u_p,u_p)F_J(u_{p'},u_{p'})}\ll J/R .
\]
At \(\dim_K V=3\) the sum at \(p\ne p'\) is \(\ll N^{3+o(1)}JwR\) by M2d. The sum of these \(R\)'s is \(\le2\). At \(\dim_K V\le2\) M2c costs at most \(N^{o(1)}J/R_p\) per row. The same bound covers \(p=p'\) for every \(R\). The projection cap estimate of astra_sf_proof.md (10) and M2a give
\[
 \#\{p:\sqrt{1-u_p^2}\le a\}\ll Na^2+(1+t)\sqrt N\quad(0\le a\le1).
\]
Therefore by integration in \(a\),
\[
 \sum_{p\in D_t}J/R_p
 =J\left[|D_t|+\int_{1/J}^1\#\{p:\sqrt{1-u_p^2}\le a\}\,\frac{da}{a^2}\right]
 \ll NJ+(1+t)\sqrt N J^2 .
\]
This proves M3. In particular for \(J=N^{4/11}\),
\[
 w=N^{-21/11}=N^{-2}J^{1/4}\quad\Longrightarrow\quad
 \sum_{||u_p|-|u_{p'}||\le w}|H(p,p')|
 \le N^{o(1)}NJ^{5/4}=N^{16/11+o(1)} .
 \qquad\square
\]

[PROVED] **M4.** For \(x\in S^2,\ c\in[-1,1],\ 0<w\le1\), define \(L_x(w,c)=\{p\in D_t:|u_p-c|\le w\}\). For any \(0\ne a\in R^3\), put \(A=|a^\bullet||a\cdot x|,\ B=|a^\bullet||a-(a\cdot x)x|\). Then
\[
 \# L_x(w,c)\le N^{o(1)}[1+N(Aw+B)],\qquad
 \#\{p\in D_t:d(p,x)\le e\}\le N^{o(1)}[1+N(Ae^2+Be)]\quad(0<e\le1).
 \tag{M4a}
\]
Indeed the conjugates of the levels \(a\cdot(sp)\in R\) have magnitude at most \(\sqrt N|a^\bullet|\). Distinct levels differ in the first embedding by at least \((2\sqrt N|a^\bullet|)^{-1}\) by the algebraic norm. For the strip, the levels from \(p\in L_x(w,c)\) lie within \(\sqrt N\,(|a\cdot x|w+|a-(a\cdot x)x|)\) of \(\sqrt N(a\cdot x)c\). For the cap use \(|x\cdot p-1|\le e^2/2,\ |p-(x\cdot p)x|\le e\). Each level is an affine plane section as in M2.

For every \(Q\ge1\) there exists such an \(a\) with \(A\ll Q,\ B\ll Q^{-1/2}\). Indeed apply Minkowski's first theorem to the embedded \(R^3\) in the symmetric convex body
\[
 |a^\bullet|\le C,\qquad |a\cdot x|\le Q,\qquad
 |a-(a\cdot x)x|\le Q^{-1/2}.
\]
Its volume is \(8\pi^2 C^3/3>2^6(2\sqrt2)^3\) for \(C=5\). Thus \(Q=w^{-2/3}\) gives
\[
 \sup_{x,c}\#L_x(w,c)\le N^{o(1)}(1+Nw^{1/3}),\qquad
 \sup_{x,c}\#L_x(N^{-3},c)\le N^{o(1)} .
 \tag{M4b}
\]
For \(e=N^{-4/11}\) an axis admitting \(A\le N^{1/11},\ B\le N^{-3/11}\) satisfies \(\#\{p:d(p,x)\le e\}\le N^{4/11+o(1)}\) by M4a. \(\square\)

[PROVED] **M5.** For \(0<w\le\min(1,b)\), \(B=B_x(b,w)\), set
\[
 V=\frac{\operatorname{vol}(B)}{\operatorname{covol}\Lambda}
 =\frac{(32\pi/3)\,2\pi(b^2w-w^3/3)}{(2\sqrt2/N)^3}.
\]
Uniformly in \(x\) one has \(\lambda_6(B,\Lambda)\ll (Nw)^{-1/2}\). For \(Nw\to\infty\), uniformly also in \(y\in\mathbb R^6\),
\[
 \#((y+B)\cap\Lambda)= V\big(1+O((Nw)^{-1/2})\big).
\]
Indeed choose a unit \(e=(1+\sqrt2)^n\) with \(|e|\asymp\sqrt w\), so \(|e^\bullet|\asymp w^{-1/2}\). The six embeddings of \((e/s)e_i,(\sqrt2 e/s)e_i\), \(1\le i\le3\), form a lattice basis, all in \(C(Nw)^{-1/2}B\). Their fundamental parallelepiped lies in \(hB\) with \(h\ll(Nw)^{-1/2}\). Its translates anchored at points of \(y+B\) cover \(y+(1-h)B\) and lie inside \(y+(1+h)B\), up to null boundaries. Take volumes.

For \(x=x_*\) of C2 one has, for every \(i\),
\[
 \lambda_i(B,\Lambda)\asymp V^{-1/6},\qquad
 \#((y+B)\cap\Lambda)=V+O(V^{5/6})\quad(V\to\infty).
\]
Indeed any nonzero vector in \(\lambda B\) gives, by the norm inequality in C2 applied to \(sv\),
\[
 \lambda w\ge |x_*\cdot v|\gg N^{-3}(\lambda b)^{-2}(2\lambda)^{-3}.
\]
Thus \(\lambda_1\gg V^{-1/6}\), and Minkowski's second theorem gives \(\prod_i\lambda_i\ll V^{-1}\), hence \(\lambda_6\ll V^{-1/6}\). Take a sublattice generated by six independent vectors in \(2\lambda_6B\). In each coset its fundamental parallelepiped sandwiches the count between the two dilated volumes as above, divided by the sublattice covolume. Sum over cosets. In particular at \(b=2,\ w=J^{-1}=N^{-4/11}\) all axes have full rank, with \(V\asymp N^{29/11}\); the relative errors above are \(O(N^{-7/22})\) uniformly and \(O(N^{-29/66})\) at \(x_*\). \(\square\)
