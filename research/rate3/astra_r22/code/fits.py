import csv
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "data"
CURVES = [Fraction(v) for v in ("1/5", "1/4", "3/10", "1/3", "2/5")]


def records(filename):
    with (DATA / filename).open() as f:
        return list(csv.DictReader(f))


def by_curve(rows):
    return {(int(r["t"]), Fraction(int(r["k_num"]), int(r["k_den"]))): r for r in rows}


def write_table(filename, columns, rows):
    with (DATA / filename).open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)


def collect():
    lattice = by_curve(records("latitude.csv"))
    if (DATA/"latitude_high.csv").exists():
        lattice.update(by_curve(records("latitude_high.csv")))
    sample = by_curve(records("fibre_sample.csv"))
    sample.update(by_curve(records("fibre_deep.csv")))
    spectral = {(int(r["t"]), Fraction(r["kappa"])): r for r in records("spectral.csv")}
    groups = defaultdict(list)
    cross_checks = []
    combined = []
    for (t, k), r in sorted(spectral.items()):
        J, U = float(r["J"]), float(r["U"])
        sampled = sample[t,k]
        Ds, se = float(sampled["D"]), float(sampled["D_se"])
        if (t,k) in lattice:
            full = lattice[t,k]
            D = float(full["D"])
            assert int(full["states"]) == 6*(2**(t+1)-1)
            cross_checks.append([t,k.numerator,k.denominator,J,U,float(full["U"]),
                                 U-float(full["U"]),D,Ds,se,(Ds-D)/se])
            source, D_se = 0, 0.
        else:
            D, D_se, source = Ds, se, 1
        combined.append([t,k.numerator,k.denominator,J,int(r["jmax"]),U,D,U-D,source,D_se])
        groups[k].append((t,J,U,D,U-D))
    write_table("energy.csv",["t","k_num","k_den","J","jmax","U","D","O","D_sampled","D_sampling_se"], combined)
    write_table("cross_checks.csv",["t","k_num","k_den","J","U_spec","U_lat","difference","D_lat","D_mc","D_mc_se","D_pull"], cross_checks)
    return groups


def fit(groups):
    fits, residuals = [], []
    for k in CURVES:
        data = np.asarray(sorted(groups[k]))
        t, J = data[:,:2].T
        for minimum, maximum in [(12,int(max(t)-1)),(24,int(max(t)-1)),(12,30)]:
            train = (t>=minimum) & (t<=maximum)
            hold = t>maximum
            if not np.any(hold) or train.sum()<2:
                continue
            for col, part in enumerate(("U","D","O"),start=2):
                y = data[:,col]
                sign = np.sign(y[train][0])
                assert (y*sign>0).all()
                for model, x in (("t",t),("J",J)):
                    X = np.column_stack((np.ones_like(t),np.log(x)))
                    coef = np.linalg.lstsq(X[train],np.log(np.abs(y[train])),rcond=None)[0]
                    logpred = X @ coef
                    pred = sign*np.exp(logpred)
                    error = y-pred
                    logerror = np.log(np.abs(y))-logpred
                    key = [k.numerator,k.denominator,part,model,minimum,maximum]
                    rms = lambda arr: np.sqrt(np.mean(arr*arr))
                    fits.append(key+[int(train.sum()), int(hold.sum()), sign*np.exp(coef[0]),coef[1],
                                     rms(logerror[train]),rms(logerror[hold]),rms(error[train]),rms(error[hold]),
                                     int(t[-1]),y[-1],pred[-1],error[-1],logerror[-1]])
                    for i in np.flatnonzero(train|hold):
                        residuals.append(key+[int(t[i]),J[i],int(hold[i]),y[i],pred[i],error[i],logerror[i]])
    keys=["k_num","k_den","component","base","t_min_train","t_max_train"]
    write_table("fits.csv",keys+["n_train","n_holdout","a","exponent","train_log_rmse",
                "holdout_log_rmse","train_rmse","holdout_rmse","t_last","last_observed",
                "last_predicted","last_residual","last_log_residual"],fits)
    write_table("residuals.csv",keys+["t","J","held_out","observed","predicted","residual","log_abs_residual_ratio"],residuals)


if __name__=="__main__":
    fit(collect())
