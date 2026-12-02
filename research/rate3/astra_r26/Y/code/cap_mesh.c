#include <math.h>
#include <omp.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#include "../../research/rate3/astra_r24/A/code/angular.c"

enum { THREADS = 6, SEED_DEPTH = 8, LAST_DEPTH = 30 };

typedef struct { double x, y, z; } SpherePoint;

typedef struct {
    int depth, subdivisions, chart, cell_reach, width, height;
    double radius, chart_radius, guard_radius, lower_z;
    double denominator_inverse[LAST_DEPTH + 1];
    size_t cells;
    SpherePoint *centres;
    uint64_t *counts[THREADS];
} CapMesh;

static size_t triangle_index(int i, int j) {
    return (size_t)j * (j + 1) / 2 + i;
}

static void *allocate(size_t count, size_t size) {
    void *result = calloc(count, size);
    if (!result) abort();
    return result;
}

static void initialise_mesh(CapMesh *mesh, int depth, int multiplier, double J) {
    mesh->depth = depth;
    mesh->radius = multiplier / J;
    mesh->guard_radius = (1.0 + 1e-10) * mesh->radius;
    mesh->lower_z = 1.0 / sqrt(3.0) - mesh->guard_radius;
    mesh->chart = depth <= (multiplier == 1 ? 11 : 20);
    for (int h = 0; h <= depth; ++h) {
        mesh->denominator_inverse[h] = exp2(-0.5 * h);
    }
    if (mesh->chart) {
        int P = (int)ceil(12.0 / mesh->radius);
        mesh->subdivisions = P;
        mesh->chart_radius = mesh->guard_radius + M_SQRT1_2 / P + 1e-12;
        mesh->cells = triangle_index(P, P) + 1;
        mesh->centres = allocate(mesh->cells, sizeof(SpherePoint));
        for (int j = 0; j <= P; ++j) {
            for (int i = 0; i <= j; ++i) {
                double u = (double)i / P;
                double v = (double)j / P;
                double z = 1.0 / sqrt(1.0 + u*u + v*v);
                mesh->centres[triangle_index(i, j)] = (SpherePoint){u*z, v*z, z};
            }
        }
    } else {
        int P = (int)floor(0.999 * J);
        mesh->subdivisions = P;
        mesh->cell_reach = multiplier;
        mesh->width = (int)ceil(P / sqrt(3.0)) + 2 * multiplier + 3;
        mesh->height = (int)ceil(P * M_SQRT1_2) + 2 * multiplier + 3;
        mesh->cells = (size_t)mesh->width * mesh->height;
    }
    for (int branch = 0; branch < THREADS; ++branch) {
        mesh->counts[branch] = allocate(mesh->cells, sizeof(uint64_t));
    }
}

static void add_to_chart(const CapMesh *mesh, uint64_t *counts, SpherePoint p) {
    int P = mesh->subdivisions;
    int i_min = 0, j_min = 0, i_max = P, j_max = P;
    double radius = mesh->chart_radius;
    if (p.z > 0.05) {
        /* |u p_z - p_x|, |v p_z - p_y| <= sqrt(2) radius. */
        double scale = P / p.z;
        double padding = M_SQRT2 * radius + 1e-12;
        i_min = (int)fmax(0, floor((p.x - padding) * scale));
        j_min = (int)fmax(0, floor((p.y - padding) * scale));
        i_max = (int)fmin(P, ceil((p.x + padding) * scale));
        j_max = (int)fmin(P, ceil((p.y + padding) * scale));
    }
    for (int j = j_min; j <= j_max; ++j) {
        int last_i = i_max < j ? i_max : j;
        size_t row = triangle_index(0, j);
        for (int i = i_min; i <= last_i; ++i) {
            SpherePoint x = mesh->centres[row + i];
            double dx = p.x - x.x, dy = p.y - x.y, dz = p.z - x.z;
            counts[row + i] += dx*dx + dy*dy + dz*dz <= radius*radius;
        }
    }
}

static void add_point(const CapMesh *mesh, int thread, SpherePoint p) {
    double r = mesh->guard_radius;
    if (p.z < mesh->lower_z || p.x < -r || p.y < -r ||
        p.x > 1.0 / sqrt(3.0) + r || p.y > M_SQRT1_2 + r ||
        p.x > p.y + 2*r || p.y > p.z + 2*r) return;

    uint64_t *counts = mesh->counts[thread];
    if (mesh->chart) {
        add_to_chart(mesh, counts, p);
    } else {
        int offset = mesh->cell_reach + 1;
        int i = (int)floor(p.x * mesh->subdivisions) + offset;
        int j = (int)floor(p.y * mesh->subdivisions) + offset;
        if (i < 0 || i >= mesh->width || j < 0 || j >= mesh->height) abort();
        ++counts[(size_t)j * mesh->width + i];
    }
}

static void absolute_coordinates(const CapMesh *mesh, int h, Vertex vertex, double p[3]) {
    for (int i = 0; i < 3; ++i) {
        Quad q = vertex.p[i];
        p[i] = fabs((q.a + M_SQRT2 * q.b) * mesh->denominator_inverse[h]);
    }
}

static void add_initial_orbit(const CapMesh *mesh, int h, Vertex vertex) {
    SpherePoint seen[48];
    int count = 0;
    double p[3];
    absolute_coordinates(mesh, h, vertex, p);
    for (int a = 0; a < 3; ++a) {
        for (int b = 0; b < 3; ++b) {
            if (a == b) continue;
            int c = 3 - a - b;
            for (unsigned signs = 0; signs < 8; ++signs) {
                SpherePoint point = {(signs & 1) ? -p[a] : p[a],
                                     (signs & 2) ? -p[b] : p[b],
                                     (signs & 4) ? -p[c] : p[c]};
                int i = 0;
                while (i < count && (point.x != seen[i].x || point.y != seen[i].y ||
                                     point.z != seen[i].z)) ++i;
                if (i == count) {
                    seen[count++] = point;
                    add_point(mesh, 0, point);
                }
            }
        }
    }
}

static void add_free_orbit(const CapMesh *mesh, int thread, int h, Vertex vertex) {
    double p[3];
    absolute_coordinates(mesh, h, vertex, p);
    double r = mesh->guard_radius;
    for (int c = 0; c < 3; ++c) {
        if (p[c] < mesh->lower_z) continue;
        for (int shift = 1; shift <= 2; ++shift) {
            int a = (c + shift) % 3, b = 3 - a - c;
            if (p[a] > 1.0 / sqrt(3.0) + r || p[b] > M_SQRT1_2 + r ||
                p[a] > p[b] + 2*r || p[b] > p[c] + 2*r) continue;
            int last_z_sign = -p[c] >= mesh->lower_z ? -1 : 1;
            int last_y_sign = p[b] <= r ? -1 : 1;
            int last_x_sign = p[a] <= r ? -1 : 1;
            for (int sz = 1; sz >= last_z_sign; sz -= 2) {
                for (int sy = 1; sy >= last_y_sign; sy -= 2) {
                    for (int sx = 1; sx >= last_x_sign; sx -= 2) {
                        add_point(mesh, thread, (SpherePoint){sx*p[a], sy*p[b], sz*p[c]});
                    }
                }
            }
        }
    }
}

static void traverse_orbits(const CapMesh *mesh, int thread, int h, Vertex vertex) {
    add_free_orbit(mesh, thread, h, vertex);
    if (h == mesh->depth) return;
    traverse_orbits(mesh, thread, h + 1, child(vertex, (vertex.axis + 1) % 3));
    traverse_orbits(mesh, thread, h + 1, child(vertex, (vertex.axis + 2) % 3));
}

static void populate_mesh(const CapMesh *mesh) {
    Vertex roots[] = {{{{1,0},{0,0},{0,0}},0},
                      {{{1,0},{1,0},{0,0}},2},
                      {{{1,0},{1,0},{0,1}},2}};
    for (int h = 0; h < 3 && h <= mesh->depth; ++h) add_initial_orbit(mesh, h, roots[h]);
    if (mesh->depth < 3) return;
    Vertex seeds[1 << (SEED_DEPTH - 3)] = {child(roots[2], 0)};
    int h = 3, count = 1;
    while (h < mesh->depth && h < SEED_DEPTH) {
        for (int i = count - 1; i >= 0; --i) {
            Vertex parent = seeds[i];
            add_free_orbit(mesh, 0, h, parent);
            seeds[2*i] = child(parent, (parent.axis + 1) % 3);
            seeds[2*i + 1] = child(parent, (parent.axis + 2) % 3);
        }
        ++h;
        count *= 2;
    }
    #pragma omp parallel for num_threads(THREADS) schedule(static)
    for (int i = 0; i < count; ++i) traverse_orbits(mesh, omp_get_thread_num(), h, seeds[i]);
}

static uint64_t mesh_upper(CapMesh *mesh) {
    uint64_t *counts = mesh->counts[0];
    for (int thread = 1; thread < THREADS; ++thread) {
        for (size_t i = 0; i < mesh->cells; ++i) counts[i] += mesh->counts[thread][i];
        free(mesh->counts[thread]);
    }
    uint64_t maximum = 0;
    if (mesh->chart) {
        for (size_t i = 0; i < mesh->cells; ++i) {
            if (counts[i] > maximum) maximum = counts[i];
        }
        free(mesh->centres);
    } else {
        int reach = mesh->cell_reach, offset = reach + 1;
        for (int j = offset; j < mesh->height - offset; ++j) {
            for (int i = offset; i <= j && i < mesh->width - offset; ++i) {
                uint64_t sum = 0;
                for (int dj = -reach; dj <= reach; ++dj) {
                    size_t row = (size_t)(j + dj) * mesh->width;
                    for (int di = -reach; di <= reach; ++di) sum += counts[row + i + di];
                }
                if (sum > maximum) maximum = sum;
            }
        }
    }
    free(counts);
    return maximum;
}

int main(void) {
    puts("t,N,J,c,r,P,chart,upper,upper_over_6J");
    for (int depth = 0; depth <= LAST_DEPTH; ++depth) {
        double J = exp2(5.0 * depth / 13.0);
        for (int multiplier = 1; multiplier <= 2; ++multiplier) {
            CapMesh mesh = {0};
            initialise_mesh(&mesh, depth, multiplier, J);
            populate_mesh(&mesh);
            uint64_t upper = mesh_upper(&mesh);
            printf("%d,%u,%.12g,%d,%.12g,%d,%d,%llu,%.12g\n", depth, 1u << depth,
                   J, multiplier, mesh.radius, mesh.subdivisions, mesh.chart,
                   (unsigned long long)upper, upper / (6.0 * J));
            fflush(stdout);
        }
    }
    return 0;
}
