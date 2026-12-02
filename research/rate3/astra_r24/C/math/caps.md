[PROVED] **C1.** With \(R,K,N,s\) as in M1, put
\[
 H(a)=|a|\,|a^\bullet|,\qquad
 d_x(a)=|a\times x|/|a|,\qquad
 D_x(e)=\inf_{0\ne a\in R^3} H(a)(e+d_x(a))\quad(0<e\le1).
\]
Then
\[
 \#(D_t\cap B(x,e))\le N^{o(1)}(1+NeD_x(e)),\qquad
 \sup_xD_x(e)\asymp e^{1/3}.
 \tag{C1}
\]
Indeed M4a applies with \(A\le H(a),\ B=H(a)d_x(a)\). M4 with \(Q=e^{-2/3}\) gives \(H(a)\le A+B\ll Q,\ B\ll Q^{-1/2}\), so \(D_x(e)\ll e^{1/3}\). In particular for any \(a\ne0\) with \(H(a)=N^{o(1)}\) and \(d_x(a)\le eN^{o(1)}\), the cap bound is \(N^{o(1)}(1+Ne^2)\). This includes the fixed nonorbit axis \((1,2,3)/\sqrt{14}\), since \(1/\sqrt{14}\notin K\).

Let \(b\) be the real root of \(X^3-X-1\), \(b',\bar b'\) the nonreal roots, and
\[
 u=(b^2-1,b,1),\qquad x_*=u/|u|.
\]
The rational root test and \([K:\mathbf Q]=2\) give \([K(b):K]=3\). For \(a=(a_0,a_1,a_2)\ne0\) in \(R^3\), \(P_a(b)=a_0+a_1 b+a_2 b^2\) is a nonzero algebraic integer. Since \((X^3-X-1)/(X-b)=X^2+bX+b^2-1\), the linear functional \(a\mapsto P_a(b')\) vanishes at \(u\). The three embeddings above the conjugate place of \(K\) each give \(|P_{a^\bullet}(z)|\ll |a^\bullet|\). Hence
\[
 1\le |N_{K(b)/\mathbf Q}P_a(b)|
 \ll |a|\,|a\times x_*|^2 |a^\bullet|^3
 =H(a)^3d_{x_*}(a)^2.
\]
It follows that \(D_{x_*}(e)\gg\inf_{H>0}(He+H^{-1/2})\gg e^{1/3}\). In particular at \(e=N^{-4/11}\) the optimized allowance \(1+NeD_{x_*}(e)\asymp N^{17/33}\) exceeds \(N^{4/11}\). \(\square\)

[PROVED] **C2.** With the normalized slab \(B_x(b_0,w)\) and lattice \(\Lambda\) of M1,
\[
 \#(B_{x_*}(b_0,w)\cap\Lambda)\asymp 1+N^3 b_0^2w
 \qquad(0<w\le b_0\le 2).
 \tag{C2}
\]
Indeed for \(0\ne a\in R^3\) the algebraic integer \((b^2-1)a_0+b a_1+a_2\) has nonzero norm, since \(1,b,b^2\) are \(K\)-linearly independent. Bounding its other two conjugates over the first place by \(C|a|\), and the three conjugates over the second by \(C|a^\bullet|\), gives
\[
 |x_*\cdot a|\gg |a|^{-2}|a^\bullet|^{-3}.
\]
For distinct lattice points in the slab take \(a=s(v-v')\), with \(|a|\le2s b_0,\ |a^\bullet|\le4s\). Their projections \(x_*\cdot v\) are separated by \(cN^{-3} b_0^{-2}\). The upper bound follows by interval packing. For any \(x\), a translate of \(B_x(b_0,w)/2\) contains at least \(\operatorname{vol}(B_x(b_0,w))/(2^6\operatorname{covol}\Lambda)\) lattice points by integration over a fundamental domain of \(\Lambda\). Subtraction of one of these lattice points embeds the set into \(B_x(b_0,w)\cap\Lambda\). The latter also contains zero. Its volume parameter is \(\operatorname{vol}(B_x(b_0,w))\asymp b_0^2w\), and \(\operatorname{covol}\Lambda=(2\sqrt2/N)^3\). \(\square\)

[PROVED] **C3.** Denote by \(\mathrm{T2}(\beta)\) the stated cap inequality at all \(e\ge N^{-1/\beta}\). For the actual \(\mathfrak p^t\) action one has \(\mathrm{T2}(4)\). Indeed M2a and the Ramanujan projection cap estimate in M3 imply, uniformly in \(x\),
\[
 \#(D_t\cap B(x,e))\ll Ne^2+(1+t)\sqrt N\ll(2+t)Ne^2
 \qquad(N^{-1/4}\le e\le1).
\]
Larger radii use \(|D_t|=6(2N-1)\). For fixed \(\alpha,\beta>2\) and \(e=N^{-1/\alpha}\), monotonicity and \(\mathrm{T2}(\beta)\) give the exponent
\[
 \#(D_t\cap B(x,e))\le N^{1-2/\max(\alpha,\beta)+o(1)} .
\]
The inequality \(1-2/\max(\alpha,\beta)<1/\alpha\) holds exactly for \(\alpha<\min(3,\beta/(\beta-2))\). In particular this direct Gibbs criterion permits some \(\alpha>5/2\) for \(5/2<\beta<10/3\).

For a finite-set comparison, let \(Y_N\) be the union of a maximal \(N^{-1/2}\)-separated subset of \(S^2\) and \(\lfloor\sqrt N\rfloor\) distinct new points of \(B(\hat z,N^{-2})\). Packing and covering by spherical caps give \(|Y_N|\asymp N\) and
\[
 \sup_x\#(Y_N\cap B(x,e))\ll 1+Ne^2+\sqrt N\ll Ne^2
 \quad(e\ge N^{-1/4}),\qquad
 \#(Y_N\cap B(\hat z,N^{-1/\alpha}))\ge\lfloor\sqrt N\rfloor
 \quad(\alpha>5/2).
\]
Thus the cap inequality with \(\beta=4\) alone does not imply the \(N^{1/\alpha+o(1)}\) occupancy inequality for \(\alpha>5/2\) for finite point sets. \(\square\)

[PROVED] **C4.** At a single cutoff \(J=N^{1/\beta}\), the T1 bound with \(0<\delta\le1/2,\ \beta>5/2\) gives
\[
 \sup_x\#(D_t\cap B(x,J^{-1}))\ll N^{\gamma+o(1)},\qquad
 \gamma=\max\left(1-\frac2\beta,\ \frac12-\frac{1/4+\delta/2}{\beta}\right)
\]
by A2.2 with dyadic \(D\asymp J,\ D\le J/2\). In particular the cap/Gibbs argument gives every \(0<\alpha<\min(\beta,1/\gamma)\), and \((\beta,\delta)=(11/4,1/4)\) gives \(\gamma=4/11\).

For comparison let \(\beta=4,\ \delta=1/4,\ J=N^{1/4},\ m=N^{13/32}\), and take the positive Clifford-invariant measure
\[
 \mu=(2N-1-m)\sigma+(m/6)\sum_{i=1}^3(\delta_{e_i}+\delta_{-e_i}).
\]
At every \(x\), each nonconstant zonal moment is at most \(m\) in absolute value. Thus
\[
 \sup_x\sum_{2\le j\le J,\ 2\mid j}(2j+1)\left|\int P_j(x\cdot p)\,d\mu(p)\right|^2
 \ll m^2J^2=NJ^{5/4},\qquad
 \mu(B(\hat z,N^{-1/\alpha}))\ge m/6\gg N^{2/5}
 \quad(\alpha>5/2).
\]
Hence a single-scale bound of the T1 shape at this latter \((\beta,\delta)\), as an inequality on positive measures, does not imply the \(N^{1/\alpha+o(1)}\) occupancy bound at any \(\alpha>5/2\). \(\square\)
