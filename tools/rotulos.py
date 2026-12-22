# Nombres de sitio: cada uno hecho, letra a letra, del material de su sitio
import sys,json,random
from gente import *
from PIL import Image
OUT=os.path.join(AQUI,'..','build','img');S=math.sin;C=math.cos;PI=math.pi
def guarda(n,a): Image.fromarray(a).save(f'{OUT}/{n}.png',optimize=True)
o_=[(0,3),(0,7),(1.6,9.6),(4,10),(6.4,9.6),(8,7),(8,3),(6.4,.4),(4,0),(1.6,.4),(0,3)]
F={'A':(8,[[(0,0),(4,10),(8,0)],[(1.6,3.6),(6.4,3.6)]]),'C':(7,[[(7,8.2),(5,10),(2,9.6),(0,7),(0,3),(2,.4),(5,0),(7,1.8)]]),'D':(7.6,[[(0,0),(0,10),(4,10),(7,8),(7.6,5),(7,2),(4,0),(0,0)]]),'E':(6.4,[[(6.4,10),(0,10),(0,0),(6.4,0)],[(0,5.2),(5,5.2)]]),'F':(6.2,[[(6.2,10),(0,10),(0,0)],[(0,5.2),(5,5.2)]]),'G':(7.6,[[(7.2,8.2),(5,10),(2,9.6),(0,7),(0,3),(2,.4),(5,0),(7.4,1.4),(7.4,4.6),(4.6,4.6)]]),'I':(1,[[(.5,0),(.5,10)]]),'L':(6,[[(0,10),(0,0),(6,0)]]),'M':(9,[[(0,0),(.6,10),(4.5,4),(8.4,10),(9,0)]]),'N':(7.6,[[(0,0),(0,10),(7.6,0),(7.6,10)]]),'O':(8,[o_]),'P':(6.6,[[(0,0),(0,10),(4.6,10),(6.6,8.4),(6.6,6.4),(4.6,4.8),(0,4.8)]]),'R':(7,[[(0,0),(0,10),(4.6,10),(6.6,8.4),(6.6,6.6),(4.6,5),(0,5)],[(3.4,5),(7,0)]]),'S':(6.6,[[(6.4,8.4),(4.6,10),(2,10),(.2,8.4),(.4,6.4),(2.2,5.3),(4.6,4.7),(6.4,3.5),(6.4,1.6),(4.6,0),(1.8,0),(0,1.6)]]),'T':(7.4,[[(0,10),(7.4,10)],[(3.7,10),(3.7,0)]]),'U':(7.4,[[(0,10),(0,3),(1.4,.6),(3.7,0),(6,.6),(7.4,3),(7.4,10)]]),'V':(8,[[(0,10),(4,0),(8,10)]]),'Z':(7,[[(0,10),(7,10),(0,0),(7,0)]]),'Ú':(7.4,[[(0,10),(0,3),(1.4,.6),(3.7,0),(6,.6),(7.4,3),(7.4,10)],[(3.2,12),(5,14)]])}
def seg(tr): return [(V(*a,0),V(*b,0)) for t in tr for a,b in zip(t,t[1:])]
def madera(m,tr,R): # palos que ha traído el mar, atados con cabo
    for i,(a,b) in enumerate(seg(tr)):
        u=nor(b-a);l=np.linalg.norm(b-a);e=.55 if l>4 else .1;z=(i%2)*.9;c='#b89068' if i%2 else '#a07850';m.cap(a-u*e+V(0,0,z),b+u*e+V(0,0,z),R.uniform(.95,1.2),R.uniform(.85,1.1),c,na=.35,nf=.8,g='s%d'%(i if l>4 else 90),k=.4)
    for t in tr:
        for p in (t[0],t[-1]): m.tor((*p,.6),1.05,.32,'#f0e4c0',R=rx(PI/2)@rz(.3),w=1.3)
def roca(m,tr,R):
    for i,(a,b) in enumerate(seg(tr)): m.cap(a,b,1.45,1.35,'#8c98a8',na=.8,nf=.5,g='r',k=.6)
    for t in tr:
        for p in t[::2]:
            if R.random()<.75: m.con((p[0],p[1]-.6,.4),(p[0],p[1]-R.uniform(2.6,4),.4),.95,.1,'#8c98a8',g='r',k=.6)
def oro(m,tr,R,c='#e0a030'):
    for i,(a,b) in enumerate(seg(tr)):
        u=nor(b-a);l=np.linalg.norm(b-a)/2;m.box((a+b)/2,(1.2,l+1.0,1.3),c,R=mirar(u,(0,0,1)),rd=.35,g='o',k=.3)
def hierro(m,tr,R):
    for i,(a,b) in enumerate(seg(tr)):
        u=nor(b-a);l=np.linalg.norm(b-a)/2;m.box((a+b)/2,(1.05,l+.8,.9),'#8890a8',R=mirar(u,(0,0,1)),rd=.12,g='h',k=.2)
    for t in tr:
        for p in(t[0],t[-1]): m.ell((*p,1.1),.72,'#e0a868',w=2)
def talla(m,tr,R): # latón clavado sobre la tabla
    for i,(a,b) in enumerate(seg(tr)): m.cap(a,b,1.15,1.15,'#f0c050',g='t',k=.3)
def hielo(m,tr,R):
    for i,(a,b) in enumerate(seg(tr)): m.cap(a,b,1.3,1.3,['#3868b0','#5c98d8','#90c8f0','#c0e8fc','#e8faff','#ffffff'],g='i',k=.5)
def rama(m,tr,R):
    for i,(a,b) in enumerate(seg(tr)): m.cap(a,b,1.25,.8,'#7c9c84',na=.6,nf=.7,g='b',k=.7)
    for t in tr:
        for p in t[::2]:
            if R.random()<.6: a=R.uniform(-1,1);q=V(*p,.4);m.con(q,q+V(S(a)*2.6,C(a)*2,0),.6,.15,'#7c9c84',g='b',k=.5);m.ell(q+V(S(a)*2.8,C(a)*2.2,.4),(.9,.7,.5),'#58b890',w=1.4)
def losa(m,tr,R):
    for i,(a,b) in enumerate(seg(tr)):
        u=nor(b-a);l=np.linalg.norm(b-a)/2;m.box((a+b)/2,(1.5,l+1.2,1.8),'#d0c4dc',R=mirar(u,(0,0,1)),rd=.3,g='l',k=.2,na=.25,nf=.9)
def tubo(m,tr,R):
    for i,(a,b) in enumerate(seg(tr)): m.cap(a,b,.85,.85,['#d02878','#f04898','#ff78b8','#ffa8d8','#ffd8f0','#ffffff'],g='n',k=.3)
def contorno(a,c='#140c24',ab=1):
    a=np.pad(a,((3,3),(3,3),(0,0)));o=a[...,3]>0;d=o.copy()
    for y,x in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(2,0)): d|=np.roll(np.roll(o,y,0),x,1)
    r=a.copy();z=d&~o;r[z]=(*hexa(c).astype(int),255);return r[3:-3,3:-3]
T=dict( # nombre: material, líneas (texto, escala), giro
 playa=(madera,[('CALA',1.35),('DESCUIDO',2.0)]),cueva=(roca,[('LA',1.3),('TRAGADERA',1.95)]),plaza=(oro,[('VALDE',2.0),('PESO',2.0)]),mazmorra=(hierro,[('LAS',1.3),('TARAS',2.3)]),taberna=(talla,[('LA',1.2),('ÚLTIMA',1.75)]),
 lago=(hielo,[('LAGO',1.35),('VELADO',2.2)]),claro=(rama,[('CLARO',1.9),('SIN LUNA',1.5)]),canto=(oro,[('EL',1.3),('CANTO',2.4)]),cumbre=(losa,[('EL',1.3),('FIEL',2.7)]),azotea=(tubo,[('UNA AZOTEA',1.45),('AGOSTO',2.0)]))
def nombres():
    G={};L=Lote();inf=[]
    for n,(mat,li) in T.items():
        for j,(t,sc) in enumerate(li):
            for i,c in enumerate(t):
                if c==' ': inf.append((n,j,None,0,sc));continue
                w,tr=F[c];R=random.Random(i*7+j*31+ord(c));cw,ch=36,44
                for f in range(8 if n=='canto' else 1):
                    m=Mod();mat(m,[[(x-w/2,y-5) for x,y in q] for q in tr],R);L.pon(m,cw,ch,18,24,sc,.12,f*PI/8,linea=3,ss=5)
                    inf.append((n,j,c,w,sc))
    r=iter(L.cuece());S_=[];k=0
    for n in T: G[n]=[{'w':[],'k':[],'h':0} for _ in T[n][1]]
    ant=None
    for n,j,c,w,sc in inf:
        q=G[n][j];q['h']=round(10*sc)
        if c is None: q['w'].append(round(4*sc));q['k'].append(-1);continue
        im=contorno(next(r));
        if n=='canto' and len([1 for z in S_ if z[0]==(n,j)])%8: pass
        else: q['w'].append(round((w+3.1)*sc));q['k'].append(k)
        S_.append(((n,j),im));k+=1
    co=30;fi=(k+co-1)//co;H=np.zeros((fi*44,co*36,4),np.uint8)
    for i,(_,im) in enumerate(S_): H[i//co*44:i//co*44+44,i%co*36:i%co*36+36]=im
    guarda('r_letras',H);json.dump({'rot':G},open(os.path.join(OUT,'..','gen_rotulos.json'),'w'))
def piezas():
    L=Lote();m=Mod();R=random.Random(4) # encías de roca: arriba y abajo
    m.box((0,14,-3),(130,9,5),'#5c6478',na=1.4,nf=.2,g='q',k=2)
    for i in range(17): x=-120+i*15+R.uniform(-3,3);h=R.uniform(10,19);m.con((x,8,0),(x+R.uniform(-1,1),8-h,1),6.2,.4,'#7c8698',na=.9,nf=.35,g='q',k=2)
    L.pon(m,240,44,120,24,1,.1,0,linea=4)
    m=Mod();m.box((0,0,0),(70,17,1.6),'#8a5630',rd=1.2,na=.3,nf=.3)
    for i in range(3): m.box((0,10.6-i*10.6,1.2),(68,4.9,1.0),'#a86c3c',rd=.6,na=.35,nf=.25)
    for sd in(-1,1):
        m.tor((sd*60,18.5,1),1.8,.5,'#98a0b0');[m.tor((sd*60,21.5+q*3.4,1),1.5,.5,'#98a0b0',R=ry(q%2*1.3)) for q in range(5)]
        for y in(-13,13): m.ell((sd*66,y,2.4),1.1,'#e0b050',w=2)
    L.pon(m,156,64,78,42,1,.1,0,linea=2.4)
    m=Mod();m.con((0,-5,0),(0,5,0),5,5,'#e0982c');m.tor((6,0,0),3,.9,'#e8c8a0');[m.con((5.1*S(a),-5,5.1*C(a)),(5.1*S(a),5,5.1*C(a)),.7,.7,'#f0c060',w=1.3) for a in(-.9,0,.9)];[m.ell((x,5.6+abs(x)*-.1,z),2.6,'#fffaf0',g='e',k=1.5) for x in(-3,0,3) for z in(-2,2)];m.ell((-5,3,1),1.6,'#fffaf0',g='e',k=1);L.pon(m,26,26,12,14,1.1,.25,0,linea=2)
    m=Mod() # platillo
    m.ell((0,0,0),(47,3.4,9),'#d8a030');m.tor((0,1,0),43,1.1,'#f0c860',R=rx(PI/2));L.pon(m,112,26,56,14,1.12,.25,0,linea=2.4)
    m=Mod() # reja
    for i in range(17): x=-120+i*15;m.cap((x,-26,0),(x,24,0),1.7,1.7,'#646c84');m.con((x,-26,0),(x,-32,0),2.6,.2,'#8890a8')
    for y in(18,-16): m.box((0,y,1.6),(130,2,1),'#646c84',rd=.4);[m.ell((-120+i*15,y,3),1.1,'#a8b0c4',w=2) for i in range(17)]
    L.pon(m,240,64,120,30,1,.05,0,linea=3)
    r=L.cuece();G={}
    for n,i in zip(('r_encia','r_tabla','r_jarra','r_plato','r_reja'),r): guarda(n,contorno(i))
if __name__=='__main__': nombres();piezas()
