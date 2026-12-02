#define main round22_main
#include "../../research/rate3/astra_r22/code/spectral.c"
#undef main

/* e_m=c_m d^j_{m0}(theta) cos(m phi), m=0 mod 4. */
static void angular(int j,const double *v,int axis,const double *inv,const double *rat,
                    double *out,double weight,double *orders,int *levels) {
    int a=(axis+1)%3,b=(axis+2)%3;
    double sn=hypot(v[a],v[b]);
    if(sn==0.) {out[0]+=weight;return;}
    double cot=v[axis]/sn, prev=0.,cur=1.,ss=0.;
    int lev=0;
    for(int m=j;m>=0;m--) {
        if(fmax(fabs(cur),fabs(prev))>0x1p340) {
            cur*=0x1p-340;prev*=0x1p-340;ss*=0x1p-680;lev++;
        }
        if(!(m%4)) {orders[m/4]=cur;levels[m/4]=lev;}
        ss+=(m?2.:1.)*cur*cur;
        if(m) {
            double w=((2.*m)*inv[m]*cot)*cur-rat[m]*prev;
            prev=cur;cur=w;
        }
    }
    double scale=weight/sqrt(ss),arg=4.*atan2(v[b],v[a]),c=1.,s=0.,cc=cos(arg),sc=sin(arg);
    for(int k=0;k<=j/4;k++) {
        int d=lev-levels[k];
        double u=d>3?0.:scalbn(orders[k]*scale,-340*d);
        out[k]+=(k?M_SQRT2:1.)*u*c;
        if((k%256)==255) {c=cos((k+1)*arg);s=sin((k+1)*arg);}
        else {double z=c*cc-s*sc;s=s*cc+c*sc;c=z;}
    }
}

static void at_degree(int j,int t,int ny,const double *src,int nx,const double *dst,
                      int np,const int *pairs,double *out) {
    int n=j/4+1;
    double *inv=calloc(j+1,sizeof(double)),*rat=calloc(j+1,sizeof(double));
    double *w=malloc(n*sizeof(double));int *levels=malloc(n*sizeof(int));
    for(int m=1;m<=j;m++) {
        inv[m]=1./sqrt((double)(j+m)*(j-m+1));
        rat[m]=sqrt((double)(j+m+1)*(j-m))*inv[m];
    }
    double *tot=calloc((size_t)ny*n,sizeof(double)), *right=calloc((size_t)nx*n,sizeof(double));
    for(int l=0;l<ny;l++) for(int a=0;a<3;a++)
        angular(j,src+3*l,a,inv,rat,tot+(size_t)l*n,1./3,w,levels);
    for(int l=0;l<nx;l++)
        angular(j,dst+3*l,2,inv,rat,right+(size_t)l*n,1.,w,levels);
    for(int p=0;p<=1 && 4*p<=j;p++) {
        int m=(j-4*p)/8+1;
        size_t size=(size_t)m*ny;
        double *r=malloc((size_t)m*m*sizeof(double)),*axis=malloc(m*sizeof(double));
        double *a=calloc(size,sizeof(double)),*b=malloc(size*sizeof(double)),*c=malloc(size*sizeof(double));
        if(!a||!b||!c||!r||!axis) abort();
        rotation(j,m,p,r,axis);
        for(int l=0;l<ny;l++) for(int i=0;i<m;i++) b[(size_t)l*m+i]=tot[(size_t)l*n+2*i+p];
        double sg=(p?-1.:1.)/sqrt(2.);
        for(int s=0;s<t;s++) {
            cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,ny,m,m,4*sg,b,m,r,m,0.,c,m);
            for(size_t i=0;i<size;i++) c[i]-=sg*b[i]+a[i];
            double *tmp=a;a=b;b=c;c=tmp;
        }
        for(int l=0;l<np;l++) {
            const double *yy=b+(size_t)pairs[2*l]*m,*xx=right+(size_t)pairs[2*l+1]*n+p;
            out[l]+=cblas_ddot(m,yy,1,xx,2);
        }
        free(r);free(axis);free(a);free(b);free(c);
    }
    free(right);free(tot);free(inv);free(rat);free(w);free(levels);
}

void mixed(int nj,const int *degrees,int t,int ny,const double *src,int nx,const double *dst,
           int np,const int *pairs,double *out) {
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=0;i<nj;i++)
        at_degree(degrees[i],t,ny,src,nx,dst,np,pairs,out+(size_t)i*np);
}
