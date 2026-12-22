import numpy as np,sys,os,subprocess,re
from multiprocessing import Pool
SR=32000;AQ=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(AQ,'..','build','mus')
N0=dict(c=0,d=2,e=4,f=5,g=7,a=9,b=11);RG=np.random.default_rng(1)
def nota(s):
    m=re.match(r'([a-g])([#b]?)(-?\d)',s);return 12*(int(m[3])+1)+N0[m[1]]+{'#':1,'b':-1,'':0}[m[2]]
def hz(n): return 440*2**((n-69)/12)
def adsr(n,a,d,s,r,du):
    t=np.arange(n)/SR;e=np.minimum(t/max(a,1e-4),1)*(s+(1-s)*np.exp(-np.maximum(t-a,0)/max(d,1e-4)));return e*np.where(t<du,1,np.exp(-(t-du)/max(r,1e-4)))
def pb(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/fc)**4)**.5,len(x))
def tv(n,f,vib,vel=5.2,ret=.25):
    t=np.arange(n)/SR;return 2*np.pi*np.cumsum(f*(1+vib*np.minimum(t/ret,1)**2*np.sin(2*np.pi*vel*t)))/SR
def ins(k,p,du,v):
    f=hz(p);cola={'arpa':1.6,'guit':1.2,'cel':1.8,'cuer':.45,'coro':.6,'bajo':.25,'pizz':.5}.get(k,.3);n=int((du+cola)*SR);t=np.arange(n)/SR
    if k in('arpa','guit','pizz','laud'):
        N=int(SR/f-.5);b=RG.uniform(-1,1,N);br={'arpa':3,'guit':2,'pizz':5,'laud':2}[k]
        for _ in range(br): b=(b+np.roll(b,1))/2
        de={'arpa':.9975,'guit':.9965,'pizz':.978,'laud':.994}[k];y=np.empty(n);y[:min(N,n)]=b[:min(N,n)]
        i=N;pr=b
        while i<n: pr=de*.5*(pr+np.roll(pr,1));m=min(N,n-i);y[i:i+m]=pr[:m];i+=N
        y*=np.where(t<du+(.5 if k=='arpa' else .1),1,np.exp(-(t-du-.1)/.25));return y/(np.abs(y).max()+1e-9)*v*.8
    if k=='cuer': # sección de cuerda: tres voces desafinadas
        y=0
        for d in(-.0035,0,.0038):
            ph=tv(n,f*(1+d),.0035,4.8+d*90)+RG.uniform(0,6);
            for h in range(1,int(min(14,5200/f))+1): y=y+np.sin(h*ph)*h**-1.25
        return pb(y,900+1900*v)*adsr(n,.09,.5,.8,.2,du)*v*.22
    if k in('trompa','metal'):
        ph=tv(n,f,.0025,5,.4);e=adsr(n,.045 if k=='trompa' else .02,.25,.72,.09,du);y=0;B_=(2.2 if k=='trompa' else 1.35)
        for h in range(1,int(min(12,5000/f))+1): y=y+np.sin(h*ph)*h**-1.0*e**(1+h/B_*.35)*np.exp(-h*(.38 if k=='trompa' else .22))
        return y*v*.62
    if k=='flauta':
        ph=tv(n,f,.006,5.3,.3);so=pb(RG.normal(size=n),f*2.2)*.05;return (np.sin(ph)+.22*np.sin(2*ph)+.07*np.sin(3*ph)+so)*adsr(n,.045,.3,.85,.08,du)*v*.5
    if k=='oboe':
        ph=tv(n,f,.005,5.4,.3);y=sum(np.sin(h*ph)*a for h,a in enumerate((.5,.62,.5,.28,.2,.1,.06),1) if h*f<5000);return y*adsr(n,.035,.3,.8,.07,du)*v*.34
    if k=='clar':
        ph=tv(n,f,.003,5,.3);y=sum(np.sin(h*ph)*a for h,a in((1,1),(3,.34),(5,.16),(2,.05),(7,.06)) if h*f<5000);return y*adsr(n,.04,.3,.85,.07,du)*v*.42
    if k=='cel': return (np.sin(2*np.pi*f*t+1.3*np.exp(-t*6)*np.sin(2*np.pi*f*4*t))*np.exp(-t*2.6)+.2*np.sin(2*np.pi*f*2*t)*np.exp(-t*4))*np.minimum(t/.002,1)*v*.42
    if k=='marimba': return (np.sin(2*np.pi*f*t)*np.exp(-t*6)+.3*np.sin(2*np.pi*f*3.98*t)*np.exp(-t*20))*np.minimum(t/.002,1)*v*.6
    if k=='coro':
        ph=tv(n,f,.006,4.6,.4);y=0
        for h in range(1,int(min(18,3600/f))+1): q=h*f;y=y+np.sin(h*ph+h)*(np.exp(-((q-520)/190)**2)+.55*np.exp(-((q-950)/220)**2)+.14*np.exp(-((q-2600)/400)**2)+.05)
        return y*adsr(n,.2,.5,.9,.28,du)*v*.36
    if k=='bajo':
        ph=2*np.pi*f*t;y=np.sin(ph)+.5*np.sin(2*ph)*np.exp(-t*3)+.24*np.sin(3*ph)*np.exp(-t*6)+.1*np.sin(5*ph)*np.exp(-t*11);return np.tanh(y*1.1)*adsr(n,.006,.5,.6,.05,du)*v*.52
    if k=='contra': a=ins('cuer',p,du,v)*1.15;b=ins('bajo',p,du,v)*.35;a[:len(b)]+=b;return a
def perc(k,v):
    n=int(SR*{'platо':1.6,'tim':1.1,'plato':1.8}.get(k,.4));t=np.arange(n)/SR;r=RG.normal(size=n)
    if k=='bombo': return np.sin(2*np.pi*(48*t+26*(1-np.exp(-t*34))/34*3.2))*np.exp(-t*9)*v*.95
    if k=='caja': return (pb(r,3600)*np.exp(-t*19)*.6+np.sin(2*np.pi*185*t)*np.exp(-t*22)*.5)*v*.6
    if k=='redo': return pb(r,3000)*np.exp(-t*34)*v*.36
    if k=='tom': return np.sin(2*np.pi*(92*t+40*(1-np.exp(-t*18))/18))*np.exp(-t*8)*v*.8
    if k=='tom2': return np.sin(2*np.pi*(130*t+50*(1-np.exp(-t*18))/18))*np.exp(-t*9)*v*.7
    if k=='char': return (r-pb(r,5200))*np.exp(-t*60)*v*.13
    if k=='shk': return (r-pb(r,3800))*np.exp(-((t-.03)/.022)**2)*v*.13
    if k=='pan': return ((r-pb(r,3600))*np.exp(-t*26)*.2+np.sin(2*np.pi*5100*t)*np.exp(-t*30)*.05)*v
    if k=='palma': return pb(r,2600)*(np.exp(-t*44)+.6*np.exp(-np.abs(t-.012)*150))*v*.42
    if k=='tim': return (np.sin(2*np.pi*73.4*t)+.5*np.sin(2*np.pi*110*t)*np.exp(-t*3)+.1*pb(r,500))*np.exp(-t*3.4)*v*.75
    if k=='plato': return (r-pb(r,3000))*np.exp(-t*2.6)*np.minimum(t/.004,1)*v*.16
    if k=='clave': return np.sin(2*np.pi*1150*t)*np.exp(-t*55)*v*.3
    if k=='moneda': return sum(np.sin(2*np.pi*q*t)*a for q,a in((1830,.5),(2760,.3),(4100,.12)))*np.exp(-t*13)*v*.3
ESP=int(SR*2.2);_t=np.arange(ESP)/SR
IR=[pb(np.random.default_rng(q).normal(size=ESP)*np.exp(-_t*3.4)*np.minimum(_t/.012,1),3200)*.028 for q in(5,6)]
AC={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'maj7':(0,4,7,11),'sus':(0,5,7),'sus2':(0,2,7),'dim':(0,3,6),'dim7':(0,3,6,9),'+':(0,4,8),'add9':(0,4,7,14),'madd9':(0,3,7,14),'m7b5':(0,3,6,10),'6':(0,4,7,9),'m6':(0,3,7,9),'lid':(0,4,6,7),'7b9':(0,4,10,13)}
def ac(s):
    s,_,b=s.partition('/');m=re.match(r'([A-G])([#b]?)(.*)',s);r=(N0[m[1].lower()]+{'#':1,'b':-1,'':0}[m[2]])%12;bb=r if not b else(N0[b[0].lower()]+(1 if '#' in b else -1 if 'b' in b[1:] else 0))%12;return r,AC[m[3]],bb
class T:
    def __init__(s,bpm,comp,compases): s.q=60/bpm;s.L=int(round(compases*comp*s.q*SR));s.b=np.zeros((2,s.L));s.r=np.zeros((2,s.L));s.c=comp;s.n=compases;s.R=np.random.default_rng(7)
    def on(s,y,t,pan=0,rev=.35):
        i=int((t*s.q+s.R.uniform(0,.006))*SR)%s.L
        for ch,g in((0,np.cos((pan+1)*np.pi/4)),(1,np.sin((pan+1)*np.pi/4))):
            k=0;m=len(y)
            while k<m: a=(i+k)%s.L;l=min(m-k,s.L-a);s.b[ch,a:a+l]+=y[k:k+l]*g;s.r[ch,a:a+l]+=y[k:k+l]*g*rev;k+=l
    def mel(s,i,tx,v=.7,pan=0,rev=.4,t0=0,oct_=0,leg=.95):
        t=t0;d=1;s._b=0
        for w in tx.split():
            if w=='|':
                bar=getattr(s,'_b',0)+1;s._b=bar
                if abs((t-t0)/s.c-round((t-t0)/s.c))>.02: print('   compás cojo',sys._getframe(1).f_code.co_name,i,'t0',t0,'barra',bar,'pulso',round(t-t0,2),'faltan',round((s.c-(t-t0)%s.c),2));
                continue
            n,_,x=w.partition(':');ac_=1
            if x.endswith('!'): ac_=1.25;x=x[:-1]
            if x: d=eval(x)
            if n!='r':
                for z in n.split('+'): s.on(ins(i,nota(z)+12*oct_,d*s.q*leg,min(1,v*ac_)*s.R.uniform(.93,1.04)),t,pan,rev)
            t+=d
        return t
    def colch(s,i,ch,v=.4,cen=60,rev=.5,dur=None,ritmo=None,pan=.0,t0=0):
        dur=dur or s.c;t=t0;ant=None
        for a in ch:
            r,iv,b=ac(a);vo=[]
            for k in iv:
                c=(r+k)%12;ob=cen if ant is None else(ant[len(vo)] if len(vo)<len(ant) else cen+4);vo.append(min((c+12*o for o in range(3,8)),key=lambda q:abs(q-ob)+.3*abs(q-cen)+(9 if q in vo else 0)))
            ant=vo
            for z,q in enumerate(vo):
                pn=pan+(z-1)*.35
                if ritmo:
                    for st,du,ve in ritmo: s.on(ins(i,q,du*s.q*.9,v*ve),t+st,pn,rev)
                else: s.on(ins(i,q,dur*s.q*.98,v),t,pn,rev)
            t+=dur
    def baj(s,i,ch,pats,v=.8,dur=None,base=36,t0=0):# pat: (inicio,dur,grado,fuerza); grado en semitonos o 'k' quinta, 'o' octava, 'a' aproximación al siguiente
        dur=dur or s.c;t=t0
        R_=[ac(a) for a in ch]
        for j,(r,iv,b) in enumerate(R_):
            f=base+((b-base)%12);nx=base+((R_[(j+1)%len(R_)][2]-base)%12);p=pats[j%len(pats)]
            for st,du,g,ve in p:
                n=f if g==0 else f+12 if g=='o' else f+(iv[2]) if g=='k' else f+iv[1] if g=='t' else(nx-1 if nx>f else nx+1) if g=='a' else f+g
                s.on(ins(i,n,du*s.q*.93,v*ve),t+st,0,.12)
            t+=dur
    def bat(s,k,pat,v=.7,paso=.25,pan=0,comp=None,desde=0,rev=.2):# x fuerte, o medio, . nada
        pat=pat.replace(' ','').replace('|','');n=0;t=desde
        comp=s.n*s.c if comp is None else comp
        while t<desde+comp-1e-6:
            c=pat[n%len(pat)]
            if c!='.': s.on(perc(k,v*{'x':1,'o':.6,'-':.32}[c]*s.R.uniform(.9,1.05)),t,pan,rev)
            n+=1;t+=paso
    def fin(s,nom,gan=1):
        out=[]
        for c in(0,1): X=np.fft.rfft(s.r[c]);K=np.zeros(s.L);np.add.at(K,np.arange(ESP)%s.L,IR[c]);out.append(s.b[c]*.8+np.fft.irfft(X*np.fft.rfft(K),s.L))
        y=np.array(out);X=np.fft.rfft(y);f=np.fft.rfftfreq(s.L,1/SR);sh=1/(1+(f/6500)**4)**.5*(1-.38*np.exp(-((np.log2(np.maximum(f,1)/3200))/.8)**2))*(f/(f+28));y=np.fft.irfft(X*sh,s.L)
        y=y/np.sqrt((y**2).mean())*.13*gan;y=np.tanh(y*1.25)/1.25;P=int(.12*SR);z=np.concatenate([y[:,-P:],y,y[:,:P*2]],1)
        os.makedirs(OUT,exist_ok=True);pcm=(np.clip(z.T,-1,1)*32000).astype('<i2').tobytes()
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','72k',f'{OUT}/{nom}.mp3'],input=pcm,check=True);open(f'{OUT}/{nom}.txt','w').write(str(s.L/SR));return nom,round(s.L/SR,1)
# Motivo «de canto»: quinta que sube, la nota tiembla medio tono y no se decide  (re-la-sol#-la)
def titulo():
    s=T(80,4,20);A=['Dm','Bblid','C/E','F','Gm','Dm/F','Eb','Asus','Dm','Bbmaj7','F/A','C','Gm7','A7','Bbmaj7','C','Dsus2','Bblid','Gm6','A7b9']
    s.colch('cuer',A,.42,62);s.colch('coro',A[8:],.3,65,t0=32)
    s.mel('arpa','d3:.5 a3 e4 f4 a4:1 e4:.5 d4 | bb2:.5 f3 c4 d4 e4:1.5 r:.5 | e3:.75 g3:.25 c4:.5 d4 g4:1 d4 | f3:.5 c4 g4 a4 c5:1.5 r:.5 | g2:.5 d3 bb3 c4 d4:1 a4 | f3:.5 a3 d4 e4 a4:2 | eb3:.5 bb3 f4 g4 bb4:1.5 r:.5 | a2:.5 e3 a3 d4 e4:1 c#4',.55,-.3,.6)
    s.mel('flauta','r:2 d5:.5 a5:1 g#5:.25 a5:.25 | a5:2.5 f5:.5 e5 d5 | e5:1.5 g5:.5 c5:1.5 d5:.5 | f5:3 r:1 | bb5:1.5 a5:.5 g5:1 d5 | f5:1 e5:.5 d5 a4:2 | bb4:1 eb5:1.5 g5:.5 f5:1 | e5:3 r:1',.5,.2,.6)
    s.mel('trompa','d4:1 a4:1.5 g#4:.5 a4:1 | d5:1.5 c5:.5 bb4:1 f4 | a4:1.5 g4:.5 f4:1 c5 | c5:.5 bb4 g4:2 r:1 | d4:.5 g4 bb4:1 d5:1.5 f5:.5 | e5:1 c#5:1.5 a4:.5 g4:1 | f4:1 bb4 d5 f5 | e5:1.5 d5:.5 c5:1 g4 | d5:3 r:1',.62,-.1,.55,t0=32)
    s.mel('cuer','r:2 a5:.5 g#5 a5 e5 | f5:3 d5:1 | c5:2 a5:1.5 g5:.5 | e5:3 r:1 | bb5:1 a5:.5 g5 f5:1 d5 | c#5:2 e5:1 g5 | f5:2 d5:1 bb4 | g5:2 e5 | a5:4',.4,.3,.6,t0=32)
    s.mel('flauta','r:1 a5:1 g#5:.5 a5:1.5 | e5:2 d5:.5 c5 bb4:1 | d5:3 e5:.5 f5 | c#5:3 r:1',.42,.2,.7,t0=64);s.mel('cel','d5:1 a5 g#5 a5 | e6:2 r | d5:1 bb5 a5 e5 | c#6:2 g5',.35,.4,.7,t0=64)
    P=[(0,1.5,0,1),(1.5,.5,'k',.6),(2.5,1,'o',.7),(3.5,.5,'a',.6)];Q=[(0,2.5,0,1),(2.75,.75,'k',.6),(3.5,.5,'a',.5)];s.baj('contra',A,[P,Q],.6)
    s.bat('tim','x...............|..............o-',.6,.25,comp=32,desde=32);s.bat('plato','x...............................',.6,.5,desde=32,comp=32);return s.fin('titulo')
def azotea():# noche de verano, trío de guitarra; swing suave
    s=T(92,4,16);A=['Fmaj7','Em7','Am7','D7','Dm7','G7','Cmaj7','A7','Fmaj7','F#dim7','Em7','A7','Dm7','Bb7','Cmaj7','C7'];AC['7']=(0,4,7,10)
    s.colch('guit',A,.45,60,.3,ritmo=[(0,.6,1),(1.5,.4,.7),(2.67,.3,.5),(3.5,.5,.8)],pan=-.2)
    s.baj('bajo',A,[[(0,1.4,0,1),(1.5,.4,'k',.7),(2.67,.8,'o',.8),(3.67,.3,'a',.6)],[(0,.6,0,1),(1.67,1,'t',.8),(3,.6,'k',.7),(3.67,.3,'a',.7)]],.75)
    s.mel('clar','r:1 a4:.67 c5:.33 e5:1.5 d5:.5 | b4:.67 g4:1.33 r:1 e4:.67 g4:.33 | c5:1.67 b4:.33 a4:.67 e4:1.33 | f#4:2 r:.67 a4:.33 c5:.67 d5:.33 | f5:1 e5:.67 d5:.33 a4:2 | b4:.67 d5:.33 f5:.67 g5:1.33 r:1 | e5:2.67 d5:.33 c5:.67 b4:.33 | c#5:2 r:2 | a5:1 g5:.67 e5:.33 c5:1 d5 | eb5:.67 c5:.33 a4:2 r:1 | b4:.67 d5:.33 g5:1.67 f#5:.33 g5:1 | e5:1 c#5:.67 a4:.33 r:2 | f5:.67 a4:.33 d5:.67 f5:.33 a5:1.33 g#5:.67 | ab5:1 f5:.67 d5:.33 bb4:2 | g4:.67 c5:.33 e5:2.33 d5:.67 | c5:2 r:2',.55,.15,.35)
    s.bat('redo','..o.|..o.',.5,1);s.bat('char','x.ox.o',.6,1/3);s.bat('bombo','x.......o.......',.4,.25);return s.fin('azotea',.85)
def playa():# mixolidio luminoso, viento y percusión de mano, 6/8 contra 3/4
    s=T(112,3,24);A=['D','D','C/D','C/D','G/B','G/B','Dsus','D','Bm','Bm','G','G','Em7','Em7','A','Asus','D','Am7','C','G','Em7','G','A','A'];
    s.mel('guit',' '.join(['d3:.5 a3 d4 f#4:.75 d4:.25 a3:.5 | d3:.75 a3:.25 e4:.5 f#4 a4 d4 | d3:.5 g3 c4 e4:.75 c4:.25 g3:.5 | d3:.75 g3:.25 d4:.5 e4 g4 c4 | b2:.5 g3 b3 d4:.75 g4:.25 d4:.5 | b2:.75 d3:.25 g3:.5 a3 b3 d4 | d3:.5 a3 d4 g4 e4 a3 | d3:.75 a3:.25 f#4:.5 e4 d4 a3']),.55,-.25,.3)
    s.colch('guit',A[8:],.36,59,.3,ritmo=[(0,.7,1),(1,.3,.5),(1.5,.7,.9),(2.5,.4,.6)],pan=-.3,t0=24)
    s.mel('flauta','r:3 | r:1.5 a5:.5 d5 e5 | g5:2 e5:1 | r:.5 c5 e5:1 d5 | b4:1.5 d5:.5 g5:1 | f#5:.5 e5 d5:2 | e5:1 a4:2 | r:1.5 d5:.5 a5 g#5 | a5:1.5 f#5:.5 d5:1 | b4:1 d5:.5 e5 f#5:1 | g5:1.5 f#5:.5 e5 d5 | b4:2.5 r:.5 | g5:1 f#5:.5 e5 b4:1 | d5:1.5 e5:.5 g5 b5 | a5:2 e5:1 | d5:.5 e5 a4:2 | f#5:1.5 a5:.5 d6:1 | c6:1 a5:.5 g5 e5:1 | g5:1.5 e5:.5 c5 e5 | d5:2 b4:1 | e5:.5 g5 b5:1 a5:.5 g5 | b5:1.5 a5:.5 g5 d5 | e5:2.5 r:.5 | r:3',.52,.15,.45)
    s.colch('cuer',A[8:],.26,64,.5,t0=24);s.mel('oboe','f#4:3 | r:1 g4:2 | b4:3 | r:1 d5:1 b4 | g4:3 | b4:1.5 a4 | c#5:3 | r:3',.32,.35,.4,t0=24)
    s.baj('bajo',A,[[(0,1.3,0,1),(1.5,1,'k',.75),(2.5,.4,'o',.5)],[(0,.8,0,.9),(1,.4,'o',.5),(1.75,.9,'k',.8),(2.75,.25,'a',.5)]],.7)
    s.bat('shk','xo-xo-',.7,.5);s.bat('tom','x..o....x...',.4,.25);s.bat('tom2','....o.-...o.',.32,.25,.3);s.bat('pan','......x.....',.35,.25,-.3);return s.fin('playa',.92)
def cueva():# pizzicatos y goteo, 5/4
    s=T(96,5,12);A=['Dm','Dm','Bblid','Bblid','Gm6','Dm/F','Ebmaj7','A7b9','Dm','C#dim7','Gm/D','A7b9']
    s.mel('pizz','d3:.75 a3 d4:.5 r:1.5 f4:.5 e4 d4 | r:.5 a3 d3:1 r:.5 g#3 a3:1 d4 | bb2:.75 f3 e4:.5 r:1.5 d4:.5 c4 f3 | r:.5 d4 bb3:1 r:.5 e4 d4:1 a3 | g2:.75 e3 bb3:.5 r:1.5 d4:.5 bb3 g3 | f3:.5 a3 d4 r a4 r f4 d4 a3 r | eb3:.75 bb3 g4:.5 r:1.5 f4:.5 d4 bb3 | a2:.5 r c#4 g4 r bb3 e4 r a3:1',.7,-.2,.4)
    s.mel('clar','r:2 d4:1 a4:1.5 g#4:.5 | a4:3 r:2 | r:1 e4:1.5 f4:.5 d4:2 | r:5 | bb4:1.5 a4:.5 g4:1 e4:2 | f4:3 r:2 | g4:1.5 bb4:.5 d5:3 | c#5:2 bb4:.5 g4 e4:2 | a4:1 g#4:.5 a4 f4:1 d4:2 | e4:2 g4:1 bb4:2 | a4:1.5 g4:.5 d4:3 | c#4:4 r:1',.45,.2,.5)
    s.colch('cuer',A,.24,55,.6);s.mel('cel','r:3 a5:.5 r:1.5 | r:1 e6:.5 r:3.5 | r:4 d6:.5 r | r:2 g#5:.5 a5 r:2',.3,.5,.9)
    s.baj('contra',A,[[(0,1.6,0,1),(2,.4,0,.5),(3,1.4,'k',.7)],[(0,2.2,0,.9),(3.5,.5,'k',.6),(4.25,.75,'a',.6)]],.6)
    s.bat('tom','x.....-...o.........',.5,.25);s.bat('clave','.......-.....-......',.4,.25,.4);s.bat('shk','..-...o...-...o...-.',.5,.25,-.4);return s.fin('cueva',.8)
def ciudad():# danza de mercado, dórico, laúd y oboe
    s=T(126,4,24);A=['Gm','F','C/E','Gm','Bb','F/A','C','Dm']*2+['Eb','Bb/D','Cm7','Gm','Eb','F','Dsus','D']
    s.colch('laud',A,.5,60,.25,ritmo=[(0,.3,1),(.75,.25,.6),(1.5,.4,.9),(2.5,.3,.7),(3,.25,.5),(3.5,.4,.8)],pan=-.3)
    s.mel('oboe','g4:.5 d5:1 c#5:.25 d5 bb4:.5 c5 d5 g4 | a4:.75 f4:.25 a4:.5 c5:1.5 a4:.5 bb4 | c5:.5 e5 g5:.75 e5:.25 c5:.5 d5 e5:1 | d5:2.5 r:.5 bb4 c5 | d5:.75 f5:.25 bb5:1 a5:.5 f5 d5 f5 | c5:.5 d5 f5:1.5 e5:.5 d5 c5 | e5:.75 d5:.25 c5:.5 g4 c5:1 d5:.5 e5 | d5:1.5 a4:.5 r:1 d5:.5 f5',.55,.1,.35)
    s.mel('flauta','g5:.5 d6:1 c#6:.25 d6 bb5:.5 a5 g5 d5 | f5:.75 a5:.25 c6:.5 a5 f5:1 r:.5 g5 | e5:.5 g5 c6:.75 b5:.25 c6:.5 g5 e5 c5 | d5:.5 e5 g5:2 r:1 | bb5:.75 a5:.25 bb5:.5 d6 f5:1 g5:.5 a5 | c6:1.5 a5:.5 f5 e5 f5 a5 | g5:.75 e5:.25 c5:.5 e5 g5:1 e5 | f5:.5 d5 a4:1 r:2',.45,.25,.4,t0=32)
    s.mel('oboe','g5:1.5 f5:.5 eb5 g5 bb5:1 | f5:2 d5:.5 c5 bb4:1 | eb5:1 g5:.5 f5 eb5 d5 c5 eb5 | d5:2.5 r:.5 g4 bb4 | eb5:1 g5:1.5 bb5:.5 a5 g5 | a5:1 c6:.5 a5 f5:1 g5:.5 a5 | g5:1.5 a5:.5 g5 e5 d5:1 | f#5:2 r:2',.5,.1,.4,t0=64)
    s.colch('cuer',A[8:],.24,65,.4,t0=32);s.baj('bajo',A,[[(0,.7,0,1),(1.5,.5,'k',.8),(2.5,.9,'o',.7),(3.5,.5,'a',.7)],[(0,1.2,0,1),(1.5,.4,0,.5),(2,.4,'t',.7),(2.5,.8,'k',.85),(3.5,.4,'o',.6)]],.72)
    s.bat('tom','x..o..x...o.x...',.5,.25);s.bat('pan','..x...x...x..ox.',.4,.25,.3);s.bat('palma','....x.......x..-',.35,.25,-.2,comp=64,desde=32);return s.fin('ciudad',.9)
def lago():# nocturno: arpa, coro, celesta
    s=T(66,4,16);A=['Am','Fmaj7','Dm7','E7b9','Am/C','Fmaj7','Bm7b5','E7','Fmaj7','G6','Em7','Am7','Dm7','Bblid','Esus','E7b9']
    s.mel('arpa','a2:.5 e3 b3 c4 e4 b4:1.5 | f2:.5 c3 a3 e4 r c4 a3:1 | d3:.5 a3 c4 f4:1 e4:.5 c4:1 | e2:.5 b2 g#3 d4 f4:1 d4 | c3:.5 e3 a3 b3 e4:1.5 r:.5 | f2:.5 c3 g3 a3 e4 c5:1.5 | b2:.5 f3 a3 d4 a4:1 f4 | e3:.5 b3 d4 g#4 b4:2',.55,-.3,.7);
    s.mel('arpa','f2:.5 c3 a3 e4 g4 c5:1.5 | g2:.5 d3 b3 e4:1 d4:.5 b3:1 | e2:.5 b2 g3 d4 g4 b4:1.5 | a2:.5 e3 c4 g4:1 e4:.5 c4:1 | d3:.5 a3 f4 a4 c5:2 | bb2:.5 f3 d4 e4 a4:2 | e3:.5 a3 b3 e4 a4:2 | e2:.5 b2 g#3 d4 f4 g#4 b4:1',.55,-.3,.7,t0=32)
    s.colch('coro',A,.3,60,.7);s.mel('oboe','r:2 e4:.5 b4:.75 bb4:.25 b4:.5 | c5:2 a4:1 e4 | f4:1.5 g4:.5 a4:1 c5 | b4:3 r:1 | e5:1.5 d5:.5 c5:1 b4 | a4:1.5 g4:.5 e4:2 | d5:1 c5:.5 b4 a4:1 f4 | g#4:3 r:1 | a4:1 c5:.5 e5 g5:1.5 f5:.5 | e5:1 d5:.5 b4 g4:2 | b4:1 d5:.5 g5:1.5 f#5:.5 g5 | e5:3 r:1 | f5:1.5 e5:.5 d5:1 a4 | e5:1.5 d5:.5 bb4:2 | a4:1 b4:3 | g#4:3 r:1',.42,.15,.6)
    s.mel('cel','r:3 b5:.5 e6 | r:4 | r:2.5 a5:.5 e6:1 | r:4',.28,.5,.9);s.baj('contra',A,[[(0,3.2,0,1)],[(0,1.8,0,.9),(2.5,1.4,'k',.6)]],.45);return s.fin('lago',.75)
def baile():# vals fantasma, 3/4 a 138
    s=T(138,3,40);A=['Am','Am','E7/B','E7','E7/G#','E7','Am','Am','Dm','Dm','Am/C','Am','B7','B7','E7','E7','Am','Am','E7/B','E7','E7/G#','E7','Am','A7','Dm','Dm','Am/E','F','Bm7b5','E7','Am','Am','F','F','C/E','C','Dm','G#dim7','Am/E','E7']
    s.colch('pizz',A,.55,60,.35,ritmo=[(1,.3,1),(2,.3,.75)],pan=-.2);s.baj('contra',A,[[(0,.9,0,1)],[(0,.7,'k',.8),(2.5,.4,'a',.4)],[(0,.9,0,.95)],[(0,.6,0,.9),(2,.6,'k',.5)]],.7)
    s.mel('cuer','e5:1.5 d#5:.5 e5:1 | c5:2 a4:1 | g#4:1.5 a4:.5 b4:1 | e5:3 | d5:1.5 c#5:.5 d5:1 | b4:2 g#4:1 | a4:1 c5 e5 | a5:3 | f5:1.5 e5:.5 f5:1 | a5:2 d5:1 | e5:1.5 d5:.5 c5:1 | a4:3 | d#5:1 f#5 a5 | g5:1.5 f#5:.5 d#5:1 | e5:3 | r:3 | e5:1.5 d#5:.5 e5:1 | c6:2 a5:1 | b5:1 g#5 e5 | d5:3 | f5:1.5 e5:.5 d5:1 | b4:1 g#5:2 | a5:3 | g5:2 e5:1 | f5:1 a5 d6 | c6:1.5 b5:.5 a5:1 | e5:2 c5:1 | a5:2 f5:1 | d5:1 f5 b4 | g#4:1 b4 d5 | c5:1.5 b4:.5 a4:1 | a4:3 | c6:2 a5:1 | f5:1 g5 a5 | g5:2 e5:1 | c5:3 | f5:1 e5 d5 | b5:1.5 g#5:.5 f5:1 | e5:2 a5:1 | g#5:3',.5,.1,.5)
    s.mel('cel','r:3 | r:1 e6:.5 c6 a5:1 | r:3 | r:1 b5:.5 g#5 e5:1 | r:3 | r:1 d6:.5 b5 g#5:1 | r:3 | r:1 e6 c6',.34,.45,.6);s.mel('cel','a5:1 r:2 | r:1 e6:.5 c6 a5:1 | r:3 | r:1 b5:.5 g#5 e5:1',.34,.45,.6,t0=48);s.mel('clar','a4:3 | c5 | c5 | e5 | a4 | b4 | c5:2 e5:1 | d5:3',.36,-.3,.5,t0=96)
    s.bat('redo','.oo',.28,1);return s.fin('baile',.85)
def batalla():# 7/8+... 4/4 a 158, cuerda en riff sincopado y metales
    s=T(158,4,32);A=['Dm','Dm','Bb','C','Dm','Dm','Eb','Asus','Dm','F','Gm','Bb','Eb','Gm','A','A','Bb','C','Am','Dm','Gm','C','F','A/C#','Bbmaj7','Am7','Gm7','F','Eb','Eb','Asus','A']
    rf='d3:.75 d3:.25 a3:.5 g#3:.25 a3 d3:.5 f3 e3:.25 f3 g3:.5 | d3:.75 d3:.25 a3:.5 c4:.25 a3 g3:.5 f3 d3 c3 | bb2:.75 bb2:.25 f3:.5 e3:.25 f3 bb2:.5 d3 f3 g3 | c3:.75 c3:.25 g3:.5 f3:.25 g3 c4:.5 g3 e3 c3'
    s.mel('cuer',rf+' | d3:.75 d3:.25 a3:.5 g#3:.25 a3 d3:.5 f3 e3:.25 f3 g3:.5 | d3:.75 d3:.25 a3:.5 c4:.25 a3 g3:.5 f3 d3 f3 | eb3:.75 eb3:.25 bb3:.5 a3:.25 bb3 g3:.5 eb3 g3 bb3 | a2:.75 a2:.25 e3:.5 d3:.25 e3 a3:.5 e3 d3 c#3',.6,-.25,.25,leg=.7)
    s.mel('metal','d4:.5 a4:1 g#4:.25 a4 f4:.5 e4 d4:1 | r:.5 c4 d4 f4 a4:1.5 g4:.5 | f4:1 d4:.5 bb3 d4:1 f4 | e4:1.5 g4:.5 c5:1 bb4:.5 g4 | a4:.5 d5:1 c#5:.25 d5 a4:.5 g4 f4:1 | r:.5 f4 g4 a4 d5:1.5 c5:.5 | bb4:1 g4:.5 eb4 g4:1 bb4 | a4:3 r:1',.6,.1,.3)
    s.mel('metal','a4:1.5 f4:.5 d4 f4 a4 d5 | c5:1.5 a4:.5 f4:1 c5:.5 d5 | bb4:1 d5:.5 g5:1 f5:.5 d5 bb4 | d5:2 f5:.5 e5 d5 bb4 | g5:1.5 f5:.5 eb5:1 bb4 | d5:1 bb4:.5 g4 bb4:1 d5 | c#5:1.5 e5:.5 a5:2 | a5:.5 r g5 r e5 r c#5 r',.58,.1,.3,t0=32)
    s.colch('cuer',A[:16],.3,62,.35,ritmo=[(0,1.2,1),(1.5,.9,.8),(3,.8,.9)]);s.colch('cuer',A[16:],.36,64,.45,t0=64)
    s.mel('flauta','d5:2 f5:1 bb5 | g5:2.5 e5:.5 c5:1 | c5:1 e5 a5:1.5 g5:.5 | f5:3 r:1 | bb5:1.5 a5:.5 g5:1 d5 | e5:1 g5:.5 c6:1.5 bb5:.5 g5 | a5:2 f5:1 c5 | e5:3 r:1 | d5:1 f5:.5 a5:1.5 bb5:.5 a5 | g5:2 e5:1 c5 | bb4:1 d5:.5 f5:1.5 g5:.5 f5 | c5:3 r:1 | bb4:.5 eb5 g5:1 bb5:1.5 g5:.5 | f5:1 eb5 bb4 g4 | d5:2 e5 | c#5:1 e5 g5 a5',.5,.15,.4,t0=64);s.mel('trompa','f4:2 d4 | e4:3 g4:1 | e4:2 c4 | a4:3 r:1 | d5:2 bb4 | c5:3 g4:1 | c5:2 a4 | a4:2 c#5 | d5:4 | c5 | bb4 | a4 | bb4 | g4 | e4:2 a4 | a4:4',.42,-.3,.4,t0=64)
    s.baj('bajo',A,[[(0,.65,0,1),(.75,.2,0,.6),(1.5,.45,'o',.85),(2.25,.6,0,.9),(3,.4,'k',.7),(3.5,.4,'o',.7)],[(0,.9,0,1),(1.25,.2,0,.5),(1.5,.45,'k',.9),(2.5,.45,'o',.9),(3.25,.3,'k',.6),(3.5,.45,'a',.85)]],.85)
    s.bat('bombo','x..x..o.x.o.....|x..x..o.x..o..o.',.75,.25);s.bat('caja','....x..-.-..x...|....x..-....x.oo',.62,.25);s.bat('char','x-o-x-o-',.7,.25,.3);s.bat('plato','x'+'.'*31,.6,1);s.bat('tim','x'+'.'*14+'o',.45,1);return s.fin('batalla',1.02)
def jefe():# 7/4 pesante -> doble
    s=T(150,7,16);A=['Cm','Cm','Ablid','G7b9','Cm','Ebm','Bbm','G7b9','Fm','Dbmaj7','Cm/G','G','Ab','Bb','F#dim7','G7b9']
    s.mel('contra','c2:.75 c2:.25 g2:.5 f#2 g2 c3:1 bb2:.5 g2 eb2 f2 f#2 g2 bb2 | c2:.75 c2:.25 eb2:.5 g2 f#2 f2:1 eb2:.5 c2 bb1 c2 eb2 f2 f#2 | ab1:.75 ab1:.25 eb2:.5 d2 eb2 ab2:1 g2:.5 eb2 c2 d2 eb2 g2 d2 | g1:.75 g1:.25 d2:.5 f2 ab2 g2:1 f2:.5 d2 b1 d2 f2 ab2 b2',.75,0,.2,leg=.75)
    s.mel('contra','f2:.75 f2:.25 c3:.5 b2 c3 ab2:1 f2:.5 c2 eb2 e2 f2 ab2 c3 | db2:.75 db2:.25 ab2:.5 g2 ab2 f2:1 db2:.5 ab1 c2 db2 f2 ab2 g2 | g2:.75 g2:.25 c3:.5 b2 c3 eb3:1 d3:.5 c3 g2 eb2 d2 c2 g1 | g1:.75 g1:.25 d2:.5 g2 b2 d3:1 b2:.5 g2 f2 d2 b1 g1 ab1',.75,0,.2,t0=56,leg=.75)
    s.mel('metal','r:7 | c4:1 g4:1.5 f#4:.5 g4:1 eb4 c4 d4 | eb4:1.5 d4:.5 c4:2 g4:1 ab4 c5 | b4:3 ab4:1 g4 f4 d4 | c5:1 g5:1.5 f#5:.5 g5:1 eb5 c5 bb4 | bb4:2 gb4:1 eb4:2 f4:1 gb4 | f4:1.5 db4:.5 bb3:1 db4 f4 bb4 db5 | b4:4 d5:1 f5 ab5',.6,.1,.35)
    s.mel('coro','c5:2 ab4:1.5 f4:.5 g4:1 ab4 c5 | db5:3 c5:1 ab4 f4 ab4 | g4:2 c5:1.5 eb5:.5 d5:1 c5 g4 | b4:4 d5:3 | c5:2 eb5:1.5 ab5:.5 g5:1 eb5 c5 | d5:3 f5:2 bb4 | c5:2 eb5 f#5 a5:1 | ab5:3 f5:2 d5:1 b4',.62,0,.5,t0=56);s.mel('trompa','ab4:4 c5:3 | f4:4 ab4:3 | eb4:4 g4:3 | d4:4 g4:3 | eb4:4 ab4:3 | f4:4 d4:3 | a4:4 c5:3 | b4:7',.5,-.3,.4,t0=56)
    s.colch('cuer',A,.36,60,.35,ritmo=[(0,.4,1),(1,.3,.6),(1.5,.4,.9),(3,.4,1),(4,.4,.8),(5,.3,.6),(5.5,.4,.9),(6.5,.3,.7)])
    s.bat('bombo','x..x..o.....x...x..x..o.x...',.85,.25);s.bat('caja','....x..-....x...-...x...x.oo',.62,.25);s.bat('tim','x.....o.......',.6,.5);s.bat('char','x-o-x-o-',.6,.25,.3);s.bat('plato','x.............',.6,1);return s.fin('jefe',1.05)
def canto():# marcha de camino al atardecer: los tres juntos
    s=T(104,4,24);A=['D','A/C#','Bm','G','D/F#','G','Em7','A','D','A/C#','Bm','F#m','G','D/F#','Em7','Asus','Bm','G','D','A','Bblid','C','D','D']
    s.mel('guit','d3:.5 a3 d4 f#4 a4:1 f#4:.5 d4 | c#3:.5 a3 e4:1 c#4:.5 a3 e3:1 | b2:.5 f#3 d4 f#4 b4:1 f#4 | g2:.5 d3 b3 d4 a4:1.5 g4:.5 | f#3:.5 a3 d4:1.5 a3:.5 f#4:1 | g2:.5 d3 g3 b3 d4:1 g4 | e3:.5 b3 d4 g4 b4:1 g4 | a2:.5 e3 a3 c#4 e4:2',.55,-.3,.35);s.colch('guit',A[8:],.36,60,.3,ritmo=[(0,.7,1),(1.5,.4,.7),(2,.4,.5),(2.5,.7,.9),(3.5,.4,.6)],pan=-.3,t0=32)
    s.mel('trompa','d4:1 a4:1.5 g#4:.5 a4:1 | e4:1.5 f#4:.5 a4:1 c#5 | d5:2 b4:1 f#4 | a4:1 g4:.5 b4:1.5 r:1 | f#4:1 a4:.5 d5:1.5 c#5:.5 a4 | b4:2 g4:1 d4 | e4:1 g4:.5 b4:1.5 d5:1 | c#5:3 r:1',.56,0,.45)
    s.mel('flauta','a5:1.5 g#5:.5 a5:1 d5 | e5:1 c#5:.5 e5 a5:2 | f#5:1.5 e5:.5 d5:1 b4 | c#5:2 a4:1 e5 | d5:1 b4:.5 d5 g5:1.5 f#5:.5 | f#5:1 d5 a4 d5 | b4:1 e5:.5 g5:1.5 b5:1 | a5:3 r:1 | b5:1.5 a5:.5 f#5:1 d5 | g5:1 b5 d6:1.5 b5:.5 | a5:2 f#5:.5 e5 d5:1 | e5:3 c#5:1 | d5:1 f5:.5 bb5:1.5 a5:.5 f5 | e5:1 g5 c6:1.5 bb5:.5 | a5:4 | r:4',.48,.2,.45,t0=32)
    s.mel('trompa','f#4:2 a4 | e4:2 c#5 | d5:2 b4 | a4:4 | g4:2 b4 | a4:2 f#4 | g4:4 | a4:2 e4 | d5:2 f#4 | b4 d5 | a4:4 | c#5 | d5:2 bb4 | c5:2 g4 | a4:4 | r',.4,-.2,.45,t0=32);s.colch('cuer',A,.3,64,.5)
    s.baj('bajo',A,[[(0,1.3,0,1),(1.5,.4,'k',.7),(2.5,1,'o',.75),(3.5,.4,'a',.6)],[(0,.8,0,1),(1.5,.9,0,.7),(2.5,.4,'t',.7),(3,.9,'k',.8)]],.7);s.bat('caja','x--o--x-o-x--oo-',.24,.25,.1);s.bat('bombo','x.....o.x.......',.5,.25);s.bat('shk','o-x-',.6,.25,-.3);return s.fin('canto',.92)
def mambolas():# la voz del Caos: todo tiembla medio tono; caja de música y coro
    s=T(72,5,10);A=['Dm','G#dim','Dm','C#+','Bblid','Em7b5','Eblid','G#dim7','C#+','A7b9'];AC['m7b5']=(0,3,6,10)
    s.colch('coro',A,.4,58,.8);s.mel('cel','d5:.5 a5 g#5 a5 r d6 c#6 d6 r:1 | g#5:.5 d6 c#6 d6 r b5 r:2 | d5:.5 a5 g#5 a5 bb5 a5 g#5 g5 f#5 f5 | f5:.5 a5 r c#6 r:3 | e5:.5 bb5 a5 bb5 r f6 e6 r:1.5 | e5:.5 g5 bb5 d6 r:3 | a5:.5 eb6 d6 eb6 r g5 r:2 | b5:.5 g#5 f5 d5 r:3 | c#5:.5 f5 a5 c#6 f6 r:2.5 | a5:.5 g5 e5 c#5 bb4 a4 r:2',.5,.2,.7)
    s.mel('contra','d2:3 g#2:2 | g#1:5 | d2:3 c#2:2 | c#2:5 | bb1:4 a1:1 | e2:5 | eb2:3 a1:2 | g#1:5 | c#2:5 | a1:5',.5,0,.4);s.mel('clar','r:5 | r:2 b3:1.5 bb3:.5 b3:1 | r:5 | a3:2 g#3:1 a3:2 | r:5 | bb3:1 d4 c#4:.5 d4:1.5 r:1 | r:5 | f4:2 e4:.5 f4 d4:2 | r:5 | c#4:4 r:1',.45,-.4,.6);s.bat('moneda','x.-..........o......',.4,.25,.4,rev=.6);s.bat('tim','x.........',.4,.5);return s.fin('mambolas',.8)
def taberna():
    s=T(120,3,32);A=['G','G','C/G','G','Em','Am','D7','D7','G','B7','Em','C','G/D','D7','G','G','C','C','G/B','G','A7','A7','D','D7','C','Cm6','G/D','E7','Am7','D7','G','G']
    s.colch('guit',A,.5,59,.25,ritmo=[(1,.4,1),(2,.3,.7),(2.5,.3,.45)],pan=-.3);s.baj('bajo',A,[[(0,1.2,0,1)],[(0,.8,'k',.85),(2.5,.4,'a',.5)],[(0,1,0,1),(2,.5,'t',.5)],[(0,.8,'k',.8),(1.5,.4,0,.4)]],.75)
    s.mel('clar','d4:1 g4 b4 | d5:1.5 c#5:.5 d5:1 | e5:1 c5 g4 | b4:2 a4:.5 g4 | g4:1 b4 e5 | c5:1.5 b4:.5 a4:1 | f#4:1 a4 c5 | a4:2 r:1 | d5:1 g5 d5 | d#5:1.5 f#5:.5 b4:1 | g5:1 e5 b4 | c5:1.5 d5:.5 e5:1 | d5:1 b4 g4 | c5:.5 b4 a4:1 f#4 | g4:3 | r:3',.55,.1,.3);s.mel('flauta','e5:1 g5 c6 | b5:1.5 a5:.5 g5:1 | d5:1 g5 b5 | d6:2 b5:1 | c#6:1 a5 e5 | g5:1.5 f#5:.5 e5:1 | f#5:1 a5 d6 | c6:2 a5:1 | g5:1 e5 c5 | eb5:1 g5 c6 | b5:1.5 a5:.5 g5:1 | g#5:1 b5 e5 | a5:1 c6 e5 | f#5:1 a5 c6 | b5:1 a5 g5 | g5:2 r:1',.45,.2,.35,t0=48)
    s.bat('palma','.xo',.24,1,-.2);s.bat('bombo','x..',.4,1);return s.fin('taberna',.85)
def victoria():
    s=T(132,4,8);A=['D','G','Em7','A','Bm','G','Bblid','C'];s.mel('metal','d4:.5 a4:1 g#4:.25 a4 d5:1.5 r:.5 | b4:.75 c#5:.25 d5:1 b4 g4 | g4:.5 b4 e5:1.5 d5:.5 b4:1 | c#5:3 r:1 | d5:1.5 c#5:.5 b4:1 f#4 | b4:.5 d5 g5:1.5 f#5:.5 d5:1 | f5:1.5 d5:.5 bb4:1 f4 | g4:1 c5 e5:2',.55,.1,.4);s.colch('cuer',A,.36,62,.4);s.baj('bajo',A,[[(0,.7,0,1),(1.5,.5,'k',.8),(2.5,.9,'o',.8),(3.5,.4,'a',.6)]],.75);s.colch('guit',A,.4,60,.3,ritmo=[(0,.5,1),(1.5,.4,.8),(2.5,.4,.7),(3,.4,.5),(3.5,.4,.8)],pan=-.3);s.bat('caja','....x.......x.--',.3,.25);s.bat('bombo','x.....x.o.......',.5,.25);s.bat('shk','x-o-',.6,.25,.3);return s.fin('victoria',.9)
F=[titulo,azotea,playa,cueva,ciudad,lago,baile,batalla,jefe,canto,mambolas,taberna,victoria]
def _c(i): return F[i]()
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    ix=[i for i,f in enumerate(F) if len(sys.argv)<2 or f.__name__ in sys.argv[1:]]
    with Pool(13) as p:
        for r in p.imap_unordered(_c,ix): print(*r)
