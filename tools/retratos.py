from gente import *
# busto a 3/4: volumen horneado + rasgos puestos a píxel, por expresión
PR=dict(k='r',leg=20,hip=2.7,tor=12.5,sh=6.6,hr=6.2,au=7.2,al=7.2,ra=2.0,rl=2.5,rt=4.7,nk=3.3,pie=3)
W,Hh=48,48
EXP=['n','feliz','enfado','sorpresa','triste','cerrado']
EXPH=EXP+[e+'+' for e in EXP] # con la boca abierta, para hablar
def cara(img,op,s,e,yaw,cx,cy,sc,m):
    habla=e.endswith('+');e=e.rstrip('+')
    piel=np.array([hexa(c) for c in s['piel']]);hr=PR['hr']*s.get('cab',1);o=q5(hexa(NEGRO));bl=q5(hexa('#fbf6f0'));ir=rampa(s.get('ojo','#3a2820'));ce=rampa(s.get('ceja',s.get('pelo_c','#302028')).lstrip('~*'))
    pel=V(0,20*s.get('alto',1),0);H=m.H
    def pr(x,y,z):
        q=H+V(x,y,z)*hr;c_,s_=math.cos(yaw),math.sin(yaw);X=c_*q[0]+s_*q[2];Z=-s_*q[0]+c_*q[2];return cx+X*sc,cy-(q[1]*math.cos(.08)-Z*math.sin(.08))*sc
    def px(x,y,c):
        x=int(round(x));y=int(round(y))
        if 0<=x<W and 0<=y<Hh: img[y,x,:3]=c;img[y,x,3]=255
    for sd in(-1,1):
        x,y=pr(sd*.36,-.07,.82);x=int(round(x));y=int(round(y));cerca=(sd>0)==(yaw<0);n=4 if cerca else 3
        ext=1 if x>cx else -1  # hacia fuera de la cara
        X=lambda i:x+(i-n//2)  # i 0..n-1 de izq a der
        izq=ext<0
        # cejas
        dy={'n':0,'feliz':-1,'enfado':0,'sorpresa':-2,'triste':-1,'cerrado':0}[e]
        for i in range(n+1):
            u=i/n if not izq else 1-i/n  # 0 dentro, 1 fuera
            yb=y-4+dy+{'enfado':-1.6*u+1.4,'triste':2.0*u-1,'n':-.6*u if u<.7 else 0,'feliz':abs(u-.45)*2-1,'sorpresa':abs(u-.5)*2-1,'cerrado':0}[e]
            px(X(i)-(1 if izq else 0),yb,ce[1]);
            if s.get('cejag') : px(X(i)-(1 if izq else 0),yb-1,ce[2])
        if e in('cerrado','feliz') or s.get('ojos')=='c':
            for i in range(n):
                u=abs(i-(n-1)/2)/((n-1)/2);px(X(i),y+(0+round(u*1.4) if e=='feliz' else 1-round(u*1.0)),o)
        else:
            alto=3 if e!='sorpresa' else 4;y0=y if e!='sorpresa' else y-1
            if e in('enfado','triste') : alto=2;y0=y+(e=='enfado')*0
            for i in range(n):
                for j in range(alto): px(X(i),y0+j,bl)
                px(X(i),y0-1,o)
            px(X(n) if not izq else X(-1),y0-(1 if e!='triste' else 0),o)
            
            c0=1 if n==4 else (1 if izq else 0)
            for j in range(alto):
                for i in(c0,c0+1): px(X(i),y0+j,ir[1] if j==0 else ir[2+min(j,2)])
            px(X(c0),y0,ir[0]);px(X(c0),y0+1,o);px(X(c0+1),y0+1,ir[1]);px(X(c0+1),y0,bl if alto>2 else ir[2])
            for i in range(1,n-1): px(X(i),y0+alto,piel[3])
        if s.get('rimel'): px(X(n) if not izq else X(-1),y-2,o)
        if s.get('ojeras'): 
            for i in range(1,n): px(X(i),y+5,piel[1])
    if s.get('fina'):
        for yy in range(Hh):
            for xx in range(W):
                a=(xx-cx)/sc/hr;b=(yy-(cy-H[1]*sc))/sc/hr
                if .42+.5*abs(a-.0)**1.5*-1<b<1.05 and img[yy,xx,3] and abs(int(img[yy,xx,0])-int(img[yy,xx,2]))>14 and (xx+yy)%2==0: img[yy,xx,:3]=q5(img[yy,xx,:3]*.5+np.array([60,58,72])*.36)
    # nariz y boca
    f=1 if yaw>0 else -1
    x,y=pr(0,-.28,.98);px(x,y,piel[1]);px(x-f,y,piel[2]);px(x+f*0,y-1,piel[5])
    x,y=pr(.02,-.6,.8);x=int(round(x));y=int(round(y));b=s.get('barba') and not s.get('fina');lab=q5(hexa('#6a2830'));lb2=q5(hexa(s.get('labio','#b05850')))
    if e=='feliz':
        for i in range(-2,4): px(x+i,y-(1 if i in(-2,3) else 0),lab)
        for i in range(-1,3): px(x+i,y+1,bl);
        for i in range(0,2): px(x+i,y+2,lab)
    elif e=='enfado':
        for i in range(-1,3): px(x+i,y+(1 if i in(-1,2) else 0),lab)
    elif e=='sorpresa':
        for i in range(0,2):
            for j in range(0,3): px(x+i,y+j,lab)
    elif e=='triste':
        for i in range(-1,3): px(x+i,y+(1 if i in(-1,2) else 0),lab)
    else:
        for i in range(-1,3): px(x+i,y,lab)
        if s.get('sonrisa'): px(x+3*f,y-1,lab)
        if not b:
            for i in range(-1,2): px(x+i,y+1,lb2 if s.get('labio') else piel[2])
    if habla:
        for i in range(-1,3):
            for j in range(0,4 if e in('feliz','sorpresa') else 3):
                if not(j in(0,3) and i in(-1,2)): px(x+i,y+j,lab if j<2 else q5(hexa('#d87078')))
R={'nahuel':dict(sonrisa=1),'marc':dict(sonrisa=1),'carlos':dict(mand=.52,cejag=1),'wert':dict(ojeras=1),'ibarne':dict(mand=.36,labio='#a04840',rimel=1),'urraca':dict(mand=.33,labio='#e06090',rimel=1),'olalla':dict(mand=.38,ojeras=1),'nahuel_c':dict(sonrisa=1),'nahuel_h':dict(sonrisa=1),'carlos_h':dict(mand=.52,cejag=1),'marc_c':dict(sonrisa=1),'carlos_c':dict(mand=.52,cejag=1),'preso':dict(ojeras=1,cejag=1),'nina':dict(mand=.34),'posadera':dict(mand=.4,labio='#c05050'),'mercader':dict(sonrisa=1,cejag=1)}
def hornea_retratos():
    L=Lote();inf=[]
    for n,ex in R.items():
        s={**E[n],**ex};s['_r']=1;yaw=-.38;co=s.get('corp',1);sc=2.3;s['piel']=['#%02x%02x%02x'%tuple(int(v) for v in c) for c in rampa(E[n]['piel'],osc=.42)]
        m=persona(s,dict(hR=(-.2,-.95,.1),hL=(.2,-.95,.1),sw=(0,0)),PR);m.oj=[]
        cx=24-math.sin(yaw)*0;cy=25+m.H[1]*sc*math.cos(.08)
        if s.get('cuernos'): sc=2.15;cy=29+m.H[1]*sc
        if n=='urraca': sc=2.0;cy=31+m.H[1]*sc
        L.pon(m,W,Hh,cx,cy,sc,.08,yaw,ss=6,linea=1.1);inf.append((n,s,yaw,cx,cy,sc,m))
    out={}
    for im,(n,s,yaw,cx,cy,sc,m) in zip(L.cuece(),inf):
        for e in EXPH: k=im.copy();cara(k,None,s,e,yaw,cx,cy,sc,m);out[n,e]=k
    return out
if __name__=='__main__':
    r=hornea_retratos();hoja([v for k,v in r.items() if k[0] in('nahuel','marc','carlos','wert','ibarne','urraca','olalla','posadera')],12,3,(60,80,110)).save('shots/retratos.png')
