enum { NO=12 };
static int orbitfd[MT],only_orbits;
static double opoints[NO][3];

static void orbit_file(const char *path,int i,int n) {
    char tmp[1024];
    if(strlen(path)+20>=sizeof(tmp)) abort();
    strcpy(tmp,path);
    char *base=strrchr(tmp,'/');base=base?base+1:tmp;
    strcpy(base,"period_points.txt");
    if(i==0) {
        FILE *in=fopen(tmp,"r");if(!in) abort();
        for(int s=0;s<NO;s++) for(int a=0;a<3;a++)
            if(fscanf(in,"%lf",&opoints[s][a])!=1) abort();
        fclose(in);
    }
    strcpy(tmp,path);base=strrchr(tmp,'/');base=base?base+1:tmp;*base='w';
    orbitfd[i]=open(tmp,O_RDWR|O_CREAT,0644);
    if(orbitfd[i]<0 || ftruncate(orbitfd[i],(off_t)(n/2)*NO*NO*sizeof(double))) abort();
}

static void orbit_product(int m,int ld,const int *ix,int odd,const float *a,const float *b,
                          const float *c,double *out) {
    for(int i=0;i<NO;i++) for(int j=i;j<NO;j++) {
        double s=0.;
        for(int l=0;l<m;l++) {
            size_t k=(size_t)l*ld;
            if(odd) s+=(double)b[k+ix[i]]*((double)c[k+ix[j]]-a[k+ix[j]]);
            else s+=(double)b[k+ix[i]]*b[k+ix[j]]-(double)a[k+ix[i]]*a[k+ix[j]];
        }
        out[i*NO+j]+=s;if(i!=j) out[j*NO+i]+=s;
    }
}
