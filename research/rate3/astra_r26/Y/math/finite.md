[PROVED] For \(0\le t\le30,\ 0<d\le1/10,\ \beta=5/2+d,\ L=2^{td/(4\beta)}\),
\[
 2L\le 2^{1+30/104}<3,\qquad \mathcal P=\varnothing,\qquad b=0,\qquad A=0,
 \qquad \|A^\circ B_{x,2r}\|_2=\|A^\circ B_{z,r}\|_2=0 .
\]
Every odd prime ideal has integer norm at least three. Hence the normalized P4 coefficient has denominator zero at **every** requested depth. In the homogeneous inequality
\[
 \langle A^\circ B_{x,2r},U_t(H_{\mathfrak P}/\sqrt8)A^\circ B_{z,r}\rangle
 \le J^{1-\beta/2}\,\|A^\circ B_{x,2r}\|_2\,\|A^\circ B_{z,r}\|_2
\]
both sides equal zero. A positive numerical margin for the literal normalized coefficient on this depth interval is undefined.

[PROVED] For \(v\in\{1,2\}\), put \(J_*=2^{5t/13},\ R=v/J_*\). By signed-permutation invariance it suffices to bound cap counts at \(0\le x_1\le x_2\le x_3\). The orbit representatives and the two children at each height \(h\ge3\) are those of 24A `numerics.md`. For \(|p-x|\le R\),
\[
 p_3\ge3^{-1/2}-R,\quad p_1,p_2\ge-R,\quad
 p_1\le3^{-1/2}+R,\quad p_2\le2^{-1/2}+R,\quad
 p_1\le p_2+2R,\quad p_2\le p_3+2R .
\]
For a chart of order \(P\), \(f(u,w)=(u,w,1)/\sqrt{1+u^2+w^2}\), \(0\le u\le w\le1\), satisfies \(\|Df\|\le1\). Rounding \((u,w)\) to the nearest \(P^{-1}\)-grid point preserves order, so the maximum at chart nodes with radius \(R+1/(\sqrt2 P)\) bounds the continuum maximum at radius \(R\). Alternatively, for \(PR<v\), every cap about \(x\) projects onto the union of at most \((2v+1)^2\) bins with indices \((\lfloor P x_1\rfloor+i,\lfloor P x_2\rfloor+j)\), \(-v\le i,j\le v\). These give upper bounds \(U_{t,v}\) by moving a \((2v+1)\times(2v+1)\) window over the projected histogram. For \(J=2^{t/(5/2+d)}\) one has \(J\ge J_*\) and
\[
 \sup_x\#(D_t\cap B_{v/J}(x))/J\ \le\ U_{t,v}/J_* .
\]

[NUMERICAL] For \(0\le t\le30\) and \(v=1,2\), in binary64 with integer histogram counts, the chart cutoffs are \(t\le11,20\), respectively, with \(P=\lceil12J_*/v\rceil\). The projection uses \(P=\lfloor0.999 J_*\rfloor\). The coordinate filter radius is \((1+10^{-10})R\); the chart distance test includes another \(10^{-12}\). With \(U_{t,v}=\texttt{upper}\) in \(\texttt{cap_mesh.csv}\),
\[
\begin{array}{c|r|r|r|r|r}
v&\arg\max_t U_{t,v}/(6J_*)&\max_t U_{t,v}/(6J_*)&
\max_{11\le t\le30}U_{t,v}/(6J_*)&U_{30,v}&U_{30,v}/(6J_*)\\\hline
1&12&0.713951709685&0.713951709685&1914&0.107242679427\\
2&2&1.85797906167&0.897539292175&5184&0.290462931111
\end{array}
\]
Thus at all \(0<d\le1/10\) the finite upper ratios for the cap in (6) of `endpoint.md` and the restricted count in (7) satisfy
\[
 \max_{0\le t\le30} C_t(1/J)/(6J)<0.714,\qquad
 \max_{11\le t\le30}\max_{p\in\mathcal D_t}Y_t(p)/(6J)<0.898,\qquad
 \max_{0\le t\le30}\max_{p\in\mathcal D_t}Y_t(p)/(12J)<0.930 .
\]
