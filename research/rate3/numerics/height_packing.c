// height_packing.c -- round dsh5: the norm-form height h(v) = |s1(v)|^2 |s2(v)|^2 of a difference
// v = w - w' of two Clifford+T numerators w,w' in the quaternion model w = u + j t, (u,t) in Z[zeta_8]^2.
//
// States: (u,t) in Z[zeta_8]^2 with |u|^2 + |t|^2 = 2^k in both embeddings, where
//   sigma1(u) = a + (b-d)/sqrt2 + i (c + (b+d)/sqrt2),   sigma2(u) = a - (b-d)/sqrt2 + i (c - (b+d)/sqrt2).
// The 4-vector of the state is (Re s1u, Im s1u, Re s1t, Im s1t) in R^4 (and likewise with s2);
// its Bloch vector is (sqrt(1-z^2)cos phi, sqrt(1-z^2) sin phi, z), z=(|s1u|^2-|s1t|^2)/P,
// phi = arg s1t - arg s1u.
//
// For two states w,w':  q(v) = |s1(v)|^2 in Z[sqrt2] and h := |s1(v)|^2 |s2(v)|^2 = |N(q(v))| in Z.
//
// usage: ./height_packing k ncaps seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>

static const double SQ2 = 1.41421356237309504880;
static int P;
static double EPS, RP, S2P;

typedef struct { int a,b,c,d; int A,B; } Q4;

static Q4 *U; static long NU, CU;
static Q4 *T; static long NT, CT;

static inline void normAB(int a,int b,int c,int d,int*A,int*B){
  *A = a*a+b*b+c*c+d*d;
  *B = a*b+b*c+c*d-d*a;
}
static inline int okAB(int A,int B){
  double t = fabs((double)B)*SQ2;
  return (t <= (double)A + 1e-9) && (t <= (double)(P-A) + 1e-9);
}
static inline void state8(const Q4*u, const Q4*t, double*s1, double*s2){
  double b1=u->b, d1=u->d, b2=t->b, d2=t->d;
  s1[0] = u->a + (b1-d1)*S2P;
  s1[1] = u->c + (b1+d1)*S2P;
  s1[2] = t->a + (b2-d2)*S2P;
  s1[3] = t->c + (b2+d2)*S2P;
  s2[0] = u->a - (b1-d1)*S2P;
  s2[1] = u->c - (b1+d1)*S2P;
  s2[2] = t->a - (b2-d2)*S2P;
  s2[3] = t->c - (b2+d2)*S2P;
}
static inline void bloch(const double*s1, double*B){
  double pu = s1[0]*s1[0]+s1[1]*s1[1], pt = s1[2]*s1[2]+s1[3]*s1[3];
  double z = (pu-pt)/(double)P;
  double phi = atan2(s1[3],s1[2]) - atan2(s1[1],s1[0]);
  double r = sqrt(fmax(0.0,1.0-z*z));
  B[0]=r*cos(phi); B[1]=r*sin(phi); B[2]=z;
}
static int cmpQ(const void*x,const void*y){
  const Q4*p=x,*q=y;
  if(p->A!=q->A) return p->A<q->A?-1:1;
  if(p->B!=q->B) return p->B<q->B?-1:1;
  return 0;
}
static int cmpD(const void*x,const void*y){ double a=*(const double*)x,b=*(const double*)y; return a<b?-1:(a>b?1:0); }

typedef struct { double s1[4], s2[4], B[3]; } Pt;

int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage: %s k ncaps seed\n",argv[0]); return 1; }
  int k = atoi(argv[1]), ncaps = atoi(argv[2]); srand((unsigned)atoi(argv[3]));
  P = 1<<k; S2P = 1.0/SQ2; RP = sqrt((double)P);
  EPS = pow(2.0, -0.8*(double)k);
  int R = (int)sqrt((double)P)+1;
  CU=CT=1<<20; U=malloc(sizeof(Q4)*CU); T=malloc(sizeof(Q4)*CT);
  NU=NT=0;
  for(int a=-R;a<=R;a++)for(int b=-R;b<=R;b++)for(int c=-R;c<=R;c++)for(int d=-R;d<=R;d++){
    int A,B; normAB(a,b,c,d,&A,&B);
    if(A==0||A>P||!okAB(A,B)) continue;
    Q4 q={a,b,c,d,A,B};
    if(2*A<=P){ if(NU>=CU){CU*=2;U=realloc(U,sizeof(Q4)*CU);} U[NU++]=q; }
    else { if(NT>=CT){CT*=2;T=realloc(T,sizeof(Q4)*CT);} T[NT++]=q; }
  }
  fprintf(stderr,"k=%d P=%d R'=%.3f eps=%.6g #u=%ld #t=%ld\n",k,P,RP,EPS,NU,NT);
  qsort(U,NU,sizeof(Q4),cmpQ); qsort(T,NT,sizeof(Q4),cmpQ);

  size_t cap=(size_t)NU*80+1024, n=0; Pt*pts=malloc(sizeof(Pt)*cap);
  for(long i=0;i<NU;i++){
    int At=P-U[i].A, Bt=-U[i].B;
    long lo=0,hi=NT-1,pos=-1;
    while(lo<=hi){ long mid=(lo+hi)/2;
      if(T[mid].A<At||(T[mid].A==At&&T[mid].B<Bt)) lo=mid+1;
      else if(T[mid].A==At&&T[mid].B==Bt){pos=mid;hi=mid-1;}
      else hi=mid-1; }
    if(pos<0) continue;
    for(long j=pos;j<NT&&T[j].A==At&&T[j].B==Bt;j++){
      if(n+1>cap){cap=cap*2+1024;pts=realloc(pts,sizeof(Pt)*cap);}
      state8(&U[i],&T[j],pts[n].s1,pts[n].s2); bloch(pts[n].s1,pts[n].B); n++;
    }
  }
  printf("# k=%d  states enumerated %zu (each state 16x: 8 fibre copies x +-)\n",k,n);

  // (1) integrality of h over random pairs
  long bad=0; double hmin=1e300,hmax=0;
  for(long s=0;s<2000000;s++){
    size_t i=(size_t)((double)rand()/RAND_MAX*(n-1)), j=(size_t)((double)rand()/RAND_MAX*(n-1));
    if(i==j) continue;
    double q1=0,q2=0;
    for(int t=0;t<4;t++){ double d1=pts[i].s1[t]-pts[j].s1[t], d2=pts[i].s2[t]-pts[j].s2[t]; q1+=d1*d1; q2+=d2*d2; }
    double h=q1*q2, r=rint(h);
    if(fabs(h-r)>1e-6*fmax(1.0,h)) bad++;
    if(r<hmin)hmin=r; if(r>hmax)hmax=r;
  }
  printf("# h over 2e6 random pairs: non-integer %ld ; min %.0f ; max %.4g\n",bad,hmin,hmax);

  // (2) caps
  double chrd=2.0*sin(EPS/2.0);
  printf("# ncaps=%d eps=%.6g  R'=%.3f  delta=eps*R'=%.4g  vol=P^2*eps^2=%.3f  1/eps=%.3f  R'^4 delta^2=%.3g\n",
         ncaps,EPS,RP,EPS*RP,RP*RP*RP*RP*EPS*EPS,1.0/EPS,RP*RP*RP*RP*(EPS*RP)*(EPS*RP));
  printf("#  cap  npts   D_s1       h_min     R'D/sqrt(hmin)   h_med      h_max      min_s2_sep\n");
  for(int cc=0;cc<ncaps;cc++){
    size_t ic=(size_t)((double)rand()/RAND_MAX*(n-1));
    double Bc[3]={pts[ic].B[0],pts[ic].B[1],pts[ic].B[2]};
    size_t *idx=malloc(sizeof(size_t)*8192); int m=0,mc=8192;
    for(size_t i=0;i<n;i++){
      double dx=pts[i].B[0]-Bc[0],dy=pts[i].B[1]-Bc[1],dz=pts[i].B[2]-Bc[2];
      if(dx*dx+dy*dy+dz*dz<=chrd*chrd){ if(m>=mc){mc*=2;idx=realloc(idx,sizeof(size_t)*mc);} idx[m++]=i; }
    }
    if(m<2){free(idx);continue;}
    // sort by (z,phi) key to dedupe
    double *key=malloc(sizeof(double)*m);
    for(int i=0;i<m;i++) key[i]=atan2(pts[idx[i]].B[1],pts[idx[i]].B[0])+10.0*pts[idx[i]].B[2];
    for(int i=0;i<m;i++)for(int j=i+1;j<m;j++) if(key[j]<key[i]){
      double tk=key[i];key[i]=key[j];key[j]=tk; size_t ti=idx[i];idx[i]=idx[j];idx[j]=ti; }
    int w=0;
    for(int i=0;i<m;i++){
      int dup=0;
      for(int j=w-1;j>=0;j--){
        double dx=pts[idx[i]].B[0]-pts[idx[j]].B[0];
        double dy=pts[idx[i]].B[1]-pts[idx[j]].B[1];
        double dz=pts[idx[i]].B[2]-pts[idx[j]].B[2];
        if(dx*dx+dy*dy+dz*dz<1e-20){dup=1;break;}
        if(key[i]-key[j]>1e-9) break;
      }
      if(!dup) idx[w++]=idx[i];
    }
    m=w; free(key);
    if(m<2){free(idx);continue;}
    long np=(long)m*(m-1)/2; double *hs=malloc(sizeof(double)*np);
    double Dmax=0,hmin2=1e300,sep2=1e300; long q=0;
    for(int i=0;i<m;i++)for(int j=i+1;j<m;j++){
      double q1=0,q2=0;
      for(int t=0;t<4;t++){ double d1=pts[idx[i]].s1[t]-pts[idx[j]].s1[t], d2=pts[idx[i]].s2[t]-pts[idx[j]].s2[t];
                            q1+=d1*d1; q2+=d2*d2; }
      double d1=sqrt(q1),d2=sqrt(q2);
      if(d1>Dmax)Dmax=d1; if(d2<sep2)sep2=d2;
      hs[q++]=q1*q2; if(q1*q2<hmin2)hmin2=q1*q2;
    }
    qsort(hs,q,sizeof(double),cmpD);
    double hmed=hs[q/2], hmax2=hs[q-1];
    printf("  %3d  %5d  %.4e  %.3e  %.4e         %.3e  %.3e  %.3e\n",
           cc,m,Dmax,hmin2,RP*Dmax/sqrt(hmin2),hmed,hmax2,sep2);
    free(hs); free(idx);
  }
  free(U);free(T);free(pts); return 0;
}
