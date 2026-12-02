[PROVED] **S1.** With \(K,R,s,N,D_t\) as in M1–M2 and \(L_x(w,c)\) as in M4, define, for \(d\ge1\),
\[
 n=(d+1)^2,\qquad
 D=\frac{d(d+1)(4d+5)}6,\qquad B=\frac{d(d+1)(2d+1)}6,\qquad
 \tau_d=D/B=2+\frac3{2d+1}.
\]
There exists \(c_d>0\) such that for all \(x\in S^2,\ |c|\le1,\ 0<w\le c_dN^{-\tau_d}\), there exists \(f\in R[X,Y,Z]\) satisfying
\[
 \deg f\le d,\quad f\notin(X^2+Y^2+Z^2-1),\quad
 L_x(w,c)\subset\{f=0\},\quad
 \max_{\sigma:K\hookrightarrow\mathbf R}\|f^\sigma\|_{\rm coeff,\infty}
 \le n!\,s^{D+d}.
 \tag{S1}
\]
Use the degree-\(\le d\) sphere basis \(\mathcal B=\{X^iY^jZ^k:i+j+k\le d,\ 0\le k\le1\}\), by division by the monic equation in \(Z\). Its \(2m+1\) columns of degree \(m\) give \(\sum_{b\in\mathcal B}\deg b=D\). For \(p_1,\ldots,p_n\in L_x(w,c)\) put \(\Delta=\det(b(p_i))_{i,b}\). Then \(s^D\Delta\in R\), and \(|\Delta^\bullet|\le n!\) since \(|p_i^\bullet|=1\). Hence
\[
 \Delta\ne0\quad\Longrightarrow\quad |\Delta|\ge(n! N^D)^{-1}.
\]
In an orthonormal frame with third axis \(x\), write \(u=x\cdot p\) and \(\xi\) for the first coordinate plus \(i\) times the second. A real basis of the same space consists, for \(0\le k\le d\), of
\[
 (u-c)^k,\qquad
 (u-c)^k\operatorname{Re}\xi^\ell,\quad (u-c)^k\operatorname{Im}\xi^\ell
 \quad(1\le\ell\le d-k).
\]
Indeed \(\xi\bar\xi=1-u^2\) reduces all mixed powers to these spans and the cardinality is \(n\). The change-of-basis matrix and its inverse are bounded in terms of \(d\) by continuity on \(\mathrm{SO}(3)\times[-1,1]\). The entries at order \(k\) are \(O_d(w^k)\); hence
\[
 |\Delta|\ll_d w^{\sum_{k=0}^d k(2(d-k)+1)}=w^B\,O_d(1).
\]
Thus every such determinant vanishes for \(w\le c_dN^{-\tau_d}\) with sufficiently small \(c_d\). In the integral evaluation matrix \(\big(s^{\deg b}b(p)\big)_{p,b}\), let \(r<n\) be its rank. Take \(r\) independent rows, \(r\) pivot columns and one further column. Their signed maximal minors give a nonzero kernel vector, extended by zeros to the other columns. In both embeddings each minor has absolute value at most \(r!s^D\). Multiplying its \(b\)-coordinate by \(s^{\deg b}\) gives the coefficients of \(f\) in \(\mathcal B\). For an empty strip take \(f=1\). \(\square\)

[PROVED] **S2.** Uniformly in \(x\in S^2,\ |c|\le1,\ 0<w\le1\),
\[
 \#L_x(w,c)\le
 N^{o(1)}(1+N^2w)
 \left[1+\big(N^3\min(w,N^{-2})\big)^{1/6}\right].
 \tag{S2}
\]
In particular \(\sup_{x,c}\#L_x(N^{-2},c)\le N^{1/6+o(1)}\).

First suppose that \(w\le c_dN^{-\tau_d}\). Use \(f\) of S1 and the linear coordinates \(U,V,u\) of its orthonormal frame in the first embedding. The set
\[
 \mathcal Y=\left\{\left(U,V,\frac{u-c}{w}\right):
 |p|=1,\ f(p)=0,\ |u-c|\le w\right\}\subset[-1,1]^3
\]
has real dimension at most one. Indeed \(X^2+Y^2+Z^2-1\) is absolutely irreducible, and its intersection with \(f=0\) is proper by S1. After the invertible affine substitution its equations and inequalities have number and degrees bounded in terms of \(d\) alone. By the one-dimensional Yomdin–Gromov algebraic parametrization lemma, a semialgebraic subset of this cube of dimension at most one and bounded number and degrees of defining polynomials admits a covering by boundedly many points and images of \(C^3\) interval maps \(\phi:(0,1)\to[-1,1]^3\), with the number and the \(C^3\) norms bounded solely in terms of those complexity bounds.

For four points on one such chart with parameters in an interval of length \(\ell\), denote by \(\Delta_1\) the determinant of their four rows \((1,p_i)\) in the original coordinates. Rotation, translation, and normal scaling give
\[
 |\Delta_1|=w\left|\det (1,\phi(t_i))_{i=1}^4\right|\ll_d w\ell^6.
\]
For distinct parameters replace value rows by Newton divided-difference rows of orders \(0,1,2,3\); the removed factor is \(\prod_{i<j}|t_i-t_j|\le\ell^6\), and each new entry is bounded by the derivative bound divided by the corresponding factorial. Coincident parameters give zero. On \(D_t\), \(s^3\Delta_1\in R,\ |\Delta_1^\bullet|\le4!\), so a nonzero \(\Delta_1\) has \(|\Delta_1|\ge(4!N^3)^{-1}\). Take
\[
 \ell=c'_d\min\{1,(N^3w)^{-1/6}\}
\]
with sufficiently small \(c'_d>0\). All states in the image of any one subinterval of length at most \(\ell\) are coplanar, by vanishing of every four-row determinant. M2 bounds their number by \(N^{o(1)}\). Thus for \(w\le c_dN^{-\tau_d}\) the count is at most \(O_d(1)N^{o(1)}[1+(N^3w)^{1/6}]\).

For fixed \(\epsilon>0\) choose \(d\) with \(\tau_d<2+\epsilon\). Put \(w'=N^{-\epsilon}\min(w,N^{-2})\). For all sufficiently large \(N\), \(w'\le c_dN^{-\tau_d}\). Cover \([c-w,c+w]\cap[-1,1]\) by \(O(N^\epsilon(1+N^2w))\) subintervals of radius \(w'\) and centres in \([-1,1]\). Apply the preceding bound to each and let \(\epsilon\downarrow0\) in the exponent. \(\square\)
