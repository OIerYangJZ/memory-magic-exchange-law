[PROVED] For \(n\in S\) totally positive, \(V=N_{K/\mathbb Q}n\), let \(X(n)=\{w\in\mathcal O:w\bar w=n\}\), \(R_w z=w_1 z w_1^{-1}\), \(z=k=ij\). For \(h>0\) put \(C(n,h)=\sup_{x\in\mathbb S^2}\#\{w\in X(n):|R_wk-x|\le h\}\). Then uniformly
\[
 C(n,V^{-2/5})\le V^{2/5-1/1280+o(1)}.                         \tag{X1}
\]

*Proof.* Multiplying by a power of \(1+\sqrt2\) balances both radii, preserves integrality in both directions and preserves rotations, hence \(R=\sqrt{n_1}\asymp V^{1/4}\). For \(x=gk\bar g\), \(q=w_1/R\), \(\Pi=g\operatorname{span}(1,k)\),
\[
 |R_w k-x|=|(\bar g q)k-k(\bar g q)|=2|P_{\Pi^\perp}q| .
\]
Doubling injects the shell into \(\{v\in S^4:v\cdot v=4n\}\). For fixed \(0<\eta<1/80\) use packets of length \(V^{-2/5+\eta}\asymp R^{-8/5+\xi}\), \(\xi=4\eta\). Equation (Q) has norm exponent \(-1/5+16\eta<0\) in base \(V\). On the cardinality alternative, (P) with (C') at variable degree gives \(V^{15\eta/16+o(1)}\) per packet. On the hyperplane alternative apply (S) with \(\delta=\xi/16\). It applies also to the doubled integral shell by (L5),(M). The two totals are \(V^{2/5-\eta/16+o(1)}\). Take the infimum over the fixed \(\eta\)'s after the uniform limsup. \(\square\)

[PROVED] Set \(\pi=\sqrt2,\ \epsilon=1+\pi,\ A=(1+i)/\pi,\ B=(1+j)/\pi,\ D=AB,\ n_t=\pi^t\epsilon^{t\bmod2}\). Then for \(t\ge h\ge0\), \(h\) even, and \(m\in S\) totally positive,
\[
 \mathcal O/\pi\mathcal O\simeq M_2(\mathbb F_2),\quad
 X(n_tm)\subseteq X(n_h)X(n_{t-h}m),\quad \#X(n_h)\ll2^h .
 \tag{A1}
\]

*Proof.* The \(S\)-basis is \(1,A,B,D\), with
\[
 A^2=\pi A-1,\quad B^2=\pi B-1,\quad BA=-AB+\pi(A+B)-1.
\]
Modulo \(\pi\), set \(a=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\), \(b=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)\). Then \(a^2=b^2=I,\ ba+ab=I\), and \(I,a,b,ab\) are independent since \(a+I,b+I\) give the two off-diagonal units, \((a+I)(b+I)\) a diagonal unit. The relations reduce all words to four basis elements. The involution is the adjugate, since \(\bar A=\pi-A,\bar B=\pi-B\) and adjugation reverses products. Thus reduced norm is determinant in the residue algebra.

Put \(v_j=D^j(1+A)\), \(0\le j<3\). Their norms are \(2+\pi=n_1=\pi\epsilon\). The nonzero matrix \(1+a\) has rank one, and \(ab\) has characteristic polynomial \(T^2+T+1\), so the image lines of the three \([v_j]\) exhaust \(\mathbb P^1(\mathbb F_2)\). If \(\pi\mid w\bar w\), select a line containing \(\operatorname{im}[w]\), including any line when \([w]=0\). Since \(\ker\operatorname{adj}[v_j]=\operatorname{im}[v_j]\), one has \(\bar v_j w\in\pi\mathcal O=n_1\mathcal O\), hence \(v_j^{-1}w\in\mathcal O\). After \(l<h\) divisions the norm has \(\pi\)-valuation \(\ge t-l\ge1\). With \(P=v_{j_1}\cdots v_{j_h}\), take \(u=\epsilon^{-h/2}P\). Its norm is \(n_h\) and its integral quotient has norm \(n_{t-h}m\).

For \(w\in X(n_h)\) write \(w=\pi^l w_0\) at its maximal central content, \(s=h-2l\ge0\), so \([w_0]\ne0\), \(w_0\bar w_0=n_s\). After \(s\) divisions its last factor has norm \(\epsilon^{-2\lfloor s/2\rfloor}\), with \(O(1)\) possibilities by finiteness of \(X(1)\) in the product of unit spheres. A representation of \(w_0\) must have nonzero reduction of every partial product. Each nonempty partial product has rank one. Of the three next image lines exactly two differ from its kernel. Hence at most \(3\cdot2^{s-1}\) possible words for \(s>0\), one for \(s=0\). Summing \(O(2^{h-2l})\) gives (A1). \(\square\)

[PROVED] Let \(N=2^t=J^{5/2+d},\ r=J^{-1},\ L=J^{d/4},\ 0<d\le1/10\) be as in the amplifier, \(T(a)=|N_{K/\mathbb Q}a|,\ M=T(m)\le4J^{d/2}\). For any fixed \(0<\tau<2/5\), suppose the shells \(a=n_jm\), \(j\ge0\), satisfy the uniform critical cap estimate \(C(a,T(a)^{-2/5})\le T(a)^{2/5-\tau+o(1)}\). Then
\[
 C(n_tm,3r)\ll M J^{1+d-5\tau/2+o(1)}.                          \tag{A2}
\]

*Proof.* Set \(H=3^{5/2}NMJ^{-5/2}\), \(h=2\lceil(\log_2H)/2\rceil\). Then \(H\le2^h<4H\). \(H\ge1\) and \(4H<2^t\) eventually since \(M\le4J^{d/2}\). With \(a=n_{t-h}m\) one has
\[
 3^{-5/2}J^{5/2}/4<T(a)=NM/2^h\le3^{-5/2}J^{5/2},\qquad 3r\le T(a)^{-2/5}.
\]
Write \(w=uv\) by (A1). For fixed \(u\), \(R_v k\) lies in the cap about \(R_u^{-1}x\), with the same radius. Summing the hypothesized bound over \(O(2^h)=O(MJ^d)\) choices proves (A2). If the hypothesis is given only for balanced generators, multiplication by unit squares balances \(a\), taking its shell bijectively to one with the same rotations. \(\square\)

[PROVED] With the preceding parameters and \(\tau=1/1280\), including imprimitive points,
\[
 C(n_tm,3r)\le J^{o(1)}\min\{J^{-2}(NM)^{6/5-1/1280},\ M J^{1+d-1/512}\}.
 \tag{X2}
\]
The first bound gives \(J^{1+o(1)}\) for \(d\le1/921\). The second gives it for \(d\le1/768\).

*Proof.* In a chord cap of radius \(3r\) choose a maximal \(e=(NM)^{-2/5}\)-separated set. Its \(e/2\)-caps have disjoint interiors inside a \((3r+e/2)\)-cap. The uniform-area mass of a chord-\(u\) cap is \(u^2/4\) for \(0\le u\le2\), by integrating the axial coordinate from \(1-u^2/2\) to \(1\). Hence \(O((r/e)^2)\) critical caps suffice since \(e\le r\). Apply (X1) and then independently (A2). With \(M\le4J^{d/2}\), the two exponents are at most
\[
 1-1/512+(921/512)d,\qquad 1-1/512+3d/2
\]
up to \(o(1)\), since \(5\tau/2=1/512\) and \(9/5-3/2560=921/512\). \(\square\)
