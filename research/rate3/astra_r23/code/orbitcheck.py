import sys
import numpy as np
from orbits import exact_axes
from pairs import evaluate,pack,library
from slice import axes,fold,Slice
from study import CASES,WORK,table
from transfer import values


def run():
    rows=[]
    a=exact_axes();count=len(a)
    for k,t,J in CASES:
        s=np.load(WORK/f"s_{k}_{t}.npz");p=np.load(WORK/f"period_{k}_{t}.npz");n=int(J)//2*2
        q=np.memmap(WORK/f'w_{k}_{t}.bin',mode='r',dtype='d').reshape(-1,count,count)
        j=np.arange(2,n+1,2);f=np.einsum('l,lij,lij->ij',(2*j+1.)/J,q,q)
        i=p['values'].argmax();xy=fold(p['points'][i])
        ds=np.linalg.norm(a[None]-xy[:,None],axis=2);near=ds.argmin(axis=1)
        if p['nj']==n//2: val=p['values'][i];method=0
        elif np.max(ds[:,0])<1.e-14:val=s['row'][-2];method=4
        elif ds.min(axis=1).max()<1.e-12: val=f[tuple(near)];method=1
        else:
            dd=np.linalg.norm(axes()[0][None,:4]-xy[:,None],axis=2)
            side,h=np.unravel_index(dd.argmin(),dd.shape)
            if dd[side,h]<1.e-12:
                eng=Slice(t,J)
                val=(eng.value if h==0 else lambda pts:values(h,pts,eng))(xy[1-side,None])[0];method=2
            else:
                val=evaluate(t,J,xy[None],int(J),0)[0][0];method=3
        np.savez(WORK/f'of_{k}_{t}',gram=f,idx=i,full=val,method=method)
        ref=s['row'][-2];rows.append((k,t,J,0,0,0,n,f[0,0],ref,abs(f[0,0]-ref)))
        for iz in (3,4,5,6):
            mask=(p['family'][:,0]==0)
            ind=np.flatnonzero(mask)[np.linalg.norm(fold(p['points'][mask,0])-a[iz],axis=1).argmin()]
            if p['nj']==n//2:
                ref=p['values'][ind];rows.append((k,t,J,1,iz,iz,n,f[iz,iz],ref,abs(f[iz,iz]-ref)))
        selected=np.unique([max(2,n//4*2),n])
        index=[(3,3),(4,4),(5,5),(3,4),(1,3),(6,9)]
        x,y,ids=pack(np.array([[a[i],a[l]] for i,l in index]))
        raw=np.zeros((len(selected),len(index)))
        library().mixed(len(selected),selected.astype(np.int32),t,len(x),x,len(y),y,len(ids),ids,raw)
        for l,(i0,i1) in enumerate(index):
            for h,degree in enumerate(selected):
                v=q[degree//2-1,i0,i1];ref=raw[h,l]
                rows.append((k,t,J,2,i0,i1,degree,v,ref,abs(v-ref)))
    table("orbit_checks.csv","curve t J method i l j computed independent abs_error",rows)


if __name__=="__main__":run()
