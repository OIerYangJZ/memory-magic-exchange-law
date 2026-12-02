[PROVED] **A1.** Put \(z=(0,0,1)\), \(C=\mathrm{Cliff}_1/\mathrm U(1)\), \(\Gamma=\langle C,T\rangle\subset\mathrm{SO}(3)\), \(Z=\operatorname{Stab}(z)=\{R_z(\phi)\}\), \(\ell=t_{\min}\), \(\Lambda_t=\{g:\ell(g)\le t\}\). With \(d(p,q)=\arccos(p\cdot q)\), define
\[
 H(p)=\min_{g z=p}\ell(g),\qquad \min\varnothing=+\infty,\qquad D_a=\{p:H(p)\le a\},\qquad
 d_\infty((x,y),(u,v))=\max(d(x,u),d(y,v)).
\]
Then
\[
 \begin{aligned}
 A_h&=\{(G_1C_1z,(C_2G_2)^{-1}z):C_i\in C,\ G_i\in\Gamma,\ \ell(G_1)+\ell(G_2)\le h\}\\
 &=\{(x,y):H(x)+H(y)\le h\}=\bigcup_{a=0}^{\lfloor h\rfloor}D_a\times D_{\lfloor h\rfloor-a},\\
 d_h(x,y)&=\min_{0\le a\le\lfloor h\rfloor,\ a\in\mathbb Z}\max\{d(x,D_a),d(y,D_{\lfloor h\rfloor-a})\},\qquad M(h,\rho)=\{d_h\le\rho\}.
 \end{aligned}
\]
Indeed \(\ell(gC_i)=\ell(C_i g)=\ell(g)=\ell(g^{-1})\), and the two minimizations defining the heights are independent.

[PROVED] **A1.1.** For \(L,R\in\mathrm{PU}(2)\), put \(x=Lz,\ y=R^{-1}z\), \(\theta=d(x,Wy)\). In the manuscript's projective metric,
\[
 \operatorname{dist}_{\rm proj}(W,LZR)=2\sin(\theta/4),\qquad
 W\in T_\varepsilon(LZR)\iff d(x,Wy)\le 4\arcsin(\varepsilon/2)\quad(0<\varepsilon\le1/8).
\]
Indeed for \(L^{-1}WR^{-1}=\left(\begin{smallmatrix}a&-\bar b\\ b&\bar a\end{smallmatrix}\right)\) in \(\mathrm{SU}(2)\), \(|a|=\cos(\theta/2)\) and minimizing the squared projective distance over the phase angle gives \(2-2|a|\). For a correct segment \(P W S\simeq_\varepsilon R_z(\phi)\), take \((L,R)=(P^{-1},S^{-1})\), hence \((x,y)=(P^{-1}z,Sz)\). At \(r=2\), \(P=I\), so \(x=z\) and \(d(z,Wy)=d(W^{-1}z,y)\). Each distinct state has at most eight representatives in this inverse-word ball by the oriented-axis stabilizer. At later committed rounds both endpoints vary. For \((L,R)=(G_1C_1,C_2G_2)\) this gives exactly the coset in Theorem \(\mathrm{clifford}\).

[PROVED] **A1.2.** Use probability area \(\sigma\), \(\mathcal G_t=\Lambda_t\cap\{\ell\equiv t\pmod2\}\), \(\mathcal G_{-1}=\varnothing\), \(N=2^t\), \(q_t=2^{t+1}-1\). Set
\[
 \mu_{t,y}=24^{-1}\sum_{g\in\mathcal G_t}\delta_{gy},\quad
 K_{j,t}(x,y)=(2j+1)\int P_j(x\cdot v)\,d\mu_{t,y}(v),\quad
 E_t(J;x,y)=\sum_{2\le j\le J,\ 2\mid j}\frac{|K_{j,t}(x,y)|^2}{2j+1}.
\]
On \(V_j=\mathcal H_j^C\), put \(A_j=3\Pi_C\pi_j(T)\Pi_C\), \(Q_0=1,\ Q_1=X,\ Q_s=XQ_{s-1}-2Q_{s-2}\). For a probability-area orthonormal eigenbasis \((F_{j,b})\) of \(A_j\) with eigenvalues \(\lambda_{j,b}\), the Hecke word identity gives
\[
 K_{j,t}(x,y)=\sum_b Q_t(\lambda_{j,b})F_{j,b}(x)\overline{F_{j,b}(y)}.
\]
Inversion preserves \(\mathcal G_t\), so \(E_t(J;x,y)=E_t(J;y,x)\). Define \(\mathrm{SF}_{\rm minor}(h,\rho,\delta)\), \(0<\delta\le1/2\), by
\[
 \exists B,C<\infty\quad\forall t\in\mathbb N_0,\ J\ge2,\ x,y\in S^2:\quad
 d_{h(t)}(x,y)>\rho(J)\ \Longrightarrow E_t(J;x,y)\le C(1+t+\log(2+J))^B[J^2+N J^{3/2-\delta}].
\]

[PROVED] **A2.1.** If \(d_h(x,y)\le u\) and \(0<a+2u\le 1/4\), then
\[
 \#\{W\in\Lambda_t:d(x,Wy)\le a\}
 \le 2^{O((t+h+1)/\log(2+t+h))}\,[1+t+h+2^{t+h}(a+2u)^2].
\]
Choose one minimizing pair \((x_0,y_0)\in A_h\). For every counted \(W\),
\(d(x_0,Wy_0)\le d(x_0,x)+d(x,Wy)+d(Wy,Wy_0)\le a+2u\).
The enlarged angular cap has projective radius \(2\sin((a+2u)/4)\le1/8\). Apply Theorem \(\mathrm{clifford}\) at cost \(t+h\) to this single tube. No cardinality factor from \(A_h\) occurs.

[PROVED] **A2.2.** For a dyadic integer \(D\ge2\), \(aD\le 1/2\), and any real \(J\ge D\),
\[
 \mu_{t,y}(B(x,a))\ll q_t D^{-2}+D^{-1}\sqrt{E_t(J;x,y)}.
\]
Let \(m=D/2\), \(U_m(u)=\sum_{j=0}^{m}(2j+1)P_j(u)\),
\(V(u)=4[U_m(u)^2+U_m(-u)^2]/(m+1)^4\).
By Markov's polynomial inequality, \(\|P_j'\|_\infty\le j^2\). Thus \(P_j(\cos\theta)\ge1-j^2\theta^2/2\ge1/2\) for \(j\le m,\theta\le a\). Hence \(V(x\cdot v)\ge\mathbf 1_{B(x,a)}(v)\). Orthogonality gives \(\frac12\int_{-1}^1 U_m^2=(m+1)^2\). In \(V=\sum_{j\le D,\,2\mid j}(2j+1)c_jP_j\), \(|c_j|\le c_0=8/(m+1)^2\). Consequently
\[
 \int V(x\cdot v)\,d\mu_{t,y}(v)
 \le c_0q_t+c_0\left(\sum_{2\le j\le D,\,2\mid j}(2j+1)\right)^{1/2}\sqrt{E_t(D;x,y)}.
\]
Monotonicity in the degree cutoff gives the assertion. In particular a minor test at \(J\) controls every lower dyadic block simultaneously, including blocks at which the same pair is major.

[CONDITIONAL: SF_minor] **A2.3.** Suppose \(h(t)\le\kappa t+o(t)\), \(\kappa\ge0\). Put
\[
 \eta=\tfrac14+\tfrac\delta2,\qquad A=\min\{3,2+2\eta\},\qquad
 A_0=\min\{A,3/(1+\kappa)\}.
\]
For \(\rho(J)\le J^{-1+o(1)}\), every fixed rate \(\alpha<A_0\) follows. The loss in this bound is exactly \((A-3/(1+\kappa))_+\le 3\kappa/(1+\kappa)\). More generally the same conclusion holds for
\[
 \rho(J)\le J^{-b_*+o(1)},\qquad
 \lambda_*=\min\!\left(2,\frac{2-A_0/2}{1-\eta}\right),\qquad
 b_*=\frac{(1+\kappa)A_0-1}{2\lambda_*}.
\]
In particular \(\kappa=0,\delta=1/4\) permits \(\rho(J)=J^{-7/8+o(1)}\), and \(\kappa=0,\delta=1/2\) permits \(J^{-1+o(1)}\).

*Proof.* At depth \(t\), fix \(\alpha<\beta<A_0\), angular radius \(a=cN^{-1/\beta}\) for fixed \(c>0\), and \(D=2^{\lfloor\log_2(1/(2a))\rfloor}\). Bounded depths cost \(O_{c,\beta}(1)\). Take a dyadic \(J\asymp D^\lambda\) with \(J\ge D\), \(\lambda\ge1\). If \(d_{h(t)}(x,y)>\rho(J)\), A2.2 gives
\[
 \mu_{t,y}(B(x,a))\ll(1+t)^{O(1)}
 [N D^{-2}+J/D+\sqrt N\,J^{1-\eta}/D].
\]
Otherwise A2.1 gives, for \(\rho(J)\le J^{-b+o(1)}\),
\[
 \mu_{t,y}(B(x,a))\ll N^{o(1)}[1+N^{1+\kappa}(D^{-2}+J^{-2b})].
\]
The respective exponent constraints for a bound \(N^{1/\beta+o(1)}\) are
\[
 \beta\le3,\qquad\lambda\le2,\qquad
 \beta/2+(1-\eta)\lambda\le2,\qquad
 (1+\kappa)\beta\le3,\qquad (1+\kappa)\beta\le1+2b\lambda.
\]
At \(\beta=A_0\), the largest \(\lambda\) allowed by these constraints on the minor sum is \(\lambda_*\ge1\), and the smallest \(b\) allowed by this recentering bound is \(b_*\). The same choices work at every smaller \(\beta\). For \(b=1\) one can take \(\lambda=1\). Replacing \(D\) by either neighboring dyadic cutoff with a fixed change of \(c\) changes only constants.

For \(\Lambda_t=\mathcal G_t\sqcup\mathcal G_{t-1}\), apply the two alternatives separately at \(s=t,t-1\), using \(c2^{-t/\beta}\le c2^{-s/\beta}\). Thus no monotonicity in \(h(s)\) or \(\rho\) is needed. At \(\varepsilon=2^{-L}\) and \(t\le\alpha L+O(1)\), the required angular cap has radius \(4\arcsin(\varepsilon/2)\le c2^{-t/\beta}\) for fixed \(c\). For grid size \(K_{\rm grid}\) put \(\tau_*=\lceil\alpha\log_2 K_{\rm grid}\rceil\le\alpha L+O(1)\). Each reachable phase cell has a representative word, so its occupancy is bounded by the same profile. For \(1/\beta<\gamma<1/\alpha\) the uniform word-count bound gives the truncated Gibbs sum
\[
 Z_{1/\alpha}\le C_\gamma\sum_{t\le\tau_*} 2^{-(1/\alpha-\gamma)t}=O_\alpha(1).
\]
For a word of cost \(t>\tau_*\), \(\log_2 K_{\rm grid}\le t/\alpha\). The manuscript's Gibbs lemma gives rate \(\alpha\). Together with Theorem \(\mathrm{rate52}\), the resulting threshold is at least \(\max(5/2,A_0)\). \(\square\)

[CONDITIONAL: SF_minor] **A2.4.** In A2.3, if \(\rho(J)=K(J)/J\) with \(K(J)=o(\log J)\), one also obtains every fixed rate below
\[
 A_1=\min\!\left\{A,\frac4\kappa,\frac4{1+(1-\eta)\kappa}\right\},\qquad 4/0=+\infty.
\]
In particular the loss is zero for \(\kappa\le2/A\). Indeed for \(\alpha<\beta<A_1\) choose \(\lambda\ge1\) with
\[
 \kappa\beta/2<\lambda\le \min\!\left(2,\frac{2-\beta/2}{1-\eta}\right).
\]
The right endpoint exceeds \(1\) and \(\kappa\beta/2\). At the test cutoff \(J\asymp N^{\lambda/\beta}\), C2.1 applies for all sufficiently large \(t\), with factor \(N^{o(1)}\). The minor bound therefore controls \(E_t(J;x,y)\) globally at this cutoff. A2.2 and the minor exponent inequalities of A2.3 give \(N^{1/\beta+o(1)}\) for the cap. The two parity balls and the Gibbs sum are as in A2.3.
