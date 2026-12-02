#include "mixed.c"

void circles(int n,int nr,const double *lat,const double *vec,double *out) {
    int maxlog=1;
    while((1<<maxlog)<=n) maxlog++;
    int nt=omp_get_max_threads(),stride=n/2+1;
    double *sums=calloc((size_t)nt*nr*stride,sizeof(double));
    #pragma omp parallel
    {
        int tid=omp_get_thread_num();
        FFTSetupD setup=vDSP_create_fftsetupD(maxlog,kFFTRadix2);
        int maxlen=1<<maxlog;
        double *r=malloc(maxlen*sizeof(double)),*im=malloc(maxlen*sizeof(double));
        double *inv=malloc((n+1)*sizeof(double)),*rat=malloc((n+1)*sizeof(double));
        double *a=malloc((n/4+1)*sizeof(double)),*w=malloc((n/4+1)*sizeof(double));
        int *lev=malloc((n/4+1)*sizeof(int));
        DSPDoubleSplitComplex z={r,im};
        #pragma omp for schedule(dynamic,8)
        for(int j=2;j<=n;j+=2) {
            int modes=j/4+1,maxk=2*(modes-1),flog=1;
            while((1<<flog)<=2*maxk) flog++;
            int len=1<<flog;
            long long s=j/2-1,off=s+s*s/4;
            for(int m=1;m<=j;m++) {
                inv[m]=1./sqrt((double)(j+m)*(j-m+1));rat[m]=sqrt((double)(j+m+1)*(j-m))*inv[m];
            }
            for(int h=0;h<nr;h++) {
                double p[3]={cos(lat[h]),0.,sin(lat[h])};
                memset(a,0,modes*sizeof(double));angular(j,p,2,inv,rat,a,1.,w,lev);
                memset(r,0,len*sizeof(double));memset(im,0,len*sizeof(double));
                for(int k=0;k<modes;k++) r[k]=a[k]*vec[off+(k%2?j/8+1:0)+k/2];
                vDSP_fft_zipD(setup,&z,1,flog,FFT_FORWARD);
                for(int g=0;g<len;g++){r[g]*=r[g];im[g]=0.;}
                vDSP_fft_zipD(setup,&z,1,flog,FFT_INVERSE);
                double *u=sums+((size_t)tid*nr+h)*stride;
                double c=(2*j+1.)/len;
                for(int k=0;k<=maxk;k++) u[k]+=(k?2.:1.)*c*r[k];
            }
        }
        free(lev);free(w);free(a);free(inv);free(rat);free(r);free(im);vDSP_destroy_fftsetupD(setup);
    }
    for(int i=0;i<nt;i++) for(int k=0;k<nr*stride;k++) out[k]+=sums[(size_t)i*nr*stride+k];
    free(sums);
}
