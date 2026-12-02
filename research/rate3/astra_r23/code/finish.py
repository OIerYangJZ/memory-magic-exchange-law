import csv
import math
from contextlib import ExitStack

import numpy as np
from certificate import lower_integer
from orbits import exact_axes,word_axes
from blocks import controls,near_pair
from slice import fold,nearest,POLE,Slice,local_slice
from study import CASES,DATA,TAG,WORK,table


def get(prefix,k,t):
    with np.load(WORK/f"{prefix}_{k}_{t}.npz") as data:
        return {key:data[key] for key in data.files}


def peaked(values,pts):
    i=int(np.argmax(values))
    return float(values[i]),pts[i]


def fits(maxima):
    records=[]
    for k in (3,5,0):
        for scope in (0,2,3):
            sel=[r for r in maxima if r[3]==scope and (k==0 or r[0]==k)]
            t=np.array([r[1] for r in sel]);J=np.array([r[2] for r in sel])
            v=np.array([r[4] for r in sel]);w=np.log(v)
            for low,high in ((16,65535),(256,65535),(1024,65535),(4096,65535),(16,4096),(1024,16384)):
                tr=(J>=low)&(J<=high);hold=J==65536
                for model,x in enumerate((t,J,np.log2(J))):
                    l=np.log(x);b,a=np.polyfit(l[tr],w[tr],1)
                    predicted=np.exp(a+b*l)
                    rmse=lambda mask:np.sqrt(np.mean((np.log(predicted[mask])-w[mask])**2))
                    for i in np.flatnonzero(hold):
                        records.append((k,scope,model,low,high,int(tr.sum()),int(hold.sum()),np.exp(a),b,
                                        sel[i][0],t[i],J[i],v[i],predicted[i],np.log(predicted[i]/v[i]),
                                        rmse(tr),rmse(hold)))
    table("fits.csv","curve scope model Jmin_train Jmax_train n_train n_holdout a exponent test_curve t J observed predicted log_pred_over_obs train_log_rmse holdout_log_rmse",records)


def main():
    missing=[]
    for k,t,J in CASES:
        names=["s","p","local","newton","transfer","rays","period","pslice","of","critical"]
        if J>1024:names.append("pol")
        if J>2400:names.extend(("fine","ring","wide"))
        if J>16400:names.extend(("cv","finalists"))
        missing.extend(str(WORK/f"{name}_{k}_{t}.npz") for name in names if not (WORK/f"{name}_{k}_{t}.npz").exists())
    if missing:raise FileNotFoundError("\n".join(missing))
    maxima=[];certificate=[]
    catalogue=word_axes(6);periods=np.array([r[1] for r in catalogue])
    def distance_periodic(p,J):
        chord=np.linalg.norm(periods-fold(p),axis=1);i=chord.argmin()
        return (i,catalogue[i][0],2*J*np.arcsin(chord[i]/2))
    schemas={
        'periodic':'curve t J family source target K x1 x2 x3 y1 y2 y3 degrees F se',
        'slice':'curve t J family index K phi x1 x2 x3 F',
        'pairs':'curve t J family index K x1 x2 x3 y1 y2 y3 degrees F_design se_design F_control se_control',
        'mesh':'curve t J design b f nodes degrees rho factor grid_max_full_or_est full_at_grid_winner full_max_checked x1 x2 x3',
        'local':'curve t J method seed sx1 sx2 sx3 sy1 sy2 sy3 x1 x2 x3 y1 y2 y3 steps degrees F',
        'screen':'curve t J method rank row family degrees estimate se x1 x2 x3 y1 y2 y3 full_at_pair'}
    with ExitStack() as stack:
        writers={}
        for name,fields in schemas.items():
            w=csv.writer(stack.enter_context((DATA/(name+".csv")).open("w",newline="")),lineterminator="\n")
            w.writerow(["tag",*fields.split()]);writers[name]=w
        for k,t,J in CASES:
            n=int(J)//2*2;nj=n//2
            s=get("s",k,t);p=get("p",k,t);l=get("local",k,t)
            o=get("newton",k,t);tr=get("transfer",k,t)
            def emit(name,*row):
                writers[name].writerow((TAG,k,t,J,*row))
            sl=[];mix=[]
            def addsl(q,pt):
                sl.append((float(q),fold(pt)))
            def addmix(q,xy):
                mix.append((float(q),fold(xy)))
            for fam,pt,v in zip(s['family'],s['points'],s['values']):
                typ,idx,rad,angle=fam
                emit('slice',int(typ),int(idx),rad,angle,*pt,v)
            v0=s['row'][-2]
            addsl(v0,POLE)
            addsl(*peaked(s['values'],s['points']))
            def gridrow(method,b,f,nodes,d,rho,factor,m,v,checked,p):
                emit('mesh',method,int(b),int(f),int(nodes),int(d),rho,factor,m,v,checked,*fold(p))
            r=s['row'];b,f=int(r[4]),int(r[5]);rho=r[6]
            v,pt=peaked(s['meshvalues'],s['meshpoints']);addsl(v,pt)
            gridrow(0,b,f,(b+1)*(f+1),nj,rho,'' if np.isnan(r[8]) else r[8],v,v,v,pt)
            for seedrow in s['local']:
                typ=int(seedrow[0]);start=seedrow[1:4];end=seedrow[4:7];steps=int(seedrow[7]);v=seedrow[8]
                emit('local',0,typ,*POLE,*start,*POLE,*end,steps,nj,v);addsl(v,end)
            a=get("rays",k,t)
            for label,pt,value in zip(a['family'],a['points'],a['values']):
                emit('slice',3,int(label[0]),label[1],label[2],*pt,value)
            addsl(*peaked(a['values'],a['points']))
            for row in a['local']:
                emit('local',0,3,*POLE,*row[1:4],*POLE,*row[4:7],int(row[7]),nj,row[8]);addsl(row[8],row[4:7])
            if J>2400:
                fdata=get("fine",k,t);b,f=int(fdata['b']),int(fdata['f'])
                rho=.5*math.hypot(math.asin(1/math.sqrt(3))/b,math.pi/(4*f))
                q=fdata['screen'];full=fdata['full'];pt=fdata['points'];idx=q.argmax()
                factor=(1-(n*rho)**2/2)**-2 if n*rho<math.sqrt(2) else ''
                gridrow(1,b,f,(b+1)*(f+1),2*int(fdata['strata']),rho,factor,q[idx],full[idx],max(full),pt[idx])
                for i in range(len(q)):
                    emit('screen',2,i+1,i,-1,2*int(fdata['strata']),q[i],'',*POLE,*pt[i],full[i])
                addsl(*peaked(full,pt))
            if J>2400:
                ring=get("ring",k,t);f=int(ring['f']);rho=math.pi/(8*f)
                for i,(pt,v,ind) in enumerate(zip(ring['points'],ring['values'],ring['independent'])):
                    gridrow(4+i,1,f,f+1,nj,rho,(1-(n*rho)**2/2)**-2,v,ind,ind,pt)
                    addsl(ind,pt)
            if J>2400:
                wide=get("wide",k,t);b,f=int(wide['b']),int(wide['f'])
                rho=.5*math.hypot(math.asin(1/math.sqrt(3))/b,math.pi/(4*f))
                factor=(1-(n*rho)**2/2)**-2 if n*rho<math.sqrt(2) else ''
                q=wide['values'];d=wide['check'];pt=wide['points'];i=q.argmax()
                gridrow(8,b,f,(b+1)*(f+1),nj,rho,factor,q[i],d[i],max(d),pt[i])
                if max(d)>max(v for v,_ in sl)+1.e-6:
                    for row in local_slice(Slice(t,J),[(4,pt[d.argmax()])]):
                        emit('local',0,4,*POLE,*row[1:4],*POLE,*row[4:7],int(row[7]),nj,row[8]);addsl(row[8],row[4:7])
                addsl(*peaked(d,pt))
            for prod in (0,1):
                cf=WORK/f"cert_{k}_{t}_{prod}.npy"
                if not cf.exists():continue
                cr=np.load(cf);b,f=map(int,cr[4:6]);i,h=map(int,cr[8:10])
                certificate.append((k,t,J,prod,b,f,int(cr[6]),cr[7],i,h,*cr[10:13],lower_integer(k,t,J,cr[10]),int(cr[-1])))
                if prod:
                    def node(l):
                        i=(math.isqrt(8*l+1)-1)//2
                        return fold([b,i,l-i*(i+1)//2])
                    x,y=node(i),node(h);addmix(cr[10],[x,y])
                else:
                    lam=math.asin(1/math.sqrt(3))*i/b;phi=math.pi*h/(4*f)
                    x=POLE;y=fold([math.cos(lam)*math.cos(phi),math.cos(lam)*math.sin(phi),math.sin(lam)])
                    addsl(cr[10],y)
                c=(1-(n*cr[7])**2/2)**(-4 if prod else -2)
                gridrow(2+prod,b,f,cr[6],nj,cr[7],c,cr[10],cr[10],cr[10],y)
            Np=int(p['nj']);cv=get('cv',k,t) if Np<nj else None
            for i,(fam,xy,v,se) in enumerate(zip(p['family'],p['points'],p['values'],p['se'])):
                emit('pairs',int(fam[0]),int(fam[1]),fam[2],*xy.ravel(),Np,v,se,
                     '' if cv is None else cv['values'][i],'' if cv is None else cv['se'][i])
            if Np==nj: addmix(*peaked(p['values'],p['points']))
            def key(xy): return tuple(np.round(fold(xy).ravel(),12))
            actual={}
            def index_value(xy,val):
                actual[key(xy)]=float(val);actual[key(xy[::-1])]=float(val)
            for pt,v in zip(s['points'],s['values']):index_value(np.array([POLE,pt]),v)
            for (h,i),xy,v in zip(tr['family'],tr['points'],tr['values']):
                emit('pairs',14+int(h),int(i),0.,*xy.ravel(),nj,v,0.,'','')
                index_value(xy,v)
            addmix(*peaked(tr['values'],tr['points']))
            src,dst=controls()
            for i,j in zip(*np.nonzero(np.isfinite(l['fixed']))):
                v=l['fixed'][i,j];xy=np.array([src[i],dst[j]])
                emit('pairs',18,i*len(dst)+j,0.,*xy.ravel(),nj,v,0.,'','')
                index_value(xy,v);addmix(v,xy)
            if cv is not None:
                finals=get("finalists",k,t)
                for idx,v in zip(finals["ids"],finals["values"]):
                    xy=p["points"][idx];index_value(xy,v);addmix(v,xy)
                for method,(vals,ses,degs) in enumerate(((p['values'],p['se'],Np),(cv['values'],cv['se'],len(cv['js'])))):
                    for order,idx in enumerate(np.argsort(-vals)[:12],1):
                        xy=p['points'][idx]
                        emit('screen',method,order,idx,int(p['family'][idx,0]),degs,vals[idx],ses[idx],
                             *xy.ravel(),actual.get(key(xy),''))
            pol=get('pol',k,t) if J>1024 else None
            for ii,row in enumerate(o['rows']):
                typ=int(row[0]);start=row[1:7];end=row[7:13].reshape(2,3);steps,degs=int(row[13]),int(row[14]);v=row[15]
                emit('local',1,typ,*start,*end.ravel(),steps,degs,v)
                if degs==nj:addmix(v,end)
                elif pol is not None:
                    vf=pol['newton'][ii];addmix(vf,end)
                    emit('local',5,typ,*start,*end.ravel(),steps,nj,vf)
            for i,row in enumerate(l['rows']):
                start=fold(np.array([near_pair(row[:2],J),near_pair(row[2:4],J)]))
                end=row[10:16].reshape(2,3);v=row[9]
                emit('local',2,i,*start.ravel(),*end.ravel(),int(row[8]),nj,v);addmix(v,end)
            pe=get("period",k,t);ps=get("pslice",k,t);of=get("of",k,t);cr=get("critical",k,t)
            for lab,pt,v in zip(ps['family'],ps['points'],ps['values']):
                emit('slice',4,int(lab[0]),lab[1],lab[2],*pt,v)
            addsl(*peaked(ps['values'],ps['points']))
            for label,xy,v,se in zip(pe['family'],pe['points'],pe['values'],pe['se']):
                fam,i,d,K=label;emit('periodic',int(fam),int(i),int(d),K,*xy.ravel(),int(pe['nj']),v,se)
            if int(pe['nj'])==nj:addmix(*peaked(pe['values'],pe['points']))
            fixed=exact_axes()
            for i in range(len(fixed)):
                for j in range(i,len(fixed)):
                    v=of['gram'][i,j];xy=np.array([fixed[i],fixed[j]])
                    emit('periodic',6,i,j,0.,*xy.ravel(),nj,v,0.);addmix(v,xy)
            i=int(of['idx']);v=float(of['full']);xy=pe['points'][i];addmix(v,xy)
            emit('screen',3,1,i,int(pe['family'][i,0]),int(pe['nj']),pe['values'][i],pe['se'][i],*xy.ravel(),v)
            for ii,(row,vf) in enumerate(zip(cr['rows'],cr['full'])):
                typ=int(row[0]);start=row[1:7];end=row[7:13].reshape(2,3)
                emit('local',3,typ,*start,*end.ravel(),int(row[13]),int(row[14]),row[15])
                if int(row[14])==nj:addmix(row[15],end)
                if np.isfinite(vf):
                    emit('local',4,typ,*start,*end.ravel(),int(row[13]),nj,vf);addmix(vf,end)
                elif pol is not None and int(row[14])!=nj:
                    vf=pol['critical'][ii];addmix(vf,end)
                    emit('local',6,typ,*start,*end.ravel(),int(row[13]),nj,vf)
            for v,pt in sl:addmix(v,[POLE,pt])
            for scope,candidates in ((0,[(v0,np.vstack((POLE,POLE)))]),(2,[(v,np.vstack((POLE,pt))) for v,pt in sl]),(3,mix)):
                largest=max(a for a,_ in candidates)
                nearpole=any(np.max(abs(xy-POLE))<1.e-12 and abs(val-largest)<=.00001*max(1.,largest) for val,xy in candidates)
                if nearpole and abs(v0-largest)<=.00001*max(1.,largest): val,xy=v0,np.vstack((POLE,POLE))
                else: val,xy=max(candidates,key=lambda r:r[0])
                maxima.append([k,t,J,scope,val,largest,v0,val/v0,*xy.ravel(),*nearest(xy[0],J),*nearest(xy[1],J),*distance_periodic(xy[0],J),*distance_periodic(xy[1],J)])
    table("certificate.csv","curve t J product b f nodes rho i h mesh_F max_measured_residual max_measured_norm2_defect floor_1e6_lower ceil_1e6_upper",certificate)
    table("maxima.csv","curve t J scope F largest_float pole F_over_pole x1 x2 x3 y1 y2 y3 x_axis x_height ax1 ax2 ax3 Jdx y_axis y_height ay1 ay2 ay3 Jdy x_period x_word_cost Jdx_period y_period y_word_cost Jdy_period",maxima)
    table("periodic_axes.csv","axis first_cost x1 x2 x3 prefix bits clifford",
          ((i,h,*p,prefix,bits,ci) for i,(h,p,prefix,bits,ci) in enumerate(word_axes(6))))
    fits(maxima)


if __name__=="__main__": main()
