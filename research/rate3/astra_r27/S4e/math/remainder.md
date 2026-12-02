[PROVED] \(N=2^t,\ e=N^{-2/5},\ m=\lceil N^{1/3}\rceil,\ h=2\pi/m,\ D=D_x(e),\ \mathcal R_t=\{x\in S^2:D>N^{-21/100}\}\).
Let \(\mathscr S_x,\ s,\ I_i,\ P_t(x),\ M_t\) be the signed lifts, phases, intervals, ordered pair count and mean of D0.3–D0.4. Put
\[
 A=A_x=|\mathscr S_x|,\quad M=M_t\asymp N^{1/5},\quad
 U(x)=P_t(x)-(2MA-M^2)/m .
\]
Subdivide each \(I_i\) into \(\ell=\lceil h/e\rceil\asymp N^{1/15}\) equal cells \(F\) and
let \(F(q)\ni s(q)\), \(a_F=\#\{q\in\mathscr S_x:F(q)=F\}\), \(n_i=\sum_{F\subset I_i}a_F\).
Uniformly on \(\mathcal R_t\),
\[
 \frac{(A-M)^2}{m}-A N^{o(1)}
 \ \le\ U(x)\ \le\ N^{1/5+o(1)}A^{2/3}+O(N^{1/15}).
 \tag{1}
\]
In particular, with \(\delta,\kappa>0\),
\[
\begin{aligned}
 \sup_{\mathcal R_t} A\le N^{2/5-\delta+o(1)}
 &\Longrightarrow \sup_{\mathcal R_t}U
 \le N^{\max(1/15,\,7/15-2\delta/3)+o(1)},\\
 \sup_{\mathcal R_t}U\le N^{7/15-\kappa+o(1)}
 &\Longrightarrow \sup_{\mathcal R_t}A
 \le N^{\max(1/3,\,2/5-\kappa/2)+o(1)} .
\end{aligned}
\tag{2}
\]

*Proof.* By Y's phase bound \(S=\sum_F a_F^4\le N^{2/5+o(1)}\), whence \(A\le S\) and
\[
 \sum_i n_i^2\le\ell\sum_F a_F^2
 \le \ell\left(\sum_F a_F\right)^{2/3}\left(\sum_F a_F^4\right)^{1/3}
 \le N^{1/5+o(1)}A^{2/3}.
\]
By D0.3, \(0\le\sum_i n_i^2-P_t(x)\le A N^{o(1)}\). Therefore
\[
 \frac{(A-M)^2}{m}\le \sum_i(n_i-M/m)^2
 \le U(x)+A N^{o(1)},\qquad U(x)\le\sum_i n_i^2+M^2/m .
\]
Use \(M^2/m\ll N^{1/15}\). For \(A>2M\), the lower bound gives \(A^2\ll m U_++mA N^{o(1)}\), hence \(A\ll\sqrt{m U_+}+mN^{o(1)}\). \(\square\)

[PROVED] \(0<\kappa\le1/50,\ p=7/15-\kappa,\ \eta=\kappa/2\). Put
\[
 \mathcal X_{t,\kappa}=\{x:D_x(e)>\max(N^{-21/100},N^{-1/5-3\kappa/2})\},
 \qquad B(q,v)=\max(e,|s(q)-s(v)|_{\mathbb R/2\pi\mathbb Z}).
\]
Put
\[
 T_x=\max\left(N^{-14/45-\kappa/3},\
              N^{p/3-3/10}D^{1/6}(1+A)^{-1/3}\right).
\]
For \(x\in\mathcal X_{t,\kappa}\), let
\[
 R_\kappa(x)=\sum_{i=1}^m
 \#\left\{(q,v)\in\mathscr S_x^2:
 \begin{array}{c}
 s(q),s(v)\in I_i,\qquad B(q,v)>hN^{-\kappa},\\
 \max(a_{F(q)},a_{F(v)})<N^\eta,\qquad |q'-v'|B(q,v)^{2/3}>T_x
 \end{array}\right\}.
\]
Set \(R_\kappa(x)=0\) for \(x\in\mathcal R_t\setminus\mathcal X_{t,\kappa}\). Then
\[
 \sup_{x\in\mathcal R_t}|U(x)-R_\kappa(x)|\le N^{p+o(1)} .
 \tag{3}
\]

*Proof.* By C1 and \(A\le S\),
\[
 A\le N^{o(1)}\min(N^{2/5},1+N^{3/5}D),\qquad
 x\in\mathcal R_t\ \Longrightarrow\
 A D^{-1/2}\le N^{o(1)}\min(N^{2/5}D^{-1/2},2N^{3/5}D^{1/2})
 \ll N^{1/2+o(1)} .
 \tag{4}
\]
If \(x\in\mathcal R_t\setminus\mathcal X_{t,\kappa}\), then \(A\le N^{2/5-3\kappa/2+o(1)}\) and (1) gives \(U\le N^{p+o(1)}\).
For all \(x\),
\[
 |2MA-M^2|/m\ll N^{4/15+o(1)}.
 \tag{5}
\]
Thus \(U\ge -N^{4/15+o(1)}\).

Put \(H_F=a_F\mathbf1_{a_F\ge N^\eta}\), \(H_i=\sum_{F\subset I_i}H_F\).
The number of ordered same-interval pairs with at least one such endpoint is at most
\[
\begin{aligned}
 2\sum_i H_i n_i
 &\le 2\left(\sum_i H_i^{4/3}\right)^{3/4}
          \left(\sum_i n_i^4\right)^{1/4}\\
 &\le 2\ell\left(\sum_F H_F^{4/3}\right)^{3/4}S^{1/4}
 \le 2\ell N^{-2\eta}S\le N^{p+o(1)} .
\end{aligned}
\tag{6}
\]
In the cyclic ordering of fine cells, \(B(q,v)\le hN^{-\kappa}\) implies index difference
\(|j|\le k_0=\lceil\ell N^{-\kappa}\rceil+1\) modulo \(m\ell\).
Therefore the number of these pairs is at most
\[
 \sum_{|j|\le k_0}\sum_F a_Fa_{F+j}
 \le (2k_0+1)\sum_F a_F^2
 \le N^{1/15-\kappa+o(1)}S\le N^{p+o(1)} .
 \tag{7}
\]

Fix \(q\in\mathscr S_x\), \(s(q)\in I_i\), and a dyadic part \(b\le B(q,v)<2b\), \(e\le b\le h\). Put \(C_b=T_x b^{-2/3}\), \(c_b=\xi D^{1/6}N^{-3/10} b^{-2/3}\) for a sufficiently small absolute \(\xi>0\). Cover \(S^3\cap B(q',C_b)\) by \(O(1+(C_b/c_b)^3)\) sets of diameter at most \(c_b\) by spherical ball packing. In any one set consider the lifts in this part with \(s(v)\in I_i\). Their first-embedding diameter is \(O(b)\). Perpendicular to the tangent to the core circle at \(s(q)\), their differences are \(O(e+b^2)=O(e)\), since \(|P_{\Pi^\perp}v|\le e/2\), \(|P_\Pi v|=1+O(e^2)\), and the radial variation of the core projection is \(O(b^2)\). Four affinely independent lifts would give by D0.1
\[
 D\ll N^3 c_b^6(b^2e^5+b^4e^3)\ll \xi^6 D .
\]
Hence each set of such lifts lies in an affine plane and has cardinality \(N^{o(1)}\) by the fixed-norm circle bound E5. Summing \(O(1+\log N)\) parts gives
\[
\begin{aligned}
 \#\{v\in\mathscr S_x:s(v)\in I_i,\ |q'-v'| B(q,v)^{2/3}\le T_x\}
 &\le N^{o(1)}(1+T_x^3N^{9/10}D^{-1/2}),\\
 \#\{(q,v)\text{ in a common }I_i:|q'-v'| B(q,v)^{2/3}\le T_x\}
 &\le N^{o(1)}(A+T_x^3 N^{9/10}A D^{-1/2})
 \le N^{p+o(1)}
\end{aligned}
\tag{8}
\]
by (4), \(9/10+1/2-3(14/45)=7/15\), and the definition of the second threshold.

For every pair in \(R_\kappa\),
\[
 |q'-v'|B(q,v)^{2/3}
 > T_x \ge N^{-14/45-\kappa/3}
 \gg N^{-67/200},\qquad 67/200-14/45-1/150=31/1800>0.
\]
Thus \(R_\kappa\le P_t\) on \(\mathcal X_{t,\kappa}\), and (6)–(8) bound \(P_t-R_\kappa\) there. Apply (5). \(\square\)

[PROVED] With \(0<\kappa\le1/50\), \(p=7/15-\kappa\), and \(\mathfrak R_2\) the set of two-round exchange rates,
\[
 \sup_{\mathcal X_{t,\kappa}}R_\kappa\le N^{p+o(1)}
 \ \Longrightarrow\ (0,5/2+5\kappa/4)\subseteq\mathfrak R_2 .
\]
*Proof.* By (2)–(3) the critical cap exponent on \(\mathcal R_t\) is at most \(v=2/5-\kappa/2\). On its complement C1 gives exponent \(39/100\le v\). Write \(C_t(r)=\sup_y\#(D_t\cap B_r(y))\), \(\beta=5/2+5\kappa/4\), \(J=N^{1/\beta}\), \(s=\lfloor(5/2)\log_2 J\rfloor\). Splitting off a left factor of depth \(t-s\), with \(J^{-1}\le 2^{-2s/5}\), gives
\[
 C_t(J^{-1})\ll 2^{t-s} C_s(2^{-2s/5})
 \le J^{\beta-5/2+(5/2)v+o(1)}=J^{1+o(1)}.
\]
The single-scale Gibbs criterion of D0.4 applies since
\(\sum_t 2^{-(1/\alpha-1/\beta)t+o(t)}<\infty\) for \(0<\alpha<\beta\). \(\square\)

[PROVED] Put \(8\mid t,\ z=k,\ 0<a<1\). For the fixed-source controls \(\widetilde A=2I,\rho_t\) of D0.4a let
\[
 \omega_z=\tfrac16\sum_{v\in\{\pm i,\pm j,\pm k\}}\delta_v,\qquad
 \nu_{t,\lambda}=6(2N-1-\lambda)\sigma+6\lambda\omega_z,\qquad
 \lambda\in\{\sqrt N,\,1+3a\sqrt N/(t+3)\}.
\]
Both controls violate C1 and the fine-cell fourth-moment estimate at \(z\).

*Proof.* \(H(v)\ge1\) for \(0\ne v\in\mathbb Z[\sqrt2]^3\) by the nonzero integral norm of a coordinate, with \(H(k)=1\) and \(d_z(k)=0\). Hence
\[
 D_z(e)=e,\qquad \nu_{t,\lambda}(B(z,e))\ge\lambda
 \gg_a \sqrt N/(t+3),\qquad 1+NeD_z(e)=1+N^{1/5}.
\]
For every positive Hopf lift of \(\nu_{t,\lambda}\), let \(a_F^*\) be the masses of the fine phase cells over \(B(z,e)\). Then
\[
 \sum_F (a_F^*)^4\ge(m\ell)^{-3}\left(\sum_F a_F^*\right)^4
 \gg_a N^{4/5}(t+3)^{-4}.
 \qquad\square
\]

[OPEN] With \(R_\kappa,\mathcal X_{t,\kappa}\) as in (3), the respective assertions for a power saving and for D0.6 are
\[
\begin{gathered}
 \exists\,0<\kappa\le1/50:\quad
 \sup_{x\in\mathcal X_{t,\kappa}}R_\kappa(x)
 \le N^{7/15-\kappa+o(1)},\\
 \sup_{x\in\mathcal X_{t,1/50}}R_{1/50}(x)
 \le N^{67/150+o(1)} .
\end{gathered}
\]
