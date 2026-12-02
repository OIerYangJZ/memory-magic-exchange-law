from prefix import CODE, DATA, read_reference
import csv
import ctypes
import math
import os
from pathlib import Path
import subprocess
import tempfile
import numpy as np


def band_values(index, angle, t, k, j, m, reference):
    select = index[:,0] == j
    indices = index[select]
    order = np.lexsort((indices[:,2], indices[:,1]))
    ab = indices[order,1:3]
    w = indices[order,3]
    u = angle[select][order]
    start = np.r_[0,np.flatnonzero(np.any(ab[1:] != ab[:-1],axis=1))+1]
    mass = np.add.reduceat(w.astype(np.int64),start)
    labels = np.zeros(len(start),dtype=np.int64)
    for i in range(k):
        labels += ((ab[start,i%2] >> (i//2)) & 1) << i
    parts = 2**k
    group = np.zeros((parts,m-1))
    group_mass = np.zeros(parts,dtype=np.int64)
    np.add.at(group_mass,labels,mass)
    assert group_mass.sum() == reference[t,j][0]
    r = np.arange(1,m)
    weight = 2*(1-r/m)/m
    diagonal = 0.
    for p in range(0,len(start),384):
        q = min(p+384,len(start))
        i = start[p]
        end = start[q] if q < len(start) else len(w)
        values = np.cos(8*u[i:end,None]*r)*w[i:end,None]
        fibre = np.add.reduceat(values,start[p:q]-i,axis=0)
        diagonal += np.sum(fibre**2 * weight)
        np.add.at(group,labels[p:q],fibre)
    rms = np.linalg.norm(group.sum(axis=0))/math.sqrt(m-1)
    rms_discrepancy = abs(rms-reference[t,j][1])
    same = np.sum(group**2 * weight)
    removed_mass = int(mass@mass)
    main_numerator = int(group_mass@group_mass) - removed_mass
    return (t,j,k,m,int(group_mass.sum()),len(mass),removed_mass,main_numerator,
            main_numerator/m,diagonal,same,same-diagonal,(same-diagonal)/2**(8*t/13),
            rms_discrepancy)


def main():
    reference = read_reference()
    with tempfile.TemporaryDirectory(dir=CODE) as tmp:
        so = Path(tmp)/"fibres.dylib"
        subprocess.run(["clang","-O3","-fPIC","-dynamiclib",str(CODE/"prefix.c"),"-o",str(so)],
                       check=True,env={**os.environ,"TMPDIR":tmp})
        lib = ctypes.CDLL(str(so))
        ivec = np.ctypeslib.ndpointer(np.int32,flags="C_CONTIGUOUS")
        dvec = np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS")
        lib.fibre_angles.argtypes = [ctypes.c_int]*3 + [ivec,ctypes.c_int64,ivec,dvec]
        lib.fibre_angles.restype = ctypes.c_int64
        with (DATA/"diagonal.csv").open("w") as f:
            writer = csv.writer(f,lineterminator="\n")
            writer.writerow(("t","j","k","m","B","latitudes","sum_r2","mM","M","D",
                             "D_plus_P_minus_M","P_minus_M","P_minus_M_over_N_8_13","rms_check"))
            for t in (8,12,16,20,30):
                J = 2**(5*t/13)
                bands = int(J)
                bins = 1+int(bands*(1/math.sqrt(3)+1/J))
                selected = [263,758,1543,1715] if t==30 else range(bins)
                flags = np.zeros(bins,dtype=np.int32)
                flags[selected] = 1
                cap = 1+sum(reference[t,j][0] for j in selected)//4
                index = np.empty((cap,4),dtype=np.int32)
                angles = np.empty(cap)
                used = lib.fibre_angles(t,bands,bins,flags,cap,index,angles)
                for j in selected:
                    row = band_values(index[:used],angles[:used],t,2*t//13,j,1+bands//8,reference)
                    writer.writerow(row)
                f.flush()


if __name__ == "__main__":
    main()
