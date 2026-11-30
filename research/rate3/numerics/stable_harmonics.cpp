// Stable normalized real cosine spherical harmonics, m=0,4,8,... .
// Upward degree recurrence with a scaled diagonal initial value.
// Output is row-major [m/4, angle], normalized for area dOmega/(4*pi).
#include <cmath>
#include <cstddef>
#include <limits>
extern "C" int d4_harmonics(int j, size_t n, const double *theta, double *out) {
    if (j < 0) return 1;
    for (size_t a=0; a<n; ++a) {
        const double x=std::cos(theta[a]), s=std::abs(std::sin(theta[a]));
        double logdiag=0.;
        for (int m=0; m<=j; ++m) {
            if (m>0) logdiag += 0.5*std::log((2.*m+1)/(2.*m)) + (s==0 ? -INFINITY : std::log(s));
            if (m%4) continue;
            if (s==0 && m>0) {out[(m/4)*n+a]=0.;continue;}
            const double lb=logdiag/std::log(2.);
            int exponent=static_cast<int>(std::floor(lb));
            double prev=std::exp2(lb-exponent), curr=prev;
            if (j>m) {
                curr=std::sqrt(2.*m+3)*x*prev;
                for (int l=m+2;l<=j;++l) {
                    double l2=double(l)*l, mm=double(m)*m;
                    const double aa=std::sqrt((4*l2-1)/(l2-mm));
                    const double bb=std::sqrt(((2.*l+1)*((l-1.)*(l-1.)-mm))/((2.*l-3)*(l2-mm)));
                    const double next=aa*x*curr-bb*prev;
                    prev=curr;curr=next;
                    if (std::abs(curr)>1e100 || std::abs(prev)>1e100) {
                        curr=std::ldexp(curr,-300);prev=std::ldexp(prev,-300);exponent+=300;
                    }
                }
            }
            double v=std::ldexp(curr,exponent)*(m ? std::sqrt(2.) : 1.);
            if (!std::isfinite(v)) return 2;
            out[(m/4)*n+a]=v;
        }
    }
    return 0;
}
