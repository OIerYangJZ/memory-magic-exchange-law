[PROVED] **G3.1.** Write \(R=\mathbb Z[\sqrt2],\ \varpi=\sqrt2,\ \omega=e^{i\pi/4},\ z=\hat z\). Let \(a=Lz\) with \(\ell(L)=h\), \(B=\varpi^h L\in M_3(R)\), \(s=\varpi^{t+h}\). For \(Z\in R\) put
\[
 \mathcal W_{t,L}(Z)=\{X+iY\in R[i]: X^2+Y^2=2^{t+h}-Z^2,\ B(X,Y,Z)^\top\in 2^h R^3\}.
\]
The mass of the signed latitude \(Z/s\) in the pushforward of \(\mu_{t,z}\) by \(p\mapsto a\cdot p\) is \(\#\mathcal W_{t,L}(Z)/6\). Indeed write \(p=v/\varpi^t\) as in D1.1a. The map \(v\mapsto B^\top v=(X,Y,Z)^\top\) is injective, with inverse \(2^{-h}B(X,Y,Z)^\top\). Its norm condition is precisely the norm equation displayed above. Thus the usual cyclotomic representations of \((s-Z)(s+Z)\) have both the order condition \(X+iY\in R[i]\) of D1.1b and the displayed dyadic congruence. At \(L=I\) this is exactly the round-22 signed fibre.

[PROVED] **G3.2.** For \(a=Lz,b=R_0z,\ \ell(R_0)=k,\ m=t+h+k,\ s=\varpi^m\), take any \(V_p z=p\) for each \(p=(X,Y,Z)/s\in D_m\). Define
\[
 c(p)=\sum_{l=0}^7\mathbf1_{L V_p T^l R_0^{-1}\in\mathcal G_t},\qquad
 b_Z=\frac1{24}\sum_{X+iY\in R[i]:\ X^2+Y^2=s^2-Z^2} c((X,Y,Z)/s).
\]
Then \(b_Z\) is the exact mass of \(a\cdot gb=Z/s\). Indeed \(L^{-1}gR_0\) has cost at most \(m\), and its last column is \(p\). All eight lifts of \(p\) are \(V_pT^l\) by D1.1a. The parity of the \(\omega\)-exponent of the cyclotomic unitary determinant selects four possible \(l\), so \(0\le c(p)\le4\). Conversely each retained lift gives one \(g\), independently of the choice of \(V_p\). The folded masses \(W_u=\sum_{|Z|/s=u} b_Z\) are bounded by the corresponding pole masses at depth \(m\).

[PROVED] **G3.3.** Put \(L_J(u,v)=\sum_{j\in I_J}(2j+1)P_j(u)P_j(v)\). At the arithmetic pair of G3.2,
\[
 E_t(J;a,b)=D+O,\quad D=\sum_u W_u^2L_J(u,u),\qquad
 O=\sum_{d\in R\setminus\{0\}}\ \sum_{Z:\,2Z+d\ne0}b_Z b_{Z+d} L_J(Z/s,(Z+d)/s).
\]
Indeed the two excluded equations are precisely equality of the folded latitudes. By G3.2, positivity of \(L_J(u,u)\) and D1.3c,
\[
 0\le D\ll 2^{h+k}NJ(1+t+h+k)^2\qquad(J_0\le J\le 2^{t+h+k}).
\]
For fixed \(h,k\) and \(0<\delta\le1/2\) on the two curves, an upper bound \(E_t/(NJ)\ll(1+t)^B J^{1/2-\delta}\) for some \(B\) is equivalent to the same one-sided bound for \(O/(NJ)\), allowing a change of \(B\). The four norm factors at shift \(d\) are \(s\pm Z,s\pm(Z+d)\), with the membership weights of G3.1 or G3.2.

[PROVED] **G3.4.** Let \(e(\phi)=(\cos\phi,\sin\phi)^\top\), \(n(r,\phi)=(\sin r\, e(\phi),\cos r)\), \(x=L n(r,\phi),\ y=R_0 n(r',\psi)\). For \(M=L^{-1}gR_0\) partition rows and columns as \((\perp,3)\). Each word contributes at latitude
\[
 u_g=\cos r\cos r' M_{33}
 +\sin r\cos r' e(\phi)^\top M_{\perp3}
 +\cos r\sin r' M_{3\perp}e(\psi)
 +\sin r\sin r' e(\phi)^\top M_{\perp\perp}e(\psi).
\]
Thus the exact energy in the neighbourhood is \(24^{-2}\sum_{g,g'\in\mathcal G_t}L_J(u_g,u_{g'})\). For \(y=z\) the G3.1 weights refine to mass \(1/6\) per solution \(w=X+iY\), at \((Z\cos r+\sin r\,\Re(e^{-i\phi}w))/\varpi^{t+h}\). These identities follow by matrix multiplication. At \(r,r'=O(1/J)\) the kernel arguments retain the azimuths within each norm fibre. At zero displacement they give G3.3.

[PROVED] **G3.5.** Let \(L_t\) denote either continuum supremum \(S^2_t\) or \(S_t\). On either specified curve, the corresponding SF test reads
\[
 L_t(N^\kappa)\ll (1+t)^B J^{1/2-\delta},\qquad 0<\delta\le1/2 .
\]
Indeed division by \(NJ\) gives \(J/N+J^{1/2-\delta}\), and \(J/N\le1\). A polylogarithmic bound on that curve passes every such test. A lower bound \(L_t\ge J^{c-o(1)}\) on a subsequence excludes every \(\delta>1/2-c\) for that endpoint class. At equality the quotient \(L_t/J^c\) must be bounded by a power of \(1+t\). A finite set of scanned values is compatible with either continuation \((1+t)^2\) or \(J^c\) of the numerical sequence beyond the sampled depths.

[CONDITIONAL: uniform fixed-pole SF(δ)] **G3.6.** Every rate \(\alpha<\min(3,5/2+\delta)\) follows for \(r=2\) (SA), by A2.3 with the endpoint fixed, for the full range of depths and cutoffs in its hypothesis.

[CONDITIONAL: uniform two-endpoint SF(δ)] **G3.7.** Every rate \(\alpha<\min(3,5/2+\delta)\) follows also for rounds \(r\ge3\), by A2.3. For fixed \(h,K\) the same hypothesis can be imposed on \(d_h>K/J\) by C2.2.

[OPEN] **G3.8.** \(\mathrm{SF}(1/2)\) for the pole slice at all \((t,J)\), and its two-endpoint strengthening, including the requisite upper bound for the shifted norm-form sums of G3.3 and the perturbed kernels of G3.4 uniformly in the applicable parameters.

[PROVED] **G3.9.** For \(X=S^2\) or \(S^2\times S^2\), let \(S_X\) denote the corresponding normalized supremum, the first choice with one endpoint fixed at \(z\). The uniform endpoint estimate at \(\delta=1/2\) is exactly
\[
 \exists C,B\quad \forall t\in\mathbb N_0,\ J\ge2:\quad S_X(t,J)\le C(1+t+\log(2+J))^B(1+J/N)
\]
where \(J\) can be real. This is division of the SF bound by \(NJ\). For the slice, at fixed \(h,K\), restricting this estimate to \(d(x,D_h)>K/J\) is equivalent to the global slice bound: \(d_h(z,x)=d(x,D_h)\), and C2 moves the free endpoint with the other held fixed. The small-cutoff estimate is the one in C2.2. The same argument applies with \(J^{1/2-\delta}\) in place of 1.

[CONDITIONAL: uniform endpoint estimate G3.9] **G3.10.** Every \(\alpha<3\) follows for SA with \(X=S^2\), and for all committed rounds with \(X=S^2\times S^2\), by G3.6–G3.7.

[PROVED] **G3.11.** Put \(a=\sqrt2-1,\ d=5-2\sqrt2,\ v=(1,1,a),\ p=v/\sqrt d\). Then \(H(p)=\infty\), and the line of \(p\) is fixed, up to Clifford conjugacy, by a word of cost one and infinite order. Indeed \(HT\) fixes \((1,-a,1)\), with trace \(-1/\sqrt2\), which is not an algebraic integer. A finite-order matrix has algebraic-integer trace. Moreover \(N_{\mathbb Q(\sqrt2)/\mathbb Q}(d)=17\), hence \(1/\sqrt d\notin\mathbb Q(\sqrt2)\). All finite-height coordinates belong to that field.

[PROVED] **G3.12.** At \((p,p)\) of G3.11 let \(s=\varpi^t\), \(w=s g v\in R^3\) for \(g\in\mathcal G_t\), \(b=(1,-1,0),\ c=v\times b=(a,a,-2)\). Then
\[
 X=b\cdot w,\ Y=c\cdot w,\ Z=v\cdot w,\qquad
 p\cdot gp=\frac{Z}{sd},\qquad Y^2+dX^2=2(s^2d^2-Z^2).
\]
The squared norms of the orthogonal frame \((b,c,v)\) are \(2,2d,d\). Use \(w\cdot w=s^2d\). Thus the signed fibre mass is \(1/24\) times the sum over the indicated binary norm representations of the number of words giving the triple \((X,Y,Z)\). Its quadratic extension is \(\mathbb Q(\sqrt2,\sqrt{-d})\). One cannot replace this word multiplicity by the oriented coordinate-axis stabilizer count from D1.1a.

[PROVED] **G3.13.** Let \(a=\sqrt2-1\), \(p_*=(1,1,a)/\sqrt{2+a^2}\), \(p_\bullet=(1,a,a)/\sqrt{1+2a^2}\). For every cutoff,
\[
 E_t(J;p_*,p_*)\in\mathbb Q(\sqrt2),\qquad
 E_t(J;p_*,p_*)^\bullet=E_t(J;p_\bullet,p_\bullet).
\]
In fact each latitude at the first pair belongs to \(\mathbb Q(\sqrt2)\). Applying \(\bullet\) to the Clifford generators fixes their signed permutation matrices, and \(T^\bullet=R_z(\pi)T\), so both the minimum cost and the parity ball are preserved by the involution. In the conjugate latitude, the axis line has coordinates proportional to \((1,1,-1/a)\), which folds to \(p_\bullet\). The simultaneous signed permutation merely conjugates the parity ball. The rational coefficients of every \(P_j\) give the energy identity.
