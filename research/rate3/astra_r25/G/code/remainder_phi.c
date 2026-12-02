#include <math.h>
#include <stdint.h>
#include <stdlib.h>

typedef struct { double q,h; } Point;
typedef struct { double x[3],a[3],b[3],width,R; Point *v; int n,cap; } Box;

static void visit(Box *box, int i) {
    const double U=1.+sqrt(2.), eps=1.e-9;
    if(i==3) {
        double bb=0.,pr=0.,perp=0.;
        for(int k=0;k<3;k++){ bb+=box->b[k]*box->b[k]; pr+=box->a[k]*box->x[k]; }
        if(bb<1.-eps || bb>U*U+eps) return;
        for(int k=0;k<3;k++){ double w=box->a[k]-pr*box->x[k]; perp+=w*w; }
        Point p={sqrt(bb)*fabs(pr),sqrt(bb*perp)};
        if(p.h>box->width+eps) return;
        for(int k=0;k<box->n;k++) if(box->v[k].q<=p.q && box->v[k].h<=p.h) return;
        int j=0;
        for(int k=0;k<box->n;k++)
            if(box->v[k].q<p.q || box->v[k].h<p.h) box->v[j++]=box->v[k];
        if(j>=box->cap) abort();
        box->v[j]=p; box->n=j+1; return;
    }
    double c=box->a[0]*box->x[i]/box->x[0],w=box->width*(1.+fabs(box->x[i]/box->x[0]));
    double lo=(i?c-w:0.)-eps, hi=(i?c+w:box->R+box->width)+eps;
    for(int64_t b=(int64_t)ceil((lo-U-eps)/sqrt(8.)); b<=(int64_t)floor((hi+U+eps)/sqrt(8.));b++) {
        double v=b*sqrt(2.);
        int64_t top=(int64_t)floor(fmin(hi-v,v+U+eps));
        for(int64_t a=(int64_t)ceil(fmax(lo-v,v-U-eps));a<=top;a++){
            box->a[i]=a+v; box->b[i]=a-v; visit(box,i+1);
        }
    }
}

int frontier(double *x,double radius,double width,double *out,int cap){
    Box box={.width=width,.R=radius,.v=(Point*)out,.cap=cap};
    for(int i=0;i<3;i++)box.x[i]=x[i];
    visit(&box,0); return box.n;
}

static int gcdint(int a,int b) {
    while(b){int c=a%b;a=b;b=c;} return abs(a);
}
static int valuation(int a){ return a?__builtin_ctz((unsigned int)abs(a)):30; }

void geometry(int n,int start,int end,const int *pts,int den,double *length,double *conj,double *factor){
    const double rt=sqrt(2.);
    for(int i=start;i<end;i++) for(int l=0;l<n;l++){
        int aa[6],bb[6],content=0,twoval=60; double d2=0.,dstar2=0.;
        int idx=(i-start)*n+l;
        if(i==l){length[idx]=conj[idx]=0.;factor[idx]=1.;continue;}
        for(int k=0;k<3;k++){
            int a=pts[6*i+2*k]-pts[6*l+2*k],b=pts[6*i+2*k+1]-pts[6*l+2*k+1];
            aa[k]=a;bb[k]=b;aa[k+3]=2*b;bb[k+3]=a;
            int v=2*valuation(a),w=2*valuation(b)+1;
            if(v<twoval)twoval=v;
            if(w<twoval)twoval=w;
            d2+=(a+b*rt)*(a+b*rt);
            dstar2+=(a-b*rt)*(a-b*rt);
        }
        for(int k=0;k<6;k++)for(int j=0;j<k;j++)
            content=gcdint(content,aa[k]*bb[j]-aa[j]*bb[k]);
        length[idx]=sqrt(d2)/den; conj[idx]=sqrt(dstar2)/den;
        factor[idx]=ldexp((double)content*content,twoval);
    }
}
