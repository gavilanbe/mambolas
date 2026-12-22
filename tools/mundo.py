from kit import *
import json
def rnd(s): return np.random.default_rng(s)
def ruido(h,w,p,s,ox=0,oy=0):
    R=rnd(s);G=R.random((h//p+3,w//p+3));y,x=np.mgrid[0:h,0:w]/p;iy,ix=y.astype(int),x.astype(int);fy,fx=y-iy,x-ix;fy=fy*fy*(3-2*fy);fx=fx*fx*(3-2*fx)
    return (G[iy,ix]*(1-fx)+G[iy,ix+1]*fx)*(1-fy)+(G[iy+1,ix]*(1-fx)+G[iy+1,ix+1]*fx)*fy
def voro(h,w,px,py,s,trabado=False):
    R=rnd(s);nh,nw=h//py+4,w//px+4;J=R.random((nh,nw,2));C=R.random((nh,nw));y,x=np.mgrid[0:h,0:w];iy,ix=y//py+1,x//px+1
    d1=np.full((h,w),1e9);d2=d1.copy();cid=np.zeros((h,w));cx=np.zeros((h,w));cy=cx.copy()
    for a in(-1,0,1):
        for b in(-1,0,1):
            gy,gx=np.clip(iy+a,0,nh-1),np.clip(ix+b,0,nw-1);qx=(gx-1+.2+.6*J[gy,gx,0]+(.5*(gy%2) if trabado else 0))*px;qy=(gy-1+.25+.5*J[gy,gx,1])*py
            d=((x-qx)/px)**2+((y-qy)/py)**2;m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));cid=np.where(m,C[gy,gx],cid);cx=np.where(m,(x-qx)/px,cx);cy=np.where(m,(y-qy)/py,cy);d1=np.where(m,d,d1)
    return np.sqrt(d2)-np.sqrt(d1),cid,cx,cy
def corre(a,dy,dx,f=False):
    b=np.full_like(a,f);h,w=a.shape;b[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]=a[max(0,-dy):h-max(0,dy),max(0,-dx):w-max(0,dx)];return b
def dist(m,n):
    d=np.where(m,0,n).astype(float)
    for i in range(1,n):
        k=corre(m,1,0)|corre(m,-1,0)|corre(m,0,1)|corre(m,0,-1)
        if i%2: k|=corre(m,1,1)|corre(m,-1,-1)|corre(m,1,-1)|corre(m,-1,1)
        nu=k&~m;d[nu]=i;m=m|k
    return d
def blur(a,r):
    for ax in(0,1):
        p=np.pad(a,[(r+1,r) if i==ax else (0,0) for i in(0,1)],mode='edge');c=np.cumsum(p,ax);a=(np.take(c,range(2*r+1,c.shape[ax]),ax)-np.take(c,range(0,c.shape[ax]-2*r-1),ax))/(2*r+1)
    return a
def tono(R,v): return R[np.clip(v,0,len(R)-1).astype(int)]
def B(h,w): y,x=np.mgrid[0:h,0:w];return BAY[y%4,x%4]
TEMAS={
 'costa':dict(hierba='#7cb048',tierra='#c89c60',arena='#ecd498',roca='#b89878',agua='#2c88b8',losa='#b0a498'),
 'ciudad':dict(hierba='#70ac48',tierra='#b89060',arena='#e0c890',roca='#a09488',agua='#3888b0',losa='#b8a890'),
 'cueva':dict(hierba='#588858',tierra='#8c7460',arena='#c0a478',roca='#7c6c74',agua='#1c7090',losa='#8c8494'),
 'carcel':dict(hierba='#588858',tierra='#8c7460',arena='#c0a478',roca='#706c80',agua='#1c7090',losa='#8a8898'),
 'noche':dict(hierba='#3c7c60',tierra='#7c6c70',arena='#a09890',roca='#647088',agua='#2c5c98',losa='#8890a8'),
 'otono':dict(hierba='#a4a848',tierra='#b88858',arena='#d8c088',roca='#a08c84',agua='#4090a8',losa='#a8a0a4'),
 'cumbre':dict(hierba='#88a070',tierra='#a89088',arena='#d8c088',roca='#8888a0',agua='#4090a8',losa='#b4b0c4'),
 'azotea':dict(hierba='#4c9048',tierra='#a86850',arena='#d8c088',roca='#8a8088',agua='#4090a8',losa='#b06c54')}
class Mapa:
    def __init__(s,n,w,h,f,t,sem=1): s.n=n;s.w=w;s.h=h;s.g=np.full((h,w),f);s.t=t;s.sem=sem;s.deco=[];s.bocas=[];s.extra={}
    def r(s,c,x,y,w,h): s.g[y:y+h,x:x+w]=c;return s
    def e(s,c,cx,cy,rx_,ry_):
        y,x=np.mgrid[0:s.h,0:s.w];s.g[((x+.5-cx)/rx_)**2+((y+.5-cy)/ry_)**2<=1]=c;return s
    def cam(s,c,pts,an=2,sobre=None):
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
            n=int(max(abs(x1-x0),abs(y1-y0))*3)+1
            for i in range(n+1):
                x=x0+(x1-x0)*i/n;y=y0+(y1-y0)*i/n
                for a in range(int(round(y-an/2)),int(round(y+an/2))):
                    for b in range(int(round(x-an/2)),int(round(x+an/2))):
                        if 0<=a<s.h and 0<=b<s.w and(sobre is None or s.g[a,b] in sobre): s.g[a,b]=c
        return s
    def d(s,*l):
        for t in l: s.deco.append([t[0],float(t[1]),float(t[2])])
        return s
    def siembra(s,tipos,en,n,lejos=1.5,sem=0,sep=2.0,zona=None):
        R=rnd(s.sem*7+sem);ok=0
        for _ in range(n*14):
            x,y=R.random()*s.w-.5,R.random()*s.h-.3;ix,iy=int(round(x)),int(round(y))
            if zona and not(zona[0]<=x<=zona[2] and zona[1]<=y<=zona[3]): continue
            a=s.g[max(0,int(y+.5-lejos)):int(y+1.5+lejos),max(0,int(x+.5-lejos)):int(x+1.5+lejos)]
            if any(q[0]<=x<=q[2] and q[1]<=y<=q[3] for q in s.extra.get('sin',[])): continue
            if a.size==0 or not np.isin(a,list(en)).all(): continue
            if any((x-d[1])**2+((y-d[2])*1.3)**2<sep*sep for d in s.deco): continue
            s.deco.append([tipos[R.integers(len(tipos))],round(float(x),2),round(float(y),2)]);ok+=1
            if ok>=n: break
        return s
    def pinta(s):
        W,H=s.w*16,s.h*16;t=TEMAS[s.t];S=s.sem*100;b=B(H,W);yy,xx=np.mgrid[0:H,0:W]
        wx=(ruido(H,W,13,S)-.5)*9+(ruido(H,W,5,S+1)-.5)*4;wy=(ruido(H,W,13,S+2)-.5)*9+(ruido(H,W,5,S+3)-.5)*4
        chars=[c for c in np.unique(s.g)];nat=set('.,:~#oh=');up=np.kron(s.g,np.ones((16,16),'U1')) if False else np.repeat(np.repeat(s.g,16,0),16,1)
        best=np.full((H,W),-1.);T=np.full((H,W),' ')
        for c in chars:
            f=blur((up==c).astype(float),6) if c in nat else (up==c)*1.
            if c in nat: f=f[np.clip(yy+wy,0,H-1).astype(int),np.clip(xx+wx,0,W-1).astype(int)]
            else: f=f*1.6
            m=f>best;best=np.where(m,f,best);T=np.where(m,c,T)
        img=np.zeros((H,W,3));n1=ruido(H,W,28,S+4)*.6+ruido(H,W,11,S+5)*.4;R=rnd(S+6)
        def ramp(k,n=7,**q): return rampa(t[k],n,**q)
        # hierba
        G=ramp('hierba',8,osc=.42,cla=.7);v=3.6+np.round((n1-.5)*5+b*.9)*.6;blade=R.random((H,W))<.05
        for dy,dv in((0,1.5),(1,.8),(2,-1.1)): v=np.where(corre(blade,dy,0),3.9+dv+np.round((n1-.5)*3),v)
        mota=R.random((H,W))<.006
        for dx,dy in((0,0),(1,0),(0,1),(2,1),(-1,1)): v=np.where(corre(mota,dy,dx),5.6-dy*1.6,v)
        fl=(R.random((H,W))<.0016)&(n1>.54);hi=tono(G,v)
        for (dx,dy),c in{(0,0):'#f8e070',(1,0):'#ffffff',(-1,0):'#ffffff',(0,1):'#ffffff',(0,-1):'#ffffff'}.items(): hi[corre(fl,dy,dx)]=hexa(c)*(.62 if s.t=='noche' else 1)
        img[:]=hi
        sel=T=='o'
        if sel.any():
            O=rampa('#4c6a50' if s.t=='noche' else '#8a8048',8,osc=.4,cla=.6);v=3+(n1-.5)*5+b;h_=R.random((H,W))<.05;k=tono(O,v)
            for dx,dy,c in((0,0,5.5),(1,0,4.5),(1,1,2)): k[corre(h_,dy,dx)]=O[int(c)]
            img[sel]=k[sel]
        # tierra
        sel=T==','
        if sel.any():
            O=ramp('tierra',8,osc=.45,cla=.6);v=4+np.round((n1-.5)*4+b*.8)*.7;k=tono(O,v);p=R.random((H,W))<.012
            for dx,dy,c in((0,0,6),(1,0,5),(0,1,2),(1,1,2)): k[corre(p,dy,dx)]=O[c]
            q=R.random((H,W))<.03;k[q]=O[3];img[sel]=k[sel]
            hb=(T=='.')|(T=='o');bo=sel&(corre(hb,1,0)|corre(hb,2,0));img[bo]=O[1];bo=sel&(corre(hb,-1,0)|corre(hb,0,1)|corre(hb,0,-1));img[bo]=O[2]
        # arena
        sel=T==':'
        if sel.any():
            O=ramp('arena',8,osc=.5,cla=.7);on=np.sin((yy+ruido(H,W,34,S+40)*30+np.sin(xx/17)*3)*.55);zz=ruido(H,W,24,S+41)>.56;v=4.7+(n1-.5)*2.2+((on>.8)&zz)*-1+((on<-.86)&zz)*.8+b*.5;k=tono(O,v);p=R.random((H,W))<.004
            for dx,dy,c in((0,0,7),(1,0,6),(0,1,2),(1,1,2)): k[corre(p,dy,dx)]=O[c]
            img[sel]=k[sel];hb=T=='.';bo=sel&(corre(hb,1,0)|corre(hb,2,0));img[bo]=O[1]
        # adoquín, losa, baldosa
        sel=T=='P'
        if sel.any():
            O=ramp('losa',8,osc=.4,cla=.6);e,c,cx,cy=voro(H,W,11,8,S+7,True);v=3.4+c*1.7+(n1-.5)*2.4+((cx+cy)<-.42)*1.2-((cx+cy)>.45)*1;v=np.where(e<.12,1,v);k=tono(O,v);mu=(e<.12)&(n1>.6)&(R.random((H,W))<.6)&(s.t!='azotea');k[mu]=G[2]*.8;img[sel]=k[sel]
        for ch,(bw,bh) in{'F':(24,16),'Q':(12,12)}.items():
            sel=T==ch
            if sel.any():
                O=ramp('losa',8,osc=.4,cla=.6);fila=yy//bh;xo=xx+(fila%2)*(bw//2 if ch=='F' else 0);col=xo//bw;c=rnd(S+8).random((H//bh+2,W//bw+3))[fila,col];u,w_=xo%bw,yy%bh
                v=3.3+c*1.5+(n1-.5)*2+b*.4;v=np.where((u==1)|(w_==1),v+1.2,v);v=np.where((u==0)|(w_==0),.8,v);v=np.where((u==bw-1)|(w_==bh-1),v-1.1,v)
                e2,c2,_,_=voro(H,W,30,26,S+9);gr=(e2<.03)&(c2>.55)&(ch=='F');v=np.where(gr,1,v);k=tono(O,v);mu=(n1>.68)&(R.random((H,W))<.35)&(s.t in('carcel','noche','cumbre'));k[mu]=G[2];img[sel]=k[sel]
        sel=np.isin(T,list('TB'))
        if sel.any():
            O=rampa('#a87448' if s.t!='noche' else '#807080',8,osc=.4,cla=.6);fila=yy//8;xo=xx+(fila*37)%64;c=rnd(S+10).random((H//8+2,W//64+3))[fila,xo//64];u,w_=xo%64,yy%8
            v=3.4+c*1.6+np.round(np.sin(xx*.21+np.sin(yy*1.9+c*9)*2)*.7);v=np.where(w_==1,v+1,v);v=np.where((w_==0)|(u==0),.8,v);v=np.where((w_==4)&((u==3)|(u==60)),1,v);img[sel]=tono(O,v)[sel]
        sel=T=='E'
        if sel.any():
            O=ramp('losa',8,osc=.4,cla=.6);w_=yy%8;v=np.where(w_<2,6.4,np.where(w_<6,4.4+(R.random((H,W))<.08),1.2));img[sel]=tono(O,v)[sel]
        sel=T=='A' # alfombra
        if sel.any():
            O=rampa('#a83850' if s.t!='noche' else '#584890',8,osc=.45,cla=.5);v=4+((xx//4+yy//4)%2)*.6+(((xx%16-8)**2+(yy%16-8)**2)<12)*1.6;k=tono(O,v);no=~sel;bo=sel&(dist(no,5)<4);k[bo]=hexa('#e0b850');bo=sel&(dist(no,5)<2);k[bo]=O[1];img[sel]=k[sel]
        # agua
        ag=(T=='~')|(T=='h');s.agua=ag
        marcos=[]
        if ag.any():
            O=ramp('agua',9,osc=.45,cla=1);d=dist(~ag,44)
            for f in range(4):
                ph=f/4;m1=ruido(H,W+64,17,S+20)[:,int(f*3):int(f*3)+W];v=5.4-np.minimum(d,44)/44*3.2+(m1-.5)*1.4+b*.7
                e,c,cx,cy=voro(H,W+48,19,9,S+21);e=e[:,f*2:f*2+W];c=c[:,f*2:f*2+W];l=(e<.075)&(((c*4+f)%4)<2.4);v=np.where(l,v+1.5,v);v=np.where(corre(l,1,0)&~l,v-.7,v)
                k=tono(O,v);osc_=1.6*np.sin(ph*2*math.pi)+ruido(H,W,9,S+22)*2.4
                esp=(d<=1.4+osc_*.5);k[esp]=hexa('#f0fcf8') if s.t!='noche' else hexa('#a8d0e8');e2=(d>4.2+osc_)&(d<5.4+osc_)&(ruido(H,W,6,S+23+0*f)>.42);k[e2]=O[7]
                a=np.zeros((H,W,4),np.uint8);a[...,:3]=q5(k);a[...,3]=ag*255;marcos.append(a)
            tr=~ag&~np.isin(T,list('#W BT'));da=dist(ag,9);w1=tr&(da<=5+ruido(H,W,8,S+24)*3);img[w1]=img[w1]*.8;w2=tr&(da<=1);img[w2]=img[w2]*.72
        if s.extra.get('hielo'): pass
        # roca / muros: tapa y cara
        for ch,HC in(('#',30),('W',30)):
            M=T==ch
            if not M.any(): continue
            O=ramp('roca',9,osc=.30,cla=.7)
            if s.extra.get('muro') and ch=='W': O=rampa(s.extra['muro'],9,osc=.3,cla=.6)
            dv=np.full((H,W),99);cur=np.full(W,99)
            for y in range(H):
                cur=np.where(M[y],0,np.minimum(cur+1,99));dv[y]=cur
            cara=(~M)&(dv<=HC)
            if ch=='#':
                e,c,cx,cy=voro(H,W,13,19,S+11,True);e3,c3,ax,ay=voro(H,W,6,8,S+12);v=3.6+c*2.4-cx*3.2-(cy>.2)*.8+c3*.9-dv/HC*2.1;v=np.where(e<.09,.6,v);v=np.where((e3<.08)&(c>.4),v-1.2,v)
                tap=s.extra.get('tapa','hierba')
                if tap=='roca': e,c,cx,cy=voro(H,W,22,17,S+13);tv=2.2+c*1.3-(cx+cy)*1.2+(n1-.5)*2+b*.5;tv=np.where(e<.06,.8,tv);kt=tono(O,tv)
                elif tap=='negro': kt=np.zeros((H,W,3))+q5(O[0]*.45)
                else: kt=tono(G,3.1+np.round((n1-.5)*5+b*.8)*.6);kt=np.where(blade[...,None],G[5],kt)
            else:
                bh=10;fila=dv//bh;xo=xx+(fila%2)*9;c=rnd(S+14).random((8,W//18+3))[np.minimum(fila,7),xo//18];u,w_=xo%18,dv%bh
                if s.extra.get('madera'): u=xx%12;v=4.2+rnd(S).random(W//12+1)[xx//12]*1.5+np.round(np.sin(dv*.5+xx//12*2)*.4);v=np.where(u==0,1,np.where(u==1,v+1,v));v=np.where((dv>12)&(dv<16),2.2,v);v=np.where(dv==12,6.4,v)
                else: v=3.6+c*1.8+(n1-.5)*1.5;v=np.where((u==1)|(w_==1),v+1.1,v);v=np.where((u==0)|(w_==0),1,v)
                v=v-dv/HC*1.4;v=np.where(dv>HC-3,1.4,v);kt=np.zeros((H,W,3))+q5(O[1]*.62);ed=M&(dist(~M,7)<6);kt[ed]=O[3];ed=M&(dist(~M,7)<2);kt[ed]=O[6]
            img[M]=kt[M];img[cara]=tono(O,v)[cara]
            if ch=='#' and s.extra.get('tapa','hierba')=='hierba':
                fl_=2+(ruido(H,W,3,S+15)*5).astype(int);fr=cara&(dv<=fl_);img[fr]=G[4];fr=cara&(dv==fl_);img[fr]=G[1];br=M&(corre(~M,-1,0)|corre(~M,-2,0));img[br]=G[6]
            elif ch=='#': br=M&(corre(~M,-1,0)|corre(~M,-2,0));img[br]=O[6 if s.extra.get('tapa')!='negro' else 3]
            bo=M&(corre(~M,1,0)|corre(~M,0,1)|corre(~M,0,-1));img[bo]=O[1] if ch=='#' else O[6]
            pie=(~M)&(dv>HC)&(dv<=HC+2);img[pie]*=.45;so=(~M)&(dv>HC+2)&(dv<=HC+7)&~ag;img[so]*=.76
            ladoI=(~M)&(dv>HC)&~ag&(corre(M|cara,0,1)|corre(M|cara,0,2)|corre(M|cara,0,3)|corre(M|cara,0,4));img[ladoI]*=.8
            if ch=='#': s.cara=cara
        if s.extra.get('cielo'): # vacío: nubes
            va=T==' ';yk=(yy*2.6).astype(int);n=(ruido(H*3,W,70,S+30)*.62+ruido(H*3,W,26,S+31)*.28+ruido(H*3,W,9,S+32)*.10)[yk,xx]*.8+yy/H*.22;O=[hexa(c) for c in s.extra['cielo']];k=tono(np.array(O),(n-.25)*len(O)*1.7+b*.8);img[va]=k[va]
            solido=~va;dv=np.full((H,W),99);cur=np.full(W,99)
            for y in range(H): cur=np.where(solido[y],0,np.minimum(cur+1,99));dv[y]=cur
            cara=va&(dv<=34+ruido(H,W,7,S+33)*22-10);RR=ramp('roca',9,osc=.3,cla=.7);e,c,cx,cy=voro(H,W,13,17,S+34,True);v=4.4+c*2-cx*3-dv/34*2.6;v=np.where(e<.09,.6,v);img[cara]=tono(RR,v)[cara]
            bo=solido&(corre(va,1,0)|corre(va,0,1)|corre(va,0,-1)|corre(va,-1,0));img[bo]=RR[7]
        elif (T==' ').any(): img[T==' ']=hexa(s.extra.get('vacio','#0c0a18'))
        for x,y,tipo in s.bocas:
            cx,cy=x*16+8,y*16+15;w_,h_=(12,25) if tipo=='cueva' else (9,23)
            ar=(np.abs(xx-cx)<=w_)&(yy<=cy)&((yy>cy-h_+w_)|((xx-cx)**2+(yy-(cy-h_+w_))**2<=w_*w_));bo=(np.abs(xx-cx)<=w_+3)&(yy<=cy)&((yy>cy-h_+w_)|((xx-cx)**2+(yy-(cy-h_+w_))**2<=(w_+3)**2))&~ar
            RR=ramp('roca',9,osc=.3);k=np.where(((xx+yy)//5%2)[...,None],RR[5],RR[6])
            if tipo=='puerta': k=np.zeros((H,W,3))+hexa('#6a4630')
            img[bo]=k[bo]
            if tipo=='puerta': pl=np.zeros((H,W,3))+hexa('#8a5a38');pl[(xx-cx)%5==0]=hexa('#4c3020');pl[(cy-yy)%9==2]=hexa('#505468');img[ar]=pl[ar]
            else: gra=np.clip((cy-yy)/h_,0,1);img[ar]=(hexa('#2c2438')*(1-gra[...,None])+hexa('#08060f')*gra[...,None])[ar]
        s.T=T;s.img=np.dstack([q5(np.clip(img,0,255)).astype(np.uint8),np.where(ag|((T==' ')&bool(s.extra.get('hueco'))),0,255).astype(np.uint8)]);s.marcos=marcos
        # colisión por casillas de 8 px
        ch=s.h*2;cw=s.w*2;so=np.isin(T,list('#W~h '));
        for a in(getattr(s,'cara',None),): 
            if a is not None: so|=a
        W_=T=='W'
        if W_.any():
            dv=np.full((H,W),99);cur=np.full(W,99)
            for y in range(H): cur=np.where(W_[y],0,np.minimum(cur+1,99));dv[y]=cur
            so|=dv<=30
        c=so.reshape(ch,8,cw,8).mean((1,3))>.5;h8=((T=='h').reshape(ch,8,cw,8).mean((1,3))>.5);a8=((T=='~').reshape(ch,8,cw,8).mean((1,3))>.5)
        s.col=np.where(h8,'h',np.where(a8,'~',np.where(c,'#','.')));return s
M={}
def mapas():
    m=Mapa('azotea',20,15,' ','azotea',3);m.r('W',2,4,16,1).r('Q',3,5,14,7).r('Q',2,5,16,7);m.r('W',2,12,16,1);m.g[5:12,1]='W';m.g[5:12,18]='W';m.r('W',1,4,18,1).r('W',1,12,18,1)
    m.extra=dict(hueco=1,muro='#a89088');m.d(('mesap',10,9),('silla',8.4,9),('silla',11.6,9),('silla',10,7.9),('deposito',4.5,7.6),('antena',15.6,7.2),('maceta',16.6,7.4),('maceta',2.9,11),('maceta',16.8,11),('caja',14.4,7.2),('antena',7,7));M['azotea']=m
    m=Mapa('playa',44,30,'#','costa',1);m.r(':',0,8,44,22);m.r('~',0,22,44,8);m.e('~',3,20,7,6);m.e('~',22,27,9,5.6);m.e(':',30,21,12,4);m.r('#',0,0,44,6).r('#',0,6,6,5).e('#',15,5,5,3.4).e('#',27,5,3,2.6).r('#',41,0,3,17);m.e('.',30,10,8,2.6);m.e('.',9,12,3,1.4);m.cam(',',[(30,12),(37,10.5)],2);m.e('~',38,26,7,5)
    m.bocas=[(37,9,'cueva')];m.d(('pecio',17.5,18.2),('chabola',29,11.3),('ancla',22.8,20.2),('palma',7,13),('palma',10.5,12),('palma',24,11),('palma',34.5,13),('barca',34,17.6),('nasa',32.2,11.4),('nasa',33,11.8),('barril',26.2,11.6),('caja',13,20.4),('barril',21.4,16.6),('caja',22.3,17.3),('roca',6.5,17),('rocag',39,14),('roca',25,20.8),('mata',26,8.9),('mataf',32.6,8.8),('mata',34.3,8.7),('menhir',35,10),('matas',12.2,10.8),('matas',20,10.4),('saco',12.2,19.6),('cartel',36,11.6),('rocag',10,20),('roca',40,18));m.siembra(['mata','palma','mataf','mata'],'#',26,1);m.siembra(['matojo','matojo','concha'],':.',26,1.2,5,1.6);M['playa']=m
    m=Mapa('cueva',34,30,'#','cueva',2);m.extra=dict(tapa='negro');m.r(':',14,23,6,7).e(':',17,22,8,4.4).r(':',8,14,4,9).e(':',9,13,6,3).e(':',24,14,7,4).cam(':',[(12,13),(20,13)],3).r(':',22,4,8,9).e(':',14,6,9,3.6).r(':',12,4,14,4)
    m.r(':',10,11,10,5);m.r('#',20,16,3,4);m.r('~',15,10,1,7);m.r('~',21,8,10,1);m.e('~',26,16.5,3.4,1.6);m.e('~',12,24,2.2,1.6);m.e('~',7,12,2.2,1.4);m.r('#',12,9,8,1)
    m.d(('nasa',12,13),('nasa',9,20.6),('rocan',22,22.8),('seta',11,19.8),('setaa',20.4,21),('setaa',6.2,15.4),('rocan',28.8,12.6),('barril',27.6,13),('barril',25,12),('setaa',22.6,17.2),('ancla',19,6.8),('barril',7.4,6.4),('caja',8.2,7.4),('saco',9.2,7.6),('menhir',28.6,6.2),('rocan',12,7.6));M['cueva']=m
    m=Mapa('plaza',44,36,'P','ciudad',4);m.r('W',0,0,44,3);m.r('W',0,0,1,36).r('W',43,0,1,36).r('W',0,34,18,2).r('W',26,34,18,2);m.e('.',6,28,6,5).e('.',38,28,6,5);m.r('.',1,3,8,2);m.r(',',18,33,8,3);m.cam(',',[(22,34),(22,30)],4)
    m.extra=dict(muro='#a89c94');m.bocas=[(34,4,'puerta')];m.d(('balanza',22,18.6),('casa1',7,8.4),('casa2',16.4,7.6),('casa3',26,8),('taberna',6,18.6),('casa2',39.4,18.4),('casa1',38.6,10.2),('torre',31,7),('torre',37,6.4),('puestof',13.6,14.4),('puestop',30.4,14.4),('puestot',12.8,24),('puestof',31,25),('pozo',22,27.6),('farola',17,14),('farola',27,14),('farola',17,24),('farola',27,24),('roble',4,30.4),('roble2',9,31),('roble',40,30.6),('robleo',35,31.6),('mataf',12,29.4),('mataf',32.6,29),('caja',11,19.4),('barril',10.4,20.4),('barril',1.9,19),('saco',28,14.8),('caja',33.4,15),('cartel',18.6,31.4),('torre',16,34.4),('torre',28,34.4),('mata',2.2,24.8),('menhir',36,24),('mataf',41.6,24.6));m.r('W',0,26,1,8).r('W',43,26,1,8);m.siembra(['matojo','mataf','matojo','flor'],'.',22,.6,3,1.4);m.siembra(['maceta','barril','caja','saco'],'P',12,1.6,8,3.4);M['plaza']=m
    m=Mapa('mazmorra',36,28,'W','carcel',5);m.r('F',3,20,6,5).r('F',3,17,30,3).r('F',11,20,6,5).r('F',19,20,5,5).r('F',28,6,5,12).r('F',14,8,12,6).r('F',26,9,3,3).r('F',3,8,8,6).r('F',10,10,5,4).r('F',5,2,5,7).r('E',6,2,3,3)
    m.bocas=[];m.extra=dict(muro='#7c7a90');m.d(('cama',4,22.4),('reja',5.5,19.6),('reja',12.5,19.6),('reja',20.5,19.6),('camav',12,22.6),('taburete',7.4,23.6),('lapida',99,99),('pesa',31.6,9),('saco',29,16.6),('estante',29.2,8),('estante',16,10),('caja',24.6,10.4),('barril',23.6,10.2),('columnar',10,12.8),('columnar',4,12.8),('brasero',4,10.4),('brasero',10,10.4),('barril',32,18.2),('saco',15.8,23),('menhir',7,18));m.deco=[d for d in m.deco if d[1]<90];M['mazmorra']=m
    m=Mapa('taberna_i',18,14,'W','ciudad',6);m.r('T',2,4,14,8).r(',',8,12,2,1);m.r('A',7,9,4,2);m.extra=dict(muro='#c8a070',madera=1);m.d(('barra',5.6,7.2),('botellas',4,6.1),('botellas',6.2,6.1),('mesa',12.5,8),('taburete',11.4,8.2),('taburete',13.7,8),('taburete',12.6,9.2),('mesa',4,10.6),('taburete',5.2,10.8),('taburete',2.8,10.6),('mesa',13.4,11),('taburete',12,11.2),('barril',15.4,6.6),('barril',14.4,6.4),('maceta',15.4,11.6));M['taberna_i']=m
    m=Mapa('lago',46,38,'.','noche',7);m.e('o',23,20,21,16);m.e('~',23,18,14,9);m.e('.',23,16,6,3.6);m.r('#',0,0,46,4).e('#',6,4,7,4).e('#',40,4,8,4);m.e(':',20,29,8,2.6);m.cam(',',[(20,30),(8,28),(5,20),(8,10),(14,8)],2,'.o#');m.cam(',',[(26,30),(38,28),(41,20),(38,11)],2,'.o');m.cam('h',[(24,10),(24,14)],2,'~');m.cam('h',[(24,18),(24,28)],2,'~');m.cam(',',[(38,11),(38,5),(38,2)],2);m.r(',',37,0,3,4)
    m.d(('roblen',4,34),('pinon',9,35),('roblen',14,34.4),('pinon',20,35.6),('roblen',27,34.8),('pinon',32,35),('roblen',38,34),('pinon',43,32),('pinon',2,28),('roblen',2.4,17),('pinon',1.6,12),('roblen',43.6,25),('pinon',44,17),('roblen',43.4,11.6),('pinon',35,9.4),('roblen',13.8,31.4),('pinon',33,31),('seco',9,24),('seco',36,24.4),('matan',16,31.2),('matan',24.4,31.4),('matan',7,22),('matan',38.4,22.6),('setaa',11,26.6),('setaa',12,27),('setaa',34.4,27),('rocam',14.6,28.8),('rocam',28.6,29),('lapida',19.4,15.2),('lapida2',26.4,15.2),('columnar',20,18),('columna',26,18),('columna',19.8,14.4),('columnar',26.4,14),('roblen',12,7.4),('pinon',17,6.4),('roblen',21,6.8),('pinon',27,6.4),('roblen',31.4,7),('pinon',5.4,12),('menhir',25,29.4),('seco',19.4,9),('pinon',10.6,33.6),('roblen',35.6,32.6),('barca',17.6,29.6));m.extra=dict(sin=[(16,6.6,30,11),(19,12,29,20)]);m.siembra(['roblen','pinon','pinon'],'.#',46,1.3,1,2.5);m.siembra(['matojon','matojon','setaa','matan'],'.o',46,.7,2,1.5);M['lago']=m
    m=Mapa('salon',24,18,'W','noche',8);m.r('F',3,5,18,10).r('A',8,7,8,6);m.r('F',10,15,4,3);m.extra=dict(muro='#6878a0');m.d(('columna',5,8),('columna',18,8),('columna',5,13),('columna',18,13),('columnar',8,6.4),('columnar',15,6.4),('brasero',3.8,6.8),('brasero',19.2,6.8),('mata',3.6,14),('matan',19.6,14.2));M['salon']=m
    m=Mapa('claro',26,24,'#','noche',9);m.e('.',13,12,10,8).e('o',13,12,7,5).r(',',12,17,2,7).e(':',13,11,3,1.6);m.d(('roblen',4,9.6),('pinon',7.6,7.8),('roblen',19,7.8),('pinon',22,10),('matan',5,15),('matan',20,15.4),('rocam',8,16.6),('rocam',17.6,17),('setaa',9,8.4),('setaa',16.6,8.6),('seco',12.6,7.6));m.siembra(['roblen','pinon'],'#',26,1,1,2.2);m.siembra(['matojon','setaa'],'.o',18,.8,2,1.6);M['claro']=m
    m=Mapa('canto',48,38,'.','otono',10);m.r('#',0,0,48,5).e('#',8,5,9,4).e('#',40,5,9,4);m.r('~',0,15,48,3);m.e('~',24,16.5,5,2.2);m.cam('h',[(24,14),(24,20)],3,'~')
    m.cam(',',[(24,38),(24,24)],3);m.cam(',',[(0,27),(14,26),(24,26)],2);m.cam(',',[(47,29),(34,27),(24,26)],2);m.e(',',24,26,4,3);m.cam(',',[(24,20),(24,18)],2,'.');m.cam(',',[(24,14),(24,8)],3,'.,')
    m.d(('robleo',5,23),('robleo',10,32),('robleo',16,34),('roble2',4,33),('robleo',32,33),('robleo',38,24),('roble2',43,33),('robleo',44,24),('robleo',14,21.6),('columna',20,23),('columnar',28,23),('columnar',20,29.6),('columna',28,29.6),('rocag',9,28.6),('roca',38,30.4),('rocam',17,20.6),('matas',12,24),('matas',36,28.6),('mataf',18,31.6),('mataf',30.6,31.4),('menhir',28.4,26),('robleo',12,12.6),('robleo',36,12.6),('roble2',6,13),('robleo',42,13),('columna',20.6,12),('columna',27.4,12),('arco',24,8.6),('matas',16,12.8),('matas',32,12.8),('rocam',18,10),('rocam',30,10));m.extra=dict(sin=[(26,19.5,38,24),(19,10,30,14),(18,23,31,30)]);m.siembra(['robleo','roble2','robleo'],'.#',34,1.7,1,3);m.siembra(['matojo','matojo','flor','matas'],'.',64,.8,2,1.5);M['canto']=m
    m=Mapa('cumbre',26,30,' ','cumbre',11);m.e('F',13,11,9,7);m.r('F',11,16,4,14);m.r('E',11,20,4,3);m.e('F',13,24,3,2);m.extra=dict(cielo=['#503c78','#74508c','#a0689c','#cc84a0','#eca8a0','#f8c8a8','#fce4c4']);m.e('Q',13,11,5,3.8);m.d(('altar',13,9.6),('columna',6.4,10),('columna',19.4,10),('columnar',8,15),('columna',18,15),('columnar',9,6.8),('columna',17,6.8),('brasero',10.6,17.6),('brasero',15.2,17.6));M['cumbre']=m
    for q in M.values(): q.pinta()
    return M
if __name__=='__main__':
    from decorado import hornea_deco
    import sys
    D=hornea_deco();mapas();sel=sys.argv[1:] or list(M)
    for n in sel:
        m=M[n];I=Image.fromarray(m.img)
        if m.marcos: a=Image.fromarray(m.marcos[0]);I.alpha_composite(a)
        for k,x,y in sorted(m.deco,key=lambda d:d[2]):
            im,ax,ay,f=D[k];X=int(x*16+8-ax);Y=int(y*16+12-ay);J=Image.new('RGBA',I.size);J.paste(Image.fromarray(im),(X,Y));I=Image.alpha_composite(I,J)
        I.convert('RGB').save(f'shots/m_{n}.png')
