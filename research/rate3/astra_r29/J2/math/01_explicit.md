[PROVED] Let \(K=\mathbb Q(\pi)\), \(\pi=\sqrt2\), \(O=\mathbb Z[\pi]\), \(\varepsilon=1+\pi\), and
\[
 \gamma=\frac{11/2+4\log_2\varepsilon}{22},\qquad
 \eta_*=\frac38-\frac{\gamma}{3}
        =\frac7{24}-\frac{2}{33}\log_2\varepsilon.
\]
For \(k\ge1,\ m=3^k,\ t=22m,\ N=2^t,\ n_t=2^{t/2}\), put
\[
 \Pi=\operatorname{span}_{\mathbb R}\{(1,0,0,0),(0,1,1,1)\},\qquad
 Q_t=\{z\in\mathbb A_K^4:z\cdot z=4n_t\}.
\]
There are sixteen distinct \(z=2w\in Q_t(O)\), \(w\in\mathcal O\setminus\pi\mathcal O\) for the quaternion order of Appendix E, with
\[
 \frac{|P_{\Pi^\perp}w^+|}{\sqrt{n_t}}=N^{-\gamma},
 \qquad
 \operatorname{diam}_{\rm arc}\{\arg P_\Pi w^+\}\ll N^{-\gamma/3}.
\]
Their set \(Z\) has affine rank four. For \(V_D=K[z]_{\le D}/((z\cdot z-4n_t)\cap K[z]_{\le D})\),
\[
  \min\{D:\exists\,0\ne F\in V_D,\ 
         \operatorname{ord}_z F\ge M\ (\forall z\in Z)\}=2M
         \qquad(M\ge1).
\]

*Proof.* Put \(\vartheta=\sqrt{-3}\), \(E=K(\vartheta)\), \(\bar\vartheta=-\vartheta\), and take \(\vartheta^+=i\sqrt3\) over \(\pi^+>0\). Set
\[
 A=11+24\pi,\qquad B=4-5\pi,\qquad C=17-12\pi=\varepsilon^{-4},
 \qquad u=(A+B\vartheta)/\pi^{11},\qquad v=C/\pi^{11}.
\]
Then
\[
 A^2+3B^2+C^2=(1273+528\pi)+(198-120\pi)+(577-408\pi)=2^{11},
 \qquad u\bar u=1-v^2,\qquad (v^+)^m=N^{-\gamma}.
\]
For \(s,r\in\{-1,1\}\) put
\[
 L_{s,r}(x)=\left(1+\frac{1+s\vartheta}{2}x\right)
             \left(1+\frac{-1+r\vartheta}{2}x\right).
\]
Thus
\[
 L_{s,r}(x)\overline{L_{s,r}(x)}
 =(1+x+x^2)(1-x+x^2)=1+x^2+x^4,\qquad
 (1-x^2)(1+x^2+x^4)=1-x^6 .
\]
Let
\[
 U=u\prod_{j=0}^{k-2}L_{1,1}(v^{3^j}),\quad x=v^{m/3},\quad
 P_{s,r}=U L_{s,r}(x),\quad \rho=\pi^{11m}.
\]
The empty product is one. By telescoping, \(P_{s,r}\bar P_{s,r}=1-v^{2m}\).
Write \(P_{s,r}=p+b\vartheta\), \(p,b\in K\). With \(h=v^m/(2\pi)\), \(\delta,\tau\in\{-1,1\}\), take
\[
 q=p(1,0,0,0)+b(0,1,1,1)
   +\delta h(0,1,-1,0)+\tau h(0,1,1,-2),
 \qquad w=\rho q .
\]
The four directions are orthogonal of squared lengths \(1,3,2,6\); hence \(q\cdot q=1\). Its transverse length at \(+\) is \((v^+)^m\). The phase is \(\arg U^++\arg L_{s,r}(x)^+\). Each linear factor has real part at least \(1-x^+/2\) and imaginary part of absolute value \(\sqrt3\,x^+/2\), so the phase diameter is \(O(x^+)\).

Set \(\omega=(1+\vartheta)/2\). Since \(\omega^2-\omega+1=0\), all four coefficients \((\pm1\pm\vartheta)/2\) belong to \(O[\omega]=O+O\omega\). Since \(1+2\sum_{j=0}^{k-1}3^j=m\), the product defining \(P_{s,r}\) satisfies
\[
 \rho P_{s,r}=a+b'\vartheta\in O[\omega],\qquad a-b'\in O,\quad 2b'\in O .
\]
The coordinates of \(w\) are \((a,b'+r_1c,b'+r_2c,b'+r_3c)\), where \(c=C^m/\pi\) and
\[
 (r_1,r_2,r_3)=\big((\delta+\tau)/2,(-\delta+\tau)/2,-\tau\big)
\]
is a permutation of \((-1,0,1)\). In the order basis
\(
 1,(1+\mathbf i)/\pi,(1+\mathbf j)/\pi,
 (1+\mathbf i+\mathbf j+\mathbf k)/2
\)
the coefficients of \(w\) are
\[
 a-b'+2r_3c,\qquad (r_1-r_3)C^m,\qquad (r_2-r_3)C^m,\qquad 2b'+2r_3c.
\]
They lie in \(O\), and at least one middle coefficient is a unit at \(\pi\), since \(C=\varepsilon^{-4}\) and at least one difference is odd. Thus \(w\in\mathcal O\setminus\pi\mathcal O\), \(2w\in O^4\), and \(w\cdot w=\rho^2=n_t\).

Use \(K\)-linear coordinates \(X,Y,S,T\) on \(q=z/(2\rho)\) by writing its first two orthogonal components as the scalar and \((0,1,1,1)\)-coefficients of \(U(X+Y\vartheta)\) and its final two as \(S,T\) in the displayed directions. Set \(d=U\bar U\ne0\). The shell becomes
\[
 d(X^2+3Y^2)+2S^2+6T^2=1.
\]
The points satisfy
\[
 X=1-\frac{1+3sr}{4}x^2,\qquad
 Y=\frac{s+r}{2}x+\frac{r-s}{4}x^2,\qquad S=\delta h,\quad T=\tau h .
\]
For \(sr=1\), \(Y=\pm x\), and for \(sr=-1\), \(Y=\pm x^2/2\); the two \(X\)-values differ. Thus all sixteen points are distinct. Define
\[
 U_1=(X-1+x^2)(X-1-x^2/2),\qquad U_2=S^2-h^2,\qquad U_3=T^2-h^2 .
\]
The shell ring is free over \(K[U_1,U_2,U_3]\) on \(X^i S^j T^\ell Y^b\), \(i,j,\ell,b\in\{0,1\}\). Indeed, over the polynomial ring on the three \(U_i\), successively adjoin \(X,S,T\) by their displayed monic quadratics, then \(Y\) by the monic shell equation in \(Y\). Eliminating the \(U_i\) gives the shell ring. Monic reduction does not increase weight with \(\deg U_i=2\) and all four coordinate weights one. Conversely every resulting monomial has ordinary degree at most its weight after substitution. Thus the degree-\(\le D\) space has basis
\[
 U^\alpha X^i S^j T^\ell Y^b,\qquad 2|\alpha|+i+j+\ell+b\le D.
\]
For \(I=(U_1,U_2,U_3)\), the quotient has dimension sixteen, and it surjects onto the residue fields of the sixteen points by comaximality. Hence \(I=\bigcap_{z\in Z}\mathfrak m_z\) and \(I^M=\bigcap_{z\in Z}\mathfrak m_z^M\) by pairwise comaximality. Membership in the local power at \(z\) contracts to \(\mathfrak m_z^M\), since an element outside \(\mathfrak m_z\) is a unit modulo \(\mathfrak m_z^M\). Freeness gives the basis of \(I^M\) by \(|\alpha|\ge M\). Its least degree is \(2M\), attained by \(U_1^M\). At \(M=1\) no affine linear form vanishes on \(Z\). The coordinate change preserves the degree filtration and local orders. \(\square\)

[PROVED] For the sixteen-point set \(Z\) above, with \(I(Z)\) its shell ideal and \(W=I(Z)\cap V_2\),
\[
 \max_{H\ \mathrm{affine\ hyperplane}}|Z\cap H|=8,\qquad
 \min_{L:K^4\to K^2\ \mathrm{affine},\ \operatorname{rank} L=2}|L(Z)|=4,
\]
\[
 W=K U_1\oplus K U_2\oplus K U_3,\qquad
 \dim_K\operatorname{im}\big(\operatorname{Sym}^jW\to V_{2j}\big)
 =\binom{j+2}{2}\le(2j+1)^2\quad(j\ge1).
\]

*Proof.* Each \(X\)-level consists of the eight independent sign choices of the three nonzero magnitudes in \(Y,S,T\). A hyperplane with a nonzero coefficient in these three coordinates contains at most four points per level, by fixing the other two signs. A level hyperplane contains eight. The map \((S,T)\) gives four images. If a rank-two affine map had at most three images, full affine rank of \(Z\) would force three noncollinear images. The product of the three lines through their pairs pulls back to a cubic of order at least two at the sixteen points. It is nonzero on the shell, since the irreducible shell lies in none of the three pullback hyperplanes. This contradicts the least degree \(2M=4\) for \(M=2\). The filtered basis at \(M=1,D=2\) gives \(W\), and the algebraic independence of \(U_1,U_2,U_3\) gives the dimension for all \(j\). \(\square\)

[FALSE: the sixteen primitive numerators at \(t=22\cdot3^k\)] At \(\eta=37/160\), all sufficiently large \(t\) and all admissible full-rank packets \(Z_J\) satisfy
\[
 \ker\!\left(V_{67}\longrightarrow\bigoplus_{z\in Z_J}
              \mathcal O_{Q_t,z}/\mathfrak m_z^{34}\right)\ne0.
\]

*Counterexample.* Since \(\varepsilon>2\),
\[
 \gamma>19/44>3/8,\qquad \gamma/3>19/132>23/160=3/8-37/160 .
\]
For any \(\eta_*<\eta<3/8\), center a phase interval of length \(N^{-3/8+\eta}\) at \(\arg U^+\) in a based phase partition of \(\Pi\). One may also fix the phase origin independently of \(k\): for any prescribed partitions with \(O(N^{3/8-\eta})\) endpoints, the fraction of shifts cutting the sixteen-point arc is \(O(N^{\eta_*-\eta})\). The sum over \(k\) converges, so the measure of shifts cutting such an arc for some \(k\ge k_0\) tends to zero as \(k_0\to\infty\). At \(\eta=\eta_*\) use a centred interval of length \(C_0N^{-3/8+\eta_*}\) with a sufficiently large fixed \(C_0\). For all large \(k\) the packet of transverse radius \(N^{-3/8}\) contains \(Z\), hence has affine rank four. Restriction to \(Z\) already has zero kernel for every \(D<2M\); in particular \(67<68\). Finally \(\varepsilon^7=239+169\pi<2^9\) yields
\[
 \eta_*<37/160<1/4<
 \frac5{16}-\frac{71}{1464}\log_2\varepsilon=\eta_0 .
\]
\(\square\)
