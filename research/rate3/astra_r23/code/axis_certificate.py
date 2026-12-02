import ctypes as ct
import numpy as np
from flint import arb
from certificate import dbl,lower_integer,upper_integer
from study import CASES,CODE,build,table


def main():
    lib=ct.CDLL(str(build(CODE/"certificate.c","axis_cert.dylib",True)))
    arr=np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
    lib.certify.argtypes=[ct.c_int]*5+[arr]*3
    a=arb(2).sqrt()-1
    rows=[]
    for k,t,J in CASES:
        if J>1024:continue
        n=int(J)//2*2
        for i,b in enumerate((arb(1),a)):
            norm=(1+b*b+a*a).sqrt()
            z=np.array([dbl(a/norm),dbl((1+b*b).sqrt()/norm)])
            cosine=(1,-1) if i==0 else (1,0,-1,0)
            cs=np.array([cosine[m%len(cosine)] for m in range(n//4+1)],dtype=np.float64)
            out=np.zeros(5)
            lib.certify(n,t,1,1,1,z,cs,out)
            raw,res,defect=out[:3]
            assert max(res,defect)<2**-34
            lo=lower_integer(k,t,J,raw/J)
            hi=upper_integer(k,t,J,raw,arb(0),True)
            rows.append((k,t,J,i,raw/J,res,defect,lo,hi))
    table("axis_certificate.csv","curve t J axis F max_residual max_norm2_defect floor_1e6_lower ceil_1e6_upper",rows)


if __name__=="__main__":main()
