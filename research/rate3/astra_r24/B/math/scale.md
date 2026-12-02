[PROVED] Let \(C_t(r)=\sup_{x\in S^2}\#(D_t\cap B_r(x))\), \(B_r(x)=\{p:|x-p|\le r\}\), \(N=2^t\). Uniformly for \(0<r\le2\),
\[
 C_t(r)\ll N r^2+(1+t)\sqrt N .
\]
For small \(r\) choose a dyadic \(D\asymp r^{-1}\) with \(2D\arcsin(r/2)\le1/2\). Apply D1.1a and A2.2 with \(J=D\), followed by \(E_t(D;z,x)\ll(1+t)^2ND^2\). For \(r\gg1\) use \(\#D_t=6(2N-1)\). Hence the literal cap inequality (T2) holds for \(\beta=4\), since for \(r\ge N^{-1/4}\),
\[
 C_t(r)\ll (1+t)(1+Nr^2).
\]

[PROVED] For fixed \(\beta>2\), a single bound \(C_t(N^{-1/\beta})\le N^{e+o(1)}\), \(e>0\), gives all two-round rates
\[
 \alpha<\min\{\beta,1/e\}.
\]
Indeed choose \(\alpha<\alpha'<\min\{\beta,1/e\}\). For \(t\le\alpha' L\) and sufficiently large \(L\), the angular accuracy cap of chord radius \(c2^{-L}\) lies inside radius \(N^{-1/\beta}\) since \(\alpha'/\beta<1\). Each state accounts for at most eight words. The small-depth Gibbs sum at exponent \(1/\alpha\) is bounded by a convergent geometric series since \(e<1/\alpha\). The tail is \(\ll\sum_{t>\alpha'L}2^{L-t/\alpha}=O_\alpha(1)\) by the grid-cell bound. Substituting T2 gives \(e=1-2/\beta\). Substituting T1 at the indicated cutoff only, A2.2 with \(D\asymp J=N^{1/\beta}\) gives
\[
 e=\max\{1-2/\beta,\ 1/2-(1/4+\delta/2)/\beta\}.
\]
Thus the cap-to-rate calculation from T2 at \(\beta=4\) gives \(\min(4,4/(4-2))=2\). For T1 the calculation gives a strict improvement on \(5/2\) when
\[
 5/2<\beta<\min\{10/3,\ 5/2+5\delta\}\qquad(0<\delta\le1/2).
\]

[PROVED] At \(t\in8\mathbb N\) put \(\omega_z=24^{-1}\sum_{c\in C}\delta_{cz}\),
\[
 \widetilde\mu_t=(q_t-\sqrt N)\sigma+\sqrt N\,\omega_z,\qquad q_t=2N-1.
\]
This positive measure realizes the fixed-source scalar control on every positive degree: \(Q_t(2)=\sqrt N\) and \(\Pi_j\widetilde\mu_t=\sqrt N\,\Pi_j\omega_z\). It satisfies
\[
 \sup_x\widetilde\mu_t(B_r(x))\le q_t r^2/4+\sqrt N
 \ll Nr^2\quad(r\ge N^{-1/4}),\qquad
 \widetilde\mu_t(B_r(z))\ge\sqrt N/6\quad(r>0).
\]
The coarse volume estimate alone therefore permits a mass \(\gg N^{1/2}\) at radius \(N^{-2/5}\).
