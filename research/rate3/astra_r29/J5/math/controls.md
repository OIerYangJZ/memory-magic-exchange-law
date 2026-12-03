[PROVED] Let \(K=\mathbb Q(\sqrt2), O=\mathbb Z[\sqrt2],\ \tau(\sqrt2)=-\sqrt2,\ s=4n_j,\ N=2^j\). For \(z_i\in\mathbb H(O),\ z_i\bar z_i=s,\ y_i=q_i z_i,\ q_i\in\mathbb H(\mathbb Q),\ q_i\bar q_i=1\), define
\[
 B_{ij}(y)=\overline{\tau(y_i)}\,y_j,\qquad
 U=\{\pm1,\pm\mathbf i,\pm\mathbf j,\pm\mathbf k\}
    \cup\{(\pm1\pm\mathbf i\pm\mathbf j\pm\mathbf k)/2\}.
\]
Then
\[
 B_{ii}(y)=B_{ii}(z),\quad y_i\in\mathbb H(O[1/2])\iff q_i\in U,\qquad
 B_{ij}(y)\in\mathbb H(O[1/2])\ \Longleftrightarrow\ q_j\in q_iU.       \tag{1}
\]
In particular the I1 rational twists with \(q_j\notin q_1U\) violate the pair integrality necessary to (1) of inverse.md. When \(4\mid j,\ j\ge4\), the rational doubled shell has exactly \(24\) integral-coordinate points before imposing the order restriction. Thus the H2 rational arrays with \(\asymp N^{3/8}\) distinct points violate the integral rational-four-flat bound.

*Proof.* The element \(z_i\) and the outer factors in \(B_{ij}(y)=\overline{\tau z_i}\,\bar q_iq_j z_j\) are units in \(\mathbb H(O[1/2])\) since \(s\tau s=16N\). The intersection \(\mathbb Q\cap O[1/2]=\mathbb Z[1/2]\). For a rational dyadic quaternion unit take the smallest denominator \(2^a\). A sum of four integer squares equal to \(4^a,\ a\ge2\), forces all entries even: modulo four there are zero or four odd entries; four odd squares sum to four modulo eight. At \(a=0,1\) the primitive possibilities give precisely \(U\), proving (1). For \(4\mid j\), \(\sqrt{s}=2\cdot2^{j/4}\) is an even power-of-two multiple of \(1\). Rational coordinates in \(O\) are integers, so all integral possibilities are \(\sqrt{s}\,U\), and every member has the required norm and integer coordinates. The arrays have rational coordinates at this same shell after doubling. \(\square\)

[PROVED] On \(8\mid j\), for a positive lift of either control at the pole \(\mathbf k\), the mass supported in the rational four-flat
\[
 L=\{X_{\mathbf i}=X_{\mathbf j}=Y_{\mathbf i}=Y_{\mathbf j}=0\}
\]
in a shell-coordinate realization is respectively \(\ge c_0\sqrt N\) and \(\ge c_0(1+3b_0\sqrt N/(j+3))\), \(0<b_0<1\), up to the fixed signed-lift convention. In particular the integral plane-occupancy premise of restriction (2) fails for both controls.

*Proof.* The pole fibre has physical \(\mathbf i,\mathbf j\) coordinates zero. In \(K\)-coordinates, rational independence of \(1,\sqrt2\) gives the four displayed rational equations. Even without an arithmetic realization, every phase lift is in the single physical plane \(\langle1,\mathbf k\rangle\). The given atom masses in F3, 09_rate, exceed \(N^{13/64+o(1)}\) and the E5 allowance \(N^{o(1)}\). \(\square\)
