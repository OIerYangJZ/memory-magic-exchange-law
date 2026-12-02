#define main round22_main
#include "../../research/rate3/astra_r22/code/spectral.c"
#undef main
#include <unistd.h>
#include <fcntl.h>

enum { NC=64 };
static int depth[NC], stop[NC], fd[NC], cases;
static long long offset(int j) {
    long long s=j/2-1;
    return s+s*s/4;
}

static void degree_vectors(int j) {
    int ids[NC], active=0, last=0;
    for(int i=0;i<cases;i++) if(j<=stop[i]) {
        ids[active++]=i;
        if(depth[i]>last) last=depth[i];
    }
    for(int p=0;p<2 && 4*p<=j;p++) {
        int n=1+(j-4*p)/8;
        double *r=malloc((size_t)n*n*sizeof(*r));
        double *prev=calloc(n,sizeof(*prev)), *cur=calloc(n,sizeof(*cur)), *next=malloc(n*sizeof(*next));
        if(!r || !prev || !cur || !next) abort();
        rotation(j,n,p,r,cur);
        double c=(p?-1.:1.)/sqrt(2.);
        off_t pos=(offset(j)+(p?j/8+1:0))*sizeof(double);
        for(int t=0;t<=last;t++) {
            for(int k=0;k<active;k++) if(depth[ids[k]]==t) {
                size_t bytes=(size_t)n*sizeof(double);
                if(pwrite(fd[ids[k]],cur,bytes,pos)!=(ssize_t)bytes) abort();
            }
            if(t==last) break;
            cblas_dgemv(CblasRowMajor,CblasNoTrans,n,n,4*c,r,n,cur,1,0.,next,1);
            for(int k=0;k<n;k++) next[k]-=c*cur[k]+prev[k];
            double *tmp=prev;prev=cur;cur=next;next=tmp;
        }
        free(next);free(cur);free(prev);free(r);
    }
}

int main(int argc,char **argv) {
    if(argc!=3) return 2;
    char path[1024];
    while(cases<NC && scanf("%d %d %1023s",&depth[cases],&stop[cases],path)==3) {
        fd[cases]=open(path,O_RDWR|O_CREAT,0644);
        if(fd[cases]<0 || ftruncate(fd[cases],offset(stop[cases]+2)*sizeof(double))) return 3;
        cases++;
    }
    int low=atoi(argv[1]),high=atoi(argv[2]);
    #pragma omp parallel for schedule(dynamic,1)
    for(int j=low;j<=high;j+=2) degree_vectors(j);
    return 0;
}
