[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(\pi=\sqrt2\), \(\epsilon=1+\pi\), and
\[
 \gamma=\frac{183/2+71\log_2\epsilon}{366},\qquad
 \eta_0=\frac38-\frac\gamma4=\frac5{16}-\frac{71\log_2\epsilon}{1464}.
\]
For every \(\eta_0<\eta<3/8\), infinitely many \(t\), \(N=2^t\), admit a phase packet of length \(N^{-3/8+\eta}\), transverse radius \(N^{-3/8}\), around the coordinate great circle, containing a set \(Z\) of sixteen distinct integral doubled shell numerators \(2w\), \(w\in\mathcal O\setminus\pi\mathcal O\), of affine rank four with
\[
 \min\{D:\exists\,0\ne F\in V_D,\ \operatorname{ord}_z F\ge M\ (z\in Z)\}=2M
 \qquad(M\ge1).
\]

The circle may be the Hopf pole fibre \(q\mathbf k\bar q=\mathbf k\). At \(\eta=\eta_0\) the same conclusion holds with interval length \(4N^{-3/8+\eta_0}\).

*Proof.* Write \(A=A_0+A_1\pi\), \(B=B_0+B_1\pi\), \(C=C_0+C_1\pi\) with
\[
\begin{array}{c|r|r}
 &0&1\\\hline
 A&13856883565080751243243688&-1515041721651583382405619077\\
 B&-2546452379929832563890320715&-165149310607824785388014477\\
 C&-751698464870122983994500719&531531081917181734003902441
\end{array}
\]
Multiplication by \(\pi-1\) sends \((x,y)\) to \((2y-x,x-y)\); its 71st iterate at \((1,0)\) is \((C_0,C_1)\). Direct squaring gives
\[
 \sum_{E=A,B,C}(E_0^2+2E_1^2)
 =12259964326927110866866776217202473468949912977468817408=2^{183},
 \qquad \sum_{E=A,B,C} E_0E_1=0 .
\]
Thus \(A^2+B^2+C^2=2^{183}\), \(C=\epsilon^{-71}\).
Put \(u=(A+iB)/\pi^{183}\), \(v=C/\pi^{183}\). Then \(u\bar u+v^2=1\), where the bar fixes \(K\) and negates \(i\). At \(\pi>0\), \(v=2^{-366\gamma}\) and \(\gamma>3/8\) since \(\epsilon>2\).

For \(m=2^k\), \(k\ge2\), set \(a=v^{m/4}\), \(b=v^{m/2}\), \(h=v^m/\pi\), and
\[
 u_*=u\prod_{j=0}^{k-3}(1+i v^{2^j}),\qquad
 P_{s,r}=u_*(1+i s a)(1+i r b),\qquad s,r\in\{-1,1\}.
\]
The empty product equals one. The identity \((1-x^2)(1+x^2)=1-x^4\) gives \(P_{s,r}\bar P_{s,r}=1-v^{2m}\). Take the sixteen unit vectors
\[
 q=(\operatorname{Re}P_{s,r},\operatorname{Im}P_{s,r},s'h,r'h),\qquad
 s,r,s',r'\in\{-1,1\}.
\]
With \(t=366m\), \(\rho=\sqrt{n_t}=\pi^{183m}\), put \(w=\rho q\), \(W=\pi w\). The phase denominators divide \(\pi^{183(1+\sum_{j=0}^{k-1}2^j)}=\pi^{183m}\), so \(W_1,W_2\in\pi O\), \(W_3,W_4\in\{\pm C^m\}\). In the order basis \((1,(1+\mathbf i)/\pi,(1+\mathbf j)/\pi,(1+\mathbf i+\mathbf j+\mathbf k)/2)\), the coefficients of \(W\) are
\[
 W_1-W_2-W_3+W_4,\quad \pi(W_2-W_4),\quad \pi(W_3-W_4),\quad 2W_4 .
\]
All lie in \(\pi O\), and the second has valuation exactly one since \(C=\epsilon^{-71}\) is a unit. Hence \(w\in\mathcal O\setminus\pi\mathcal O\), \(w\cdot w=n_t\), \(z=2w\in O^4\). Cyclically permuting the three imaginary axes preserves the order: in the displayed basis \((e_1,e_2,e_3,e_4)\) one has \((1+\mathbf k)/\pi=\pi e_4-e_2-e_3+\pi e_1\). The permutation sending \(\mathbf i\) to \(\mathbf k\) carries the coordinate circle to the unit quaternions commuting with \(\mathbf k\).

The transverse length is \(v^m=N^{-\gamma}\). All four phases differ from \(\arg u_*\) by at most \(\arctan a+\arctan b\le 2a\), with \(a=N^{-\gamma/4}\). Center a phase interval of length \(N^{-3/8+\eta}\) at \(\arg u_*\), equivalently rotate the based phase coordinate for a partition interval. Since \(3/8-\eta<\gamma/4\), all sixteen points belong to this packet for large \(k\). At equality their phase diameter is at most \(4a=4N^{-3/8+\eta_0}\).

In affine coordinates \((X+iY)=(q_1+iq_2)/u_*\), \(S=q_3\), \(T=q_4\), put \(d=u_*\bar u_*\ne0\). The shell is \(d(X^2+Y^2)+S^2+T^2=1\). The points have
\[
 X=1-sr ab,\quad Y=s a+r b,\quad S=s'h,\quad T=r'h .
\]
Set \(U_1=(X-1)^2-a^2b^2\), \(U_2=S^2-h^2\), \(U_3=T^2-h^2\). Over \(K[U_1,U_2,U_3]\) the ring of the shell is free on \(X^i S^j T^l Y^p\), \(i,j,l,p\in\{0,1\}\). Indeed successively adjoining \(X,S,T\) by their monic quadratics and then \(Y\) by \(Y^2=(1-S^2-T^2)/d-X^2\) gives this ring after eliminating the three \(U\)'s. The degree-\(\le D\) space has basis
\[
 U^\alpha X^i S^j T^l Y^p,\qquad 2|\alpha|+i+j+l+p\le D ,
\]
since monic reduction does not increase weight with \(\deg U_j=2\). All sixteen points are distinct, since \(0<b<a\) and \(h\ne0\). The quotient by \(I=(U_1,U_2,U_3)\) has dimension sixteen and surjects onto the product of their sixteen residue fields by comaximality. Thus \(I=\bigcap_z\mathfrak m_z\), \(I^M=\bigcap_z\mathfrak m_z^M\). The basis of \(I^M\) consists of the displayed monomials with \(|\alpha|\ge M\), with no degree truncation. Its minimal degree is \(2M\), attained by \(U_1^M\). In particular \(I\cap V_1=0\), giving affine rank four. The invertible linear changes to the doubled coordinates preserve these degrees and orders. \(\square\)

[PROVED] Let \(v=C/\pi^d\), \(0\ne C\in O\), \(d\ge1\), \(0<v^+\le1/4\), \(|v^-|\le1\), \(m=2^k\ge4\), \(N=2^{2dm}\). Among all four-element subsets of
\[
 \left\{\sum_{j=0}^{k-1}s_j\arctan((v^+)^{2^j}):s_j=\pm1\right\}\subset\mathbb R,
\]
the minimum arc diameter is \(\asymp (v^+)^{m/4}\ge N^{-1/8}\). In particular, arc length \(O(N^{-3/8+\eta})\) for four such phases at unbounded \(k\) requires \(\eta\ge1/4\).

*Proof.* The entire real phase range has length at most \(2v^+/(1-v^+)\le2/3\), so projective arc distances equal absolute differences. At the first differing sign let \(x=(v^+)^{2^j}\). The absolute difference of phases is at least \(2(\arctan x-x^2/(1-x))\ge x\), since \(\arctan x\ge x/(1+x^2)\) and \(x\le1/4\). Four sign sequences include two differing at some \(j\le k-2\), which yields the lower diameter. Varying only the last two signs attains diameter at most \(4(v^+)^{m/4}\). Finally \(1\le|\mathrm N C|=2^d|v^+v^-|\le2^d v^+\). \(\square\)
