[PROVED] **D2.3a.** Let \(p\) be uniform on \(D_t\), \(u=|p_3|\), \(M=6w_u\). Then
\[
 D=\frac{E^{\rm diag}}{NJ}=\frac{2-2^{-t}}{6J}\,\mathbb E[M L_J(u,u)].
\]
Indeed \(\Pr(|p_3|=u)=w_u/q_t\). To sample \(|p_3|\), use an integer \(l\) uniform in \([1,2^{t+1}-1]\), \(d=\lfloor\log_2 l\rfloor\), and one of the three coordinate axes uniformly. For the low \(d\) bits of \(l\), successively apply \(HT\) or \(SHT\). In numerator coordinates with the denominator multiplied by \(\sqrt2\) at each step these maps are
\[
 (x,y,z)\longmapsto (\sqrt2 z,-(x+y),x-y)\quad\text{or}\quad
 (x+y,\sqrt2 z,x-y).
\]
In the Matsumoto–Amano normal form each such suffix has exactly one prefix from \(\{I,T\}\) whose length gives parity \(t\), and \(T\) on the left fixes latitude. An independent uniform signed axis gives the right Clifford action. Its sign disappears under folding. For each resulting \(u\), D1.1b–c and D2.1a compute \(M\) by integer factorization.

[PROVED] **D2.3b.** Put \(n=2\lfloor J/2\rfloor\). On a periodic angular mesh of size \(S=2^{\lceil\log_2(64(n+1))\rceil}\) the values of \(P_n,P_{n+1}\) are inverse discrete Fourier transforms of the coefficients in D2.1b. For \(x=\cos\theta\), \(0<x<1\),
\[
 2(L_J(x,x)+1)
 =(n+1)^2\!\left[P_n(x)^2+\left(\frac{P_{n+1}(x)-xP_n(x)}{\sin\theta}\right)^2\right]
 +(n+1)P_{n+1}(x)P_n(x)/x .
\]
This follows from D2.1b and \((1-x^2)P'_n=(n+1)(xP_n-P_{n+1})\). With mesh spacing \(\ell=2\pi/S\), fourteen-node interpolation on the offsets \(-6,\ldots,7\) from the left endpoint of a mesh interval satisfies
\[
 |\widetilde L_J-L_J|\le\|L_J\|_\infty\frac{(7!)^2}{14!}(2n\ell)^{14}.
\]
Indeed the diagonal is a trigonometric polynomial of degree \(2n\). Apply trigonometric Bernstein and the interpolation remainder, extending by reflection across \(0,\pi/2\). More locally, for each \(\theta\) the elementary bound with \(\sup_{|v-\theta|\le7\ell}|(d/dv)^{14}L_J(\cos v,\cos v)|\) also holds. For \(52\le n\le65536\), D2.1d and \(2n\ell\le\pi/16\) give the pre-rounding bound
\[
 \frac{|\widetilde L_J-L_J|}{L_J}\le\frac{16\pi((n+1)(n+2)/2-1)}{n}
 \frac{(7!)^2}{14!}(\pi/16)^{14}<6.08\cdot10^{-8}.
\]

[NUMERICAL] **D2.3c.** In \(\texttt{energy.csv}\), \((U,D,O)=(E_t,E^{\rm diag},E^{\rm off})/(NJ)\), \(O=U-D\). The indicator \(\texttt{D_sampled}=0,1\) selects the complete integer fibre sum or the sample mean in D2.3a, respectively. The latter uses the angular interpolation in D2.3b. For a sample of size \(m\), with observations \(Y_i=(2-2^{-t})M_i\widetilde L_J(u_i,u_i)/(6J)\),
\[
 \widehat D=m^{-1}\sum_iY_i,\quad
 \widehat{\mathrm{se}}(D)=\left(\frac{\sum_i(Y_i-\widehat D)^2}{m(m-1)}\right)^{1/2},\quad
 \widehat{\mathrm{se}}(O)=\widehat{\mathrm{se}}(D).
\]
For the full sum the sampling standard error is zero. The standard error uses independent uniform state draws as its sampling model. The implementation uses SplitMix64 and rejection for bounded integers; the batch seeds are \(202611300001+104729t+r\cdot\mathtt{0x9e3779b97f4a7c15}\pmod {2^{64}}\), \(r=0,\ldots,m/400000-1\). Floating-point and interpolation errors are excluded from this column. In \(\texttt{cross_checks.csv}\), \(\mathrm{pull}=(\widehat D-D_{\rm lat})/\widehat{\mathrm{se}}\).

[PROVED] **D2.4a.** Fix one curve, \(Y\in\{U,D,O\}\), \(x=t\) or \(J\), and a training interval \(T_0\le t\le T_1\). For constant sign \(s=\operatorname{sgn}Y\ne0\), let \(v=\log x,\ w=\log|Y|\), with bars denoting training averages. The fitted model and residuals are
\[
 e=\frac{\sum(v-\bar v)(w-\bar w)}{\sum(v-\bar v)^2},\qquad
 a=s\exp(\bar w-e\bar v),\qquad
 \widehat Y=ax^e,\qquad R=Y-\widehat Y,\qquad r=\log|Y/\widehat Y|.
\]
The normal equations minimize \(\sum_{T_0\le t\le T_1}r^2\). For any finite set \(S\), \(\operatorname{RMSE}_S(r)=(|S|^{-1}\sum_{t\in S}r_t^2)^{1/2}\), and likewise for \(R\).

[NUMERICAL] **D2.4b.**
\[
 \mathcal T_\kappa=\{t\in\mathbb Z:12\le t\le60,\ \kappa t\le16\},
 \quad\kappa\in\{1/5,1/4,3/10,1/3,2/5\},
 \quad T=\max\mathcal T_\kappa ,
\]
\[
 (T_0,T_1)\in\{(12,T-1),(24,T-1),(12,30)\},\qquad
 S_{\rm holdout}=\{t\in\mathcal T_\kappa:t>T_1\},\qquad
 (s_U,s_D,s_O)=(+1,+1,-1).
\]
The estimates in \(\texttt{fits.csv}\) and \(\texttt{residuals.csv}\) use unweighted observations. In \(\texttt{fibre_sample.csv},\texttt{fibre_deep.csv}\) the sample sizes for \(12\le t\le40,\ 41\le t\le60\) are \(400000,4800000\), respectively, with batch size \(400000\).

[NUMERICAL] **D2.1e.** \(J=2^{t/3}\).
\[
\begin{array}{r|r|r|r|r}
 t& U_{\rm reference}&U_{\rm spectral}&U_{\rm latitude}&U_{\rm spectral}-U_{\rm latitude}\\\hline
 12&0.914&0.9143668312&0.9143668312& 1.51\,10^{-14}\\
 15&2.368&2.3677221848&2.3677221848& 8.70\,10^{-14}\\
 18&2.646&2.6464908651&2.6464908651& 1.09\,10^{-13}\\
 21&3.367&3.3670698586&3.3670698586&-6.59\,10^{-13}\\
 24&5.874&5.8736988668&5.8736988668& 6.92\,10^{-13}\\
 27&8.05 &8.0488642306&8.0488642306& 6.45\,10^{-13}\\
 30&11.30&11.2981729982&11.2981729982&3.16\,10^{-11}
\end{array}
\]

[NUMERICAL] **D2.3d.**
\[
\begin{array}{c|r|r|r}
(t,\kappa)&\#&\max|U_{\rm spectral}-U_{\rm latitude}|&
\max|\widehat D-D_{\rm latitude}|/\widehat{\mathrm{se}}(D)\\\hline
12\le t\le40,\ \kappa\in\{1/5,1/4,3/10,1/3,2/5\}&145&<8.186\cdot10^{-10}&<2.370333
\end{array}
\]
