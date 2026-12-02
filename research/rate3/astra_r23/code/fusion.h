/* H[2s]=W_s^T W_s-W_{s-1}^T W_{s-1}, H[2s+1]=W_s^T(W_{s+1}-W_{s-1}). */
static void fused_degree(int j) {
    int n=j/4+1, map[128], total=PATCH+ns;
    double extra[32][3];int added=0;
    for(int d=0;d<nd;d++) {
        map[d]=-1;
        if(target[d][0]>.99999999999) {map[d]=0;continue;}
        for(int s=0;s<ns;s++) {
            double delta=0.;for(int a=0;a<3;a++) delta+=fabs(target[d][a]-source[s][a]);
            if(delta<1.e-12) map[d]=PATCH+s;
        }
        if(map[d]<0 && (d==3 || d==4 || d>=nd-5)) {
            map[d]=total++;memcpy(extra[added++],target[d],3*sizeof(double));
        }
    }
    int with_orbits=only_orbits || j>32768,ix[NO]={0};
    int before=total;
    if(only_orbits) {total=NO;for(int i=0;i<NO;i++) ix[i]=i;}
    else if(with_orbits) {
        ix[0]=0;ix[1]=PATCH;ix[2]=PATCH+3;
        for(int i=3;i<NO;i++) ix[i]=total++;
    }
    int ld=8*((total+7)/8),nout=PATCH*PATCH+ns*nd;
    double *proj=calloc((size_t)n*total,sizeof(double));
    double *inv=calloc(j+1,sizeof(double)),*rat=calloc(j+1,sizeof(double)),*edges=calloc(j+2,sizeof(double));
    double *w=malloc((j+1)*sizeof(double));int *levels=malloc((j+1)*sizeof(int));
    for(int m=0;m<=j;m++) edges[m]=sqrt((double)(j+m)*(j-m+1));
    for(int m=1;m<=j;m++){inv[m]=1./edges[m];rat[m]=edges[m+1]/edges[m];}
    double measure[2]={0};
    for(int k=0;!only_orbits && k<PATCH;k++) {
        eigen(j,4*k,0.,1.,edges,w,levels,measure);
        for(int i=0;i<n;i++) proj[(size_t)k*n+i]=((i==k)+2*(i?M_SQRT2:1.)*(k?M_SQRT2:1.)*w[4*i])/3.;
    }
    for(int s=PATCH;!only_orbits && s<before;s++) for(int a=0;a<3;a++)
        angular(j,s<PATCH+ns?source[s-PATCH]:extra[s-PATCH-ns],a,inv,rat,proj+(size_t)s*n,1./3.,w,levels);
    if(with_orbits) for(int i=only_orbits?0:3;i<NO;i++) for(int a=0;a<3;a++)
        angular(j,opoints[i],a,inv,rat,proj+(size_t)ix[i]*n,1./3.,w,levels);
    double *odata=calloc((size_t)cases*NO*NO,sizeof(double));
    int last=0;
    for(int h=0;h<cases;h++) if(j<=cutoff[h] && depth[h]>last) last=depth[h];
    double *obs=calloc((size_t)cases*nout,sizeof(double));
    for(int p=0;p<2 && 4*p<=j;p++) {
        int m=(j-4*p)/8+1;
        size_t square=(size_t)m*m,size=(size_t)ld*m;
        double *r=malloc(square*sizeof(double)),*axis=malloc(m*sizeof(double));
        float *rot=malloc(square*sizeof(float)),*a=calloc(size,sizeof(float)),*b=calloc(size,sizeof(float)),*c=malloc(size*sizeof(float));
        if(!r||!rot||!a||!b||!c) abort();
        rotation(j,m,p,r,axis);free(axis);
        for(size_t i=0;i<square;i++) rot[i]=(float)r[i];
        free(r);
        for(int l=0;l<m;l++) for(int s=0;s<total;s++) b[(size_t)l*ld+s]=proj[(size_t)s*n+2*l+p];
        float sg=(p?-1.f:1.f)/sqrtf(2.f);
        for(int s=0;s<=last/2;s++) {
            if(2*s<last) {
                cblas_sgemm(CblasRowMajor,CblasNoTrans,CblasNoTrans,m,ld,m,4*sg,rot,m,b,ld,0.,c,ld);
                for(size_t i=0;i<size;i++) c[i]-=sg*b[i]+a[i];
            }
            for(int h=0;h<cases;h++) if(j<=cutoff[h] && depth[h]/2==s) {
                int odd=depth[h]%2;
                if(with_orbits) orbit_product(m,ld,ix,odd,a,b,c,odata+(size_t)h*NO*NO);
                if(only_orbits) continue;
                double *o=obs+(size_t)h*nout;
                for(int ii=0;ii<PATCH+ns;ii++) {
                    int count=ii<PATCH?PATCH:nd;
                    for(int d=0;d<count;d++) {
                        int jj=ii<PATCH?d:map[d];
                        int dest=ii<PATCH?ii*PATCH+d:PATCH*PATCH+(ii-PATCH)*nd+d;
                        if(jj<0){o[dest]=NAN;continue;}
                        double sum=0.;
                        for(int l=0;l<m;l++) {
                            size_t u=(size_t)l*ld;
                            if(odd) sum+=(double)b[u+ii]*((double)c[u+jj]-a[u+jj]);
                            else sum+=(double)b[u+ii]*b[u+jj]-(double)a[u+ii]*a[u+jj];
                        }
                        o[dest]+=sum;
                    }
                }
            }
            float *tmp=a;a=b;b=c;c=tmp;
        }
        free(rot);free(a);free(b);free(c);
    }
    for(int h=0;h<cases;h++) if(j<=cutoff[h]) {
        if(with_orbits) {
            size_t bytes=NO*NO*sizeof(double);
            if(pwrite(orbitfd[h],odata+(size_t)h*NO*NO,bytes,(off_t)(j/2-1)*bytes)!=(ssize_t)bytes) abort();
        }
        if(only_orbits) continue;
        size_t bytes=nout*sizeof(double);
        if(pwrite(file[h],obs+(size_t)h*nout,bytes,(off_t)(j/2-1)*bytes)!=(ssize_t)bytes) abort();
    }
    free(odata);free(proj);free(obs);free(w);free(levels);free(inv);free(rat);free(edges);
}
