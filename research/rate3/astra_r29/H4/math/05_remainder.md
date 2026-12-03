[CONDITIONAL: Parzanchevski and Sarnak, Super-Golden-Gates for PU(2), (3.10)] For \(s_0=3/8\), \(C=13/32\), \(k\ge6\),
\[
 M_k(s_0)\le N^{1+(k-2)C+o(1)}
     =N^{E_k(s_0)+(5k-18)/32+o(1)},\qquad
 (k,\Delta)=(7,17/32),\quad M_7(s_0)\le N^{97/32+o(1)} .
\tag{1}
\]
*Proof.* Let \(U\) be the projective Clifford group, \(z=\mathbf k\), \(r=N^{-3/8}\). On \(S^2\), with probability measure, take \(f=\sum_{v\in Uz}\mathbf1_{B(v,2r)}\), and lift it to \(U\backslash\mathrm{PU}(2)\) by \(g\mapsto f(gz)\). Write \(T_j\) for the sum of \(\gamma U\)-translations of length \(j\) acting by \(g\mapsto\gamma^{-1}g\), and \(F=\sum_{0\le j\le t,\ j\equiv t(2)}T_j f\). This function descends to \(S^2\). Every parity-ball state is some \(\gamma v\), \(v\in Uz\), so \(F(x)\ge\#(D_t\cap B(x,2r))\). Also \(\overline F=\int F\ll Nr^2\). By (3.10),
\[
 \|F-\overline F\|_2\le
  \sum_{j\le t}(j+1)2^{j/2}\|f-\overline f\|_2\ll(t+1)\sqrt N\,r.
\]
For a layer \(m\le n_c<2m\) with \(m\ge A Nr^2\) and \(A\) sufficiently large, \(F-\overline F\ge m/2\) throughout the disjoint radius-\(r/4\) balls of its centres. Thus \(H(m)m^2\ll(t+1)^2 N\). The smaller layers contribute \(O_k(N(Nr^2)^{k-1})\). Sum the large layers using \(m\le N^{C+o(1)}\) from \(01\,(1)\). \(\square\)

[PROVED] For \(k\ge7\) the unrestricted bounds of \(01\,(2)\) at \(3/8\) give
\[
 \Delta_k=\frac{10k-21}{64},\qquad
 \Delta_k-\frac{k-6}{8}=\frac{2k+27}{64},\qquad
 \underset{k\ge7}{\operatorname{argmin}}\left(\Delta_k-\frac{k-6}{8}\right)=\{7\}.
\]
In particular
\[
\begin{array}{c|c|c|c}
k &\text{upper exponent}&\text{loss over }E_k&\text{excess over }3k/8\\\hline
6&183/64&39/64&39/64\\
7&209/64&49/64&41/64
\end{array}
\]
The moment-root bound at this single scale gives every \(\alpha<64k/(26k+27)\) in two rounds, with supremum \(32/13<81/32<8/3\) over these guarantees. With the checked critical-scale inputs,
\[
 (0,81/32)\subseteq\mathfrak R_2,\qquad
 (0,6000/2399)\subseteq\mathfrak R_{\rm all}.
\]
For the two marked-pair sectors of \(02\,(5)\) at \((\theta,\beta)=(1/3,1/3)\), the restricted seventh moment has upper exponent \(251/96=21/8-1/96\).

*Proof.* Subtract \(E_k=(k+3)/4\) and \(3k/8\) from \((26k+27)/64\). Its quotient by \(k\) exceeds \(3/8\), so \(00\) gives the stated guarantee. Use S4al, main (2), and S4be, rate. For the last assertion sum the marked distinct-pair counts with the remaining five slots free as in \(02\,(4)\). \(\square\)

[PROVED] For \(|v|=1\) in \(\operatorname{Im}\mathbb H\), put \(p_v(w)=wv\bar w/|w|^2\). In each parity ball now choose one signed numerator per projective **word**, and define \(\mathcal A_{5,v}\) by (3) of \(03\), with \(p_v\) in place of \(p\) and ten pairwise distinct words. Write \(U_{t,v}(c)\) for the number of these words satisfying \(p_v(w)\in c\). Then, uniformly in \(v\),
\[
 \sum_{c\in\mathcal C_{s_0}} U_{t,v}(c)^{10}
 \ll N^{13/4}+N^{5/4}\mathcal A_{5,v}.
 \tag{2}
\]
In particular, for \(\delta>0\),
\[
 \sup_v\mathcal A_{5,v}\le N^{5/2-\delta+o(1)}
 \ \Longrightarrow\
 \left(0,\frac83+\frac4{15}\min\{\delta,1/2\}\right)\subseteq\mathfrak R_{\rm all}.
\]
*Proof.* For \(v=b\mathbf k\bar b\), \(x=g\mathbf k\bar g\) with unit \(b,g\), the core plane is \(g\operatorname{span}(1,\mathbf k)\bar b\). Right multiplication by \(b\) proves \(|p_v(w)-x|=2|P_{\Pi^\perp}(w/|w|)|\). The widths, sum-support volume and eight-arc partition in \(03\) therefore apply to the original integral rows uniformly in the plane. Equality of the selected numerators is equality of words, so \(d=1\) in \(03\,(2)\). On the light pieces \(n\le D N^{1/4}\), bounded cap overlap and the trivalent tree count give \(\sum n^{10}\ll N(N^{1/4})^9\). The other pieces give \(O(N^{5/4}\mathcal A_{5,v})\), proving (2). The hypothesis gives \(g_0=3/8-\min\{\delta,1/2\}/10\) as a cap exponent for every \(v\). Every great circle is the fibre \(p_v^{-1}(x)\) of some such map, and a fixed dilation of the cap suffices for the tube. Left prefixes rotate \(x\) and preserve \(v\); the same depth split as in \(00\) therefore applies. The checked all-round Gibbs reduction of S4be gives every rate below \(\beta(g_0)\). \(\square\)

[OPEN] On the common dyadic shell, let \(T_{7,j}^\circ\) count the terms of \(T_7(1/3,1/3)\) outside \(\mathcal L_{1/12}(2)\) occupying exactly \(j\) critical subcaps, assigning each slot to its nearest centre in a fixed \(N^{-2/5}/2\)-separated maximal net with fixed ties. Define \(\mathcal P_h^\circ(F,H_0)\) by restricting \(\mathcal P_h(F,H_0)\) in \(04\) to \(H(p(W))>N^{1/16}\), with \(H(p)\) the denominator height of (L). The strict upper bounds are
\[
\begin{array}{c|l|c}
 &\text{sufficient inequality for some fixed }\delta>0
 &\text{resulting two-round rate supremum lower bound}\\\hline
7 & \max_{1\le j\le7}T^\circ_{7,j}\le N^{21/8-\delta+o(1)}
  & 8/3+(8/21)\min(\delta,1/96)\\
10 &\mathcal P^\circ_5(F_=,N^{1/192})\le N^{5/2-\delta+o(1)}
  & 8/3+(4/15)\min(\delta,1/5)\\
14 &\mathcal P^\circ_7(F_1,N^{1/104})\le N^{4-\delta+o(1)}
  & 8/3+(4/21)\min(\delta,4/7)
\end{array}
\]
The first row is equivalent, with a possibly different positive saving, to \(M_7(3/8)\le N^{21/8-\delta'+o(1)}\). The all-round remainder in (2) is \(\sup_v\mathcal A_{5,v}\le N^{5/2-\delta+o(1)}\).

[PROVED] The numerical layer and supremum inequalities of \(01\,(1)\)–\((2)\) alone cannot give \(\limsup\log_N M_k<3k/8\) for any fixed \(k\ge7\), even after adding the numerical restriction \(H(m)m^2\ll N^{1+o(1)}\) for \(m\ge A N^{1/4}\), \(A>2\). The arithmetic relation-height comparison alone has the same obstruction at every even \(k=2h\ge10\).

*Proof.* Take one bin of size \(\lceil N^{3/8}\rceil\) and \(\lfloor N^{3/4}\rfloor\) bins of size \(\lfloor N^{1/4}\rfloor\). Their total is \(\asymp N\); their two layers have squared-mass sums \(N^{3/4+o(1)}\) and \(N^{5/4+o(1)}\), respectively. They satisfy all the stated scalar bounds, and the first bin contributes \(N^{3k/8+o(1)}\). For the relation-height test apply the strict inequality \(\eta_{\rm exc}(h)<\eta_{\rm box}(h)\) in \(04\). \(\square\)
