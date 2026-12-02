[PROVED] \(s=\sqrt2,\ D_{-1}=\varnothing,\ \mathcal C=\{g\in O(3):g_{ij}\in\{0,\pm1\}\},\ U_h=D_h\setminus D_{h-1}\).
For \(v=(q_0,q_1,q_2)/s^h,\ q_i\in\mathbb Z[s]\), define
\[
  T_a v=s^{-h-1}(q'_0,q'_1,q'_2),\qquad
  (q'_a,q'_b,q'_c)=(s q_a,q_b-q_c,q_b+q_c),
  \quad (b,c)=(a+1,a+2)\pmod 3.
\]
With \(e=(1,0,0),\ v_1=(1,1,0)/s,\ v_2=(1,1,s)/2\),
\[
 U_0=\mathcal C e,\quad U_1=\mathcal C v_1,\quad
 U_2=\mathcal C v_2,\quad U_3=\mathcal C T_0v_2.
\]
Let \(\mathcal T_3=\{(T_0v_2,0)\}\) and
\[
 \mathcal T_{h+1}=\{(T_bv,b):(v,a)\in\mathcal T_h,\ b\ne a\}.
 \qquad U_h=\bigsqcup_{(v,a)\in\mathcal T_h}\mathcal C v,\quad
 |\mathcal C v|=48\quad(h\ge3).
\]
Indeed the minimal denominator exponent is the height (B1.1).
Among the three numerators of \(s^h v\) for \(h>0\) exactly two constant
coefficients are odd. Rotation about the remaining axis reduces height. Each other rotation increases it by one, with even constant coefficient
on the rotated axis. B1.2 gives surjectivity modulo \(\mathcal C\).
At \(v_2\) the two increasing axes are equivalent. The three initial
orbits have sizes \(6,12,24\). For \(h\ge3\), the \(2^{h-3}\) paths
cover \(U_h\). Since \(|D_h|=12\cdot 2^h-6\),
\(|U_h|=48\cdot2^{h-3}\). Hence each orbit has size \(48\)
and each occurs once. \(\square\)

[PROVED] \(N=2^t,\ J=N^{5/13},\ H=\lfloor J\rfloor,\ L=N/H,\ K=\lfloor H/4\rfloor\),
\[
 b=\min\{H,1+\lfloor H(1/\sqrt3+1/J)\rfloor\},\qquad
 W_j=[j/H,(j+1)/H),\qquad 0\le j<b .
\]
For \(B_{tj}=\#\{p\in D_t:p_3\in W_j\}\) and \(\phi(p)=\arg(p_1+ip_2)\), set
\[
 A_{tjk}=\sum_{p\in D_t:\ p_3\in W_j} e^{4ik\phi(p)},\qquad
 R_{tjd}=\left(\frac1{\lfloor H/d\rfloor}\sum_{r=1}^{\lfloor H/d\rfloor}
     |A_{tj,dr/4}|^2\right)^{1/2},\quad d\in\{4,8\},\quad 0/0:=0 .
\]
For \((v,a)\in\mathcal T_h,\ h\ge3\), the orbit contribution to \(A_{tjk}\)
is
\[
 8\sum_{i=0}^2\mathbf1_{W_j}(|v_i|)\cos(4k\psi_i),\qquad
 \psi_i=\arctan\frac{\min(|v_{i+1}|,|v_{i+2}|)}{\max(|v_{i+1}|,|v_{i+2}|)}
 \quad(i\bmod3).
\]
Indeed, for each positive latitude \(|v_i|\), changes of sign and
permutations of the horizontal coordinates give the eight angles
\(\pm\psi_i+(\pi/2)\mathbb Z\pmod {2\pi}\).
For the initial orbits the contributions are given by
\[
\begin{array}{c|ccc}
 h &(p_3,\psi,\text{multiplicity})&&\\\hline
 0 &(0,0,4)&&\\
 1 &(0,\pi/4,4)&(1/\sqrt2,0,4)&\\
 2 &(1/2,\arctan(1/\sqrt2),8)&(1/\sqrt2,\pi/4,4)&
\end{array}
\qquad(0\le p_3<1).
\]

[PROVED] Let \(G\ge\max(8,12K)\). In the angle \(u=4\psi\),
replace \(\cos(ku)\) by its degree-seven Lagrange interpolant at
\((m-3)\pi/G,\ldots,(m+4)\pi/G\), \(m=\lfloor Gu/\pi\rfloor\),
and denote the corresponding sums and RMS by \(\widetilde A,\widetilde R\).
Then in exact arithmetic
\[
 \max_{k\le K}|A_{tjk}-\widetilde A_{tjk}|,\quad
 \max_{d=4,8}|R_{tjd}-\widetilde R_{tjd}|
 \ \le B_{tj}\frac{(4!)^2}{8!}\left(\frac{K\pi}{G}\right)^8 .
\]
Indeed the eight distances have product at most
\((4!)^2(\pi/G)^8\), and \(\|(\cos(k\cdot))^{(8)}\|_\infty=k^8\).
Apply the triangle inequality in \(\ell^2\).
The linear combination of mesh values uses \(\cos(k\pi n/G)\)
at indices \(n=0,\ldots,G\) by reflection at \(0,G\).

[NUMERICAL] For \(0\le t\le30,\ 0\le j<b_t,\  \sum_t b_t=7371\), let
\(U_d(t)=\max_{0\le j<b_t}\widetilde R_{tjd}\), with binary64 arithmetic.
\[
 \begin{array}{c|rr}
 (d,a)&\max_{0\le t\le30} U_d(t)L^{-a}&
 \operatorname*{arg\,max}_{0\le t\le30}U_d(t)L^{-a}\\\hline
 (4,5/8)&4.544570&9\\
 (8,5/8)&6.560259&10\\
 (8,3/8)&35.005839&30
 \end{array}
 \qquad
 \begin{array}{c|rrrr}
 t & b_t&U_4(t)&U_8(t)&U_8(t)L^{-5/8}\\\hline
 24&348&962.737449&1287.237794&2.140688\\
 27&773&1948.379942&2590.618352&1.937097\\
 30&1719&3254.138265&4248.396818&1.428074
 \end{array}
\]
At \(t=30\), \((H,G,\lfloor H/8\rfloor)=(2974,8960,371)\)
and the pre-rounding interpolation bound is \(<0.670\).
For \(t\le12\) let \(B^\circ,A^\circ\) be the direct spinor enumeration of B3.1,
with the B1.1 height filter. Then
\[
 \max_{t\le12,j}|B_{tj}-B^\circ_{tj}|=0,\qquad
 \max_{t\le12,j,\,1\le k\le K}|\widetilde A_{tjk}-\operatorname{Re}A^\circ_{tjk}|
 <3.124\cdot10^{-6}.
\]

[NUMERICAL] For \(m=1+\lfloor H/8\rfloor\) and \(\eta_t=\max_j B_{tj}(4!)^2(K\pi/G)^8/8!\), the relative excess bound from C2 is
\[
 \frac{V_j}{B_{tj}^2/m}\le 2m(R_{tj8}/B_{tj})^2,\qquad
 \begin{array}{c|rr}
 t&\max_j 2m(\widetilde R_{tj8}/B_{tj})^2
   &\max_j 2m((\widetilde R_{tj8}+\eta_t)/B_{tj})^2\\\hline
 24&0.009005802&0.009006577\\
 27&0.006149387&0.006150278\\
 30&0.002852829&0.002853732
 \end{array}
\]
for the binary64 band tables, \(B_{tj}>0\).

[NUMERICAL] For \(0\le t\le12,\ 0\le j<b_t,\ 0\le r\le\lfloor H/8\rfloor\),
let \(S^{\rm CM}_{tjr}\) denote F2a with \(I=W_j,\ell=8r\), computed by
\[
 u=a+b\omega+c\omega^2+d\omega^3,\quad
 u\bar u=a^2+b^2+c^2+d^2+(ab+bc+cd-da)\sqrt2,\qquad
 |a|,|b|,|c|,|d|\le\lfloor\sqrt n\rfloor .
\]
With \(R^{\rm CM}_{tj}=\operatorname{RMS}_{1\le r\le\lfloor H/8\rfloor}S^{\rm CM}_{tjr}\),
\[
 \max_{t,j}|S^{\rm CM}_{tj0}-B_{tj}|=0,\qquad
 \max_{t,j,r}|S^{\rm CM}_{tjr}-\Re A^\circ_{tj,2r}|<8.82\cdot10^{-13},
 \qquad
 \max_{t,j}|R^{\rm CM}_{tj}-\widetilde R_{tj8}|<1.025\cdot10^{-6}.
\]
At \(t=12\), the \(\kappa=1/2\) terms contribute \(5176\) states in
\(\bigcup_{j<b_t}W_j\).
