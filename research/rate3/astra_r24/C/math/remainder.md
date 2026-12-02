[PROVED] **R1.** Use \(J=N^{4/11},\ W=N^{16/11},\ q=2N-1,\ w_0=N^{-21/11},\ s_0=\lfloor3t/11\rfloor\). For \(p,p'\in D_t\), set
\[
 u=x\cdot p,\quad u'=x\cdot p',\quad
 \omega_t(p,p')=\frac1{16}\#\{(g,h)\in\mathcal G_t^2:g\hat z=p,\ h\hat z=p',\ \ell(hg^{-1})>2s_0\}.
\]
Define \(\mathcal A_x\) by the inequalities
\[
 \big||u|-|u'|\big|>w_0,\qquad
 |\arccos u-\arccos u'|\le16/J,\qquad L_x(p,p')>w_0,\qquad \Phi_x(p,p')>N^{-10/11}.
\]
With the signed latitude kernel \(H_J\) of K1, put
\[
 R_t(x)=\frac1{36}\sum_{(p,p')\in\mathcal A_x}\omega_t(p,p')H_J(u,u'),\qquad
 R_t^*(x)=\frac1{36}\sum_{(p,p')\in\mathcal A_x}H_J(u,u').
\]
Uniformly in \(x\),
\[
 \begin{aligned}
 &0\le R_t^*(x)-R_t(x)\le N^{16/11+o(1)},\\
 &0\le q^2+S(x)-R_t(x)\le N^{16/11+o(1)},\\
 &q^2-N^{16/11+o(1)}\le R_t(x)\le q^2+N^{19/11+o(1)} .
 \end{aligned}                                                       \tag{R1}
\]
Indeed \(0\le\omega_t\le1\) by the exact fourfold lift. K4 bounds every deleted short-quotient term by positivity of the sum. The angular restriction costs zero by K1. V2 and V3 bound the remaining deletions. Apply the two bounds on \(S(x)\) in K2. The same inequalities up to \(N^{16/11+o(1)}\) hold upon omitting either or both of \(L_x>w_0,\ \Phi_x>N^{-10/11}\), or upon replacing \(w_0<\big||u|-|u'|\big|\) by \(0<\big||u|-|u'|\big|\).

[PROVED] **R2.** With \(s=(\sqrt2)^t\), let \(d,m\in R^3\) satisfy
\[
 d\ne0,\qquad m\equiv d\pmod{2R^3},\qquad m\cdot d=0,\qquad |m|^2+|d|^2=4N.
\]
Put \(p=(m+d)/(2s),\ p'=(m-d)/(2s)\). Then
\[
 R_t^*(x)=\frac1{36}\sum_{d,m\ :\ (p,p')\in\mathcal A_x}
 H_J\!\left(\frac{x\cdot(m+d)}{2s},\frac{x\cdot(m-d)}{2s}\right).
                                                                    \tag{R2}
\]
Indeed \(d=s(p-p'),\ m=s(p+p')\) gives a bijection with distinct ordered states by M2a. The equations in \(R\) also impose both sphere equations under the conjugate embedding. The slab is signed, with
\[
 0< |x\cdot d|/s\le16N^{-4/11},\qquad
 \min(|x\cdot d|,|x\cdot m|)/s>N^{-21/11}.
\]
The first bound follows from the support and Lipschitz continuity of cosine, and the second from folding.

[PROVED] **R3.** At \(x=\hat z\) let \(f_t(z)=\#\{p\in D_t:sp_3=z\}\) for \(z\in R\), extended by zero. The bound \(R_t(\hat z)-q^2\le N^{16/11+o(1)}\) is equivalent to
\[
 \frac1{36}
 \sum_{\substack{0\ne h\in R:\ |h|\le16s/J,\ |h^\bullet|\le2s}}
 \ \sum_{z\in R:\ 2z+h\ne0} f_t(z) f_t(z+h)
 H_J(z/s,(z+h)/s) -q^2
 \ \le N^{16/11+o(1)},                                             \tag{R3}
\]
with zero-multiplicity summands omitted. Indeed this sum before subtraction is the positive kernel sum over unequal folded latitudes by K1. Its difference from \(R_t(\hat z)\) is bounded by R1. For \(|z|<s\), \(f_t(z)=\#\{X+iY\in R[i]: X^2+Y^2=N-z^2\}\) by D1.1b. Away from \(\mathfrak p\) the norm multiplicities in the inner sum involve the four linear factors \(s-z,s+z,s-z-h,s+z+h\) of D1.1c. The number of possible shifts in this sum is \(O(1+N/J)\), since distinct shifts under the conjugate bound are separated by \(1/(4s)\) in the first embedding.

[OPEN] **R3a.** The shifted correlation inequality (R3) at \(J=N^{4/11}\), with error exponent \(16/11+o(1)\).

[PROVED] **R4.** Write \(e=J^{-1}\), \(h_t=\lfloor t/22\rfloor\), \(\rho=N^{-15/44}\), and
\[
 \mathcal M_t=\{x:d(x,D_{h_t})\le\rho\}\ \cup\
                \{x:D_x(e)\le N^{-3/11}\},
\]
where \(D_x(e)\) is the infimum in C1. Then
\[
 \sup_{x\in\mathcal M_t}\#(D_t\cap B(x,e))\le N^{4/11+o(1)} .
\]
For the first set apply thm:clifford in the recentered form A2.1 with arithmetic endpoints \((\hat z,y)\), \(y\in D_{h_t}\), and invert the words. The upper bound is
\(N^{o(1)}(1+N2^{h_t}(e+2\rho)^2)\le N^{4/11+o(1)}\).
For the second set use \(NeN^{-3/11}=N^{4/11}\) in C1. The axis \(x_*\) of C1 belongs to the complement for large \(t\), since \(D_{x_*}(e)\gg e^{1/3}=N^{-4/33}\). For \(y\in D_{h_t}\), take \(a=(\sqrt2)^{h_t}y\in R^3\), so \(H(a)=2^{h_t}\) by both sphere equations and \(d(y,x_*)\ge d_{x_*}(a)\gg 2^{-3h_t/2}\gg\rho\).

For \(\mathcal X_t\subseteq S^2\) denote by \(\mathrm{SL}(\mathcal X_t)\) the inequality \(\sup_{x\in\mathcal X_t}(R_t(x)-q^2)\le N^{16/11+o(1)}\) as \(t\to\infty\). Then
\[
 \begin{aligned}
 \mathrm{SL}(S^2)&\Longrightarrow \mathrm{T1}(\beta=11/4,\delta=1/4),\\
 \mathrm{SL}(S^2\setminus\mathcal M_t)&\Longrightarrow
      \text{every two-round rate }0<\alpha<11/4 .
 \end{aligned}
\]
Indeed R1 and K2 give \(E_t(J;\hat z,x)\ll N^{16/11+o(1)}\) on the specified set. Taking \(D\asymp J\) dyadic with \(eD\le1/2\), A2.2 and M2a yield
\[
 \#(D_t\cap B(x,e))\ll N J^{-2}+J^{-1}\sqrt{E_t(J;\hat z,x)}
       \le N^{3/11}+N^{4/11+o(1)}
\]
there. For fixed \(0<\alpha<11/4\) and \(t\le\alpha L+O(1)\), the required angular radius \(O(2^{-L})\) is at most \(e\) for large \(t\). Each state has at most eight word representatives in the full ball. The truncated Gibbs sum of A2.3 is bounded by \(O(1)+\sum_{t\ge1}2^{-(1/\alpha-4/11)t+o(t)}<\infty\). Bounded \(t\) changes only the constant.

[PROVED] **R5.** With \(R_t\) or with its pure lattice sum \(R_t^*\), one has uniformly
\[
 -N^{-6/11+o(1)}\le\frac{R_t(x)}{(2N-1)^2}-1\le N^{-3/11+o(1)} .
\]
M4 and S2 also give
\[
 \sup_{x,|c|\le1}\#L_x(N^{-3},c)\le N^{o(1)},\qquad
 \sup_{x,|c|\le1}\#L_x(N^{-2},c)\le N^{1/6+o(1)}.
\]
The region deleted from the compact kernel has positive mass \(O(N^{16/11+o(1)})\) by R1, including the uniform folded strip of width \(N^{-21/11}\) and the additional regions V1–V3. For any \(\mathcal X_t\), the upper relative error \(N^{-6/11+o(1)}=J^{-3/2+o(1)}\) on \(\mathcal X_t\) is equivalent to \(\mathrm{SL}(\mathcal X_t)\), by \(q^2\asymp N^2\). In particular the subtraction in R2 is exactly \((2N-1)^2\), since K1 has constant marginal one.

[OPEN] **R6.**
\[
 \limsup_{t\to\infty}\frac{
 \log\!\left(1+\sup_{x\in S^2\setminus\mathcal M_t}
       (R_t^*(x)-(2N-1)^2)_+\right)}
 {\log N}\ \le\ \frac{16}{11},
 \qquad N=2^t,\quad J=N^{4/11},\quad w_0=N^{-21/11}.
\]
