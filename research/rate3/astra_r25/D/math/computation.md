[PROVED] **D3.1 (finite minimum).** Let \(R=\mathbb Z[\sqrt2]\), \(x\in S^2\), \(0<e\le1\), \(z=(m,n)\in\mathbb Z^3\oplus\mathbb Z^3\), \(a=m+\sqrt2n\), \(a'=m-\sqrt2n\). Set
\[
 Bz=(ea,a\times x,a'),\qquad
 F(z)=|a'|(e|a|+|a\times x|),\qquad U=1+\sqrt2.
\]
For any \(z_0\ne0\), \(b\ge F(z_0)\), integer \(S\ge1\), and \(W\in M_{9,6}(\mathbb Z)\) with \(\|S^{-1}W-B\|_{\rm op}\le e/1024\),
\[
 D_x(e)=\min_{\substack{0\ne z\in\mathbb Z^6\\|Wz|^2\le 3 S^2b}} F(z).
\]
Indeed \(\|Bz\|^2\ge e^2(|a|^2+|a'|^2)=e^2(2|m|^2+4|n|^2)\). Write \(s=(e^2|a|^2+|a\times x|^2)^{1/2}\), \(h=|a'|\). For \(z\ne0\) choose \(k\in\mathbb Z\) with \(U^{-1}\le U^{2k}s/h\le U\), and denote by \(v\) the coefficient vector of \(U^ka\). Then \(F(v)=F(z)\) and
\[
 \|Bv\|^2=(U^{2k}s/h+U^{-2k}h/s)sh
 \le (U+U^{-1})sh\le2\sqrt2 F(z).
\]
Consequently \(|Wv|^2\le S^2(1+1/1024)^2\,2\sqrt2 F(z)<3S^2 F(z)\). The set of \(v\) in the minimum is finite since \(|Wv|/S\ge (1-1/1024)e|v|\). Every \(z\ne0\) with \(F(z)\le b\) has such a representative. \(\square\)

[PROVED] **D3.2 (intervals).** Put \(S=2^{72}\). For an interval \([l,h]/S\), use outward rounding in \(S^{-1}\mathbb Z\). For \(w\in\prod_i[l_i,h_i]/S\) the bounds for \(|w|\) are
\[
 S^{-1}\left[
 \left\lfloor\sqrt{\sum_i\operatorname{dist}(0,[l_i,h_i])^2}\right\rfloor, 1+\left\lfloor\sqrt{\sum_i\max(l_i^2,h_i^2)}\right\rfloor
 \right].
\]
Given component intervals \([l_{ij},h_{ij}]/S\) for \(B\), take \(W_{ij}=\lfloor(l_{ij}+h_{ij})/2\rfloor\). Then
\[
 \|S^{-1}W-B\|_{\rm op}\le S^{-1}\sum_{ij}(h_{ij}-l_{ij}).
\]
Let \(T\in\mathrm{GL}_6(\mathbb Z)\) be obtained by column swaps and integral column reductions of the basis \(W\) in floating-point LLL. For \(G=T^\top W^\top WT=L\operatorname{diag}(d_i)L^\top\) with \(L\) unit lower triangular, one has the rational decomposition
\[
 v^\top Gv=\sum_{i=1}^6d_i\left(v_i+\sum_{j>i} L_{ji}v_j\right)^2 .
\]
In descending \(i\), let \(p/q=\sum_{j>i}L_{ji}v_j\) with \(q>0\), and let \(h\) be the remaining squared radius. With \(r=\lfloor\sqrt{\lfloor q^2 h/d_i\rfloor}\rfloor\), the admissible integers are exactly
\[
 \left\lceil\frac{-r-p}{q}\right\rceil\le v_i\le\left\lfloor\frac{r-p}{q}\right\rfloor.
\]
Choose \(b=\min_i F^+(Te_i)\), where \([F^-(z),F^+(z)]\) evaluates \(F\) by the displayed norm intervals and outward-rounded arithmetic. Form \(\mathcal V\) by this recursion at radius squared \(3S^2b\), taking one representative modulo sign for each nonzero vector. Under the D3.1 error bound,
\[
 \min_{v\in\mathcal V} F^-(Tv)\le D_x(e)\le
 \min\big(\{b\}\cup\{F^+(Tv):v\in\mathcal V\}\big).
\]
Indeed D3.1 applies to \(z=Tv\), and \(F(z)=F(-z)\). \(\square\)

[NUMERICAL] **D3.3.** For \(N=2^\tau\), \(e=N^{-2/5}\), \(\theta(p,x)=\arccos(p\cdot x)\), set
\[
 c_\tau(x)=\#\{p\in D_\tau:\theta(p,x)\le e\},\quad
 V_\tau=(12N-6)\sin^2(e/2),\quad x=y/|y|,
 \quad y=(\texttt{x},\texttt{y},\texttt{z})_{\mathrm{binary64}}.
\]
The two indexed finite samples, with zero-based indices, are
\[
 \begin{array}{c|c|c|c}
 j & \tau & |X_{\tau,j}| & (y_i)_i\\\hline
 0&12,\ldots,30&1038&
 \texttt{astra\_r21/code/cap\_scan.py}\ :\ \texttt{centres}(e)\\
 1&0,\ldots,30&12&
 \texttt{numerics/caps.c}\ : (\sqrt{1-z_i^2}\cos\phi_i,\sqrt{1-z_i^2}\sin\phi_i,z_i),\
 (z_i,\phi_i)=(\texttt{cz}[i],\texttt{cp}[i])
 \end{array}
\]
with the stored \(y_i\) from \(\texttt{cap\_samples.csv.gz}\) at \(j=0\), \(\tau\in\{12,15,18,21,24,27,30\}\). For \(c_i=c_\tau(x_i)\),
\[
 r_i=1+\#\{c_k:c_k>c_i,\ x_k\in X_{\tau,j}\},\qquad
 \begin{array}{c|c|c}
 \text{table}&\text{indices}&\#\\\hline
 \texttt{cap\_ranks.csv}&(\tau,j,i)&20094\\
 \texttt{rich\_caps.csv}&(\tau,j,i):r_i\le3&244
 \end{array}
\]
The cap counts use B3.1–B3.2 of round 21. At \(r_i\le3\), both counts at \(e\pm2\cdot10^{-13}\) coincide with \(c_i\). With \(S=2^{72}\), the output columns \((l_i,h_i,m_i,n_i)\) satisfy
\[
 \frac{l_i}{S}\le D_{x_i}(e)\le F(m_i,n_i)\le\frac{h_i}{S},
 \qquad \max_i(h_i-l_i)=236,
 \qquad \max_i\#\mathcal V_i=16 .
\]
The two reported ratios are \(c_i/V_\tau\) and \(2^{\tau/5}(l_i+h_i)/(2S)\).
