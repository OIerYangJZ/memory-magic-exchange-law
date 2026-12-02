[PROVED] \(\displaystyle K=\mathbf Q(s),\quad s=\sqrt2,\quad R=\mathbf Z[s],\quad
\mathcal O=R+R(1+i)/s+R(1+j)/s+R(1+i+j+k)/2.\)
For \(2w=u+vi+yj+zk,\ u,v,y,z\in R\),
\[
w\in\mathcal O\iff
\left((u-v-y+z)/2,\ (v-z)/s,\ (y-z)/s,\ z\right)\in R^4
\]
by expansion in the displayed basis. For \(n=n_a+n_bs\gg0\), set
\[
X(n)=\{w\in\mathcal O:\operatorname{nrd}w=n\}/\{\pm1\},\qquad M=N_{K/\mathbf Q}n .
\]
Writing \(2w_j=A_j+B_js\), \(0\le j\le3\), gives
\[
\sum_{j=0}^3(A_j^2+2B_j^2,\,2A_jB_j)=4(n_a,n_b).
\]
Hence \(|B_j|\le\lfloor\sqrt{2n_a}\rfloor,\quad
|A_j|\le\lfloor\sqrt{4n_a-2B_j^2}\rfloor\).
Joining the \((j=0,1)\) sums to their \((j=2,3)\) complements and retaining the indicated congruences and one sign enumerates \(X(n)\).

[PROVED] For \(h\in\mathbf Z^3\setminus\{0\},\ x=h/|h|,\ I_w=2\operatorname{Im}w,\ g_w x=w x w^{-1}\) in the first real embedding,
\[
|g_w x-x|^2=\frac{|wx-xw|^2}{n}
=\frac{|I_w\times h|^2}{n|h|^2}.
\]
Put \(Y(n,h,r)=\{w\in X(n):|I_w\times h|^2\le r^2 n|h|^2\}\), \(k(n,h,r)=\dim_K\langle I_w:w\in Y(n,h,r)\rangle_K\).
Then \(k(n,h,r)\le1\iff [w,w']=0\) for all \(w,w'\in Y(n,h,r)\), since \([w,w']=\tfrac12 I_w\times I_{w'}\).

[PROVED] For \(n=6+3s,\ M=18,\ h=(1,2,3)\), let
\[
2w=(3+s,1,1+s,1+2s),\qquad 2v=(2,s,2+s,2+2s).
\]
Both satisfy the order congruences and \(\operatorname{nrd}w=\operatorname{nrd}v=n\).
Moreover
\[
 I_w\times I_v=(-s,2-s,0),\qquad
 |I_w\times h|^2=|I_v\times h|^2=18-12s,
\quad \frac{18-12s}{14(6+3s)}<\frac{1}{81}=\left(\frac2M\right)^2
\]
since \(1014s>1374\). Hence \(k(n,h,2/M)\ge2\).

[NUMERICAL] \(\displaystyle
\mathcal T=\{0,\ldots,6\},\quad \ell\in\{1,3,5\},\quad h\in\{(0,0,1),(1,1,1),(1,2,3),(1,2,5)\},\)
\[
n=\ell 2^{\lfloor t/2\rfloor}(2+s)^{t\bmod2},\quad M=2^t\ell^2,\qquad
r\in\left\{0,\frac1{8M},\frac1{2M},\frac1M,\frac2M,\frac{1}{\lceil 2^{2t/5}\rceil},\frac14,\frac12\right\}.
\]
\[
\begin{aligned}
\mathcal D&=\{(t,\ell,n_a,n_b,M,h_1,h_2,h_3,\operatorname{num}r,\operatorname{den}r,|X(n)|,|Y(n,h,r)|,k(n,h,r))\},\\
|\mathcal D|&=596,\qquad |\mathcal D_{8Mr\le1}|=168,\qquad
\max_{\mathcal D_{8Mr\le1}}k=1,\quad \max_{\mathcal D_{8Mr\le1}}|Y|=8,\\
|X(n)|&=24(2^{t+1}-1)
\begin{cases}1&\ell=1,\\1+\ell^2&\ell=3,5.\end{cases}
\end{aligned}
\]
With \(\mathcal G_t=\bigcup_{i=0}^{\lfloor t/2\rfloor}\{g:\ell_T(g)=t-2i\}\) from \(\texttt{check\_midpoints.shells}\),
\[
|\mathcal D_{\ell=1,\,t\le4}|=120,\qquad
\max_{\mathcal D_{\ell=1,\,t\le4}}\left|\,|Y(n,h,r)|-
\sum_{g\in\mathcal G_t}{\bf1}_{\,2(|h|^2-h^\top g h)\le r^2|h|^2}\right|=0.
\]

[PROVED] Let \(z=k,\ \pi_\pm=3\pm s,\ H_m=24^{-1}\sum_{w\in X(m)}(g_w)_*,\
A=H_{\pi_+}+H_{\pi_-},\ n_t=2^{\lfloor t/2\rfloor}(2+s)^{t\bmod2}\).
For the dyadic measure \(\mu_t=24^{-1}\sum_{g\in\mathcal G_t}\delta_{gz}\),
\[
\mu_t(\{z\})=\tfrac16,\qquad (A\mu_t)(\{z\})=0\qquad(t\ge0).
\]
Indeed the four representatives of \(z\) give the first equality (D1.1a).
Represent each \(g\in\mathcal G_t\) by a numerator of norm \(n_t\), multiplying a numerator of minimal cost \(t-2j\) by \(s^j\).
A return in \(H_{\pi_\pm}\mu_t\) gives a quaternion of norm \(n_t\pi_\pm\) commuting with \(k\), hence in \(K(k)\).
The primes \((\pi_\pm)\) have residue field \(\mathbf F_7\), and \(X^2+1\) is irreducible there. Thus both primes are inert in \(K(k)/K\). Each valuation of a relative norm there is even, whereas \(v_{(\pi_\pm)}(n_t\pi_\pm)=1\).

[NUMERICAL] Set \(Q=H_{n_t},\ S_{\pm,2}=24^{-1}\sum_{w\in X(\pi_\pm^2)\setminus\pi_\pm X(1)}(g_w)_*\).
For \(t=0,1,2\), as finite weighted sums of projective rotations,
\[
\begin{aligned}
 H_{\pi_\pm}Q&=QH_{\pi_\pm}=H_{n_t\pi_\pm},\\
 H_{\pi_\pm}^2 Q&=8Q+S_{\pm,2}Q,\qquad H_{\pi_\pm}H_{\pi_\mp}Q=H_7Q=H_{7n_t},\\
 A^2Q&=16Q+S_{+,2}Q+S_{-,2}Q+2H_7Q .
\end{aligned}
\]
For \(B=\{v\in S^2:\lVert v-h/\lVert h\rVert\rVert\le r\}\), \(c_B(F)=24(F\delta_z)(B)\), the columns after \((t,h_1,h_2,h_3,\operatorname{num}r,\operatorname{den}r)\) in \(\texttt{odd\_amplifier.csv}\) are
\[
\big(c_B(Q),c_B(AQ),c_B(A^2Q),c_B(S_{+,2}Q),c_B(S_{-,2}Q),c_B(H_7Q)\big),
\quad h\in\{(0,0,1),(1,2,2),(2,3,6)\},\quad r\in\{0,1/8,1/4,1/2\}.
\]
\[
\max_{t,h,r}\left|c_B(A^2Q)-16c_B(Q)-c_B(S_{+,2}Q)-c_B(S_{-,2}Q)-2c_B(H_7Q)\right|=0 .
\]
