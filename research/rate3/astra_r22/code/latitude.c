#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <stdio.h>
#include <string.h>
#include <omp.h>

#define ORDER 14

typedef struct { int p, root; uint64_t inv, limit; } Prime;
typedef struct {
    double *first, *second;
    uint64_t states, latitudes;
} Grid;

static int powmod(int x, int k, int p) {
    int64_t a=x, r=1;
    while (k) {
        if (k&1) r=r*a%p;
        a=a*a%p;
        k>>=1;
    }
    return (int)r;
}

static int root_two(int p) {
    if (p%8==7) return powmod(2,(p+1)/4,p);
    int q=p-1, s=0, z=3;
    while (!(q&1)) { q>>=1; ++s; }
    while (powmod(z,(p-1)/2,p)==1) ++z;
    int64_t x=powmod(2,(q+1)/2,p), y=powmod(2,q,p), c=powmod(z,q,p);
    while (y!=1) {
        int i=1;
        int64_t v=y*y%p;
        while (v!=1) { v=v*v%p; ++i; }
        int64_t u=powmod((int)c,1<<(s-i-1),p);
        x=x*u%p;
        c=u*u%p;
        y=y*c%p;
        s=i;
    }
    return (int)x;
}

static void factors(int b, int lo, int hi, const Prime *ps, int np,
                    uint64_t *res, unsigned *f) {
    for (int a=lo; a<=hi; ++a) {
        uint64_t norm=(int64_t)a*a-2LL*b*b;
        res[a]=norm ? norm>>__builtin_ctzll(norm) : 1;
        f[a]=(res[a]&3)==1;
    }
    for (int a=lo;a<(lo+hi+1)/2;++a)
        f[a]=f[lo+hi-a]=(f[a] && f[lo+hi-a]);
    for (int pass=0;pass<2;++pass) {
        for (int k=0;k<np;++k) {
            int p=ps[k].p, root=ps[k].root;
            if (p>hi) break;
            if ((p%8==7)!=(pass==0)) continue;
            int bmod=b%p;
            if (bmod && root<0) continue;
            int r=bmod ? (int)((int64_t)bmod*root%p) : 0;
            int offsets[2]={r,p-r};
            for (int j=0;j<(r ? 2 : 1);++j) {
                int a=lo+(offsets[j]-(lo%p)+p)%p;
                for (;a<=hi;a+=p) {
                    if (!f[a] || (!b && !a)) continue;
                    int e=0;
                    /* p | r: r/p = r * inv(p) mod 2^64. */
                    do { res[a]*=ps[k].inv; ++e; } while (res[a]*ps[k].inv<=ps[k].limit);
                    if (root<0) { f[a]*=(unsigned)(1+e/2); continue; }
                    int h=0;
                    if (!bmod) {
                        int aa=a, bb=b;
                        while (!(aa%p) && !(bb%p)) { aa/=p; bb/=p; ++h; }
                    }
                    if (p%8==1) f[a]*=(unsigned)((1+h)*(1+e-h));
                    else if ((h&1) || ((e-h)&1)) f[a]=f[lo+hi-a]=0;
                }
            }
        }
    }
    for (int a=lo;a<=hi;++a) {
        if (!f[a] || res[a]==1) continue;
        if (res[a]%8==1) f[a]*=2;
        else if (res[a]%8==7) f[a]=0;
        else abort();
    }
}

static void deposit(Grid *g, int n, double u, unsigned w, const double *coef) {
    double k=acos(fmin(1.0,u))*(2*n/M_PI);
    int start=(int)floor(k)-ORDER/2+1;
    double v=k-start;
    double left[ORDER], right=1;
    left[0]=1;
    for (int j=1;j<ORDER;++j) left[j]=left[j-1]*(v-(j-1));
    for (int j=ORDER-1;j>=0;--j) {
        int i=abs(start+j);
        if (i>n) i=2*n-i;
        double h=coef[j]*left[j]*right*w;
        g->first[i]+=h;
        g->second[i]+=h*w;
        right*=v-j;
    }
    g->states+=w;
    ++g->latitudes;
}

int main(int argc, char **argv) {
    if (argc!=3 && argc!=4) return 1;
    int t=atoi(argv[1]), n=atoi(argv[2]);
    int paired=argc==4;
    if (t<2 || t>46 || n<ORDER || (paired && (t&1))) return 2;
    int h=1<<((t+1)/2), nt=omp_get_max_threads();
    Prime *ps=malloc((2*h+1)*sizeof *ps);
    char *composite=calloc(2*h+1,1);
    int np=0;
    for (int p=3;p<=2*h;p+=2) {
        if (composite[p]) continue;
        for (int64_t i=(int64_t)p*p;i<=2*h;i+=2*p) composite[i]=1;
        uint64_t inv=(uint64_t)p;
        for (int j=0;j<5;++j) inv*=2-(uint64_t)p*inv;
        ps[np++]=(Prime){p,p%8==1 || p%8==7 ? root_two(p) : -1,inv,UINT64_MAX/p};
    }
    free(composite);
    double coef[ORDER];
    for (int j=0;j<ORDER;++j) {
        double den=1;
        for (int i=0;i<ORDER;++i) if (i!=j) den*=j-i;
        coef[j]=1.0/den;
    }
    Grid *grids=calloc(nt*(1+paired),sizeof *grids);
#pragma omp parallel
    {
        Grid *g=&grids[omp_get_thread_num()];
        for (int j=0;j<=paired;++j) {
            g[j*nt].first=calloc(n+1,sizeof(double));
            g[j*nt].second=calloc(n+1,sizeof(double));
        }
        uint64_t *res=malloc((2*h+1)*sizeof *res);
        unsigned *f=malloc((2*h+1)*sizeof *f);
#pragma omp for schedule(dynamic,6)
        for (int b=0;b<=(int)(h/M_SQRT2);++b) {
            int lo=(int)ceil(M_SQRT2*b);
            while (lo>0 && (int64_t)(lo-1)*(lo-1)>=2LL*b*b) --lo;
            while ((int64_t)lo*lo<2LL*b*b) ++lo;
            int hi=2*h-lo;
            factors(b,lo,hi,ps,np,res,f);
            for (int a=0;a<=h-lo;a+=1+(t&1)) {
                unsigned fprod=f[h-a]*f[h+a];
                if (!fprod) continue;
                for (int j=0;j<=paired;++j) {
                    int odd=(t-j)&1;
                    if (odd && (a&1)) continue;
                    unsigned d=(odd ? b&1 : a&1) ? 4*fprod : 8*fprod;
                    if (a==h && !b) d=1;
                    unsigned w=(a || b) ? 2*d : d;
                    deposit(&g[j*nt],n,(a+M_SQRT2*b)/h,w,coef);
                    if (a && b) deposit(&g[j*nt],n,fabs(a-M_SQRT2*b)/h,w,coef);
                }
            }
        }
        free(res);
        free(f);
    }
    for (int j=0;j<=paired;++j) {
        Grid g=grids[j*nt];
        for (int k=1;k<nt;++k) {
            g.states+=grids[k+j*nt].states;
            g.latitudes+=grids[k+j*nt].latitudes;
            for (int i=0;i<=n;++i) {
                g.first[i]+=grids[k+j*nt].first[i];
                g.second[i]+=grids[k+j*nt].second[i];
            }
            free(grids[k+j*nt].first);
            free(grids[k+j*nt].second);
        }
        if (g.states!=12*(1ULL<<(t-j))-6) abort();
        fwrite(&g.states,sizeof g.states,1,stdout);
        fwrite(&g.latitudes,sizeof g.latitudes,1,stdout);
        fwrite(g.first,sizeof(double),n+1,stdout);
        fwrite(g.second,sizeof(double),n+1,stdout);
        free(g.first);
        free(g.second);
    }
    free(grids);
    free(ps);
    return ferror(stdout)!=0;
}
