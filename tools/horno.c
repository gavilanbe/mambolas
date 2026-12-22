// Horno: marcha de rayos sobre primitivas con unión suave -> cobertura, luz, material y profundidad por píxel.
// stdin: trabajos en texto. stdout: float32 [alto][ancho][5] por trabajo (cob, luz, prof, mat, brillo)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){V r={x,y,z};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));}
static inline V norm(V a){float l=len(a);return l>1e-9?mul(a,1/l):a;}
typedef struct{int type,mat,grp;float w,k,na,nf;float p[16];V c;float br;}P;
typedef struct{int w,h,ss;float sc,cx,cy,el,yaw;P*p;int n;float*out;}J;
static float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffff)/65535.f;}
static float noise(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float fx=p.x-x,fy=p.y-y,fz=p.z-z;
 fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);fz=fz*fz*(3-2*fz);
#define L(a,b,t) ((a)+((b)-(a))*(t))
 return L(L(L(h3(x,y,z),h3(x+1,y,z),fx),L(h3(x,y+1,z),h3(x+1,y+1,z),fx),fy),L(L(h3(x,y,z+1),h3(x+1,y,z+1),fx),L(h3(x,y+1,z+1),h3(x+1,y+1,z+1),fx),fy),fz)*2-1;}
static inline V loc(const float*m,V q){return v(m[0]*q.x+m[3]*q.y+m[6]*q.z,m[1]*q.x+m[4]*q.y+m[7]*q.z,m[2]*q.x+m[5]*q.y+m[8]*q.z);}
static float sd(const P*p,V q){float d=1e9;const float*a=p->p;
 switch(p->type){
 case 0:{V l=loc(a+6,sub(q,v(a[0],a[1],a[2])));V k=v(l.x/a[3],l.y/a[4],l.z/a[5]);float k0=len(k);V m=v(k.x/a[3],k.y/a[4],k.z/a[5]);float k1=len(m);d=k1<1e-6?-fminf(a[3],fminf(a[4],a[5])):k0*(k0-1)/k1;break;}
 case 1:{V A=v(a[0],a[1],a[2]),B=v(a[3],a[4],a[5]);V ba=sub(B,A),pa=sub(q,A);float l2=dot(ba,ba);float t=l2>1e-9?dot(pa,ba)/l2:0;t=t<0?0:t>1?1:t;d=len(sub(pa,mul(ba,t)))-(a[6]+(a[7]-a[6])*t);break;}
 case 2:{V l=loc(a+6,sub(q,v(a[0],a[1],a[2])));float r=a[15];V e=v(fabsf(l.x)-a[3]+r,fabsf(l.y)-a[4]+r,fabsf(l.z)-a[5]+r);V m=v(fmaxf(e.x,0),fmaxf(e.y,0),fmaxf(e.z,0));d=len(m)+fminf(fmaxf(e.x,fmaxf(e.y,e.z)),0)-r;break;}
 case 3:{V A=v(a[0],a[1],a[2]),B=v(a[3],a[4],a[5]);float ra=a[6],rb=a[7];V ba=sub(B,A),pa=sub(q,A);float rba=rb-ra,baba=dot(ba,ba),papa=dot(pa,pa),paba=dot(pa,ba)/baba;float x=sqrtf(fmaxf(0,papa-paba*paba*baba));float cax=fmaxf(0,x-((paba<.5f)?ra:rb)),cay=fabsf(paba-.5f)-.5f;float k=rba*rba+baba;float f=(rba*(x-ra)+paba*baba)/k;f=f<0?0:f>1?1:f;float cbx=x-ra-f*rba,cby=paba-f;float s=(cbx<0&&cay<0)?-1:1;d=s*sqrtf(fminf(cax*cax+cay*cay*baba,cbx*cbx+cby*cby*baba));break;}
 case 4:{V l=loc(a+6,sub(q,v(a[0],a[1],a[2])));float qx=sqrtf(l.x*l.x+l.y*l.y)-a[3];float zz=fabsf(l.z)>a[5]?fabsf(l.z)-a[5]:0;d=sqrtf(qx*qx+zz*zz)-a[4];break;}
 }
 if(p->na!=0&&d<p->na*4)d+=p->na*noise(mul(q,p->nf));
 return d;}
static float map(const P*p,const int*ix,int n,V q,int*mi){float best=1e9;int i=0;int bm=-1;
 while(i<n){int g=p[ix[i]].grp;float gd=1e9,raw=1e9;int gm=-1;
  for(;i<n&&p[ix[i]].grp==g;i++){const P*e=&p[ix[i]];
   float lb=len(sub(q,e->c))-e->br;if(lb>best+2&&lb>gd+e->k)continue;
   float d=sd(e,q);if(d<raw){raw=d;gm=ix[i];}
   float k=e->k;if(k>0&&gd<1e8){float h=fmaxf(k-fabsf(gd-d),0)/k;gd=fminf(gd,d)-h*h*k*.25f;}else gd=fminf(gd,d);}
  if(gd<best){best=gd;bm=gm;}}
 if(mi)*mi=bm;return best;}
static void render(J*j){float ce=cosf(j->el),se=sinf(j->el),cy=cosf(j->yaw),sy=sinf(j->yaw);
 #define ROT(a) v(cy*(a).x+sy*(a).z,(a).y,-sy*(a).x+cy*(a).z)
 #define IROT(a) v(cy*(a).x-sy*(a).z,(a).y,sy*(a).x+cy*(a).z)
 V R=IROT(v(1,0,0)),U=IROT(v(0,ce,-se)),D=IROT(v(0,-se,-ce)),Lc=norm(v(-.55f,.78f,.55f)),Lt=IROT(Lc);V H=norm(sub(Lt,D));
 int*all=malloc(sizeof(int)*j->n),*act=malloc(sizeof(int)*j->n);for(int i=0;i<j->n;i++)all[i]=i;
 int S=j->ss;float mw[256];int touched[64];memset(mw,0,sizeof mw);
 for(int y=0;y<j->h;y++)for(int x=0;x<j->w;x++){
  float px=(x+.5f-j->cx)/j->sc,py=-(y+.5f-j->cy)/j->sc;int na=0;float m=1.0f/j->sc;
  for(int i=0;i<j->n;i++){V c=j->p[i].c;float dx=dot(c,R)-px,dy=dot(c,U)-py,r=j->p[i].br+m+j->p[i].k*.5f;if(dx*dx+dy*dy<r*r)act[na++]=i;}
  float cov=0,li=0,dp=0,sp=0,wt=0;int nt=0;float*o=j->out+(y*j->w+x)*5;o[0]=o[1]=o[2]=o[4]=0;o[3]=-1;if(!na)continue;
  static __thread float lum[256],dep[256],spc[256];
  for(int s=0;s<S*S;s++){float ox=px+((s%S+.5f)/S-.5f)/j->sc,oy=py-((s/S+.5f)/S-.5f)/j->sc;
   V o0=add(add(mul(R,ox),mul(U,oy)),mul(D,-200));float t=0;int mi=-1,hit=0;
   {float t0=1e9;for(int i=0;i<na;i++){float q=dot(sub(j->p[act[i]].c,o0),D)-j->p[act[i]].br-1;if(q<t0)t0=q;}t=t0>0?t0:0;}
   for(int k=0;k<110&&t<420;k++){float d=map(j->p,act,na,add(o0,mul(D,t)),&mi);if(d<.02f){hit=1;break;}t+=fmaxf(d*.82f,.012f);}
   if(!hit)continue;V q=add(o0,mul(D,t));float e=.12f;
   float a=map(j->p,act,na,add(q,v(e,-e,-e)),0),b=map(j->p,act,na,add(q,v(-e,-e,e)),0),c=map(j->p,act,na,add(q,v(-e,e,-e)),0),d=map(j->p,act,na,add(q,v(e,e,e)),0);
   V n=norm(v(a-b-c+d,-a-b+c+d,-a+b-c+d));
   float ao=0,sc=1;for(int k=1;k<=4;k++){float hh=.55f*k;ao+=(hh-map(j->p,all,j->n,add(q,mul(n,hh)),0))*sc;sc*=.65f;}
   ao=1-.42f*ao;ao=ao<0?0:ao>1?1:ao;
   float sh=1;{float tt=.8f;for(int k=0;k<22&&tt<26;k++){float d=map(j->p,all,j->n,add(add(q,mul(n,.25f)),mul(Lt,tt)),0);if(d<.03f){sh=0;break;}sh=fminf(sh,5*d/tt);tt+=fmaxf(d,.35f);}}
   float nl=dot(n,Lt);float df=nl>0?nl:0;float wr=(nl+1)*.5f;float L=.10f+.30f*wr*ao+.62f*df*(.25f+.75f*sh)*(.6f+.4f*ao);
   float hs=dot(n,H);hs=hs>0?powf(hs,26)*sh:0;
   int M=j->p[mi].mat&255;float w=j->p[mi].w;int f=0;for(int k=0;k<nt;k++)if(touched[k]==M)f=1;
   if(!f&&nt<64){touched[nt++]=M;mw[M]=0;lum[M]=dep[M]=spc[M]=0;}
   mw[M]+=w;lum[M]+=w*L;dep[M]+=w*t;spc[M]+=w*hs;cov+=1;}
  if(cov==0)continue;int bm=touched[0];for(int k=1;k<nt;k++)if(mw[touched[k]]>mw[bm])bm=touched[k];
  o[0]=cov/(S*S);o[1]=lum[bm]/mw[bm];o[2]=dep[bm]/mw[bm];o[3]=bm;o[4]=spc[bm]/mw[bm];(void)li;(void)dp;(void)sp;(void)wt;}
 free(all);free(act);}
static J*js;static int nj;static int nx=0;static pthread_mutex_t mx=PTHREAD_MUTEX_INITIALIZER;
static void*wk(void*a){for(;;){pthread_mutex_lock(&mx);int i=nx++;pthread_mutex_unlock(&mx);if(i>=nj)return 0;render(&js[i]);}}
int main(int ac,char**av){char t[8];int cap=0;static const int np[]={15,8,16,8,15};
 while(scanf("%7s",t)==1){if(t[0]=='J'){if(nj==cap){cap=cap?cap*2:64;js=realloc(js,cap*sizeof(J));}J*j=&js[nj++];memset(j,0,sizeof*j);
   if(scanf("%d%d%d%f%f%f%f%f%d",&j->w,&j->h,&j->ss,&j->sc,&j->cx,&j->cy,&j->el,&j->yaw,&j->n)!=9)return 1;j->p=calloc(j->n+1,sizeof(P));j->out=calloc(j->w*j->h*5,4);
   for(int i=0;i<j->n;i++){P*p=&j->p[i];if(scanf("%d%d%d%f%f%f%f",&p->type,&p->mat,&p->grp,&p->w,&p->k,&p->na,&p->nf)!=7)return 2;for(int k=0;k<np[p->type];k++)if(scanf("%f",&p->p[k])!=1)return 3;
    float*a=p->p;if(p->type==1||p->type==3){V A=v(a[0],a[1],a[2]),B=v(a[3],a[4],a[5]);p->c=mul(add(A,B),.5f);float r=fmaxf(a[6],a[7]);p->br=len(sub(A,B))*.5f+r*(p->type==3?1.42f:1);}
    else{p->c=v(a[0],a[1],a[2]);p->br=p->type==0?fmaxf(a[3],fmaxf(a[4],a[5])):p->type==2?sqrtf(a[3]*a[3]+a[4]*a[4]+a[5]*a[5]):a[3]+a[4]+a[5];}
    p->br+=fabsf(p->na);}}}
 pthread_t th[32];int N=ac>1?atoi(av[1]):10;for(int i=0;i<N;i++)pthread_create(&th[i],0,wk,0);for(int i=0;i<N;i++)pthread_join(th[i],0);
 for(int i=0;i<nj;i++)fwrite(js[i].out,4,js[i].w*js[i].h*5,stdout);return 0;}
