// u=a+b*w+c*w^2+d*w^3, w=exp(i*pi/4), |u|^2=A+B*sqrt(2).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
#ifdef _OPENMP
#include <omp.h>
#endif
#ifdef __APPLE__
#include <pthread/qos.h>
#endif

static const double SQ2 = 1.41421356237309504880;
static int64_t P;
static int64_t *off;
static int32_t *bm;

static inline int64_t midx(int64_t A, int64_t B) { return off[A] + B + bm[A]; }

static inline int isrep(int64_t a, int64_t b, int64_t c, int64_t d) {
  if (a == 0 && b == d) return 0;  // x == 0 exactly
  double x = a + (b - d) / SQ2, y = c + (b + d) / SQ2;
  if (!(x > 0)) return 0;
  if (!(c == 0 && b == -d) && !(y > 0)) return 0;  // y >= 0 (exact zero handled)
  if (a == c && d == 0) return 0;                  // y == x exactly
  return y < x;
}

typedef struct { int16_t c[4]; } Spin;

static void product(const Spin *u, const Spin *v, int *e) {
  // e[0]+...+e[3]*w^3 = conjugate(u)*v, w^4=-1.
  memset(e, 0, 4*sizeof(int));
  for (int i=0; i<4; ++i)
    for (int j=0; j<4; ++j) {
      int l = j-i;
      e[(l+4)%4] += (l<0 ? -1 : 1)*u->c[i]*v->c[j];
    }
}

static int height(int a[3], int b[3], int k) {
  // (a+b*sqrt(2))/2^k, divided by sqrt(2) in the numerator at each step.
  int s=2*k;
  while (s>0 && !((a[0]|a[1]|a[2]) & 1)) {
    for (int i=0; i<3; ++i) {
      int tmp=a[i]/2;
      a[i]=b[i];
      b[i]=tmp;
    }
    --s;
  }
  return s;
}

int64_t cap_states(int cost, int64_t capacity, double *xyz, int16_t *heights) {
  if (cost < 0 || cost > 18 || capacity < 2) return -1;
  int K=cost/2+3;
  P = (int64_t)1 << K;
  // m = A + B sqrt2 with 0 <= sigma_{1,2}(m) <= 2^k  <=>  |B| sqrt2 <= min(A, P-A)
  off = malloc((P + 2) * sizeof(int64_t));
  bm = malloc((P + 1) * sizeof(int32_t));
  int64_t acc = 0;
  for (int64_t A = 0; A <= P; A++) {
    int64_t M = A < P - A ? A : P - A;
    int64_t b = (int64_t)floor(M / SQ2);
    while (2 * (b + 1) * (b + 1) <= M * M) b++;
    while (b > 0 && 2 * b * b > M * M) b--;
    bm[A] = (int32_t)b;
    off[A] = acc;
    acc += 2 * b + 1;
  }
  off[P + 1] = acc;
  int64_t NM = acc;
  uint32_t *cnt = calloc(NM, sizeof(uint32_t));
  uint32_t *beg = malloc((NM + 1) * sizeof(uint32_t));
  int64_t R = (int64_t)floor(sqrt((double)P));
  while ((R + 1) * (R + 1) <= P) R++;

  // beg[m]..beg[m+1] indexes the representatives with norm m.
  int64_t nrep = 0;
  Spin *repr = NULL;
  for (int pass = 0; pass < 2; pass++) {
    int64_t nrep_ = 0;
#pragma omp parallel reduction(+ : nrep_)
    {
#ifdef __APPLE__
      pthread_set_qos_class_self_np(QOS_CLASS_BACKGROUND,0);
#endif
#pragma omp for schedule(dynamic, 1)
    for (int64_t a = -R; a <= R; a++)
      for (int64_t b = -R; b <= R; b++) {
        int64_t s2 = a * a + b * b;
        if (s2 > P) continue;
        for (int64_t c = -R; c <= R; c++) {
          int64_t s3 = s2 + c * c;
          if (s3 > P) continue;
          int64_t dm = (int64_t)floor(sqrt((double)(P - s3)));
          while ((dm + 1) * (dm + 1) <= P - s3) dm++;
          while (dm * dm > P - s3) dm--;
          for (int64_t d = -dm; d <= dm; d++) {
            int64_t A = s3 + d * d, B = a * b + b * c + c * d - d * a, Q = P - A;
            if (2 * B * B > Q * Q) continue;
            if (!isrep(a, b, c, d)) continue;
            nrep_++;
            int64_t im = midx(A, B);
            if (pass == 0) {
              __atomic_fetch_add(&cnt[im], 1u, __ATOMIC_RELAXED);
            } else {
              uint32_t k = __atomic_sub_fetch(&cnt[im], 1u, __ATOMIC_RELAXED);
              repr[beg[im]+k] = (Spin){{a,b,c,d}};
            }
          }
        }
      }
    }
    if (pass == 0) {
      nrep = nrep_;
      if (nrep >= 4294967295LL) {
        return -3;
      }
      beg[0] = 0;
      for (int64_t i = 0; i < NM; i++) beg[i + 1] = beg[i] + cnt[i];
      repr = malloc(nrep * sizeof(Spin));
    }
  }
  free(cnt);
  int64_t nout = 0;
  for (int pole=-1; pole<=1; pole+=2) {
    xyz[3*nout]=xyz[3*nout+1]=0;
    xyz[3*nout+2]=pole;
    heights[nout++]=0;
  }
  for (int64_t A=0; A<=P; ++A) {
    for (int64_t B=-bm[A]; B<=bm[A]; ++B) {
      int64_t im=midx(A,B), ip=midx(P-A,-B);
      for (uint32_t i=beg[im]; i<beg[im+1]; ++i)
        for (uint32_t j=beg[ip]; j<beg[ip+1]; ++j) {
          int e[4];
          product(&repr[i],&repr[j],e);
          for (int parity=0; parity<2; ++parity) {
            int a[3]={2*e[0],2*e[2],(int)(2*A-P)};
            int b[3]={e[1]-e[3],e[1]+e[3],(int)(2*B)};
            int h=height(a,b,K);
            if (h<=cost) {
              if (nout+4>capacity) return -2;
              double den=exp2(-0.5*h);
              double x=(a[0]+b[0]*SQ2)*den, y=(a[1]+b[1]*SQ2)*den;
              double z=(a[2]+b[2]*SQ2)*den;
              for (int phase=0; phase<4; ++phase) {
                xyz[3*nout]=x;
                xyz[3*nout+1]=y;
                xyz[3*nout+2]=z;
                heights[nout++]=h;
                double old=x;
                x=-y;
                y=old;
              }
            }
            int last=e[3];
            e[3]=e[2]; e[2]=e[1]; e[1]=e[0]; e[0]=-last;
          }
        }
    }
  }
  free(off); free(bm); free(beg); free(repr);
  return nout;
}

int main(int argc, char **argv) {
  if (argc != 2) return 1;
  int cost = atoi(argv[1]);
  if (cost < 0 || cost > 18) return 1;
#ifdef __APPLE__
  pthread_set_qos_class_self_np(QOS_CLASS_BACKGROUND,0);
#endif
  int64_t n = 12LL*(1LL << cost)-6;
  double *xyz = malloc(3*n*sizeof(double));
  int16_t *heights = malloc(n*sizeof(int16_t));
  if (!xyz || !heights || cap_states(cost,n,xyz,heights) != n) return 2;
  double eps = exp2(-2.*cost/5), radius = 2*sin(eps/2);
  double volume = n*pow(sin(eps/2),2), x,y,z;
  while (scanf("%lf %lf %lf",&x,&y,&z) == 3) {
    double norm = hypot(hypot(x,y),z);
    if (!(norm > 0) || !isfinite(norm)) return 1;
    x /= norm; y /= norm; z /= norm;
    int64_t count = 0;
    for (int64_t i=0; i<n; ++i) {
      double dx=xyz[3*i]-x, dy=xyz[3*i+1]-y, dz=xyz[3*i+2]-z;
      count += dx*dx+dy*dy+dz*dz <= radius*radius;
    }
    printf("%d,%.17g,%.17g,%.17g,%.17g,%lld,%.17g,%.17g\n",
           cost,eps,x,y,z,(long long)count,volume,count/volume);
  }
  free(xyz);
  free(heights);
  return 0;
}
