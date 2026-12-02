#include <Accelerate/Accelerate.h>
#include <omp.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>

static inline double big(double x,double y) { return x>y?x:y; }

/* k>=0: J_x w=k w; k=-1: (z J_z-s J_x) w=0. */
static void eigen(int j,int k,double z,double sn,const double *edge,double *w,int *e,double *measure) {
    int level=0;
    double cur=1.,prev=0.,sum=0.;
    for(int m=j;m>=0;m--) {
        if(big(fabs(cur),fabs(prev))>0x1p340) {
            cur*=0x1p-340;prev*=0x1p-340;level++;
        }
        w[m]=cur;e[m]=level;
        if(m) {
            double v=((k<0?2.*m*z/sn:2.*k)*cur-edge[m+1]*prev)/edge[m];
            prev=cur;cur=v;
        }
    }
    for(int m=0;m<=j;m++) {
        w[m]=scalbn(w[m],-340*(level-e[m]))/big(fabs(cur),fabs(prev));
        sum+=(m?2.:1.)*w[m]*w[m];
    }
    double r=0.,norm=0.,scale=1/sqrt(sum);
    for(int m=0;m<=j;m++) w[m]*=scale;
    for(int m=0;m<=j;m++) {
        double lo=m?w[m-1]:(k<0?-w[1]:w[1]),hi=m<j?w[m+1]:0.;
        double a=.5*(edge[m]*lo+edge[m+1]*hi);
        double err=k<0?z*m*w[m]-sn*a:a-k*w[m];
        r+=(m?2.:1.)*err*err;norm+=(m?2.:1.)*w[m]*w[m];
    }
    measure[0]=big(measure[0],sqrt(r));measure[1]=big(measure[1],fabs(norm-1.));
    if(k>=0 && ((j/2)%2?-w[0]:w[0])<1./(4*j+2)) abort();
}

static void product_matrix(int rows,int cols,int inner,double scale,const double *left,
                           const double *right,int transposed,int stride,double *result) {
    double *pack=NULL;
    if(transposed) {
        pack=malloc((size_t)inner*cols*sizeof(double));
        for(int i=0;i<inner;i++) for(int j=0;j<cols;j++) pack[(size_t)i*cols+j]=right[(size_t)j*stride+i];
        right=pack;stride=cols;
    }
    for(int i=0;i<rows;i++) for(int base=0;base<cols;base+=32) {
        double acc[32]={0};
        int count=cols-base>32?32:cols-base;
        for(int k=0;k<inner;k++) {
            double u=left[(size_t)i*inner+k];
            const double *v=right+(size_t)k*stride+base;
            if(count==32) {for(int l=0;l<32;l++) acc[l]+=u*v[l];}
            else {for(int l=0;l<count;l++) acc[l]+=u*v[l];}
        }
        for(int l=0;l<count;l++) result[(size_t)i*cols+base+l]=scale*acc[l];
    }
    free(pack);
}

static void kernel(int j,int t,int nr,int nc,int product,const double *zs,const double *cosines,
                   double *energy,double *errors) {
    int n=j/4+1,ny=product?nr:1;
    double *edge=calloc(j+2,sizeof(double)),*w=malloc((j+1)*sizeof(double));
    int *levels=malloc((j+1)*sizeof(int));
    double *p=malloc((size_t)n*n*sizeof(double)),*basis=malloc((size_t)nr*n*sizeof(double));
    for(int m=0;m<=j;m++) edge[m]=sqrt((double)(j+m)*(j-m+1));
    for(int k=0;k<n;k++) {
        eigen(j,4*k,0.,1.,edge,w,levels,errors);
        for(int i=0;i<n;i++) p[(size_t)i*n+k]=((i==k)+2*(i?M_SQRT2:1.)*(k?M_SQRT2:1.)*w[4*i])/3.;
    }
    for(int i=0;i<nr;i++) {
        eigen(j,-1,zs[2*i],zs[2*i+1],edge,w,levels,errors);
        for(int m=0;m<n;m++) basis[(size_t)i*n+m]=(m?M_SQRT2:1.)*w[4*m]*(product?cosines[(size_t)m*nr+i]:1.);
    }
    size_t size=(size_t)ny*n;
    double *a=calloc(size,sizeof(double)),*b=malloc(size*sizeof(double)),*c=malloc(size*sizeof(double)),*d=malloc(size*sizeof(double));
    if(product) product_matrix(ny,n,n,1.,basis,p,1,n,b);
    else for(int i=0;i<n;i++) b[i]=p[(size_t)i*n];
    for(int s=0;s<t;s++) {
        for(int i=0;i<ny;i++) {
            double v=0.;for(int l=0;l<n;l++) v+=b[(size_t)i*n+l]*b[(size_t)i*n+l];v=sqrt(v);
            if(!isfinite(v) || v>t+2) abort();
        }
        product_matrix(ny,n,n,1.,b,p,1,n,d);
        for(int i=0;i<ny;i++) for(int k=1;k<n;k+=2) d[(size_t)i*n+k]*=-1.;
        product_matrix(ny,n,n,3./sqrt(2.),d,p,1,n,c);
        for(size_t k=0;k<size;k++) c[k]-=a[k];
        double *tmp=a;a=b;b=c;c=tmp;
    }
    double *q=malloc((size_t)nr*nc*sizeof(double));
    if(product) product_matrix(nr,nr,n,1.,basis,b,1,n,q);
    else {
        for(int i=0;i<nr;i++) for(int m=0;m<n;m++) basis[(size_t)i*n+m]*=b[m];
        product_matrix(nr,nc,n,1.,basis,cosines,0,nc,q);
    }
    for(size_t i=0;i<(size_t)nr*nc;i++) energy[i]+=(2*j+1)*q[i]*q[i];
    free(q);free(d);free(c);free(b);free(a);free(p);free(basis);free(levels);free(w);free(edge);
}

void certify(int n,int t,int nr,int nc,int product,const double *zs,const double *cosines,double *out) {
    int nt=omp_get_max_threads();
    size_t size=(size_t)nr*nc;
    double *energy=calloc(size*nt,sizeof(double)),*err=calloc(2*nt,sizeof(double));
    if(!energy||!err) abort();
    #pragma omp parallel for schedule(dynamic,1)
    for(int j=2;j<=n;j+=2) {
        int i=omp_get_thread_num();
        kernel(j,t,nr,nc,product,zs,cosines,energy+i*size,err+2*i);
    }
    for(int i=1;i<nt;i++) for(size_t k=0;k<size;k++) energy[k]+=energy[i*size+k];
    for(size_t k=0;k<size;k++) {
        if(!isfinite(energy[k])) abort();
        if(energy[k]>out[0]) {out[0]=energy[k];out[3]=k/nc;out[4]=k%nc;}
    }
    for(int i=0;i<nt;i++) {
        out[1]=big(out[1],err[2*i]);out[2]=big(out[2],err[2*i+1]);
    }
    free(err);free(energy);
}
