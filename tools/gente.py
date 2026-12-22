from kit import *
PF=dict(k='f',leg=7.2,hip=1.9,tor=6.4,sh=3.7,hr=5.5,au=3.1,al=3.1,ra=1.35,rl=1.65,rt=2.9,nk=.1,pie=2.0)
PB=dict(k='b',leg=20,hip=2.7,tor=13.6,sh=6.0,hr=5.0,au=7.2,al=7.2,ra=1.75,rl=2.5,rt=4.4,nk=1.3,pie=3.0)
NEGRO='#1c1824'
def ik(a,b,l1,l2,hint):
    d=b-a;L=np.linalg.norm(d);L=min(max(L,.01),(l1+l2)*.998);u=nor(d);x=(l1*l1-l2*l2+L*L)/(2*L);h=math.sqrt(max(0,l1*l1-x*x))
    hn=hint-u*(hint@u);return a+u*x+nor(hn)*h,a+u*L
# pose: root(x,y,z), lean(pitch,roll,yaw), head(pitch,roll,yaw), hR/hL manos rel. al hombro en unidades de brazo (1=estirado), fR/fL pies (x,y,z) en unid. de pierna, arma (dir), sw balanceo de tela (x,z)
REP=dict(root=(0,0,0),lean=(0,0,0),head=(0,0,0),hR=(-.25,-.9,.15),hL=(.25,-.9,.15),fR=(0,0,0),fL=(0,0,0),arma=None,arma2=None,sw=(0,0),t=0,ojos='n')
def persona(s,pose,P):
    p={**REP,**pose};m=Mod();F=P['k']=='f';co=s.get('corp',1);al=s.get('alto',1)
    leg=P['leg']*al;tor=P['tor']*al;hr=P['hr']*s.get('cab',1);U=leg
    pel=V(0,leg,0)+V(*p['root'])*U
    Rt=ry(p['lean'][2])@rx(p['lean'][0])@rz(p['lean'][1]);che=pel+Rt@V(0,tor,0)
    Rh=Rt@ry(p['head'][2])@rx(p['head'][0]-p['lean'][0]*.6)@rz(p['head'][1]);H=che+Rt@V(0,P['nk'],0)+Rh@V(0,hr*.93,hr*.08)
    rt=P['rt']*co;sh=P['sh']*(1+(co-1)*.9);sw=V(p['sw'][0],0,p['sw'][1])
    piel=s['piel'];top=s['top'];man=s.get('manga',top);pan=s['pan'];bot=s['bota'];gua=s.get('guante',piel)
    T=lambda x,y,z:pel+Rt@V(x,y,z)
    # piernas
    pies=[];falda=s.get('falda')
    for sd,f,n in((-1,p['fR'],'R'),(1,p['fL'],'L')):
        c=pel+Rt@V(sd*P['hip']*co,0,0);pie=V(sd*P['hip']*co*1.12+f[0]*U,P['pie']*.45+f[1]*U,f[2]*U)
        ro,to=ik(c,pie+V(0,P['pie']*.3,0),leg*.52,leg*.52,V(sd*.25,0,1));r=P['rl']*(1+(co-1)*.7)
        m.cap(c,ro,r*1.12,r*.92,pan,g='p'+n,k=.8);m.cap(ro,ro+(to-ro)*.45,r*.92,r*.88,pan if not s.get('botaalta') else bot,g='p'+n,k=.8)
        m.cap(ro+(to-ro)*.4,to,r*.98,r*.82,bot,g='p'+n,k=.4)
        inc=min(0,-f[1]*1.2);Rp=rx(-inc*.8);q=P['pie']
        m.ell(to+Rp@V(0,-q*.12,q*.48),(q*.58,q*.46,q*1.02),bot,R=Rp,g='b'+n,k=.6)
        if s.get('greba') and not F: m.cap(ro+V(0,.2,.7),ro+(to-ro)*.8+V(0,0,.7),r*.95,r*.7,s['greba']);m.ell(ro+V(0,0,.9),r*1.05,s['greba'])
        pies.append(to)
    # torso
    m.cap(T(0,tor*.02,0),T(0,tor*.3,0),rt*.86,rt*.84,top,g='t',k=2)
    m.ell(T(0,tor*.68,0),(rt*1.1,tor*.36,rt*.86),top,R=Rt,g='t',k=2)
    m.cap(T(-sh*.62,tor*.9,0),T(sh*.62,tor*.9,0),rt*.46,rt*.46,top,g='t',k=2)
    m.cap(T(0,tor*.95,0),H-Rh@V(0,hr*.6,hr*.1),rt*(.38 if P['k']!='r' else .46),rt*(.36 if P['k']!='r' else .42),s.get('cuello',piel))
    if s.get('pecho'): # peto / chaleco
        m.ell(T(0,tor*.62,rt*.12),(rt*1.13,tor*.38,rt*.92),s['pecho'],R=Rt,g='pe',k=1)
    if s.get('busto'): m.ell(T(0,tor*.62,rt*.55),(rt*.92,tor*.17,rt*.55),s.get('pecho') or top,R=Rt,g='t' if not s.get('pecho') else 'pe',k=1.6)
    if s.get('solapa'): # abertura central con camisa
        m.cap(T(0,tor*.88,rt*.62),T(0,tor*.2,rt*.86),rt*.34,rt*.12,s['solapa'],w=1.5)
    if s.get('ribete'):
        for sd in(-1,1): m.cap(T(sd*rt*.42,tor*.93,rt*.66),T(sd*rt*.2,tor*.12,rt*.92),.42 if not F else .4,.42 if not F else .4,s['ribete'],w=2.2)
    if s.get('cinto'): m.con(T(0,-tor*.02,0),T(0,tor*.1,0),rt*1.0,rt*.98,s['cinto'],w=1.4);m.ell(T(0,tor*.04,rt*.98),(.8,.8,.5),s.get('hebilla','#d8b040'),R=Rt,w=1.6)
    if falda:
        mat,lar,vu=falda;L=leg*lar;b=pel+V(0,-L,0)+sw*.55*(1 if F else 1.8)
        fz=(p['fR'][2]+p['fL'][2])*U*.18
        m.con(T(0,tor*.08,0),b+V(0,0,fz),rt*.9,rt*vu,mat,g='fa',k=1.4)
        if s.get('orla'): m.con(b+V(0,-.1,fz),b+V(0,1.0 if F else 1.7,fz),rt*vu*1.04,rt*vu*1.01,s['orla'],w=1.3)
    if s.get('volantes'):
        for q in(.35,.68,1): L=leg*falda[1]*q;m.tor(pel+V(0,-L,0)+sw*.55*q,rt*(1+(falda[2]-1)*q),.55 if F else .9,s['volantes'],R=rx(math.pi/2),w=1.3)
    # brazos
    manos={}
    for sd,h,n in((-1,p['hR'],'R'),(1,p['hL'],'L')):
        S=T(sd*sh,tor*.86,0);la=(P['au']+P['al'])*al;q=S+Rt@(V(*h)*la);co_,ma=ik(S,q,P['au']*al,P['al']*al,Rt@V(sd*.55,-.5,-.75));r=P['ra']*(1+(co-1)*.8)
        corta=s.get('corta')
        m.cap(S,co_,r*1.12,r*.98,man,g='m'+n,k=.6)
        m.cap(co_,ma,r*.98,r*.86,piel if corta else s.get('ante',man),g='m'+n,k=.4)
        if s.get('puno'): m.con(co_+(ma-co_)*.55,co_+(ma-co_)*.92,r*1.12,r*1.25,s['puno'],w=1.2)
        m.ell(ma+(ma-co_)*.06,r*(1.08 if F else 1.0),gua,g='h'+n);manos[n]=ma
        if s.get('hombrera') and (sd in s.get('hlados',(-1,1))):
            a=1.5 if not F else 1.35;m.ell(S+Rt@V(sd*r*.35,r*.45,0),(r*a,r*a*.82,r*a),s['hombrera'],R=Rt@rz(-sd*.4))
            if not F: m.tor(S+Rt@V(sd*r*.45,r*.05,0),r*a*.95,.4,s.get('hborde','#d8b040'),R=Rt@rz(-sd*.4)@rx(math.pi/2),w=1.4)
    # tela a la espalda: capa / faldones
    def tela(mat,x0,y0,z0,larg,an,ab,cols,g,rr,orla=None):
        ti=p['t']*2*math.pi
        for c in range(cols):
            u=c/(cols-1)*2-1;pts=[];n=5
            for i in range(n):
                t=i/(n-1);o=math.sin(ti-t*3+u*1.5)*.5*t*(1 if F else 1.9)
                b=T(x0*u,y0,z0-abs(1-abs(u))*rr*.5) if i==0 else V(*(T(x0*u,y0,z0)))+V(0,-larg*t,0)+V(u*(ab-x0)*t,0,-an*t**.8-abs(1-abs(u))*rr*.5+o)+sw*t*t*(2.0 if F else 4)
                b[1]=max(b[1],.6);pts.append(b)
            for i in range(n-1): m.cap(pts[i],pts[i+1],rr*(.8+.1*i),rr*(.9+.1*i),mat,g=g,k=rr*1.2)
            if orla: m.cap(pts[-1]+V(0,.2,0),pts[-1]+V(0,-.2,0),rr*1.25,rr*1.25,orla,g=g+'o',k=rr,w=1.2)
    if s.get('capa'): mat,lar,orla=s['capa'];tela(mat,sh*.85,tor*.95,-rt*.7,(tor+leg)*lar,rt*.9,sh*1.35,4,'capa',1.15 if F else 1.75,orla)
    if s.get('abrigo'): mat,lar,orla=s['abrigo'];tela(mat,rt*.8,tor*.1,-rt*.35,leg*lar,rt*.55,rt*1.25,4,'abr',1.25 if F else 2.0,orla)
    if s.get('abrigo'):
        mat,lar,orla=s['abrigo']
        for sd in(-1,1):
            a=T(sd*rt*.82,tor*.08,rt*.25);b=V(a[0]*1.25,max(1,leg*(1-lar)+1),a[2]-.2)+sw*.8;m.cap(a,b,rt*.36,rt*.42,mat,g='abl%d'%sd,k=1)
            if orla: m.cap(b+V(0,.1,0),b+V(0,-.3,0),rt*.45,rt*.45,orla,g='ablo%d'%sd,w=1.2)
    if s.get('bufanda'):
        c=s['bufanda'];Q=T(0,tor*1.0,0);m.tor(Q,rt*.66,rt*.27,c,R=Rt@rx(math.pi/2+.15),w=1.2)
        ti=p['t']*2*math.pi;a=T(rt*.3,tor*.98,-rt*.7);l=rt*(1.5 if F else 2.2)
        pts=[a+V(.12*i*l*.4,-l*.28*i,-l*.24*i+math.sin(ti-i)*.35*i*(1 if F else 1.3))+sw*(i/3)**1.3*(1.8 if F else 4) for i in range(4)]
        m.cad(pts,[rt*.26,rt*.3,rt*.3,rt*.24],c,k=.5,w=1.2)
    if s.get('banda'): m.cap(T(-rt*.95,tor*.95,rt*.35),T(rt*.8,tor*.05,rt*.6),.55 if F else .75,.55 if F else .75,s['banda'],w=1.8);m.cap(T(-rt*.95,tor*.95,-rt*.35),T(rt*.8,tor*.05,-rt*.6),.55 if F else .75,.55 if F else .75,s['banda'],w=1.8)
    if s.get('rabo'):
        ti=p['t']*2*math.pi;q=1 if F else 2.1;a=T(0,0,-rt*.75);x=math.sin(ti)*1.0*q
        pts=[a,a+V(.8*q,-2*q,-1.8*q),a+V(2.2*q+x*.4,-3*q,-2.9*q),a+V(4*q+x*.8,-1.6*q,-3*q),a+V(4.6*q+x,.8*q,-2.8*q)]
        m.cad(pts,[.75*q**.5,.62*q**.5,.55*q**.5,.5*q**.5,.45*q**.5],s['rabo'],k=.5,w=1.7);e=pts[-1]
        m.con(e,e+V(.4*q,1.9*q,0),1.25*q**.8,.1,s['rabo'],w=1.7)
    # cabeza
    h=lambda x,y,z:H+Rh@(V(x,y,z)*hr)
    if P['k']=='r':
        mj=s.get('mand',.46)
        m.ell(h(0,.16,-.1),(hr*.8,hr*.86,hr*.88),piel,R=Rh,g='cab',k=hr*.3)
        m.ell(h(0,-.16,.2),(hr*.66,hr*.5,hr*.6),piel,R=Rh,g='cab',k=hr*.3)
        m.ell(h(0,-.8,.44),(hr*mj*.62,hr*.22,hr*.28),piel,R=Rh,g='cab',k=hr*.3)
        for sd in(-1,1): m.cap(h(sd*(mj+.14),-.3,-.02),h(sd*mj*.45,-.8,.42),hr*.17,hr*.16,piel,g='cab',k=hr*.3)
    else:
        m.ell(h(0,.04,-.04),(hr*.9,hr*.92,hr*.9),piel,R=Rh,g='cab',k=hr*.5)
        m.ell(h(0,-.38,.2),(hr*.62,hr*.52,hr*.62),piel,R=Rh,g='cab',k=hr*.5)
    if not F or s.get('nariz'): m.cap(h(0,.02,.84),h(0,-.16,.94),hr*.07,hr*.12,piel,g='cab',k=hr*.12)
    for sd in(-1,1):
        if s.get('orejas')=='elfo': m.con(h(sd*.82,-.08,-.02),h(sd*1.48,.3,-.32),hr*.21,hr*.03,piel,w=1.6)
        else: m.ell(h(sd*.9,-.1,-.05),(hr*.12,hr*.24,hr*.17),piel,R=Rh)
    pelo(m,s,h,hr,Rh,F,p)
    if s.get('fina') and P['k']!='b': pass
    elif s.get('barba'):
        b=s['barba'];l=s.get('barbal',1);ca='bar'
        m.ell(h(0,-.52,.26),(hr*.76,hr*.46,hr*.66),b,R=Rh,g=ca,k=hr*.25,na=.25,nf=.9)
        m.ell(h(0,-.86*(.55+.45*l),.42),(hr*.52,hr*.46*l,hr*.42),b,R=Rh,g=ca,k=hr*.25,na=.25,nf=.9)
        for sd in(-1,1): m.cap(h(sd*.82,-.05,.12),h(sd*.66,-.5,.3),hr*.13,hr*.24,b,g=ca,k=hr*.25)
        m.cap(h(-.3,-.24,.8),h(.3,-.24,.8),hr*.12,hr*.12,b,g=ca,k=hr*.1)
    if s.get('cuernos'):
        for sd in(-1,1):
            pts=[h(sd*.52,.62,.3),h(sd*.98,.84,.34),h(sd*1.3,1.14,.3),h(sd*1.26,1.5,.3),h(sd*.92,1.68,.36)];m.cad(pts,[hr*.27,hr*.25,hr*.2,hr*.13,hr*.04],s['cuernos'],k=.4,w=1.6)
    # ojos
    iris=s.get('ojo','#3a2820');bl='#f4f0ec';ce=s.get('ceja',s.get('pelo_c',NEGRO));os_=pose.get('ojos',s.get('ojos','n'))
    for sd in(-1,1):
        def pat(fz,nx,sd=sd):
            la=sd*1  # lado exterior en pantalla
            cer=os_=='c'
            if F:
                if cer: return [[None],[NEGRO]]
                if fz<.5: return [[NEGRO],[NEGRO],[iris]]
                return [[NEGRO,NEGRO],[bl,iris],[bl,iris]] if la<0 else [[NEGRO,NEGRO],[iris,bl],[iris,bl]]
            if cer: return [[NEGRO,NEGRO]]
            if fz<.45: return [[NEGRO],[iris],[NEGRO]]
            return [[ce,ce,None],[NEGRO,NEGRO,NEGRO],[bl,iris,None],[bl,iris,None]] if la<0 else [[None,ce,ce],[NEGRO,NEGRO,NEGRO],[None,iris,bl],[None,iris,bl]]
        m.oj.append((h(sd*.36,-.06 if F else .0,.86),Rh@nor(V(sd*.42,0,.9)),pat))
    # arma
    g=1.0 if not F else .62
    if s.get('arma') and p['arma'] is not None: arma(m,s['arma'],manos['R'],Rt@nor(V(*p['arma'])),g,s)
    if s.get('arma2') and (p['arma2'] is not None): arma(m,s['arma2'],manos['L'],Rt@nor(V(*p['arma2'])),g,s)
    m.manos=manos;m.H=H;return m
def pelo(m,s,h,hr,Rh,F,p):
    t=s.get('pelo');c=s.get('pelo_c','#302028');g='pelo';P_r=s.get('_r');k=hr*(.18 if not P_r else .1);ti=p['t']*2*math.pi;sw=p['sw']
    if not t: return
    if t in('corto','coleta','lacio','mono','canoso'):
        if P_r: m.ell(h(0,.3,-.26),(hr*.93,hr*.84,hr*.86),c,R=Rh,g=g,k=k)
        else: m.ell(h(0,.2,-.14),(hr*.97,hr*.88,hr*.95),c,R=Rh,g=g,k=k)
    if t=='corto': # corto y con textura: mechones hacia delante y arriba
        import random;R=random.Random(4)
        for x,y,z,X,Y,Z in[(-.5,.78,.4,-.62,.98,.72),(-.15,.86,.48,-.12,1.12,.8),(.22,.86,.46,.36,1.1,.76),(.55,.74,.36,.78,.92,.62),(-.35,.95,0,-.42,1.24,.12),(.1,1.0,-.05,.18,1.3,.05),(.45,.92,-.1,.62,1.16,-.05),(0,.85,-.5,.02,1.1,-.62),(-.6,.7,-.35,-.86,.9,-.45),(.6,.7,-.35,.84,.88,-.5)]:
            m.con(h(x,y,z),h(X,Y,Z),hr*.24,hr*.05,c,g=g,k=k)
        for sd in(-1,1): m.cap(h(sd*.84,.2,.18),h(sd*.86,-.12,.2),hr*.12,hr*.06,c,g=g,k=k)
    if t=='coleta':
        for sd in(-1,1):
            m.cad([h(sd*.12,.9,.5),h(sd*.5,.62,.78),h(sd*.82,.14,.6),h(sd*.86,-.2,.42)],[hr*.2,hr*.18,hr*.13,hr*.05],c,g=g,k=k)
        m.con(h(-.1,.88,.45),h(-.32,.48,.92),hr*.2,hr*.05,c,g=g,k=k)
        a=h(0,.32,-1.0);m.ell(a,hr*.2,s.get('goma','#a03028'),w=1.4);w=V(sw[0],0,sw[1])*(1 if F else 2.4)+V(math.sin(ti)*.3,0,0)
        q=[a,a+Rh@V(0,-.12*hr,-.34*hr)+w*.25,a+Rh@V(0,-.55*hr,-.5*hr)+w*.6,a+Rh@V(.04*hr,-.98*hr,-.46*hr)+w];m.cad(q,[hr*.16,hr*.25,hr*.22,hr*.05],c,k=.4)
    if t=='greña':
        m.ell(h(0,.18+.1*bool(P_r),-.16-.1*bool(P_r)),(hr*1.0,hr*.9,hr*(.98-.1*bool(P_r))),c,R=Rh,g=g,k=k);w=V(sw[0],0,sw[1])*(.6 if F else 1.4)
        for x,z,l in[(-.92,.02,.3),(-.8,-.45,.62),(-.35,-.85,.75),(.35,-.85,.75),(.8,-.45,.62),(.92,.02,.3)]: m.cad([h(x,.3,z),h(x*1.06,-.25,z*1.05),h(x*.96,-.25-l*.62,z*1.08)+w],[hr*.26,hr*.23,hr*.05],c,g=g,k=k)
        m.cad([h(.1,.98,.4),h(-.4,.6,.88),h(-.52,-.02,.94)],[hr*.24,hr*.2,hr*.05],c,g=g,k=k);m.cad([h(.1,.98,.4),h(.55,.55,.78),h(.76,.05,.68)],[hr*.24,hr*.17,hr*.05],c,g=g,k=k)
    if t=='trenza':
        m.ell(h(0,.2+.1*bool(P_r),-.12-.14*bool(P_r)),(hr*.95,hr*.86,hr*(.95-.09*bool(P_r))),c,R=Rh,g=g,k=k)
        for sd in(-1,1): m.cad([h(0,.95,.4),h(sd*.55,.6,.7),h(sd*.88,.05,.35)],[hr*.18,hr*.2,hr*.12],c,g=g,k=k)
        a=h(.45,-.3,-.75)
        for i in range(5): m.ell(a+Rh@V(.1*i*hr,-.3*i*hr,.12*i*hr),hr*(.25-.02*i),c,g='tr',k=.1)
        m.ell(a+Rh@V(.52*hr,-1.48*hr,.6*hr),hr*.13,'#c04838',w=1.5)
    if t=='mono':
        for sd in(-1,1): m.cad([h(0,.95,.35),h(sd*.55,.68,.66),h(sd*.9,.2,.15)],[hr*.2,hr*.2,hr*.14],c,g=g,k=k)
        m.ell(h(0,.95,-.55),hr*.4,c,g='mono');m.tor(h(0,.78,-.42),hr*.24,hr*.07,s.get('goma','#d0b050'),R=Rh@rx(.9),w=1.4)
    if t=='canoso': # corto a cepillo, ordenanza
        m.box(h(0,.72,-.02),(hr*.66,hr*.3,hr*.66),c,R=Rh,rd=hr*.22,g=g,k=k)
        for sd in(-1,1): m.cap(h(sd*.86,.2,.1),h(sd*.88,-.22,.12),hr*.12,hr*.08,c,g=g,k=k)
    if t=='torre': # peinado alto de baile
        m.ell(h(0,.22+.1*bool(P_r),-.14-.12*bool(P_r)),(hr*.97,hr*.86,hr*(.97-.1*bool(P_r))),c,R=Rh,g=g,k=k)
        for i,(y,r) in enumerate([(.95,.72),(1.4,.62),(1.8,.46)]): m.ell(h(.06*i,y,-.2-.05*i),(hr*r,hr*.36,hr*r),c,R=Rh,g=g,k=k*.4)
        for sd in(-1,1): m.cad([h(sd*.86,.1,.2),h(sd*1.0,-.4,.25),h(sd*.9,-.95,.3)],[hr*.17,hr*.17,hr*.08],c,g='ti%d'%sd,k=.2)
        m.ell(h(.6,.95,.5),hr*.2,'#e06090',w=1.6)
    if t=='largo':
        m.ell(h(0,.2,-.14),(hr*.98,hr*.9,hr*.97),c,R=Rh,g=g,k=k)
        for x,z in[(-.85,-.1),(-.55,-.7),(0,-.95),(.55,-.7),(.85,-.1)]: m.cad([h(x,.3,z),h(x*1.05,-.5,z*1.02),h(x*1.0,-1.35,z*.95)+V(sw[0],0,sw[1])*.6],[hr*.3,hr*.3,hr*.12],c,g=g,k=k)
        for sd in(-1,1): m.cad([h(0,.95,.4),h(sd*.55,.6,.72),h(sd*.86,-.1,.45)],[hr*.18,hr*.2,hr*.1],c,g=g,k=k)
    if t=='yelmo':
        c=s.get('yelmo','#a8b4c4');m.ell(h(0,.2,-.06),(hr*1.05,hr*1.0,hr*1.05),c,R=Rh,g='y');m.con(h(0,.08,-.05),h(0,.22,-.05),hr*1.24,hr*1.1,c,g='y2');m.cap(h(0,1.1,.5),h(0,1.1,-.7),hr*.14,hr*.18,s.get('cresta','#d8b040'),w=1.4);m.box(h(0,-.05,1.0),(hr*.09,hr*.3,hr*.09),c,R=Rh)
    if t=='gorro':
        m.ell(h(0,.12,-.1),(hr*.96,hr*.8,hr*.95),c,R=Rh,g=g,k=k);q=s.get('gorro','#b05038');m.ell(h(0,.55,-.1),(hr*1.0,hr*.62,hr*1.0),q,R=Rh,g='go',k=.6);m.tor(h(0,.3,-.06),hr*.9,hr*.15,s.get('gorro2','#e0c890'),R=Rh@rx(math.pi/2-.1),w=1.2)
    if t=='sombrero':
        m.ell(h(0,.12,-.1),(hr*.96,hr*.8,hr*.95),c,R=Rh,g=g,k=k);q=s.get('gorro','#c8a050');m.con(h(0,.42,-.06),h(0,.5,-.06),hr*1.6,hr*1.5,q);m.ell(h(0,.7,-.06),(hr*.82,hr*.55,hr*.82),q,R=Rh);m.tor(h(0,.56,-.06),hr*.82,hr*.1,s.get('gorro2','#a04030'),R=Rh@rx(math.pi/2),w=1.3)
    if t=='pañuelo':
        q=s.get('gorro','#c04848');m.ell(h(0,.2+.12*bool(P_r),-.12-.1*bool(P_r)),(hr*.97,hr*.86,hr*(.98-.08*bool(P_r))),q,R=Rh,g='go',k=.8);m.cad([h(0,.1,-1.0),h(.2,-.3,-1.2),h(.3,-.7,-1.15)],[hr*.22,hr*.2,hr*.06],q,g='go',k=.8);m.cap(h(-.5,.62,.55),h(.5,.62,.55),hr*.14,hr*.14,c)
def arma(m,t,q,d,g,s):
    R=mirar(d,(0,0,1));A=lambda x,y,z:q+R@(V(x,y,z)*g)
    ac=s.get('acero','#c0ccdc');oro='#d8a838';cu='#6a4028'
    if t=='daga': m.cap(A(0,-1.6,0),A(0,1.2,0),.6*g,.6*g,cu);m.box(A(0,1.6,0),(1.7*g,.45*g,.6*g),oro,R=R,rd=.2);m.con(A(0,1.8,0),A(0,10,0),1.25*g,.15,ac,w=1.4)
    if t=='espada': m.cap(A(0,-3,0),A(0,1.5,0),.75*g,.75*g,cu);m.ell(A(0,-3.4,0),1.1*g,oro);m.box(A(0,2,0),(3.6*g,.75*g,.9*g),oro,R=R,rd=.3);m.box(A(0,11,0),(1.55*g,8.8*g,.5*g),ac,R=R,rd=.3,w=1.4);m.con(A(0,19.5,0),A(0,23,0),1.5*g,.1,ac,w=1.4);m.box(A(0,9,0),(.4*g,7*g,.75*g),'#e07840',R=R,rd=.1,w=1.2)
    if t=='mandoble': m.cap(A(0,-5,0),A(0,1.5,0),.8*g,.8*g,'#302838');m.ell(A(0,-5.4,0),1.2*g,'#8890a0');m.box(A(0,2,0),(4.6*g,.8*g,1*g),'#50506a',R=R,rd=.3);m.box(A(0,15,0),(2.1*g,13*g,.6*g),'#8890a8',R=R,rd=.3,w=1.3);m.con(A(0,27.6,0),A(0,32,0),2*g,.1,'#8890a8',w=1.3);m.box(A(0,14,0),(.6*g,11*g,.8*g),'#383850',R=R,rd=.1,w=1.3)
    if t=='guadana':
        m.cap(A(0,-15,0),A(0,17,0),.85*g,.85*g,'#5a3a58');m.ell(A(0,-15,0),1.3*g,'#38a0e0')
        pts=[A(0,16,0),A(4,18.4,0),A(8.5,17.6,0),A(12.5,14.4,0),A(15,10,0)]
        for i in range(4): e=pts[i+1]-pts[i];m.box((pts[i]+pts[i+1])/2,(np.linalg.norm(e)*.5+.5,(1.9-.42*i)*g,.42*g),ac if i else '#38a0e0',R=np.stack([nor(e),nor(np.cross(R[:,2],nor(e))),R[:,2]],1),rd=.15,g='hoz',k=.8*g,w=1.5)
        m.ell(A(0,16.5,0),1.7*g,'#e050a0')
    if t=='garrote': m.cap(A(0,-2,0),A(0,12,0),.7*g,1.5*g,cu)
    if t=='alabarda': m.cap(A(0,-14,0),A(0,20,0),.7*g,.7*g,'#7a5030');m.con(A(0,20,0),A(0,27,0),1.4*g,.1,ac,w=1.4);m.box(A(2.4,18,0),(2.4*g,2.4*g,.4*g),ac,R=R,rd=.2,w=1.3)
    if t=='garfio': m.cap(A(0,-10,0),A(0,13,0),.65*g,.65*g,'#8a6038');m.cad([A(0,13,0),A(0,17,0),A(2.6,18,0),A(3.6,15.5,0)],[.7*g,.7*g,.6*g,.2*g],ac,w=1.4)
    if t=='estoque': m.cap(A(0,-2,0),A(0,1,0),.7*g,.7*g,'#e8e0d0');m.tor(A(0,1.4,0),1.8*g,.5*g,oro,R=R@rx(math.pi/2));m.con(A(0,1,0),A(0,24,0),.95*g,.15,'#f0e8d0',w=1.7)
# ---- reparto
TEZ='#e8b088';TEZM='#d89868';TEZC='#f0c8a0';TEZO='#9a6040'
E={}
E['nahuel_c']=dict(piel=TEZM,pelo='corto',pelo_c='#2c2430',orejas='elfo',ojo='#5a7a30',top='#e8dcc0',corta=1,pan='#4a6090',bota='#c8c0b8',corp=.97,cinto='#604838')
E['nahuel_h']={**E['nahuel_c'],'orejas':None}
E['nahuel']=dict(piel=TEZM,pelo='corto',pelo_c='#2c2430',orejas='elfo',ojo='#5a7a30',top='#6a7450',manga='#50583e',ante='#8a6a48',pecho='#7a6040',pan='#54504c',bota='#6a4a34',bufanda='#4a9a94',falda=('#6a7450',.42,1.12),cinto='#4a3428',corp=.95,arma='daga',arma2='daga',botaalta=1)
E['marc_c']=dict(piel=TEZ,pelo='coleta',pelo_c='~#7c4a2a',ojo='#a06820',top='#a83c38',corta=1,pan='#3a3a48',bota='#383040',corp=1.03,cinto='#282028')
E['marc']=dict(piel=TEZ,pelo='coleta',pelo_c='~#7c4a2a',ojo='#a06820',top='#8a3a30',manga='#8a3a30',ante='#6a4630',pecho='#8a5a38',pan='#5a4438',bota='#54382c',greba='#98a4b4',hombrera='#a8b0c0',hborde='#c87038',falda=('#a04834',.5,1.2),orla='#d89048',cinto='#483028',puno='#98a4b4',guante='#54382c',corp=1.08,arma='espada',botaalta=1)
E['carlos_c']=dict(piel=TEZC,barba='#4a2c22',barbal=1.25,cuernos='#3a80d8',rabo='#3a80d8',ojo='#3070b0',ceja='#4a2c22',top='#38343e',corta=1,pan='#8a8068',bota='#b05048',corp=1.26,alto=1.04)
E['carlos_h']={**E['carlos_c'],'cuernos':None,'rabo':None}
E['carlos']=dict(piel=TEZC,barba='#4a2c22',barbal=1.25,cuernos='#3a80d8',rabo='#3a80d8',ojo='#3070b0',ceja='#4a2c22',top='#34303e',solapa='#d84890',ribete='#f0c030',pan='#3a3444',bota='#2c2834',abrigo=('#34303e',.86,'#30b8b0'),puno='#d84890',cinto='#30b8b0',guante='#2c2834',corp=1.24,alto=1.04,arma='guadana')
E['wert']=dict(piel='#e0c0a8',pelo='greña',pelo_c='~#3a3c52',barba='~#4a4650',barbal=.35,fina=1,ojo='#707888',top='#2c2a34',ante='#383844',pecho='#3c3e4c',pan='#2a2830',bota='#28262e',greba='#484a5c',hombrera='#4a4c60',hborde='#80889c',capa=('#282430',.82,None),cinto='#584838',hebilla='#9098a8',guante='#28262e',corp=1.06,alto=1.05,arma='mandoble',falda=('#2c2a34',.45,1.15))
E['olalla']=dict(piel=TEZM,pelo='trenza',pelo_c='#a8a4a8',ojo='#406080',top='#c89030',pecho=None,pan='#405068',bota='#584030',falda=('#c89030',.62,1.4),orla='#a06820',cinto='#50606c',corp=1.06,cab=1,arma='garfio')
E['ibarne']=dict(piel=TEZO,pelo='mono',goma='#d0a030',pelo_c='#b8bcd0',ojo='#c89020',top='#e8e4dc',ribete='#d0a030',pan='#403c50',bota='#38344a',abrigo=('#e8e4dc',.9,'#d0a030'),cinto='#403c50',hombrera='#d0a030',hborde='#f0d880',guante='#403c50',corp=.96,alto=1.05,busto=1,arma='estoque')
fan='#a8d8e8'
E['urraca']=dict(piel='#c8e8f0',pelo='torre',pelo_c='#80b8d8',ojo='#3878b0',top='#78b8dc',manga='#78b8dc',guante='#e0f4f8',pan=fan,bota=fan,falda=('#88c4e4',.97,2.35),volantes='#d8f4fc',cinto='#e06090',hebilla='#f8d0e0',busto=1,corp=.86)
E['guardia']=dict(piel=TEZ,pelo='yelmo',pelo_c='#604030',yelmo='#a8b4c4',ojo='#403028',top='#a0acbc',pecho='#e0dcd0',banda='#d0a030',pan='#58586c',bota='#444054',falda=('#e0dcd0',.55,1.2),orla='#d0a030',cinto='#584030',guante='#8894a8',greba='#a0acbc',hombrera='#a8b4c4',corp=1.1,arma='alabarda')
E['posadera']=dict(piel=TEZC,pelo='pañuelo',pelo_c='#b06030',gorro='#c85848',ojo='#406030',top='#f0e4d0',pecho='#5a7a54',pan='#6a5a50',bota='#584030',falda=('#5a7a54',.88,1.65),cinto='#f0e4d0',busto=1,corp=1.12)
E['mercader']=dict(piel=TEZ,pelo='gorro',pelo_c='#503828',gorro='#7848a0',gorro2='#e8c860',barba='#503828',barbal=.6,ojo='#403020',top='#9860b0',pan='#605048',bota='#503830',falda=('#9860b0',.8,1.5),orla='#e8c860',cinto='#e8c860',corp=1.22)
E['vieja']=dict(piel=TEZ,pelo='mono',pelo_c='#d0c8c8',ojo='#504040',ojos='c',top='#706088',pan='#605060',bota='#484048',falda=('#706088',.9,1.5),bufanda='#c0a0b8',cinto='#504860',corp=1.0,alto=.86)
E['nina']=dict(piel=TEZC,pelo='coleta',pelo_c='#c87838',goma='#40a0b0',ojo='#306080',top='#e0b048',pan='#a06848',bota='#805038',falda=('#e0b048',.6,1.5),cinto='#b06838',corp=.86,alto=.72)
E['nino']=dict(piel=TEZO,pelo='corto',pelo_c='#282028',ojo='#302018',top='#58a068',pan='#806040',bota='#604030',cinto='#604030',corp=.86,alto=.74)
E['pescador']=dict(piel=TEZM,pelo='sombrero',pelo_c='#686068',barba='#888088',barbal=.8,ojo='#404850',top='#5080a0',pan='#a09070',bota='#604830',cinto='#e0d0a0',corp=1.12)
E['obrero']=dict(piel=TEZO,pelo='pañuelo',pelo_c='#302428',gorro='#d8a848',ojo='#302018',top='#c8b898',corta=1,pecho='#806048',pan='#5c6878',bota='#503828',cinto='#403028',corp=1.15)
E['dama']=dict(piel=TEZC,pelo='largo',pelo_c='#a04830',ojo='#407050',top='#48889c',pan='#48889c',bota='#503850',falda=('#48889c',.92,1.6),orla='#f0e0b0',cinto='#f0e0b0',busto=1,corp=.94)
E['preso']=dict(piel=TEZ,pelo='greña',pelo_c='#a09890',barba='#a09890',barbal=1.3,ojo='#405070',top='#a89c80',pan='#908468',bota='#c0906c',falda=('#a89c80',.6,1.2),corp=.9)
E['fantasma']=dict(piel='#b8dcec',pelo='mono',pelo_c='#88b8d8',ojo='#4080b0',top='#90c0dc',pan=fan,bota=fan,falda=('#90c0dc',.95,1.7),volantes='#d0ecf8',corp=.92)
E['fantasmo']=dict(piel='#b8dcec',pelo='corto',pelo_c='#7ca8cc',ojo='#4080b0',top='#80b0d0',solapa='#d8f0f8',pan='#78a4c8',bota='#6890b8',abrigo=('#80b0d0',.8,None),corp=1.02)
# ---- animaciones de campo
def andar(i,n=6,a=1.0,arma=None):
    f=i/n*2*math.pi;s=math.sin(f);c=math.cos(f)
    return dict(root=(0,.05*abs(c)-.02,0),lean=(.09*a,.03*s,.10*s),head=(.02,-.02*s,-.06*s),fR=(0,max(0,c)*.26*a,.52*s*a),fL=(0,max(0,-c)*.26*a,-.52*s*a),hR=(-.32,-.78,-.55*s*a+.1),hL=(.32,-.78,.55*s*a+.1),sw=(0,-.55*a-.1*abs(s)),t=i/n)
def quieto(i,n=2): return dict(root=(0,-.02*i,0),hR=(-.32,-.86-.02*i,.12),hL=(.32,-.86-.02*i,.12),t=i/max(1,n)*.5,sw=(0,0))
CAMPO={'salta':dict(root=(0,.5,0),fR=(-.05,.75,.1),fL=(.05,.6,-.15),hR=(-.8,.25,.1),hL=(.8,.25,.1),sw=(0,.2)),
 'conjura':dict(root=(0,-.04,0),lean=(.12,0,0),fR=(-.12,0,-.2),fL=(.12,0,.2),hR=(-.15,-.1,.95),hL=(.15,-.1,.95),sw=(0,-.5)),
 'sorpresa':dict(root=(0,.02,0),lean=(-.16,0,0),head=(-.1,0,0),hR=(-.75,-.1,.45),hL=(.75,-.1,.45),fR=(-.12,0,.05),fL=(.12,0,.05)),
 'piensa':dict(head=(.12,.12,0),hR=(-.0,.12,.5),hL=(.1,-.55,.45)),
 'sentado':dict(root=(0,-.62,0),fR=(-.15,.0,.75),fL=(.15,.0,.75),hR=(-.25,-.75,.4),hL=(.25,-.75,.4),lean=(.05,0,0)),
 'brazos':dict(hR=(.25,-.42,.5),hL=(-.25,-.42,.55),lean=(-.05,0,0)),
 'alza':dict(hR=(-.2,.95,.1),lean=(-.06,0,0),fR=(-.08,0,0),fL=(.08,0,.05)),
 'abatido':dict(root=(0,-.32,0),lean=(.5,0,0),head=(.5,0,0),fR=(-.1,0,-.35),fL=(.1,0,.3),hR=(-.1,-.9,.3),hL=(.1,-.9,.3),ojos='c')}
# tumbado se hace girando el modelo entero
def tumba(m,ang=math.pi/2,y=2.2):
    R=rz(ang);n=Mod();n.g=m.g
    for g,t,mat,w,k,na,nf,a in m.p:
        a=list(a)
        def tr(q): z=R@V(q[0],q[1],q[2]);return [z[0],z[1]+y,z[2]]
        a[0:3]=tr(a[0:3])
        if t in(1,3): a[3:6]=tr(a[3:6])
        else:
            o=6;M=np.array(a[o:o+9]).reshape(3,3);a[o:o+9]=(R@M).ravel()
        n.p.append((g,t,mat,w,k,na,nf,a))
    n.oj=[(V(*tr(p)),R@nn,f) for p,nn,f in m.oj];return n
