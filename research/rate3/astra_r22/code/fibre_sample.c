#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <dispatch/dispatch.h>
#include <flint/ulong_extras.h>

typedef struct { int64_t a,b; } quad;
static quad add(quad x,quad y) { return (quad){x.a+y.a,x.b+y.b}; }
static quad sub(quad x,quad y) { return (quad){x.a-y.a,x.b-y.b}; }
static quad root2(quad x) { return (quad){2*x.b,x.a}; }

static uint64_t random64(uint64_t *s) {
    uint64_t x=(*s+=UINT64_C(0x9e3779b97f4a7c15));
    x=(x^(x>>30))*UINT64_C(0xbf58476d1ce4e5b9);
    x=(x^(x>>27))*UINT64_C(0x94d049bb133111eb);
    return x^(x>>31);
}
static uint64_t uniform(uint64_t *s,uint64_t limit) {
    uint64_t x, threshold=(-limit)%limit;
    do { x=random64(s); } while(x<threshold);
    return x%limit;
}
static uint64_t gcd64(uint64_t a,uint64_t b) {
    while(b) {uint64_t r=a%b; a=b; b=r;}
    return a;
}
/* v_p((a+b sqrt(2))) on the two primes over p=1,7 mod 8:
   v_p(g), v_p(g)+v_p(N((a+b sqrt(2))/g)), g=gcd(a,b). */
static uint64_t norm_count(quad x) {
    int64_t g=gcd64(llabs(x.a),llabs(x.b));
    int64_t a=x.a/g,b=x.b/g;
    uint64_t n=llabs(a*a-2*b*b), result=1;
    n >>= __builtin_ctzll(n);
    uint64_t g_odd=(uint64_t)g >> __builtin_ctzll((uint64_t)g);
    n_factor_t nf,gf;
    n_factor(&nf,n,1);
    n_factor(&gf,g_odd,1);
    for(int i=0;i<gf.num;i++) {
        uint64_t p=gf.p[i];
        int e=gf.exp[i], v=0;
        for(int k=0;k<nf.num;k++) {
            if(nf.p[k]==p) {v=nf.exp[k]; nf.exp[k]=0; break;}
        }
        switch(p%8) {
            case 1: result*=(e+1)*(e+v+1); break;
            case 7: if((e|v)&1) return 0; break;
            default: result*=e+1; break;
        }
    }
    for(int i=0;i<nf.num;i++) {
        if(nf.p[i]%8==7 && (nf.exp[i]&1)) return 0;
        if(nf.p[i]%8==1) result*=nf.exp[i]+1;
    }
    return result;
}
/* d=floor(log2(I+1)), I uniform in [0,2^(t+1)-2]. */
void fibres(int t,int n,uint64_t seed,int threads,double *cosines,uint32_t *states) {
    quad s={1,0};
    for(int i=0;i<t;i++) s=root2(s);
    dispatch_apply(threads, dispatch_get_global_queue(QOS_CLASS_DEFAULT,0), ^(size_t part) {
      for(int h=(int64_t)n*part/threads;h<(int64_t)n*(part+1)/threads;h++) {
        uint64_t rng=seed*(2*h+1)+((uint64_t)h<<40);
        uint64_t label=1+uniform(&rng,((uint64_t)2<<t)-1);
        int depth=63-__builtin_clzll(label);
        quad p[3]={{0,0},{0,0},{0,0}};
        p[uniform(&rng,3)].a=1;
        for(int k=0;k<depth;k++) {
            quad a=sub(p[0],p[1]), b=add(p[0],p[1]), c=root2(p[2]);
            if((label>>k)&1) { p[0]=b; p[1]=c; }
            else {p[0]=c;p[1]=(quad){-b.a,-b.b};}
            p[2]=a;
        }
        quad u=p[2];
        for(int k=depth;k<t;k++) u=root2(u);
        quad l=sub(s,u),r=add(s,u);
        int pole=(!l.a&&!l.b)||(!r.a&&!r.b);
        uint64_t m=pole ? 1 : ((u.a&1)?4:8)*norm_count(l)*norm_count(r);
        if(!m || 2*m>UINT32_MAX) abort();
        states[h]=(u.a || u.b) ? 2*m : m;
        double cosine=fabs((u.a+sqrt(2.)*u.b)/exp2(.5*t));
        cosines[h]=fmin(1.,cosine);
      }
    });
}
