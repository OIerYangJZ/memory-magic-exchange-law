[PROVED] Let \(8\mid t,\ z=\mathbf k,\ \omega_z=\frac16\sum_{w\in\{\pm\mathbf i,\pm\mathbf j,\pm\mathbf k\}}\delta_w\), and let \(\sigma\) denote probability area. For the two pole controls of 25D D0.4a set
\[
 \nu_\lambda=6(2N-1-\lambda)\sigma+6\lambda\omega_z,\qquad
 \lambda\in\{\sqrt N,\ 1+3a\sqrt N/(t+3)\},\qquad 0<a<1 .
\]
For any positive Hopf lift of \(\nu_\lambda\), let \(b_F\) be its fine phase masses over \(B(z,e)\). Then
\[
 D_z(e)=e,\qquad
 \sum_F b_F^4\ge\lambda^4/(\#F)^3\gg_a N^{4/5}(1+t)^{-4},\qquad
 \frac{\nu_\lambda(B(z,e))}{1+NeD_z(e)}\gg_a N^{3/10}/(1+t).
\]
Indeed \(H(w)\ge1\) for nonzero \(w\in R^3\), with equality at \(z\), and \(d_z(z)=0\). The pole atom has mass \(\lambda\), and Hölder gives the first inequality with \(\#F\asymp N^{2/5}\).

[PROVED] For \(0\le\kappa\le1/50,\ p=7/15-\kappa\), write \(\mathcal S(\kappa)\) for \(\sup_{x\in\mathcal R_t}U(x)\le N^{p+o(1)}\). Use \(V_\kappa,V^+_\kappa\) of (9), (12) and let \(P_{\rm rem}\) be \(P_t\) after the simultaneous deletions in 04-determinants. Then
\[
 \mathcal S(\kappa)
 \ \Longleftrightarrow\
 \sup_{x\in\mathcal R_t}\|V_\kappa(x)\|_H^2\le N^{p+o(1)}
 \ \Longleftrightarrow\
 \sup_{x\in\mathcal R_t}P_{\rm rem}(x)\le N^{p+o(1)}.                 \tag{13}
\]
For \(0\le\kappa\le1/150\) one has the further equivalence at upper longitude frequency \(\lceil N^{2/5}\rceil-1\),
\[
 \mathcal S(\kappa)\quad\Longleftrightarrow\quad
 \sup_{x\in\mathcal R_t}\|V_\kappa^+(x)\|_H^2\le N^{7/15-\kappa+o(1)}. \tag{14}
\]
By (18) the last condition is equivalent to the ideal convolution bound \(\sup_{\mathcal R_t}\|B_\kappa\|_H^2\le N^{7/15-\kappa+o(1)}\). Unconditionally, for \(0\le\kappa\le1/50\),
\[
 \sup_{\mathcal R_t}|B_{\kappa,0}(x)|\le N^{2/5+o(1)},\qquad
 \sup_{\mathcal R_t}\big(\|B_\kappa(x)\|_H^2+\|V_\kappa(x)\|_H^2+P_{\rm rem}(x)\big)
 \le N^{7/15+o(1)} .
\] By (19) a positive power saving in (20) at the stated cutoff is necessary and sufficient for some \(\mathcal S(\eta)\) with \(\eta>0\).

*Proof.* The two directions in (13) follow from (6), (10), 04-determinants and \(|2MA_x-M^2|/m\ll N^{4/15+o(1)}\). At \(\kappa=0\), (7) and \(A_x\le N^{2/5+o(1)}\) give \(\mathcal S(0)\). For every \(\kappa\) the full positive convolution preceding (17) has squared norm \(O(N^{7/15+o(1)})\) by (15) and (7) at depth \(t+4\), and mass \(O(N^{2/5+o(1)})\) by the same cap covering. The deletions cost at most the corresponding powers by (11), its second-coordinate bound and the scalar bound in the proof of (19). Use (10) for \(V_\kappa\) and \(P_{\rm rem}\le P_t\) for the pair count.

For (14), assume \(\mathcal S(\kappa)\). In any fixed bulk chart, (5)–(6) bound the squared norm for every radius-\(e\) cap at a minor centre of bulk latitude. At the other centres 25D D0.4 gives \(A_x\le N^{39/100+o(1)}\). There (7) gives exponent \(1/5+(2/3)(39/100)=23/50\le p\). Consequently any subset of a radius-\(102e\) cap of bulk latitude has phase norm at most \(O(N^{p/2+o(1)})\), by a bounded covering, (5), or positivity of the pair kernel and the triangle inequality. The same proof of (3) works throughout \(|y|\le 1/\sqrt3+O(e)\).

At every shift \(\psi\), the support \(\{q:\phi(q)\in I_x^+(y(q))+\psi\}\) is contained in the radius-\((e+100/J_0)\) cap around the rotation by \(\psi\) of \(x\) about the height axis. Thus \(T(W^+)\) is a probability average of phase vectors of the preceding norm bound, using the nonnegative convolution kernel of (12). Subtract both frequency strips by (11) and the estimate following it. This proves the forward direction of (14), and (12) proves the converse. \(\square\)

[OPEN] For the single real shifted convolution (20),
\[
 \exists\,0<\kappa\le1/50:\qquad
 \sup_{x\in\mathcal R_t}|B_{\kappa,0}(x)|\le N^{2/5-\kappa/2+o(1)},
 \qquad N^{1/5-\kappa/2}<8j<\lceil N^{2/5}\rceil .
\]
At the full D0.6 saving the equivalent estimate for the residue-restricted product (16) is
\[
 \sup_{x\in\mathcal R_t}
 H^{-1}\sum_{|h|<H}(1-|h|/H)|V_{1/50,h}(x)|^2
 \le N^{67/150+o(1)},\qquad
 \min(|\ell|,|8h-\ell|)>N^{19/100},\quad |\ell|\le r(\lceil N^{73/100}\rceil-1).
\]

[PROVED] In the coefficient-blind problem with complementary-norm multipliers and \(\sum_F a_F^4\le N^{2/5+o(1)}\), the optimal uniform exponent for (2) is \(7/15\). This follows from (1)–(2) and \(\sum_i n_i^2\ll N^{1/15}\sum_F a_F^4\) for integer occupancies. For the specified cap the existence of a power saving by the mixed principal-ideal character estimate (18) is equivalent to
\[
 \exists\,\delta>0:\quad \sup_{x\in\mathcal R_t} A_x\le N^{2/5-\delta+o(1)} .
\]
Indeed (8) gives a cap saving \(\kappa/2\) from \(\mathcal S(\kappa)\), and (7) gives \(\mathcal S(\min(2\delta/3,1/150))\) from the displayed bound. By the supplied S4 reduction, \(\mathcal S(\kappa)\), \(0<\kappa\le1/150\), would give every two-round rate below \(5/2+5\kappa/4\).
