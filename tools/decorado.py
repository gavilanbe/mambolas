from gente import *
import random
PI=math.pi
def copa(m,c,r,mat,n,seed,g='c',ry_=.8,na=1.6,nf=.33):
    R=random.Random(seed);m.ell(c,(r*.8,r*ry_*.8,r*.8),mat,g=g,k=2,na=na,nf=nf)
    for i in range(n):
        a=i*2.4;y=1-2*(i+.5)/n;q=math.sqrt(1-y*y);p=V(*c)+V(q*math.cos(a)*r*.72,y*r*ry_*.72,q*math.sin(a)*r*.72);m.ell(p,r*R.uniform(.34,.46),mat,g=g,k=1.6,na=na,nf=nf)
def roble(seed=1,h='#4c9a3c',al=1):
    m=Mod();T='#7a5236';m.con((0,0,0),(0,20*al,0),5,3.4,T,g='t',k=2,na=.7,nf=.4)
    for i in range(5): a=i*1.26+.4;m.cap((3*math.cos(a),3,3*math.sin(a)),(9*math.cos(a),.4,9*math.sin(a)),2.2,.8,T,g='t',k=2)
    R=random.Random(seed)
    for i,(x,y,z,r) in enumerate(((0,36,0,16),(-12,28,3,11),(12,29,2,11),(1,27,10,10))): copa(m,(x+R.uniform(-1,1),y*al,z),r,h,12,seed+i,g='c%d'%i)
    return m
def pino(h='#2c7050',al=1):
    m=Mod();m.con((0,0,0),(0,14,0),3.4,2.6,'#64442e')
    for i in range(5):
        y=9+i*10*al;r=17-i*3
        for j in range(9): a=j*2*PI/9+i*.4;m.con((0,y+11*al,0),(r*math.cos(a),y-2+(j%2),r*math.sin(a)),3.2,1.1,h,g='p%d'%i,k=2.2,na=.6,nf=.6)
    m.con((0,54*al,0),(0,64*al,0),2.6,.2,h);return m
def seco():
    m=Mod();T='#6a5a6a';m.con((0,0,0),(1,24,0),4.4,2.6,T,g='t',k=2,na=.6,nf=.4)
    for a,b in((((1,20,0),(-9,34,2)),((-9,34,2),(-13,44,0))),(((1,22,0),(10,36,-2)),((10,36,-2),(9,48,0))),(((-9,34,2),(-19,37,3)),((10,36,-2),(19,42,1)))):
        for p,q in(a,b): m.cap(p,q,2,.9,T,g='t',k=1.5)
    for i in range(5): a=i*1.26;m.cap((3*math.cos(a),2,3*math.sin(a)),(9*math.cos(a),.4,9*math.sin(a)),1.8,.6,T,g='t',k=2)
    return m
def mata(h='#58a844',f=None,seed=2):
    m=Mod();copa(m,(0,5,0),8,h,11,seed,ry_=.75,na=1.1,nf=.5)
    if f:
        R=random.Random(seed)
        for i in range(7): a=R.uniform(-1.2,1.2);b=R.uniform(.2,1.2);m.ell((8.6*math.sin(a)*math.cos(b),5+7*math.sin(b),8.6*math.cos(a)*math.cos(b)),1.35,f,w=2.5)
    return m
def roca(r=9,seed=1,c='#8a8678',musgo=None):
    m=Mod();R=random.Random(seed)
    for i in range(5): a=i*1.3+R.random();m.box((r*.4*math.cos(a),r*.42,r*.4*math.sin(a)),(r*R.uniform(.5,.7),r*R.uniform(.45,.75),r*R.uniform(.5,.7)),c,R=ry(R.uniform(0,3))@rx(R.uniform(-.3,.3)),rd=r*.18,g='r',k=r*.18,na=.8,nf=.3)
    if musgo: m.ell((0,r*.98,-r*.1),(r*.7,r*.28,r*.6),musgo,na=.8,nf=.5)
    return m
def palma():
    m=Mod();P=[V(0,0,0),V(2,12,0),V(6,24,0),V(12,35,0)];m.cad(P,[3.4,2.6,2.3,2],'#a07848',k=1)
    for i in range(9): q=P[0]+(P[3]-P[0])*(i/9);m.tor((q[0]-1.5*math.sin(i/9*PI),q[1]+2,0),2.4,.6,'#c09860',R=rx(PI/2))
    for i in range(9):
        a=i*2*PI/9;d=V(math.cos(a),0,math.sin(a));p=P[3];pts=[p,p+d*9+V(0,5,0),p+d*17+V(0,2,0),p+d*23+V(0,-6,0)]
        for j in range(3): m.cap(pts[j],pts[j+1],2.4-.5*j,1.9-.7*j,'#4c9c48',g='h%d'%i,k=1,na=.5,nf=.8)
    for x,z in((-2,3),(2,3),(0,-2)): m.ell(P[3]+V(x,-2,z),2.4,'#8a5a30')
    return m
def barril():
    m=Mod();
    for i in range(3): m.con((0,i*4.6,0),(0,(i+1)*4.6,0),[6,7,7][i],[7,7,6][i],'#a87040',g='b',k=.6)
    for y in(2.6,11.4): m.tor((0,y,0),6.7,.6,'#606878',R=rx(PI/2),w=1.3)
    m.con((0,13.9,0),(0,14.3,0),5,5,'#8a5830');return m
def caja():
    m=Mod();m.box((0,7,0),(6.6,6.6,6.6),'#b88850',rd=.4)
    for x in(-5.8,5.8): m.box((x,7,0),(1.2,7.1,7.1),'#8a5c34',rd=.2)
    for y in(1.2,12.8): m.box((0,y,0),(7.1,1.2,7.1),'#8a5c34',rd=.2)
    m.box((0,7,6.8),(8,.9,.5),'#8a5c34',R=rz(.75));return m
def saco():
    m=Mod();m.ell((0,5,0),(6.5,6,5.6),'#c8a878',g='s',k=2,na=.4,nf=.4);m.con((0,9,0),(0,12.5,0),2,3,'#c8a878',g='s',k=1.5);m.tor((0,10,0),2.2,.6,'#806040',R=rx(PI/2));return m
def cartel():
    m=Mod();m.cap((0,0,0),(0,14,0),1.3,1.2,'#7a5434');m.box((0,12.5,1.4),(8.5,4.6,.9),'#b88850',rd=.5,na=.3,nf=.4)
    for y in(10.8,13): m.box((-.4 if y>12 else .6,y,2.4),(5.6,.45,.3),'#684428',w=2)
    return m
def farola(l='*#f8c860'):
    m=Mod();M='#404860';m.con((0,0,0),(0,3,0),3.6,2.6,M);m.cap((0,2,0),(0,36,0),1.1,.9,M);m.box((0,40,0),(3.4,4,3.4),l,rd=.6)
    for x in(-3.4,3.4):
        for z in(-3.4,3.4): m.cap((x,36,z),(x,44,z),.5,.5,M,w=1.6)
    m.con((0,44,0),(0,48,0),5.4,.8,M);m.con((0,35.4,0),(0,36.4,0),2,4.2,M);return m
def brasero(on=1,c='*#f88830'):
    m=Mod();m.con((0,0,0),(0,8,0),2.6,1.6,'#585068');m.con((0,8,0),(0,13,0),3.4,7,'#706880');m.tor((0,13,0),6.6,.9,'#8a8098',R=rx(PI/2));m.con((0,12.4,0),(0,13,0),6,6,'#382830');return m
def pozo():
    m=Mod()
    for i in range(12): a=i*PI/6;[m.box((11*math.sin(a),2.6+5*j,11*math.cos(a)),(3,2.5,2),'#a09a94',R=ry(a+.26*j),rd=.7) for j in range(2)]
    m.con((0,5,0),(0,6,0),9.6,9.6,'#203858')
    for x in(-10,10): m.cap((x,8,0),(x,30,0),1.3,1.3,'#7a5434')
    for sd in(-1,1): m.box((0,32,sd*5),(14.5,.9,6.6),'#b05840',R=rx(sd*.55),rd=.3)
    m.cap((-10,24,0),(10,24,0),1.3,1.3,'#8a6440');m.cap((0,24,0),(0,14,0),.4,.4,'#d8c8a0');m.con((0,10,0),(0,14,0),2,2.6,'#8a5830');return m
def puesto(c1='#d85048',c2='#f0e4d0',gen='fruta'):
    m=Mod();
    for x in(-19,19):
        for z,h in((-8,30),(9,25)): m.cap((x,0,z),(x,h,z),1.1,1.1,'#7a5434')
    for i in range(8): m.box((-18.5+i*5.3,28.6,.5),(2.7,.8,12),c1 if i%2 else c2,R=rx(.28),rd=.3);m.ell((-18.5+i*5.3,24.4,12.2),(2.6,2.3,.8),c1 if i%2 else c2)
    m.box((0,6,4),(18.5,6,6),'#a87848',rd=.4);
    for i in range(6): m.box((-15.5+i*6.2,6,10.1),(.4,5.6,.3),'#7a5434',w=1.5)
    R=random.Random(len(gen)+3)
    if gen=='fruta':
        for i,c in enumerate(('#e05038','#e8b030','#70b040')):
            for j in range(9): m.ell((-12+i*12+(j%3-1)*3.4,13.4+(j//6),1+(j//3)*3),1.9,c)
    elif gen=='pesos':
        for i in range(6): r=3.4-i*.38;m.con((-14+i*5.6,12,4),(-14+i*5.6,12+r*2,4),r,r*.8,'#c89838');m.ell((-14+i*5.6,13+r*2.2,4),r*.35,'#c89838')
    else:
        for i in range(7): m.cap((-15+i*5,12.6,1),(-15+i*5,12.6,8),1.9,1.9,('#5080c0','#c05890','#e0c060','#609860')[i%4])
    return m
def casa(w=34,d=24,h=26,tej='#b85840',par='#e4d4b0',mad='#6a4630',seed=1,cart=None,luz='#f8d070'):
    m=Mod();R=random.Random(seed);m.box((0,h/2,0),(w,h/2,d),par,rd=.3);m.box((0,2.4,0),(w+.8,2.4,d+.8),'#9a9490',rd=.6,na=.6,nf=.3)
    for x in(-w,-w*.36,w*.36,w): m.box((x,h/2,d),(1.4,h/2,1),mad,rd=.2)
    for y in(h*.52,h-1): m.box((0,y,d),(w,1.2,.9),mad,rd=.2)
    for sd in(-1,1): m.cap((sd*w*.97,h*.54,d+.3),(sd*w*.4,h*.95,d+.3),1,1,mad)
    # tejado a dos aguas con hiladas
    al=d*.86;n=8;an=math.atan2(al,d+5)
    m.box((0,h+al*.32,0),(w-1,al*.3,d*.25),par)
    for sd in(1,-1):
        for i in range(n):
            u=(i+.5)/n;y=h-3+al*u*1.08;z=sd*(d+6)*(1-u);m.box((0,y+1,z),(w+4,1.5,(d+6)/n*.78),tej,R=rx(sd*(an-.16)),rd=.6,na=.55,nf=.55)
            if sd==1:
                for q in range(int((w+3)*2/6.4)): x=-(w+3)+q*6.4+(i%2)*3.2;m.box((x,y+1.5,z+1.6),(.35,1.4,(d+6)/n*.6),tej,R=rx(sd*(an-.16)),w=.8)
    m.cap((-w-4,h-1+al*1.08,0),(w+4,h-1+al*1.08,0),2,2,tej,na=.4,nf=.6)
    # puerta y ventanas
    m.box((0,8.5,d+.8),(5.6,8.5,.8),'#7a4c30',rd=.6);m.box((0,8.5,d+.3),(7,10,.8),mad,rd=.5);
    for x in(-2.6,0,2.6): m.box((x,8.5,d+1.7),(.3,7.6,.2),'#50301e',w=1.8)
    m.ell((3.8,8.5,d+2),.8,'#e0b040',w=2)
    for x in(-w*.67,w*.67):
        for y in(9.5,): m.box((x,y,d+.6),(5,4.6,.9),mad,rd=.4);m.box((x,y,d+1.2),(3.8,3.5,.7),'*'+luz);m.box((x,y,d+2),(.4,3.5,.3),mad,w=1.8);m.box((x,y,d+2),(3.8,.4,.3),mad,w=1.8);m.box((x,y-5.4,d+2.6),(5.6,1.2,1.6),'#8a5c34');[m.ell((x-4+j*2,y-3.6,d+3),1.4,('#e06060','#f0d060','#58a050')[(j+seed)%3]) for j in range(5)]
    m.box((w*.6,h+al*.95,-d*.25),(3.4,8,3.4),'#98908c',rd=.4,na=.5,nf=.4);m.box((w*.6,h+al*.95+8,-d*.25),(4.2,1.2,4.2),'#706a6c',rd=.4)
    if cart: m.cap((w*.36,19,d+1),(w*.36,19,d+9),.7,.7,'#404048');m.box((w*.36,14.6,d+6),(.9,3.8,3.8),cart,rd=.4)
    return m
def torre(h=70,c='#a8a29c'):
    m=Mod();m.con((0,0,0),(0,h,0),20,18,c,na=.7,nf=.25)
    for j in range(int(h/9)):
        for i in range(9): a=(i+.5*(j%2))*PI/4.5;m.box((19.4*math.sin(a),4+j*9,19.4*math.cos(a)),(5.4,3.4,1),c,R=ry(a),rd=.8)
    m.con((0,h,0),(0,h+4,0),22,22,c)
    for i in range(10): a=i*PI/5;m.box((20*math.sin(a),h+8,20*math.cos(a)),(3.6,4.4,2.6),c,R=ry(a),rd=.5)
    m.box((0,h*.55,18.6),(2.2,6,1.6),'#302838',rd=1);m.con((0,h+4,0),(0,h+4.5,0),18,18,'#605a5c')
    m.box((0,h*.82,20.5),(7,9,.6),'#e8e4dc');m.tor((0,h*.84,21.4),3.4,.8,'#d0a030',w=2);return m
def balanza():
    m=Mod();O='#d0a038';P='#c8c4cc'
    for i,r in enumerate((34,29,24)): m.con((0,i*4,0),(0,i*4+4,0),r,r-1,P,na=.4,nf=.2)
    m.con((0,12,0),(0,18,0),9,6,O);m.con((0,18,0),(0,74,0),3.6,2.6,O);
    for y in(28,46,66): m.tor((0,y,0),3.6,1.2,'#f0d070',R=rx(PI/2))
    m.ell((0,79,0),5.4,O);m.con((0,83,0),(0,94,0),2,.2,O);m.cap((-38,74,0),(38,80,0),2.2,2.2,O);m.con((0,60,3),(0,76,3),.6,1.6,'#c04038',w=2)
    for sd,y in((-1,74),(1,80)):
        yb=22 if sd<0 else 34
        for x,z in((-11,0),(11,0),(0,11),(0,-11)): m.cap((sd*38,y,0),(sd*38+x,yb+3,z),.55,.55,'#e0c070')
        m.con((sd*38,yb-1,0),(sd*38,yb+3,0),9,15,O);m.con((sd*38,yb+2.6,0),(sd*38,yb+3.1,0),13.4,13.4,'#806028')
    return m
def menhir():# piedra con agujero: descanso y guardado
    m=Mod();c='#8a90a0';m.tor((0,15,0),8,4.4,c,ex=1.5,na=.9,nf=.3);m.box((0,3,0),(9,3.4,5),c,rd=1.5,na=.8,nf=.3)
    for i in range(6): a=.5+i*.45;m.ell((8*math.cos(a),15+8*math.sin(a),4.6),.8,'*#70d8e0',w=2)
    m.ell((-5,3,4),(4,2.4,2),'#5a9048',na=.6,nf=.6);return m
def pilar(c='#8c96a4'):# se arrastra con Arraigo
    m=Mod();m.box((0,3,0),(7.4,3,7.4),c,rd=.9);m.con((0,5,0),(0,19,0),6,5.4,c,na=.5,nf=.3);m.box((0,21,0),(7.2,2.8,7.2),c,rd=.9);m.tor((0,13,5),2.7,.8,'#e08040',w=2);return m
def columna(rota=0,c='#b0a8b4'):
    m=Mod();h=[52,24][rota];m.box((0,3,0),(9,3,9),c,rd=.8);m.con((0,6,0),(0,h,0),6.2,5.4,c)
    for i in range(10): a=i*PI/5;m.cap((6*math.sin(a),7,6*math.cos(a)),(5.3*math.sin(a),h-1,5.3*math.cos(a)),1.1,1,c)
    if rota: m.box((1,h,0),(5,2.4,5),c,R=rz(.4)@rx(.3),rd=.5,na=1.4,nf=.4)
    else: m.box((0,h+3,0),(8.6,3,8.6),c,rd=.8)
    m.ell((-4,5,6),(5,3,3),'#5a9048',na=.7,nf=.6);return m
def pecio():
    m=Mod();W1='#8a6040';W2='#a87850';R=rz(-.12)@ry(.2)
    for i in range(13):
        q=(i-6)/6;ra=20*math.sqrt(max(.04,1-abs(q)**2.6*.86));p=R@V(q*52,8,0)
        if i in(8,): continue
        m.tor(p,ra,1.8,W1 if i%2 else W2,R=R@ry(PI/2),ex=2.6 if i not in(3,9) else .6,na=.6,nf=.4)
    m.ell(R@V(0,6,0),(50,15,15),'#3a2830',R=R)
    m.cap(R@V(-52,18,0),R@V(-76,34,4),2.4,1,W1);b=R@V(10,20,0);m.cap(b,b+V(14,44,-4),2.6,1.8,W1);m.cap(b+V(2,34,0),b+V(24,28,3),1.2,1.2,W2)
    for i in range(4): m.con(b+V(4+i*5,33-i*1.5,1),b+V(4+i*5.4,14+(i%2)*6,2),3,2.2,'#d8d0b8',g='v',k=2)
    m.ell(V(0,0,14),(56,3,12),'#e0c890',g='a',k=2,na=.8,nf=.2);return m
def barca():
    m=Mod();m.ell((0,2,0),(24,11,10),'#4c86a4',g='b',na=.3,nf=.4)
    for q in(-1,0,1): m.cad([V(-22,3+(q==0)*2,q*7),V(-10,9+(q==0)*3.4,q*6),V(10,9+(q==0)*3.4,q*6),V(22,3+(q==0)*2,q*7)],[.7+.5*(q==0)]*4,'#e8e0c8' if q else '#a87848')
    for i in range(5): m.tor((-16+i*8,1,0),10.2-abs(i-2)*1.2,.4,'#356880',R=ry(PI/2))
    return m
def matojo(c='#6cb044',n=9,s=3,f=None):
    m=Mod();R=random.Random(s)
    for i in range(n): x=R.uniform(-5,5);z=R.uniform(-2.5,2.5);h=R.uniform(5,9.5);m.cap((x*.6,0,z),(x*1.2+R.uniform(-1,1),h,z),1.1,.35,c)
    if f:
        for i in range(4): x=R.uniform(-5,5);z=R.uniform(-1,3);h=R.uniform(7,11);m.cap((x*.7,0,z),(x,h,z),.5,.4,c);[m.ell((x+1.3*math.cos(a*1.57),h+1.3*math.sin(a*1.57),z+.6),1,f,w=2) for a in range(4)];m.ell((x,h,z+1),.9,'#f8e070',w=3)
    return m
def concha():
    m=Mod()
    for i in range(5): a=-.9+i*.45;m.cap((0,.6,2),(3.4*math.sin(a),1.4,2-3.4*math.cos(a)),.6,1.1,'#f0b0a0',g='c',k=.4)
    m.ell((7,1,-1),(1.6,1,1.2),'#e8e0d8');return m
def chabola():
    m=Mod();m.box((0,13,0),(24,13,17),'#a08464',rd=.5,na=.8,nf=.25)
    for i in range(12): m.box((-22+i*4,13,17.3),(.3,12.6,.3),'#5e4838',w=1.6)
    for sd in(1,-1):
        for i in range(6): u=(i+.5)/6;m.box((0,25+u*13,sd*20*(1-u)),(27+(i%2)*1.4,1.3,2.9),('#6888a0','#7898a8')[i%2],R=rx(sd*.5),rd=.4,na=.7,nf=.4)
    m.box((3,9,17.8),(5,9,.8),'#486878',rd=.4);m.box((-13,13,17.8),(4,3.6,.8),'*#f8d070');m.box((-13,13,18.6),(.4,3.6,.3),'#5e4838',w=2);m.box((-13,13,18.6),(4,.4,.3),'#5e4838',w=2)
    m.tor((14,14,18.2),4,1.4,'#e07050');
    for i in range(4): m.cap((-22+i*3,24,18),(-22+i*3,15+i%2*3,19),.35,.35,'#d8c8a0',w=1.6);m.ell((-22+i*3,14+i%2*3,19),(1.2,2.2,.8),'#98b0b8',w=1.6)
    m.cap((20,26,-6),(20,46,-6),1,.8,'#7a5434');m.box((24,42,-6),(4.4,3,.4),'#d85048',na=.5,nf=.3);return m
def lapida(k=0):
    m=Mod();c='#8890a8'
    if k==0: m.box((0,7,0),(5,7,2),c,rd=2,na=.5,nf=.4);m.box((0,8,2.1),(2.6,.5,.4),'#404868',w=2);m.box((0,10,2.1),(.5,2.6,.4),'#404868',w=2)
    else: m.box((0,2,0),(6,2,3),c,rd=.6);m.cap((0,3,0),(0,17,0),1.8,1.4,c);m.cap((-5,12,0),(5,12,0),1.5,1.5,c)
    m.ell((-3,1.4,2),(4,1.8,2),'#487858',na=.5,nf=.6);return m
def cama(c='#5878a8'):
    m=Mod();m.box((0,4,0),(8.6,2.6,16),'#8a5c34',rd=.5);m.box((0,7,0),(7.8,2.4,15),'#f0e8d8',rd=1.6);m.box((0,7.8,4),(8.2,2.4,11.4),c,rd=1.6);m.box((0,10,-11),(5.4,1.8,3),'#ffffff',rd=1.5);m.box((0,9,-16),(8.8,8,1.2),'#8a5c34',rd=.6);return m
def mesa(r=10,cosas=1,mat='#a87040'):
    m=Mod();m.con((0,0,0),(0,10,0),2.2,1.8,'#7a4c30');m.con((0,0,0),(0,1.4,0),5.4,3,'#7a4c30');m.con((0,10,0),(0,12,0),r,r,mat);
    if cosas:
        m.con((-3,12,2),(-3,16,2),1.6,1.7,'#e0b050');m.ell((-3,16.3,2),(1.8,.9,1.8),'#fff8e8');m.con((4,12,-1),(4,17,-1),1.4,1.2,'#508050');m.cap((4,17,-1),(4,19.6,-1),.6,.6,'#508050');m.con((3,12,4),(3,12.5,4),2.6,2.8,'#d8d0c8')
    return m
def taburete():
    m=Mod()
    for i in range(3): a=i*2.1+.5;m.cap((3.8*math.sin(a),0,3.8*math.cos(a)),(2.6*math.sin(a),6.6,2.6*math.cos(a)),.8,.8,'#7a4c30')
    m.con((0,6.4,0),(0,8,0),4.4,4.4,'#b07a48');return m
def barra():
    m=Mod();m.box((0,8,0),(40,8,6),'#8a5838',rd=.4);m.box((0,16.6,0),(42,1.2,7.6),'#c08850',rd=.5)
    for i in range(8): m.box((-35+i*10,8,6.2),(3.6,5.6,.4),'#6a4028',rd=.4)
    for x,c in((-30,'#e0b050'),(-12,'#d8d0c8'),(16,'#e0b050'),(22,'#e0b050')): m.con((x,17.6,1),(x,21.4,1),1.5,1.7,c);m.ell((x,21.6,1),(1.7,.8,1.7),'#fff8e8')
    return m
def estante(k=0):
    m=Mod();m.box((0,18,0),(16,18,4),'#6a4630',rd=.4);R=random.Random(k)
    for j in range(3):
        m.box((0,6+j*11,3),(14.4,4.6,2),'#3a2420');m.box((0,1+j*11,4.4),(15,.8,1.4),'#8a5c38')
        x=-13
        while x<12.5:
            w=R.uniform(1,1.9);c=R.choice(('#b04840','#4870a0','#58905c','#c89840','#786090','#d8d0c0'))
            if k==9: m.con((x+w,2+j*11,4.6),(x+w,6+j*11,4.6),w*.9,w*.8,c);m.cap((x+w,6+j*11,4.6),(x+w,8.4+j*11,4.6),w*.4,w*.35,c)
            else: h=R.uniform(3,4.2);m.box((x+w,2+j*11+h,4.8),(w*.9,h,1.4),c,rd=.2)
            x+=w*2+.3
    return m
def reja():
    m=Mod();M='#707890';m.box((0,1,0),(16,1,1.4),M);m.box((0,27,0),(16,1.2,1.6),M)
    for i in range(7): m.cap((-13.5+i*4.5,1,0),(-13.5+i*4.5,27,0),.85,.85,M,w=1.5)
    m.box((0,14,0),(15,1,1.1),M);return m
def cofre(ab=0):
    m=Mod();W1='#a86c3c';O='#d8a838';m.box((0,4,0),(7.4,4,5),W1,rd=.5);m.box((0,4,0),(1.3,4.3,5.4),O,rd=.3,w=1.3)
    if ab: m.box((0,11,-5.4),(7.4,4,1.6),W1,R=rx(-.3),rd=.8);m.box((0,7.6,0),(6.2,.5,3.8),'#302028')
    else: m.cap((-3.8,7.8,0),(3.8,7.8,0),4.8,4.8,W1);m.con((-7.4,7.8,0),(7.4,7.8,0),5,5,W1);m.con((-1.3,7.8,0),(1.3,7.8,0),5.4,5.4,O,w=1.3);m.box((0,6.8,5.4),(1.7,2,.6),'#f0d880',w=1.6)
    return m
def seta(c='#c85870'):
    m=Mod();m.con((0,0,0),(0,7,0),2.4,1.8,'#f0e4d0');m.ell((0,8,0),(6.4,4.2,6.4),c)
    for x,y,z in((-3,10.6,3),(2.5,11,2),(4.4,8.6,3.4),(-.5,9.6,5.4)): m.ell((x,y,z),1.1,'#fff0e0',w=2)
    return m
def nasa():
    m=Mod();m.con((0,2,0),(0,10,0),7,4.6,'#b89860')
    for y in(3,6,9): m.tor((0,y,0),7.3-y*.27,.7,'#8a6838',R=rx(PI/2))
    return m
def ancla():
    m=Mod();c='#586478';R=rz(.5);T=lambda x,y:R@V(x,y,0)+V(0,1,0);m.cap(T(0,3),T(0,24),1.8,1.5,c);m.tor(T(0,27),2.8,1,c);m.cap(T(-6,20),T(6,20),1.3,1.3,c);m.cad([T(-10,10),T(-7,4),T(0,2),T(7,4),T(10,10)],[1,1.8,2.2,1.8,1],c,k=1);m.ell((0,0,3),(11,2.4,6),'#e0c890',na=.6,nf=.4);return m
def arco():# el Canto: gran anillo de piedra
    m=Mod();c='#98a0b0'
    for i in range(18):
        a=-.62+i*(PI+1.24)/17;p=V(38*math.cos(a),46+38*math.sin(a),0);m.box(p,(7.4,5,8),c,R=rz(a),rd=1.3,na=.8,nf=.25)
        if i%2: m.ell(p+V(0,0,8),1.9,'*#70d8e0',w=1.6)
    for x in(-34,34): m.box((x*1.04,8,0),(12,8,11),c,rd=1.6,na=.8,nf=.25);m.ell((x,2,10),(9,3,4),'#5a9048',na=.7,nf=.5)
    m.ell((-22,79,3),(12,4,7),'#5a9048',na=.9,nf=.4);return m
def silla_t(): # silla de plástico de terraza
    m=Mod();c='#e8e8f0'
    for x in(-3.6,3.6):
        for z in(-3,3): m.cap((x,0,z),(x*.9,7,z),.7,.7,c)
    m.box((0,7.4,0),(4.6,.8,4.2),c,rd=.5);m.box((0,13,-4),(4.6,4.6,.7),c,R=rx(-.15),rd=1);[m.box((x,13,-3.2),(.4,3,.3),'#9898b0',w=2) for x in(-2,0,2)];return m
def deposito():
    m=Mod()
    for x in(-10,10):
        for z in(-8,8): m.cap((x,0,z),(x,14,z),1.2,1.2,'#505870')
    m.con((0,14,0),(0,36,0),14,14,'#8898a8');m.con((0,36,0),(0,42,0),14.6,2,'#707f90');[m.tor((0,y,0),14,.7,'#606f80',R=rx(PI/2)) for y in(18,25,32)];return m
def antena():
    m=Mod();m.cap((0,0,0),(0,40,0),.9,.7,'#8088a0')
    for i in range(5): m.cap((-9+i,38-i*4,0),(9-i,38-i*4,0),.5,.5,'#a0a8c0',w=1.5)
    return m
def maceta():
    m=Mod();m.con((0,0,0),(0,7,0),4,5.4,'#c06840');copa(m,(0,12,0),6.6,'#4c9048',9,5,na=.8,nf=.6);return m
def reloj_pesas():
    m=Mod();m.con((0,0,0),(0,10,0),9,7.4,'#505a70');m.tor((0,1.4,0),8.8,1,'#c89030',R=rx(PI/2));m.con((0,10,0),(0,12,0),3,3,'#c89030');m.tor((0,15,0),3.4,1.1,'#c89030');m.box((0,5,8),(3,2.4,.8),'#e8d8a0',R=rx(-.15));return m
def altar():
    m=Mod();c='#a8a8bc'
    for i,r in enumerate((26,21)): m.con((0,i*3.4,0),(0,i*3.4+3.4,0),r,r-.8,c,na=.4,nf=.25)
    m.con((0,7,0),(0,17,0),6,8.6,c);
    for i in range(20): a=i*PI/10;m.box((7*math.sin(a),28+7*math.cos(a),0),(1.6,3.6,1),'#d8a838',R=rz(-a),rd=.1,g='d',k=.3)
    m.tor((0,28,0),10.6,1,'#e8c050',ex=1.2);m.tor((0,28,0),3.6,.8,'#e8c050',ex=1.2);return m
P={
'matojo':(matojo(),None,(6,2)),'matojon':(matojo('#3c8a78',9,5),None,(6,2)),'flor':(matojo('#5aa040',5,7,'#f07890'),None,(6,2)),'concha':(concha(),None,None),
'roble':(roble(1),(-7,-6,7,3),(15,5)),'roble2':(roble(7,'#6aa83c',.92),(-7,-6,7,3),(15,5)),'robleo':(roble(3,'#c87838'),(-7,-6,7,3),(15,5)),'roblen':(roble(5,'#2f6c62',1.05),(-7,-6,7,3),(15,5)),'pino':(pino(),(-7,-5,7,3),(12,4)),'pinon':(pino('#24526a',1.12),(-7,-5,7,3),(12,4)),'seco':(seco(),(-6,-5,6,3),(10,3)),
'mata':(mata(),(-7,-5,7,4),(9,3)),'mataf':(mata(f='#f06888',seed=4),(-7,-5,7,4),(9,3)),'matan':(mata('#35705c',f='*#90e0f0',seed=6),(-7,-5,7,4),(9,3)),'matas':(mata('#9aa858',seed=8),(-7,-5,7,4),(9,3)),
'roca':(roca(9,1),(-9,-6,9,4),(11,4)),'rocag':(roca(15,3),(-15,-10,15,6),(17,6)),'rocam':(roca(10,5,'#7c8494','#4a8858'),(-10,-6,10,4),(12,4)),'rocan':(roca(8,9,'#707890'),(-8,-6,8,4),(9,3)),
'palma':(palma(),(-5,-4,5,3),(8,3)),'barril':(barril(),(-7,-6,7,4),(8,3)),'caja':(caja(),(-8,-7,8,4),(9,3)),'saco':(saco(),(-6,-5,6,3),(7,3)),'cartel':(cartel(),(-7,-4,7,3),(5,2)),'farola':(farola(),(-3,-3,3,2),(4,2)),'brasero':(brasero(),(-6,-5,6,3),(7,3)),'pozo':(pozo(),(-14,-9,14,7),(16,7)),
'puestof':(puesto(),(-20,-8,20,7),(22,7)),'puestop':(puesto('#4878b0','#e8e0d0','pesos'),(-20,-8,20,7),(22,7)),'puestot':(puesto('#58905c','#f0e0a0','tela'),(-20,-8,20,7),(22,7)),
'casa1':(casa(),(-35,-22,35,13),None),'casa2':(casa(30,22,30,'#5878a0','#dcd0c0','#54404c',2),(-31,-20,31,12),None),'casa3':(casa(38,24,28,'#6a8850','#ecdcb8','#6a4630',3),(-39,-22,39,13),None),'taberna':(casa(40,25,30,'#8a4a68','#d8b888','#503430',4,cart='#e0b040'),(-41,-22,41,14),None),
'torre':(torre(),(-20,-12,20,11),None),'balanza':(balanza(),(-34,-19,34,19),None),'menhir':(menhir(),(-9,-5,9,4),(11,4)),'pilar':(pilar(),(-8,-7,8,5),(9,4)),'columna':(columna(),(-8,-6,8,5),(10,4)),'columnar':(columna(1),(-8,-6,8,5),(10,4)),
'pecio':(pecio(),(-52,-12,50,8),None),'barca':(barca(),(-20,-7,20,6),(20,5)),'chabola':(chabola(),(-25,-14,25,10),None),'lapida':(lapida(),(-6,-3,6,3),(6,2)),'lapida2':(lapida(1),(-6,-3,6,3),(6,2)),
'cama':(cama(),(-9,-12,9,10),None),'camav':(cama('#a04848'),(-9,-12,9,10),None),'mesa':(mesa(),(-10,-7,10,6),(10,5)),'mesap':(mesa(9,1,'#e8e8f0'),(-9,-6,9,5),(9,4)),'taburete':(taburete(),(-4,-4,4,2),(5,2)),'barra':(barra(),(-42,-5,42,5),None),'estante':(estante(1),(-16,-5,16,4),None),'botellas':(estante(9),(-16,-5,16,4),None),
'reja':(reja(),(-16,-3,16,2),None),'cofre':(cofre(),(-8,-5,8,4),(9,3)),'cofrea':(cofre(1),(-8,-5,8,4),(9,3)),'seta':(seta(),(-4,-3,4,2),(6,2)),'setaa':(seta('*#58b8d8'),(-4,-3,4,2),(6,2)),'nasa':(nasa(),(-7,-5,7,4),(8,3)),'ancla':(ancla(),(-9,-4,9,3),None),'arco':(arco(),(-48,-6,48,6),None),
'silla':(silla_t(),(-4,-4,4,2),(5,2)),'deposito':(deposito(),(-14,-9,14,7),(15,6)),'antena':(antena(),(-2,-2,2,2),(3,1)),'maceta':(maceta(),(-5,-4,5,3),(6,2)),'pesa':(reloj_pesas(),(-9,-6,9,5),(10,4)),'altar':(altar(),(-26,-15,26,14),None)}
def hornea_deco():
    L=Lote();ks=list(P)
    for k in ks: L.pon(P[k][0],200,170,100,140,1,.62,0,linea=2.2,tram=.3,ss=4)
    out={}
    for k,im in zip(ks,L.cuece()):
        S=np.zeros_like(im);sh=P[k][2]
        if sh:
            yy,xx=np.mgrid[0:170,0:200];e=((xx-99.5-1)/(sh[0]+1))**2+((yy-141)/(sh[1]+1.2))**2<1;S[e]=(20,16,48,96)
        a=im[...,3]>0;S[a]=im[a];ys,xs=np.where(S[...,3]>0);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        out[k]=(S[y0:y1,x0:x1],100-x0,140-y0,P[k][1])
    return out
if __name__=='__main__':
    o=hornea_deco();W=1000;S=Image.new('RGB',(W,900),(110,160,90));x=y=h=0
    for k,(im,ax,ay,f) in o.items():
        I=Image.fromarray(im)
        if x+I.width>W: x=0;y+=h+4;h=0
        S.paste(I,(x,y),I);x+=I.width+4;h=max(h,I.height)
    S.crop((0,0,W,y+h)).resize((W*2,(y+h)*2),0).save('shots/deco.png')
