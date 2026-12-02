import math
import numpy as np
from blocks import controls,PATCH,read
from pairs import pack,library
from slice import Slice,fold
from study import CASES,table,WORK


def main():
    src,dst=controls();rows=[]
    for k,t,J in CASES:
        path=WORK/f'b_{k}_{t}.bin'
        n=int(J)//2*2
        data=np.memmap(path,mode='r',dtype='d').reshape(n//2,-1)
        q=data[:,0];js=np.arange(2,n+1,2)
        eng=Slice(t,J)
        i=np.arange(n//2,dtype=np.int64)
        ref=eng.v[i+i*i//4]
        ix=np.argmax(abs(q-ref))
        rows.append((k,t,J,0,int(js[ix]),0,0,q[ix],ref[ix],abs(q[ix]-ref[ix])))
        U=(2*js+1.)@(q*q)/J;V=(2*js+1.)@(ref*ref)/J
        rows.append((k,t,J,1,n,0,0,U,V,abs(U-V)))
        start=24576 if n>24576 else 0
        sel=np.unique(np.clip(np.array([start+2,(start+n)//4*2,n-2,n]),2,n))
        look=np.array([(s,d) for s in (0,2,3,4,5,7) for d in range(len(dst))
                       if np.isfinite(data[-1,PATCH*PATCH+s*len(dst)+d])])
        pts=np.stack((src[look[:,0]],dst[look[:,1]]),axis=1)
        x,y,ids=pack(pts);q=np.zeros((len(sel),len(pts)))
        library().mixed(len(sel),sel.astype(np.int32),t,len(x),x,len(y),y,len(pts),ids,q)
        by=data[sel//2-1][:,PATCH*PATCH+look[:,0]*len(dst)+look[:,1]]
        i,j=np.unravel_index(abs(q-by).argmax(),q.shape)
        rows.append((k,t,J,2,sel[i],*look[j],by[i,j],q[i,j],abs(by[i,j]-q[i,j])))
        mask=np.isfinite(data[-1,PATCH*PATCH:])
        assert mask.any() and np.isfinite(data[:,0]).all()
    table("precision.csv","curve t J method j source target computed independent abs_error",rows)


if __name__=="__main__":main()
