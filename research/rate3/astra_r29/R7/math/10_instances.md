[NUMERICAL]
\[
\begin{gathered}
 \mathcal B_d=\{(\ell,i,j,k)\in\mathbb Z_{\ge0}^4:i\le1,\ \ell+i+j+k\le d\},\qquad
 \mathcal P_{D,m}=\{(i,j,l)\in\mathbb Z_{\ge0}^3:i+j+l\le D,\ l<m\},\\
 n_{r,j}=h_r-h_{r-j},\quad
 \left(E_2(n_{r,j}),\sum_{a=(r-j+1)_+}^r a(a+1)^2\right),\qquad
 (h_d,I_d,L_d,S_d,E_3(h_d)),\\
 h=10^{-5},\quad a_0=b_0-h,\quad u=9\eta/8,\quad
 d_\ell=\max\left(1,1+\left\lfloor
 \frac{2(a_\ell-b_0)+3b_0-5\kappa_\ell/2}{3\kappa_\ell/2-(a_\ell-b_0)}
 \right\rfloor\right),\quad
 (\max_\ell d_\ell,\max_\ell(\eta-a_{\ell-1}+z_\ell)),\\
 (13):\quad \xi=i\eta/12,\quad z=(3/4+j/48)\eta,\quad 0\le i,j\le12,\quad
 g_0=\max(0,1/10-3(\xi-z)),\quad g_1=a-2\xi,\\
 g_0\le g_1,\quad
 g\in\{g_0,g_1,\max(g_0,\min(g_1,a-\xi-\eta))\},\quad b'=(a-g-\xi-\eta)_+ .
\end{gathered}
\]

[NUMERICAL]
\[
\begin{gathered}
 d\in\{1,2,3\},\quad t\in\{60,120\},\quad b=1/12,\quad B=eN^b,\quad
 0\le y\le d,\quad 0\le z\le d-y,\quad 0\le x\le2(d-y-z),\\
 \rho=B^2x^2+e^2(y^2+z^2),\quad
 (1-U,X,Y,Z)=\frac{(1-\rho,\,2Bx,\,2ey,\,2ez)}{1+\rho},\\
 \nu=(\ell,i,j,k)\in\mathcal B_d,\qquad
 \left\lfloor 2^{60}
 \frac{\det[(U/B^2)^\ell(X/B)^i(Y/e)^j(Z/e)^k]}
      {\det[2^{|\nu|}x^{2\ell+i}y^jz^k]}\right\rfloor .
\end{gathered}
\]

[NUMERICAL]
\[
\begin{gathered}
 AD-BC=Y^2,\quad A=1,\quad Y=l,\quad r=d-l,\quad
 B=1+7^k i,\quad C=2+7^k j,\quad D=BC+l^2,\quad 0\le i,j\le r,\\
 M_{s,b,c}=Y^{d-s}B^{(b-c)_+} C^{(c-b)_+}D^{\min(b,c)},\quad 0\le b,c\le s\le d,\qquad
 v_7(\det[M_{s,b,c}])=kS_d\quad (1\le d\le4,\ k=1,2),\\
 \mathcal I_n=\{\text{first }n\text{ pairs }(i,j)\in\mathbb Z_{\ge0}^2
                      \text{ ordered by }(i+j,i)\},\\
 v_{11}\!\left(\det[(11^ku)^i(11^kv)^j]_{(u,v),(i,j)\in\mathcal I_n}\right)
 =kE_2(n),\qquad n\in\{5,9,13,25\},\ k\in\{1,2\}.
\end{gathered}
\]

[NUMERICAL]
\[
\begin{gathered}
 (B,C,D,Y)=(u,v,uv+Y^2,Y),\quad 0\le u\le10,\ 0\le v\le4,\quad
 \mathcal M_j=\{B^i C^hD^kY^l:i+h+k+l\le j,\ ih=0\},\\
 (j,Y,\operatorname{rank}\operatorname{ev}\mathcal M_j)
 =(1,3,4),\ (2,u^2,13),\qquad
 \ker\operatorname{ev}_{j=1}=\langle Y-3\rangle,\quad
 \ker\operatorname{ev}_{j=2}=\langle Y-B^2\rangle,\\
 d=3,\quad G_l=s_l(Y-lA),\quad (s_0,s_1,s_2,s_3)=(2,3,5,1),\quad
 |\det C_{\rm basis}|=\prod_{l=0}^3\Big(\prod_{m<l}s_m\Big)^{(4-l)^2}=19906560,\\
 \det\begin{pmatrix}-2l^2&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}=1,\qquad
 B=a+b\sqrt2,\quad 0\le a,b<7,\quad
 m_B=\begin{cases}-2B,& B\ne0,\\1,&B=0,\end{cases}\qquad
 \frac{\#\{B:7\nmid{\rm N}m_B\}}{49}=\frac{37}{49}.
\end{gathered}
\]

[NUMERICAL]
\[
\begin{gathered}
 R=R'=32,\quad t=20,\quad q=c+s\mathbf k,\quad
 (1,\mathbf k,\mathbf i,\mathbf j),\quad
 O_q=\operatorname{diag}(T,T),\quad T=\begin{pmatrix}c&s\\-s&c\end{pmatrix},\\
 (\eta,c,s)\in\{(1/10,1,0),(1/5,1,0),(1/5,3/5,4/5)\},\quad
 {\rm covol}=64N^{3\eta}\in\{4096,262144\},\qquad (A,B)\longmapsto A+B\sqrt2=\lambda^2,\\
 w=\min_{\rm block}w_i,\quad \|T_q n\|\le L\ \Longrightarrow\
 |a+b\sqrt2|\le L/w,\quad |a-b\sqrt2|\le L/R',\quad
 |b|\le (L/w+L/R')/2,\quad L\in\{2,4,8,\ldots\},\\
 \dim_{\mathbb R}\operatorname{span}_{\mathbb R}\{T_q n:\|T_qn\|\le L\}
 =\operatorname{rank}_{\mathbb Q}[(a_i,b_i)_i]_{\|T_qn\|\le L}.
\end{gathered}
\]

[NUMERICAL]
\[
\begin{gathered}
 (16):\quad 0\le x,y\le d,\quad s=1+2m,\quad 0\le m\le d-\max(x,y),\\
 \left[v_\pi(\Delta)-kS_d/2\right]_{d=1,2,3}=(2,26,94)
 \qquad ((k,t)=(2,16),(4,32),(10,64)),\quad v_\pi(s^d)=0,\\
 V/\pi^k V=\{a+b\pi:\ a\bmod 2^{\lceil k/2\rceil},\ b\bmod 2^{\lfloor k/2\rfloor}\},\qquad
 \#\mathbb P^1(V/\pi^kV)=3\cdot2^{k-1}\ (1\le k\le6).
\end{gathered}
\]

[NUMERICAL]
\[
\begin{gathered}
 p=3,7,\quad \mathcal O_k=O/p^kO,\quad F=\sum_{i=1}^4x_i^2-1,\quad
 (L_k,M_k,T_k)=\left(\#V(F),\#V(F,x_4),\#V(F,x_4-x_3^2)\right)(\mathcal O_k),\\
 (L_2/L_1,M_2/M_1,T_2/T_1)=(p^6,p^4,p^4),\qquad
 O/3O\simeq\mathbb F_9,\quad O/7O\simeq\mathbb F_7^2 .
\end{gathered}
\]

[NUMERICAL]
\[
\begin{gathered}
 D_0=\{\pm\mathbf i,\pm\mathbf j,\pm\mathbf k\},\quad
 D_{t+1}=\bigcup_{\alpha=\mathbf i,\mathbf j,\mathbf k}\ \bigcup_{\pm} R_{\alpha,\pm\pi/4}D_t,\quad
 |D_t|=12\cdot2^t-6\ (0\le t\le8),\\
 x\in\{(0,0,1),(3,0,4)/5,(2,2,1)/3\},\qquad
 |\omega-x|\le e\ \Longleftrightarrow\ [2(1-\omega\cdot x)]^5\le2^{-4t},\\
 c=1/2,\quad t\in\{8,16,24,40\},\quad M=2^{\lceil2t/5\rceil},\quad
 b_t\in\{\sqrt N,1+3c\sqrt N/(t+3)\},\quad (b_t,b_t^4/M^3).
\end{gathered}
\]
