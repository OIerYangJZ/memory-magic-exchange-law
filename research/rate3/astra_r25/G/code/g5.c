#include "../../research/rate3/astra_r24/A/code/angular.c"
#include <assert.h>

typedef struct { int64_t a,b; } Z;
typedef struct {
    Quad v[3];
    uint64_t path,norm;
    Z comp;
    double phi;
    int len, final_axis;
} State;
typedef struct { State *v; int n,capacity; } Band;
static int depth, mesh, *band_map, cut, limit, nh;
static double ycut, ccut, *kernel, *weights;
static Band *bands;

static Z z(Quad p) { return (Z){p.a,p.b}; }
static Z add(Z x,Z y) { return (Z){x.a+y.a,x.b+y.b}; }
static Z neg(Z x) { return (Z){-x.a,-x.b}; }
static Z sub(Z x,Z y) { return add(x,neg(y)); }
static Z mul(Z x,Z y) { return (Z){x.a*y.a+2*x.b*y.b,x.a*y.b+x.b*y.a}; }
static Z root2(Z x) { return (Z){2*x.b,x.a}; }
static int64_t norm(Z x) { return x.a*x.a-2*x.b*x.b; }
static uint64_t mag(int64_t x) { return x<0 ? -x : x; }
static Quad signq(Quad q,int sg) { return (Quad){sg*q.a,sg*q.b}; }
static void divide_root(Z v[3]) {
    for (int k=0;k<3;k++) v[k]=(Z){v[k].b,v[k].a/2};
}
static int reduce(Z v[3],int e) {
    while (e && !((v[0].a|v[1].a|v[2].a)&1)) { divide_root(v); e--; }
    return e;
}
static void rotate_inv(Z v[3],int a) {
    int b=(a+1)%3,c=(a+2)%3;
    Z x=v[b],y=v[c];
    v[a]=root2(v[a]); v[b]=add(x,y); v[c]=sub(y,x);
}

static void append(Band *band,Quad x,Quad y,Quad zed,int h) {
    if (band->capacity==band->n) {
        band->capacity=band->capacity ? 2*band->capacity : 32;
        band->v=realloc(band->v,band->capacity*sizeof(State));
        assert(band->v);
    }
    State *p=&band->v[band->n++];
    Quad v[3]={x,y,zed};
    int shift=depth-h;
    for (int k=0;k<3;k++) {
        Quad n=v[k];
        if(shift&1) n=(Quad){2*n.b,n.a};
        p->v[k]=(Quad){n.a*(1<<(shift/2)),n.b*(1<<(shift/2))};
    }
    p->phi=atan2(y.a+M_SQRT2*y.b,x.a+M_SQRT2*x.b);
    Z b=z(p->v[2]);
    if(depth&1) b=root2(b);
    p->comp=sub((Z){(int64_t)1<<(2*((depth+1)/2)),0},mul(b,b));
    p->norm=mag(norm(p->comp));
    Z w[3]={z(x),z(y),z(zed)};
    p->path=0;
    p->len=h;
    for(int i=0;i<h;i++) {
        int a=0; while(a<3 && (w[a].a&1)) a++;
        assert(a<3);
        p->path|=(uint64_t)a<<(2*i);
        rotate_inv(w,a);
        for(int k=0;k<3;k++) {
            assert(!((w[k].a|w[k].b)&1));
            w[k].a/=2; w[k].b/=2;
        }
    }
    int a=0; while(a<3 && !w[a].a) a++;
    assert(a<3 && mag(w[a].a)==1 && !w[a].b);
    p->final_axis=a;
}

static void visit_level(int h,Vertex v) {
    double pos[3];
    for(int k=0;k<3;k++) pos[k]=(v.p[k].a+M_SQRT2*v.p[k].b)*denominators[h];
    Run info={.bands=mesh};
    for(int k=0;k<3;k++) {
        int j=cell(&info,h,v.p[k],pos[k]);
        if(j<0 || j>=mesh || band_map[j]<0) continue;
        int b=(k+1)%3,c=(k+2)%3;
        if(fabs(pos[b])<fabs(pos[c])) { int tmp=b; b=c; c=tmp; }
        Quad x=signq(v.p[b],pos[b]<0?-1:1),y=signq(v.p[c],pos[c]<0?-1:1);
        Quad zz=signq(v.p[k],pos[k]<0?-1:1);
        append(&bands[band_map[j]],x,y,zz,h);
        append(&bands[band_map[j]],x,signq(y,-1),zz,h);
    }
}
static void walk(int h,Vertex v) {
    visit_level(h,v);
    if(h<depth) {
        walk(h+1,child(v,(v.axis+1)%3));
        walk(h+1,child(v,(v.axis+2)%3));
    }
}
static void initial(int h,Quad x,Quad y,Quad zz,int w) {
    Run info={.bands=mesh};
    int j=cell(&info,h,zz,(zz.a+M_SQRT2*zz.b)*denominators[h]);
    if(j>=mesh || band_map[j]<0) return;
    append(&bands[band_map[j]],x,y,zz,h);
    if(w==8) append(&bands[band_map[j]],x,signq(y,-1),zz,h);
}
static int order(const void *left,const void *right) {
    const State *p=left,*q=right;
    int d=p->v[2].a-q->v[2].a;
    return d ? d : p->v[2].b-q->v[2].b;
}
static double spectrum(Band band,double *diag,double *equal) {
    double *all=calloc(nh+1,sizeof(double)),*row=calloc(nh+1,sizeof(double));
    assert(all && row);
    *diag=0; *equal=0;
    int i=0;
    while(i<band.n) {
        int begin=i;
        memset(row,0,(nh+1)*sizeof(double));
        do {
            const double cx=cos(8*band.v[i].phi);
            double prev=1,cur=cx;
            for(int h=1;h<=nh;h++) { row[h]+=4*cur; double next=2*cx*cur-prev; prev=cur; cur=next; }
            i++;
        } while(i<band.n && order(&band.v[begin],&band.v[i])==0);
        for(int h=1;h<=nh;h++) {
            all[h]+=row[h]; *diag+=weights[h]*row[h]*row[h];
        }
        *equal+=16.*(i-begin)*(i-begin)*weights[0];
    }
    double total=0;
    for(int h=1;h<=nh;h++) total+=weights[h]*all[h]*all[h];
    free(all);free(row);return total;
}
static uint64_t gcd64(uint64_t x,uint64_t y) {
    while(y) {uint64_t r=x%y;x=y;y=r;}
    return x;
}
static int shared(const State *p,const State *q) {
    uint64_t g=gcd64(p->norm,q->norm);
    if(g<ycut) return 0;
    Z x=p->comp,y=q->comp;
    g=gcd64(g,mag(x.a*y.b-x.b*y.a));
    if(g<ycut) return 0;
    return gcd64(g,mag(x.a*y.a-2*x.b*y.b))>=ycut;
}
static int lattice_small(Z x,int extra) {
    return extra*mag(norm(x)) <= (uint64_t)limit;
}
static void turn(const State *q,int i,Z v[3],int *e) {
    i=(i+8)%8;
    for(int k=0;k<3;k++) v[k]=z(q->v[k]);
    *e=depth;
    if(i&1) {
        Z x=v[0],y=v[1];
        v[0]=sub(x,y);v[1]=add(x,y);v[2]=root2(v[2]);(*e)++;
    }
    for(int a=0;a<i/2;a++) {Z tmp=v[0];v[0]=neg(v[1]);v[1]=tmp;}
}
static int short_pair(const State *p,const Z u[3],int e,Z dot) {
    int diff=depth+e-2*cut;
    if(diff>0) {
        int shift=(diff+1)/2;
        if((dot.a&(((int64_t)1<<shift)-1)) || (dot.b&(((int64_t)1<<(diff/2))-1))) return 0;
    }
    Z v[3]={u[0],u[1],u[2]};
    e=reduce(v,e);
    for(int i=0;i<p->len;i++) {
        rotate_inv(v,(p->path>>(2*i))&3);
        e=reduce(v,e+1);
    }
    if((depth+1-p->len)&1) {rotate_inv(v,p->final_axis);e=reduce(v,e+1);}
    return e<=2*cut;
}
static int classified(const State *p,const State *q,int angle) {
    Z v[3],dot={0,0};int e;
    turn(q,angle,v,&e);
    for(int k=0;k<3;k++) dot=add(dot,mul(z(p->v[k]),v[k]));
    if(short_pair(p,v,e,dot)) return 2;
    double conjugate=(dot.a-M_SQRT2*dot.b)*exp2(-.5*(depth+e));
    if((depth+e)&1) conjugate=-conjugate;
    return conjugate>=ccut ? 3 : -1;
}
static int signsurd(Z x) {
    if(!x.a || !x.b || (x.a>0)==(x.b>0))
        return (x.a>0 || x.b>0)-(x.a<0 || x.b<0);
    __int128 n=(__int128)x.a*x.a-2*(__int128)x.b*x.b;
    return (n>0)==(x.a>0) ? 1 : -1;
}
static double pair(const State *p,const State *q,double categories[4],int gridsize) {
    if(order(p,q)==0) return 0;
    double d=(p->phi-q->phi)*(4/M_PI);
    int i=(int)floor(d+.5);
    double grid=fmin(gridsize,fabs(d-i)*2*gridsize);
    int loc=(int)grid;
    double val=kernel[loc]+(grid-loc)*(kernel[loc+1]-kernel[loc]);
    int reason=-1;
    if(lattice_small(sub(z(q->v[2]),z(p->v[2])),1)) reason=0;
    else {
        Z a=z(p->v[0]),b=z(p->v[1]),c=z(q->v[0]),e=z(q->v[1]);
        Z dot=add(mul(a,c),mul(b,e)), cross=sub(mul(a,e),mul(b,c));
        if(lattice_small(dot,2) || lattice_small(cross,2) ||
           lattice_small(add(dot,cross),1) || lattice_small(sub(dot,cross),1)) reason=0;
        else if(shared(p,q)) reason=1;
    }
    if(reason>=0) { categories[reason]+=val; return val; }
    if(fabs(fabs(d-i)-.5)<8e-15) {
        int lo=(int)floor(d),hi=lo+1;
        const Z slopes[4]={{-1,-1},{1,-1},{-1,1},{1,1}};
        Z a=z(p->v[0]),b=z(p->v[1]),c=z(q->v[0]),e=z(q->v[1]);
        Z dot=add(mul(a,c),mul(b,e)), sine=sub(mul(b,c),mul(a,e));
        int side=signsurd(sub(sine,mul(slopes[lo+2],dot)));
        if(side) {
            reason=classified(p,q,side<0 ? lo : hi);
            if(reason<0) return 0;
            categories[reason]+=val; return val;
        }
        double result=0;
        for(int m=0;m<4;m++) {
            int l=(lo+2*m+8)%8,h=(hi+2*m+8)%8;
            reason=classified(p,q,l<h?lo:hi);
            if(reason>=0) {categories[reason]+=.25*val;result+=.25*val;}
        }
        return result;
    }
    reason=classified(p,q,i);
    if(reason<0) return 0;
    categories[reason]+=val;return val;
}
static uint64_t random64(uint64_t *seed) {
    uint64_t z=(*seed+=UINT64_C(0x9e3779b97f4a7c15));
    z=(z^(z>>30))*UINT64_C(0xbf58476d1ce4e5b9);
    z=(z^(z>>27))*UINT64_C(0x94d049bb133111eb);
    return z^(z>>31);
}
static int draw(uint64_t *seed,int n) {
    uint64_t threshold=(-(uint64_t)n)%(uint64_t)n;
    __uint128_t x;
    do { x=(__uint128_t)random64(seed)*n; } while((uint64_t)x<threshold);
    return (int)(x>>64);
}
void compute_g5(int t,int M,int nband,int *js,int *expected,double *f,int modes,
                double *grid,int gridsize,uint64_t target,double *result) {
    depth=t; mesh=M; cut=29*t/52;limit=(int)floor(exp2(15.*t/104));
    ycut=exp2(49.*t/104);ccut=cos(exp2(-49.*t/208));nh=modes;weights=f;kernel=grid;
    band_map=malloc(M*sizeof(int));bands=calloc(nband,sizeof(Band));assert(band_map&&bands);
    for(int j=0;j<M;j++) band_map[j]=-1;
    for(int b=0;b<nband;b++) band_map[js[b]]=b;
    for(int h=0;h<=t;h++) denominators[h]=exp2(-.5*h);
    Quad zero={0,0},one={1,0},sqrt2={0,1};
    initial(0,one,zero,zero,4);initial(1,one,one,zero,4);initial(1,one,zero,one,4);
    initial(2,sqrt2,one,one,8);initial(2,one,one,sqrt2,4);
    Vertex h2={{{1,0},{1,0},{0,1}},2};
    walk(3,child(h2,0));
    for(int b=0;b<nband;b++) {
        Band band=bands[b];int n=band.n;
        assert(4*n==expected[b]);
        qsort(band.v,n,sizeof(State),order);
        double *out=result+10*b;
        out[0]=spectrum(band,&out[1],&out[2]);
        double cats[4]={0,0,0,0},sum=0,sq=0;
        uint64_t pairs=(uint64_t)n*n,ns=pairs<=target ? pairs : target;
        uint64_t seed=UINT64_C(2507000000000)+100000*t+js[b];
        if(ns==pairs) {
            for(int i=0;i<n;i++) for(int j=0;j<n;j++) (void)pair(&band.v[i],&band.v[j],cats,gridsize);
        } else {
            for(uint64_t r=0;r<ns;r++) {
                int i=draw(&seed,n);
                int j=draw(&seed,n);
                double v=pair(&band.v[i],&band.v[j],cats,gridsize);
                sum+=v;sq+=v*v;
            }
        }
        double B2=16.*n*n;
        for(int k=0;k<4;k++) out[3+k]=cats[k]*B2/ns;
        out[7]=ns==pairs ? 0 : B2*sqrt(fmax(0,sq-sum*sum/ns)/(ns*(double)(ns-1)));
        out[8]=(double)ns;out[9]=ns==pairs;
        free(band.v);
    }
    free(bands);free(band_map);
}
int check_short(int t,int h,int *p0,int *q0,int i,int k) {
    depth=t; cut=k;
    Band band={0};
    Quad a[3];State q;
    for(int c=0;c<3;c++) {
        a[c]=(Quad){p0[2*c],p0[2*c+1]};
        q.v[c]=(Quad){q0[2*c],q0[2*c+1]};
    }
    append(&band,a[0],a[1],a[2],h);
    Z v[3],dot={0,0};int e;
    turn(&q,i,v,&e);
    for(int c=0;c<3;c++) dot=add(dot,mul(z(band.v[0].v[c]),v[c]));
    int result=short_pair(band.v,v,e,dot);
    free(band.v);return result;
}
