import csv
import math
from collections import defaultdict

from study import DATA,OUT


def read(name):
    with (DATA/name).open() as f:
        return list(csv.DictReader(f))


def matrix(cols,header,rows):
    return "\\[\n\\begin{array}{"+cols+"}\n"+header+"\\\\\\hline\n"+"\\\\\n".join(
        "&".join(row) for row in rows)+"\n\\end{array}\n\\]"


def main():
    rr=read("maxima.csv")
    mx={(int(r["curve"]),int(r["t"]),int(r["scope"])):r for r in rr}
    fixed={};conjugate={}
    with (DATA/"periodic.csv").open() as f:
        for r in csv.DictReader(f):
            if r["family"]=="6" and r["source"]==r["target"]=="3":
                fixed[int(r["curve"]),int(r["t"])]=float(r["F"])
            if r["family"]=="6" and r["source"]==r["target"]=="4":
                conjugate[int(r["curve"]),int(r["t"])]=float(r["F"])
    out=[]
    use=[(k,t) for (k,t,scope),r in mx.items() if scope==3 and float(r["J"]) in (1024,4096,16384,65536)]
    def fraction(k):return "1/3" if k==3 else "2/5"
    def val(k,t,scope):return float(mx[k,t,scope]["F"])
    out.append(r"[NUMERICAL] **G2.11.** Let \(\widehat S^2,\widehat S\) denote the representative values at the full-degree sampled maxima under G2.7, and \(W=F_t(p_*,p_*),\ W_\bullet=F_t(p_\bullet,p_\bullet)\) with the two axes of G3.13.")
    out.append(matrix("crrrrrrrr",r"\kappa&t&J&U_t&\widehat S^2&\widehat S&W&W_\bullet&W/U_t",[
        [fraction(k),str(t),str(round(float(mx[k,t,3]["J"]))),*[f"{val(k,t,s):.5f}" for s in (0,2,3)],
         f"{fixed[k,t]:.5f}",f"{conjugate[k,t]:.5f}",f"{fixed[k,t]/val(k,t,0):.4f}"] for k,t in use]))
    high=[(k,t) for k,t,scope in mx if scope==3 and float(mx[k,t,scope]["J"])>=1024]
    count=[sum(float(mx[k,t,s]["F_over_pole"])==1. for k,t in high) for s in (2,3)]
    lo=[val(k,t,3)/(math.log2(float(mx[k,t,3]["J"])))**2 for k,t in high if float(mx[k,t,3]["J"])>=4096]
    out.append(r"\["+"\n"+r"\#\{(c,t):t\in T_c,\ J\ge1024\}="+str(len(high))+
               r",\quad(\#\{\widehat S^2=U_t\},\#\{\widehat S=U_t\})_{J\ge1024}=("+",".join(map(str,count))+
               r"),\qquad \left[\min,\max\right]_{J\ge4096}\frac{\widehat S}{(\log_2J)^2}=["+
               f"{min(lo):.6f},{max(lo):.6f}].\n"+r"\]")
    surplus=[max((float(mx[k,t,scope]["largest_float"])-val(k,t,0))/val(k,t,0) for k,t in high)
             for scope in (2,3)]
    out.append(r"\[\left(\max_{J\ge1024}(L_2/U_t-1),\max_{J\ge1024}(L_3/U_t-1)\right)=("+
               ",".join(f"{v:.9f}" for v in surplus)+r"),\quad L_i=\texttt{largest\_float}_i.\]")
    on_axis=[]
    for scope in (2,3):
        on_axis.append(sum(all(int(mx[k,t,scope][side+"_height"])==0 and float(mx[k,t,scope]["Jd"+side])<1.e-12
                               for side in ("x","y")) for k,t in high))
    out.append(r"\[\left(\#\{(\kappa,t):J\ge1024,\ (x_i,y_i)\in D_0^2\}\right)_{i=2,3}=("+
               ",".join(map(str,on_axis))+r"),\qquad D_0=\mathrm{Cliff}\,\hat z.\]")
    out.append(r"[NUMERICAL] **G2.12.** With \(F_t=E_t/(NJ)\), the shallow exceptions with \(\widehat S/U_t>1.001\) are")
    early=[(k,t) for k,t,scope in mx if scope==3 and float(mx[k,t,3]["F_over_pole"])>1.001]
    period=(1/math.sqrt(5-2*math.sqrt(2)),)*2+((math.sqrt(2)-1)/math.sqrt(5-2*math.sqrt(2)),)
    def scaled_distance(row,side):
        point=[float(row[side+str(i)]) for i in (1,2,3)]
        return 2*float(row["J"])*math.asin(min(1.,math.dist(point,period)/2))
    rows=[]
    for k,t in early:
        r=mx[k,t,3]
        rows.append([fraction(k),str(t),f"{float(r['J']):.3f}",
                     *[f"{val(k,t,s):.5f}" for s in (0,2,3)],
                     f"{scaled_distance(r,'x'):.4f}",f"{scaled_distance(r,'y'):.4f}"])
    out.append(matrix("crrrrrrr",r"\kappa&t&J&U_t&\widehat S^2&\widehat S&Jd(x,p_*)&Jd(y,p_*)",rows))
    fr=read("fits.csv");rows=[]
    for k in (3,5,0):
        for low in (256,1024,4096):
            fits=[next(a for a in fr if int(a["curve"])==k and int(a["scope"])==3 and int(a["model"])==m
                       and int(a["Jmin_train"])==low and int(a["Jmax_train"])==65535) for m in (2,1)]
            A,B=fits
            rows.append([fraction(k) if k else r"\mathrm{pooled}",str(low),A["n_train"],f"{float(A['exponent']):.4f}",
                         f"{float(B['exponent']):.4f}",f"{float(A['predicted']):.4f}",f"{float(B['predicted']):.4f}",
                         f"{float(A['holdout_log_rmse']):.5f}",f"{float(B['holdout_log_rmse']):.5f}"])
    out.append(r"[NUMERICAL] **G2.13.** For \(Y=\widehat S\), use models \(L=a(\log_2J)^b,\ P=dJ^c\), training cutoffs \(J_0\le J<65536\), and holdout log RMSEs \(R_L,R_P\) at \(65536\).")
    out.append(matrix("crrrrrrrr",r"\kappa&J_0&n_{\rm train}&b&c&L(65536)&P(65536)&R_L&R_P",rows))
    out.append(r"\[\arg\min_{M\in\{L,P\}} R_M\quad(J_0=1024,\ \kappa=1/3,\ 2/5,\ \mathrm{pooled})=("+
               ",".join("L" if float(rows[i][7])<float(rows[i][8]) else "P" for i in (1,4,7))+r").\]")
    choices=[]
    for low in (1024,4096):
        for scope in (2,3):
            group=[a for a in fr if int(a["curve"])==0 and int(a["scope"])==scope and int(a["Jmin_train"])==low
                   and int(a["Jmax_train"])==65535 and int(a["test_curve"])==3]
            group.sort(key=lambda a:float(a["holdout_log_rmse"]))
            models=(r"a t^b",r"dJ^c",r"a(\log_2 J)^b")
            choices.append([str(low),r"\widehat S^2" if scope==2 else r"\widehat S",
                            models[int(group[0]["model"])],f"{float(group[0]['holdout_log_rmse']):.5f}"])
    out.append(r"[NUMERICAL] **G2.14.**")
    out.append(matrix("rccr",r"J_0&Y&\arg\min_{M} R_{M,\mathrm{pooled}}&\min_M R_{M,\mathrm{pooled}}",choices))
    slopes=[]
    for k in (3,5):
        yy={round(math.log2(float(mx[k,t,3]["J"]))):val(k,t,3) for kk,t in use if kk==k}
        for d in (10,12,14):
            dy=math.log(yy[d+2]/yy[d])
            slopes.append([fraction(k),str(d),str(d+2),f"{dy/(2*math.log(2)):.5f}",
                           f"{dy/math.log((d+2)/d):.5f}"])
    out.append(r"[NUMERICAL] **G2.14a.** \(Y_d=\widehat S_t(2^d),\ D=\log(Y_{d+2}/Y_d).\)")
    out.append(matrix("crrrr",r"\kappa&d&d+2&D/(2\log 2)&D/\log(1+2/d)",slopes))
    pooled=[a for a in fr if a["curve"]=="0" and a["scope"]=="3" and a["Jmin_train"]=="1024"
            and a["Jmax_train"]=="65535" and a["test_curve"]=="3"]
    out.append(r"[NUMERICAL] **G2.14b.** For \(Y=\widehat S^2,\widehat S\) on the pooled training set \(1024\le J<65536\), \(Y\simeq aX^b\) in the log least-squares norm of G2.7.")
    out.append(matrix("crrrr",r"X&a&b&R_{\rm train}&R_{\rm holdout}",[
        [(r"t",r"J",r"\log_2 J")[int(a["model"])],f"{float(a['a']):.7f}",f"{float(a['exponent']):.6f}",
         f"{float(a['train_log_rmse']):.6f}",f"{float(a['holdout_log_rmse']):.6f}"] for a in pooled]))
    cv=read('certificate.csv');rs=[]
    for a in cv:
        J=float(a['J']);prod=int(a['product'])
        if (prod and (int(a["t"]) in (13,18,21))) or (not prod and J in (1024,4096)):
            rs.append([fraction(int(a['curve'])),str(int(a['t'])),f"{J:.3f}",r"S_t" if prod else r"S_t^2",a['nodes'],
                       f"{int(a['floor_1e6_lower'])/1e6:.6f}",f"{int(a['ceil_1e6_upper'])/1e6:.6f}"])
    out.append(r"[PROVED] **G2.15.** With \(L\le X(J)\le H\), G1.10 gives")
    out.append(matrix("crrcrrr",r"\kappa&t&J\ (\mathrm{rounded})&X&\#G&L&H",rs))
    ec=read("axis_certificate.csv");separated=[]
    for a in ec:
        if a["axis"]!="0":continue
        k,t=int(a["curve"]),int(a["t"])
        z=next(r for r in cv if (int(r["curve"]),int(r["t"]),int(r["product"]))==(k,t,0))
        upper=int(z["ceil_1e6_upper"]);lower=int(a["floor_1e6_lower"])
        if lower>upper:
            separated.append([fraction(k),str(t),str(upper),str(lower),
                              str((1000*lower)//upper)])
    out.append(r"[PROVED] **G2.15a.** In the indicated rows, \(S_t^2(J)<F_t(p_*,p_*)\le S_t(J)\). More precisely, \(10^6 S_t^2\le H<L\le10^6 F_t(p_*,p_*)\) and \(10^3 S_t/S_t^2\ge Q\), by G1.10 and G1.13.")
    out.append(matrix("crrrr",r"\kappa&t&H&L&Q",separated))
    out.append(r"[PROVED] **G2.15b.** For each row of G2.15a, every global maximizing pair \((x,y)\) satisfies"+
               "\n"+r"\[n\min\{d(x,D_0),d(y,D_0)\}\ge\sqrt{2(1-\sqrt{H/L})},\qquad D_0=\mathrm{Cliff}\,\hat z.\]"+
               "\n"+r"At a maximizing pair apply the second-derivative inequality of G1.8 along the shortest geodesic from either endpoint to \(D_0\), keeping its partner fixed. The square root of the energy ratio at the new endpoint is at most \(\sqrt{S_t^2/S_t}\le\sqrt{H/L}\), with both energies normalized by \(NJ\).")
    out.append(r"[PROVED] **G2.15c.** At \(t=13,\ J=2^{26/5}<2000\), G2.15a gives "+
               r"\[\frac{S_{13}(J)}{13}\ge\frac{F_{13}(p_*,p_*)}{13}\ge\frac{9634370}{13000000}>0.74>0.51.\]")
    vr=read("validation.csv");pr=read("precision.csv");sr=read("orbit_checks.csv")
    rows=[]
    for label,data,ms in ((r"\mathrm{G2.8}",vr,(0,1,2,3,4,6,7)),(r"\mathrm{block}",pr,(0,1,2)),(r"\mathrm{orbit}",sr,(0,1,2))):
        for m in ms:
            a=[r for r in data if int(r["method"])==m]
            e=max(float(r["abs_error"]) for r in a)
            rows.append([label,str(m),str(sum(int(r.get("count",1)) for r in a)),f"{e:.4e}".replace("e-","\\,10^{-").replace("e+","\\,10^{")+"}"])
    a=read("polish_checks.csv");e=max(float(r["abs_error"]) for r in a)
    rows.append([r"\mathrm{G2.10a}",r"5,6",str(sum(int(r["count"]) for r in a)),
                 f"{e:.4e}".replace("e-","\\,10^{-").replace("e+","\\,10^{")+"}"])
    out.append(r"[NUMERICAL] **G2.16.** With the indices of G2.8–G2.10a, \(n\) sums the comparison counts in the source rows, with weight one for rows reporting a single value or a single worst discrepancy.")
    out.append(matrix("crrr",r"\mathrm{comparison}&\mathrm{method}&n&\max|\Delta|",rows))
    screen=read("screen.csv");rows=[]
    for r in screen:
        m=int(r['method'])
        if float(r['J'])!=65536 or int(r['rank'])!=1:continue
        se=r"\text{--}"
        if r['se']:
            err=float(r['se'])
            if 0<err<1.e-3:
                exponent=math.floor(math.log10(err));se=f"{err/10**exponent:.3f}"+r"\,10^{"+str(exponent)+"}"
            else:se=f"{err:.5f}"
        rows.append([fraction(int(r['curve'])),str(m),r['degrees'],f"{float(r['estimate']):.5f}",
                     se,f"{float(r['full_at_pair']):.5f}"])
    out.append(r"[NUMERICAL] **G2.16a.** \(J=65536,\ (x_m,y_m)\in\arg\max \widehat F_m.\)")
    out.append(matrix("crrrrr",r"\kappa&m&\#I'&\widehat F_m(x_m,y_m)&\widehat{\rm se}&F_t(x_m,y_m)",rows))
    loc=read("local.csv");rows=[]
    for k,t in high:
        if float(mx[k,t,3]['J'])<=16400:continue
        run=[a for a in loc if (int(a["curve"]),int(a["t"]))==(k,t)]
        peak=max((a for a in run if a["method"]=="3"),key=lambda a:float(a["F"]))
        ref=next(a for a in run if a["method"] in ("4","6") and a["seed"]==peak["seed"])
        rows.append([fraction(k),str(t),peak["degrees"],f"{float(peak['F']):.5f}",
                     f"{float(ref['F']):.5f}",f"{val(k,t,0):.5f}"])
    out.append(r"[NUMERICAL] **G2.16b.** \((x,y)\in\arg\max_{\mathrm{method}\ 3}\widehat F_{\rm opt}(x,y).\)")
    out.append(matrix("crrrrr",r"\kappa&t&\#I'&\widehat F_{\rm opt}(x,y)&F_t(x,y)&U_t",rows))
    out.append(r"[OPEN] **G2.17.** \(X=S^2,S^2\times S^2,\quad \kappa=1/3,2/5.\)"+ "\n" +
               r"\[\exists B,C<\infty\quad \forall t\ (2^{\kappa t}\ge2):\quad S_X(t,2^{\kappa t})\le C(1+t)^B.\]")
    out.append(r"[OPEN] **G2.18.** For \((t,J)=(40,65536),(48,65536)\), determine "+
               r"\(\arg\max_x F_t(\hat z,x)\) and \(\arg\max_{x,y}F_t(x,y)\), "+
               r"and enclose both continuum suprema to relative width \(10^{-2}\).")
    (OUT/"math/extrema.md").write_text("\n\n".join(out)+"\n")


if __name__=="__main__":main()
