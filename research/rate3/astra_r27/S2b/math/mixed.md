[PROVED] **1.** Let \(F=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(\mathfrak P=(\sqrt2)\), \(D=(-1,-1)_F\), \(z=k=ij\), and
\[
 \mathcal O=R+R(1+i)/\sqrt2+R(1+j)/\sqrt2+R(1+i+j+k)/2.
\]
Write \(v_i=\sigma_i v\) for the two real embeddings, \(\bar v\) for quaternion conjugation, \(R_{v_i}u=v_i u v_i^{-1}\), \(y_i(v)=R_{v_i}k\).
Put
\[
 0<d\le1/10,\quad N=2^t=J^{5/2+d},\quad r=J^{-1},\quad L=J^{d/4},\quad
 n_t=\begin{cases}2^{t/2}&2\mid t,\\(2+\sqrt2)2^{(t-1)/2}&2\nmid t.\end{cases}
\]
Let \(\mathcal P=\{\mathfrak l\nmid2:\mathfrak l\text{ prime},\ L\le {\rm N}\mathfrak l\le2L\}\),
\(p=\#\mathcal P,\ b=\sum_{\mathfrak l\in\mathcal P}(1+{\rm N}\mathfrak l)\).
Use the multiset \(\mathcal I=\{R\}\sqcup\{\mathfrak l\mathfrak q:(\mathfrak l,\mathfrak q)\in\mathcal P^2\}\) indexed by ordered pairs. Give its first entry weight \(c_R=b\) and each other entry weight \(c_{\mathfrak m}=1\).
For every entry choose \(m\gg0\) with \(\mathfrak m=(m)\), \(m=1\) at \(R\), and put
\[
 \begin{split}
 n&=n_t m,\qquad M={\rm N}\mathfrak m,\qquad V={\rm N}n=NM,\\
 X(\mathfrak m)&=\{v\in\mathcal O:\operatorname{nrd}v=n,\
          v\notin\mathfrak l\mathcal O\ \ (\mathfrak l\mid\mathfrak m)\},\\
 \ell_x(y)&=\sigma(B(x,2r)\cap B(y,r))/m_r,\qquad m_h=h^2/4
 \quad(0\le h\le2).
 \end{split}
\]
Here \(\sigma\) is probability area and \(B\) is a closed chord ball. The geometric kernel, with optional subsets \(E_{\mathfrak m}\subseteq X(\mathfrak m)\), is
\[
 K_t(x;E)=\frac1{48b}\sum_{\mathfrak m\in\mathcal I}c_{\mathfrak m}
       \sum_{v\in E_{\mathfrak m}}\ell_x(y_1(v)),\qquad K_t(x)=K_t(x;X).
 \tag{1}
\]
In particular \(\mathbf1_{B(x,r)}\le\ell_x\le\mathbf1_{B(x,3r)}\).
With \(q_t=2N-1\),
\[
 \#X(\mathfrak m)=48q_t D_{\mathfrak m}\asymp NM,\qquad
 \sum_{\mathfrak m\in\mathcal I}c_{\mathfrak m}\#X(\mathfrak m)=48q_t b^2,
\]
where \(D_R=1,\ D_{\mathfrak l^2}=({\rm N}\mathfrak l)(1+{\rm N}\mathfrak l)\), and
\(D_{\mathfrak l\mathfrak q}=(1+{\rm N}\mathfrak l)(1+{\rm N}\mathfrak q)\) for \(\mathfrak l\ne\mathfrak q\).

*Proof.* Use the checked normalizations of 24B L3–L5 and 25D D0.3. Explicitly, \(S_t\) averages with weight \(1/24\) over the projective dyadic parity ball, of cardinality \(24(2N-1)\). Its signed lifts are the integral numerators of norm \(n_t\). In the split dyadic order the elementary divisor valuations \(a\le a'\) sum to \(t\), giving the tree distance \(a'-a=t-2a\). Conversely a primitive numerator of norm \(n_{t-2a}\) scales by \((\sqrt2)^a\) to norm \(n_t\). At odd \(\mathfrak m\), \(H_{\mathfrak m}\) sums with weight \(1/48\) over integral numerators of norm \(m\) primitive at the primes of \(\mathfrak m\). Their principal right ideals run through the primitive local right ideals of norm \(\mathfrak m\), with \(48\) norm-\(m\) generators per ideal. Write \(H_R=I\) on Clifford invariants.
For \(A=\sum_{\mathfrak l\in\mathcal P}H_{\mathfrak l}\),
\[
 A^2=bI+\sum_{(\mathfrak l,\mathfrak q)\in\mathcal P^2}H_{\mathfrak l\mathfrak q}.
\]
Indeed the returning paths at \(\mathfrak l=\mathfrak q\) contribute \(1+{\rm N}\mathfrak l\), each distance-two path has one midpoint, and distinct local factors multiply.

For \(v\in X(\mathfrak m)\) choose \(w\) generating the right ideal with completions \(v\mathcal O_{\mathfrak l}\) at \(\mathfrak l\mid\mathfrak m\) and \(\mathcal O_{\mathfrak l}\) elsewhere, of generator norm \(m\). Then \(g=w^{-1}v\in\mathcal O\), \(\operatorname{nrd}g=n_t\). Conversely \(wg\in X(\mathfrak m)\) for each such pair of factors since \(g\) is invertible locally at \(\mathfrak l\mid\mathfrak m\). In two factorizations \(wg=\widetilde w\widetilde g\),
\[
 w^{-1}\widetilde w=g\widetilde g^{-1}\in m^{-1}\mathcal O\cap n_t^{-1}\mathcal O=\mathcal O,\qquad
 \operatorname{nrd}(w^{-1}\widetilde w)=1 .
\]
The \(48\) norm-one units give all factorizations. Thus \(H_{\mathfrak m}S_t\) has weight \(1/48\) per numerator in \(X(\mathfrak m)\), including \(\mathfrak m=R\). The distance-one and distance-two sphere sizes at a prime of norm \(q\) are \(1+q\) and \(q(1+q)\), so \(H_{\mathfrak m}S_t\mathbf1=q_tD_{\mathfrak m}\mathbf1\) and \(A^2S_t\mathbf1=b^2q_t\mathbf1\), giving the cardinalities. The rotation sum absorbs both Clifford projections by left and right unit invariance. Taking the matrix element between the cap indicators at \((x,2r)\) and \((k,r)\) and dividing by \(b m_r\) proves (1). The inequalities for \(\ell_x\) follow by inclusion and disjointness. \(\square\)

[PROVED] **2.** For \(a\in R^3\setminus\{0\}\), \(x_i\in S^2\), set \(H(a)=|a_1||a_2|\), \(\delta_i=|a_i\times x_i|/|a_i|\), and
\[
 D_{x_1,x_2}(h,s)=\inf_{a\ne0}H(a)(h+\delta_1)(s+\delta_2).
\]
For every totally positive \(n\in R\), \(V={\rm N}n\), and \(0<h,s\le1\),
\[
 \begin{aligned}
 &\#\{v\in\mathcal O:\operatorname{nrd}v=n,\ y_1(v)\in B(x_1,h),\
                                           y_2(v)\in B(x_2,s)\}\\
 &\hspace{12mm}\ll_\varepsilon V^\varepsilon(1+V h s D_{x_1,x_2}(h,s))
 \ll_\varepsilon V^\varepsilon(1+V(hs)^{4/3}).
 \end{aligned}
 \tag{2}
\]

*Proof.* Write \(Y=4v k\bar v\in R^3\), \(|Y_i|=4n_i\). For each \(Y\) fix a lift \(v_0\). The injective map \(v\mapsto\bar v_0v\) has image in the integers of \(F(k)\), of relative norm \(n^2\), since \(R_{(v_0^{-1}v)_1}k=k\).
In any totally imaginary quadratic extension \(E/F\), a nonzero prescribed integral element norm \(T\) gives at most \(\prod_{\mathfrak q^j\parallel(T)}(j+1)\) possible ideals: at a split prime the two valuations sum to \(j\), elsewhere there is at most one choice. Generators of one ideal of the same norm differ by an integral unit all of whose conjugates have modulus one. Their number is absolutely bounded since their integral minimal polynomials have degree at most four and coefficients bounded by \(6\). For each \(\eta>0\) the ideal product is \(O_\eta(|{\rm N}T|^\eta)\): use \(j+1\le({\rm N}\mathfrak q)^{\eta j}\) for \({\rm N}\mathfrak q\ge2^{1/\eta}\), and absorb \(\sup_j(j+1)({\rm N}\mathfrak q)^{-\eta j}\) at the finitely many remaining primes. This bounds the lifts per \(Y\).

Uniformly for every real affine plane, its section in the \(Y\)'s contains \(O_\varepsilon(V^\varepsilon)\) distinct \(Y\)'s. For at least three points, their noncollinearity follows from the positive sphere equation. Their differences give a normal
\[
 a_0=(Y^{(2)}-Y^{(1)})\times(Y^{(3)}-Y^{(1)})\ne0,\qquad
 |(a_0)_i|\ll n_i^2 .
\]
All points of the plane satisfy \(a_0\cdot Y=\lambda_0\) over \(F\), since equality holds in embedding one. Choose \(u=a_0\times e_j\ne0\), and put \(A_0=a_0\cdot a_0,\ B_0=u\cdot u,\ U=u\cdot Y,\ W=(a_0\times u)\cdot Y\). Then
\[
 W^2+A_0 U^2=B_0(16A_0 n^2-\lambda_0^2)=T,\qquad |{\rm N}T|\ll V^{10}.
\]
The orthogonal components \((\lambda_0,U,W)\) determine \(Y\). If \(T=0\) then \(U=W=0\). Otherwise apply the preceding ideal count in \(F(\sqrt{-A_0})\) to \(W+U\sqrt{-A_0}\). This proves the plane estimate independently of the height of its initially chosen normal.

For \(\lambda=a\cdot Y\in R\), write \(h_1=h,\ h_2=s\). In each embedding \(\lambda_i\) lies in an interval of length \(\ll n_i |a_i| h_i(h_i+\delta_i)\), since \(x_i\cdot(y_i-x_i)=-|y_i-x_i|^2/2\). Distinct levels have nonzero difference of absolute norm at least one. Intervals of lengths \(u_1,u_2\) therefore contain at most \(1+u_1u_2\) levels in their product. Apply the plane and lift estimates, then take the infimum over \(a\).

Let \(T_0=C(hs)^{-1/3}\). In the two embeddings use the symmetric convex body
\[
 |a_i\cdot x_i|\le T_0,\qquad |a_i\times x_i|\le T_0 h_i,\qquad i=1,2 .
\]
Its half-body has volume \(\asymp T_0^6h^2s^2\), greater than \((2\sqrt2)^3=\operatorname{covol}(R^3)\) for large absolute \(C\). Integration modulo \(R^3\) gives two distinct points in the half-body with the same residue. Their difference gives \(a\ne0\) in the body. Thus
\[
 H(a)(h+\delta_1)(s+\delta_2)
 =\prod_{i=1}^2(h_i|a_i|+|a_i\times x_i|)\ll T_0^2hs\ll(hs)^{1/3}.\qquad\square
\]

[PROVED] **3.** Write \(\mathcal N_s(Y)\) for the minimum number of chord-\(s\) balls covering \(Y\subseteq S^2\). For \(E_{\mathfrak m}\subseteq X(\mathfrak m)\) and \(P_{\mathfrak m}(x)=\{y_2(v):v\in E_{\mathfrak m},\ y_1(v)\in B(x,3r)\}\), one has
\[
 K_t(x;E)\ll_\varepsilon \frac{J^\varepsilon}{b}
 \sum_{\mathfrak m\in\mathcal I}c_{\mathfrak m}
 \inf_{0<s\le1}\mathcal N_s(P_{\mathfrak m}(x))\bigl(1+NM(rs)^{4/3}\bigr).
 \tag{3}
\]
For a rectifiable arc \(C_{\mathfrak m}\subset S^2\) of length at most \(\mathcal L\), possibly chosen separately for every \(x,t,\mathfrak m\), restrict \(E_{\mathfrak m}\) by \({\rm dist}(y_2(v),C_{\mathfrak m})\le s\). With
\(\gamma=7/8+9d/8,\ s_0=J^{-\gamma},\ s_1=J^{-1/2-9d/2}\),
\[
 \begin{aligned}
 s=s_0:\quad &K_t(x;E)\le (1+\mathcal L)J^{\gamma+o(1)},\\
 s=s_1,\ \mathcal L\le1:\quad &K_t(x;E)\le J^{1+o(1)} .
 \end{aligned}
 \tag{4}
\]
In particular \(\gamma\le79/80<1\).

*Proof.* Cover each \(P_{\mathfrak m}(x)\) and apply (2) with \(h=3r\) to (1). An arc of length \(\mathcal L\) admits at most \(1+\lceil\mathcal L/s\rceil\) subarcs of diameter at most \(s\), by arclength parametrization. Its \(s\)-neighborhood is covered by that many balls of radius \(2s\). Also \(V\le4NL^2,\ \sum c_{\mathfrak m}/b=1+p^2/b=O(1)\), since \(b\ge pL\) and at most two prime ideals lie over each rational prime of size at most \(2L\). Thus for \(2s\le1\) the bound is
\[
 J^{o(1)}(1+\mathcal L/s)\bigl(1+J^{7/6+3d/2}s^{4/3}\bigr).
\]
At \(s_0\) the second factor is \(2\). At \(s_1\) use \(1/2+9d/2\le19/20\) and \(7/6+3d/2-(1/2+9d/2)/3=1\). \(\square\)
