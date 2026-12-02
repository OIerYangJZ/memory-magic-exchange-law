[PROVED] For \(\mathcal P=\{\mathfrak l\nmid2: L\le N\mathfrak l\le2L\}\) of prime ideals of \(S\), \(p=|\mathcal P|\), \(b=\sum_{\mathfrak l\in\mathcal P}(1+N\mathfrak l)\), one has \(0<p\ll L,\ pL\le b\ll L^2\) for all sufficiently large \(L\).

*Proof.* At most two primes lie over a rational prime. For nonemptiness, let \(A(x)\) count ideals of norm \(\le x\). Since \(S\) is a PID, count positive generators in \(uv\le x\), \(1\le u/v<(1+\sqrt2)^4\), in the two embeddings. For a totally positive unit reduce its first embedding \(u\) to \(1\le u<(1+\sqrt2)^2\). Then \(a=(u+u^{-1})/2\) is an integer with \(1\le a<3\), and \(a^2-2b^2=1\) gives \(a=1,b=0\). Each ideal has a totally positive generator by the signs of \(-1,1+\sqrt2\). The region is \(\sqrt x\) times a bounded region with piecewise smooth boundary of finite length. Tiling by fundamental parallelograms gives \(A(x)=c x+O(\sqrt x+1)\), \(c>0\), since only a bounded-width boundary strip is undecided. Thus \(Z(s)=s\int_1^\infty A(x)x^{-s-1}dx\) is holomorphic on \(\Re s>1/2\) except for a simple pole at one. Its Euler product for \(\Re s>1\) follows by unique factorization. Since \(3+4\cos v+\cos2v\ge0\), the Euler logarithms give \(|Z(\sigma)^3Z(\sigma+it)^4Z(\sigma+2it)|\ge1\) for \(\sigma>1\). At any zero \(1+it,\ t\ne0\), the left side would tend to zero. Thus \(-Z'/Z(1+s)-1/s\) is holomorphic locally along \(\Re s=0\).

Set \(\mu=\sum_{\mathfrak p,j\ge1}(\log q)q^{-j}\delta_{\log q^j}\), \(q=N\mathfrak p\), summing over primes and positive powers. Its unit-interval masses are bounded since \(\sum_{q^j\le x}\log q\le2\sum_{p^j\le x}\log p\ll x\), since \(\sum_{n<p\le2n}\log p\le\log\binom{2n}n\le2n\log2\), followed by dyadic summation and the \(O(\sqrt x\log^2 x)\) higher powers. The Laplace transform of \(d\mu-\mathbf1_{u\ge0}du\) is \(-Z'/Z(1+s)-1/s\). For a Schwartz function \(f\) with smooth compactly supported Fourier transform, Fourier inversion after multiplication of the measure by \(e^{-\sigma u}\), \(\sigma\downarrow0\), gives
\[
 \int f(u-y)(d\mu-\mathbf1_{u\ge0}du)\longrightarrow0\qquad(y\to\infty).
\]
Indeed the Fourier integrand on the compact frequency support is the boundary value of the displayed transform times \(\widehat f\), evaluated at \(-it\) for the convention \(\widehat f(t)=\int f(x)e^{-itx}dx\). Integration by parts on this compact frequency support gives \(O_f(1/y)\). The spatial limit \(\sigma\downarrow0\) follows from the unit-interval mass bound. Smooth truncations of \(\widehat f\) converge in Schwartz norms for any \(f\in C_c^\infty\). The same mass bound controls the translated approximation errors by \(O(\sup_u(1+|u|)^2|f-f_{\rm trunc}|)\) uniformly in \(y\). Take \(0\le f\in C_c^\infty(0,\log2)\), \(\int f>0\), \(y=\log L\). Powers \(j\ge2\) contribute \(O(L^{-1/2}\log^2 L)\), so a prime ideal occurs. \(\square\)

[PROVED] On functions invariant under the rotational Clifford group, let \(H_{\mathfrak a}\) sum the primitive local correspondences of odd ideal \(\mathfrak a\) of degree at most two in prime factors, with multiplicity, and \(H_S=I\). Let \(S_t=2^{t/2}U_t(H_{(\pi)}/\sqrt8)\), \(A=\sum_{\mathcal P} H_{\mathfrak l}\). With \(m\gg0,\ (m)=\mathfrak a\), define
\[
 X_{t,\mathfrak a}=\{w\in X(n_tm): w\notin\mathfrak l\mathcal O\ (\mathfrak l\mid\mathfrak a)\}.
\]
Writing \(\rho(w)f(x)=f(R_w^{-1}x)\),
\[
 S_tH_{\mathfrak a}=H_{\mathfrak a}S_t=\tfrac1{48}\sum_{w\in X_{t,\mathfrak a}}\rho(w),\qquad
 A^2=bI+\sum_{(\mathfrak l,\mathfrak q)\in\mathcal P^2}H_{\mathfrak l\mathfrak q}.
 \tag{K1}
\]

*Proof.* For a doubled quaternion \(2w=(z_0,z_1,z_2,z_3)\), membership means
\[
 (z_1-z_3)/\pi,\ (z_2-z_3)/\pi,\ (z_0-z_1-z_2+z_3)/2,\ z_3\in S.
\]
For norm one, writing \(z_i=p_i+\sqrt2 q_i\), \(\sum(p_i^2+2q_i^2)=4\), \(\sum p_i q_i=0\), and all \(p_i\) have the same parity. The cases \(\sum q_i^2=0,1,2\) give respectively \(8+16,0,6\cdot4\) elements, all satisfying the displayed membership conditions in the two nonempty cases. Thus \(|X(1)|=48\). Its rotations are the 24 Cliffords, since \(A_0=(1+i)/\pi,B_0=(1+j)/\pi\) generate the quarter turns about two coordinate axes, hence all determinant-one signed permutations.

At an odd prime use \(S/\mathfrak l^e\), \(e=1,2\). To identify the order with the full matrix ring, choose \(a^2+b^2=-1\) in the residue field by the intersection of two sets of size \((q+1)/2\) in a field of size \(q\). Lift through \(\mathfrak l^2\) by adjusting one nonzero coordinate, since 2 is invertible. Map \(i,j\) to \(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right),\left(\begin{smallmatrix}a&b\\ b&-a\end{smallmatrix}\right)\). The four basis images are independent by \(2(a^2+b^2)\) invertible. In these coordinates a primitive distance-\(e\) right ideal prescribes that both columns belong to a submodule with cyclic quotient of size \(q^e\) in the local column lattice. Equivalently the columns satisfy one surjective linear congruence modulo \(\mathfrak l^e\), up to a unit multiple. At distinct primes combine the congruences. Their integral inverse image \(I\) has index \((Nm)^2\) in \(\mathcal O\), contains \(m\mathcal O\), and every \(w\in I\) has \(m\mid w\bar w\) by the determinant.

Each such \(I\) has a generator of reduced norm \(m\). Indeed with \(M=Nm\) its two-place covolume is \(4M^2\) (F1). The open eight-ball of squared radius \(4\sqrt M\) has volume \((\pi_{\rm circ}^4/24)\,256M^2>2^8\cdot4M^2\), since \(\pi_{\rm circ}=16\arctan(1/5)-4\arctan(1/239)>16(1/5-1/375)-4/239>157/50\) and \((157/50)^4>96\). This volume follows by polar integration of the product of two four-balls. Translating its half-ball modulo \(I\) yields two coincident classes, so some \(0\ne w\in I\) has \(N(w\bar w)\le((|w_1|^2+|w_2|^2)/2)^2<4M\). The positive integer \(N((w\bar w)/m)\) belongs to \(\{1,2\}\) since divisibility of \(a^2-2b^2\) by 3 forces \(3\mid a,b\). In the case 2, the right-handed form of the division in (A1), obtained by conjugation, gives \(w'=w v_j/n_1\in\mathcal O\) of norm-product \(M\). It lies in \(I\), since \(wv_j\in I\) and \(n_1\) is coprime to \(m\). In either case the norm divided by \(m\) is a totally positive unit, hence a unit square. Rescale to norm \(m\). The resulting principal right ideal has index \(M^2\), by the determinant of quaternion multiplication at the two places, hence equals \(I\). Its generators of this norm form one right \(X(1)\)-coset. Conversely the column spans of a numerator primitive at the odd primes have these cyclic quotients, by a unit entry and elementary row and column elimination. Thus each \(H_{\mathfrak a}\) is the \(1/48\)-weighted rotation sum for \(X_{0,\mathfrak a}\).

For a single prime, one step has \(q+1\) choices (residue lines). After two steps a cyclic quotient of length two has one intermediate submodule, while quotient \((S/\mathfrak l)^2\) has \(q+1\). The latter has endpoint the central ideal \(\mathfrak l\mathcal O\). At distinct primes each ordered pair of local conditions has one intermediate of the prescribed first type, by coprimality. Composition of the rotation sums follows by multiplying generators of the intermediate and quotient ideals, with right-unit choices absorbed by the invariant functions. This gives the second identity of (K1), including the repeated-prime backtracks, and \(A\mathbf1=b\mathbf1\).

Let \(T_t=48^{-1}\sum_{u\in X(n_t)}\rho(u)\). Then \(T_0=I\). The three image lines in (A1) give \(T_1=H_{(\pi)}\) on invariant functions. In \(T_1T_t\), correct the central product by \(\epsilon^{-(t\bmod 2)}\) to obtain norm \(n_{t+1}\). The number of first-line choices for an endpoint is one at rank one and three at rank zero. The latter points are exactly \(\pi X(n_{t-1})\) for \(t\ge1\). Hence \(T_1T_t=T_{t+1}+2T_{t-1}\), giving \(T_t=S_t\), \(S_t\mathbf1=(2^{t+1}-1)\mathbf1\) by recurrence.

For a mixed endpoint peel \(t\) factors by (A1)'s division, also for odd \(t\). Multiplying their product by \(\epsilon^{-\lfloor t/2\rfloor}\) gives norm \(n_t\). The remaining factor has norm \(m\) and retains odd primitivity, since the dyadic factor is locally invertible at the odd primes. Conversely all such products are admissible. If \(uv=\tilde u\tilde v\), then \(u^{-1}\tilde u=v\tilde v^{-1}\in n_t^{-1}\mathcal O\cap m^{-1}\mathcal O=\mathcal O\), of norm one. Thus there are exactly 48 factorizations per endpoint, yielding weight \(48/48^2\). Conjugating interchanges the order and preserves all the shells. \(\square\)

[PROVED] Let \(B_{x,h}=\Pi_C\mathbf1_{B(x,h)}\), \(m_h=h^2/4\), \(\ell_x(y)=\sigma(B(x,2r)\cap B(y,r))/m_r\). With weights \(c_S=b\), \(c_{\mathfrak l\mathfrak q}=1\) per ordered pair, set
\[
 K_t(x)=(48b)^{-1}\sum_{\mathfrak a}c_{\mathfrak a}\sum_{w\in X_{t,\mathfrak a}}\ell_x(R_w k),\quad
 f_{y,h}=(I-P_0)AB_{y,h},\quad
 a_t(x)=\frac{\langle f_{x,2r},U_t(H_{(\pi)}/\sqrt8)f_{k,r}\rangle}{\|f_{x,2r}\|\|f_{k,r}\|}.
\]
Under the critical cap hypothesis of (A2), for \(0<d\le1/10\),
\[
 \sup_x K_t(x)\le J^{1+3d/2-5\tau/2+o(1)},\qquad
 \sup_{x\in\mathcal R} a_t(x)\le J^{-1/4+d-5\tau/2+o(1)} .       \tag{A3}
\]

*Proof.* Since \(0\le\ell_x(y)\le\mathbf1_{\{|x-y|\le3r\}}\), apply (A2) with \(M\le4J^{d/2}\) and \(\sum c_{\mathfrak a}/b=1+p^2/b=O(1)\). By (K1), the \(X(1)\)-bi-invariant rotation sums absorb both Clifford averages. Splitting off constants in the inner product gives exactly
\[
 K_t(x)=\frac{\langle AB_{x,2r},S_t AB_{k,r}\rangle}{bm_r}
 =(2N-1)b m_{2r}+\kappa_x\sqrt N\,a_t(x),\qquad
 \kappa_x=\frac{\|f_{x,2r}\|\|f_{k,r}\|}{b m_r}.
\]
Here self-adjointness is conjugation on numerators. The nonnegative rotation sums of \(A^2-bI\) give, for \(h=r,2r\),
\[
 \|f_{y,h}\|^2\ge b\|B_{y,h}\|^2-b^2m_h^2
 \ge b m_h(1/24-bm_h)\gg b m_h .
\]
For the second inequality retain the diagonal pairs in the Clifford average. \(bm_h\ll L^2r^2=o(1)\). Thus \(\kappa_x\gg1\) everywhere. Dropping the nonnegative constant term bounds the upper coefficient. \(\sqrt N=J^{5/4+d/2}\). Subtracting exponents proves (A3). For \(d<5\tau/3\) the saving over \(-1/4-d/2\) is \((5\tau-3d)/2>0\). At equality the \(o(1)\) persists. \(\square\)

[PROVED] Define \(\mathcal R=\{x:|R_wx-x|>4r\ \forall w\in\mathcal O\setminus K,\ N(w\bar w)\le4L^2\}\),
\(D_x(r)=\inf_{0\ne v\in S^3}h(v)(r+|v_1\times x|/|v_1|)\), and \(\mathcal U_t=\mathcal R\cap\{D_x(r)>J^{-1/2-3d/2}\}\). Then
\[
 \sup_xK_t(x)\le J^{1+3d/2-1/512+o(1)},\qquad
 \sup_{\mathcal U_t}a_t\le\sup_{\mathcal R}a_t\le J^{-1/4+d-1/512+o(1)}.
 \tag{X3}
\]
For \(0<d<1/768\) the last bound is \(\le J^{-1/4-d/2}\) eventually. For \(d=1/768\) it is \(\le J^{-1/4-d/2+o(1)}\). Every \(0<\alpha<5/2+1/768\) is a two-round exchange rate.

*Proof.* Apply (A3) to (X1), using \((3/2)/768=1/512\). For the rate take \(\beta=5/2+1/768\), \(M=1\) in (X2). At depth \(k\), \(J=2^{k/\beta}\), the fixed-source cap of radius \(3/J\) has at most \(2^{k/\beta+o(k)}\) numerators. In round one of two the past segment is empty. Inversion sends the success circle \(\{R_z\}G\) to \(G^{-1}\{R_z\}\), a fibre of \(q\mapsto qk\bar q\). This map increases chord distance by at most two by the product formula on unit quaternions. Quaternion conjugation preserves the norm shell. For costs up to \(\lceil\alpha\log_2K_0\rceil\) one has \(k\le\alpha L_\varepsilon+O_\alpha(1)\le\beta L_\varepsilon\) eventually, \(L_\varepsilon=\log_2(1/\varepsilon)\), so \(2\varepsilon\le 3/J\). Apply the entropy proof (R3),(R4) with \(s/4\) replaced by \(1/\beta<1/\alpha\). \(\square\)
