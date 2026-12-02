import csv
import math
import sys

sys.dont_write_bytecode = True
from remainder import DATA, RATE, cap_power
import numpy as np

def diagonal_interpolation_error(J,d,G,B0):
    degrees=np.arange(0,d+1,2)
    weights=(2*degrees+1)*cap_power(1/J,d)[::2]
    e=math.factorial(7)**2/math.factorial(14)*(2*degrees*math.pi/(2*G))**14
    return B0*np.dot(weights,e)

def prepare():
    modes={}
    with (DATA/'remainder_modes.csv').open() as f:
        for r in csv.DictReader(f):
            if int(r['axis'])==0:
                modes[int(r['t'])]=float(r['S_trunc_over_W'])+float(r['tail_over_W'])
    with (DATA/'remainder_polar.csv').open('w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('tag t J rho B0_over_W D_lower_over_W interpolation_over_W S_upper_over_W energy_sqrt_variation_over_sqrtW equal_variation_over_W ball_R_upper_over_W'.split())
        with (RATE/'astra_r24/C/data/cap_slabs.csv').open() as g:
            for r in csv.DictReader(g):
                if int(r['axis']):continue
                t=int(r['t']);N=2**t;J=float(r['J']);d=int(r['degree']);G=int(r['grid'])
                B=float(r['equal_tail_bound_over_W'])*7*d**14/(2*J)**16
                inter=diagonal_interpolation_error(J,d,G,B)
                D=float(r['equal_trunc_over_W'])-inter
                m=math.ceil(40*J)
                jj=np.arange(m+1)
                wt=(2*jj+1)*cap_power(1/J,m)
                M1=np.dot(wt,jj)+2*(2*J)**16/(13*m**13)
                M2=np.dot(wt,jj**2)+2*(2*J)**16/(12*m**12)
                rho=N**(-10/11)/16
                de=(t+1)*rho*math.sqrt(M2/J**1.25)
                dd=2*rho*B*M1
                wr.writerow(('[NUMERICAL]',t,J,rho,B,D,inter,modes[t],de,dd,(math.sqrt(modes[t])+de)**2-D/2+dd))

if __name__=='__main__':
    prepare()
