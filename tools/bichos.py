from gente import *
S=math.sin;PI=math.pi
def onda(t,f=0): return S(2*PI*t+f)
# cada bicho: f(t fase 0..1, a ataque 0..1, g golpe 0/1)->Mod
def ojo(m,c,r,iris='#d02828',blanco='#f8f0d8'):
    m.ell(c,r,blanco,w=1.3);m.ell(V(*c)+V(0,-.05*r,r*.62),r*.55,iris,w=1.6);m.ell(V(*c)+V(0,-.05*r,r*.98),r*.26,NEGRO,w=2)
def cangrejo(t,a,g):
    m=Mod();y=8+onda(t)*.7-g*2;C='#d85838'
    m.ell((0,y,0),(12,6.4,9),C,g='c',k=2);m.ell((0,y-2.5,1.5),(10,4,8),'#f0b088')
    for x,z,h in((-5,-1,6),(1,-2,8),(6,-1,5)): m.con((x,y+4,z),(x*1.1,y+4+h,z),4.2,1,'#a8a090',na=.5,nf=.6)
    for sd in(-1,1):
        m.cap((sd*3.5,y+3,7),(sd*4,y+7.5,8.5),.8,.8,C);ojo(m,(sd*4,y+8.6,9),2)
        for i in range(3):
            q=S(2*PI*t+i)*.8;m.cad([V(sd*9,y-2,3-i*4),V(sd*(15+i),y+1+q,3-i*4.5),V(sd*(18+i),.8,3-i*5)],[1.6,1.3,.5],C)
        L=a if sd<0 else a*.4;h=V(sd*(15-6*L),y+5+7*L+onda(t,sd),8+9*L)
        m.cad([V(sd*10,y,6),V(sd*16,y+1,8),h],[1.8,1.8,2],C);m.ell(h+V(0,3,1),(3.6,4.6,3),'#e87048',R=rz(sd*.3));m.con(h+V(sd*1.6,6,1),h+V(sd*.6,13,2),2.2,.3,'#e87048');m.con(h+V(-sd*1.9,6,1),h+V(-sd*1.6,11,2),1.7,.3,'#f0b088')
    return m
def gaviota(t,a,g):
    m=Mod();y=27+onda(t)*2.2-g*3-a*7;w=S(2*PI*t);B='#d8dce8';G='#58688c';z=a*10
    m.ell((0,y,z),(5.4,6,8),B,R=rx(-.5+a*.6),g='c',k=3);H=V(0,y+8,z+6);m.ell(H,(4.6,4.8,4.8),B,g='c',k=3)
    m.con(H+V(0,0,3.5),H+V(0,-2.5,11),2.2,.4,'#e8a030');m.con(H+V(0,-2,3),H+V(0,-4.5-a*2,8),1.5,.3,'#c87020')
    for sd in(-1,1):
        m.ell(H+V(sd*2.6,1.2,3),1.3,'#f0e060',w=1.4);m.ell(H+V(sd*2.8,1.1,4.1),.7,NEGRO,w=2);m.cap(H+V(sd*1.4,3,4),H+V(sd*4.4,3.4,2.4),.6,.6,G,w=1.5)
        for i in range(3): m.con(H+V(sd*.5*i,4,-1-i),H+V(sd*1.5*i,8+i,-5-i),1.2,.2,G)
        e=V(sd*13,y+4+w*7,z-2);p=V(sd*27,y+3+w*13,z-6);s=V(sd*4,y+3,z)
        m.cad([s,e,p],[2.6,2.2,.8],B,g='a%d'%sd,k=1)
        for i in range(7):
            u=i/6;q=s+(e-s)*u*2 if u<.5 else e+(p-e)*(u-.5)*2;m.con(q,q+V(sd*(1+u*4),-8+u*1.5,-5),1.9,.4,G if i>2 else B,g='a%d'%sd,k=.8)
        m.cap((sd*2,y-5,z),(sd*2.4,y-10,z+1),.7,.6,'#e8a030');m.ell((sd*2.4,y-10.4,z+2),(1.8,.6,2),'#e8a030')
    for i in(-1,0,1): m.con((i*1.5,y-2,z-6),(i*4,y-7,z-15),2,.6,G)
    return m
def mascaron(t,a,g):
    m=Mod();y=13+onda(t)*.8-g*2;C='#b84848';W='#8a5c38';W2='#a8764a';sw=onda(t)*.04
    R=rz(.22+sw)@rx(-.25);o=V(6,y+15,-14)
    for i in range(9):
        q=(i-4)/4;ra=17*math.sqrt(max(.05,1-q*q*.72))
        m.tor(o+R@V(q*22,0,0),ra,2.7,W if i%2 else W2,R=R@ry(PI/2),ex=1.2,na=.35,nf=.5)
    m.ell(o,(21,13,14),'#4a3028',R=R);m.box(o+R@V(0,13,0),(24,1.2,11),W2,R=R,rd=.6);
    for i in range(6): m.box(o+R@V(-20+i*8,16.5,10),(.8,3.5,.8),W,R=R);
    m.box(o+R@V(0,20,10),(22,.8,.9),W2,R=R)
    mt=o+R@V(5,14,-2);tp=mt+R@V(0,34,0);m.cap(mt,tp,1.9,1.2,W);m.cap(tp+R@V(-13,-7,0),tp+R@V(13,-7,0),.9,.9,W2)
    for i in range(5): u=-10+i*5;m.con(tp+R@V(u,-8,0),tp+R@V(u+onda(t,i)*2,-20-(i*7%5),2),2.9,2.2,'#c8c0a0',g='vela',k=2)
    # figura de proa
    f=o+R@V(-25,2,6);m.cap(f,f+V(-7,11,8),4.4,3.6,'#d8a860',g='fp',k=2);h=f+V(-9,18,10);m.ell(h,(4.4,5.2,4.6),'#e0b878');m.ell(h+V(0,1.6,-1.2),(5,5,4.6),'#a86830');
    for sd in(-1,1): m.cad([h+V(sd*4,1,0),h+V(sd*5.4,-6,-1),h+V(sd*4,-13,-2)],[1.8,1.8,.7],'#a86830');m.ell(h+V(sd*1.8,0,4.4),.8,NEGRO,w=2)
    m.cap(f+V(-7,10,8),f+V(-12,3,14),1.4,1.2,'#e0b878')
    # cangrejo
    m.ell((-2,y,8),(15,9,11),C,g='c',k=2);m.ell((-2,y-4,11),(11,5,8),'#e8a888')
    for sd in(-1,1):
        m.cad([V(-2+sd*4,y+6,15),V(-2+sd*6,y+14+onda(t,sd),18)],[1.2,1.2],C);ojo(m,(-2+sd*6,y+16.5+onda(t,sd),18.5),3.1,'#e8b020')
        for i in range(3): m.cad([V(-2+sd*11,y-3,8-i*5),V(-2+sd*(21+i*2),y+3+S(2*PI*t+i),8-i*6),V(-2+sd*(26+i*3),1,9-i*7)],[2.6,2.2,.8],C)
        for i in range(2): m.cad([V(-2+sd*(1.6+i*2),y-1,18),V(-2+sd*(2+i*2.4),y-6+onda(t,i),20)],[.9,.4],'#e8a888')
        L=a if sd<0 else a*.3;gr=1.35 if sd<0 else .95;q=V(-2+sd*(25-8*L),y+8+14*L+onda(t,sd),16+14*L)
        m.cad([V(-2+sd*13,y,12),V(-2+sd*24,y-1,14),q],[3,3,3.4],C);m.ell(q+V(0,5,1)*gr,V(6.4,8,5)*gr,'#cc5850',R=rz(sd*.25));m.con(q+V(sd*3,10,1)*gr,q+V(sd*.5,24,3)*gr,4*gr,.5,'#cc5850');m.con(q+V(-sd*3.5,9,1)*gr,q+V(-sd*3,19,3)*gr,3*gr,.5,'#e8a888')
    return m
def rata(t,a,g):
    m=Mod();y=9+onda(t)*.5-g*1.5;F='#786878';z=a*9
    m.ell((0,y,-4+z),(7.6,7.4,10),F,g='c',k=3,na=.5,nf=.7);H=V(0,y+3+a*2,9+z);m.ell(H,(5.4,5,6),F,g='c',k=3);m.con(H+V(0,-1,3),H+V(0,-2.4,10),3.4,1.1,F,g='c',k=2);m.ell(H+V(0,-2,10.6),1.2,'#e88898',w=1.4)
    for sd in(-1,1):
        m.ell(H+V(sd*5,5,-1),(3.6,3.8,1.2),F,R=ry(sd*.4));m.ell(H+V(sd*5,5,.2),(2.4,2.6,.9),'#e0a0a0',R=ry(sd*.4),w=1.3);m.ell(H+V(sd*2.9,1.3,5),1.25,'*#f05030',w=2);m.con(H+V(sd*.8,-3,8.6),H+V(sd*.8,-6.5,8.8),.7,.3,'#f8f0d0',w=2)
        m.cad([V(sd*5,y-4,4+z),V(sd*6.5,1,8+z+a*3)],[2.3,1.3],F);m.cad([V(sd*6,y-3,-8+z),V(sd*8,1,-5+z)],[3,1.5],F)
    m.cad([V(0,y,-13+z),V(6,y+2,-18),V(11,y+9+onda(t)*2,-18),V(9,y+16+onda(t,1)*2,-17)],[1.6,1.3,1,.4],'#e0a0a0')
    m.con((0,y+5,-4+z),(0,y+14,-4+z),6,4.6,'#c89838');m.con((0,y+14,-4+z),(0,y+15.5,-4+z),5.6,5.2,'#e0b850');m.tor((0,y+18,-4+z),2.4,.9,'#c89838');m.box((0,y+9.5,1.2+z),(2.2,2,.4),NEGRO,R=rx(-.15))
    return m
def tocon(t,a,g):
    m=Mod();q=onda(t)*.05+a*.25;R=rx(q*.8)@rz(onda(t)*.04-g*.15);T=lambda x,y,z:R@V(x,y,z);B='#7a5438'
    m.con(T(0,2,0),T(0,25,0),11,8.4,B,g='c',k=2,na=1.0,nf=.45);m.con(T(0,25,0),T(0,26,0),7.6,7.2,'#e0b880');m.tor(T(0,25.8,0),4,.5,'#a87848',R=R@rx(PI/2))
    for i in range(6): an=i*PI/3+.3;m.cad([V(8*S(an),4,8*math.cos(an)),V(15*S(an),2,14*math.cos(an)),V(20*S(an),.8,18*math.cos(an))],[3.6,2.4,.7],B,g='c',k=2)
    for sd in(-1,1):
        m.ell(T(sd*3.8,16,8.2),(2.6,2.2,2),'#201418',R=R@rz(sd*.5),w=1.6);m.ell(T(sd*3.6,16,9.6),1.1,'*#b0f050',w=2.4)
        h=T(sd*(20-4*a),20+12*a+onda(t,sd)*1.5,4+14*a);m.cad([T(sd*8,17,0),T(sd*15,13,3),h],[2.6,2.2,2],B,na=.4,nf=.6)
        for j in(-1,0,1): m.con(h,h+V(sd*2+j*3,6-abs(j),3),1.3,.2,B)
        m.ell(h+V(sd*1,3,-1),(3.6,3,3),'#5a9040',na=.8,nf=.6)
    m.ell(T(0,9.5,9.8),(4.4,2.4+a*1.6,2),'#201418',w=1.5)
    for x in(-2.2,0,2.2): m.con(T(x,11.4+a,11),T(x,9.4+a,11.4),.8,.1,'#f0e0b0',w=2)
    for x,y,z,r in((6,26,2,3.2),(-7,14,6,2.2),(-4,27,-3,2.4)): m.cap(T(x,y,z),T(x,y+r*1.3,z),r*.35,r*.35,'#f0e8d0');m.ell(T(x,y+r*1.4,z),(r*1.2,r*.7,r*1.2),'#c84870',R=R)
    return m
def fatuo(t,a,g):
    m=Mod();y=22+onda(t)*2.4-g*3;s=onda(t)*1.5;M='#48506c'
    m.con((s,y-9,0),(s,y-7,0),7,7.4,M);m.con((s,y+8,0),(s,y+13,0),8,2.6,M);m.tor((s,y+16,0),2.6,.7,M)
    for i in range(6): an=i*PI/3+.5;m.cap((s+6.6*S(an),y-8,6.6*math.cos(an)),(s+6.6*S(an),y+8,6.6*math.cos(an)),.65,.65,M,w=1.2)
    m.ell((s,y-1,0),(5.2,6,5.2),'*#58c8f0',g='f',k=2);m.con((s,y+2,0),(s+S(2*PI*t)*1.5,y+9,0),3.6,.4,'*#a8f0f8',g='f',k=2)
    for sd in(-1,1): m.ell((s+sd*2.2,y+.4,5),(1.1,2,.9),'#183058',w=2.6)
    m.ell((s,y-3.6,5),(1.6,1+a*2,.9),'#183058',w=2.2)
    for sd in(-1,1):
        p=[V(s+sd*7,y-4,0),V(s+sd*(14-3*a),y-6+onda(t,sd)*2,3+8*a),V(s+sd*(17-7*a),y+2+onda(t,sd)*3,5+14*a)];m.cad(p,[1.6,2,2.4],'*#78d8f0',k=1);
        for j in(-1,0,1): m.con(p[2],p[2]+V(j*2.4,5,2),1.1,.2,'*#78d8f0')
    for i in range(4): m.con((s+(i-1.5)*3,y-9,0),(s+(i-1.5)*3.6+onda(t,i)*2,y-19-(i%2)*4,0),2.4,.3,'*#58b8e8',g='c',k=1.5)
    return m
def ciervo(t,a,g):
    m=Mod();y=36+onda(t)*.8-g*2;F='#4a5878';L='*#a8e8f8';z=a*8
    m.ell((3,y,-9),(11,12,18),F,R=ry(.35),g='c',k=5,na=.7,nf=.4);m.ell((0,y+2,3+z*.4),(10.5,13,10),F,g='c',k=5,na=.7,nf=.4)
    for i in range(4): m.cap((-6+i*4,y+7,12.3+z*.4),(-5+i*3.4,y-7,11.5+z*.4),1,.6,'#c8d0dc',w=1.4)
    m.ell((0,y,9.6+z*.4),(5.5,7,4),L,w=1.1)
    for x,zz,f in((-6.5,7,0),(6.5,6,1),(-1,-20,2),(13,-19,3)):
        l=S(a*PI)*9 if f==0 else 0;m.cad([V(x,y-8,zz),V(x*1.1,18+l,zz+2+l*.6),V(x*1.05,7+l,zz-1+l),V(x*1.1,1.5+l,zz+1+l)],[4.6,2.6,1.9,2],F,k=1.5);m.con((x*1.1,0+l,zz+1.5+l),(x*1.1,4+l,zz+1+l),2.6,1.9,'#b8c8d8')
    n=V(-2,y+24-a*10,14+z);m.cad([V(0,y+8,6),V(-1,y+17-a*6,11+z*.6),n],[8,5.6,4.4],F,g='c',k=4,na=.6,nf=.5)
    m.con(n+V(0,1,2),n+V(-1,-5,13),4.4,2.2,'#d8e0e8',g='k',k=2);m.ell(n+V(-1,-5,13),(2.2,1.6,1.8),'#303850',w=1.5)
    for sd in(-1,1):
        m.ell(n+V(sd*3,1,6),(1.5,1.7,1.5),'#182038',w=1.8);m.ell(n+V(sd*3.1,1,7.2),.8,'*#f0f8a0',w=3);m.con(n+V(sd*4,2,0),n+V(sd*11,4,-1),2.2,.4,F)
        b=n+V(sd*2.4,5,0);c=[b,b+V(sd*8,9,-3),b+V(sd*15,20,-2),b+V(sd*14,33,2),b+V(sd*8,42,4)];m.cad(c,[1.9,1.8,1.5,1.2,.4],'#d8d0c0',k=.6)
        for i,(dx,dy) in enumerate(((3,9),(9,5),(9,2))): m.con(c[i+1],c[i+1]+V(sd*dx,dy+2,3),1.3,.2,'#d8d0c0');m.ell(c[i+1]+V(sd*(dx-1),dy+4,3),1.5+.3*onda(t,i),L,w=1.6)
    m.tor(n+V(0,34+onda(t),-2),9,2,'*#f0f0c0',w=1.2)
    for i in range(5): m.con((4+i*2-4,y+10,-6-i*4),(4+i*2-4+onda(t,i),y+18,-9-i*4),2.6,.4,'#6878a0')
    return m
def medida(t,a,g):
    m=Mod();y=26+onda(t)*2-g*3;O='#d8a838';z=a*8
    m.ell((0,y,z),8.4,'#f0ece0');m.ell((0,y,z+5.6),(4.6,4.6,4),'#3088b8',w=1.2);m.ell((0,y,z+8.4),(1.2,3.6,1.6),NEGRO,w=2);m.ell((-1.8,y+2,z+9.2),.8,'#ffffff',w=3)
    m.tor((0,y,z),13,.95,O,R=rx(PI/2+.3+onda(t)*.2),w=1.1);m.tor((0,y,z),16,.8,'#a8b0c8',R=ry(2*PI*t)@rx(.5),w=1.1)
    for i in range(8):
        an=i*PI/4+t*PI/4;r=11+(i%2)*2+a*4;d=V(S(an),math.cos(an),0);m.con(V(0,y,z-3)+d*8,V(0,y,z-3+a*6)+d*(r+6),1.8,.2,O)
    for sd in(-1,1): m.cap((sd*13,y,z),(sd*13,y-11,z),.35,.35,O);m.con((sd*13,y-14,z),(sd*13,y-11,z),1.4,4,'#c08830')
    return m
def pesador(t,a,g):
    m=Mod();y=4+abs(onda(t))*.6-g;H='#707c94';O='#c89030';R=rz(onda(t)*.03);T=lambda x,yy,z:R@V(x,yy,z)
    for sd in(-1,1): m.cap((sd*9,3,0),(sd*8,20+y,0),5,4.6,H);m.box((sd*10,3,3),(6.5,3,9),'#505a70',rd=1.4);m.ell((sd*8.6,13,3),5,O)
    m.con(T(0,18+y,0),T(0,48+y,0),19,12,'#b87838',na=.2,nf=.3);m.tor(T(0,20+y,0),18.6,1.8,O,R=R@rx(PI/2));m.tor(T(0,34+y,0),15.6,1.1,O,R=R@rx(PI/2));m.ell(T(0,48+y,0),(12,7,12),'#b87838')
    m.box(T(0,27+y,16.2),(6.5,5.4,1.6),'#302838',R=R@rx(-.2),rd=.8)
    for x in(-4,0,4): m.con(T(x,24+y,17.8),T(x,29.6+y,16.8),1.3,1.1,'*#f0a030',w=1.6)
    c=T(0,58+y,3);m.con(T(0,52+y,0),T(0,55+y,0),6,5,H);m.tor(c,8.4,2,O,w=1.1);m.ell(c,(8,8,2.6),'#f0e8d0');p=onda(t)*.5+a*2
    m.cap(c+V(0,0,3),c+V(6*S(p),6*math.cos(p),3),.8,.3,'#c02828',w=3);m.ell(c+V(0,0,3.2),1.6,NEGRO,w=2)
    for i in range(12): an=i*PI/6;m.ell(c+V(6.6*S(an),6.6*math.cos(an),2.4),.5,NEGRO,w=2)
    m.con(c+V(0,8,-3),c+V(0,15,-3),4.6,3.2,O);m.tor(c+V(0,18,-3),2.8,.9,O)
    for sd in(-1,1):
        L=a if sd>0 else a*.15;s=T(sd*15,46+y,0);e=s+V(sd*13,2+13*L-onda(t,1)*sd*2,4*L);h=e+V(sd*(7-8*L),-4+20*L,4+10*L)
        m.ell(s,7,O);m.cap(s,e,4,3.6,H);m.ell(e,4.6,H);m.cap(e,h,3.6,3.4,H)
        if sd<0:
            q=h+V(onda(t)*1.5,-27,2)
            for x,z in((-8,0),(8,0),(0,8)): m.cap(h,q+V(x,2,z),.45,.45,O,w=1.5)
            m.con(q,q+V(0,2.6,0),5,10.5,O);
            for x,z,r in((-3,2,3),(4,0,2.4)): m.con(q+V(x,2,z),q+V(x,9,z),r,r*.8,'#505a70');m.ell(q+V(x,10,z),r*.45,'#505a70')
        else: m.cap(h,h+V(4,-10+30*L,3+6*L),1.7,1.7,'#5a4030');k=h+V(5,-16+48*L,4+10*L);m.con(k+V(0,-7,0),k+V(0,7,0),9,6.4,'#505a70');m.tor(k+V(0,-6.5,0),8.8,1.1,O,R=rx(PI/2));m.box(k+V(0,0,8),(3.4,2.4,.7),'#e8d8a0')
    return m
def justa(t,a,g):
    m=Mod();y=onda(t)*1.2-g*2;W='#e8e4e8';O='#e0b040';P='#d0c8dc'
    m.con((0,0,0),(0,8,0),24,20,'#706888');m.con((0,8,0),(0,30+y,0),17,9,P,g='f',k=3)
    for i in range(9): an=(i-4)*.32;m.con((17*S(an),7,17*math.cos(an)),(8*S(an),31+y,8*math.cos(an)),3,1.6,W,g='f',k=1.2)
    m.tor((0,31+y,0),9,1.8,O,R=rx(PI/2));m.ell((0,44+y,0),(12.5,14,8.4),W,g='c',k=4);m.cap((-14,54+y,0),(14,54+y,0),5,5,W,g='c',k=4);m.ell((0,46+y,6),(9,6,5),W,g='c',k=3)
    m.con((0,38+y,8.2),(0,51+y,9.5),2,5,O,w=1.1);h=V(0,69+y,2);m.cap((0,58+y,0),h,3.6,3.4,W);m.ell(h,(7,8.6,7.4),W);m.con(h+V(0,0,6.4),h+V(0,-2.4,8),1,1,W)
    m.con(h+V(0,.4,0),h+V(0,4,0),7.9,7.7,'#983050',w=1.3);
    for sd in(-1,1): m.cad([h+V(sd*6,2,-4),h+V(sd*13,-3+onda(t,sd)*2,-7),h+V(sd*17,-14+onda(t,sd+1)*3,-7)],[1.8,2.2,1],'#983050')
    m.cap(h+V(-2,-4.6,6.4),h+V(2,-4.6,6.4),.5,.5,'#806070',w=2.4)
    for i in range(7): an=(i-3)*.42;m.con(h+V(6.4*S(an),6.4*math.cos(an),0),h+V(13*S(an),(14+(i%2)*4)*math.cos(an),-1),2,.3,O)
    m.tor(h+V(0,3,-7),20,1.5,O,w=1.1);
    for i in range(12): an=i*PI/6+t*PI/6;m.ell(h+V(20*S(an),3+20*math.cos(an),-7),2.3,O)
    for sd in(-1,1):
        L=a if sd<0 else -a*.4;s=V(sd*16,55+y,0);e=s+V(sd*13,4+10*L+onda(t)*sd*1.5,4);k=e+V(sd*9,7+10*L,6+8*max(0,L))
        m.ell(s,6.4,O);m.cap(s,e,4.6,3.8,W);m.cap(e,k,3.8,3.2,W);m.tor(e+(k-e)*.6,3.8,1.1,O,R=mirar(k-e)@rx(PI/2));m.ell(k,3.8,W)
        q=k+V(onda(t,sd)*1.6,-33,1)
        for x,z in((-9,0),(9,0),(0,9)): m.cap(k,q+V(x,3,z),.5,.5,O,w=1.5)
        m.con(q,q+V(0,3.4,0),6,12.5,O)
        if sd<0: m.ell(q+V(0,6,0),(5,5,4.4),'#c03048');m.con(q+V(0,3,0),q+V(0,9,1),2,4,'#c03048')
        else: m.con(q+V(0,3,0),q+V(4,22,0),1.6,.3,W);
    return m
BICHOS=dict(cangrejo=(cangrejo,80,64,1.4),gaviota=(gaviota,88,76,1.35),rata=(rata,68,60,1.55),tocon=(tocon,76,64,1.45),fatuo=(fatuo,68,76,1.45),medida=(medida,72,76,1.4),mascaron=(mascaron,136,104,1.12),pesador=(pesador,112,104,1.05),ciervo=(ciervo,96,124,1.12),justa=(justa,136,128,1.12))
