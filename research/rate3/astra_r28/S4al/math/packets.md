[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(a=2/5\), \(e=N^{-a}\). Use the signed fixed-norm numerators of D0.3, doubled to \(w\in O^4\), \(S(w)=w\cdot w-4n_t=0\), with radii \(R,R'\asymp N^{1/4}\) at the two embeddings. Put
\[
 d\ge2,\qquad 0<\eta<\eta_d:=\frac{d-1}{20(d+2)},\qquad B=eN^\eta .
\]
Over any cap of chordal radius \(e\), in any phase interval of length \(O(B)\), the packet \(J\) satisfies
\[
 w\in J\quad\Longrightarrow\quad S(w)=G(w)=0,
 \qquad G\in K[w_1,w_2,w_3,w_4]_{\le d},\quad S\nmid G
 \tag{1}
\]
for all sufficiently large \(N\), uniformly in the cap and phase.

*Proof.* In unit first-place coordinates use a real orthonormal frame of the Hopf core at the phase midpoint, with coordinates \((1-U,X,Y,Z)\). The transverse distance is at most \(e/2\) by the Hopf identity. Thus
\[
 |X|\ll B,\quad |Y|+|Z|\ll e,\quad |U|\ll B^2,
 \qquad X^2=2U-U^2-Y^2-Z^2 .
\]
Modulo the sphere a filtered basis is
\(X^iY^jZ^kU^l\), \(i\le1\), \(i+j+k+l\le d\).
Division by the monic relation in \(X\) proves spanning and independence. In the unrotated frame use ordinary monomials with one squared coordinate omitted (exponent at most one). In unit coordinates the transition matrix and its inverse are bounded in terms of \(d\), by orthogonal substitution, translation and monic reduction. For the first basis let \(I=\sum i\), \(L=\sum j=\sum k=\sum l\). Counting triples of nonnegative indices of bounded sum gives
\[
 I={d+2\choose3},\qquad L={d+3\choose4}+{d+2\choose4}
 =\frac{d+1}{2} I .
\]
The total ordinary degree is \(3L+I\) for either basis. Take any square full-column determinant \(D\) of ordinary monomial evaluations at integral rows of the packet. Extract the radius factors column by column before changing unit bases. Bound the conjugate unit determinant by a constant. Then
\[
 |\mathrm N_{K/\mathbb Q}D|\ll_d (RR')^{3L+I} B^{2L+I}e^{2L}
 \ll_d N^{(I-L)/10+(2L+I)\eta}=o(1).
\]
The norm is integral. Rank deficiency over \(K\), also when the number of rows is smaller than the number of columns, proves (1). \(\square\)

[PROVED] For the packets in (1) there are at most \(d\) affine hyperplanes \(H_{J,i}\) such that
\[
 \#\left(J\setminus\bigcup_i H_{J,i}\right)\le N^{3\eta/4+o(1)}
 \tag{2}
\]
uniformly for each fixed \(d,\eta\).

*Proof.* Affine rank at most three gives one hyperplane. Otherwise take \(w_0\in J\). For differences \(w-w_0\) the widths at the first place in the indicated frame are
\(O(RB^2),O(RB),O(Re),O(Re)\), and those at the second place are \(O(R')\). On the Minkowski lattice of forms \(l\in O^4\), multiply the first-place coordinates in this frame by \(RB^2,RB,Re,Re\), respectively, and the second-place coordinates by \(R'\). The covolume is
\[
 (2\sqrt2)^4R^4(R')^4 B^3 e^2\asymp N^{3\eta}.
\]
Let \(\mu_i\) be the eight real successive Euclidean minima in increasing order. Take coordinates orthonormal and adapted to a flag of independent minimal vectors. Dividing coordinate \(i\) by \(\mu_i\) gives a lattice of minimum at least one: a vector whose last nonzero coordinate is \(i\) had norm at least \(\mu_i\). Disjoint open balls of radius \(1/2\) give \(\prod_i\mu_i\ll N^{3\eta}\). The first \(2i-1\) independent vectors have \(K\)-rank at least \(i\). Thus four independent integral forms can be chosen successively with scaled lengths \(\lambda_i\le\mu_{2i-1}\), \(\prod_i\lambda_i^2\ll N^{3\eta}\). The pairings of each form with differences are in \(O\), and bounded at both places by \(C\lambda_i\). Some pairing is nonzero by full affine rank, so \(\lambda_i\gg1\).

Take integral coordinates \(z_i=l_i(w-w_0)\), ordering the forms so both-place size bounds \(H_i\asymp\max(2,\lambda_i)\) are nonincreasing. Write \(t_i=2\log_N H_i\), \(u=t_2, v=t_3, s=t_4\). Then
\[
 T=2u+v+s\le\sum_{i=1}^4t_i\le 3\eta+o(1).
\]
The map is invertible over \(K\). The new sphere is a nonsingular projective quadric \(Q\) with totally positive definite affine quadratic part at both real places. Its coefficients, after clearing denominators, have both-place height \(N^{O(1)}\): the integral forms have this bound by the displayed widths, and the inverse of their matrix is its adjugate divided by its nonzero determinant. A real affine two-plane in the new coordinates contains \(N^{o(1)}\) packet points by E5 after pulling back and undoing the doubling.

Apply the divisor decomposition of \(\texttt{algebra.md}\) to (1) on \(Q\). The hyperplane components meeting the packet in affine rank three are defined over \(K\) by their points; any other hyperplane component gives an affine plane or smaller for its real points of affine rank at most two. There are at most \(d\) hyperplane components. Nonstable higher components and the proper sections from coefficient interpolation contribute bounded-degree curve unions. Their count is \(N^{u/4+o(1)}\) by (B) of \(\texttt{algebra.md}\) and E5. For a remaining geometrically integral component \(V\) of degree \(m=2j\ge4\), interpolation supplies an integral equation of degree \(j\), of coefficient height \(N^{O_d(1)}\), independent modulo \(Q\); it generates the divisor since its degree is \(j\).

For \(m=4\), (2) of \(\texttt{global.md}\), with growth parameter \(N\), gives exponent
\[
 (u+s)/2\le T/4 .
\]
For \(m\ge6\), hypotheses (7) of \(\texttt{global.md}\) hold by \(\texttt{reduction.md}\). Its estimate (8), and separately slicing at the \(O(N^s)\) values of \(z_4\) and applying (B) and E5 to the bounded-degree curves, give exponent at most
\[
 \min\!\left(s+\frac u4,\,
 \max\!\left\{\frac{u+v}{\sqrt m},\frac{u+v}{2\sqrt m}+\frac u4\right\}\right)+o(1).
\]
Here \(2(u+v)/\sqrt m+u\le T\). If \(s+u/4>T/4\), then \(3s>u+v\) and
\[
 T> (7u+4v)/3\ \ge\ 4(u+v)/\sqrt6
\]
by \(u\ge v\ge0\). Thus all component counts have exponent at most \(T/4+o(1)\), proving (2). \(\square\)
