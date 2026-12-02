#include <math.h>
#include <pthread.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int a, b; } Quad;
typedef struct { Quad p[3]; int axis; } Vertex;
typedef struct {
    int height, bands, bins, grid;
    double *mass;
    int64_t *counts;
    uint64_t orbits;
} Run;

static double denominators[31];
static const double inverse_products[8] = {
    -1./5040, 1./720, -1./240, 1./144,
    -1./144, 1./240, -1./720, 1./5040
};

static int sign_quad(int64_t a, int64_t b) {
    if (a == 0 || b == 0 || (a > 0) == (b > 0))
        return a > 0 || b > 0 ? 1 : a < 0 || b < 0 ? -1 : 0;
    int64_t diff = a*a - 2*b*b;
    return (diff > 0) == (a > 0) ? 1 : -1;
}

static int cell(Run *s, int h, Quad q, double coord) {
    double pos = s->bands * fabs(coord);
    int j = (int)pos;
    int nearest = (int)(pos + .5);
    if (fabs(pos - nearest) > 1.e-7) return j;
    int sign = coord >= 0 ? 1 : -1;
    int64_t a = sign * (int64_t)s->bands * q.a;
    int64_t b = sign * (int64_t)s->bands * q.b;
    if (h & 1) b -= (int64_t)nearest << (h / 2);
    else       a -= (int64_t)nearest << (h / 2);
    return nearest - (sign_quad(a,b) < 0);
}

static void deposit(Run *s, int j, double phi, int w) {
    if (j >= s->bins || j < 0) return;
    s->counts[j] += w;
    double x = phi * (4./M_PI) * s->grid;
    int k = (int)x;
    double v = x - (k-3);
    double left[8], right = w;
    double *row = s->mass + (size_t)j * (s->grid+1);
    left[0] = 1;
    for (int i=1;i<8;i++) left[i] = left[i-1]*(v-i+1);
    for (int i=7;i>=0;i--) {
        int node = abs(k-3+i);
        if (node > s->grid) node = 2*s->grid-node;
        row[node] += inverse_products[i]*left[i]*right;
        right *= v-i;
    }
}

static void record(Run *s, int h, Vertex v) {
    s->orbits++;
    double p[3];
    for (int i=0;i<3;i++) p[i] = (v.p[i].a + M_SQRT2*v.p[i].b)*denominators[h];
    for (int i=0;i<3;i++) {
        int j = cell(s,h,v.p[i],p[i]);
        if (j < s->bins) {
            double a = fabs(p[(i+1)%3]), b = fabs(p[(i+2)%3]);
            deposit(s,j,atan2(fmin(a,b),fmax(a,b)),8);
        }
    }
}

static Vertex child(Vertex v, int axis) {
    int i = (axis+1)%3, j = (axis+2)%3;
    Quad x = v.p[i], y = v.p[j], z = v.p[axis];
    v.p[i] = (Quad){x.a-y.a,x.b-y.b};
    v.p[j] = (Quad){x.a+y.a,x.b+y.b};
    v.p[axis] = (Quad){2*z.b,z.a};
    v.axis = axis;
    return v;
}

static void traverse(Run *s, int h, Vertex v) {
    record(s,h,v);
    if (h == s->height) return;
    traverse(s,h+1,child(v,(v.axis+1)%3));
    traverse(s,h+1,child(v,(v.axis+2)%3));
}

typedef struct {
    Run *job;
    Vertex *seeds;
    int count, depth;
} Branches;

static void *run_branches(void *arg) {
    Branches *part = arg;
    for (int j=0;j<part->count;j++) traverse(part->job,part->depth,part->seeds[j]);
    return NULL;
}

uint64_t angular_ball(int t, int bands, int bins, int grid, double *dst, int64_t *counts) {
    if (t < 0 || t > 30 || bands < 1 || bins < 1 || bins > bands || grid < 8) abort();
    size_t size = (size_t)bins*(grid+1);
    for (int h=0;h<=t;h++) denominators[h] = exp2(-.5*h);
    Run jobs[2] = {{t,bands,bins,grid,dst,counts,0},
                   {t,bands,bins,grid,calloc(size,sizeof(double)),calloc(bins,sizeof(int64_t)),0}};
    if (!jobs[1].mass || !jobs[1].counts) abort();
    deposit(jobs,0,0,4);
    if (t >= 1) {
        deposit(jobs,0,M_PI/4,4);
        deposit(jobs,cell(jobs,1,(Quad){1,0},M_SQRT1_2),0,4);
    }
    Vertex h2 = {{{1,0},{1,0},{0,1}},2};
    if (t >= 2) {
        deposit(jobs,cell(jobs,2,h2.p[0],.5),atan(M_SQRT1_2),8);
        deposit(jobs,cell(jobs,2,h2.p[2],M_SQRT1_2),M_PI/4,4);
    }
    if (t >= 3) {
        Vertex roots[32] = {child(h2,0)};
        int h=3, nr=1;
        while (nr < 32 && h < t) {
            for (int j=nr-1;j>=0;j--) {
                Vertex v=roots[j];
                record(jobs,h,v);
                roots[2*j]   = child(v,(v.axis+1)%3);
                roots[2*j+1] = child(v,(v.axis+2)%3);
            }
            nr *= 2;
            h++;
        }
        Branches a={jobs,roots,nr-nr/2,h}, b={jobs+1,roots+nr-nr/2,nr/2,h};
        pthread_t thread;
        if (b.count && pthread_create(&thread,NULL,run_branches,&b)) abort();
        run_branches(&a);
        if (b.count && pthread_join(thread,NULL)) abort();
    }
    for (size_t i=0;i<size;i++) dst[i] += jobs[1].mass[i];
    for (int j=0;j<bins;j++) counts[j] += jobs[1].counts[j];
    free(jobs[1].mass);
    free(jobs[1].counts);
    return 6 + (t>=1 ? 12 : 0) + (t>=2 ? 24 : 0) + 48*(jobs[0].orbits+jobs[1].orbits);
}
