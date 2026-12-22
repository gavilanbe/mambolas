import sys,json,time,random
from bichos import *
from decorado import hornea_deco
from retratos import hornea_retratos,EXP
import mundo
from mundo import *
OUT=os.path.join(AQUI,'..','build','img');os.makedirs(OUT,exist_ok=True);G={}
def guarda(n,a):
    I=Image.fromarray(a) if not isinstance(a,Image.Image) else a
    c=I.convert('RGBA').getcolors(256) if I.width*I.height<4e6 else None
    if c and len(c)<=256 and all(k[1][3] in(0,255) for k in c) is False: pass
    I.save(f'{OUT}/{n}.png',optimize=True)
def zorro(t=0):
    m=Mod();C='#d87838';y=9
    m.ell((0,y,-1),(4,4,7.5),C,g='c',k=2);H=V(0,y+6,7);m.ell(H,(4.4,4,4.2),C,g='c',k=2);m.con(H+V(0,-1,2),H+V(0,-2,7.4),2.2,.6,'#f8e8d0');m.ell(H+V(0,-1.8,7.6),.8,NEGRO,w=2)
    for sd in(-1,1): m.con(H+V(sd*2.6,2,0),H+V(sd*3.6,8,-.6),1.9,.3,C);m.ell(H+V(sd*2.2,.8,3.4),.8,NEGRO,w=2.6);m.cap((sd*2.4,y-2,4),(sd*2.6,1,5),1.5,1,'#50302c');m.cap((sd*2.6,y-2,-6),(sd*2.8,1,-5),1.7,1,'#50302c')
    w=onda(t)*2;m.cad([V(0,y+1,-8),V(3+w,y+3,-13),V(6+w,y+8,-15)],[1.8,3.2,1.6],C,k=1);m.ell((6.4+w,y+10,-15),1.8,'#f8f0e0',w=1.4);return m
def buho(t=0):
    m=Mod();C='#8c7c8c';y=8+onda(t)*.4;m.ell((0,y,0),(5.4,7,5),C,na=.5,nf=.6);m.ell((0,y-1,2.4),(3.8,5,3.4),'#d8ccc0');H=V(0,y+7,1);m.ell(H,(5.4,4.6,4.6),C)
    for sd in(-1,1): m.ell(H+V(sd*2.3,.3,3.4),(2.4,2.5,1.4),'#f0e8d8',w=1.3);m.ell(H+V(sd*2.2,.3,4.6),1.3,'*#f8c030',w=2);m.ell(H+V(sd*2.1,.3,5.6),.6,NEGRO,w=3);m.con(H+V(sd*3,3,0),H+V(sd*4.8,7,0),1.4,.2,C);m.ell((sd*5,y-.5,-.6),(1.6,5.4,3.4),'#6c5c70')
    m.con(H+V(0,-.6,4.4),H+V(0,-2.4,5.4),.9,.2,'#e8a030',w=2);return m
def campo():
    L=Lote();ks=[k for k in E];C=G['campo']={'w':44,'h':52,'ax':22,'ay':45,'n':17};po=list(CAMPO);C['poses']={k:8+i for i,k in enumerate(po)};
    for k in ks:
        fr=[quieto(0),quieto(1)]+[andar(i) for i in range(6)]+[CAMPO[q] for q in po]
        for a in range(5):
            for f in fr: L.pon(persona(E[k],f,PF),44,52,22,45,1.14,.42,a*math.pi/4,linea=1.6)
            m=tumba(persona(E[k],dict(hR=(-.5,-.7,.2),hL=(.6,-.6,.2),fR=(-.1,0,0),fL=(.12,0,.1),ojos='c'),PF),-math.pi/2,3);m2=m
            for i,p in enumerate(m2.p):
                q=list(p[7]);q[0]-=12
                if p[1] in(1,3): q[3]-=12
                m2.p[i]=(*p[:7],q)
            m2.oj=[(o+V(-12,0,0),n,f) for o,n,f in m2.oj];L.pon(m2,44,52,22,43,1.14,.85,0,linea=1.6)
    r=L.cuece();i=0
    for k in ks:
        S=np.zeros((52*5,44*17,4),np.uint8)
        for a in range(5):
            for f in range(17): S[a*52:a*52+52,f*44:f*44+44]=r[i];i+=1
        guarda('c_'+k,S)
    G['reparto']=ks
    # animales y jefes en el campo
    L=Lote();G['bcampo']={}
    for n,f,w,h,ax,ay,sc,yaw in(('zorro',zorro,40,36,20,30,.95,.5),('buho',buho,28,34,14,29,.95,-.3),('ciervo_c',lambda t:ciervo(t,0,0),92,120,46,108,.86,-.3),('ciervo_d',lambda t:ciervo(t,1,0),92,120,46,108,.86,-.3),('mascaron_c',lambda t:mascaron(t,0,0),128,108,64,90,.9,-.15),('pesador_c',lambda t:pesador(t,0,0),92,96,46,84,.86,0),('justa_c',lambda t:justa(t,0,0),124,128,62,112,.98,0),('gaviota_c',lambda t:gaviota(t,0,0),56,52,28,42,.75,-.5),('cangrejo_c',lambda t:cangrejo(t,0,0),44,36,22,28,.72,-.2)):
        for t in range(4): L.pon(f(t/4),w,h,ax,ay,sc,.42,yaw)
        guarda('b_'+n,np.concatenate(L.cuece(),1));G['bcampo'][n]=dict(w=w,h=h,ax=ax,ay=ay)
# ---- batalla
def guardia_b(t): s=math.sin(2*math.pi*t);return dict(root=(0,-.07+.015*s,0),lean=(.12,0,-.12),fR=(-.16,0,-.2),fL=(.16,0,.2),hR=(-.42,-.42+.02*s,.42),hL=(.35,-.5+.02*s,.5),arma=(-.4,.72,.5),arma2=(.35,.6,.7),t=t,sw=(.1*s,-.25))
def poses_b(k):
    dos=k in('carlos','wert','guardia','olalla');P_=[guardia_b(i/4) for i in range(4)]
    a=[dict(root=(0,-.1,-.1),lean=(-.12,0,-.7),fR=(-.2,0,-.3),fL=(.14,0,.22),hR=(-.55,.5,-.3),hL=(.2,.1,.6),arma=(-.4,.7,-.6),arma2=(.3,.5,.8),sw=(.3,.2)),
       dict(root=(0,.12,.15),lean=(.22,0,.05),fR=(-.15,.2,-.45),fL=(.15,.12,.4),hR=(-.15,.85,.4),hL=(.5,-.2,.4),arma=(-.05,.75,.65),arma2=(.5,.2,.8),sw=(0,-.7)),
       dict(root=(0,-.2,.2),lean=(.42,0,.55),fR=(-.18,0,-.6),fL=(.2,0,.55),hR=(.3,-.25,.85),hL=(.5,-.5,-.3),arma=(.25,-.3,.92),arma2=(.6,.1,-.6),sw=(-.4,-.9)),
       dict(root=(0,-.18,.15),lean=(.3,0,.8),fR=(-.18,0,-.5),fL=(.2,0,.5),hR=(.62,-.45,.4),hL=(.4,-.6,-.3),arma=(.9,-.35,.1),arma2=(.5,-.2,-.6),sw=(-.3,-.4))]
    c=[dict(root=(0,-.05,0),lean=(.05,0,0),fR=(-.18,0,0),fL=(.18,0,.05),hR=(.16,-.02,.52),hL=(-.16,-.02,.52),arma=None if k.startswith('nahuel') else(-.05,.98,.1),arma2=None,sw=(.2,.1)),
       dict(root=(0,.03,0),lean=(-.1,0,0),fR=(-.2,0,-.05),fL=(.2,0,.1),hR=(-.5,.8,.25),hL=(.5,.8,.25),arma=None if k.startswith('nahuel') else(-.3,.9,-.1),arma2=None,head=(-.2,0,0),sw=(0,.6))]
    g=[dict(root=(0,-.08,-.15),lean=(-.32,.1,-.2),head=(-.2,.1,0),fR=(-.15,0,-.35),fL=(.15,.05,.15),hR=(-.65,-.25,.2),hL=(.65,-.2,.3),arma=(-.7,.3,.5),arma2=(.7,.3,.5),sw=(0,.5),ojos='c'),
       dict(root=(0,-.18,0),lean=(.16,0,.2),fR=(-.18,0,-.25),fL=(.18,0,.2),hR=(.05,-.1,.55),hL=(.2,-.2,.55),arma=(.65,.72,.2),arma2=(-.6,.75,.2),sw=(0,-.1))]
    v=[dict(root=(0,.0,0),fR=(-.12,0,0),fL=(.12,0,.06),hR=(-.18,.92,.12),hL=(.42,-.4,-.12),arma=(-.1,.98,.05),arma2=(.4,-.8,.2),head=(-.08,0,0)),dict(root=(0,.05,0),fR=(-.12,0,0),fL=(.12,0,.06),hR=(-.2,.98,.05),hL=(.42,-.4,-.12),arma=(-.15,.98,0),arma2=(.4,-.8,.2),head=(-.12,.08,0))]
    ko=dict(root=(0,-.68,0),lean=(.75,0,.1),head=(.5,0,0),fR=(-.15,0,-.55),fL=(.18,0,.25),hR=(-.1,-.9,.45),hL=(.1,-.9,.45),arma=(-.6,0,.8),arma2=(.6,0,.8),ojos='c')
    return P_+a+c+g+v+[ko]
def batalla():
    L=Lote();G['lucha']={'w':120,'h':104,'ax':60,'ay':90,'n':15};ks=['nahuel_c','nahuel','marc_c','marc','carlos_c','carlos','wert','olalla','ibarne','guardia','urraca']
    for k in ks:
        e=dict(E[k])
        if k in('nahuel_c','marc_c','carlos_c'): e['arma']='garrote'
        for yaw in(math.pi-.55,-.55):
            for p in poses_b(k): L.pon(persona(e,p,PB),120,104,60,90,1.22,.22,yaw,linea=1.9)
    r=L.cuece();i=0
    for k in ks:
        S=np.zeros((208,120*15,4),np.uint8)
        for a in range(2):
            for f in range(15): S[a*104:a*104+104,f*120:f*120+120]=r[i];i+=1
        guarda('l_'+k,S)
    G['luchadores']=ks;G['bichos']={}
    for n,(f,w,h,sc) in BICHOS.items():
        L=Lote();w+=24;h+=16
        for t in range(6): L.pon(f(t/6,0,0),w,h,w//2,h-12,sc,.24,-.38)
        for a in(.35,1,.55): L.pon(f(.1,a,0),w,h,w//2,h-12,sc,.24,-.38)
        L.pon(f(.7,0,1),w,h,w//2,h-12,sc,.24,-.38);guarda('e_'+n,np.concatenate(L.cuece(),1));G['bichos'][n]=dict(w=w,h=h,ax=w//2,ay=h-12)
# ---- objetos, iconos, moneda
def disco(m,R0,R1,g,O,n=30):
    for i in range(n): a=i*2*PI/n;r=(R0+R1)/2;m.box((r*S(a),r*math.cos(a),0),((R1*PI/n)*1.1,(R1-R0)/2,g),O,R=rz(-a),rd=.1,g='d',k=.3)
def moneda(cara=1,O='#d8a838',k=1.,g=1.5,det=1):
    m=Mod();disco(m,3.6*k,11*k,g*.72,O);m.tor((0,0,0),11*k,.95*k,O,ex=g);m.tor((0,0,0),3.8*k,.75*k,O,ex=g)
    for i in range(12): a=i*PI/6;m.ell((7.4*k*S(a),7.4*k*math.cos(a),g),(.75*k,.75*k,.9*k),O if not det else '#f0d070')
    for i in range(3): a=-.6+i*.6;m.con((6*k*S(a),6*k*math.cos(a),-g),(9*k*S(a),9*k*math.cos(a),-g),1.5*k,.3*k,'#f0d070' if det else O)
    m.box((0,-7.4*k,-g),(4*k,.9*k,.8*k),'#f0d070' if det else O);return m
def iconos():
    L=Lote();ks=[]
    def ic(n,f,sc=1,yaw=-.3,el=.25,cy=12): m=Mod();f(m);L.pon(m,24,24,12,cy,sc,el,yaw,linea=1.6);ks.append(n)
    ic('atacar',lambda m:arma(m,'espada',V(-5,-6,0),nor(V(.62,.75,0)),.62,{}),1,0,.1)
    def f(m): m.box((0,0,0),(7.4,1.9,9),'#5868c0',rd=.6);m.box((0,0,.6),(6.8,1.4,9),'#f0e8d8',rd=.3);m.box((0,2.2,0),(7.6,.6,9.2),'#5868c0',rd=.4);m.tor((0,3,0),3.2,.8,'#f0c850',R=rx(PI/2))
    ic('magia',f,1.05,.5,.8)
    def f(m): m.ell((0,-2,0),(7.4,6.6,6),'#b87848',g='s',k=2);m.con((0,2,0),(0,6.4,0),2.6,4.6,'#b87848',g='s',k=2);m.tor((0,3.4,0),3,.9,'#e8c860',R=rx(PI/2));m.box((0,-2,5.4),(2.4,2.4,.8),'#e8c860')
    ic('objeto',f)
    def f(m): m.box((0,2,0),(7,6,1.8),'#7888b8',rd=1.6,g='e',k=3);m.con((0,-3,0),(0,-9,0),6.4,.6,'#7888b8',g='e',k=3);m.cap((0,6,2.2),(0,-6,2.2),1,.8,'#f0d070');m.cap((-5,2,2.2),(5,2,2.2),1,1,'#f0d070')
    ic('guardia',f)
    def f(m): m.con((-1,7,0),(-1,-2,0),3.4,3,'#a06038',g='b',k=2);m.ell((2.4,-4,0),(6.4,3,3.2),'#a06038',g='b',k=2);m.box((1.6,-7,0),(7,1,3.4),'#503020',rd=.6);m.tor((-1,6.4,0),3.4,.9,'#e8c860',R=rx(PI/2))
    ic('huir',f,1,.2);ic('canto',lambda m:m.p.extend(moneda().p),.92,-.5,.1)
    def f(m):
        for i in range(3): m.con((0,-7,0),((i-1)*5,3+(i==1)*4,0),.8,.6,'#4c9040');m.ell(((i-1)*5.4,3+(i==1)*4,0),(2.8,4.6,1.4),'#70b848',R=rz(-(i-1)*.5))
    ic('hierba',f)
    def fr(c):
        def f(m): m.ell((0,-3,0),(6,5.6,5),c,g='f',k=2);m.con((0,0,0),(0,6,0),3,2.2,c,g='f',k=2);m.con((0,6,0),(0,9,0),2.4,2,'#a87848');m.ell((-2,-2,4.4),1.2,'#ffffff',w=2)
        return f
    ic('frasco',fr('#4890d8'));ic('tonico',fr('#e07040'))
    def f(m): m.ell((0,0,0),(8,3.4,4.4),'#c8a070');m.ell((-7,0,0),(3,3.4,3),'#f0d8b0');[m.cap((-3+i*3.4,2.8,2),(-2+i*3.4,2,3.6),.7,.7,'#8a5c34') for i in range(3)]
    ic('bocata',f)
    def f(m): m.tor((0,5,0),3.2,1.1,'#c8b060');m.cap((0,2,0),(0,-8,0),1,1,'#c8b060');m.box((2,-7,0),(1.8,.8,.7),'#c8b060');m.box((2,-4.4,0),(1.4,.8,.7),'#c8b060')
    ic('llave',f)
    r=L.cuece();G['iconos']=ks;guarda('iconos',np.concatenate(r,1))
    # elementos 12x12
    def e(f): m=Mod();f(m);return m
    el=dict(aire=lambda m:[m.tor((0,0,0),4,1.1,'#78d8a0'),m.con((4,0,0),(6,4.6,0),1.6,.2,'#78d8a0'),m.con((-4,0,0),(-6,-4.6,0),1.6,.2,'#78d8a0')],luz=lambda m:[m.ell((0,0,0),3,'#f8e070')]+[m.con((3*S(i*PI/4),3*math.cos(i*PI/4),0),(6*S(i*PI/4),6*math.cos(i*PI/4),0),1.1,.2,'#f8e070') for i in range(8)],tierra=lambda m:[m.box((0,-1,0),(3.6,3.4,3),'#b88850',R=rz(.5)@ry(.5),rd=.6),m.box((3,-3,1),(1.8,1.8,1.8),'#b88850',R=rz(.2),rd=.4)],fuego=lambda m:[m.ell((0,-2,0),(3.6,3.4,3),'#f06030',g='f',k=2),m.con((0,-1,0),(1,6,0),3,.2,'#f06030',g='f',k=2),m.ell((0,-2.6,2.4),(1.6,2,1.4),'#f8d050')],agua=lambda m:[m.ell((0,-1.6,0),(3.8,3.6,3.4),'#4898e8',g='a',k=2),m.con((0,0,0),(0,6,0),3,.1,'#4898e8',g='a',k=2),m.ell((-1.4,-1.6,3),1,'#ffffff',w=2)],noche=lambda m:[m.tor((0,0,0),3.4,1.5,'#9070d0'),m.ell((0,0,0),1.4,'#d0b8f8')])
    for k,f in el.items(): L.pon(e(f),14,14,7,7,.95,.1,0,linea=9)
    G['elem']=list(el);guarda('elem',np.concatenate(L.cuece(),1))
    for i in range(12): L.pon(moneda(),34,34,17,17,1.3,.12,i*PI/6,linea=2.4)
    guarda('moneda',np.concatenate(L.cuece(),1))
    for i in range(8): L.pon(moneda(),14,14,7,7,.5,.12,i*PI/4,linea=2.4)
    guarda('monedita',np.concatenate(L.cuece(),1))
# ---- título
LET={'M':(22,[(-9,-12,-9,12),(-9,12,0,-2),(0,-2,9,12),(9,12,9,-12)]),'A':(20,[(-8,-12,0,13),(0,13,8,-12),(-5,-4,5,-4)]),'B':(18,[(-6,-12,-6,12),(-6,12,3,11),(3,11,6,6),(6,6,1,1),(-6,1,3,0),(3,0,7,-6),(7,-6,3,-12),(3,-12,-6,-12)]),'L':(16,[(-6,12,-6,-12),(-6,-12,6,-12)]),'S':(17,[(6,9,1,12.5),(1,12.5,-5,10),(-5,10,-5,4),(-5,4,5,-3),(5,-3,6,-9),(6,-9,0,-12.5),(0,-12.5,-7,-9)])}
def titulo():
    L=Lote();G['letras']=[]
    for i,c in enumerate('MAMBOLAS'):
        m=Mod()
        if c=='O': m=moneda();sc=1.34;an=30
        else:
            an,tr=LET[c];sc=1.2
            for x0,y0,x1,y1 in tr:
                d=V(x1-x0,y1-y0,0);l=np.linalg.norm(d)/2;m.box(V((x0+x1)/2,(y0+y1)/2,0),(2.5,l+1.6,3),'#e8b848',R=mirar(d,(0,0,1)),rd=.7,g='l',k=.6)
                m.box(V((x0+x1)/2,(y0+y1)/2,-2.4),(3.7,l+2.8,2),'#7a2c50',R=mirar(d,(0,0,1)),rd=.7,g='s',k=.6)
            if i==1: m.con((1,17,0),(6,23,0),2.4,1,'#58c8e0')
        L.pon(m,44,60,22,38,sc,.1,.0,linea=2.4);G['letras'].append(int(an*sc)+3 if c!='O' else 31)
    guarda('letras',np.concatenate(L.cuece(),1))
    H=160;W=240;yy,xx=np.mgrid[0:H,0:W];b=BAY[yy%4,xx%4]
    cie=[hexa(c) for c in('#1c1848','#2c2060','#482878','#703488','#a04488','#d06080','#f08c78','#f8b880','#fce0a0')];v=(yy/112)**1.15*8.4+b*.9;n=(ruido(H*3,W,60,5)*.6+ruido(H*3,W,20,6)*.4)[(yy*3).clip(0,H*3-1),xx];v=v+np.where(n>.56,1.3,0)+np.where(n>.64,1,0);im=np.array(cie)[np.clip(v,0,8).astype(int)]
    R=rnd(4);es=(R.random((H,W))<.012)&(yy<52);im[es]=hexa('#f8e8f8');guarda('t_cielo',q5(im).astype(np.uint8))
    # gran moneda-luna
    O=['#a85c80','#cc7c80','#e8a080','#f8c890','#fce4a8','#fff8d8'];m=moneda(1,O,4.1,2.6,0)
    for i in range(48): a=i*PI/24;m.box((45*S(a),45*math.cos(a),2.6),(.7,1.6,2),O,R=rz(-a))
    L.pon(m,120,120,60,60,1.2,.10,.16,linea=5,tram=.8);guarda('t_luna',L.cuece()[0])
    def sierra(sem,base,amp,c1,c2,p):
        a=np.zeros((H,W*2,4),np.uint8);h=sum(ruido(3,W*2+8,q,sem+i)[1,:W*2]*k for i,(q,k) in enumerate(((p,.6),(p//3+2,.28),(p//8+2,.12))));top=(base-h*amp).astype(int);Y,X=np.mgrid[0:H,0:W*2];m_=Y>=top[None];g=np.gradient(top)[None];l=(np.repeat(np.repeat(g,H,0),1,1)<0)^(ruido(H,W*2,7,sem+9)>.72);d=Y-top[None]
        c=np.where((l&(d<26-(X%3)))[...,None],hexa(c2),hexa(c1));a[...,:3]=q5(c);a[...,3]=m_*255;return a
    guarda('t_sierra1',sierra(20,124,52,'#64386c','#98507c',46));guarda('t_sierra2',sierra(31,136,34,'#3c2858','#5c3868',34))
    # tres amigos de espaldas en la peña, capa al viento: 6 cuadros
    fr=[]
    for t in range(6):
        for k,p in(('marc',dict(hR=(-.35,-.8,.2),hL=(.5,-.42,-.1),fR=(-.18,0,0),fL=(.18,0,0),arma=(-.5,-.86,.1),lean=(-.04,0,.1))),('nahuel',dict(root=(0,-.02,0),hR=(-.4,-.7,.1),hL=(.4,-.75,.1),fR=(-.15,0,-.1),fL=(.15,0,.2),arma=(-.6,-.75,.2),arma2=(.6,-.75,.2),head=(-.12,0,-.2))),('carlos',dict(hR=(-.6,.1,.1),hL=(.35,-.8,.1),fR=(-.18,0,0),fL=(.2,0,0),arma=(-.05,.99,0),lean=(-.05,0,-.1)))):
            L.pon(persona(E[k],{**p,'t':t/6,'sw':(.9+.35*S(t/6*2*PI),-.2)},PB),90,120,45,104,1.5,.12,PI+{'marc':.25,'nahuel':-.1,'carlos':-.3}[k],linea=2,gan=.92)
    r=L.cuece()
    for j,k in enumerate(('marc','nahuel','carlos')): guarda('t_'+k,np.concatenate([r[t*3+j] for t in range(6)],1))
    w=288;h=70;X=np.arange(w);per=np.interp(X,[0,20,52,74,100,190,216,238,268,288],[66,58,47,24,17,16,25,45,60,68])+(ruido(3,w,9,3)[1]-.5)*7;Y,X=np.mgrid[0:h,0:w];d=Y-per[None].astype(int);M_=d>=0
    e,c,cx,cy=voro(h,w,17,20,61,True);RR=rampa('#6c5478',9,osc=.25,cla=.6);v=3.8+c*2-cx*3.4-cy*1.2-d/60*3;v=np.where(e<.07,.3,v);k=tono(RR,v);HH=rampa('#7c7048',8,osc=.4);fl=3+(ruido(h,w,3,8)*7).astype(int);t=d<=fl;k[t]=tono(HH,4.6-d*.35+(rnd(2).random((h,w))<.14)*2)[t];k[d==0]=HH[7]
    a=np.zeros((h+10,w,4),np.uint8);a[10:,:,:3]=q5(k);a[10:,:,3]=M_*255
    R=random.Random(3)
    for _ in range(90):
        x=R.randrange(60,228);y0=int(per[x])+10
        for q in range(R.randrange(2,7)): a[y0-q,min(w-1,x+q//3)]=(*q5(HH[3+q//2]),255)
    guarda('t_pena',a)
# ---- fondos de batalla
def fondos():
    D=hornea_deco();W=512;H=96
    def cielo(cs,nub,s):
        yy,xx=np.mgrid[0:H,0:W];b=BAY[yy%4,xx%4];n=(ruido(H*3,W,64,s)*.6+ruido(H*3,W,22,s+1)*.4)[(yy*3),xx];n=n*(1-np.clip((xx-(W-64))/64,0,1))+n[:,::-1]*np.clip((xx-(W-64))/64,0,1);v=yy/H*(len(cs)-1)+b*.8+np.where(n>.55,nub,0)+np.where(n>.63,nub,0);return np.array([hexa(c) for c in cs])[np.clip(v,0,len(cs)-1).astype(int)]
    def pon(I,k,x,y,tin=None,am=0,esc=1):
        im,ax,ay,_=D[k];im=im.copy();im=im[im[...,3]!=96].reshape(-1,4) if False else im;im[im[...,3]<200,3]=0
        if tin: im[...,:3]=q5(im[...,:3]*(1-am)+hexa(tin)*am)
        J=Image.fromarray(im)
        if esc!=1: J=J.resize((max(1,int(J.width*esc)),max(1,int(J.height*esc))),0)
        for dx in(-W,0,W): I.paste(J,(int(x-ax*esc+dx),int(y-ay*esc)),J)
    def fila(I,ks,y,n,s,tin=None,am=0,esc=1):
        R=random.Random(s)
        for i in range(n): pon(I,ks[R.randrange(len(ks))],(i+R.uniform(.1,.9))*W/n,y+R.uniform(-1,2),tin,am,esc)
    def I_(a): return Image.fromarray(q5(a).astype(np.uint8)).convert('RGB')
    F={}
    a=cielo(['#3c80d0','#58a0e0','#80c0ec','#a8dcf0','#d0f0f4'],1.2,3);yy,xx=np.mgrid[0:H,0:W];a[66:]=hexa('#2c88b8');gl=(rnd(3).random((H,W))<.09)&(yy>=66);a[gl]=hexa('#a0e0f0');a[66]=hexa('#d8f4f8');I=I_(a);fila(I,['rocag','roca'],70,5,1,'#7098b8',.55,.8);I.paste((226,200,140),(0,88,W,96));fila(I,['palma','rocag','mata','palma'],92,9,4);F['playa']=(I,'costa',':')
    def pared(t,ch,ex,s): m=Mapa('x',32,10,ch,t,s);m.r('F' if ch=='W' else ':',0,8,32,2);m.extra=ex;m.pinta();return m.img
    e,c,cx,cy=voro(H,W,34,38,9,True);O=rampa('#7c6c74',9,osc=.3);v=4+c*2-cx*3.4-cy*1.4+(ruido(H,W,8,2)-.5)*1.6-(1-yy/H)*3.4;v=np.where(e<.06,.4,v);I=I_(tono(O,v));fila(I,['setaa','rocan','setaa','rocan'],92,12,2);F['cueva']=(I,'cueva',':')
    a=cielo(['#5898d8','#80b8e4','#a8d4ec','#d8ecf0'],1,8);I=I_(a);fila(I,['casa1','casa2','casa3','torre'],74,8,5,'#a0b8d0',.5,.6);fila(I,['casa1','casa3','taberna','casa2'],93,6,6);F['plaza']=(I,'ciudad','P')
    O=rampa('#7c7a90',9,osc=.3,cla=.6);fil=yy//12;xo=(xx+(fil%2)*12)%W;v=3.4+rnd(5).random((9,30))[fil,xo//24]*1.8;u,w_=xo%24,yy%12;v=np.where((u==1)|(w_==1),v+1,v);v=np.where((u==0)|(w_==0),.8,v);arc=((xx%128-64)**2/26**2+(np.minimum(yy-46,0))**2/30**2)<1;ar2=((xx%128-64)**2/30**2+(np.minimum(yy-46,0))**2/34**2)<1;v=np.where(ar2,6,v)-(1-yy/H)*1.6;k=tono(O,v);k[arc]=hexa('#181424');bar=arc&(xx%8==0);k[bar]=hexa('#586080');I=I_(k);
    for i in range(4): pon(I,'brasero',i*128,92)
    F['mazmorra']=(I,'carcel','F')
    a=cielo(['#0c1038','#141c50','#1c2c68','#2c4480','#406498'],.8,12);es=(rnd(8).random((H,W))<.01)&(yy<50);a[es]=hexa('#e8f0f8');a[((xx-120)**2+(yy-24)**2)<150]=hexa('#f0f0d0');a[((xx-120)**2+(yy-24)**2)<16]=hexa('#1c2c68');I=I_(a);fila(I,['pinon','roblen'],78,22,3,'#2c4480',.6,.7);fila(I,['pinon','roblen','pinon'],92,20,7);F['lago']=(I,'noche','.')
    a=cielo(['#5c4c98','#8c60a0','#c88098','#f0a888','#f8d098'],1,16);I=I_(a);fila(I,['robleo','roble2','columna'],78,16,3,'#a87898',.5,.7);fila(I,['robleo','columna','robleo','columnar','roble2'],92,13,9);F['canto']=(I,'otono','.')
    a=cielo(['#382868','#583878','#8c5490','#c87898','#f0a8a0','#f8d0a8'],1.4,20);I=I_(a);fila(I,['columna','columnar','columna'],93,7,3);F['cumbre']=(I,'cumbre','Q')
    for k,(I,t,ch) in F.items():
        guarda('f_'+k,I);m=Mapa('x',24,24,ch,t,50);m.pinta();guarda('s_'+k,m.img[...,:3])
    G['fondos']=list(F)
def todo():
    t=time.time();sel=sys.argv[1:]
    if not sel: # todas las etapas a la vez, cada una en su proceso
        ps=[(e,subprocess.Popen([sys.executable,__file__,e])) for e in('campo','batalla','iconos','titulo','fondos','retratos','deco','mapas')]
        mal=[e for e,p in ps if p.wait()];print('total',round(time.time()-t,1),'s','FALLAN' if mal else 'ok',mal);sys.exit(bool(mal))
    def q(n): return n in sel
    j=os.path.join(OUT,'..','gen_%s.json'%'_'.join(sel))
    if q('campo'): campo()
    if q('batalla'): batalla()
    if q('iconos'): iconos()
    if q('titulo'): titulo()
    if q('fondos'): fondos()
    if q('retratos'):
        r=hornea_retratos();ns=sorted({k[0] for k in r});guarda('retratos',np.concatenate([np.concatenate([r[n,e] for e in EXP],1) for n in ns],0));G['retratos']=ns;G['exp']=EXP
    if q('deco'):
        D=hornea_deco();x=y=h=0;W=760;at={};S=np.zeros((1200,W,4),np.uint8)
        for k,(im,ax,ay,f) in sorted(D.items(),key=lambda q:-q[1][0].shape[0]):
            H_,W_=im.shape[:2]
            if x+W_>W: x=0;y+=h+1;h=0
            S[y:y+H_,x:x+W_]=im;at[k]=[x,y,W_,H_,ax,ay,f];x+=W_+1;h=max(h,H_)
        guarda('deco',S[:y+h]);G['deco']=at
    if q('mapas'):
        G['mapas']={}
        for n,m in mundo.mapas().items():
            guarda('m_'+n,m.img);
            if m.marcos:
                for i,a in enumerate(m.marcos): guarda(f'a_{n}{i}',a)
            G['mapas'][n]=dict(w=m.w,h=m.h,agua=bool(m.marcos),deco=m.deco,col=[''.join(r) for r in m.col])
    json.dump(G,open(j,'w'),default=int);print(sel,round(time.time()-t,1),'s')
if __name__=='__main__': todo()
