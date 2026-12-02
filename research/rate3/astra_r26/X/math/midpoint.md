[PROVED] **M1.** \(K=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(\mathfrak p=(\sqrt2)\), \(D=(-1,-1)_K\), \(\mathcal O\subset\tfrac12R^4\) the Clifford order, \(z=\mathbf k\), \(v\) the Clifford vertex of the trivalent tree, \(\Gamma=\langle C,T\rangle\), \(\ell(g)=d(v,gv)\),
\[
 G_b=\{g\in\Gamma:\ell(g)\le b,\ \ell(g)\equiv b\bmod2\},\qquad
 H_b(a)=\sup_{x,y\in S^2}\#\{g\in G_b:|gy-x|\le a\}.
\]
For \(b\ge0,\ 0<a\le2\),
\[
 H_b(a)\ll (1+b)(1+2^b a^{2/3}).
 \tag{M1}
\]

*Proof.* For \(g\in G_u\), take its fixed-norm numerator \(w_g\in\mathcal O\), up to sign, with norm from 25D D0.3,
\[
 n_u=\operatorname{nrd}(w_g)=
 \begin{cases}2^{u/2}&2\mid u,\\
 (2+\sqrt2)2^{(u-1)/2}&2\nmid u,\end{cases}
 \quad (n_u)=\mathfrak p^u,\quad
 |w_g|,|w_g^\bullet|\asymp 2^{u/4}.
\]
Choose \(\alpha,\beta\in S^3\) with \(\alpha z\bar\alpha=x,\ \beta z\bar\beta=y\). For
\(\Pi=\alpha\operatorname{span}_{\mathbb R}(1,\mathbf k)\bar\beta\) and \(s=w_g/|w_g|\),
\[
 2|P_{\Pi^\perp}s|
 =|\bar\alpha s\beta\,\mathbf k\,\bar\beta\bar s\alpha-\mathbf k|
 =|gy-x|.
\]
For three such numerators with \(|g_i y-x|\le a\), each coordinate \(m\) of \(w_1\wedge w_2\wedge w_3\) satisfies
\[
 8m\in R,\qquad |m|\ll 2^{3u/4}a,\qquad
 |m^\bullet|\ll 2^{3u/4},\qquad
 m\ne0\ \Longrightarrow\ 1\le64|mm^\bullet|\ll 2^{3u/2}a .
\]
Indeed \(\bigwedge^3\Pi=0\). Hence, for an absolute \(c>0\),
\(2^{3u/2}a\le c\) implies \(\dim_K V\le2\), \(V=\operatorname{span}_K\{w_g:|gy-x|\le a\}\).
For \(0\ne w_0\) among these numerators, \(\bar w_0V\) contains \(1\). In dimension two it equals \(E=K(\xi)\) for any \(\xi\in\bar w_0V\setminus K\), since
\(\xi^2-\operatorname{trd}(\xi)\xi+\operatorname{nrd}(\xi)=0\).
In dimension one take \(E=K(\mathbf k)\). In both cases \(E/K\) is totally imaginary quadratic and
\[
 \bar w_0 w_g\in\mathcal O_E,\qquad
 N_{E/K}(\bar w_0w_g)=n_u^2,\qquad
 \#\{\mathfrak a\subseteq\mathcal O_E:N_{E/K}\mathfrak a=\mathfrak p^{2u}\}\le2u+1.
\]
At a split prime the two exponents sum to \(2u\). At an inert or ramified prime there is at most one choice. Generators of a fixed ideal with fixed element norm differ by a unit all of whose conjugates have modulus one. All powers of the unit have bounded integral minimal-polynomial coefficients, hence it is a root of unity. The roots of unity of \(E\) form a cyclic group of order \(m_E\) with \(\varphi(m_E)\le4\), so \(m_E\le12\). Injectivity of \(w\mapsto\bar w_0w\) gives \(H_u(a)\le12(2u+1)\) when \(2^{3u/2}a\le c\).

For \(0\le u\le b\), \(G_b=G_{b-u}G_u\). For \(g\in G_b\), extend a geodesic from \(v\) to \(gv\) to a walk of length \(b\) by backtracking, and take an orbit representative at step \(b-u\). The reverse inclusion follows from the triangle inequality and parity. Thus
\[
 H_b(a)\le |G_{b-u}|H_u(a),\qquad
 |G_d|\le24\left(1+3\sum_{i=0}^{d-1}2^i\right).
\]
For \(a\le c\) take \(u=\min(b,\lfloor\tfrac23\log_2(c/a)\rfloor)\). For \(a>c\) use \(H_b(a)\le |G_b|\). \(\square\)

[PROVED] **M2.** \(N=2^t,\ r=N^{-2/5}\). For \(k\in\Gamma\) with \(\ell(k)=2j\le2t\) set
\[
 S=2^j,\qquad kz=(X,Y,Z)/S,\qquad
 D(k)=\big|N_{K/\mathbb Q}(S-Z)\big|.
\]
For \(a_0>0\) fixed, \(1\le D_0\le 4N^2\), uniformly in \(x\),
\[
 \#\{(g,h)\in G_t^2: |gz-x|,|hz-x|\le a_0r,\ 0<D(g^{-1}h)\le D_0\}
 \ \ll_{a_0}\ N^{o(1)}(D_0+N^{1/3}\sqrt{D_0}).
 \tag{M2}
\]

*Proof.* \(X,Y,Z\in R,\ X^2+Y^2+Z^2=S^2\) by 22 D1.1a. Put \(k=g^{-1}h,\ \xi=S-Z\). Then
\[
 |z-kz|\le2a_0r,\qquad
 \xi=\tfrac S2|z-kz|^2\ll_{a_0} Sr^2,\qquad
 0\le \xi^\bullet=\tfrac S2|z-(kz)^\bullet|^2\le2S.
\]
For \(\xi\ne0\) one has \(\xi\ge(2S)^{-1}\). Distinct \(\xi\), including \(0\), in the rectangle above are separated by at least \((2S)^{-1}\) in the first embedding. Hence there are \(O_{a_0}(S^2r^2)\) nonzero choices. In \(L\le\xi<2L\) subject to \(D(k)\le D_0\), one has \(\xi^\bullet\le D_0/L\), so the separation is at least \(L/D_0\). The \(O(1+t)\) dyadic intervals give \(O((1+t)D_0)\) choices.

For each \(Z\), \(X+iY\in R[i]\) has relative norm \(B=S^2-Z^2\). For \(B\ne0\) its principal ideal in \(\mathcal O_{K(i)}\) divides \((B)\), with at most \(\tau(|N_{K/\mathbb Q}B|)^8=N^{o(1)}\) choices. Indeed \(|N_{K/\mathbb Q}B|\le S^4\). Over each rational prime of exponent \(e\) in \(|N_{K/\mathbb Q}B|\), at most four primes occur in \((B)\), each with exponent at most \(2e\), and \((2e+1)^4\le(e+1)^8\). For every \(\delta>0\), \(e+1\le p^{\delta e}\) for \(p\ge2^{1/\delta}\), and \(\sup_{e\ge0}(e+1)p^{-\delta e}<\infty\) at each smaller prime. Each ideal gives at most twelve generators of the prescribed relative norm as in M1. For \(B=0\), \(X=Y=0\). Each \(kz\) has at most eight lifts of the specified length by \(\operatorname{Stab}_\Gamma(z)=\langle T\rangle\) (22 D1.1a). At fixed \(j\) the number of \(k\) is therefore
\[
 \ll_{a_0}N^{o(1)}\min(S^2r^2,D_0).
\]

Let \(a_k v\) be the midpoint of \([v,kv]\). By the tree distance identity
\[
 \max(d(w,v),d(w,kv))=j+d(w,a_kv),
 \qquad
 \{g\in G_t:gk\in G_t\}=\{w^{-1}a_k^{-1}:w\in G_{t-j}\}.
\]
For fixed \(k\), the additional condition \(|gz-x|\le a_0r\) leaves at most
\[
 H_{t-j}(a_0r)\ll_{a_0}(1+t)(1+N^{11/15}/S)
\]
choices, by \(G_{t-j}^{-1}=G_{t-j}\) and M1. Finally
\[
 \min(S^2r^2,D_0)/S\le r\sqrt{D_0},\qquad
 N^{11/15}r=N^{1/3}.
\]
Summing over \(0\le j\le t\) gives (M2). \(\square\)

[PROVED] **M3.** If \(0<\theta<1/30,\ D(k)>N^{4/5-2\theta},\ |z-kz|\le4r,\ \ell(k)=2j\le2t\), then
\[
 t-j\le(1/5+\theta)t+O(1),\qquad
 \sup_x\#\{g\in G_t:gk\in G_t,\ |gz-x|\le a_0r\}\ll_{a_0}1+t .
 \tag{M3}
\]
Indeed \(D(k)\le S^2 |z-kz|^2\le16 S^2 r^2\) gives \(S>\tfrac14N^{4/5-\theta}\). Thus \(N^{11/15}/S\ll N^{-1/15+\theta}\), and the midpoint bound in M2 applies. \(\square\)
