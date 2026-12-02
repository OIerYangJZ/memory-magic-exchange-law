#include "mixed.c"
#include "certificate.c"
#include <unistd.h>
#include <fcntl.h>
enum { MT=64, PATCH=7 };
static int cases,depth[MT],cutoff[MT],file[MT],ns,nd;
static double source[128][3],target[128][3];

/* j-row: G[0:7,0:7], followed by q(target[d],source[s]) in (s,d) order. */
#include "orbitdata.h"
#include "fusion.h"

static void block_degree(int j) {
    if(j>24576 || only_orbits) {fused_degree(j);return;}
    int n=j/4+1,ny=PATCH+ns,nout=PATCH*PATCH+ns*nd;
    double *proj=calloc((size_t)n*ny,sizeof(double)),*eval=calloc((size_t)n*nd,sizeof(double));
    double *inv=calloc(j+1,sizeof(double)),*rat=calloc(j+1,sizeof(double));
    double *edges=calloc(j+2,sizeof(double)),*w=malloc((j+1)*sizeof(double));
    int *levels=malloc((j+1)*sizeof(int));
    for(int m=0;m<=j;m++) edges[m]=sqrt((double)(j+m)*(j-m+1));
    for(int m=1;m<=j;m++) {inv[m]=1/edges[m];rat[m]=edges[m+1]/edges[m];}
    double measure[2]={0};
    for(int k=0;k<PATCH && 4*k<=j;k++) {
        eigen(j,4*k,0.,1.,edges,w,levels,measure);
        for(int i=0;i<n;i++) proj[(size_t)k*n+i]=((i==k)+2*(i?M_SQRT2:1.)*(k?M_SQRT2:1.)*w[4*i])/3.;
    }
    for(int s=0;s<ns;s++) for(int a=0;a<3;a++)
        angular(j,source[s],a,inv,rat,proj+(size_t)(PATCH+s)*n,1./3.,w,levels);
    for(int d=0;d<nd;d++) angular(j,target[d],2,inv,rat,eval+(size_t)d*n,1.,w,levels);
    int last=0;
    for(int c=0;c<cases;c++) if(j<=cutoff[c] && depth[c]>last) last=depth[c];
    double *obs=calloc((size_t)cases*nout,sizeof(double));
    for(int p=0;p<=1 && 4*p<=j;p++) {
        int m=(j-4*p)/8+1;
        size_t size=(size_t)ny*m;
        double *r=malloc((size_t)m*m*sizeof(double)),*ax=malloc(m*sizeof(double));
        double *a=calloc(size,sizeof(double)),*b=malloc(size*sizeof(double)),*c=malloc(size*sizeof(double));
        if(!r||!a||!b||!c) abort();
        rotation(j,m,p,r,ax);
        for(int s=0;s<ny;s++) for(int l=0;l<m;l++) b[(size_t)s*m+l]=proj[(size_t)s*n+2*l+p];
        double sg=(p?-1.:1.)/sqrt(2.);
        for(int t=0;t<=last;t++) {
            for(int h=0;h<cases;h++) if(depth[h]==t && j<=cutoff[h]) {
                double *o=obs+(size_t)h*nout;
                for(int k=0;k<PATCH;k++) for(int l=p;l<PATCH && l<n;l+=2)
                    o[k*PATCH+l]+=b[(size_t)k*m+l/2];
                for(int s=0;s<ns;s++) for(int d=0;d<nd;d++)
                    o[PATCH*PATCH+s*nd+d]+=cblas_ddot(m,b+(size_t)(s+PATCH)*m,1,eval+(size_t)d*n+p,2);
            }
            if(t==last) break;
            cblas_dgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,ny,m,m,4*sg,b,m,r,m,0.,c,m);
            for(size_t i=0;i<size;i++) c[i]-=sg*b[i]+a[i];
            double *tmp=a;a=b;b=c;c=tmp;
        }
        free(r);free(ax);free(a);free(b);free(c);
    }
    for(int h=0;h<cases;h++) if(j<=cutoff[h]) {
        size_t bytes=nout*sizeof(double);
        if(pwrite(file[h],obs+(size_t)h*nout,bytes,(off_t)(j/2-1)*bytes)!=(ssize_t)bytes) abort();
    }
    free(obs);free(levels);free(w);free(edges);free(inv);free(rat);free(proj);free(eval);
}

int main(int argc,char **argv) {
    only_orbits=argc==4;
    if((argc!=3 && argc!=4) || scanf("%d %d",&ns,&nd)!=2 || ns>128 || nd>128) return 2;
    for(int i=0;i<ns;i++) for(int k=0;k<3;k++) if(scanf("%lf",&source[i][k])!=1) return 2;
    for(int i=0;i<nd;i++) for(int k=0;k<3;k++) if(scanf("%lf",&target[i][k])!=1) return 2;
    char path[1024];
    while(cases<MT && scanf("%d %d %1023s",&depth[cases],&cutoff[cases],path)==3) {
        file[cases]=open(path,O_RDWR|O_CREAT,0644);
        if(file[cases]<0 || ftruncate(file[cases],(off_t)(cutoff[cases]/2)*(PATCH*PATCH+ns*nd)*sizeof(double))) return 3;
        if(only_orbits || atoi(argv[2])>32768) orbit_file(path,cases,cutoff[cases]);
        cases++;
    }
    int lo=atoi(argv[1]),hi=atoi(argv[2]);
    #pragma omp parallel for schedule(dynamic,1)
    for(int j=lo;j<=hi;j+=2) block_degree(j);
    return 0;
}
