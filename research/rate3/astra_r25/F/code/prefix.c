#include "../../research/rate3/astra_r24/A/code/angular.c"

static void ancestor(Run *job, int h, Vertex v, int weight) {
    double p[3];
    for (int i = 0; i < 3; ++i)
        p[i] = (v.p[i].a + M_SQRT2*v.p[i].b)*denominators[h];
    for (int i = 0; i < 3; ++i) {
        int j = cell(job, h, v.p[i], p[i]);
        if (j >= job->bins) continue;
        double x = fabs(p[(i+1)%3]), y = fabs(p[(i+2)%3]);
        deposit(job, j, atan2(fmin(x,y), fmax(x,y)), 8*weight);
    }
}

uint64_t prefix(int t, int k, int a, int bands, int bins, int grid,
                double *dst, int64_t *mass) {
    int parts = 1 << k;
    if (t < 3 || t > 30 || k < 0 || k > t-3 || a < 0 || a >= parts) abort();
    for (int h = 0; h <= t; ++h) denominators[h] = exp2(-0.5*h);
    int64_t *counts = calloc((size_t)bins, sizeof(*counts));
    if (!counts) abort();
    Run job = {t,bands,bins,grid,dst,counts,0};
    deposit(&job, 0, 0, 4);
    deposit(&job, 0, M_PI/4, 4);
    deposit(&job, cell(&job,1,(Quad){1,0},M_SQRT1_2), 0, 4);
    Vertex v2 = {{{1,0},{1,0},{0,1}},2};
    deposit(&job, cell(&job,2,v2.p[0],.5), atan(M_SQRT1_2), 8);
    deposit(&job, cell(&job,2,v2.p[2],M_SQRT1_2), M_PI/4, 4);
    Vertex v = child(v2,0);
    for (int bit = 0; bit < k; ++bit) {
        ancestor(&job, 3+bit, v, 1 << bit);
        v = child(v, (v.axis + 1 + ((a >> bit) & 1)) % 3);
    }
    size_t size = (size_t)bins * (grid+1);
    for (size_t i = 0; i < size; ++i) dst[i] /= parts;
    memcpy(mass, counts, (size_t)bins*sizeof(*mass));
    memset(counts, 0, (size_t)bins*sizeof(*counts));
    traverse(&job, 3+k, v);
    for (int j = 0; j < bins; ++j) mass[j] += parts * counts[j];
    free(counts);
    return job.orbits;
}

typedef struct {
    int t, k, first, size;
    Run jobs[8];
} Latitudes;

static int residue(int t, int h, Quad q, int sign, int k) {
    int gap = t-h;
    if (gap >= k) return 0;
    if (gap & 1) q = (Quad){2*q.b,q.a};
    int scale = sign * (1 << (gap/2));
    uint32_t a = (uint32_t)(scale*q.a), b = (uint32_t)(scale*q.b);
    int c = 0;
    for (int i = 0; i < k; ++i)
        c |= (((i&1 ? b : a) >> (i/2)) & 1u) << i;
    return c;
}

static void place(Latitudes *s, int h, Quad q, double coord, double x, double y, int w) {
    int j = cell(s->jobs, h, q, coord);
    if (j >= s->jobs[0].bins) return;
    int c = residue(s->t,h,q,coord < 0 ? -1 : 1,s->k) - s->first;
    if (c < 0 || c >= s->size) return;
    x = fabs(x);
    y = fabs(y);
    deposit(s->jobs+c, j, atan2(fmin(x,y),fmax(x,y)), w);
}

static void visit_latitude(Latitudes *s, int h, Vertex v) {
    double p[3];
    for (int i = 0; i < 3; ++i)
        p[i] = (v.p[i].a + M_SQRT2*v.p[i].b)*denominators[h];
    for (int i = 0; i < 3; ++i)
        place(s,h,v.p[i],p[i],p[(i+1)%3],p[(i+2)%3],8);
    if (h == s->t) return;
    visit_latitude(s,h+1,child(v,(v.axis+1)%3));
    visit_latitude(s,h+1,child(v,(v.axis+2)%3));
}

void latitude(int t, int k, int first, int size, int bands, int bins, int grid,
              double *dst, int64_t *counts) {
    if (t < 3 || t > 30 || k < 0 || k > 5 || size < 1 || size > 8 ||
        first < 0 || first+size > (1<<k)) abort();
    for (int h = 0; h <= t; ++h) denominators[h] = exp2(-0.5*h);
    Latitudes s = {t,k,first,size,{{0}}};
    for (int c = 0; c < size; ++c)
        s.jobs[c] = (Run){t,bands,bins,grid,dst+(size_t)c*bins*(grid+1),
                          counts+(size_t)c*bins,0};
    place(&s,0,(Quad){0,0},0,1,0,4);
    place(&s,1,(Quad){0,0},0,1,1,4);
    place(&s,1,(Quad){1,0},M_SQRT1_2,1,0,4);
    Vertex v2 = {{{1,0},{1,0},{0,1}},2};
    place(&s,2,v2.p[0],.5,M_SQRT2,1,8);
    place(&s,2,v2.p[2],M_SQRT1_2,1,1,4);
    visit_latitude(&s,3,child(v2,0));
}

typedef struct {
    Run mesh;
    const int32_t *keep;
    int64_t capacity, count;
    int32_t *index;
    double *angle;
} Fibres;

static void write_fibre(Fibres *s, int h, Quad q, double coord, double x, double y, int w) {
    int j = cell(&s->mesh,h,q,coord);
    if (j >= s->mesh.bins || !s->keep[j]) return;
    int gap = s->mesh.height-h;
    int scale = (coord < 0 ? -1 : 1) * (1 << (gap/2));
    if (gap & 1) q = (Quad){2*q.b,q.a};
    int64_t n = s->count++;
    if (n >= s->capacity) abort();
    s->index[4*n] = j;
    s->index[4*n+1] = scale*q.a;
    s->index[4*n+2] = scale*q.b;
    s->index[4*n+3] = w;
    x = fabs(x);
    y = fabs(y);
    s->angle[n] = atan2(fmin(x,y),fmax(x,y));
}

static void visit_fibre(Fibres *s, int h, Vertex v) {
    double p[3];
    for (int i = 0; i < 3; ++i)
        p[i] = (v.p[i].a + M_SQRT2*v.p[i].b)*denominators[h];
    for (int i = 0; i < 3; ++i)
        write_fibre(s,h,v.p[i],p[i],p[(i+1)%3],p[(i+2)%3],8);
    if (h == s->mesh.height) return;
    visit_fibre(s,h+1,child(v,(v.axis+1)%3));
    visit_fibre(s,h+1,child(v,(v.axis+2)%3));
}

int64_t fibre_angles(int t, int bands, int bins, const int32_t *keep,
                     int64_t cap, int32_t *index, double *angle) {
    if (t < 3 || t > 30) abort();
    for (int h = 0; h <= t; ++h) denominators[h] = exp2(-0.5*h);
    Fibres s = {{t,bands,bins,0,NULL,NULL,0},keep,cap,0,index,angle};
    write_fibre(&s,0,(Quad){0,0},0,1,0,4);
    write_fibre(&s,1,(Quad){0,0},0,1,1,4);
    write_fibre(&s,1,(Quad){1,0},M_SQRT1_2,1,0,4);
    Vertex v2 = {{{1,0},{1,0},{0,1}},2};
    write_fibre(&s,2,v2.p[0],.5,M_SQRT2,1,8);
    write_fibre(&s,2,v2.p[2],M_SQRT1_2,1,1,4);
    visit_fibre(&s,3,child(v2,0));
    return s.count;
}
