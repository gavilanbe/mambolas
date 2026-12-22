# La portada: rótulo cincelado, moneda grande, los tres amigos en sus dos vidas, los dos mundos y la mano que lanza
import sys,json,random
import retratos
from retratos import PR,cara,R as RET
from gente import *
from PIL import Image,ImageDraw
OUT=os.path.join(AQUI,'..','build','img');G={};S=math.sin;C=math.cos;PI=math.pi
def guarda(n,a): Image.fromarray(a).save(f'{OUT}/{n}.png',optimize=True)
# ---------- rótulo: letras de trazo acampanado, con bisel por distancia al borde
Z=6;AN=.89
class Letra:
    def __init__(s,w,h): s.w,s.h=w,h;s.I=Image.new('L',(w*Z,h*Z),0);s.d=ImageDraw.Draw(s.I)
    def pol(s,P,v=255): s.d.polygon([((30+(x-30)*AN)*Z,y*Z) for x,y in P],fill=v)
    def trazo(s,x0,y0,x1,y1,w0,w1=None,f=.45,f2=None,curva=0):
        w1=w0 if w1 is None else w1;f2=f if f2 is None else f2;A=[];B=[]
        for i in range(25):
            t=i/24;x=x0+(x1-x0)*t+curva*S(t*PI);y=y0+(y1-y0)*t;w=(w0+(w1-w0)*t)*.5*(1+f*max(0,1-t*3.2)**2+f2*max(0,1-(1-t)*3.2)**2);A.append((x-w,y));B.append((x+w,y))
        s.pol(A+B[::-1])
    def pincel(s,P,rs):
        n=len(P)-1
        for i in range(n*40+1):
            u=min(i/40,n-1e-6);k=int(u);t=u-k;p=[np.array(P[min(max(k+j,0),n)],float) for j in(-1,0,1,2)]
            q=.5*((2*p[1])+(p[2]-p[0])*t+(2*p[0]-5*p[1]+4*p[2]-p[3])*t*t+(3*p[1]-p[0]-3*p[2]+p[3])*t**3);r=rs[k]+(rs[min(k+1,n)]-rs[k])*t
            X=30+(q[0]-30)*AN;s.d.ellipse([(X-r*AN)*Z,(q[1]-r*.8)*Z,(X+r*AN)*Z,(q[1]+r*.8)*Z],fill=255)
def dist(m):
    "distancia al borde, en píxeles finales"
    b=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));Y,X=np.nonzero(b);yy,xx=np.nonzero(m);d=np.zeros(m.shape)
    for i in range(0,len(yy),4000): d[yy[i:i+4000],xx[i:i+4000]]=np.sqrt(((yy[i:i+4000,None]-Y)**2+(xx[i:i+4000,None]-X)**2).min(1))
    return d/Z
ORO=[hexa(c) for c in('#6c2430','#a04028','#cc6c28','#e89830','#f8c048','#fce07c','#fff4c0')]
AZUL=[hexa(c) for c in('#203878','#2c5cb0','#3890d8','#58c0f0','#90e4f8','#d0f8ff','#ffffff')]
def cincela(L,pal=ORO,bis=3.0):
    m=np.array(L.I)>127;d=dist(m);h=np.minimum(d,bis);gy,gx=np.gradient(h,1/Z);H,W=m.shape;yy=np.mgrid[0:H,0:W][0]/H
    lado=d<bis-.15;l=(-gx*.5-gy*.86);v=np.where(lado,3.1+l*3.0,0)
    # cara: oro que se oscurece hacia el centro y rebota abajo, como metal pulido
    y=(yy*L.h-L.y0)/(L.y1-L.y0);car=np.where(y<.5,5.4-y*2.6,2.9+(y-.5)*4.2);v=np.where(lado,v,car);v=np.where(m,v,0)
    f=lambda a:a.reshape(L.h,Z,L.w,Z).mean((1,3))
    c=f(m.astype(float));q=f(v)/np.maximum(c,1e-6);op=c>=.5;Y,X=np.mgrid[0:L.h,0:L.w];i=np.clip(np.round(q+BAY[Y%4,X%4]*.45),0,6).astype(int)
    out=np.zeros((L.h,L.w,4),np.uint8);T=np.array(pal);
    def dil(a,q):
        r=a.copy()
        for dy,dx in q: r|=np.roll(np.roll(a,dy,0),dx,1)
        return r
    o1=dil(op,[(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]);o2=dil(o1,[(1,0),(2,0),(3,0)]);o3=dil(o2,[(1,0),(-1,0),(0,1),(0,-1)])
    out[o3]=(*hexa('#1c0c2c'),255);out[o2]=(*hexa('#7c2848'),255);out[o1]=(*hexa('#2c0c24'),255);out[op,:3]=q5(T[i][op]);out[op,3]=255;return out
def rotulo():
    w,h=60,62;L_=[];base=50;G['tl']={'w':w,'h':h,'av':[],'cx':[]}
    for i,c in enumerate('MAMBOLAS'):
        u=abs(i-3.5)/3.5;al=32+8*u**1.6;L=Letra(w,h);t=base-al;b=base;L.y0,L.y1=t,b;x=30
        if c=='M':
            g=1.12 if i==0 else 1;a=13.6*g
            L.trazo(x-a+1.5,t,x-a-1,b,4.2*g,4.6*g,.9,1.1);L.trazo(x-a+2.4,t,x+.6,b-5,8.2*g,4,.1,.0);L.trazo(x+a-2.6,t,x-.4,b-5,4.2*g,3.4,.2,0);L.trazo(x+a-2.6,t,x+a,b,7.8*g,7.8*g,.45,.7)
            if i==0: L.pincel([(x-a+1,t+1.5),(x-a-5,t-1),(x-a-8,t+4),(x-a-5,t+7)],[2.2,2,1.6,.6])
            av=int(a*2+7)
        elif c=='A':
            L.trazo(x+.5,t,x-11,b,3.4,4.2,.0,1.3);L.trazo(x-1,t-1,x+10.4,b,5.4,8.4,.5,.55);L.pol([(x-8,b-al*.36),(x+6,b-al*.36),(x+7,b-al*.25),(x-.5,b-al*.18),(x-9.5,b-al*.25)]);av=29
            if i==1: G['tl']['tilde']=int(t)
        elif c=='B':
            L.pincel([(x-6,t+2.4),(x+4,t+2.6),(x+7,t+al*.24),(x+2,t+al*.46),(x-6,t+al*.47)],[2.2,2.6,3.9,2.2,1.6]);L.pincel([(x-6,t+al*.47),(x+4,t+al*.5),(x+9,b-al*.26),(x+4,b-2.6),(x-6,b-2.2)],[1.6,2.6,4.4,2.6,2.2]);L.trazo(x-7.4,t,x-7.4,b,7.4,7.4,.4,.4);av=26
        elif c=='L':
            L.trazo(x-6.5,t,x-6.5,b,7.6,7.6,.5,.4);L.pol([(x-7,b),(x+9.5,b),(x+11.5,b-10),(x+9,b-9),(x+5,b-4.6),(x-7,b-5)]);av=24
        elif c=='S':
            L.pincel([(x+8.5,t+9),(x+6,t+3),(x-2,t+1.8),(x-7.5,t+al*.2),(x-3,t+al*.42),(x+4,t+al*.56),(x+7.5,t+al*.76),(x+1,b-2),(x-7,b-3.5),(x-9.6,b-10)],[1.2,2.4,2.7,3.8,4.6,4.8,4.0,2.8,2.4,.9]);L.pol([(x+10,t-.5),(x+10,t+11.5),(x+7,t+5)]);L.pol([(x-11,b+.5),(x-11,b-12.5),(x-7,b-5)]);av=26
        else: av=33
        G['tl']['av'].append(round(av*AN,1) if c!='O' else 32);L_.append(cincela(L) if c!='O' else np.zeros((h,w,4),np.uint8))
    T=Letra(w,h);T.y0,T.y1=20,34;T.pol([(28,33),(30.5,24),(39,18),(35.5,27)]);L_.append(cincela(T,AZUL,1.8))
    guarda('tl_letras',np.concatenate(L_,1))
# ---------- moneda grande: canto estriado, cuentas y un trisquel (los tres)
def monedon(O='#d8a030',Lz='#f4d878'):
    m=Mod();g=1.5
    for i in range(48): a=i*2*PI/48;m.box((7.4*S(a),7.4*C(a),0),(.62,3.4,g*.62),O,R=rz(-a),rd=.1,g='d',k=.3)
    m.tor((0,0,0),11,.95,O,ex=g);m.tor((0,0,0),3.9,.8,O,ex=g)
    for i in range(60): a=i*2*PI/60;m.box((11.9*S(a),11.9*C(a),0),(.26,.3,g+.5),Lz,R=rz(-a),rd=.1)
    for z in(-1,1):
        for i in range(24): a=i*2*PI/24;m.ell((9.2*S(a),9.2*C(a),z*g*.72),(.42,.42,.5),Lz)
        for i in range(3):
            a0=i*2*PI/3+(.2 if z>0 else .9);P=[];Rr=[]
            for j in range(7): u=j/6;a=a0+z*u*1.9;r=5.2+2.7*u-1.6*max(0,u-.7);P.append(V(r*S(a),r*C(a),z*g*.72));Rr.append(1.25*(1-u)**.6+.25)
            m.cad(P,Rr,Lz,k=.4)
    return m
def monedas():
    L=Lote()
    for i in range(24): L.pon(monedon(),116,116,58,58,4.3,.0,i*PI/24,linea=2.2,ss=4)
    r=L.cuece();guarda('tp_moneda',np.concatenate([np.concatenate(r[:12],1),np.concatenate(r[12:],1)],0))
    for i in range(16): L.pon(monedon(),40,40,20,20,1.42,.0,i*PI/16,linea=3)
    guarda('tl_moneda',np.concatenate(L.cuece(),1))
# ---------- los tres, cuerpo de retrato
def objeto(m,t,q,d,g=1.):
    R=mirar(d,(0,0,1));A=lambda x,y,z:q+R@(V(x,y,z)*g)
    if t=='botellin': m.cap(A(0,-2,0),A(0,4.4,0),1.7,1.7,'#7a4a20',g='bo',k=1);m.con(A(0,4.4,0),A(0,8,0),1.6,.7,'#7a4a20',g='bo',k=1);m.con(A(0,8,0),A(0,8.8,0),.85,.85,'#e8d070');m.con(A(0,-.4,0),A(0,3,0),1.85,1.85,'#e8e0d0',w=1.3);m.con(A(0,.6,0),A(0,2,0),1.95,1.95,'#c83848',w=1.3)
    if t=='paraguas':
        m.cap(A(0,1,0),A(0,-2.5,0),.6,.6,'#5a3424');m.cad([A(0,-2.5,0),A(0,-5,0),A(1.6,-6.2,0),A(3,-5,0),A(3,-4,0)],[.7,.7,.7,.7,.7],'#8a5030',k=.3);m.con(A(0,2,0),A(0,7,0),.8,2.1,'#3c5cc0',g='pa',k=1);m.con(A(0,7,0),A(0,20,0),2.1,.5,'#3c5cc0',g='pa',k=1)
        for i in range(3): a=i*2.1+.4;m.cap(A(1.7*S(a),7,1.7*C(a)),A(.4*S(a),20,.4*C(a)),.35,.3,'#6c8ce8',w=1.3)
        m.con(A(0,7.4,0),A(0,8.6,0),2.3,2.3,'#f0d060',w=1.3);m.cap(A(0,20,0),A(0,23,0),.4,.3,'#c0c8d0')
    if t=='escoba':
        m.cap(A(0,-15,0),A(0,15,0),.75,.75,'#c89048');m.con(A(0,14,0),A(0,17,0),1.2,2.6,'#c03848',k=.4);m.box(A(0,17,0),(4.2,1.1,1.6),'#c03848',R=R,rd=.6)
        for i in range(7): m.cap(A(-3.6+i*1.2,17.6,0),A((-3.6+i*1.2)*1.35,23.4,.3*(i%2)),.75,.6,'#e8c868',g='ce',k=.4)
TR=dict( # misma pose en las dos vidas; solo cambia la ropa y lo que llevan en la mano
 marc=dict(yaw=.34,e='n',p=dict(lean=(-.04,0,.12),hR=(-.5,.12,.62),hL=(.26,-.84,.2),arma=(-.28,.93,-.2))),
 nahuel=dict(yaw=-.24,e='n',p=dict(lean=(.06,0,-.05),hR=(-.2,-.06,.72),hL=(.36,-.02,.66),arma=(-.6,.78,.1))),
 carlos=dict(yaw=-.4,e='feliz',p=dict(lean=(-.06,0,-.05),hR=(.42,-.3,.55),hL=(.42,-.62,.42),arma=(-.16,.98,.0))))
def heroes():
    L=Lote();inf=[];w,h=136,126;retratos.W,retratos.Hh=w,h;G['tp']={'w':w,'h':h}
    for n,d in TR.items():
        for v in('h','f'):
            q={'h':{'marc':'marc_c','nahuel':'nahuel_h','carlos':'carlos_h'}[n],'f':n}[v]
            for t in range(6):
                s={**E[q],**RET[q],'_r':1};s['piel']=['#%02x%02x%02x'%tuple(int(z) for z in c) for c in rampa(E[q]['piel'],osc=.42)];p=dict(d['p']);le=p['lean'];o=S(t/6*2*PI);p['head']=(-.4*le[0],-le[1],-le[2]);p['root']=(0,.008*o,0);p['t']=t/6;p['sw']=(.55+.2*o,-.2);p['arma2']=None;p['fR']=(-.12,0,0);p['fL']=(.12,0,0)
                # el arma va en la mano de fuera
                man='L' if n=='carlos' else 'R';ar=s.pop('arma',None);s.pop('arma2',None);dr=nor(V(*p['arma']));s['corp']={'marc':1.2,'nahuel':1.08,'carlos':1.46}[n];m=persona(s,p,{**PR,'ra':2.35,'sh':6.9});m.oj=[];M=m.manos[man]
                if v=='f': arma(m,ar,M,dr,1.12 if n!='nahuel' else 1.3,s)
                else: objeto(m,{'marc':'paraguas','nahuel':'botellin','carlos':'escoba'}[n],M,dr,1.05)
                sc=2.6;cx,cy=68,58+44*sc-0;cy=52+m.H[1]*sc-(o*.4);L.pon(m,w,h,cx,cy,sc,.08,d['yaw'],ss=5,linea=1.15,gan=.98 if v=='f' else .9);inf.append((n,v,t,s,d,cx,cy,sc,m))
                if t==0:
                    q_=m.manos['L'];yw=d['yaw'];X=C(yw)*q_[0]+S(yw)*q_[2];Zz=-S(yw)*q_[0]+C(yw)*q_[2];G['tp'][f'{n}_{v}']=[round(cx+X*sc),round(cy-(q_[1]*C(.08)-Zz*S(.08))*sc)]
    r=L.cuece();H={}
    for im,(n,v,t,s,d,cx,cy,sc,m) in zip(r,inf):
        cara(im,None,s,d['e'] if t!=9 else 'cerrado',d['yaw'],cx,cy,sc,m);H[n,v,t]=im
    for n in TR:
        for v in('h','f'): guarda(f'tp_{n}_{v}',np.concatenate([H[n,v,t] for t in range(6)],1))
# ---------- los dos mundos
def cielo(H,W,cs,nub=0,s=5,esc=(60,20),um=.56,yb=None):
    yy,xx=np.mgrid[0:H,0:W];b=BAY[yy%4,xx%4];n=ruido(H*3,W,esc[0],s)*.6+ruido(H*3,W,esc[1],s+1)*.4;n=n[(yy*3).clip(0,H*3-1),xx];v=yy/(yb or H)*(len(cs)-1)+b*.85+np.where(n>um,nub,0)+np.where(n>um+.08,nub,0);return np.array([hexa(c) for c in cs])[np.clip(v,0,len(cs)-1).astype(int)]
def ruido(h,w,p,s):
    R=np.random.default_rng(s);g=R.random((h//p+3,w//p+3));y,x=np.mgrid[0:h,0:w]/p;Y,X=y.astype(int),x.astype(int);f=lambda t:t*t*(3-2*t);a,b=f(y-Y),f(x-X);return (g[Y,X]*(1-b)+g[Y,X+1]*b)*(1-a)+(g[Y+1,X]*(1-b)+g[Y+1,X+1]*b)*a
def mundo_h():
    H,W=160,240;a=cielo(H,W,['#080a28','#0e1038','#18164c','#282060','#442878','#6c308c','#a03c94','#d05088','#f07c78'],.7,9,yb=150);R=np.random.default_rng(3);yy,xx=np.mgrid[0:H,0:W];es=(R.random((H,W))<.012)&(yy<70);a[es]=hexa('#c8c8f8');guarda('tp_cielo_h',q5(a).astype(np.uint8))
    L=Lote();rr=random.Random(12)
    for capa,(c1,vent,n,alt,z0,ww) in enumerate((('#3c2c70',['*#c86890','*#e89870'],15,(46,84),-40,20),('#241c50',['*#f8c860','*#f0a050','*#70d0e8'],11,(26,64),0,27))):
        m=Mod();x=-6
        while x<250:
            w=rr.uniform(.6,1.15)*ww;h=rr.uniform(*alt);
            if capa and 70<x<170: h*=.6
            m.box((x+w/2,h/2,z0),(w/2,h/2,8),c1,rd=.6);m.box((x+w/2,h,z0+1),(w/2+1,1.4,9),c1,rd=.4)
            k=rr.randrange(5)
            if k==0: m.cap((x+w*.3,h,z0),(x+w*.3,h+13,z0),.7,.5,c1);m.cap((x+w*.3-4,h+9,z0),(x+w*.3+4,h+9,z0),.5,.5,c1);m.cap((x+w*.3-3,h+6,z0),(x+w*.3+3,h+6,z0),.5,.5,c1);m.ell((x+w*.3,h+14,z0+2),1.1,'*#ff5060')
            if k==1: m.con((x+w*.6,h+4,z0),(x+w*.6,h+12,z0),4.4,4.4,c1);m.con((x+w*.6,h+12,z0),(x+w*.6,h+15,z0),4.8,.4,c1);[m.cap((x+w*.6+q*3.4,h,z0+2),(x+w*.6+q*3.4,h+5,z0+2),.6,.6,c1) for q in(-1,1)]
            if k==2: m.box((x+w*.4,h+4,z0),(w*.22,4,5),c1,rd=.4)
            pas=5 if capa==0 else 6.4
            for iy in range(int((h-5)/pas)):
                for ix in range(max(1,int((w-3)/pas))):
                    if rr.random()<(.34 if capa==0 else .5): m.box((x+3.6+ix*pas,h-6-iy*pas,z0+8.2),(1.0 if capa==0 else 1.35,1.3 if capa==0 else 1.9,.5),rr.choice(vent),rd=.1,w=1.6)
            x+=w+rr.uniform(-1,2.5)
        L.pon(m,280,160,20,160,1,.04,0,ss=4,linea=5,gan=.95)
    r=L.cuece();guarda('tp_urbe1',r[0]);guarda('tp_urbe2',r[1])
def mundo_f():
    H,W=160,240;a=cielo(H,W,['#1c50b0','#2468c4','#3484d8','#4ca0e8','#6cbcf0','#94d4f4','#bce8f4','#e4f4e8','#fcf0d0'],0,4,yb=118);guarda('tp_cielo_f',q5(a).astype(np.uint8))
    # cúmulos: montones de esferas
    L=Lote();rr=random.Random(5);NB=['#8894d0','#a4b4e4','#c4d4f0','#e0ecf8','#f8fcfc','#ffffff']
    for k,(n,y0,es) in enumerate(((9,96,.8),(7,126,1.25))):
        m=Mod()
        for i in range(n):
            x=(i+rr.random()*.6)*480/n
            for j in range(13):
                u=rr.uniform(-1,1);r=(5+9*(1-abs(u))**.7)*es*rr.uniform(.75,1.1);px=x+u*30*es;py=(1-abs(u))*rr.uniform(0,20)*es
                for dx in(-480,0,480):
                    if -30<px+dx<510: m.ell((px+dx,py,rr.uniform(-4,4)),r,NB,g='n%d%d'%(i,dx),k=2.5)
        L.pon(m,480,160,0,y0,1,.0,0,ss=3,linea=99,tram=.6,borde=False)
    r=L.cuece();guarda('tp_nubes1',r[0]);guarda('tp_nubes2',r[1])
    L=Lote();m=Mod();P1,P2='#d8c8a8','#5c6cb0' # ciudad de la balanza, a la izquierda
    for i,(x,h,w,t) in enumerate(((2,58,7,1),(17,44,6,1),(30,80,6.4,2),(44,50,6,1),(57,36,7,1),(68,24,6,0),(10,28,9,0),(38,28,9,0))):
        z=-10+(i%3)*6;m.con((x,-24,z),(x,h,z),w,w*.86,P1);m.con((x,h-2,z),(x,h+1.6,z),w*1.12,w*1.18,P1)
        for q in range(5): a=q*1.25-.4;m.box((x+w*1.05*S(a),h+2.6,z+w*1.05*C(a)),(1.1,1.4,1.1),P1)
        if t: m.con((x,h+2,z),(x,h+2+w*2.1,z),w*1.02,.2,P2)
        for q in range(int(h/14)): m.box((x-1.4+(q%2)*3,h-9-q*12,z+w*.93),(1,2.1,1),'#3c3058',w=2);
    x=30;m.cap((x,96,4),(x,103,4),1,1,'#d8a030');m.cap((x-17,99,4),(x+17,103,4),1.1,1.1,'#d8a030');m.ell((x,103,4),2.2,'#d8a030')
    for sd,y in((-17,99),(17,103)):
        for q in(-3.6,3.6): m.cap((x+sd,y,4),(x+sd+q,y-12,4),.35,.35,'#f0d070')
        m.ell((x+sd,y-12.6,4),(5,1.6,4),'#d8a030')
    m.ell((36,-26,12),(64,30,16),'#58984c',na=1,nf=.2)
    L.pon(m,110,160,14,146,1,.10,0,ss=4,linea=3.4)
    m=Mod() # sierra con nieve y pinos, a la derecha
    for x,h,w,z in((88,86,40,-34),(56,62,34,-24),(116,66,34,-22),(34,36,26,-14)):
        m.con((x,-4,z),(x,h,z),w,1.2,'#4c5c98',na=2.6,nf=.16,g='s%d'%x);m.con((x,h*.8,z+1.0),(x,h+1.4,z+1.0),w*.24,1.2,'#eef4ff',na=3.2,nf=.3,g='sn%d'%x)
    for i in range(26):
        x=20+i*4.3+rr.uniform(-2,2);z=rr.uniform(0,16);h=rr.uniform(15,27);y=8+6*S(i*.5)
        for q in range(3): m.con((x,y+h*.24*q,z),(x,y+h*(.42+.27*q),z),(5.4-q*1.2),.3,'#2c7858',g='p%d'%i,k=.5)
    m.ell((70,-14,4),(74,26,20),'#58984c',na=1,nf=.2);L.pon(m,120,160,0,150,1,.12,0,ss=4,linea=3.4)
    r=L.cuece();guarda('tp_ciudad',r[0]);guarda('tp_sierra',r[1])
# ---------- la mano: el pulgar armado y el pulgar disparado
def mano(t):
    m=Mod();P=[tuple(c) for c in rampa(TEZM,osc=.42)];P=['#%02x%02x%02x'%tuple(int(z) for z in c) for c in P];K=dict(g='m',k=1.6)
    m.cap((-15,-15,0),(-4,-3.5,0),4.6,4.3,P,**K);m.box((0,0,0),(5.4,5.2,4.4),P,R=rz(-.5),rd=3,**K)
    for i in range(4): # dedos recogidos, uno detrás de otro
        z=4.4-i*2.7;y=3.4-i*.4-abs(i-1)*.3;a=V(3,y,z);b=V(9.6-i*.5,y+.4-i*.7,z);c=V(9.4-i*.5,y-4.4-i*.4,z);d=V(4.6,y-5.2-i*.2,z);m.cad([a,b,c,d],[2.0,1.95,1.75,1.5],P,g='d%d'%i,k=.8)
    if t==0: q=[V(-1,1.6,5.4),V(2.6,6.0,6.2),V(8.4,6.8,5.0)]
    elif t==1: q=[V(-1,1.6,5.4),V(1.6,8.2,5.6),V(5.6,12.6,4.6)]
    else: q=[V(-1,1.6,5.4),V(-.6,9.0,5),V(1.4,15.2,4.2)]
    m.cad(q,[2.7,2.2,1.7],P,g='pu',k=1.4);e=nor(q[2]-q[1]);n=nor(V(-e[1],e[0],0)+V(0,0,.5));m.ell(q[2]+n*1.0-e*.3,(1.0,.6,1.0),'#f4c8a8',w=1.6)
    m.con((-20,-20.5,0),(-13.6,-13.8,0),6.4,6.0,'#e8dcc0');m.tor((-13.6,-13.8,0),5.6,.8,'#e8dcc0',R=mirar(V(6.4,6.7,0))@rx(PI/2));return m
def manos():
    L=Lote()
    for t in range(3): L.pon(mano(t),130,130,72,66,3.0,.24,.12,linea=1.6,ss=5)
    guarda('tp_mano',np.concatenate(L.cuece(),1))
    for i in range(8): L.pon(monedon(),52,52,26,26,1.6,1.32-(i*PI/8),0,linea=3)
    guarda('tp_volea',np.concatenate(L.cuece(),1))
ET=dict(rotulo=rotulo,monedas=monedas,heroes=heroes,mundo_h=mundo_h,mundo_f=mundo_f,manos=manos)
if __name__=='__main__':
    sel=sys.argv[1:]
    if not sel:
        import subprocess;ps=[(e,subprocess.Popen([sys.executable,__file__,e])) for e in ET];print('mal:',[e for e,p in ps if p.wait()])
    else:
        for e in sel: ET[e]()
        if G: json.dump(G,open(os.path.join(OUT,'..','gen_portada_%s.json'%sel[0]),'w'))
