[PROVED] For a vertex \(P_m\) at depth \(m\ge1\) set
\[
 Z_m(P_m,v,r)=\#\{b\in\mathcal W_{2m}:P_m\in[o,bo],\ |bv-v|\le r\}.
\]
Let \(\sigma\) be probability area on \(S^2\) and \(\nu_t\) the uniform law on depth-\(t\) vertices. Uniformly in \(P_m,\ 0<r\le1\),
\[
 2^m r^2\ll\int Z_m(P_m,v,r)\,d\sigma(v)
 \le 2^{o(m)}(1+2^m r^2)\qquad (\log(2/r)=O(m)).                 \tag{10}
\]
For fixed \(D>0\), \(5/16<c\le3/8,\ r=D2^{-ct},\ N=2^t\), and \(0<\eta<2c-5/8\), put \(B(p,v)=\sum_{s=0}^t M_{t,s}(p,v,r)\). Then
\[
 \max\left\{\sup_{|p|=t}\sigma\{v:B(p,v)>N^{3/8-\eta}\},
             \ \nu_t\{p:B(p,z)>N^{3/8-\eta}\}\right\}
 \le N^{-(2c-5/8-\eta)+o(1)}.                                    \tag{11}
\]

*Proof.* For a projective quaternion ball of radius \(y\le2\), a length-\(m\) suffix numerator has two specified coordinates in intervals of lengths \(O(Ry)\) at the first place and \(O(R')\) at the second, with two sign choices. Integral norm spacing in \(\tfrac12 A\) gives \(O(1+2^{m/2}y)\) choices per coordinate. The other pair is on an affine plane section of the fixed norm sphere; apply E5. Thus any such ball contains at most \(2^{o(m)}(1+2^m y^2)\) suffixes. The same bound holds through a prescribed midpoint by inverse left multiplication. For a rotation with half-angle sine \(h\), \(|bv-v|=2h\sin\angle(v,\mathrm{axis}(b))\). The area of the accepted axes is \(O(\min(1,r^2/h^2))\) and is \(\gg r^2\). Projective distance to the identity is comparable to \(h\). Use the ball of radius \(O(r)\), then the annuli \(2^j r<h\le 2^{j+1}r\), up to \(h=1\). This gives the upper bound with a factor \(O(1+\log(2/r))\); the sector has exactly \(24\cdot2^m\) words by branching. This proves (10).

For \(B\), summing the same upper bounds over \(m\le t\) costs \(2^{o(t)}(1+Nr^2)\), allowing \(O(t+1)\) annuli even when \(m\ll t\). At \(v=z\), in the full \(2s\)-shell the two transverse numerator coordinates lie in intervals of lengths \(O(2^{s/2}r),O(2^{s/2})\) at the two places. By the same spacing and E5 the full return count is \(\le 2^{o(s)}(1+2^{2s}r^2)\). Each returning word has a unique midpoint, which equals \(p_s\) with probability \((3\cdot2^{s-1})^{-1}\). Sum over \(s\ge1\) and add the bounded root contribution. Both means are \(\le N^{1-2c+o(1)}\); division by the threshold gives (11). \(\square\)

[PROVED] For fixed \(D>0\), \(r=D2^{-3t/8},\ s\le t\), uniformly in \(p,v\), the sector words with \(|bv-v|\le r\) and \(h(b)\le N^{-(1/12+\delta)}\) contribute at most \(N^{3/8-3\delta/4+o(1)}\) for \(0<\delta<1/128\), including the sum over \(s\).

*Proof.* The unit lifts are in the tube about \(\operatorname{span}(1,v)\) with phase in arcs of total length \(O(N^{-1/12-\delta})\) about \(\pm1\). Strip the midpoint prefix, then the first \(s-j\) gates of the suffix, \(j=\min(s,\lfloor15t/16\rfloor)\). This costs \(O(2^{s-j})\) translates and rotates the core and arcs together. At depth \(j\), \(r\ll_D 2^{-2j/5}\). The checked S4be fourth moment on all great circles and Hölder give the bound
\[
 2^{s-j+j/10+o(t)}(1+N^{-1/12-\delta}2^{2j/5})^{3/4}.
\]
The first term after expanding the power costs at most \(2^{5t/32+o(t)}\); the second costs at most \(2^{7t/16+o(t)} N^{-1/16-3\delta/4}\), by maximizing \(s-3j/5\) over \(s\le t\). \(\square\)

[PROVED] Let \(\mu_t\) be either pole control of checked S4ga, in state-count normalization, and \(8\mid t\). For \(r=2^{-3t/8}\),
\[
 \mu_t(B(z,r))\ge
 \begin{cases}
 N^{1/2}&(\widetilde A=2I),\\
 1+3aN^{1/2}/(t+3)&(\rho_t,\ 0<a<1).
 \end{cases}
 \qquad
 \sum_{j=0}^t\#\{w\in\mathcal W_j:|wz-z|\le r\}\le N^{1/4+o(1)} .
\]

*Proof.* The first bounds are the checked pole atoms. For the second, the two transverse quaternion coordinates at depth \(j\) give \(O((1+2^{j/2}r)^2)\) pairs by norm spacing, with E5 on each joint fibre. Sum over \(j\). \(\square\)
