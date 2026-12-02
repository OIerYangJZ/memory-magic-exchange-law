[PROVED] Let \(D_t=\mathcal G_t\cdot k\) be the Clifford parity-ball states of D0.3, \(N=2^t\), and \(C_t(r)=\sup_{x\in S^2}\#(D_t\cap\{y:|x-y|\le r\})\). Put
\[
 \kappa=\frac{3(2+\sqrt{53})}{32},\qquad
 \tau_4=\frac{26-3\sqrt{53}}{2560},\qquad
 \tau_{\rm surf}=\frac{26-3\sqrt{53}}{640}.
\]
The degree-four surface determinant gives \(C_t(N^{-2/5})\le N^{2/5-\tau_4+o(1)}\). The bounded-degree surface determinants give
\[
 \boxed{C_t(N^{-2/5})\le N^{2/5-\tau_{\rm surf}+o(1)}}.
\]
In particular the respective bounds without an \(o(1)\) in the exponent hold for \(t\) sufficiently large with \(\tau=1/616\) and \(\tau=1/154\).

*Proof.* Use \(R\asymp N^{1/4},\ a=8/5\). For fixed \(D\ge2\) and \(0<\xi<(D-1)/(5(D+2))\), partition the phase circle into \(O(R^{a-\xi})\) intervals of length \(\asymp R^{-a+\xi}\). The signed lifts of the cap have one common numerator norm \(n_t\): numerators at depth \(j\le t\) of parity \(t\) are multiplied by \((\sqrt2)^{(t-j)/2}\). The four projective lifts per state and the two signs in D0.4 give eight distinct signed lifts per state. In every interval \(J\), \(\texttt{long.md}\) supplies \(Q=P_D=0\), \(P_D\notin(Q)\); for \(D=2\) the proper quadratic divisor of the projective quadric has degree four counting multiplicities.

When the packet spans affine dimension at most three, take its containing hyperplane. Otherwise use the integral coordinates of \(\texttt{coordinates.md}\). In the quadratic case apply \(\texttt{surface.md}\), and for general \(D\) apply \(\texttt{divisors.md}\), using the weighted determinant of \(\texttt{projection.md}\) on their smooth surface pieces. More explicitly, linear factors give \(O_D(1)\) hyperplanes. On a nonlinear component, a proper bounded-degree cut, including a Jacobian cut, has \(O_{D,\epsilon}(R^{o(1)}(1+T_1)^{1/2+\epsilon})\) points by \(\texttt{curves.md}\) and E5; this exponent is at most \(3\xi/4+O(\epsilon)+o(1)\). A component whose reduced equation is affine in the three coordinates over \(K(x_4)\) gives \(R^{t_4+o(1)}\) points and \(O_D(1)\) exceptional hyperplanes. In the other case the free binary quotient over \(K(x_4)[m]\) has rank at least four. Its points off the Jacobian cut have exponent at most \(\kappa\xi+o(1)\) by the two-parameter determinant. All the affine hyperplanes pull back to real affine hyperplanes of the original numerators. Since \(t_4\le3\xi/4+o(1)\) and \(3/4<\kappa\), the points outside the chosen hyperplanes contribute in total at most
\[
 R^{a-\xi+\kappa\xi+o(1)}.
\]
The chosen hyperplanes over all intervals contribute at most \(R^{a-\xi/4+o(1)}\) by \(\texttt{sections.md}\), using primitive global normals, the projected order lattices and the verified fine-cell fourth moment. Hence
\[
 \limsup_{t\to\infty}\log_N C_t(N^{-2/5})
 \le \frac25-\frac{1-\kappa}{4}\xi .
\]
For \(D=2\) take \(\xi\uparrow1/20\). For general \(D\) take \(\xi\uparrow(D-1)/(5(D+2))\) and then \(D\to\infty\). No uniformity of the constants in \(D\) is required by these successive limits. The strict inequalities \(\tau_4>1/616\) and \(\tau_{\rm surf}>1/154\) both reduce to \(1682^2-53\cdot231^2=991>0\). \(\square\)

[PROVED] With the same \(D,\xi\), the slicing estimate in a packet, outside \(O_D(1)\) affine hyperplanes, has exponent at most \(15\xi/16+o(1)\) in \(R\). The corresponding uniform surface exponent \(\kappa\xi\) satisfies \(\kappa<15/16\). Applying both estimates as functions of the same four widths gives exponent \(195\xi/226+o(1)\) and consequently
\[
 C_t(N^{-2/5})\le N^{2/5-31/4520+o(1)} .
\]

*Proof.* In the full-rank coordinates divide \(P_D\) by \(F\) in \(x_1\), whose quadratic coefficient is a nonzero constant, leaving \(B\ne0\) of \(x_1\)-degree at most one. For \(c=x_4\) there are at most \(D\) values for which \(B_c\) vanishes identically, by a nonzero coefficient polynomial in \(c\). On any other slice with at least two points, \(F_c=0\) is a nonsingular projective quadric surface after homogenization: its affine equation is a positive definite ternary form at a positive level after translation. Consequently \(B_c\) cuts it properly, since its \(x_1\)-degree is less than two. The projective curve components have degree sum \(\le2D\); indeed the Hilbert series in four variables is \((1-s^2)(1-s^{\deg B_c})/(1-s)^4\), and the component and isolated-point bounds follow by the proof in \(\texttt{curves.md}\) with one fewer variable and equation. A nonzero constant \(B_c\) has no zeros. Conics cost \(R^{o(1)}\) by E5, and all other components together cost \(O_{D,\epsilon}(R^{o(1)}(1+T_1)^{1/2+\epsilon})\) by the two-place curve bound. The number of \(c\)'s is \(O(1+T_4^2)\). This gives the slicing exponent
\[
 E_{\rm sl}=t_4+t_1/4
 \le 3\xi/4+t_4/4+o(1)\le15\xi/16+o(1),
\]
with equality in the width optimization at \(t_i=3\xi/4\). For \(D=2\) its cap saving is \(1/1280\) in the limiting exponent, and for \(D\to\infty\) it is \(1/320\).

For the two estimates together take the union of the bounded exceptional hyperplane families. On the smooth pieces to which the determinant applies, the exponent is bounded by
\[
 \min(E_{\rm sl},E_{\rm w})
 =t_1/4+\min(t_4,\tfrac78\sqrt{t_2t_4}).
\]
Let \(b=65/226>1/4\). For \(t_2>0\) and \(v=t_4/t_2\in[0,1]\),
\[
 \frac{1/4+\min(v,(7/8)\sqrt v)}{2(1+v)}
 \le \frac{1/4+49/64}{2(1+49/64)}=b .
\]
The left side increases on \([0,49/64]\); on \([49/64,1]\) its derivative has sign \(7(1-v)-4\sqrt v\), which is negative there. Using \(t_1\ge t_2,\ t_3\ge t_4\) gives \(\min(E_{\rm sl},E_{\rm w})\le b\sum t_i\), also for \(t_2=0\). Equality in the width bound occurs at \(t_1=t_2,\ t_3=t_4=49t_2/64\). All other component bounds have exponent \(\le3\xi/4+o(1)\). Since \(3b=195/226\), summing the packets and hyperplanes as above and letting \(\xi\uparrow1/5\) gives the claim. \(\square\)

[PROVED] Let \(\mathfrak R_2\) denote the two-round exchange rates. The surface estimate gives \((0,5/2+5\tau_{\rm surf}/2)\subseteq\mathfrak R_2\); the combined estimate gives \((0,5/2+31/1808)\subseteq\mathfrak R_2\).

*Proof.* For a saving \(\tau\) in the critical cap exponent put \(\beta=5/2+5\tau/2\), \(J=2^{t/\beta}\), \(u=\lfloor(5/2)\log_2 J\rfloor\). A length-\(t\) tree walk splits after step \(t-u\), giving \(D_t\subseteq\bigcup_{g\in\mathcal G_{t-u}}gD_u\); shorter parity words are extended by backtracks. There are \(O(2^{t-u})\) left factors. Since \(J^{-1}\le2^{-2u/5}\), the cap count at radius \(J^{-1}\) is at most
\[
 O(2^{t-u})\, 2^{u(2/5-\tau+o(1))}
 =J^{\beta-5/2+1-5\tau/2+o(1)}=J^{1+o(1)} .
\]
For \(0<\alpha<\alpha'<\beta\), the single-scale two-round Gibbs bound (24B, \(\texttt{scale.md}\)) uses this cap bound at depths \(t\le\alpha' L\), with convergent sum \(\sum_t2^{-t(1/\alpha-1/\beta)+o(t)}\); the grid tail is \(O(\sum_{t>\alpha' L}2^{L-t/\alpha})\). Substitute the two savings. \(\square\)

[PROVED] For \(8\mid t\) the positive fixed-source controls \(\widetilde A=2I\) and \(\rho_t\) violate both the critical cap bound and the fine-cell fourth-moment inequality used in the hyperplane estimate.

*Proof.* At the pole their atoms in the normalization of D0.4a are respectively \(b_t=\sqrt N\) and \(b_t=1+3c\sqrt N/(t+3)\), \(0<c<1\). The pole cap has mass at least \(b_t\). For any positive lift let \(a_F^*\) be its phase-cell masses above that cap. Since \(\#F\asymp N^{2/5}\), Hölder's inequality gives
\[
 \sum_F(a_F^*)^4\ge \frac{b_t^4}{(\#F)^3}
 \gg_c\frac{N^{4/5}}{(t+3)^4},\qquad b_t\ge N^{1/2-o(1)} .
\]
These lower exponents exceed \(2/5\). \(\square\)
