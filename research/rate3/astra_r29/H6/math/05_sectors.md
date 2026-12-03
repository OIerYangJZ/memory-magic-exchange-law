[PROVED] In the notation of (1) of \(01\_\mathrm{tree}\), let \(\nu_{-1}=0,\ \nu_j=Q_j\) for \(j\ge0\), and for Borel \(E\subset G\) let
\[
 P_{m,n}(E)=\int_G \nu_n(a^{-1}E)\,d\nu_m(a).
\]
For \(m,n\ge1,\ t=m+n\),
\[
 \nu_t(E)=P_{m,n}(E)-2P_{m-1,n-1}(E)\ge0.                        \tag{1}
\]
In particular, with \(r=2^{-3t/8}\), \(m=n=t/2\), \(E=T_r(H)\),
\[
 0\le \frac{P_{m,m}(E)}{P_{m-1,m-1}(E)}-2
       \le 2^{-t/4+o(t)}\qquad(2\mid t,\ t\longrightarrow\infty).
 \tag{2}
\]
For \(m,n\ge1,\ t=m+n,\ r=2^{-3t/8},\ E=T_r(AHB)\) and \(k(A)+k(B)\le \lambda t\), \(0\le\lambda<1/8\),
\[
 0\le P_{m,n}(E)-2P_{m-1,n-1}(E)\le 2^{(1/4+\lambda)t+o(t)}
       \quad(m+n=t).
 \tag{3}
\]

*Proof.* In the convolution algebra with identity \(S_0\) on \(U\)-bi-invariant measures, \(\nu_j\) obeys the recurrence in \(01\_\mathrm{tree}\), with \(\nu_1=S_1,\ \nu_0=S_0\). In particular the \(\nu_j\) commute. For \(1\le m\le n\),
\[
 \nu_m*\nu_n-2\nu_{m-1}*\nu_{n-1}
 =\nu_{m-1}*\nu_{n+1}-2\nu_{m-2}*\nu_n
 =\cdots=\nu_{m+n}.
\]
This proves (1). The bound on \(\nu_t(E)\) in (3), also at \(\lambda=0\), follows by the injection in \(04\_\mathrm{height}\), (1), applied directly to the parity ball, since every translated word has cost \(\le t+k(A)+k(B)\). For (2), pairs \((a,a^{-1})\) in \(\mathcal W_{m-1}^2\) yield
\[
 P_{m-1,m-1}(E)\ge 24^{-2}|\mathcal W_{m-1}|\gg 2^{t/2}.
\]
Divide (1) by this lower bound. \(\square\)

[PROVED] Let \(d_2\) denote chordal distance on \(S^2\). For \(v\in S^2,\ r>0\) set
\[
 L_t(v,x,r)=|\{a\in\mathcal W_t:d_2(av,x)\le r\}|,\qquad
 L_t(v,r)=\sup_x L_t(v,x,r),\qquad H_v[r]=\{b:d_2(bv,v)\le r\}.
\]
For \(p\) a vertex of the word tree at depth \(t\), let \((p|w)_o\) be the common initial length of the geodesics \([o,p],[o,w]\), and put
\[
 M_{t,s}(p,v,r)=
 \#\{b\in\mathcal W_{2s}\cap H_v[r]:(p|bo)_o=s\}\quad (0\le s\le t).
\]
Then
\[
 \max_{|p|=t}\sum_{s=0}^t M_{t,s}(p,v,r)
 \ \le\ L_t(v,r)\ \le\
 \max_{|p|=t}\sum_{s=0}^t M_{t,s}(p,v,2r).
 \tag{4}
\]
For \(1\le s<t\) and also for \(s=t\ge1\),
\[
 \sum_{|p|=t}M_{t,s}(p,v,r)=b_{t,s}\,|\mathcal W_{2s}\cap H_v[r]|,\qquad
 b_{t,s}=
 \begin{cases}2^{t-s-1}&s<t,\\1&s=t.\end{cases}                   \tag{5}
\]
The arithmetic choice \(v=z\) gives, uniformly for \(s\le t,\ r\le1\),
\[
 M_{t,s}(p,z,r)
 \le 2^{o(t)}(1+2^{2s}r^2),\qquad
 2^s r<1/4\ \Longrightarrow\
 M_{t,s}(p,z,r)=M_{t,s}(p,z,0).
 \tag{6}
\]

*Proof.* Take \(a_0\in\mathcal W_t,\ p=a_0^{-1}o,\ x=a_0v\). Substitution \(b=a_0^{-1}a\) gives \(d(p,bo)=t\), \(d_2(bv,v)\le r\). In a tree \(d(p,bo)=t+|bo|-2(p|bo)_o\), giving \(|bo|=2s\). Conversely each such \(b\) gives exactly one \(a\). Every \(p\) occurs. Any nonempty cap contains some \(a_0v\), and lies in the cap about \(a_0v\) of twice the radius. This proves (4). For each \(b\) at depth \(2s\), \(p\) must follow \([o,bo]\) for \(s\) edges. If \(s<t\), one forward edge leaves that path and each subsequent step has two choices. If \(s=t\), the midpoint is the unique \(p\). This proves (5).

The shortest rotation moving \(bv\) to \(v\) has rotation angle \(\angle(bv,v)\), whence \(d_{\rm proj}(b,H_v)=2\sin(\angle(bv,v)/4)\asymp d_2(bv,v)\). At \(v=z\), apply the integral transverse-coordinate bound of \(04\_\mathrm{height}\) at depth \(2s\). If \(d_2(bz,z)\le r\), each transverse coordinate \(u\) of its numerator satisfies \(|\sigma_1u|\le (r/2)\sqrt{\sigma_1n_{2s}}\), \(|\sigma_2u|\le\sqrt{\sigma_2n_{2s}}\). A nonzero \(u\) has \(|N_{K/\mathbb Q}u|\ge1/4\), forcing \(2^s r\ge1/2\). This proves (6), with the stated weaker constant. \(\square\)

[PROVED] Put \(r_t=2^{-3t/8}\). For each fixed \(D>0\) and all \(0\le s\le t\) one has, uniformly in \(p\),
\[
 \begin{split}
 M_{t,s}(p,z,D r_t)
 &\le 2^{o_D(t)}\min\big\{1+2^{2s-3t/4},\,2^{J(t,s)}\big\},\\
 J(t,s)&=\frac{31}{80}\min(s,15t/16)+(s-15t/16)_+ .
 \end{split}                                                        \tag{7}
\]
In particular,
\[
 \begin{split}
 &\sup_{p}\sum_{0\le s\le(243/256-\delta)t} M_{t,s}(p,z,D r_t)
       \le 2^{(3/8-\delta)t+o_D(t)}
       \qquad(0<\delta<3/256),\\
 &L_t(z,D r_t)\le 2^{109t/256+o_D(t)},\qquad
 \sup_x\#(D_t\cap B(x,D r_t))\le 2^{109t/256+o_D(t)} .
 \end{split}                                                       \tag{8}
\]

*Proof.* Each \(b\) counted by \(M_{t,s}\) has a prescribed prefix vertex of length \(s\), the vertex of \([o,p]\) at depth \(s\). Choose one representative \(d\) of that vertex. Then \(d^{-1}b\in\mathcal W_s\) and \(d_2((d^{-1}b)z,d^{-1}z)\le D r_t\). At depth \(j\), \(\mathcal W_jz\subset D_j\) in the parity-ball parametrization, and the multiplicity on \(\mathcal W_j\) is at most four by the circle bound \(01\_\mathrm{tree}\), (3). By the checked S4al bound, each radius-\(2^{-2j/5}\) cap contains at most \(2^{31j/80+o(j)}\) of these words. For an \(s\)-shell, remove a prefix of length \(s-j\), with \(O(2^{s-j})\) choices. Use \(j=\min(s,\lfloor15t/16\rfloor)\). A fixed aperture enlargement costs \(O_D(1)\) caps by spherical area packing. Thus \(M_{t,s}\ll_D 2^{s-j+31j/80+o(j)}\). Together with (6) this gives (7), uniformly since \(\max_{j\le t}|o(j)|=o(t)\).

The increasing function \(J\) equals \(s-147t/256\) for \(s\ge15t/16\), with \(J(t,243t/256)=3t/8,\ J(t,t)=109t/256\). Sum over \(s\) and use (4). For the parity ball use the exact shells of depths \(j\le t\) of the prescribed parity and the inequality \(r_t\le r_j\). Summing preserves the upper exponent. \(\square\)
