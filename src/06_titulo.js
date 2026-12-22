// ---------- portada: lanzas la moneda, cae de canto y se abre como una puerta entre las dos vidas
let TI=null,ALGO=0; // fuera del menú vale cualquier tecla, clic o toque
addEventListener('keydown',e=>{if(!e.repeat&&!e.metaKey&&!e.ctrlKey&&!e.altKey)ALGO=8});addEventListener('pointerdown',e=>{if(e.pointerType==='mouse')ALGO=8});
const TECLA=()=>{let s=ALGO>0;ALGO=0;for(const k in pul)if(pul[k]){s=true;pul[k]=0}return s};const MANO=0,VUELO=1,LISTA=2;
const FIN_=430,PA=214,PB_=312,LT=326; // puerta a la azotea, puerta al otro mundo, primera letra
const LX=(()=>{const a=GEN.tl.av,tot=a.reduce((x,y)=>x+y,0);let x=(W-tot)/2;return a.map(w=>{const c=x+w/2;x+=w;return c})})();
const esq=(im,sx,sy,sw,sh,x,y,k=1,ky=k)=>g.drawImage(im,sx,sy,sw,sh,rou(x-sw*k/2),rou(y-sh*ky/2),rou(sw*k),rou(sh*ky));
const tmon=(a,x,y,k=1)=>{const f=((rou(a)%24)+24)%24;esq(IMG.tp_moneda,(f%12)*116,(f>=12)*116,116,116,x,y,k)};
const contorno=(s,x,y,c,o='#1c0c2c',e=1)=>{for(let a=-1;a<2;a++)for(let b=-1;b<3;b++)if(a||b)txtc(s,x+a,y+b,o,null,g,e);txtc(s,x,y,c,null,g,e)};
let VELO=null;function velo(){if(!VELO){VELO=lienzo(W,46);for(let y=0;y<46;y++)for(let x=0;x<W;x++)if(y/18>BAY4[(y%4)*4+x%4]/16+.06){VELO.x.fillStyle='#140a28';VELO.x.fillRect(x,y,1,1)}}g.drawImage(VELO,0,121)}
let CANTO=null;function canto(x,al=1){if(!CANTO){CANTO=lienzo(7,W);const C=['#6c3a14','#b87820','#f4d878','#fff4c0','#f0c048','#b87820','#5c2c10'];for(let y=0;y<W;y++)C.forEach((c,i)=>{CANTO.x.fillStyle=y%4===3&&i>0&&i<6?'#8c5418':c;CANTO.x.fillRect(i,y,1,1)})}g.drawImage(CANTO,0,0,7,rou(H*al),rou(x-3),rou((H-H*al)/2),7,rou(H*al))}
const TRIO=[['marc',54,35],['carlos',182,35],['nahuel',119,39]];
function mundo(v,t,o={}){const s=v?'f':'h',X=o.px||0;
 if(v){g.drawImage(IMG.tp_cielo_f,0,0);for(const[n,vel,y]of[['tp_nubes1',.09,-18],['tp_nubes2',.22,2]]){const x=-(t*vel%480);g.drawImage(IMG[n],rou(x),y);g.drawImage(IMG[n],rou(x)+480,y)}
  for(let i=0;i<4;i++){const x=(t*.4+i*77)%320-40,y=66+i*6+sen(t/40+i)*4,w=[0,2,3,1][flo(t/9+i*2)%4];g.fillStyle='#fff';g.fillRect(rou(x-4),rou(y-w),4,1);g.fillRect(rou(x+1),rou(y-w),4,1);g.fillRect(rou(x),rou(y),1,1)}
  g.drawImage(IMG.tp_ciudad,rou(-14+X*.5),4);g.drawImage(IMG.tp_sierra,rou(128+X*.5),6)}
 else{g.drawImage(IMG.tp_cielo_h,0,0);const c=t%520;if(c<26){g.fillStyle='#fff';for(let i=0;i<7;i++){g.globalAlpha=1-i/7;g.fillRect(rou(196-c*4+i*3),rou(56+c*1.1-i),2,1)}g.globalAlpha=1}
  g.drawImage(IMG.tp_urbe1,rou(-20+X*.3),0);g.drawImage(IMG.tp_urbe2,rou(-20+X*.6),0);
  for(let i=0;i<9;i++)if((t+i*83)%360<16){g.fillStyle='#241c50';g.fillRect((i*47+9)%236,112+(i*31)%40,5,5)}}
 if(o.mon!==undefined){const k=o.mk??1;if(k>0)tmon(o.mon,120,92+(1-k)*20,k)}
 const f=flo(t/9)%6;for(const[n,x,y]of TRIO){const i=n==='marc'?0:n==='nahuel'?1:2;let dy=o.dy?o.dy(i):0,q=o.q?o.q(i):0;const h=126*(1-q),w=136*(1+q*.6);g.drawImage(IMG[`tp_${n}_${s}`],f*136,0,136,126,rou(x-w/2),rou(y+126-h+dy),rou(w),rou(h));
  if(n==='nahuel'&&!o.sinm){const[a,b]=GEN.tp['nahuel_'+s],c=t%110,u=c/52,z=c<52?4*u*(1-u)*34:0;esq(IMG.monedita,(c<52?flo(c/3)%8:0)*14,0,14,14,x-68+a+1,y+b-8-z+dy)}}
 for(let i=0;i<14;i++){if(v){const u=(t*(.7+i%3*.2)+i*71)%300,x=W+20-u;g.fillStyle=['#f8b0c8','#fff0f4','#f088a8'][i%3];g.fillRect(rou(x),rou(30+(i*37)%110+sen(t/22+i)*8+u*.12),2,1+flo(t/7+i)%2)}else{const u=(t*.35+i*29)%130;g.fillStyle=['#ffd070','#ff90a8'][i%2];if((t+i*13)%50<38)g.fillRect(rou((i*53)%240+sen(t/26+i)*7),rou(165-u),1,1)}}
 velo()}
// rótulo: cada letra cae de un golpe; la O es la moneda y entra botando; la tilde se clava
function letras(q,o={}){const sal=o.sal||0;for(let i=0;i<8;i++){if(i===4)continue;const a=q-LT-(i<4?i:i-1)*7;if(a<0)continue;let k=1,ky=1,dy=0,dx=0;if(a<8){k=ky=mix(3.2,1,(a/8)**2);g.globalAlpha=lim(a/5,.2,1)}else if(a<26){const z=sen((a-8)/18*Math.PI*2.5)*(1-(a-8)/18)*.22;ky=1-z;k=1+z}
  if(o.ola>=0){const u=o.ola-abs(i-4)*4;if(u>0&&u<16)dy-=sen(u/16*Math.PI)*5}
  if(sal>0){const u=max(0,sal-6-((i*5)%8)*1.6);dx=(i-4)*u*.5;dy=u<1?azar(-1,1):-u*3+u*u*.24}
  const l=GEN.tl.w,h=GEN.tl.h;g.drawImage(IMG.tl_letras,i*l,0,l,h,rou(LX[i]-l*k/2+dx),rou(4+50-50*ky+dy),rou(l*k),rou(h*ky));g.globalAlpha=1;
  if(i===1){const u=q-LT-78;if(u>0){const c=min(1,u/9),y=mix(-70,0,c*c),v=u>9&&u<34?sen(u*1.7)*2.4*(1-(u-9)/25):0;g.drawImage(IMG.tl_letras,8*l,0,l,h,rou(LX[1]-l/2+2+v+dx),rou(4+GEN.tl.tilde-34+y+dy),l,h)}}}
 const b=q-LT-46;if(b>0&&!sal){const c=min(1,b/46),y=c<.42?mix(-80,0,(c/.42)**2):-abs(sen((c-.42)/.58*Math.PI*2))*15*(1-c),gi=o.giro>=0?o.giro*16:0,f=b<46?flo(b/1.6)%16:flo(gi)%16;esq(IMG.tl_moneda,f*40,0,40,40,LX[4],37+y)}
 const s=q-LT-92;if(s>0&&!sal){const k=rebote(min(1,s/16)),w=rou(124*k);if(w>8){g.fillStyle='#1c0c2c';g.fillRect(120-w/2-1,57,w+2,14);g.fillStyle='#f0c048';g.fillRect(120-w/2,58,w,12);g.fillStyle='#6c2048';g.fillRect(120-w/2,59,w,10);g.fillStyle='#8c3058';g.fillRect(120-w/2,59,w,3)}if(s>10){const S='La moneda de canto';let n=flo((s-10)/1.2);txt(S.slice(0,n),120-ancho(S)/2,57,'#fff4d0','#3c1030')}}}
// ---- estado
function a_titulo(){HILOS=[];ESC=null;BOC=null;SEL=null;CINE=null;TRANS=null;B=null;AVISO=null;ROT=null;MODO='titulo';TI={t:0,f:MANO,q:0,m:0,mt:0,w:1,gi:-1,ola:-1,sh:0,s:hay(),i:0,cur:0,pol:[]};TI.i=TI.s?1:0;TI.cur=TI.i;fundido.v=1;fundido.c='#0a0814';lanza(fun(0,30));AU.toca(null,.5)}
function polvo(x,y,n=8,c='#c8b0a0'){for(let i=0;i<n;i++)TI.pol.push({x,y,vx:azar(-1.7,1.7),vy:azar(-1.3,-.1),t:0,n:azari(12,26),c})}
function gira_t(w){const m=TI;if(m.gi>=0){m.w=m.aw;}m.aw=w;m.gi=0;R_(.35,{v:.18,f:500,f2:1500,at:.12})}
function titulo_paso(){const m=TI;m.t++;if(ALGO>0)ALGO--;if(m.sh>0)m.sh*=.86;for(const p of m.pol){p.x+=p.vx;p.y+=p.vy;p.vx*=.93;p.vy+=.03;p.t++}m.pol=m.pol.filter(p=>p.t<p.n);
 if(m.sal!==undefined){sale_paso();return}
 if(m.gi>=0){m.gi+=1/36;if(m.gi>=.5&&m.w!==m.aw&&!m.abre){m.abre=1;m.sh=2;SON.moneda();m.ola=0}if(m.gi>=1){m.gi=-1;m.w=m.aw;m.abre=0;m.salto=m.t}}if(m.ola>=0&&++m.ola>50)m.ola=-1;
 if(m.f===MANO){if(m.t>24&&(TECLA())){m.f=VUELO;m.q=0;SON.golpe(.5);SON.moneda()}return}
 if(m.f===VUELO){const q=++m.q;
  if(q>12&&(TECLA())){m.f=LISTA;m.q=FIN_;m.sh=5;m.t0=m.t;SON.golpe(1);SON.moneda();AU.toca('titulo',.3);return}
  if(q<44&&q%4===0||q>50&&q<74&&q%4===0)T_(700+q*14,.05,{v:.05,t:'sine'});
  if(q===74){SON.golpe(.7);SON.moneda();m.sh=3;polvo(120,122,12,'#8878b0')}if(q===98||q===114||q===124){SON.moneda();polvo(120,122,4,'#8878b0')}
  if(q>126&&q<172&&q%flo(3+(q-126)/6)===0)T_(1200-(q-126)*9,.05,{v:.05,t:'sine'});
  if(q===PA-18)T_(70,.8,{v:.35,f2:180,t:'sine',at:.3});if(q===PA){SON.reja();m.sh=3;AU.toca('titulo',.8)}
  if(q===PB_-20)R_(.5,{v:.35,f:400,f2:2200,at:.35});if(q===PB_){SON.golpe(1.1);SON.tierra();m.sh=7;m.salto=m.t;polvo(120,150,16,'#fff4d0')}
  for(let i=0;i<8;i++)if(i!==4&&q===LT+(i<4?i:i-1)*7+8){m.sh=3;T_(98*Math.pow(2,[0,3,7,10,0,12,15,19][i]/12),.22,{v:.32});SON.golpe(.45);polvo(LX[i],56,5)}
  for(const[u,v]of[[65,1],[79,.6],[92,.4]])if(q===LT+u){SON.moneda();m.ola=0;m.sh=2*v}if(q===LT+87){SON.corte();m.sh=3}
  if(q>=FIN_){m.f=LISTA;m.t0=m.t}return}
 // en portada: cada pocos segundos la moneda da media vuelta y enseña la otra vida
 if(!m.m){const u=m.t-m.t0;if(u%430===429)gira_t(1-(m.gi>=0?m.aw:m.w));if(TECLA()){SON.ok();if(!m.s){sale();return}m.m=1;m.mt=0;const w=m.i;if((m.gi>=0?m.aw:m.w)!==w)gira_t(w)}return}
 m.mt++;m.cur+=(m.i-m.cur)*.22;if(nav('ab')||nav('ar')||nav('iz')||nav('de')){m.i=1-m.i;gira_t(m.i);SON.mueve()}if(da('b')){m.m=0;m.t0=m.t;SON.no();return}ALGO=0;if(ace())sale()}
// ---- empezar: la O salta del rótulo, viene hacia ti y entras por su agujero
const S1=52,S2=122;
function sale(){const m=TI;m.sal=0;m.w=m.gi>=0?m.aw:m.w;m.gi=-1;m.abre=0;SON.salto();SON.moneda();AU.toca(null,1)}
function sale_paso(){const m=TI,e=++m.sal;if(e<S1&&e%5===0)T_(500+e*16,.06,{v:.07,t:'sine'});if(e===14){SON.golpe(.8);m.sh=4}
 if(e===S1){R_(1,{v:.4,f:260,f2:1800,at:.6});SON.moneda();if(m.s&&m.i===1){P=m.s;carga(P.mapa,P.x,P.y,P.dir)}else{m.s=null;nueva();carga('azotea',5,10,2)}MODO='titulo'}
 if(e>=S2){const sg=m.s;MODO='campo';if(sg)arranca_mapa(1);else intro0()}}
function intro0(){if(!MAP||P.mapa!=='azotea'||MAP.n!=='azotea')carga('azotea',5,10,2);rotulo('Una azotea, agosto','neon');arranca_mapa(1);MAP.ya=1;escena((function*(){yield*esp(130);yield*di('carlos','¡Nahuel! ¡Que se nos muere la noche!',{e:'feliz'});yield*di('marc','La noche está bien. Lo que se muere es la bebida. Mira en la caja, anda.')})())}
const T2=lienzo(W,H);
function sale_pinta(){const m=TI,e=m.sal,an=e<14?0:(e-14)/38*60+(e>S1?0:0);
 mundo(m.w,m.t,{sinm:1,mon:0,mk:max(0,1-e/12),q:i=>e<8+i*4?.05*min(1,e/6):0,dy:i=>{const u=e-8-i*4;return u<0?0:-u*5.2+u*u*.3}});letras(FIN_,{sal:e});
 const k=e<S1?mix(.31,1.25,suav(e/S1)):1.25*Math.pow(12.5,((e-S1)/(S2-S1))**1.35),x=mix(LX[4],120,suav(e/S1)),y=mix(37,80,suav(e/S1))-(e<S1?sen(e/S1*Math.PI)*16:0);
 // media vuelta tras media vuelta; de frente ya se ve el sitio nuevo por el agujero
 let f=e<S1?e/S1*60+0:60+suav((e-S1)/30)*12;const c=abs(cos(f/24*Math.PI));
 if(e>=S1){const g0=g;g=T2.x;campo_pinta();g=g0;const r=13.8*k;g.save();g.beginPath();for(let yy=-ceil_(r);yy<=r;yy++){const w=Math.sqrt(max(0,r*r-yy*yy))*c;if(w>0)g.rect(rou(x-w),rou(y+yy),rou(w*2),1)}g.clip();g.drawImage(T2,0,0);g.restore()}
 tmon(f,x,y,k)}
const ceil_=Math.ceil;
function vuelo_pinta(q){const m=TI;g.fillStyle='#0a0814';g.fillRect(0,0,W,H);
 // rayas de velocidad: sube, se para arriba, baja
 const v=q<0?0:q<44?1-(q/44)**2:q<50?0:q<74?-((q-50)/24):0;if(v)for(let i=0;i<26;i++){const h=abs(v)*(16+i%5*9),y=((i*61+q*v*(9+i%4*3))%(H+80)+H+80)%(H+80)-40;g.fillStyle=['#2c2458','#443478','#1c1840'][i%3];g.fillRect((i*47+13)%W,rou(y),1,rou(h))}
 const suelo=q>58?lim((q-58)/14,0,1):0,sy=123+(1-suelo)*50;if(suelo){g.globalAlpha=.55;g.drawImage(halo(60,'#6048a8'),60,rou(sy-14),120,30);g.globalAlpha=1}
 const hy=q<0?sen(m.t/34)*2:q*q*.12;if(hy<130){g.globalAlpha=.5;g.drawImage(halo(80,'#40308c'),40,rou(4+hy),160,160);g.globalAlpha=1;g.drawImage(IMG.tp_mano,(q<0?0:q<3?1:2)*130,0,130,130,34,rou(36+hy),130,130)}
 if(q<74){let x=132,y=78+hy;const w=52;if(q<0){const z=m.t%150;esq(IMG.tp_volea,0,0,w,w,x,y-(z<10?sen(z/10*Math.PI)*3:0));return}x=mix(132,120,suav(q/30));y=q<44?mix(78,64,suav(q/16)):q<50?64:mix(64,106,((q-50)/24)**2);const f=flo(q<44?q/1.5:q<50?30+(q-44)/3:32+(q-50)/1.5)%8;esq(IMG.tp_volea,f*w,0,w,w,x,y,1)}
 else if(q<PA){const by=q<98?sen((q-74)/24*Math.PI)*42:q<114?sen((q-98)/16*Math.PI)*17:q<124?sen((q-114)/10*Math.PI)*5:0;let f;if(q<126)f=(q-74)/2;else if(q<174){const u=(q-126)/48;f=26+(1-(1-u)**2)*62}else f=88;f=flo(f)%16;const wob=q>174&&q<PA-20?sen(q*.6)*(1-(q-174)/20)*1.5:0,k=q>PA-20?1+suav((q-PA+20)/20)*2:1;
  if(q>PA-20)canto(120,suav((q-PA+20)/18));else esq(IMG.tl_moneda,f*40,0,40,40,120+(q<194?wob:0),sy-18-by)}}
function titulo_pinta(){const m=TI,q=m.f===LISTA?FIN_+m.t-m.t0:m.q,sx=m.sh>.6?rou(azar(-m.sh,m.sh)):0,sy=m.sh>.6?rou(azar(-m.sh,m.sh)*.7):0;g.fillStyle='#0a0814';g.fillRect(0,0,W,H);g.save();g.translate(sx,sy);
 if(m.sal!==undefined)sale_pinta();else if(m.f===MANO)vuelo_pinta(-1);else if(q<PA)vuelo_pinta(q);
 else{const bota=i=>{const u=m.t-(m.salto??-999)-i*4;return u>0&&u<18?-sen(u/18*Math.PI)*9:0},apl=i=>{const u=m.t-(m.salto??-999)-i*4-18;return u>0&&u<10?.07*sen(u/10*Math.PI):0},px=sen(m.t/170)*6;
  const doble=(de,a,k,mo,mk)=>{const h=suav(k)*126;if(k<1){if(de<0){g.fillStyle='#0a0814';g.fillRect(0,0,W,H)}else mundo(de,m.t,{px,mon:mo,mk,dy:bota,q:apl})}g.save();g.beginPath();g.rect(rou(120-h),0,rou(h*2),H);g.clip();mundo(a,m.t,{px,mon:mo,mk,dy:bota,q:apl});g.restore();if(k<1){canto(120-h);canto(120+h)}};
  if(m.f===VUELO&&q<PB_+30){if(q<PB_)doble(-1,0,lim((q-PA)/28,0,1),max(0,(q-PB_+48))*.75,suav((q-PA-30)/26));else doble(0,1,lim((q-PB_)/28,0,1),36+min(12,(q-PB_)*.5),1)}
  else if(m.gi>=0){const p=m.gi,A=suav(p)*24;if(p<.5)mundo(m.w,m.t,{px,mon:A,dy:bota,q:apl});else doble(m.w,m.aw,(p-.5)*2,A,1)}
  else mundo(m.w,m.t,{px,mon:0,dy:bota,q:apl});
  letras(q,{ola:m.ola,giro:m.gi})}
 for(const p of m.pol){g.fillStyle=p.c;const s=p.t<p.n*.5?2:1;g.fillRect(rou(p.x),rou(p.y),s,s)}g.restore();
 if(m.f===MANO&&m.t>50&&m.t%70<52)contorno(TACTIL?'Toca para lanzarla':'Pulsa una tecla',120,145,'#f8e0a0');
 if(m.f!==LISTA||m.sal!==undefined)return;
 if(!m.m){const S=TACTIL?'Toca para empezar':'Pulsa una tecla',e=1;let x=120-ancho(S)*e/2;for(let i=0;i<S.length;i++){const y=(e>1?135:142)-max(0,sen(m.t/9-i*.6))*2;contorno(S[i],x+ancho(S[i])*e/2,y,'#fff4d0','#1c0c2c',e);x+=(ancho(S[i])+1)*e}return}
 const k=rebote(min(1,m.mt/14));['Nueva partida','Continuar'].forEach((s,i)=>{const x=i?182:66,z=i===m.i,y=mix(172,z?131:132,k);contorno(s,x,y,z?'#fff4d0':'#a890c0',z?'#6c2048':'#1c0c2c')});
 const cx=mix(20,144,m.cur)+0,fr=((flo(m.cur*16+(abs(m.cur-m.i)<.02?m.t/7:0))%8)+8)%8;g.drawImage(IMG.monedita,fr*14,0,14,14,rou(cx),rou(mix(172,132,k)-abs(sen(m.cur*Math.PI))*9),14,14);
 if(m.i===1&&m.mt>10){const p=m.s,mi=flo((p.t||0)/3600),D=MAPAS[p.mapa];contorno(`${D&&D.n||''} · ${flo(mi/60)}:${String(mi%60).padStart(2,'0')}`,120,146,'#e8c890')}}
function fondo_titulo(t){mundo(1,t,{mon:0})}
