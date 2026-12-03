[PROVED] For \(0\le j\le n,\ j\equiv n\bmod2\),
\[
 D_n\subseteq\bigcup_{g\in\mathcal G_{n-j}}g D_j,\qquad
 C_n(r)\ll 2^{n-j}C_j(r),\qquad
 C_n(r)\ll \max(1,(r/s_0)^2) C_n(s_0)\quad(0<r,s_0\le2).       \tag{1}
\]
For \(\zeta=e^{\pi i/4}\), the determinants of \(H,S,T\) are \(\zeta^4,\zeta^2,\zeta\). Two representatives of the same projective matrix differ by a scalar in \(\mathbb Q(\zeta)\). Its square cannot be an odd power of \(\zeta\), since \([\mathbb Q(\zeta):\mathbb Q]=4\) and a primitive sixteenth root has degree eight. Indeed \((X+1)^8+1\) reduces to \(X^8\bmod 2\) and has constant coefficient two, excluding a factorization into positive-degree monic integer factors. Thus the parity of the number of \(T\)'s is a projective invariant. Append \((TT^{-1})^{(n-l)/2}\) to a depth-\(l\) word of parity \(n\), writing \(T^{-1}=TS^{-1}\). Cut this length-\(n\) representation into an outer factor of \(n-j\) steps and an inner one of \(j\) steps. Each realizes a word in its parity ball, including the Clifford frames. Moving Cliffords to the right gives \(\pi/4\) turns about coordinate axes. A negative turn equals the corresponding positive turn followed by a Clifford. In a shortest representation two consecutive equal axes combine to a Clifford. Thus there are at most \(24(1+3\sum_{i=1}^l2^{i-1})\) projective rotations of cost \(\le l\). Rotation of the cap backwards gives the first bound. For the cover, take a maximal \(s_0\)-separated set in the cap. Its \(s_0/2\)-caps have disjoint interiors in a cap of radius \(r+s_0/2\). The normalized area is \(\min(1,h^2/4)\) for radius \(h\), by the height formula for a spherical cap. This gives the second bound, including constant enlargements of the aperture.

[PROVED] Each state of \(D_n\) has four projective representatives in \(\mathcal G_n\), hence eight signed lifts. A pole stabilizer acts on the equatorial plane by a complex number \(x+iy\), \(x^2+y^2=1\). The Bloch matrices of \(H,S,T\) have entries in \(O[1/\sqrt2]\). Choose \(d\ge0\) least with
\[
 (\sqrt2)^d(x,y)=(a+b\sqrt2,c+f\sqrt2)\in O^2,\qquad
 a^2+c^2+2(b^2+f^2)=2^d,\quad ab+cf=0.
\]
For \(d>0\) minimality and the first congruence modulo two make \(a,c\) both odd. Then \(b\equiv f\bmod2\), and the first left side is \(2\bmod4\). Hence \(d=1,\ b=f=0,\ |a|=|c|=1\). For \(d=0\) one gets \((x,y)=(\pm1,0),(0,\pm1)\). Thus the stabilizer is precisely \(\langle T\rangle\) of projective order eight. Its even subgroup consists of four Cliffords. Two representatives in the same parity ball differ on the right by an even stabilizer element, and all four right multiples belong to the same ball. Each has two quaternion signs.

[PROVED] Put \(b_0=65/226,\ b_1=1/4\) and
\[
 g_b(a)=\frac{3-b}{4}-(1-b)a,\qquad
 F_b(a)=\begin{cases}1-(5-b)a/3,&1/3<a<3/8,\\
                      g_b(a),&3/8\le a<1/2.\end{cases}
\]
For \(b=b_0,\ 1/3<a<1/2,\ d>0\) fixed,
\[
 \limsup_{t\to\infty}\frac1t\log_2 C_t(d2^{-at})\le F_b(a).    \tag{2}
\]
For \(3/8<a<1/2\), set \(A=4a\). Since
\(2A-3>0,\ 8-5A+3(2A-3)=A-1>0\), choose
\[
 \max(0,(5A-8)/3)<\xi<2A-3,\qquad D+2>(A-1)/(2A-3-\xi).
\]
Then \(s>0,\ \xi<\xi_D\). Partition into \(O(R^{A-\xi})\) intervals of comparable lengths. For \(d=1\), sum the estimate of 01 outside its selected hyperplanes and (3),(5) of 02 on their pullbacks by \(z=2w\). This gives
\[
 8 C_t(e)\ll R^{A-\xi+bs+o(1)}+R^{A-\xi+s/4+o(1)}
 \ll R^{A+b(8-5A)+(3b-1)\xi+o(1)} .
\]
The determinant basis bounds are uniform in the rotating frame. The lattice constants depend only on dimension and the fixed orders. The algebraic estimates depend only on the fixed degree, height and slack bounds. In 02 the bin count and the estimates per bin are independent of the cap and of the hyperplanes. Thus the supremum over centres precedes the upper limit at fixed \(A,D,\xi\). Since \(3b<1\), take the infimum of these upper limits by \(\xi\uparrow2A-3\), choosing a fixed admissible \(D\) for each \(\xi\). The exponent in \(R\) tends to \(3-A+b(A-1)\) with \(\log R/\log N\to1/4\). The phase exponent \(\xi/4\) in \(N\) tends to \(2a-3/4\).

For \(0<a\le3/8<c<1/2\), choose the largest \(j\le at/c\) of parity \(t\) for large \(t\). Then \(2^{-at}\le2^{-cj}\), \(j/t\to a/c\), and (1) gives
\[
 \limsup_t t^{-1}\log_2 C_t(2^{-at})\le1-(a/c)(1-g_b(c)).
\]
Let \(c\downarrow3/8\). Since \(g_b(3/8)=(3+b)/8\), the result is \(1-(5-b)a/3\), including \(a=3/8\). Fixed \(d\) costs only a constant by (1).

[CONDITIONAL: S4al] Equation (2) holds for \(b=b_1\). Under the component estimates of 03 the exterior exponent per packet is \(s/4\) and the hyperplane sum is \(R^{A-\xi+s/4+o(1)}\) by 02. Substitution of \(b=1/4\) in the infimum and depth split above gives \(F_{1/4}\).

[PROVED] Define on \(1/3<a<1/2\)
\[
 \beta_{\rm EG}(a)=
 \begin{cases}6/5-2a,&a\le2/5,\\
 2/5-\min(4a-8/5,1/10)/11,&a\ge2/5,\end{cases}
 \qquad
 \beta_{\rm split}(a)=
 \begin{cases}1-3a/2,&a\le2/5,\\ \beta_{\rm EG}(a),&a\ge2/5.\end{cases}
\]
Both bound the cap exponent. Indeed the supplied tube inequality of \(\mathrm{rate52}\) gives exponent \(2/5-\mu/11\) for a cap at \(c=2/5+\mu/4,\ 0<\mu\le1/10\), since the nearest point on the core circle has squared distance \(2(1-\sqrt{1-|P_{\Pi^\perp}q|^2})\le 2|P_{\Pi^\perp}q|^2\). Fixed-radius factors use (1). For \(a>2/5\) take \(\mu=\min(4a-8/5,1/10)\). For \(a\le2/5\) the covering loss is \(2(c-a)\) in exponent. Take \(\limsup_t\) then \(\mu\downarrow0\). At \(a\le2/5\), depth \(j=(5a/2)t+O(1)\) rounded down within the required parity gives \(1-(5a/2)(1-2/5)=1-3a/2\).

For either \(b\), \(\beta_{\rm EG}\ge\beta_{\rm split}\). On \(a\le3/8\) the gap \(\beta_{\rm split}-F_b=a(1-2b)/6\). On \([3/8,2/5]\) its slope is \(-1/2-b<0\) and its right value is \((1-3b)/20>0\). On \([2/5,17/40]\) and \([17/40,1/2)\) the slopes are \(1-b-4/11>0,\ 1-b>0\). Thus for either \(\beta\), (2) implies, for every fixed \(0<\theta<1\),
\[
 C_t(2^{-at})\le 2^{t[\beta(a)-\theta(\beta(a)-F_b(a))]}
 \qquad(t\ge t_0(a,\theta,b)).
\]

[PROVED] Let \(\nu\) be either positive fixed-source control, \(8\mid t\), and \(0<c<1\) fixed. The supplied pole masses in state normalization are
\[
 \nu_{2I}(\{k\})=2^{t/2},\qquad \nu_{\rho_t}(\{k\})=1+3c\,2^{t/2}/(t+3).
\]
In particular \(C_t^\nu(r)=\sup_x\nu(B(x,r))\ge\nu(\{k\})\) for every \(r>0\). Both \(F_b\) decrease and \(\sup_{1/3<a<1/2}F_b(a)=(4+b)/9<1/2\), hence both controls violate both profiles at every fixed \(a\) in the interval along \(8\mid t\).
