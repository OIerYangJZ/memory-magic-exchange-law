#include <Accelerate/Accelerate.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
enum { W=8 };

void wholemesh(int n,int b,int f,const double *vec,double *out) {
    int nt=omp_get_max_threads(),flog=0;
    while((1<<flog)<2*f) flog++;
    size_t area=(size_t)(b+1)*(f+1);
    double *sum=calloc(area*nt,sizeof(double));
    double *cot=malloc((b+W)*sizeof(double));
    for(int l=0;l<b+W;l++) cot[l]=tan(asin(1./sqrt(3.))*(l>b?b:l)/b);
    #pragma omp parallel
    {
        int tid=omp_get_thread_num();
        FFTSetupD setup=vDSP_create_fftsetupD(flog,kFFTRadix2);
        double *real=malloc(2*f*sizeof(double)),*imag=malloc(2*f*sizeof(double));
        DSPDoubleSplitComplex z={real,imag};
        double *inv=malloc((n+1)*sizeof(double)),*ratio=malloc((n+1)*sizeof(double));
        double *raw=malloc((size_t)(n/4+1)*W*sizeof(double)),*v=malloc((n/4+1)*sizeof(double));
        int *history=malloc((size_t)(n/16+1)*W*sizeof(int));
        #pragma omp for schedule(dynamic,8)
        for(int j=2;j<=n;j+=2) {
            long long index=j/2-1,off=index+index*index/4;
            for(int m=1;m<=j;m++) {
                double im=1./sqrt((double)(j+m)*(j-m+1));
                inv[m]=(2.*m)*im;ratio[m]=sqrt((double)(j+m+1)*(j-m))*im;
            }
            for(int k=0;k<=j/4;k++) v[k]=(k?M_SQRT2:1.)*vec[off+(k%2?j/8+1:0)+k/2];
            for(int g=0;g<=b;g+=W) {
                double cur[W],prev[W]={0},ss[W]={0},coslope[W],inorm[W];
                int lev[W]={0};
                for(int i=0;i<W;i++){cur[i]=1.;coslope[i]=cot[g+i];}
                for(int m=j;m>=0;m--) {
                    if(m==j || (m%16)==15) {
                        for(int i=0;i<W;i++) {
                            if(fmax(fabs(cur[i]),fabs(prev[i]))>0x1p340) {
                                cur[i]*=0x1p-340;prev[i]*=0x1p-340;ss[i]*=0x1p-680;lev[i]++;
                            }
                            history[(m/16)*W+i]=lev[i];
                        }
                    }
                    if(!(m%4)) memcpy(raw+(m/4)*W,cur,sizeof(cur));
                    if(m) {
                        double a=inv[m],b0=ratio[m];
                        for(int i=0;i<W;i++) {
                            ss[i]+=2*cur[i]*cur[i];
                            double next=(a*coslope[i])*cur[i]-b0*prev[i];
                            prev[i]=cur[i];cur[i]=next;
                        }
                    } else for(int i=0;i<W;i++) inorm[i]=1./sqrt(ss[i]+cur[i]*cur[i]);
                }
                for(int i=0;i<W && g+i<=b;i++) {
                    memset(real,0,2*f*sizeof(double));memset(imag,0,2*f*sizeof(double));
                    for(int k=0;k<=j/4;k++) {
                        int d=lev[i]-history[(k/4)*W+i];
                        double factor=d==0?1.:d==1?0x1p-340:d==2?0x1p-680:d==3?0x1p-1020:0.;
                        real[k%(2*f)]+=((raw[k*W+i]*inorm[i])*factor)*v[k];
                    }
                    vDSP_fft_zipD(setup,&z,1,flog,FFT_FORWARD);
                    double *a=sum+tid*area+(size_t)(g+i)*(f+1);
                    for(int h=0;h<=f;h++) a[h]+=(2*j+1.)*real[h]*real[h];
                }
            }
        }
        free(raw);free(history);free(v);free(inv);free(ratio);free(real);free(imag);
        vDSP_destroy_fftsetupD(setup);
    }
    for(int i=0;i<nt;i++) for(size_t h=0;h<area;h++) out[h]+=sum[i*area+h];
    free(sum);free(cot);
}
