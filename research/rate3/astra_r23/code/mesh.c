#include "mixed.c"
static long long offset(int j) {
    long long s=j/2-1;return s+s*s/4;
}

/* rows l: (lambda index, best phi index, weighted partial energy). */
void fine(int b,int f,int nd,const int *js,const double *ws,const double *vec,
          int buckets,double *rows) {
    int max=js[0], fftlog=0;
    for(int i=1;i<nd;i++) if(js[i]>max) max=js[i];
    while((1<<fftlog)<2*f) fftlog++;
    size_t step=max+2;
    double *inv=calloc(step*nd,sizeof(double)),*rat=calloc(step*nd,sizeof(double));
    double *coeff=calloc((size_t)nd*(max/4+1),sizeof(double));
    for(int d=0;d<nd;d++) {
        int j=js[d];
        for(int m=1;m<=j;m++) {
            inv[d*step+m]=1./sqrt((double)(j+m)*(j-m+1));
            rat[d*step+m]=sqrt((double)(j+m+1)*(j-m))*inv[d*step+m];
        }
        for(int k=0;k<=j/4;k++) coeff[(size_t)d*(max/4+1)+k]=vec[offset(j)+(k%2?j/8+1:0)+k/2];
    }
    #pragma omp parallel
    {
        FFTSetupD setup=vDSP_create_fftsetupD(fftlog,kFFTRadix2);
        double *r=malloc(2*f*sizeof(double)),*im=malloc(2*f*sizeof(double));
        double *score=malloc((f+1)*sizeof(double)),*out=calloc(max/4+1,sizeof(double));
        double *orders=malloc((max/4+1)*sizeof(double));int *levels=malloc((max/4+1)*sizeof(int));
        DSPDoubleSplitComplex z={r,im};
        #pragma omp for schedule(dynamic,2)
        for(int l=0;l<=b;l++) {
            double lat=asin(1./sqrt(3.))*l/b,axis[3]={cos(lat),0.,sin(lat)};
            memset(score,0,(f+1)*sizeof(double));
            for(int d=0;d<nd;d++) {
                int j=js[d],n=j/4+1;
                memset(r,0,2*f*sizeof(double));memset(im,0,2*f*sizeof(double));memset(out,0,n*sizeof(double));
                angular(j,axis,2,inv+d*step,rat+d*step,out,1.,orders,levels);
                for(int k=0;k<n;k++) r[k%(2*f)]+=out[k]*coeff[(size_t)d*(max/4+1)+k];
                vDSP_fft_zipD(setup,&z,1,fftlog,FFT_FORWARD);
                double w=ws[d]*(2*j+1);
                for(int h=0;h<=f;h++) score[h]+=w*r[h]*r[h];
            }
            for(int a=0;a<buckets;a++) {
                int lo=(f+1)*a/buckets,hi=(f+1)*(a+1)/buckets,idx=lo;
                for(int h=lo+1;h<hi;h++) if(score[h]>score[idx]) idx=h;
                size_t u=2*((size_t)l*buckets+a);rows[u]=idx;rows[u+1]=score[idx];
            }
        }
        free(orders);free(levels);free(out);free(score);free(im);free(r);vDSP_destroy_fftsetupD(setup);
    }
    free(coeff);free(inv);free(rat);
}
