#include <math.h>
#include <stdlib.h>

int cap_diagonal(int grid, int degree, const double *weight, const double *multiplier,
                 double *result) {
    double *points = malloc((grid + 1) * sizeof(double));
    double *previous = malloc((grid + 1) * sizeof(double));
    double *current = malloc((grid + 1) * sizeof(double));
    double *diagonal = malloc((grid + 1) * sizeof(double));
    if (!points || !previous || !current || !diagonal) {
        free(points);
        free(previous);
        free(current);
        free(diagonal);
        return 1;
    }
    for (int i = 0; i <= grid; i++) {
        points[i] = cos(M_PI * i / (2 * grid));
        previous[i] = 1;
        current[i] = points[i];
        diagonal[i] = 1;
    }
    for (int j = 2; j <= degree; j++) {
        double a = 2.0 - 1.0 / j;
        double b = 1.0 - 1.0 / j;
        double c = (2 * j + 1) * multiplier[j];
        for (int i = 0; i <= grid; i++) {
            double p = a * points[i] * current[i] - b * previous[i];
            previous[i] = current[i];
            current[i] = p;
        }
        if ((j & 1) == 0) {
            for (int i = 0; i <= grid; i++)
                diagonal[i] += c * current[i] * current[i];
        }
    }
    double sum = 0, compensation = 0;
    for (int i = 0; i <= grid; i++) {
        double value = diagonal[i] * weight[i] - compensation;
        double next = sum + value;
        compensation = (next - sum) - value;
        sum = next;
    }
    free(points);
    free(previous);
    free(current);
    free(diagonal);
    *result = sum;
    return 0;
}
