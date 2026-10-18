"""
dsh11: the height penalty of the slab bound.
# levels(geom) = #{alpha in O_K : 2^{k+k0} cos(eps) <= alpha <= 2^{k+k0}}  at eps = 4^{-2k/5},
and the ratio to vol = 4^k eps^2.
"""
from math import cos
def count_OK_interval(A,B):
    if B<A: return 0
    r2=2**0.5; tot=0
    bmax=int((abs(A)+abs(B)+4)/r2)+2
    for b in range(-bmax,bmax+1):
        lo=A-b*r2; hi=B-b*r2
        alo=-int((-lo)//1); ahi=int(hi//1)
        if ahi>=alo: tot+=ahi-alo+1
    return tot
print("k   k0    eps        #levels   vol=4^k eps^2   #levels/vol   4^k0   ratio/4^k0")
for k in range(3,11):
    eps = 4.0**(-2.0*k/5.0)
    vol = 4.0**k*eps*eps
    for k0 in range(0,k+1):
        lev = count_OK_interval(2**(k+k0)*cos(eps), 2**(k+k0))
        print("%2d  %2d  %9.5f  %9d  %12.2f  %12.2f  %5d  %8.2f" % (k,k0,eps,lev,vol,lev/vol,4**k0, lev/vol/4**k0))
    print()
