[PROVED] Let \(z=(0,0,1)\), let \(B_r(x)=\{y:|y-x|\le r\}\) in \(S^2\) with probability area \(\sigma\), and put \(m_r=\sigma B_r(x)=r^2/4\) for \(0\le r\le2\). Write \(G=\mathrm{SO}(3)\), \(\tau_t=24^{-1}\sum_{g\in\mathcal G_t}\delta_g\), \(N=2^t\), \(q_t=2N-1\), and \(F_\tau(x,r)=\tau\{g:gz\in B_r(x)\}\). For positive finite measures \(\tau,\eta\) on \(G\) and \(0<r\le1\),
\[
 F_\tau(x,r)F_\eta(z,r)\le F_{\tau*\eta}(x,2r).
\]
Indeed \(|ghz-x|\le |hz-z|+|gz-x|\). For the parity ball at \(\mathfrak P^t\), \(F_{\tau_t}(x,r)=\#(D_t\cap B_r(x))/6\) by the multiplicity four in D1.1a. Thus the two volume estimates in NOTES §9,
\[
 F_{\tau_t*\eta}(x,2r)\le C q_t\|\eta\|m_{2r},
 \qquad F_\eta(z,r)\ge c\|\eta\|m_r ,
\]
give only \(F_{\tau_t}(x,r)\le 4Cq_t/c\). The factor lost relative to \(q_tm_r\) is \(m_r^{-1}=4r^{-2}\). For Haar probability \(\eta\), the two estimates are equalities with \(C=c=1\) for every \(\tau\) of mass \(q_t\), including \(q_t\delta_e\) at \(x=z\). For odd prime ideals of \(K=\mathbb Q(\sqrt2)\) and fixed \(A>0\),
\[
 \sum_{N\mathfrak l\le r^{-A}}\frac1{N\mathfrak l}\ll_A1+\log\log(3/r)=o(r^{-2})
 \qquad(r\downarrow0)
\]
by the rational prime reciprocal sum and \([K:\mathbb Q]=2\).

[PROVED] For \(j>0\), the fixed vector \(f_{j,t}=\Pi_j\mu_t\) has zero constant component. Applying a signed odd Hecke polynomial to \(f_{j,t}\) requires no division by \(m_r\). Recovering its point value by diagonal spectral Cauchy–Schwarz still costs at least
\[
 \max_{s=t-1,t}\frac{1}{J_s^2}
 \sum_{2\le j\le J_s,\ 2\mid j}\frac1{2j+1}
 \left(\sum_b |U_s(\lambda_{j,b}/\sqrt8)|\,|F_{j,b}(z)|^2\right)^2
 \gg_\beta 1,\qquad J_s=2^{s/\beta},
\]
by S2–S3 in \(\texttt{spectral.md}\). In particular even optimal diagonal weights give a majorant of order at least \(2^sJ_s^2\) for one of the two depths. For positive odd returns to the fixed source itself, B2 and B6 in \(\texttt{count.md}\) give exact toral returns for \(4r\sqrt L<1\), with squared optimal normalized return multiplier \(\asymp (\log L)^2\) over odd ideals of norm \(\le L\). At any polynomial length \(L\le J^C\), B8 gives \(\|\eta_A\|/s_A\ge J^{2-o(1)}\) for a positive odd amplifier whenever its fixed-source return mass satisfies \(s_A\ge J^e\|a\|_2\) with fixed \(e>0\) and \(r=1/J\).

[PROVED] Let \(J=N^{5/13}\), \(d_j=2j+1\), \(I_J=2\mathbb N\cap[2,J]\), and
\[
 K_J(u,v)=1+\sum_{j\in I_J}d_jP_j(u)P_j(v).
\]
For every \(x\),
\[
 \frac{1}{36q_t^2}\sum_{p,p'\in D_t}K_J(x\cdot p,x\cdot p')-1
   =\frac{E_t(J;z,x)}{q_t^2}\ge0
\]
by the addition theorem and \(\#D_t=6q_t\). Thus on this ray T1 with \(\delta=1/10\) requires the supremum of the left side to be at most \(J^{-6/5+o(1)}\), since \(J^2+NJ^{7/5}\asymp J^4\) and \(q_t^2\asymp J^{26/5}\).
