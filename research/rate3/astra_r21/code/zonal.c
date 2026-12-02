// G_t = parity ball: projective Clifford+T words of minimal T-count s <= t, s = t (mod 2); |G_t| = 24(2^{t+1}-1).
// S_j = sum_{g in G_t} P_j(<x, R(g) y>),  K_{j,t} = (2j+1)/24 S_j,  E_t(J) = sum_{2<=j<=J, j even} |K_j|^2/(2j+1).
// Words in Matsumoto-Amano form (T|e)(HT|SHT)^m C as in orbit.c.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#ifdef _OPENMP
#include <omp.h>
#else
static int omp_get_max_threads(void) { return 1; }
static int omp_get_thread_num(void) { return 0; }
#endif
#ifdef __APPLE__
#include <pthread/qos.h>
#endif

typedef struct { double m[9]; } M3;
static M3 mul(M3 a, M3 b) {
  M3 c;
  for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++) c.m[3 * i + j] = a.m[3 * i] * b.m[j] + a.m[3 * i + 1] * b.m[3 + j] + a.m[3 * i + 2] * b.m[6 + j];
  return c;
}
static inline void app(const M3 *a, const double *p, double *q) {
  for (int i = 0; i < 3; i++) q[i] = a->m[3 * i] * p[0] + a->m[3 * i + 1] * p[1] + a->m[3 * i + 2] * p[2];
}

enum { B = 64 };
static M3 Tm, HT, SHT, CL[24];
static int T_MAX, JMAX;
static double X[3];

typedef struct {
  double *S;
  double buf[B];
  int nb;
  long long cnt;
} Acc;

static void flush(Acc *a) {
  int n = a->nb;
  if (!n) return;
  double p0[B], p1[B], u[B];
  for (int i = 0; i < n; i++) {
    u[i] = a->buf[i];
    p0[i] = 1.0;
    p1[i] = u[i];
  }
  double s0 = 0, s1 = 0;
  for (int i = 0; i < n; i++) {
    s0 += p0[i];
    s1 += p1[i];
  }
  a->S[0] += s0;
  if (JMAX >= 1) a->S[1] += s1;
  for (int j = 1; j < JMAX; j++) {
    double c1 = (2.0 * j + 1) / (j + 1), c2 = (double)j / (j + 1), s = 0;
    for (int i = 0; i < n; i++) {
      double p2 = c1 * u[i] * p1[i] - c2 * p0[i];
      p0[i] = p1[i];
      p1[i] = p2;
      s += p2;
    }
    a->S[j + 1] += s;
  }
  a->nb = 0;
}
static inline void emit(Acc *a, const double *p) {
  a->buf[a->nb++] = X[0] * p[0] + X[1] * p[1] + X[2] * p[2];
  a->cnt++;
  if (a->nb == B) flush(a);
}
// node at depth d (d syllables): T-count d; T*node: T-count d+1
static void dfs(Acc *a, const double *p, int d) {
  double q[3];
  if ((d & 1) == (T_MAX & 1)) emit(a, p);
  if (d + 1 <= T_MAX) {
    if (((d + 1) & 1) == (T_MAX & 1)) {
      app(&Tm, p, q);
      emit(a, q);
    }
    app(&HT, p, q);
    dfs(a, q, d + 1);
    app(&SHT, p, q);
    dfs(a, q, d + 1);
  }
}

int main(int argc, char **argv) {
#ifdef __APPLE__
  pthread_set_qos_class_self_np(QOS_CLASS_BACKGROUND, 0);
#endif
  if (argc < 9) {
    fprintf(stderr, "usage: %s t Jmax x1 x2 x3 y1 y2 y3\n", argv[0]);
    return 1;
  }
  T_MAX = atoi(argv[1]);
  JMAX = atoi(argv[2]);
  if (T_MAX < 0 || T_MAX > 30 || JMAX < 0 || JMAX > 2000) return 1;
  double Y[3];
  for (int i = 0; i < 3; i++) X[i] = atof(argv[3 + i]), Y[i] = atof(argv[6 + i]);
  double nx = sqrt(X[0] * X[0] + X[1] * X[1] + X[2] * X[2]), ny = sqrt(Y[0] * Y[0] + Y[1] * Y[1] + Y[2] * Y[2]);
  if (!(nx > 0 && ny > 0) || !isfinite(nx) || !isfinite(ny)) return 1;
  for (int i = 0; i < 3; i++) X[i] /= nx, Y[i] /= ny;
  double r = 1 / sqrt(2.0);
  Tm = (M3){{r, -r, 0, r, r, 0, 0, 0, 1}};
  M3 Hm = (M3){{0, 0, 1, 0, -1, 0, 1, 0, 0}}, Sm = (M3){{0, -1, 0, 1, 0, 0, 0, 0, 1}};
  HT = mul(Hm, Tm);
  SHT = mul(Sm, HT);
  int nc = 0, perm[6][3] = {{0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}}, psign[6] = {1, -1, -1, 1, 1, -1};
  for (int pi = 0; pi < 6; pi++)
    for (int sg = 0; sg < 8; sg++) {
      int sgn[3] = {(sg & 1) ? -1 : 1, (sg & 2) ? -1 : 1, (sg & 4) ? -1 : 1};
      if (psign[pi] * sgn[0] * sgn[1] * sgn[2] != 1) continue;
      M3 c;
      memset(&c, 0, sizeof c);
      for (int i = 0; i < 3; i++) c.m[3 * i + perm[pi][i]] = sgn[i];
      CL[nc++] = c;
    }
  int D0 = T_MAX < 8 ? T_MAX : 8, ntask = 24 << D0;
  int nth = omp_get_max_threads();
  double *Sall = calloc((size_t)nth * (JMAX + 1), sizeof(double));
  long long total = 0;

#pragma omp parallel reduction(+ : total)
  {
#ifdef __APPLE__
    pthread_set_qos_class_self_np(QOS_CLASS_BACKGROUND, 0);
#endif
    Acc a;
    a.S = Sall + (size_t)omp_get_thread_num() * (JMAX + 1);
    a.nb = 0;
    a.cnt = 0;
    // shallow nodes (depth < D0) and their T-children: emitted once, by task 0 of each Clifford
#pragma omp for schedule(dynamic, 1)
    for (int tk = 0; tk < ntask; tk++) {
      int c = tk >> D0, bits = tk & ((1 << D0) - 1);
      double p[3], q[3];
      app(&CL[c], Y, p);
      if (bits == 0) {
        int cnt = 1;
        double *lev = malloc(3 * sizeof(double));
        memcpy(lev, p, 3 * sizeof(double));
        for (int d = 0; d < D0; d++) {
          double *nxt = malloc(2 * cnt * 3 * sizeof(double));
          for (int i = 0; i < cnt; i++) {
            double *pp = lev + 3 * i;
            if ((d & 1) == (T_MAX & 1)) emit(&a, pp);
            if (d + 1 <= T_MAX && ((d + 1) & 1) == (T_MAX & 1)) {
              app(&Tm, pp, q);
              emit(&a, q);
            }
            app(&HT, pp, nxt + 6 * i);
            app(&SHT, pp, nxt + 6 * i + 3);
          }
          free(lev);
          lev = nxt;
          cnt *= 2;
        }
        free(lev);
      }
      for (int i = 0; i < D0; i++) {
        app((bits >> i) & 1 ? &SHT : &HT, p, q);
        memcpy(p, q, sizeof p);
      }
      if (D0 <= T_MAX) dfs(&a, p, D0);
    }
    flush(&a);
    total += a.cnt;
  }
  for (int t = 1; t < nth; t++)
    for (int j = 0; j <= JMAX; j++) Sall[j] += Sall[(size_t)t * (JMAX + 1) + j];
  long long expect = 24LL * ((1LL << (T_MAX + 1)) - 1);
  if (total != expect) return 2;
  double energy = 0.0;
  for (int j = 0; j <= JMAX; j++) {
    if (j >= 2 && j % 2 == 0)
      energy += (2.0*j+1) * (Sall[j]/24) * (Sall[j]/24);
    printf("%d,%.17g,%.17g\n", j, Sall[j], energy);
  }
  free(Sall);
  return 0;
}

// R[m/4,k/4] in the real cosine basis, R the compression of R_y(pi/2).
int quarter_turn(int j, double *out) {
  if (j < 0 || j > 2000 || j % 2) return 1;
  const int n = j / 4 + 1;
  double v[2002], edge[2002];
  for (int m = 0; m <= j; ++m)
    edge[m] = sqrt((double)(j + m) * (j - m + 1));
  edge[j + 1] = 0;
  for (int k = 0; k <= j; k += 4) {
    v[j + 1] = 0;
    v[j] = 1;
    for (int m = j; m > 0; --m) {
      v[m-1] = (2.0 * k * v[m] - edge[m+1] * v[m+1]) / edge[m];
      if (fabs(v[m-1]) > 1e90)
        for (int i = m-1; i <= j; ++i) v[i] = ldexp(v[i], -280);
    }
    double norm = v[0]*v[0];
    for (int m = 1; m <= j; ++m) norm += 2*v[m]*v[m];
    double scale = sqrt((k == 0 ? 1.0 : 2.0)/norm);
    for (int m = 0; m <= j; m += 4)
      out[(m/4)*n+k/4] = (m == 0 ? 1 : sqrt(2.0))*scale*v[m];
  }
  return 0;
}
