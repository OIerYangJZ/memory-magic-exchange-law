import csv
from fractions import Fraction as F
from math import ceil, factorial, floor
from pathlib import Path

B=1<<160
def enclose(a,b):
    return F(floor(B*a),B),F(ceil(B*b),B)

def mul(a,b):
    e=[x*y for x in a for y in b]
    return enclose(min(e),max(e))

def sub(a,b):
    return enclose(a[0]-b[1],a[1]-b[0])

def scale(a,k):
    return mul(a,(k,k))

def cos_partial(x,m):
    return sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(m+1))

def case(t):
    N=2**t
    lo,hi=0,B
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**11*N**4<=B**11:
            lo=mid
        else:
            hi=mid
    a,upper=F(lo,B),F(hi,B)
    c=enclose(cos_partial(upper,13),cos_partial(a,14))
    one=(F(1),F(1))
    P=[one,c]
    stop=48
    for j in range(1,stop+1):
        P.append(scale(sub(scale(mul(c,P[j]),2*j+1),scale(P[j-1],j)),F(1,j+1)))
    lam={4:F(1,2),6:F(-9,4),8:F(17,8),10:F(15,16)}
    total=F(N*(t+1)**2,7*stop**14)*(2/a)**16
    for j in range(4,stop+1,2):
        lo,hi=sub(P[j-1],P[j+1])
        b=min(1,max(abs(lo),abs(hi))/((2*j+1)*(1-c[1])))
        power=N*(t+1)**2
        if j in lam:
            prev,cur=0,1
            for s in range(t):
                prev,cur=cur,lam[j]*cur-2*prev
            power=cur**2
        total+=(2*j+1)*power*b**16
    upper=ceil(total*1000)
    assert upper*3 < (2*N-1)*1000
    return ('[PROVED]',t,stop,upper,3*upper-(2*N-1)*1000)

if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'data/remainder_certificate.csv'
    with path.open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('tag t degree ceil_1000_S_upper numerator_R_upper_over_3000'.split())
        w.writerows(case(t) for t in range(3,7))
