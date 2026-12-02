import csv
import gzip
import math
import os
import signal
import sys
import tempfile
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
RATE = OUT.parent / 'research' / 'rate3'
os.environ.update({key: '1' for key in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS',
                   'VECLIB_MAXIMUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS')})
sys.dont_write_bytecode = True
sys.path.insert(0, str(RATE / 'astra_r21' / 'code'))

import numpy as np
from scipy.spatial import cKDTree
from cap_scan import centres, compile_c, counts_mitm, spinor_ball, state_count

os.environ['OMP_NUM_THREADS'] = '1'


def fixed_centres():
    z = np.array([0., 1/math.sqrt(2), -1/math.sqrt(2), 1/math.sqrt(3), .6, -.5469,
                  .3123, -.2711, .5937, -.6421, .0871, .4418])
    phi = np.array([0., 0., 0., math.pi/4, 0., math.pi/8, .4142, 1.2071,
                    2.3359, .8812, 3.0017, .1666])
    r = np.sqrt(1-z*z)
    return np.column_stack([r*np.cos(phi), r*np.sin(phi), z])


def archived():
    rows = {}
    with gzip.open(RATE / 'astra_r21' / 'data' / 'cap_samples.csv.gz', 'rt') as f:
        for row in csv.DictReader(f):
            if int(row['H']) == 4:
                tau = int(row['tau'])
                samples = rows.setdefault(tau, [])
                assert int(row['sample']) == len(samples)
                samples.append(([float(row[k]) for k in ('x','y','z')], int(row['count'])))
    return rows


def ranked(w, tau, design, points, counts):
    e = 2**(-2*tau/5)
    volume = state_count(tau) * math.sin(e/2)**2
    levels = sorted(set(map(int, counts)), reverse=True)
    for i, (p, n) in enumerate(zip(points, counts)):
        w.writerow(('[NUMERICAL]', tau, design, len(points), i, levels.index(n)+1,
                    *p, e, n, volume, n/volume))


def main():
    signal.alarm(3530)
    archive = archived()
    with tempfile.TemporaryDirectory(dir=OUT/'code') as tmp:
        lib = compile_c(tmp, 'caps', True)
        states, height = spinor_ball(lib, 18)
        fixed = fixed_centres()
        trees = {}
        for h in (16,17,18):
            trees[h] = cKDTree(states[height<=h])
        with (OUT/'data'/'cap_ranks.csv').open('w', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow('tag tau design n_design sample rank x y z e count volume count_over_volume'.split())
            for tau in range(31):
                e = 2**(-2*tau/5)
                base = min(18, tau)
                if tau < 16:
                    trees[base] = cKDTree(states[height<=base])

                def hits(pts, radius, b=base):
                    return counts_mitm(pts, radius, tau, b, trees, [], False)[0]

                if tau in archive:
                    points = np.array([p for p, n in archive[tau]])
                    n = np.array([n for p, n in archive[tau]], dtype=np.int64)
                    assert len(n) == 1038
                elif tau >= 12:
                    points = centres(e)
                    n = hits(points, e)
                alt = 17 if tau>=18 else base
                if tau >= 12:
                    check = n >= sorted(set(n), reverse=True)[2]
                    for off in (-2.e-13,2.e-13):
                        assert np.array_equal(hits(points[check], e+off, alt), n[check])
                    ranked(writer, tau, 0, points, n)
                count = hits(fixed, e)
                for off in (-2.e-13,2.e-13):
                    assert np.array_equal(hits(fixed, e+off, alt), count)
                ranked(writer, tau, 1, fixed, count)
                f.flush()
                if tau < 16:
                    del trees[base]


if __name__ == '__main__':
    main()
