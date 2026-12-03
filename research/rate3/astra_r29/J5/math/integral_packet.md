[PROVED] Let \(\pi=\sqrt2,\ K=\mathbb Q(\pi),\ O=\mathbb Z[\pi],\ \epsilon=1+\pi\). Let \(\mathcal O\) be the quaternion order with \(O\)-basis
\[
 e_1=1,\quad e_2=(1+\mathbf i)/\pi,\quad e_3=(1+\mathbf j)/\pi,\quad
 e_4=(1+\mathbf i+\mathbf j+\mathbf k)/2.
\]
Set \(m=2^k,\ k\ge2,\ t=366m,\ N=2^t,\ \rho=\pi^{183m}\), and
\[
 \gamma=\frac{183/2+71\log_2\epsilon}{366}>\frac38 .
\]
There is a set \(P_m\) of \(32m\) distinct doubled primitive signed shell points \(z=2w\in O^4,\ w\in\mathcal O\setminus\pi\mathcal O,\ w\bar w=n_t=\rho^2\), all projecting by the Hopf map to the chordal cap of radius \(2N^{-\gamma}\) at \(\mathbf k\). Its ordinary difference lattice satisfies
\[
 \Gamma_m=\sum_{z,z'\in P_m}\mathbb Z(z-z'),\qquad
 \operatorname{rank}_{\mathbb Z}\Gamma_m=8,\qquad
 [O^4:\Gamma_m]\le 2^{12}\bigl|N_{K/\mathbb Q}(2^{183}-\epsilon^{-142})\bigr|. \tag{1}
\]
The sixteen-point I6 configuration is a subset, of ordinary affine rational rank five in a single phase interval of length \(4N^{-\gamma/4}\).

*Proof.* Use \(A=A_0+\pi A_1,\ B=B_0+\pi B_1,\ C=C_0+\pi C_1\) with
\[
\begin{array}{c|r|r}
 &0&1\\\hline
A&13856883565080751243243688&-1515041721651583382405619077\\
B&-2546452379929832563890320715&-165149310607824785388014477\\
C&-751698464870122983994500719&531531081917181734003902441
\end{array}
\]
Multiplication by \(\pi-1\) has coefficient matrix \(D=\left(\begin{smallmatrix}-1&2\\1&-1\end{smallmatrix}\right)\), with \(D^{71}(1,0)^t=(C_0,C_1)^t\). Direct multiplication gives
\[
 \sum_{E=A,B,C}(E_0^2+2E_1^2)=12259964326927110866866776217202473468949912977468817408
 =2^{183},\qquad \sum_{E=A,B,C}E_0E_1=0 .
\]
Thus \(C=\epsilon^{-71},\ A^2+B^2+C^2=2^{183}\). In \(K(i),\ i=\mathbf i\), put
\[
 u=(A+iB)/\pi^{183},\qquad v=C/\pi^{183},\qquad \ell=v^m/\pi .
\]
Then \(|u^+|^2+(v^+)^2=1,\ 0<v^+<1/4,\ (v^+)^m=N^{-\gamma}\), and \(|v^-/v^+|=\epsilon^{142}\). The inequality on \(\gamma\) follows from \(\log_2\epsilon>1\).
For \(\boldsymbol{s}\in\{\pm1\}^k,\ d,f\in\{\pm1\}\), take
\[
 p_{\boldsymbol{s}}=u\prod_{j=0}^{k-1}(1+i s_j v^{2^j}),\qquad
 w=\rho\bigl(\Re p_{\boldsymbol{s}},\Im p_{\boldsymbol{s}},d\ell,f\ell\bigr).
\]
Telescoping \((1-x^2)(1+x^2)=1-x^4\) gives \(p_{\boldsymbol{s}}\bar p_{\boldsymbol{s}}=1-v^{2m}\), so \(w\bar w=\rho^2\). In unnormalized longitudinal coordinates,
\[
 Q_{\boldsymbol{s}}=w_1+iw_2=(A+iB)\prod_{j=0}^{k-1}
       (\pi^{183\cdot 2^j}+i s_j C^{2^j})\in O[i],\qquad
 (w_3,w_4)=(d,f)C^m/\pi .                                               \tag{2}
\]
For \(W=\pi w\) the coefficients in the given order basis are
\[
 W_1-W_2-W_3+W_4,\quad \pi(W_2-W_4),\quad
 \pi(W_3-W_4),\quad 2W_4 .
\]
All four are in \(\pi O\), since \(W_1,W_2\in\pi O,\ W_3,W_4\equiv1\bmod\pi\). The second has valuation exactly one, proving \(w\in\mathcal O\setminus\pi\mathcal O\).

Set \(\zeta=(1+i)/\pi=e_2\). Both \(\zeta\) and \(\zeta^{-1}=\pi-\zeta\) belong to \(\mathcal O\), so all \(w\zeta^a,\ 0\le a<8\), retain the norm, order membership and primitivity. In the coordinates \(U+V\mathbf j\), \(U=w_1+iw_2,\ V=w_3+iw_4\), right multiplication gives \((U\zeta^a,V\bar\zeta^a)\). Thus the unit normal distance to the longitudinal plane is always \((v^+)^m\). Apply the cyclic permutation \((\mathbf i,\mathbf j,\mathbf k)\mapsto(\mathbf k,\mathbf i,\mathbf j)\). It preserves \(\mathcal O\) because \((1+\mathbf k)/\pi=\pi e_4-e_2-e_3+\pi e_1\) and it fixes \(e_1,e_4\); its cube is the identity. It preserves \(O^4\) and carries the longitudinal plane to the pole fibre plane. For unit \(q\), \(|q\mathbf k\bar q-\mathbf k|=2|P_{\langle1,\mathbf k\rangle^\perp}q|\). Take \(P_m\) to consist of all doubled rotated points under this permutation.

The phase additions \(\sum_j s_j\arctan((v^+)^{2^j})\) have total range at most \(2v^+/(1-v^+)<\pi_{\mathbb R}/4\), where \(\pi_{\mathbb R}\) is the circular constant. Two distinct choices, with first differing sign at \(j\) and \(x=(v^+)^{2^j}\), differ in angle by at least
\[
  2\left(\arctan x-\frac{x^2}{1-x}\right)>0
\]
by \(\arctan x\ge x/(1+x^2)\) and \(x\le1/4\). The eight \(\zeta^a\) rotate this range by multiples of \(\pi_{\mathbb R}/4\); the four transverse signs are distinct for each fixed longitudinal choice. Hence \(|P_m|=8\cdot4\cdot2^k=32m\).

Before the cyclic permutation, put \(T=\mathbb Z[\zeta],\ S=O[i]\), so \(O^4=S\oplus S\) in the coordinates \((U,V)\). The difference group of the doubled orbit is invariant under \((U,V)\mapsto(U\zeta,V\bar\zeta)\). Both \((Q_{\boldsymbol{s}},V)\) and \((-Q_{\boldsymbol{s}},V)\) occur before doubling because \(a=4\) negates both coordinates and the negative transverse signs are available. Varying only \(d\) gives a pure transverse difference. Consequently
\[
       \Gamma_m\ \supset\
           4\sum_{\boldsymbol{s}}Q_{\boldsymbol{s}} T\ \oplus\
           (4C^m/\pi)\,T
\]
in the unpermuted coordinates, since \(\mathbb Z[\bar\zeta]=T\). At every \(j\), the ideal generated in \(T\) by the two factors \(\pi^{183\cdot2^j}\pm i C^{2^j}\) contains \(2\), since \(C,i\) are units. Modulo \(2\) either factor is a unit because \(\pi^2=2\). The ideal is \(T\). Multiplying these ideals in (2) gives \(\sum_{\boldsymbol{s}} Q_{\boldsymbol{s}}T=(A+iB)T\), and \(C^mT=T\). Finally \(\zeta^4=-1,\ \zeta^2=i,\ \pi=\zeta-\zeta^3,\ \pi i=\zeta+\zeta^3\). Thus \(\mathbb Q(\zeta)=K(i)\) has degree four since \(i\notin K\subset\mathbb R\). Hence \((1,\zeta,\zeta^2,\zeta^3)\) is an integral module basis of \(T\) and \([T:S]=2\) by the displayed coordinate change. Both \(4(A+iB)T\) and \((4/\pi)T=2\pi T\) lie in \(S\) since \(2T\subset S\). Their indices in \(S\) are respectively
\[
    2^7|N_{K/\mathbb Q}(A^2+B^2)|,\qquad 2^5
\]
by the determinant of multiplication in \(K(i)\). This proves (1).

For \(a=0\) and \(s_j=1\) through \(j=k-3\), divide the first complex coordinate of the normalized set by \(u\prod_{j=0}^{k-3}(1+i v^{2^j})\). With \(\alpha=v^{m/4},\ \beta=v^{m/2}\), the sixteen transformed points are
\[
 (1-sr\alpha\beta,\ s\alpha+r\beta,\ d\ell,\ f\ell),
 \qquad s,r,d,f\in\{\pm1\}.
\]
These invertible \(K\)-linear changes preserve ordinary rational affine rank. Orthogonality of the five sign characters \(sr,s,r,d,f\) under rational averaging shows that the difference span is generated by the five corresponding coefficient vectors. They are independent over \(\mathbb Q\) because \(|(\alpha/\beta)^-/(\alpha/\beta)^+|=\epsilon^{-142m/4}\ne1\), so \(\alpha/\beta\notin\mathbb Q\). The phase diameter is at most \(2\arctan(\alpha^+)+2\arctan(\beta^+)\le4N^{-\gamma/4}\). \(\square\)
