#include "mixed.c"

/* U_{2s}=U_s^2-U_{s-1}^2, U_{2s+1}=U_s(U_{s+1}-U_{s-1}). */
static void observe(int j,int nv,const double *pts,int np,const int *spec,double *obs) {
    int *map=malloc(nv*sizeof(int)),*ids=malloc(nv*sizeof(int));
    int active=0,last=0;
    for(int k=0;k<nv;k++) map[k]=-1;
    for(int i=0;i<np;i++){
        const int *row=spec+4*i;
        if(j>row[1])continue;
        if(last<row[0])last=row[0];
        for(int k=2;k<4;k++)if(map[row[k]]<0){
            map[row[k]]=active;ids[active++]=row[k];
        }
    }
    if(!active){free(map);free(ids);return;}
    int n=j/4+1,ld=8*((active+7)/8);
    double *inv=calloc(j+1,sizeof(double)),*rat=calloc(j+1,sizeof(double));
    double *w=malloc(n*sizeof(double)),*proj=calloc((size_t)n*active,sizeof(double));
    int *levels=malloc(n*sizeof(int));
    for(int m=1;m<=j;m++) {
        inv[m]=1./sqrt((double)(j+m)*(j-m+1));
        rat[m]=sqrt((double)(j+m+1)*(j-m))*inv[m];
    }
    for(int l=0;l<active;l++)for(int a=0;a<3;a++)
        angular(j,pts+3*ids[l],a,inv,rat,proj+(size_t)l*n,1./3.,w,levels);
    for(int p=0;p<2 && 4*p<=j;p++){
        int m=(j-4*p)/8+1;
        size_t square=(size_t)m*m,size=(size_t)m*ld;
        double *r=malloc(square*sizeof(double)),*axis=malloc(m*sizeof(double));
        float *rot=malloc(square*sizeof(float)),*a=calloc(size,sizeof(float));
        float *b=calloc(size,sizeof(float)),*c=malloc(size*sizeof(float));
        if(!r||!axis||!rot||!a||!b||!c)abort();
        rotation(j,m,p,r,axis);
        for(size_t h=0;h<square;h++)rot[h]=(float)r[h];
        free(r);free(axis);
        for(int l=0;l<m;l++)for(int k=0;k<active;k++)
            b[(size_t)l*ld+k]=(float)proj[(size_t)k*n+2*l+p];
        float sg=(p?-1.f:1.f)/sqrtf(2.f);
        for(int s=0;s<=last/2;s++){
            if(2*s<last){
                cblas_sgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,m,ld,m,4*sg,rot,m,b,ld,0.,c,ld);
                for(size_t h=0;h<size;h++)c[h]-=sg*b[h]+a[h];
            }
            for(int i=0;i<np;i++){
                const int *r0=spec+4*i;
                if(j>r0[1] || r0[0]/2!=s)continue;
                int x=map[r0[2]],y=map[r0[3]];double dot=0.;
                for(int l=0;l<m;l++){
                    size_t h=(size_t)l*ld;
                    if(r0[0]%2)dot+=(double)b[h+x]*((double)c[h+y]-a[h+y]);
                    else dot+=(double)b[h+x]*b[h+y]-(double)a[h+x]*a[h+y];
                }
                obs[i]+=dot;
            }
            float *tmp=a;a=b;b=c;c=tmp;
        }
        free(rot);free(a);free(b);free(c);
    }
    free(proj);free(w);free(levels);free(inv);free(rat);free(map);free(ids);
}

void polished(int lo,int hi,int nv,const double *pts,int np,const int *spec,double *out){
    #pragma omp parallel for schedule(dynamic,1)
    for(int j=lo;j<=hi;j+=2)observe(j,nv,pts,np,spec,out+(size_t)((j-lo)/2)*np);
}
