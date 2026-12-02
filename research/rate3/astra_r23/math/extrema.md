[NUMERICAL] **G2.11.** Let \(\widehat S^2,\widehat S\) denote the representative values at the full-degree sampled maxima under G2.7, and \(W=F_t(p_*,p_*),\ W_\bullet=F_t(p_\bullet,p_\bullet)\) with the two axes of G3.13.

\[
\begin{array}{crrrrrrrr}
\kappa&t&J&U_t&\widehat S^2&\widehat S&W&W_\bullet&W/U_t\\\hline
1/3&30&1024&11.29817&11.29817&11.29817&7.02774&6.27790&0.6220\\
1/3&36&4096&14.78272&14.78272&14.78272&10.24692&10.33815&0.6932\\
1/3&42&16384&20.91937&20.91937&20.91937&14.49877&14.13929&0.6931\\
1/3&48&65536&27.31429&27.31429&27.31429&19.57872&19.77619&0.7168\\
2/5&25&1024&10.65948&10.65948&10.65948&7.21829&6.44543&0.6772\\
2/5&30&4096&15.29938&15.29938&15.29938&10.12667&10.28324&0.6619\\
2/5&35&16384&21.05959&21.05959&21.05959&14.60961&14.67070&0.6937\\
2/5&40&65536&27.28371&27.28371&27.28371&19.57870&19.35581&0.7176
\end{array}
\]

\[
\#\{(c,t):t\in T_c,\ J\ge1024\}=17,\quad(\#\{\widehat S^2=U_t\},\#\{\widehat S=U_t\})_{J\ge1024}=(17,17),\qquad \left[\min,\max\right]_{J\ge4096}\frac{\widehat S}{(\log_2J)^2}=[0.101171,0.107447].
\]

\[\left(\max_{J\ge1024}(L_2/U_t-1),\max_{J\ge1024}(L_3/U_t-1)\right)=(0.000000002,0.000000002),\quad L_i=\texttt{largest\_float}_i.\]

\[\left(\#\{(\kappa,t):J\ge1024,\ (x_i,y_i)\in D_0^2\}\right)_{i=2,3}=(17,17),\qquad D_0=\mathrm{Cliff}\,\hat z.\]

[NUMERICAL] **G2.12.** With \(F_t=E_t/(NJ)\), the shallow exceptions with \(\widehat S/U_t>1.001\) are

\[
\begin{array}{crrrrrrr}
\kappa&t&J&U_t&\widehat S^2&\widehat S&Jd(x,p_*)&Jd(y,p_*)\\\hline
1/3&18&64.000&2.64649&2.64649&8.10310&0.0112&0.0112\\
1/3&21&128.000&3.36707&3.36707&6.22381&0.0198&0.0198\\
1/3&24&256.000&5.87370&5.87370&7.33956&0.0061&0.0061\\
2/5&13&36.758&2.34009&2.89242&9.63676&0.0056&0.0056\\
2/5&15&64.000&2.78862&2.78862&7.18582&0.0029&0.0029\\
2/5&17&111.430&4.57756&4.57756&5.06534&0.0241&0.0241\\
2/5&18&147.033&3.44391&3.44391&9.21518&0.0098&0.0098\\
2/5&20&256.000&5.61542&5.61542&7.23897&0.0081&0.0081
\end{array}
\]

[NUMERICAL] **G2.13.** For \(Y=\widehat S\), use models \(L=a(\log_2J)^b,\ P=dJ^c\), training cutoffs \(J_0\le J<65536\), and holdout log RMSEs \(R_L,R_P\) at \(65536\).

\[
\begin{array}{crrrrrrrr}
\kappa&J_0&n_{\rm train}&b&c&L(65536)&P(65536)&R_L&R_P\\\hline
1/3&256&8&1.9283&0.2487&26.5679&29.3414&0.02771&0.07159\\
1/3&1024&6&1.8837&0.2213&26.4180&27.8815&0.03336&0.02055\\
1/3&4096&4&2.2478&0.2414&27.9075&28.7181&0.02149&0.05012\\
2/5&256&12&2.1198&0.2689&27.5085&30.2719&0.00821&0.10393\\
2/5&1024&9&1.9947&0.2302&27.0140&28.3292&0.00993&0.03761\\
2/5&4096&6&2.0868&0.2218&27.3643&27.9932&0.00295&0.02567\\
\mathrm{pooled}&256&20&2.0391&0.2605&27.1092&29.8820&0.00700&0.09041\\
\mathrm{pooled}&1024&15&1.9487&0.2265&26.7727&28.1492&0.01947&0.03067\\
\mathrm{pooled}&4096&10&2.1553&0.2300&27.5859&28.2819&0.01047&0.03538
\end{array}
\]

\[\arg\min_{M\in\{L,P\}} R_M\quad(J_0=1024,\ \kappa=1/3,\ 2/5,\ \mathrm{pooled})=(P,L,L).\]

[NUMERICAL] **G2.14.**

\[
\begin{array}{rccr}
J_0&Y&\arg\min_{M} R_{M,\mathrm{pooled}}&\min_M R_{M,\mathrm{pooled}}\\\hline
1024&\widehat S^2&a(\log_2 J)^b&0.01947\\
1024&\widehat S&a(\log_2 J)^b&0.01947\\
4096&\widehat S^2&a(\log_2 J)^b&0.01047\\
4096&\widehat S&a(\log_2 J)^b&0.01047
\end{array}
\]

[NUMERICAL] **G2.14a.** \(Y_d=\widehat S_t(2^d),\ D=\log(Y_{d+2}/Y_d).\)

\[
\begin{array}{crrrr}
\kappa&d&d+2&D/(2\log 2)&D/\log(1+2/d)\\\hline
1/3&10&12&0.19391&1.47442\\
1/3&12&14&0.25046&2.25245\\
1/3&14&16&0.19241&1.99754\\
2/5&10&12&0.26067&1.98201\\
2/5&12&14&0.23050&2.07293\\
2/5&14&16&0.18678&1.93912
\end{array}
\]

[NUMERICAL] **G2.14b.** For \(Y=\widehat S^2,\widehat S\) on the pooled training set \(1024\le J<65536\), \(Y\simeq aX^b\) in the log least-squares norm of G2.7.

\[
\begin{array}{crrrr}
X&a&b&R_{\rm train}&R_{\rm holdout}\\\hline
t&0.1215479&1.397748&0.148924&0.182179\\
J&2.2820065&0.226545&0.017509&0.030673\\
\log_2 J&0.1205744&1.948674&0.024939&0.019475
\end{array}
\]

[PROVED] **G2.15.** With \(L\le X(J)\le H\), G1.10 gives

\[
\begin{array}{crrcrrr}
\kappa&t&J\ (\mathrm{rounded})&X&\#G&L&H\\\hline
1/3&18&64.000&S_t&3814209&8.003820&29.060756\\
1/3&21&128.000&S_t&58155876&6.067283&22.140283\\
1/3&30&1024.000&S_t^2&841525&10.676343&16.559603\\
1/3&36&4096.000&S_t^2&3612387&10.320020&105.597972\\
2/5&13&36.758&S_t&443556&8.786915&30.038849\\
2/5&18&147.033&S_t&97416900&8.723435&31.853431\\
2/5&25&1024.000&S_t^2&841525&10.299263&15.294890\\
2/5&30&4096.000&S_t^2&3612387&12.516172&96.729868
\end{array}
\]

[PROVED] **G2.15a.** In the indicated rows, \(S_t^2(J)<F_t(p_*,p_*)\le S_t(J)\). More precisely, \(10^6 S_t^2\le H<L\le10^6 F_t(p_*,p_*)\) and \(10^3 S_t/S_t^2\ge Q\), by G1.10 and G1.13.

\[
\begin{array}{crrrr}
\kappa&t&H&L&Q\\\hline
1/3&18&3659490&8094498&2211\\
1/3&21&4685091&6201429&1323\\
2/5&13&3406446&9634370&2828\\
2/5&15&3853167&7181095&1863\\
2/5&18&4255109&9195357&2161
\end{array}
\]

[PROVED] **G2.15b.** For each row of G2.15a, every global maximizing pair \((x,y)\) satisfies
\[n\min\{d(x,D_0),d(y,D_0)\}\ge\sqrt{2(1-\sqrt{H/L})},\qquad D_0=\mathrm{Cliff}\,\hat z.\]
At a maximizing pair apply the second-derivative inequality of G1.8 along the shortest geodesic from either endpoint to \(D_0\), keeping its partner fixed. The square root of the energy ratio at the new endpoint is at most \(\sqrt{S_t^2/S_t}\le\sqrt{H/L}\), with both energies normalized by \(NJ\).

[PROVED] **G2.15c.** At \(t=13,\ J=2^{26/5}<2000\), G2.15a gives \[\frac{S_{13}(J)}{13}\ge\frac{F_{13}(p_*,p_*)}{13}\ge\frac{9634370}{13000000}>0.74>0.51.\]

[NUMERICAL] **G2.16.** With the indices of G2.8–G2.10a, \(n\) sums the comparison counts in the source rows, with weight one for rows reporting a single value or a single worst discrepancy.

\[
\begin{array}{crrr}
\mathrm{comparison}&\mathrm{method}&n&\max|\Delta|\\\hline
\mathrm{G2.8}&0&87712&1.7456\,10^{-10}\\
\mathrm{G2.8}&1&31&4.7441\,10^{-07}\\
\mathrm{G2.8}&2&28&3.2006\,10^{-08}\\
\mathrm{G2.8}&3&5&2.4931\,10^{-11}\\
\mathrm{G2.8}&4&21&1.3176\,10^{-09}\\
\mathrm{G2.8}&6&5913&1.4795\,10^{-07}\\
\mathrm{G2.8}&7&3&9.8077\,10^{-13}\\
\mathrm{block}&0&32&1.3303\,10^{-05}\\
\mathrm{block}&1&32&1.6887\,10^{-04}\\
\mathrm{block}&2&32&3.9320\,10^{-06}\\
\mathrm{orbit}&0&32&2.0317\,10^{-04}\\
\mathrm{orbit}&1&80&4.8058\,10^{-05}\\
\mathrm{orbit}&2&384&2.4643\,10^{-06}\\
\mathrm{G2.10a}&5,6&48&7.2026\,10^{-07}
\end{array}
\]

[NUMERICAL] **G2.16a.** \(J=65536,\ (x_m,y_m)\in\arg\max \widehat F_m.\)

\[
\begin{array}{crrrrr}
\kappa&m&\#I'&\widehat F_m(x_m,y_m)&\widehat{\rm se}&F_t(x_m,y_m)\\\hline
1/3&2&64&37.25972&\text{--}&27.31429\\
1/3&0&96&28.91361&4.02654&27.31429\\
1/3&1&112&27.31429&4.915\,10^{-6}&27.31429\\
1/3&3&48&40.67471&10.57692&19.77619\\
2/5&2&64&36.26202&\text{--}&27.28371\\
2/5&0&96&30.23885&5.94779&27.28371\\
2/5&1&112&27.28371&3.860\,10^{-7}&27.28371\\
2/5&3&48&24.41396&4.44132&27.28371
\end{array}
\]

[NUMERICAL] **G2.16b.** \((x,y)\in\arg\max_{\mathrm{method}\ 3}\widehat F_{\rm opt}(x,y).\)

\[
\begin{array}{crrrrr}
\kappa&t&\#I'&\widehat F_{\rm opt}(x,y)&F_t(x,y)&U_t\\\hline
1/3&45&20&11.20708&11.47828&24.14117\\
1/3&48&20&23.19374&19.77615&27.31429\\
2/5&37&20&22.79492&16.39285&23.25265\\
2/5&38&20&29.86058&17.34126&24.66427\\
2/5&40&20&12.85580&13.40236&27.28371
\end{array}
\]

[OPEN] **G2.17.** \(X=S^2,S^2\times S^2,\quad \kappa=1/3,2/5.\)
\[\exists B,C<\infty\quad \forall t\ (2^{\kappa t}\ge2):\quad S_X(t,2^{\kappa t})\le C(1+t)^B.\]

[OPEN] **G2.18.** For \((t,J)=(40,65536),(48,65536)\), determine \(\arg\max_x F_t(\hat z,x)\) and \(\arg\max_{x,y}F_t(x,y)\), and enclose both continuum suprema to relative width \(10^{-2}\).
