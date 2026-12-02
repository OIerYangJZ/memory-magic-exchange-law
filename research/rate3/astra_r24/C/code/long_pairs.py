import csv
import math
import sys

sys.dont_write_bytecode = True
from cap_slabs import RATE, cap_power
import numpy as np

sys.path.insert(0,str(RATE/'numerics'))
from check_midpoints import I, mul, shells


def exact_states(shells_by_cost, depth, den):
    points = set()
    for shell in shells_by_cost[depth::-2]:
        for matrix in shell:
            column = tuple(matrix[k]*den for k in (5,6,11,12,17,18))
            divisor = 2**matrix[0]
            assert all(c % divisor == 0 for c in column)
            points.add(tuple(c//divisor for c in column))
    assert len(points) == 12*(2**depth)-6
    return np.array(sorted(points),dtype=np.int64).reshape(-1,3,2)


def packed(points, den):
    assert np.max(np.abs(points)) <= den
    ids = np.zeros(len(points),dtype=np.int64)
    for column in points.reshape(-1,6).T:
        ids = ids*(2*den+1)+column+den
    return ids


def rotated_ids(rotation, points, keys, den):
    cols = np.array(rotation[1:],dtype=np.int64).reshape(3,3,2)
    a,b = cols[:,:,0],cols[:,:,1]
    p,r = points[:,:,0],points[:,:,1]
    rotated = np.stack((p@a.T+2*r@b.T,p@b.T+r@a.T),axis=2)
    divisor = 2**rotation[0]
    assert not np.any(rotated % divisor)
    values = packed(rotated//divisor,den)
    ids = np.searchsorted(keys,values)
    assert np.array_equal(keys[ids],values)
    return ids


def short_counts(t, shells_by_cost):
    den = 2**(t//2)
    s0 = (3*t)//11
    complete = exact_states(shells_by_cost,t,den)
    keys = packed(complete,den)
    assert np.all(np.diff(keys)>0)
    count = np.zeros((len(keys),len(keys)),dtype=np.uint8)
    total = 0
    for s in range(s0+1):
        points = exact_states(shells_by_cost,t-s,den)
        for k in sorted(shells_by_cost[2*s]):
            if s==0:
                a, b = I, k
            else:
                for a in sorted(shells_by_cost[s]):
                    b = mul(k,a)
                    if b in shells_by_cost[s]:
                        break
                else:
                    raise ArithmeticError(k)
            left = rotated_ids(a,points,keys,den)
            right = rotated_ids(b,points,keys,den)
            count[left,right] += 4
        total += len(shells_by_cost[2*s])*24*(2**(t-s+1)-1)
    assert np.max(count)<=16 and np.array_equal(count,count.T)
    assert int(count.sum()) == total
    return count, (complete[:,:,0]+math.sqrt(2)*complete[:,:,1])/den


def measure(t, axis_id, axis, states, short):
    N = 2**t
    q = 2*N-1
    J = N**(4/11)
    W = N*J**1.25
    d = 2*math.ceil(8*J)
    u = np.clip(states@(axis/np.linalg.norm(axis)),-1.,1.)
    theta = np.arccos(u)
    P = np.polynomial.legendre.legvander(u,d)
    weights = (2*np.arange(d+1)+1)*cap_power(1/J,d)
    columns = P*weights
    microscale = N**(-21/11)
    retained_count = 0
    removed_short = removed_micro = retained = full = 0.
    for begin in range(0,len(u),128):
        end = min(begin+128,len(u))
        h = columns[begin:end]@P.T
        short_slice = short[begin:end]
        long = 16-short_slice
        gap = abs(u[begin:end,None]-u)
        dtheta = abs(theta[begin:end,None]-theta)
        assert np.min(abs(gap-microscale))>2**-38
        assert np.min(abs(dtheta-16/J))>2**-23
        h[dtheta>16/J] = 0
        mid = gap>microscale
        retained_count += int(np.sum(long*mid*(dtheta<=16/J)))
        removed_short += np.sum(h*short_slice)/576
        removed_micro += np.sum(h*long*(~mid))/576
        retained += np.sum(h*long*mid)/576
        full += np.sum(h)/36
    parity = (np.arange(d+1)%2==0) & (np.arange(d+1)>0)
    spectral = np.dot(weights[parity], (P[:,parity].sum(axis=0)/6)**2)
    tail = q*q*(2*J)**16 / (7*d**14)
    assert abs(full-q*q-spectral)<max(1e-8,2*tail)
    assert abs(full-retained-removed_micro-removed_short)<1e-7
    return ('[NUMERICAL]', t, axis_id, J, d, (3*t)//11, retained_count,
            int(short.sum()), q*q/W, removed_short/W, removed_micro/W,
            (retained-q*q)/W,(full-q*q)/W,tail/W)


def main():
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(('tag','t','axis','J','degree','s0','long_mid_support_word_pairs',
                     'short_word_pairs','q2_over_W','short_mass_over_W',
                     'long_micro_mass_over_W','long_mid_centered_over_W',
                     'full_centered_over_W','kernel_tail_bound_over_W'))
    shells_by_cost = shells(8)
    for t in (6,8):
        short, states = short_counts(t,shells_by_cost)
        axes = ([0,0,1],[1,math.sqrt(3),math.sqrt(5)],[math.sqrt(3)/2**t,math.sqrt(5)/2**t,1])
        for axis_id,axis in enumerate(axes):
            writer.writerow(measure(t,axis_id,np.asarray(axis),states,short))
            sys.stdout.flush()


if __name__ == '__main__':
    main()
