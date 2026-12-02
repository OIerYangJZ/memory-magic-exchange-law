#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>

enum { LANES=8, MODES=48 };
static long long offset(int j) {
    long long s=j/2-1;
    return s+s*s/4;
}
static double coeff(const double *v,int j,int k) {
    return v[offset(j)+(k%2?j/8+1:0)+k/2];
}

typedef struct {
    double *a,*b,*v;
    int m;
    double sectoral;
} Mode;

static void prepare(Mode *s,int k,int n,const double *vec) {
    int m=4*k;
    s->m=m;
    double logb=m?lgamma(m+.5)-lgamma(m+1.)-.5*log(M_PI):0.;
    s->sectoral=sqrt((m?2.:1.)*exp(logb));
    for(int j=m;j<=n;j++) {
        if(j>m) {
            double inv=1./sqrt((double)(j-m)*(j+m));
            s->a[j]=(2*j-1)*inv;
            s->b[j]=sqrt((double)(j-1-m)*(j-1+m))*inv;
        }
        if(j>=2 && !(j%2)) s->v[j/2]=coeff(vec,j,k);
    }
}

static void accumulate(const Mode *s,int n,const double *z,const double *lg,
                       const double *phi,double *q,int rowstride) {
    int m=s->m,lev[LANES],scaled=0;
    double cur[LANES],prev[LANES]={0},vis[LANES];
    for(int i=0;i<LANES;i++) {
        double u=m?m*lg[i]:0.;
        lev[i]=isfinite(u)?(int)floor(-u/500.):0;
        scaled+=lev[i]>0;
        vis[i]=lev[i]==0?1.:lev[i]==1?0x1p-500:0.;
        cur[i]=s->sectoral*exp2(u+500.*lev[i])*cos(m*phi[i]);
    }
    if(m) for(int i=0;i<LANES;i++) q[(size_t)(m/2)*rowstride+i]+=s->v[m/2]*(cur[i]*vis[i]);
    for(int j=m+1;j<=n;j+=2) {
        double a1=s->a[j],b1=s->b[j],a2=s->a[j+1],b2=s->b[j+1];
        double v=s->v[(j+1)/2];
        double *dest=q+(size_t)((j+1)/2)*rowstride;
        if(scaled) {
            for(int i=0;i<LANES;i++) {
                double p=a1*z[i]*cur[i]-b1*prev[i];
                cur[i]=a2*z[i]*p-b2*cur[i];prev[i]=p;
                dest[i]+=v*(cur[i]*vis[i]);
            }
            if(((j-m)%16)==1) {
                scaled=0;
                for(int i=0;i<LANES;i++) {
                    if(lev[i]>0 && fmax(fabs(cur[i]),fabs(prev[i]))>0x1p160) {
                        cur[i]*=0x1p-500;prev[i]*=0x1p-500;lev[i]--;
                        vis[i]=lev[i]==0?1.:lev[i]==1?0x1p-500:0.;
                    }
                    scaled+=lev[i]>0;
                }
            }
        } else {
            for(int i=0;i<LANES;i++) {
                double p=a1*z[i]*cur[i]-b1*prev[i];
                cur[i]=a2*z[i]*p-b2*cur[i];prev[i]=p;
                dest[i]+=v*cur[i];
            }
        }
    }
}

/* q[g,l,i] for points 8*g+i, degree 2*l. */
static void synthesis(int n,int num,const double *angle,const int *cap,const double *vec,double *out,int moments) {
    int groups=(num+LANES-1)/LANES, nq=n/2+1;
    double *q=calloc((size_t)groups*nq*LANES,sizeof(double));
    double *pars=calloc((size_t)groups*3*LANES,sizeof(double));
    int *ends=calloc(groups,sizeof(int)),maxcap=0;
    for(int g=0;g<groups;g++) for(int l=0;l<LANES;l++) {
        int i=g*LANES+l;
        if(i>=num) i=num-1;
        double *p=pars+g*3*LANES;
        p[l]=angle[3*i]; p[l+LANES]=angle[3*i+1]; p[l+2*LANES]=angle[3*i+2];
        if(cap[i]>ends[g]) ends[g]=cap[i];
        if(cap[i]>maxcap) maxcap=cap[i];
    }
    double *buf=malloc((size_t)MODES*(2*(n+1)+nq)*sizeof(double));
    if(!buf||!q||!pars) abort();
    for(int k0=0;k0<=maxcap;k0+=MODES) {
        int count=maxcap-k0+1<MODES?maxcap-k0+1:MODES;
        Mode s[MODES];
        #pragma omp parallel for
        for(int d=0;d<count;d++) {
            double *p=buf+(size_t)d*(2*(n+1)+nq);
            s[d].a=p;s[d].b=p+n+1;s[d].v=p+2*(n+1);
            prepare(&s[d],k0+d,n,vec);
        }
        #pragma omp parallel for schedule(dynamic,1)
        for(int g=0;g<groups;g++) {
            const double *a=pars+g*3*LANES;
            for(int d=0;d<count && k0+d<=ends[g];d++)
                accumulate(&s[d],n,a,a+LANES,a+2*LANES,q+(size_t)g*nq*LANES,LANES);
        }
    }
    #pragma omp parallel for
    for(int i=0;i<num;i++) {
        const double *p=q+(size_t)(i/LANES)*nq*LANES+i%LANES;
        if(moments) {
            for(int l=1;l<nq;l++) out[(size_t)i*(nq-1)+l-1]=p[(size_t)l*LANES];
            continue;
        }
        double e=0.;
        for(int l=1;l<nq;l++) e+=(4*l+1)*p[(size_t)l*LANES]*p[(size_t)l*LANES];
        out[i]=e;
    }
    free(buf);free(ends);free(pars);free(q);
}

/* a[l,r,k] cos(pi*k*h/f), 0 <= k,h <= f. */
void rings(int n,int f,int nlat,const double *z,const double *vec,double *coef) {
    int rows=n/2+1,ld=f+1;
    double *buf=malloc((size_t)MODES*(2*(n+1)+rows)*sizeof(double));
    if(!buf) abort();
    for(int k0=0;k0<=n/4;k0+=MODES) {
        int count=n/4-k0+1<MODES?n/4-k0+1:MODES;
        Mode s[MODES];
        #pragma omp parallel for
        for(int d=0;d<count;d++) {
            double *p=buf+(size_t)d*(2*(n+1)+rows);
            s[d].a=p;s[d].b=p+n+1;s[d].v=p+2*(n+1);
            prepare(&s[d],k0+d,n,vec);
        }
        #pragma omp parallel for schedule(static)
        for(int g=0;g<nlat;g++) {
            double zz=z[g], lg=.5*log1p(-zz*zz)/log(2.);
            for(int d=0;d<count;d++) {
                int k=k0+d, idx=k%(2*f),m=4*k;
                if(idx>f) idx=2*f-idx;
                double *q=coef+(size_t)g*rows*ld+idx;
                double u=m*lg;
                int lev=(int)floor(-u/500.);
                double p=0.,cur=s[d].sectoral*exp2(u+500.*lev);
                double vis=lev==0?1.:lev==1?0x1p-500:0.;
                if(m) q[(size_t)(m/2)*ld]+=s[d].v[m/2]*cur*vis;
                for(int j=m+1;j<n;j+=2) {
                    p=s[d].a[j]*zz*cur-s[d].b[j]*p;
                    cur=s[d].a[j+1]*zz*p-s[d].b[j+1]*cur;
                    if(lev && fmax(fabs(cur),fabs(p))>0x1p160) {
                        p*=0x1p-500;cur*=0x1p-500;lev--;
                        vis=lev==0?1.:lev==1?0x1p-500:0.;
                    }
                    q[(size_t)((j+1)/2)*ld]+=s[d].v[(j+1)/2]*cur*vis;
                }
            }
        }
    }
    free(buf);
}

void scatter(int n,int num,const double *angle,const int *cap,const double *vec,double *out) {
    synthesis(n,num,angle,cap,vec,out,0);
}

void moments_at(int n,int num,const double *angle,const int *cap,const double *vec,double *out) {
    synthesis(n,num,angle,cap,vec,out,1);
}
