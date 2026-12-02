#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <omp.h>
#include <Accelerate/Accelerate.h>

enum { WIDTH=32, STRIDE=16, TMAX=64 };

/* e_m w_{m-1} = 2 k w_m - e_{m+1} w_{m+1}, m descending. */
static void rotation(int j, int n, int parity, double *r, double *axis) {
    int full=parity<0;
    int offset=full?0:4*parity, step=full?4:8;
    double *inv=calloc(j+1,sizeof(double)), *ratio=calloc(j+1,sizeof(double));
    double *binom=calloc(j+1,sizeof(double));
    binom[0]=1.;
    for(int m=1;m<=j;m++) {
        double edge=sqrt((double)(j+m)*(j-m+1));
        inv[m]=1./edge;
        ratio[m]=sqrt((double)(j+m+1)*(j-m))*inv[m];
        binom[m]=binom[m-1]*(1.-.5/m);
    }
    int *levels=malloc((j/STRIDE+1)*WIDTH*sizeof(int));
    for(int k0=0;k0<n;k0+=WIDTH) {
        double last[WIDTH],cur[WIDTH],next[WIDTH],ks[WIDTH],fact[WIDTH];
        int lev[WIDTH]={0};
        int width=n-k0<WIDTH?n-k0:WIDTH;
        for(int l=0;l<WIDTH;l++) {
            cur[l]=1.;
            last[l]=0.;
            ks[l]=2.*(step*(k0+l)+offset);
        }
        int kmax=step*(k0+width-1)+offset;
        if(!full && kmax<=.70*j) {
            for(int l=0;l<width;l++) {
                int k=step*(k0+l)+offset;
                double zero=sqrt(binom[(j+k)/2]*binom[(j-k)/2]);
                if((j/2)%2) zero=-zero;
                last[l]=zero*(k?sqrt(2.):1.);
                axis[k0+l]=((k==0)+2*last[l])/3.;
                if(!parity) r[k0+l]=last[l];
                cur[l]=(k*inv[1])*last[l];
            }
            for(int m=1;m<=kmax;m++) {
                if(m%8==4*parity) {
                    double *row=r+(size_t)(m/8)*n+k0;
                    for(int l=0;l<width;l++) row[l]=sqrt(2.)*cur[l];
                }
                if(m<kmax) {
                    double g=1./ratio[m];
                    for(int l=0;l<WIDTH;l++) next[l]=inv[m+1]*(ks[l]*cur[l])-g*last[l];
                    memcpy(last,cur,sizeof(cur));
                    memcpy(cur,next,sizeof(cur));
                }
            }
            continue;
        }
        for(int m=j;m>=0;m--) {
            int rr=m/step;
            if(m%STRIDE==STRIDE-1 || m==j) {
                for(int l=0;l<WIDTH;l++) {
                    if(fabs(cur[l])>0x1p400) {
                        cur[l]*=0x1p-400;
                        last[l]*=0x1p-400;
                        lev[l]++;
                    }
                    levels[(m/STRIDE)*WIDTH+l]=lev[l];
                }
            }
            if(m%step==offset) memcpy(r+((size_t)rr*n+k0),cur,width*sizeof(double));
            if(m>0) {
                for(int l=0;l<WIDTH;l++) next[l]=inv[m]*(ks[l]*cur[l])-ratio[m]*last[l];
                memcpy(last,cur,sizeof(cur));
                memcpy(cur,next,sizeof(cur));
            }
        }
        for(int l=0;l<width;l++) {
            int k=step*(k0+l)+offset;
            double zero=sqrt(binom[(j+k)/2]*binom[(j-k)/2]);
            if((j/2)%2) zero=-zero;
            double value=zero*(k?sqrt(2.):1.);
            fact[l]=value/cur[l];
            axis[k0+l]=((k==0)+2*value)/3.;
        }
        for(int m=offset;m<=j;m+=step) {
            double *a=r+(size_t)(m/step)*n+k0;
            for(int l=0;l<width;l++) {
                int d=lev[l]-levels[(m/STRIDE)*WIDTH+l];
                double v=d>2?0.:d==2?0x1p-800:d==1?0x1p-400:1.;
                a[l]=(m?sqrt(2.):1.)*((a[l]*fact[l])*v);
            }
        }
    }
    if(!full) for(int jb=0;jb<n;jb+=32)
        for(int ib=jb;ib<n;ib+=32)
            for(int i=ib;i<n && i<ib+32;i++)
                for(int k=jb;k<i && k<jb+32;k++)
                    r[(size_t)i*n+k]=r[(size_t)k*n+i];
    free(levels);free(binom);free(ratio);free(inv);
}

static double dot(int n,const double *a,const double *b) {
    return cblas_ddot(n,a,1,b,1);
}

/* v_s = U_s(A/sqrt(8)) P e_0.
   q_{2s} = ||v_s||^2 - ||v_{s-1}||^2.
   q_{2s+1} = <v_s,v_{s+1} - v_{s-1}>. */
static void moments(int j, int tmax, double *q) {
    for(int parity=0;parity<=1;parity++) {
        if(4*parity>j) continue;
        int n=(j-4*parity)/8+1;
        double *r=malloc((size_t)n*n*sizeof(double));
        if(!r) abort();
        double *x=calloc(n,sizeof(double)), *y=calloc(n,sizeof(double));
        double *z=calloc(n,sizeof(double));
        rotation(j,n,parity,r,x);
        double dprev=0., cprev=0.;
        double sign=parity?-1.:1.;
        for(int t=0;t<=tmax;t+=2) {
            double d=dot(n,x,x);
            q[t]+=d-dprev;
            if(t==tmax) break;
            cblas_dgemv(CblasRowMajor,CblasNoTrans,n,n,4.*sign/sqrt(2.),r,n,x,1,0.,z,1);
            for(int i=0;i<n;i++) z[i]-=(sign/sqrt(2.))*x[i]+y[i];
            double c=dot(n,x,z);
            q[t+1]+=c-cprev;
            cprev=c;dprev=d;
            double *tmp=y;y=x;x=z;z=tmp;
        }
        free(z);free(y);free(x);free(r);
    }
}

static void direct(int j, int tmax, double *q) {
    int n=j/4+1;
    double *r=malloc((size_t)n*n*sizeof(double));
    if(!r) abort();
    double *x=calloc(n,sizeof(double)), *prev=calloc(n,sizeof(double));
    double *next=calloc(n,sizeof(double)), *sign=calloc(n,sizeof(double));
    rotation(j,n,-1,r,x);
    for(int t=0;t<=tmax;t++) {
        q[t]=x[0];
        if(t==tmax) break;
        for(int k=0;k<n;k++) sign[k]=(k%2?-x[k]:x[k])/sqrt(2.);
        cblas_dgemv(CblasRowMajor,CblasNoTrans,n,n,2.,r,n,sign,1,0.,next,1);
        for(int k=0;k<n;k++) next[k]+=sign[k]-prev[k];
        double *tmp=prev;prev=x;x=next;next=tmp;
    }
    free(sign);free(next);free(prev);free(x);free(r);
}

int main(int argc,char **argv) {
    if(argc!=3 && (argc!=4 || strcmp(argv[3],"direct"))) return 2;
    int tmax=atoi(argv[1]), cap=atoi(argv[2]),j;
    if(tmax<1 || tmax>TMAX || cap<1) return 2;
    int *js=calloc(cap,sizeof(int)),n=0;
    while(scanf("%d",&j)==1) {
        if(j<2 || j%2 || j>131072 || n>=cap) return 2;
        js[n++]=j;
    }
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=0;i<n;i++) {
        double q[TMAX+2]={0};
        if(argc==4) direct(js[i],tmax,q);
        else moments(js[i],tmax,q);
        #pragma omp critical
        {
            printf("%d",js[i]);
            for(int t=0;t<=tmax;t++) printf(",%.16g",q[t]);
            putchar('\n');
        }
    }
    free(js);
    return 0;
}
