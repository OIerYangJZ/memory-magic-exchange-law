[PROVED] \(A=\mathbb Z[\pi],\ \pi=\sqrt2,\ K=\mathbb Q(\pi),\ P=(\pi),\ v_P(\pi)=1\).
Let \(\Gamma\) be the projective single-qubit Clifford+\(T\) group, \(z=i\) its chosen Pauli pole, \(\mathcal O\) the quaternion order of Appendix E, \(o\) its dyadic tree vertex, \(U=\operatorname{Stab}_\Gamma(o)\), \(|U|=24\), \(\mathcal W_j=\{a:d(o,ao)=j\}\). Use \(n_{2j}=2^j,\ n_{2j+1}=(2+\pi)2^j\) for the numerator norms. Write \(p_i\) for the depth-\(i\) ancestor of \(p\). For \(|p|=t,\ 1\le s\le t\), put
\[
 B_s(p)=\{b\in\mathcal W_{2s}:p_s\in[o,bo]\},\qquad
 M_{t,s}(p,v,r)=\#\{b\in B_s(p):(p\mid bo)_o=s,\ |bv-v|\le r\}.
\]
Set \(M_{t,0}(p,v,r)=\#\{b\in U:|bv-v|\le r\}\). For \(b\in B_s(p)\) let \(w\in\mathcal O\) represent \(b\), \(\operatorname{nrd}w=n_{2s}=\pi^{2s}\), up to sign. Define
\[
 k=\min\{s,v_P(\operatorname{trd} w)\},\quad m=s-k,\quad
 x=p_k,\quad f_k o=x,\quad v_k=f_k^{-1}v,\quad P_m=f_k^{-1}p_s .
\]
For each fixed \(k<s\), conjugation by \(f_k^{-1}\) injects this stratum into
\[
 \{b'\in\mathcal W_{2m}:P_m\in[o,b'o],  v_P(\operatorname{trd} w')=0\},\qquad
 |bv-v|=|b'v_k-v_k|,\quad w'=\pi^{-k}f_k^{-1}w f_k .
 \tag{1}
\]
Here quaternion conjugation by a representative of \(f_k\) is independent of its scalar. The stratum \(k=s\) has size at most \(24\).

*Proof.* In the split order \(\mathcal O_P=M_2(A_P^{\wedge})\), the elementary divisors of \(w\) have valuations \((0,2s)\) by the determinant and tree distance (checked F3, prefix lemma). Put \(T=\operatorname{trd}w\). From \(w^2=Tw-\pi^{2s}I\), the minimum entry valuation of \(w^2\) is \(j=\min(v_P(T),2s)\). In the equality case \(v_P(T)=2s\), the reduction of \((T/\pi^{2s})w\) has rank one and differs from \(I\). Thus
\[
 d(o,b^2o)=4s-2j,\qquad (bo\mid b^{-1}o)_o=j .
\]
Consequently \(x\in[o,b^{-1}o]\), \(bx\in[o,bo]\) has depth \(2s-k\), and \(p_s\) is the midpoint of \([x,bx]\). If \(k=s\) then \(bx=x\). Otherwise \(d(x,bx)=2m\). The normalized numerator of \(b'\) in Appendix E and the displayed \(w'\) have the same norm and represent the same projective rotation, hence agree up to sign. Its trace has valuation zero. \(\square\)

[PROVED] Fix \(0<\delta<1/128,\ D>0,\ N=2^t,\ r=D N^{-3/8}\). Uniformly in \(p,v\), the contribution to \(\sum_{s\le t}M_{t,s}(p,v,r)\) of the following respective ranges is
\[
\begin{array}{c|c|c}
 v&\text{range}&\text{upper bound}\\ \hline
 z&s\le(513/536-\delta)t &N^{3/8-\delta+o(1)}\\
 v\in S^2&m\le(21/22-\delta)t&N^{3/8-11\delta/16+o(1)} .
\end{array}                                                     \tag{2}
\]
At \(s=t\) the second line includes \(v_P(\operatorname{trd}w)\ge (1/22+\delta)t\).

*Proof.* For any \(a o=p_s\), \(b=a u\) with \(u\in\mathcal W_s\) and \(|uv-a^{-1}v|\le r\). At \(v=z\), strip from \(u\) a prefix of length \(s-j\), \(j=\min(s,\lfloor15t/16\rfloor)\). There are \(O(2^{s-j})\) choices by trivalence. Each suffix has at most \(2^{127j/335+o(j)}\) choices by checked F3 at \(2^{-2j/5}\), the bounded lift multiplicity of S4al and a bounded cap cover for \(D\). For \(s\ge15t/16\) the exponent is \(s-39t/67+o(t)\), with \(513/536-39/67=3/8\). For \(s<15t/16\), \((127/335)(15/16)<3/8-1/128\).

For the second line apply (1) and strip the length-\(m\) prefix at \(P_m\). The resulting suffix has length \(m\) in a cap of aperture \(r\) for source \(v_k\). Its quaternion lifts lie within \(O(r)\) of the corresponding great circle since the shortest rotation moving one sphere point to the other has angle equal to their spherical distance. For \(a_*=(3/8)/(21/22-\delta)\in(3/8,1/2)\) use \(r\le D2^{-a_*m}\) and checked G1 (with checked S4al). The exponent is at most
\[
 (11/16-3a_*/4)m\le(3/8-11\delta/16)t .
\]
There are \(O((t+1)^2)\) strata, including \(s=0\) of bounded size, and \(\max_{j\le t}|o(j)|=o(t)\). \(\square\)

[CONDITIONAL: H1] In the second line of (2), \(m\le(363/376-\delta)t\) gives \(N^{3/8-47\delta/67+o(1)}\).

*Proof.* Take \(a_*=(3/8)/(363/376-\delta)\) on the H1 branch \(g(a)=(47-54a)/67\). Then \(mg(a_*)\le (47(363/376-\delta)-54(3/8))t/67\). \(\square\)
