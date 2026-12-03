[PROVED] Let \(e=N^{-3/8}\). For \(x\in S^2\), put
\[
 D_x=\inf_{0\ne a\in O^3}|a^+||a^-|
       \left(e+\frac{|a^+\times x|}{|a^+|}\right).
\]
In the radius-\(Ce\) tube about \(C_{v,x}=\{u\in S^3:uv\bar u=x\}\), the distinct doubled integral shell numerators satisfy
\[
 |P|\le N^{o(1)}(1+N D_xD_v),\qquad D_{\mathbf k}=e .                  \tag{1}
\]
Consequently richness \(N^{3/8-\delta}\), \(0\le\delta<7/160\), implies \(D_xD_v\ge N^{-5/8-\delta-o(1)}\); for \(v=\mathbf k\) it implies \(D_x\ge N^{-1/4-\delta-o(1)}\).

*Proof.* Choose imaginary integral quaternions \(a,b\) within factors two of the respective infima for \(x,v\). A coordinate unit shows that both infima are \(O(1)\); hence the height products are \(O(e^{-1})\). Balance both pairs of lengths by powers of \(1+\sqrt2\). Write \(A=a^+/|a^+|,\ B=b^+/|b^+|,\ \xi=|A\times x|,\ \zeta=|B\times v|\). If \(w\in C_{v,x}\), then \(y=wB\bar w\) satisfies \(x\cdot y=v\cdot B\), so
\[
 |A\cdot y-(A\cdot x)(v\cdot B)|\le\xi\zeta,\qquad |A\times y|\le\xi+\zeta .
\]
For \(u\) at distance \(O(e)\) from \(w\), \(y'=uB\bar u\) satisfies \(|y'-y|\ll e,\ |y\cdot(y'-y)|=|y'-y|^2/2\). Thus \(A\cdot y'\) ranges over an interval of length \(O((e+\xi)(e+\zeta))\). With \(m=4n_j,\ z\bar z=m\), the scalar \(l=a\cdot(zb\bar z)\in O\) has plus interval length \(O(m^+|a^+||b^+|(e+\xi)(e+\zeta))\) and conjugate diameter at most \(2m^-|a^-||b^-|\). Integral norm spacing gives \(O(1+ND_xD_v)\) levels.

Put \(S(z)=-azb,\ d=\sqrt{(a\cdot a)(b\cdot b)},\ E=K(d)\), a totally real field of degree at most four. The left and right imaginary multiplications are commuting skew-symmetric maps. Hence \(S\) is symmetric, \(S^2=d^2I\), \(z\cdot Sz=l\). Its trace is zero: on the quaternion basis the mixed distinct imaginary basis multiplications have zero diagonal, and equal units give two signs of each kind. Thus \(dI\pm S\) have rank two. Integral vectors \(u_\pm=(dI\pm S)z\) in these two planes satisfy
\[
 u_\pm\cdot u_\pm=2d(dm\pm l),\qquad u_++u_-=2dz .
\]
For either plane, choose independent columns \(g,h\) of \(dI\pm S\) and a nonzero two-row minor \(\Delta\). Then \(\Delta u=gX+hY\) for integral \(X,Y\in\mathcal O_E\) by Cramer's rule on the selected rows. Set \(G=g\cdot g,\ J=g\cdot h,\ D=G(h\cdot h)-J^2\), totally positive by the nonzero minor. In \(E(\sqrt{-D})\) one has
\[
 \alpha=GX+JY+Y\sqrt{-D},\qquad
 \alpha\bar\alpha=G\Delta^2(u\cdot u)=T .
\]
Zero \(T\) costs one point. Otherwise \(|{\rm N}_{E/\mathbb Q}T|\le N^{O(1)}\), uniformly by unit balance and the fixed degrees. The E5 ideal-divisor argument applies: \((\alpha)\) divides \((T)\), whose absolute ideal norm is \(|{\rm N}_{E/\mathbb Q}T|^2\); there are at most eight prime ideals over each rational prime, so the number of choices is \(N^{o(1)}\) by the ordinary divisor bound. The ratio of generators with fixed relative norm has modulus one under every embedding. Its monic integer minimal polynomial has degree \(\le8\) and all coefficients bounded by \(2^8\), so the number of such unit ratios is bounded absolutely. Each \(\alpha\) determines \(X,Y,u\). Apply this twice at each \(l\). Finally \(|a^+||a^-|\ge1\) by any nonzero coordinate norm, and \(a=\mathbf k\) attains \(D_{\mathbf k}=e\). \(\square\)
