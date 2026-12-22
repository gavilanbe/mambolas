import numpy as np, subprocess, os, colorsys, math
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__)); HORNO=os.path.join(AQUI,'..','build','horno')
def V(*a): return np.array(a,float)
def rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
I3=np.eye(3)
def nor(a): return a/(np.linalg.norm(a)+1e-9)
def mirar(d,up=(0,1,0)):
    "matriz con el eje y local a lo largo de d"
    y=nor(np.array(d,float)); u=np.array(up,float)
    if abs(y@u)>.97: u=V(0,0,1)
    x=nor(np.cross(y,u)); z=np.cross(x,y); return np.stack([x,y,z],1)
def hexa(h): h=h.lstrip('#~*'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def q5(c): return np.clip(np.round(np.array(c)/255*31),0,31)*255/31
def rampa(base,n=6,osc=.30,cla=1.0,frio=.07):
    "rampa con giro de tono: sombras hacia el violeta, luces hacia el amarillo"
    r,g,b=hexa(base)/255; h,s,v=colorsys.rgb_to_hsv(r,g,b); out=[]
    for i in range(n):
        t=i/(n-1); k=(t-.6)
        if k<0:
            u=-k/.6; vv=v*(1-(1-osc)*u**.9); ss=min(1,s+(.22 if s>.08 else .12)*u); dh=((.72-h+.5)%1-.5); hh=h+np.clip(dh,-frio,frio)*u
        else:
            u=k/.4; vv=v+(min(1,v*1.42+.07)-v)*u*cla; ss=s*(1-.38*u); dh=((.14-h+.5)%1-.5); hh=h+np.clip(dh,-.045,.045)*u
        out.append(np.array(colorsys.hsv_to_rgb(hh%1,ss,vv))*255)
    return q5(np.array(out))
class Pal:
    def __init__(s): s.n=[];s.r=[]
    def id(s,c):
        k=c if isinstance(c,str) else tuple(c)
        if k in s.n: return s.n.index(k)
        s.n.append(k)
        if isinstance(c,str):
            neon=c.startswith('*'); r=rampa(c.lstrip('*~'),osc=.75 if neon else .30,cla=.35 if c[0]=='~' else 1)
        else: r=np.array([hexa(x) for x in c])
        s.r.append(r); return len(s.n)-1
class Mod:
    def __init__(s): s.p=[];s.g={};s.oj=[]
    def _a(s,t,mat,g,k,w,na,nf,a):
        gi=s.g.setdefault(g if g is not None else ('_',len(s.p)),len(s.g)); s.p.append((gi,t,mat,w,k,na,nf,[float(x) for x in a]))
    def ell(s,c,r,mat,R=I3,g=None,k=0,w=1,na=0,nf=1): s._a(0,mat,g,k,w,na,nf,[*c,*(r if np.ndim(r) else (r,r,r)),*np.array(R).ravel()])
    def cap(s,a,b,r1,r2,mat,g=None,k=0,w=1,na=0,nf=1): s._a(1,mat,g,k,w,na,nf,[*a,*b,r1,r2])
    def box(s,c,h,mat,R=I3,rd=.2,g=None,k=0,w=1,na=0,nf=1): s._a(2,mat,g,k,w,na,nf,[*c,*h,*np.array(R).ravel(),rd])
    def con(s,a,b,r1,r2,mat,g=None,k=0,w=1,na=0,nf=1): s._a(3,mat,g,k,w,na,nf,[*a,*b,max(r1,.01),max(r2,.01)])
    def tor(s,c,r1,r2,mat,R=I3,ex=0,g=None,k=0,w=1,na=0,nf=1): s._a(4,mat,g,k,w,na,nf,[*c,r1,r2,ex,*np.array(R).ravel()])
    def cad(s,pts,rs,mat,g=None,k=0,w=1,**q):
        g=g or ('c',len(s.p))
        for i in range(len(pts)-1): s.cap(pts[i],pts[i+1],rs[i],rs[i+1],mat,g=g,k=k,w=w,**q)
class Lote:
    def __init__(s): s.j=[]
    def pon(s,mod,w,h,cx,cy,sc=1,el=.42,yaw=0,ss=5,**px): s.j.append((mod,w,h,cx,cy,sc,el,yaw,ss,px)); return len(s.j)-1
    def cuece(s):
        t=[];pals=[]
        for mod,w,h,cx,cy,sc,el,yaw,ss,px in s.j:
            pal=Pal();pals.append(pal);ps=sorted(mod.p,key=lambda p:p[0])
            t.append(f"J {w} {h} {ss} {sc} {cx} {cy} {el} {yaw} {len(ps)}")
            for g,ty,mat,wt,k,na,nf,a in ps: t.append(f"{ty} {pal.id(mat)} {g} {wt} {k} {na} {nf} "+' '.join('%.4g'%x for x in a))
        r=subprocess.run([HORNO,'18'],input='\n'.join(t).encode(),stdout=subprocess.PIPE,check=True).stdout
        a=np.frombuffer(r,np.float32);o=0;out=[]
        for (mod,w,h,cx,cy,sc,el,yaw,ss,px),pal in zip(s.j,pals):
            d=a[o:o+w*h*5].reshape(h,w,5);o+=w*h*5;out.append(pixela(d,pal,mod,cx,cy,sc,el,yaw,**px))
        s.j=[];return out
def vec(a,dy,dx,rell):
    b=np.full_like(a,rell);h,w=a.shape
    b[max(0,-dy):h-max(0,dy),max(0,-dx):w-max(0,dx)]=a[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)];return b
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def pixela(d,pal,mod,cx,cy,sc,el,yaw,linea=2.2,tram=0,borde=True,gan=1.0,sub=0,ojos=None,lum=None):
    cov,L,dep,mat,sp=[d[...,i] for i in range(5)];h,w=cov.shape
    op=(cov>=.42)&(mat>=0);dep=np.where(op,dep,1e6)
    n=6;x=np.clip(L*gan+sub,0,.999);yy,xx=np.mgrid[0:h,0:w]
    if tram: x=np.clip(x+BAY[yy%4,xx%4]*tram/n,0,.999)
    i=np.floor(x*n*1.06).astype(int);i=np.clip(i,0,n-1);i=np.where(sp>.45,n-1,i)
    fr=np.zeros_like(op)
    for dy,dx in((1,0),(-1,0),(0,1),(0,-1)): fr|=(vec(dep,dy,dx,1e6)<dep-linea)&vec(op,dy,dx,False)
    i=np.where(fr&op,np.maximum(i-2,0),i)
    if borde:
        ab=~vec(op,1,0,False)|~vec(op,0,1,False);ar=~vec(op,-1,0,False)|~vec(op,0,-1,False)
        i=np.where(op&ab,0,np.where(op&ar,np.maximum(np.minimum(i,3)-1,0),i))
    out=np.zeros((h,w,4),np.uint8);T=np.stack([r if len(r)==6 else r[np.round(np.linspace(0,len(r)-1,6)).astype(int)] for r in pal.r])
    m=np.where(op,mat,0).astype(int);out[...,:3]=T[m,i];out[...,3]=op*255
    cyw,syw=math.cos(yaw),math.sin(yaw);ce,se=math.cos(el),math.sin(el)
    for pos,nrm,pat in mod.oj:
        def cam(q): x=cyw*q[0]+syw*q[2];z=-syw*q[0]+cyw*q[2];return x,q[1],z
        nx,ny,nz=cam(nrm);fz=ny*se+nz*ce
        if fz<.16: continue
        X,Y,Z=cam(pos);u=cx+X*sc;vv=cy-(Y*ce-Z*se)*sc;dd=200-(Y*se+Z*ce)
        px=int(math.floor(u));py=int(math.floor(vv))
        filas=pat(fz,nx) if callable(pat) else pat
        for r,fila in enumerate(filas):
            for c,col in enumerate(fila):
                if col is None: continue
                X_=px+c-len(fila)//2;Y_=py+r-len(filas)//2
                if 0<=X_<w and 0<=Y_<h and op[Y_,X_] and dep[Y_,X_]>dd-1.6/sc-.8: out[Y_,X_,:3]=q5(hexa(col))
    return out
def hoja(ims,cols,z=1,fondo=(88,120,80)):
    h=max(i.shape[0] for i in ims);w=max(i.shape[1] for i in ims);fi=(len(ims)+cols-1)//cols
    S=Image.new('RGB',(w*cols,h*fi),fondo)
    for k,i in enumerate(ims): I=Image.fromarray(i);S.paste(I,((k%cols)*w,(k//cols)*h),I)
    return S.resize((S.width*z,S.height*z),0)
