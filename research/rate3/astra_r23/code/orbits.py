import itertools
import numpy as np
from slice import fold,unit

Z=np.array([1.,0.,0.])
H=np.array([[0.,0.,1.],[0.,-1.,0.],[1.,0.,0.]])
T=np.array([[1.,-1.,0.],[1.,1.,0.],[0.,0.,np.sqrt(2.)]])/np.sqrt(2.)
S=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]])
PERIOD=unit(np.array([1.,1.,np.sqrt(2.)-1.]))


def word_axes(depth):
    cliff=[]
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product([-1,1],repeat=3):
            c=np.eye(3)[list(perm)]*np.array(signs)[:,None]
            if np.linalg.det(c)>0:cliff.append(c)
    classes={}
    for cost in range(depth+1):
        for prefix in (0,1):
            length=cost-prefix
            if length<0:continue
            for bits in itertools.product((0,1),repeat=length):
                a=T.copy() if prefix else np.eye(3)
                for bit in bits:a=a@(S@H@T if bit else H@T)
                for ci,c in enumerate(cliff):
                    g=a@c
                    if np.linalg.norm(g-np.eye(3))<1.e-10:continue
                    w,v=np.linalg.eigh((g+g.T)/2)
                    p=fold(v[:,-1])
                    p[np.abs(p)<2e-13]=0.;p=unit(p)
                    key=tuple(np.round(p,11))
                    if key not in classes:
                        classes[key]=(cost,p,prefix,sum(b<<i for i,b in enumerate(bits)),ci)
    return sorted(classes.values(),key=lambda row:(row[0],tuple(row[1])))


def exact_axes():
    a=word_axes(6)
    return np.vstack((Z,unit(np.array([1.,1.,0.])),unit(np.ones(3)),
                      *[a[i][1] for i in (3,4,5,7,8,10,11,12,16)]))
