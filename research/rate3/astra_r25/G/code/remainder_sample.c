#include <math.h>
#include <stdint.h>
#include <stdlib.h>

typedef struct {double theta,u; int index;} Latitude;

static int compare_theta(const void *a,const void *b){
    double x=((const Latitude*)a)->theta,y=((const Latitude*)b)->theta;
    return (x>y)-(x<y);
}
static uint64_t gcd64(uint64_t a,uint64_t b){
    while(b){uint64_t v=a%b;a=b;b=v;} return a;
}
static int evenval(int a){return a?__builtin_ctz((unsigned int)abs(a)):31;}
static int short_word(const int *g,const int *h,int t,int s0){
    int64_t mask=(1LL<<(t-s0))-1;
    for(int y=0;y<3;y++)for(int x=0;x<3;x++){
        int64_t a=0,b=0;
        for(int k=0;k<3;k++){
            int64_t ha=h[6*y+2*k],hb=h[6*y+2*k+1];
            int64_t ga=g[6*x+2*k],gb=g[6*x+2*k+1];
            a+=ha*ga+2*hb*gb;b+=ha*gb+hb*ga;
        }
        if((a&mask)||(b&mask))return 0;
    }
    return 1;
}
static double kernel(double x,double y,int deg,const double *weights){
    double prev=1.,cur=x,old=1.,now=y,total=1.+weights[1]*x*y;
    for(int j=2;j<=deg;j++){
        double a=((2*j-1)*x*cur-(j-1)*prev)/j,b=((2*j-1)*y*now-(j-1)*old)/j;
        total+=weights[j]*a*b;prev=cur;cur=a;old=now;now=b;
    }
    return total;
}
static void sort_rows(int n,int t,const int *m,const double *x,Latitude *rows){
    for(int k=0;k<n;k++){
        double u=0.;
        for(int d=0;d<3;d++)u+=x[d]*(m[k*18+6*d+4]+sqrt(2.)*m[k*18+6*d+5])/exp2(t/2.);
        rows[k].u=fmax(-1.,fmin(1.,u));
        rows[k].theta=acos(rows[k].u);rows[k].index=k;
    }
    qsort(rows,n,sizeof(Latitude),compare_theta);
}

void sample(int t,int n,const int *A,const int *B,const double *x,
            double radius,int nc,const double *front,int deg,const double *freq,double *sums){
    const double rt=sqrt(2.), N=exp2(t),den=sqrt(N),w=exp2(-21*t/11.),z=exp2(-10*t/11.),J=exp2(4*t/11.);
    Latitude *a=malloc(n*sizeof(Latitude)),*b=malloc(n*sizeof(Latitude));
    if(!a||!b)abort();
    sort_rows(n,t,A,x,a);sort_rows(n,t,B,x,b);
    int lo=0,hi=0,s0=3*t/11;
    for(int r=0;r<n;r++){
        const int *g=A+18*a[r].index;
        while(lo<n && b[lo].theta<a[r].theta-16./J)lo++;
        while(hi<n && b[hi].theta<=a[r].theta+16./J)hi++;
        double R=fmax(sin(a[r].theta),1./J);
        for(int c=lo;c<hi;c++){
            const int *h=B+18*b[c].index;
            int aa[6],bb[6]; double eta=0.,plus=0.,dt=0.,conj=0.;
            for(int k=0;k<3;k++){
                int v=g[6*k+4]-h[6*k+4],u=g[6*k+5]-h[6*k+5];
                int vv=g[6*k+4]+h[6*k+4],uu=g[6*k+5]+h[6*k+5];
                double link=(v+rt*u)/den, star=(v-rt*u)/den;
                eta+=x[k]*link; plus+=x[k]*(vv+rt*uu)/den;
                dt+=link*link;conj+=star*star;
                aa[k]=v;bb[k]=u;aa[k+3]=2*u;bb[k+3]=v;
            }
            if(x[0]==0. && x[1]==x[2]){
                int va=g[10]+g[16]-h[10]-h[16],vb=g[11]+g[17]-h[11]-h[17];
                int wa=g[10]+g[16]+h[10]+h[16],wb=g[11]+g[17]+h[11]+h[17];
                eta=x[1]*(va+rt*vb)/den;
                plus=x[1]*(wa+rt*wb)/den;
            }
            eta=fabs(eta);conj=sqrt(conj);
            int id= -1;
            if(fmin(eta,fabs(plus))<=w)id=0;
            if(id<0){
                int v=62;
                for(int k=0;k<3;k++){
                    int av=2*evenval(aa[k]),bv=1+2*evenval(bb[k]);
                    if(av<v)v=av;
                    if(bv<v)v=bv;
                }
                uint64_t content=0;
                double need=eta*dt*conj*conj*conj/(ldexp(w*R,v));
                for(int k=0;k<6;k++){
                    for(int j=0;j<k;j++){
                        int64_t minor=(int64_t)aa[k]*bb[j]-(int64_t)aa[j]*bb[k];
                        content=gcd64(content,(uint64_t)llabs(minor));
                    }
                    if(content && (double)content*content < need)break;
                }
                if((double)content*content >= need)id=1;
            }
            if(id<0 && eta*conj<=z*(1.+1.e-11)){
                double d=sqrt(dt),low=INFINITY;
                for(int k=0;k<nc;k++)low=fmin(low,conj*(front[2*k]*eta+front[2*k+1]*d));
                if(low<=z)id=2;
                else if(radius*eta*conj<=z)id=4;
            }
            if(id<0 || id==4){if(short_word(g,h,t,s0))id=3;}
            if(id>=0){
                sums[id]+=kernel(a[r].u,b[c].u,deg,freq);
                sums[id+5]+=1.;
            }
        }
    }
    free(b);free(a);
}
