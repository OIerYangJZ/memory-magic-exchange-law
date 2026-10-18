// kesten_ball.c -- zonal (Legendre) Fourier coefficients of the Clifford+T T-count ball
// on the Bloch sphere, for the cap-count decomposition
//     N_cap(tau,c) = sum_w 1_{c.z_w >= 1-eps_tau^2/2} = sum_j c_j(eps_tau) lambda_j(tau,c),
//     lambda_j(tau,c) = sum_{words of T-count tau} P_j(c.z_w).
// Word set: Matsumoto-Amano normal form W = (T|eps)(HT|SHT)^m C, C in the 24 Clifford states.
// The p at depth m has T-count m; T p has T-count m+1.  |Lambda_{<=t}| = 72*2^t - 48.
// Usage: ./kesten_ball T_MAX J_MAX N_CENTERS seed
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <omp.h>

typedef struct { double m[9]; } M3;
static M3 mul(M3 a, M3 b) {
  M3 c;
  for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
      c.m[3*i+j] = a.m[3*i]*b.m[j] + a.m[3*i+1]*b.m[3+j] + a.m[3*i+2]*b.m[6+j];
  return c;
}
static inline void app(const M3 *a, const double *p, double *q) {
  for (int i = 0; i < 3; i++) q[i] = a->m[3*i]*p[0] + a->m[3*i+1]*p[1] + a->m[3*i+2]*p[2];
}
static M3 Tm, Hm, Sm, HT, SHT, CL[24];
static int T_MAX, J_MAX, NC;
static double *cents;
static double eps2[64], thr[64];

#define NTH 8
typedef struct {
  long long wcnt[64];
  long long cnt[64][64];
  double sumx[64][64];
  double *lam0[64];   // center 0 (north pole)
  double *lam1[64];   // center 1 (random)
} Acc;
static Acc acc[NTH];

static inline void accum_state(const double *p, int tau, Acc *A) {
  A->wcnt[tau]++;
  for (int k = 0; k < NC; k++) {
    double x = cents[3*k]*p[0] + cents[3*k+1]*p[1] + cents[3*k+2]*p[2];
    if (x > 1) x = 1; if (x < -1) x = -1;
    A->sumx[tau][k] += x;
    A->cnt[tau][k] += (x >= thr[tau]);
  }
  double x0 = p[2], x1 = cents[3]*p[0] + cents[4]*p[1] + cents[5]*p[2];
  if (x0 > 1) x0 = 1; if (x0 < -1) x0 = -1;
  if (x1 > 1) x1 = 1; if (x1 < -1) x1 = -1;
  double *L0 = A->lam0[tau], *L1 = A->lam1[tau];
  double Pm = 1.0, Pc = x0, Qm = 1.0, Qc = x1;
  L0[0] += 1.0; L1[0] += 1.0;
  if (J_MAX >= 1) { L0[1] += x0; L1[1] += x1; }
  for (int j = 1; j < J_MAX; j++) {
    double Pn = ((2*j+1)*x0*Pc - j*Pm) / (j+1);
    double Qn = ((2*j+1)*x1*Qc - j*Qm) / (j+1);
    L0[j+1] += Pn; L1[j+1] += Qn;
    Pm = Pc; Pc = Pn; Qm = Qc; Qc = Qn;
  }
}

static void dfs(const double *p, int d, Acc *A) {
  accum_state(p, d, A);
  if (d+1 > T_MAX) return;
  double q[3];
  app(&Tm, p, q);
  accum_state(q, d+1, A);
  double r[3];
  app(&HT, p, r);  dfs(r, d+1, A);
  app(&SHT, p, r); dfs(r, d+1, A);
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: %s T_MAX J_MAX N_CENTERS seed\n", argv[0]); return 1; }
  T_MAX = atoi(argv[1]); J_MAX = atoi(argv[2]); NC = atoi(argv[3]);
  unsigned seed = (unsigned)atoi(argv[4]);
  if (NC > 64 || NC < 2 || T_MAX > 40 || J_MAX > 4096) { fprintf(stderr, "range\n"); return 1; }
  double r = 1/sqrt(2.0);
  Tm = (M3){{r,-r,0, r,r,0, 0,0,1}};
  Hm = (M3){{0,0,1, 0,-1,0, 1,0,0}};
  Sm = (M3){{0,-1,0, 1,0,0, 0,0,1}};
  HT = mul(Hm,Tm); SHT = mul(Sm,HT);
  int nc = 0;
  int perm[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
  int psign[6] = {1,-1,-1,1,1,-1};
  for (int pi=0; pi<6; pi++) for (int sg=0; sg<8; sg++) {
    int s0=(sg&1)?-1:1, s1=(sg&2)?-1:1, s2=(sg&4)?-1:1;
    if (psign[pi]*s0*s1*s2 != 1) continue;
    M3 c; memset(&c,0,sizeof c);
    int sgn[3]={s0,s1,s2};
    for (int i=0;i<3;i++) c.m[3*i+perm[pi][i]] = sgn[i];
    CL[nc++] = c;
  }
  if (nc != 24) { fprintf(stderr,"clifford %d\n", nc); return 1; }
  for (int t=0;t<=T_MAX;t++) { eps2[t] = pow(2.0, -0.8*t); thr[t] = 1.0 - 0.5*eps2[t]; }
  cents = malloc(3*NC*sizeof(double));
  srand(seed);
  cents[0]=0; cents[1]=0; cents[2]=1;             // center 0: north pole
  { double z = 2.0*rand()/RAND_MAX-1.0, ph=2*M_PI*rand()/RAND_MAX, s=sqrt(1-z*z);
    cents[3]=s*cos(ph); cents[4]=s*sin(ph); cents[5]=z; }   // center 1: random
  for (int k=2;k<NC;k++) {
    double z = 2.0*rand()/RAND_MAX - 1.0, ph = 2*M_PI*rand()/RAND_MAX, s = sqrt(1-z*z);
    cents[3*k]=s*cos(ph); cents[3*k+1]=s*sin(ph); cents[3*k+2]=z;
  }
  for (int th=0; th<NTH; th++) for (int t=0;t<=T_MAX;t++) {
    acc[th].wcnt[t]=0;
    for (int k=0;k<NC;k++) { acc[th].cnt[t][k]=0; acc[th].sumx[t][k]=0; }
    acc[th].lam0[t] = calloc(J_MAX+1, sizeof(double));
    acc[th].lam1[t] = calloc(J_MAX+1, sizeof(double));
  }
  double t0 = omp_get_wtime();
  int D0 = 0;
  long long ntask = 24LL << D0;
  #pragma omp parallel for schedule(dynamic,1)
  for (long long tk=0; tk<ntask; tk++) {
    int ci = (int)(tk >> D0), bits = (int)(tk & ((1<<D0)-1));
    int tid = omp_get_thread_num();
    Acc *A = &acc[tid];
    double p[3];
    double v0[3] = {0,0,1};
    app(&CL[ci], v0, p);
    for (int i=0;i<D0;i++) { double q[3]; app((bits>>i)&1 ? &SHT : &HT, p, q); memcpy(p,q,sizeof p); }
    if (D0 <= T_MAX) dfs(p, D0, A);
  }
  double t1 = omp_get_wtime();
  // reduce
  long long W[64]; long long C[64][64]; double S[64][64];
  double **L0 = malloc((T_MAX+1)*sizeof(double*));
  double **L1 = malloc((T_MAX+1)*sizeof(double*));
  for (int t=0;t<=T_MAX;t++) { L0[t]=calloc(J_MAX+1,sizeof(double)); L1[t]=calloc(J_MAX+1,sizeof(double)); }
  for (int t=0;t<=T_MAX;t++) { W[t]=0; for (int k=0;k<NC;k++){C[t][k]=0;S[t][k]=0;} }
  for (int th=0; th<NTH; th++) {
    for (int t=0;t<=T_MAX;t++) {
      W[t]+=acc[th].wcnt[t];
      for (int k=0;k<NC;k++){ C[t][k]+=acc[th].cnt[t][k]; S[t][k]+=acc[th].sumx[t][k]; }
      for (int j=0;j<=J_MAX;j++){ L0[t][j]+=acc[th].lam0[t][j]; L1[t][j]+=acc[th].lam1[t][j]; }
    }
  }
  printf("# T_MAX=%d J_MAX=%d NC=%d seed=%u threads=%d time=%.2fs\n", T_MAX,J_MAX,NC,seed,NTH,t1-t0);
  printf("# tau eps_tau #words(cum) cap0 cap1 maxcap(k) sum|c_j||lam0| sum|c_j||lam1| det vol Ramanujan  partialsum0 partialsum1\n");
  long long cumw=0;
  for (int t=0;t<=T_MAX;t++) {
    cumw += W[t];
    double eps = sqrt(eps2[t]);
    long long maxc=0; int argmax=0;
    for (int k=0;k<NC;k++) if (C[t][k]>maxc){maxc=C[t][k];argmax=k;}
    // cap Legendre coefficients c_j for a=1-eps^2/2, j=0..J_MAX
    double a = 1.0 - 0.5*eps2[t];
    double Pm=1.0, Pc=a;                 // P_0(a), P_1(a)
    double *Pj = malloc((J_MAX+3)*sizeof(double));
    Pj[0]=1.0; Pj[1]=a;
    for (int j=1;j<=J_MAX+1;j++) Pj[j+1]=((2*j+1)*a*Pj[j]-j*Pj[j-1])/(j+1);
    double B0=0,B1=0,S0s=0,S1s=0;
    for (int j=0;j<=J_MAX;j++) {
      double cj;
      if (j==0) cj = 1.0-a;
      else cj = 0.5*(Pj[j-1]-Pj[j+1]);
      B0 += fabs(cj)*fabs(L0[t][j]);
      B1 += fabs(cj)*fabs(L1[t][j]);
      S0s += cj*L0[t][j];
      S1s += cj*L1[t][j];
    }
    printf("%3d %.6e %12lld %6lld %6lld %8lld(k=%d) %.4e %.4e %.4e %.4e %.4e %.6e %.6e\n",
      t, eps, cumw, C[t][0], C[t][1], maxc, argmax, B0, B1, 1.0/eps, pow(2.0,t/5.0), pow(2.0,0.5*t), S0s, S1s);
    free(Pj);
  }
  printf("#\n# lambda_j(tau,zhat)/2^{tau/2}, j=0..12 (left)  and lambda_j(tau,c_random)/2^{tau/2} (right)\n");
  printf("# tau   j0        j2        j4        j6        j8        j10       j12   |  j0        j2        j4        j6        j8        j10       j12\n");
  for (int t=0;t<=T_MAX;t++) {
    double nrm = pow(2.0, 0.5*t);
    printf("%4d", t);
    for (int j=0;j<=12;j+=2) printf(" %+.4e", L0[t][j]/nrm);
    printf("   |");
    for (int j=0;j<=12;j+=2) printf(" %+.4e", L1[t][j]/nrm);
    printf("\n");
  }
  printf("#\n# full lambda_j for tau=%d: j lambda0 lambda0/2^{t/2} lambda1 lambda1/2^{t/2}\n", T_MAX);
  for (int j=0;j<=J_MAX;j++) printf("%d %.10e %.6f %.10e %.6f\n", j, L0[T_MAX][j], L0[T_MAX][j]/pow(2.0,0.5*T_MAX), L1[T_MAX][j], L1[T_MAX][j]/pow(2.0,0.5*T_MAX));
  return 0;
}
