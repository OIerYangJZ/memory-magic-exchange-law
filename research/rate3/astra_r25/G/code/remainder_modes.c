#define main reference_main
#include "../../research/rate3/astra_r22/code/spectral.c"
#undef main

void modes(int j,int depth,int nx,const int *times,const double *basis,double *out) {
    int cols=1+j/4;
    for(int p=0;p<=1 && 4*p<=j;p++){
        int n=(j-4*p)/8+1;
        double *r=malloc((size_t)n*n*sizeof(double));
        double *prev=calloc(n,sizeof(double)),*cur=calloc(n,sizeof(double)),*next=malloc(n*sizeof(double));
        if(!r || !prev || !cur || !next) abort();
        rotation(j,n,p,r,cur);
        double c=(p?-1.:1.)/sqrt(2.);
        for(int t=0;t<=depth;t++){
            for(int a=0;a<nx;a++) if(t==times[a])
                out[a]+=cblas_ddot(n,cur,1,basis+(size_t)a*cols+p,2)/sqrt(2.*j+1);
            if(t==depth)break;
            cblas_dgemv(CblasRowMajor,CblasNoTrans,n,n,4*c,r,n,cur,1,0.,next,1);
            for(int k=0;k<n;k++) next[k]-=c*cur[k]+prev[k];
            double *z=prev;prev=cur;cur=next;next=z;
        }
        free(next);free(cur);free(prev);free(r);
    }
}
