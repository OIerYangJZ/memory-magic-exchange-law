#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

enum { K = 8, SIDE = 1 << (K / 2) };

static int mod(int a, int m) {
    int r = a % m;
    return r < 0 ? r + m : r;
}

static int divisible(int a, int b, int k) {
    return a % (1 << ((k + 1) / 2)) == 0 && b % (1 << (k / 2)) == 0;
}

static void dyadic(double cov[SIDE][SIDE], int t) {
    double weights[SIDE][SIDE] = {{0}};
    for (int v = 0; v <= t; ++v) {
        int bit = (t + v + (v == t - 1)) % 2;
        int scale = 1 << (v / 2);
        int ca = v % 2 ? 2 * scale * bit : scale;
        int cb = v % 2 ? scale : scale * bit;
        int depth = v + 2;
        double value = (4.0 / 3) * (1 + (v > 0));
        if (v == t) {
            ca = cb = 0;
            depth = t;
            value = 4.0 / 3;
        }
        int k = depth < K ? depth : K;
        for (int a = 0; a < SIDE; ++a)
            for (int b = 0; b < SIDE; ++b)
                if (divisible(a - ca, b - cb, k))
                    weights[a][b] += ldexp(value, k - depth);
    }
    for (int a = 0; a < SIDE; ++a)
        for (int b = 0; b < SIDE; ++b) {
            double sum = 0;
            for (int i = 0; i < SIDE; ++i)
                for (int j = 0; j < SIDE; ++j)
                    sum += weights[i][j] * weights[(i+a)%SIDE][(j+b)%SIDE];
            cov[a][b] = sum / (SIDE * SIDE);
        }
}

static double primitive_terms(int a, int b, int p, int q) {
    int d1 = a % p == 0 && b % p == 0;
    int d2 = a % (p*p) == 0 && b % (p*p) == 0;
    double q2 = (double)q*q;
    return (q*d1 - 1) / q2 + (q2*d2 - q*d1) / (q2*q2);
}

static double local(int a, int b, int sa, int sb, int p, int q) {
    int chi = q % 4 == 1 ? 1 : -1;
    double w = 1.0 + (double)chi/q;
    return 1 + (2*primitive_terms(a,b,p,q) +
        primitive_terms(a-2*sa,b-2*sb,p,q) +
        primitive_terms(a+2*sa,b+2*sb,p,q)) / (w*w);
}

typedef struct {
    int root;
    double plus[289], minus[289];
} Split;

static Split split_table(int p, int sa, int sb) {
    Split table = {0};
    int m = p*p, r = 1;
    while (r < m && r*r % m != 2) ++r;
    if (r == m) abort();
    table.root = r;
    for (int i = 0; i < m; ++i) {
        table.plus[i] = local(i,0,mod(sa+r*sb,m),0,p,p);
        table.minus[i] = local(i,0,mod(sa-r*sb,m),0,p,p);
    }
    return table;
}

int main(void) {
    const double root2 = sqrt(2.0);
    puts("t,J,s_over_J,shifts,area,local_sum,local_error,tent_sum,tent_error,tag");
    for (int t = 2; t <= 40; ++t) {
        double two[SIDE][SIDE], three[9][9];
        dyadic(two,t);
        int sa = t%2 ? 0 : 1 << (t/2);
        int sb = t%2 ? 1 << (t/2) : 0;
        for (int a = 0; a < 9; ++a)
            for (int b = 0; b < 9; ++b)
                three[a][b] = local(a,b,sa%9,sb%9,3,9);
        Split seven = split_table(7,sa,sb), seventeen = split_table(17,sa,sb);
        double s = sa + sb*root2;
        double width = exp2((3.0*t)/22), j = exp2((4.0*t)/11);
        int bmax = (int)ceil((s + width)/(2*root2));
        uint64_t count = 0;
        double total = 0, tent = 0;
        for (int b = -bmax; b <= bmax; ++b) {
            double rb = b*root2;
            int lo = (int)ceil(fmax(-rb,rb-s));
            int hi = (int)floor(fmin(width-rb,rb+s));
            int b7 = mod(seven.root*b,49), b17 = mod(seventeen.root*b,289);
            double row = 0, row_tent = 0;
            for (int a = lo; a <= hi; ++a) {
                if (!a && !b) continue;
                double u = a + rb, v = a-rb;
                double w = two[mod(a,SIDE)][mod(b,SIDE)] * three[mod(a,9)][mod(b,9)]
                    * seven.plus[mod(a+b7,49)] * seven.minus[mod(a-b7,49)]
                    * seventeen.plus[mod(a+b17,289)] * seventeen.minus[mod(a-b17,289)];
                row += w;
                row_tent += w * fmax(0,1-u/width) * fmax(0,1-fabs(v)/s);
                count += 2;
            }
            total += 2*row;
            tent += 2*row_tent;
        }
        double area = root2*s*width;
        printf("%d,%.14g,%.14g,%llu,%.14g,%.14g,%.12g,%.14g,%.12g,[NUMERICAL]\n",
            t,j,width,(unsigned long long)count,area,total,total-area,tent,tent-area/4);
    }
    return 0;
}
