// ---------- partida
let P=null,MODO='nada',MAP=null,ACT=[],OBJ=[],YO=null,ESC=null,CAM={x:0,y:0,fijo:null,tem:0},HUELLA=[],PART=[],T=0,ROT=null,BOC=null,SEL=null,EMO=[],AVISO=null;
const MAPAS={};
const DELTA=[[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1],[-1,0],[-1,1]],dirDe=(dx,dy)=>{if(!dx&&!dy)return 0;return (rou(Math.atan2(dx,dy)/(TAU/8))+8)%8};
class Actor{constructor(id,spr,x,y,dir=0,o={}){Object.assign(this,{id,spr,x:x*16+8,y:y*16+12,z:0,dir,an:'q',t:azari(0,60),vis:1,alfa:1,solido:1,vel:1,esp:0,som:1},o)}
 get cara(){return this.y-34-this.z}
 pinta(ox,oy,ref){if(!this.vis)return;const x=rou(this.x-ox),y=rou(this.y-oy);if(x<-70||x>W+70||y<-60||y>H+110)return;
  if(this.bicho){const b=GEN.bcampo[this.bicho],im=IMG['b_'+this.bicho],f=flo(this.t/12)%4;g.save();g.globalAlpha=this.alfa;if(this.som&&!ref)sombra(x,y,b.w*.22);g.translate(x,y-rou(this.z));if(this.dir>4)g.scale(-1,1);if(this.temb)g.translate(azari(-1,1),0);g.drawImage(im,f*b.w,0,b.w,b.h,-b.ax,-b.ay,b.w,b.h);g.restore();return}
  const C=GEN.campo,im=IMG['c_'+this.spr];if(!im)return;let r=this.dir<=4?this.dir:8-this.dir,mi=this.dir>4,f=0;
  if(this.an==='q')f=flo(this.t/34)%2;else if(this.an==='anda')f=2+flo(this.t/6)%6;else if(this.an==='tumba'){f=16;r=0;mi=false}else f=C.poses[this.an]||0;
  g.save();g.globalAlpha=this.alfa*(this.fan?.72+.1*sen(T/20+this.x):1);if(this.som&&!ref&&!this.fan)sombra(x,y,this.an==='tumba'?14:7);
  if(ref){for(let j=0;j<44;j++){const d=rou(sen(T/11+j*.55)*(1+j*.03));g.globalAlpha=.5*(1-j/52);g.drawImage(im,f*C.w,r*C.h+C.ay-j,C.w,1,x-C.ax+d,y+ref+j+rou(this.z),C.w,1)}g.restore();return}
  let zz=rou(this.z)+(this.fan?rou(2+sen(T/22+this.x)*2):0);g.translate(x+(this.temb?azari(-1,1):0),y-zz);if(mi)g.scale(-1,1);
  if(this.hun){g.drawImage(im,f*C.w,r*C.h,C.w,C.ay-this.hun,-C.ax,-C.ay+this.hun,C.w,C.ay-this.hun)}else g.drawImage(im,f*C.w,r*C.h,C.w,C.h,-C.ax,-C.ay,C.w,C.h);g.restore()}}
const SOM={};function sombra(x,y,r){r=rou(r);let c=SOM[r];if(!c){const h=rou(r*.45);c=lienzo(r*2+1,h*2+1);c.x.fillStyle='rgba(20,16,48,.38)';for(let j=-h;j<=h;j++){const w=flo(r*Math.sqrt(1-(j/(h+.6))**2));c.x.fillRect(r-w,h+j,w*2+1,1)}SOM[r]=c}g.drawImage(c,x-r,y-(c.height>>1))}
const act=id=>id===YO?.id?YO:ACT.find(a=>a.id===id);
const nuevo=(id,spr,x,y,d,o)=>{const a=new Actor(id,spr,x,y,d,o);ACT.push(a);return a};
const quita=id=>{ACT=ACT.filter(a=>a.id!==id)};
const obj=(k,n=0)=>OBJ.filter(o=>o.k===k)[n];
const objCerca=(x,y)=>{let m=null,b=1e9;for(const o of OBJ){const d=Math.hypot(o.x-x*16-8,o.y-y*16-12);if(d<b)b=d,m=o}return m};
function mkobj(k,x,y,o={}){const D=GEN.deco[k];const q=Object.assign({k,x:x*16+8,y:y*16+12,dx:0,dy:0,vis:1,f:D&&D[6]},o);OBJ.push(q);return q}
function carga(n,x,y,dir=0){const G=GEN.mapas[n],D=MAPAS[n];MAP={n,...G,D,hielo:new Set(),puente:[],W:G.w*16,H:G.h*16};OBJ=[];ACT=[];PART=[];EMO=[];HUELLA=[];BOC=null;P.mapa=n;
 for(const[k,a,b]of G.deco)mkobj(k,a,b);
 YO=new Actor(P.grupo[0],P.h[P.grupo[0]].spr,x,y,dir);YO.t=0;ACT.push(YO);CAM.fijo=null;D.monta&&D.monta();sigue();cam(1);AU.toca(D.mus);MODO='campo'}
function sigue(){ACT=ACT.filter(a=>!a.sig);HUELLA=[];P.grupo.slice(1).forEach((h,i)=>{const a=new Actor(h,P.h[h].spr,0,0,YO.dir,{sig:i+1,solido:0});a.x=YO.x;a.y=YO.y;ACT.push(a)})}
const vestir=(h,s)=>{P.h[h].spr=s;const a=act(h);if(a)a.spr=s};
function cam(ya){let tx,ty;if(CAM.fijo){[tx,ty]=CAM.fijo}else{tx=YO.x-W/2;ty=YO.y-H/2-10}tx=MAP.W<W?(MAP.W-W)/2:lim(tx,0,MAP.W-W);ty=MAP.H<H?(MAP.H-H)/2:lim(ty,0,MAP.H-H);const v=ya?1:CAM.fijo?.06:.16;CAM.x+=(tx-CAM.x)*v;CAM.y+=(ty-CAM.y)*v;if(abs(tx-CAM.x)<.4)CAM.x=tx;if(abs(ty-CAM.y)<.4)CAM.y=ty}
const mira=(x,y)=>{CAM.fijo=x===undefined?null:[x*16+8-W/2,y*16+8-H/2]};
const tiembla=(n,f=2)=>{CAM.tem=n;CAM.fu=f};
// ---------- colisión
function solido(x,y,yo){const m=MAP;for(const[a,b]of[[-5,-4],[5,-4],[-5,2],[5,2],[0,-4],[0,2]]){const cx=flo((x+a)/8),cy=flo((y+b)/8);if(cx<0||cy<0||cx>=m.w*2||cy>=m.h*2)return 1;const c=m.col[cy][cx];if(c!=='.'){if(m.hielo.has(cx+','+cy))continue;if(m.puente.some(p=>abs(x+a-p.x)<14&&abs(y+b-p.y)<14))continue;return 1}}
 for(const o of OBJ){if(!o.vis||!o.f||o.flota)continue;const f=o.f;if(x+5>o.x+f[0]&&x-5<o.x+f[2]&&y+2>o.y+f[1]&&y-4<o.y+f[3])return 1}
 for(const a of ACT){if(a===yo||!a.solido||!a.vis||a.sig)continue;const r=a.bicho?a.rad||16:10;if(abs(a.x-x)<r&&abs(a.y-y)<r*.75)return 1}return 0}
function mueve(a,dx,dy){let ok=0;if(dx&&!solido(a.x+dx,a.y,a)){a.x+=dx;ok=1}if(dy&&!solido(a.x,a.y+dy,a)){a.y+=dy;ok=1}
 if(!ok&&dx&&!dy)for(const s of[-1,1])if(!solido(a.x+dx*2,a.y+s*5,a)){a.y+=s*.8;ok=1;break}if(!ok&&dy&&!dx)for(const s of[-1,1])if(!solido(a.x+s*5,a.y+dy*2,a)){a.x+=s*.8;ok=1;break}return ok}
// ---------- bucle del campo
function campo_paso(){T++;for(const a of ACT){a.t++}for(const e of EMO)e.t++;EMO=EMO.filter(e=>e.t<60);
 if(!ESC&&!BOC){libre()}else if(!ESC?.anda&&YO.an==='anda'&&!YO.guiado)YO.an='q';
 for(const a of ACT)if(a.vaga&&!ESC){a.vt=(a.vt||0)-1;if(a.vt<0){a.vt=azari(50,160);a.vd=azar()<.55?azari(0,3)*2:-1;a.ox??=a.x;a.oy??=a.y}if(a.vd>=0&&a.vt<40){const[dx,dy]=DELTA[a.vd];const nx=a.x+dx*.6,ny=a.y+dy*.6;if(abs(nx-a.ox)<a.vaga&&abs(ny-a.oy)<a.vaga&&!solido(nx,ny,a)){a.x=nx;a.y=ny;a.dir=a.vd;a.an='anda'}else a.an='q'}else if(a.an==='anda')a.an='q'}
 for(const p of PART){p.t++;p.x+=p.vx||0;p.y+=p.vy||0;if(p.g)p.vy+=p.g}PART=PART.filter(p=>p.t<p.v);ambiente();cam();if(CAM.tem>0)CAM.tem--;if(ROT){ROT.t++;if(ROT.t>ROT.n)ROT=null}if(AVISO&&++AVISO.t>AVISO.n)AVISO=null}
function libre(){const dx=(tec.de?1:0)-(tec.iz?1:0),dy=(tec.ab?1:0)-(tec.ar?1:0);let v=tec.b?2:1.25;if(dx||dy){YO.dir=dirDe(dx,dy);const k=dx&&dy?.72:1;const ox=YO.x,oy=YO.y;mueve(YO,dx*v*k,0);mueve(YO,0,dy*v*k);YO.an='anda';if(v>1.5)YO.t++;const d=Math.hypot(YO.x-ox,YO.y-oy);if(d<.1)YO.an='q';else{HUELLA.unshift([YO.x,YO.y,YO.dir]);if(HUELLA.length>140)HUELLA.pop();if(YO.t%18<(v>1.5?2:1))SON.paso();encuentros(d)}}else YO.an='q';
 for(const a of ACT)if(a.sig){const h=HUELLA[min(HUELLA.length-1,flo(a.sig*(tec.b?9:14)))];if(h&&(dx||dy)){const m=abs(h[0]-a.x)+abs(h[1]-a.y);a.x=h[0];a.y=h[1];a.dir=h[2];a.an=m>.2?'anda':'q'}else a.an='q'}
 for(const z of MAP.D.zonas||[]){if(z.si&&!z.si())continue;const X=(YO.x-8)/16,Y=(YO.y-12)/16;if(X>=z.x-.5&&X<z.x+z.w-.5&&Y>=z.y-.5&&Y<z.y+z.h-.5){escena(z.f());return}}
 if(da('a')){const o=delante();if(o)escena(o())}else if(da('c'))escena(poder());else if(da('st')&&!P.flags.sinmenu){SON.abre();abre_menu()}}
function delante(){const[dx,dy]=DELTA[YO.dir],L=[];for(const a of ACT)if(a!==YO&&a.habla&&a.vis&&!a.sig){const d=Math.hypot(YO.x+dx*12-a.x,(YO.y+dy*10-a.y)*1.2);if(d<(a.bicho?26:19))L.push([d,a])}
 for(const o of OBJ)if(o.vis&&(o.habla||TOCA[o.k])){const f=o.f||[-6,-5,6,4],px=YO.x+dx*11,py=YO.y+dy*9;if(px>o.x+f[0]-6&&px<o.x+f[2]+6&&py>o.y+f[1]-6&&py<o.y+f[3]+6)L.push([6+Math.hypot(YO.x-o.x,YO.y-o.y)*.1,o])}
 if(!L.length)return null;L.sort((a,b)=>a[0]-b[0]);const q=L[0][1];return function*(){if(q instanceof Actor&&!q.fijo&&!q.bicho){q.ant=q.dir;q.dir=dirDe(YO.x-q.x,YO.y-q.y);q.an='q'}yield*(q.habla||TOCA[q.k])(q);if(q.ant!==undefined&&!q.vaga)q.dir=q.ant}}
const TOCA={};
let pasos=0;function encuentros(d){const e=MAP.D.enc;if(!e||e.si&&!e.si())return;pasos+=d;if(pasos>260&&azar()<d*e.tasa/900){pasos=0;const l=uno(e.l);escena((function*(){yield*combate(l)})())}}
function escena(gen){if(ESC){lanza((function*(){while(ESC)yield;escena(gen)})());return}YO.an='q';ESC=lanza((function*(){for(const k in pul)pul[k]=0;yield*gen;ESC=null;CAM.fijo=null;for(const k in pul)pul[k]=0})());return ESC}
// ---------- poderes de campo
function part(x,y,o){PART.push(Object.assign({x,y,t:0,v:30,c:'#fff',r:1},o))}
function*poder(){const L=P.grupo.filter(h=>PODER[h]&&P.flags['pod_'+h]);if(!L.length)return;let h=L[0];if(L.length>1){const i=yield*elige(L.map(x=>PODER[x].n),{ico:L.map(x=>PODER[x].e),can:1});if(i<0)return;h=L[i];if(P.grupo[0]!==h){P.grupo=[h,...P.grupo.filter(x=>x!==h)];const p=[YO.x,YO.y,YO.dir];ACT=ACT.filter(a=>a!==YO&&!a.sig);YO=new Actor(h,P.h[h].spr,0,0,p[2]);[YO.x,YO.y]=p;ACT.push(YO);sigue()}}
 if(YO.dir%2){const c=[YO.dir-1,(YO.dir+1)%8];YO.dir=c[0]}YO.an='conjura';yield*PODER[h].f(DELTA[YO.dir]);YO.an='q'}
function enfila(ks,[dx,dy],l=76){let m=null,b=l;for(const o of OBJ){if(!o.vis||!ks.includes(o.k)||o.quieto)continue;const u=(o.x-YO.x)*dx+(o.y-YO.y)*dy,v=abs((o.x-YO.x)*dy)+abs((o.y-YO.y)*dx);if(u>4&&u<b&&v<13)b=u,m=o}return m}
function casilla(x,y){const c=MAP.col[flo(y/8)]?.[flo(x/8)];return c}
function cabe(o,x,y,sy){for(const[a,b]of[[-6,-5],[6,-5],[-6,3],[6,3]]){const c=casilla(x+a,y+b);if(c===undefined||c!=='.')return c==='~'||c==='h'?'agua':0}for(const q of OBJ)if(q!==o&&q.vis&&q.f&&!q.flota&&x+6>q.x+q.f[0]&&x-6<q.x+q.f[2]&&y+3>q.y+q.f[1]&&y-5<q.y+q.f[3])return 0;for(const a of ACT)if(a.solido&&a.vis&&!a.sig&&!(sy&&a===YO)&&abs(a.x-x)<13&&abs(a.y-y)<10)return 0;return 1}
const PODER={
 nahuel:{n:'Soplo',e:'aire',*f(d){SON.viento();for(let i=0;i<26;i++){for(let j=0;j<2;j++){const q=azar(-8,8);part(YO.x+d[0]*10+q*abs(d[1]),YO.y-8+d[1]*10+q*abs(d[0]),{vx:d[0]*azar(2.4,4),vy:d[1]*azar(2.4,4),v:22,c:uno(['#e8fff0','#a8f0d0','#78d8c8']),l:7})}if(i===8){const h=enfila(['hojarasca'],d,90);if(h){h.vis=0;for(let k=0;k<40;k++)part(h.x+azar(-12,12),h.y+azar(-8,8),{vx:d[0]*2+azar(-1,1.5),vy:d[1]*2+azar(-2,.4),v:azari(30,60),c:uno(['#c87838','#e0a048','#a05828']),r:2,g:.03});h.al&&h.al()}
   const o=enfila(['nasa','barril'],d);if(o&&o.empuja)lanza(rueda(o,d))}yield}yield*esp(10);while(MAP.rueda)yield}},
 marc:{n:'Arraigo',e:'tierra',*f(d){const o=enfila(['pilar'],d,90);SON.piedra();for(let i=0;i<18;i++){part(YO.x+azar(-9,9),YO.y+azar(-4,4),{vy:-azar(.5,1.4),v:20,c:uno(['#e8b070','#b07840','#f0d8a0']),r:2});if(o)part(o.x+azar(-9,9),o.y+2+azar(-3,3),{vy:-azar(.3,1),v:16,c:'#e8a058'});yield}
   if(o){let nx=o.x+d[0]*16,ny=o.y+d[1]*16;if(o.choca&&cabe(o,nx,ny,1)!==1&&(yield*o.choca(d)))return;if(cabe(o,nx,ny,1)!==1){nx=o.x-d[0]*16;ny=o.y-d[1]*16}if(cabe(o,nx,ny,nx===o.x+d[0]*16&&ny===o.y+d[1]*16)===1){SON.tierra();tiembla(16,1);const x=o.x,y=o.y;yield*anima(22,t=>{o.x=mix(x,nx,suav(t));o.y=mix(y,ny,suav(t));if(FR%3===0)part(o.x+azar(-8,8),o.y+3,{vy:-.4,v:18,c:'#c8a880',r:2})});o.x=nx;o.y=ny;SON.golpe(.5);placas()}else{SON.no();yield*anima(8,()=>o.dx=azari(-1,1));o.dx=0}}yield*esp(6)}},
 carlos:{n:'Helada',e:'agua',*f(d){SON.carga();for(let i=0;i<20;i++){part(YO.x+azar(-14,14),YO.y-14+azar(-14,14),{vx:0,vy:.3,v:18,c:uno(['#d8f8ff','#90d8f8','#fff'])});yield}
   if(MAP.D.hielo&&!MAP.D.hielo()){return}
   const x0=YO.x,y0=YO.y;let n=0,ag=0;for(let k=1;k<30;k++){const cx=x0+d[0]*k*8,cy=y0-1+d[1]*k*8;const c=casilla(cx,cy);if(c===undefined||c==='#')break;if(c==='~'&&!ag&&k>3)break;if(c==='h'||c==='~'){let h=0;for(let q=-2;q<=2;q++)for(let r=-1;r<=1;r++){const X=flo((cx+(d[1]?q*8:r*0))/8),Y=flo((cy+(d[0]?q*8:r*0))/8);if(MAP.col[Y]?.[X]==='h'){if(!MAP.hielo.has(X+','+Y)){MAP.hielo.add(X+','+Y);n++;for(let z=0;z<2;z++)part(X*8+4,Y*8+4,{vx:azar(-.8,.8),vy:-azar(.4,1.4),g:.06,v:26,c:uno(['#fff','#b8f0ff'])})}h=1}}if(!h)break;ag=1;if(k%2)SON.hielo();yield*esp(3)}else if(ag)break}
   if(n)yield*esp(12);else yield*esp(4)}}};
function*rueda(o,d){MAP.rueda=1;let v=0,s=0;while(s<15){v=min(3,v+.35);const c=cabe(o,o.x+d[0]*v,o.y+d[1]*v,1);if(c===1){o.x+=d[0]*v;o.y+=d[1]*v;s+=v/16;o.dy=-abs(sen(s*6))*2;yield}else if(c==='agua'){const x=o.x,y=o.y;yield*anima(20,t=>{o.x=x+d[0]*17*t;o.y=y+d[1]*17*t;o.dy=-sen(t*Math.PI)*12});o.dy=0;o.flota=1;SON.ola();SON.golpe(.4);for(let k=0;k<20;k++)part(o.x+azar(-7,7),o.y,{vx:azar(-1,1),vy:-azar(1,2.4),g:.12,v:30,c:'#d8f4ff'});MAP.puente.push(o);break}else{SON.golpe(.4);break}}o.dy=0;MAP.rueda=0}
function placas(){for(const p of OBJ)if(p.k==='placa'&&p.vis&&!p.on){const o=OBJ.find(q=>q.k==='pilar'&&abs(q.x-p.x)<9&&abs(q.y-p.y)<9);if(o){p.on=1;o.quieto=1;o.x=p.x;o.y=p.y;SON.ok();SON.piedra();p.al&&escena_o(p.al)}}}
const escena_o=f=>lanza(f());
// ---------- ambiente
function ambiente(){const a=MAP.D.amb;if(!a)return;const x=CAM.x,y=CAM.y;if(a==='lucier'&&T%14===0)part(x+azar(W),y+azar(H),{v:110,vx:azar(-.25,.25),vy:azar(-.2,.1),c:'#c8f8a0',luz:1,par:1});
 if(a==='hojas'&&T%22===0)part(x+azar(W+40),y-4,{v:240,vx:-.5-azar(.4),vy:.6+azar(.3),c:uno(['#e09040','#c86830','#e8c050']),r:2,osc:1});if(a==='polvo'&&T%16===0)part(x+azar(W),y+azar(H),{v:120,vx:azar(-.08,.08),vy:-.08,c:'#c0a8b8'});if(a==='mar'&&T%260===20){SON.ola()}if(a==='brasas'&&T%10===0)part(x+azar(W),y+H,{v:200,vx:azar(-.2,.2),vy:-azar(.4,.9),c:uno(['#f8d080','#f09858','#f8f0c0']),luz:1})}
// ---------- pintar campo
const HIEL=(()=>{const c=lienzo(16,16);c.x.fillStyle='#a8dcf4';c.x.fillRect(0,0,16,16);for(let i=0;i<256;i++){const x=i%16,y=i>>4,v=(x*7+y*3)%16;if(v<3){c.x.fillStyle='#d8f6ff';c.x.fillRect(x,y,1,1)}else if((x+y*2)%13===0){c.x.fillStyle='#78b8e0';c.x.fillRect(x,y,1,1)}}return c})();
function dobj(o,ox,oy){if(!o.vis)return;const D=GEN.deco[o.k];let x=rou(o.x+o.dx-ox),y=rou(o.y+o.dy-oy);if(o.k==='placa'){g.fillStyle='#3a3448';g.fillRect(x-9,y-8,18,14);g.fillStyle=o.on?'#70d8e0':'#c8a860';g.fillRect(x-8,y-7,16,12);g.fillStyle=o.on?'#4898a8':'#8a6c40';g.fillRect(x-6,y-5,12,8);g.fillStyle=o.on?'#d0ffff':'#e8d090';g.fillRect(x-2,y-3,4,4);return}if(o.k==='hojarasca'){for(let i=0;i<34;i++){const a=i*2.4,r=Math.sqrt(i)*2.5;g.fillStyle=['#c87838','#e0a048','#a05828','#d88c40'][i%4];g.fillRect(x+rou(cos(a)*r),y-3+rou(sen(a)*r*.6),3,2)}return}
 if(o.k==='fogata'){sombra(x,y,9);g.fillStyle='#50342c';g.fillRect(x-8,y-2,16,3);g.fillStyle='#7a5038';g.fillRect(x-6,y-4,12,3);llama(x,y-3,1.3,'#f88830');return}
 if(o.k==='tercio'){const f=flo(T/8)%8;g.drawImage(IMG.monedita,f*14,0,14,14,x-7,y-10+rou(sen(T/16)),14,14);return}
 if(!D)return;if(x-D[4]>W||y-D[5]>H||x-D[4]+D[2]<0||y-D[5]+D[3]<0)return;let r=0;if(o.flota){y+=4+rou(sen(T/20+o.x));g.drawImage(IMG.deco,D[0],D[1],D[2],D[3]-6,x-D[4],y-D[5],D[2],D[3]-6);g.fillStyle='rgba(220,248,255,.7)';g.fillRect(x-8,y-4,16,1);return}
 if(o.incl){g.save();g.translate(x,y);g.rotate(o.incl);g.drawImage(IMG.deco,D[0],D[1],D[2],D[3],-D[4],-D[5],D[2],D[3]);g.restore();return}
 g.drawImage(IMG.deco,D[0],D[1],D[2],D[3],x-D[4],y-D[5],D[2],D[3]);
 if(o.k==='brasero'&&!o.apag)llama(x,y-11,1,o.col||'#f88830')}
function llama(x,y,e=1,c='#f88830'){for(let i=0;i<9;i++){const p=((T*1.3+i*13)%40)/40,w=(1-p)*4*e;g.fillStyle=p<.25?'#fff0b0':p<.55?(c==='#f88830'?'#f8c040':'#a0f0f8'):c;g.fillRect(rou(x-w/2+sen(T/7+i*2)*2*p*e),rou(y-p*15*e),max(1,rou(w)),max(1,rou(w*.9)))}}
function campo_pinta(){const m=MAP,tx=CAM.tem>0?azari(-CAM.fu,CAM.fu):0,ox=rou(CAM.x)+tx,oy=rou(CAM.y)+(CAM.tem>0?azari(-1,1):0);g.fillStyle=m.D.vacio||'#0c0a18';g.fillRect(0,0,W,H);m.D.detras&&m.D.detras(ox,oy);
 if(m.agua){const f=flo(T/16)%4;g.drawImage(IMG['a_'+m.n+f],ox,oy,W,H,0,0,W,H);if(m.D.reflejo!==0)for(const a of ACT)if(a.vis&&!a.bicho&&!a.fan&&a.an!=='tumba')a.pinta(ox,oy,2)}
 if(ox>=0&&oy>=0&&ox+W<=m.W&&oy+H<=m.H)g.drawImage(IMG['m_'+m.n],ox,oy,W,H,0,0,W,H);else g.drawImage(IMG['m_'+m.n],-ox,-oy);
 for(const k of m.hielo){const[a,b]=k.split(',').map(Number);const x=a*8-ox,y=b*8-oy;if(x>-8&&y>-8&&x<W&&y<H){const hu=(a*7+b*13)%5,iz=m.hielo.has((a-1)+','+b)?0:hu,de=m.hielo.has((a+1)+','+b)?0:(hu*3+b)%5;g.drawImage(HIEL,(a%2)*8+iz,(b%2)*8,8-iz-de,8,x+iz,y,8-iz-de,8);if(iz){g.fillStyle='#e8fbff';g.fillRect(x+iz,y,1,8)}if(de){g.fillStyle='#5898c8';g.fillRect(x+7-de,y,1,8)}if(!m.hielo.has(a+','+(b+1))&&'h~'.includes(m.col[b+1]?.[a]||'.')){g.fillStyle='#5898c8';g.fillRect(x,y+6,8,2)}if(!m.hielo.has(a+','+(b-1))){g.fillStyle='#f0feff';g.fillRect(x,y,8,1)}}}
 const L=[];for(const o of OBJ)L.push([['placa','hojarasca'].includes(o.k)||o.flota?-1:o.y+(o.ord||0),o,0]);for(const a of ACT)L.push([a.y+(a.ord||0)-(a.sig?.5+a.sig*.1:0),a,1]);L.sort((p,q)=>p[0]-q[0]);for(const[,o,k]of L)k?o.pinta(ox,oy):dobj(o,ox,oy);
 for(const p of PART){if(p.luz)continue;let x=p.x-ox+(p.osc?sen(p.t/14)*7:0),y=p.y-oy;g.fillStyle=p.c;if(p.l){g.fillRect(rou(x),rou(y),abs(p.vx)>abs(p.vy)?p.l:1,abs(p.vx)>abs(p.vy)?1:p.l)}else{const r=p.t>p.v*.7?1:p.r;g.fillRect(rou(x),rou(y),r,r)}}
 const l=m.D.luz&&m.D.luz();if(l){const c=campo_pinta.b||(campo_pinta.b=lienzo(W,H)),q=c.x;q.globalCompositeOperation='source-over';q.fillStyle=l.c;q.fillRect(0,0,W,H);q.globalCompositeOperation='lighter';const pon=(x,y,r,c)=>{x-=ox;y-=oy;if(x>-r&&y>-r&&x<W+r&&y<H+r)q.drawImage(halo(r,c),rou(x-r),rou(y-r))};
  for(const o of OBJ)if(o.vis){if(o.k==='brasero'&&!o.apag)pon(o.x,o.y-10,58+flo(sen(T/9)*1.5),o.luzc||'#a06030');if(o.k==='fogata')pon(o.x,o.y-6,78+flo(sen(T/7)*2),'#c07838');if(o.k==='farola')pon(o.x,o.y-34,48,'#a88040');if(o.k==='setaa')pon(o.x,o.y-6,24,'#306888');if(/^casa|taberna$/.test(o.k)&&l.ven){pon(o.x-22,o.y+8,26,'#906830');pon(o.x+22,o.y+8,26,'#906830')}if(o.k==='menhir')pon(o.x,o.y-14,28,'#286878')}
  for(const a of ACT)if(a.fan&&a.vis)pon(a.x,a.y-14,30,'#305878');if(l.yo)pon(YO.x,YO.y-12,l.yo,l.yoc||'#806858');for(const[x,y,r,c]of l.p||[])pon(x*16+8,y*16+8,r,c);
  g.globalCompositeOperation='multiply';g.drawImage(c,0,0);g.globalCompositeOperation='source-over'}
 for(const p of PART)if(p.luz){const x=rou(p.x-ox),y=rou(p.y-oy),a=p.par?sen(p.t/p.v*Math.PI)*(sen(p.t/9)>-.3?1:.2):1-p.t/p.v;if(a>.3){g.globalCompositeOperation='lighter';g.globalAlpha=.4*a;g.drawImage(halo(6,p.c),x-6,y-6);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle=p.c;g.fillRect(x,y,1,1)}}
 for(const e of EMO){const a=e.a;if(!a.vis)continue;const x=rou(a.x-ox),k=min(1,e.t/8),y=rou(a.cara-oy-4-rebote(k)*7);globito(e.k,x,y,e.t)}m.D.encima&&m.D.encima(ox,oy)}
function globito(k,x,y,t){g.fillStyle='#181830';g.fillRect(x-8,y-13,16,13);g.fillRect(x-7,y-14,14,15);g.fillStyle='#f8f4e8';g.fillRect(x-7,y-13,14,13);g.fillRect(x-1,y,2,2);const c='#c03848',d='#303050';const f=(a,b,w,h,q)=>{g.fillStyle=q;g.fillRect(x+a,y+b,w,h)};
 if(k==='!'){f(-1,-11,3,6,c);f(-1,-4,3,2,c)}if(k==='?'){f(-3,-11,6,2,d);f(1,-9,2,2,d);f(-1,-7,2,2,d);f(-1,-4,2,2,d)}if(k==='…'){for(let i=0;i<3;i++)if(t>10+i*10)f(-5+i*4,-6,2,2,d)}if(k==='gota'){f(-1,-11,2,2,'#4898e8');f(-2,-9,4,4,'#4898e8');f(-1,-5,2,1,'#4898e8')}if(k==='amor'){f(-4,-10,3,3,c);f(1,-10,3,3,c);f(-4,-8,8,2,c);f(-2,-6,4,2,c);f(-1,-4,2,1,c)}if(k==='ira'){f(-4,-10,3,1,c);f(-2,-10,1,3,c);f(1,-10,1,3,c);f(1,-8,3,1,c);f(-4,-5,3,1,c);f(-2,-5,1,3,c);f(1,-5,3,1,c);f(1,-5,1,3,c)}if(k==='nota'){f(0,-11,1,7,d);f(0,-11,4,2,d);f(-3,-5,4,3,d)}if(k==='z'){f(-3,-10,6,1,d);f(1,-9,1,1,d);f(-1,-7,1,1,d);f(-3,-5,6,1,d)}}
const emo=(id,k)=>{const a=typeof id==='string'?act(id):id;if(a){EMO=EMO.filter(e=>e.a!==a);EMO.push({a,k,t:0});if(k==='!')SON.salto();else if(k==='?')T_(500,.08,{v:.12,f2:700})}};
// ---------- órdenes de guion
function*anda(id,x,y,v=1.1){const a=typeof id==='string'?act(id):id;if(!a)return;const X=x*16+8,Y=y*16+12;a.guiado=1;a.an='anda';for(let n=0;n<900;n++){const dx=X-a.x,dy=Y-a.y,d=Math.hypot(dx,dy);if(d<=v)break;a.dir=dirDe(abs(dx)<1?0:dx,abs(dy)<1?0:dy);a.x+=dx/d*v;a.y+=dy/d*v;yield}a.x=X;a.y=Y;a.an='q';a.guiado=0}
function*salta(id,h=14,n=22){const a=typeof id==='string'?act(id):id;if(!a)return;SON.salto();yield*anima(n,t=>a.z=sen(t*Math.PI)*h);a.z=0}
const pose=(id,p)=>{const a=act(id);if(a)a.an=p},gira=(id,d)=>{const a=act(id);if(a)a.dir=d},miraa=(id,o)=>{const a=act(id),b=act(o);if(a&&b)a.dir=dirDe(b.x-a.x,b.y-a.y)};
function*viaja(m,x,y,d,n=20){yield*fun(1,n);carga(m,x,y,d);yield*esp(4);yield*fun(0,n)}
// ---------- bocadillos
const QUIEN={nahuel:['Nahuel','#78b080',230],marc:['Marc','#c87850',165],carlos:['Carlos','#d85898',130],wert:['Wert','#8088a8',105],olalla:['Olalla','#d8a848',290],ibarne:['Ibarne','#e0c060',255],urraca:['Doña Urraca','#78c0e0',360],posadera:['Remei','#c86858',300],mercader:['Mercader','#a070c0',180],preso:['Viejo','#a89c80',150],nina:['Niña','#e0b048',420],zorro:['Perpetua','#e08848',330],buho:['Notario','#a890b0',200],mambolas:['','#70d8e0',90],guardia:['Alguacil','#a8b4c4',190]};
function trozos(s){const o=[];let a='';for(const c of s){if(c==='*'||c==='~'){a=a===c?'':c;continue}o.push([c,a])}return o}
function*lee(s){P.flags.leidas=(P.flags.leidas||0)+1;SON.luz();SON.noche();const L=parte(s,150);BOC.pens={L,t:0};for(let i=0;i<24;i++){BOC.pens.t++;yield}for(const k in pul)pul[k]=0;while(!ace()&&!da('b')&&!da('c')){BOC.pens.t++;yield}}
function ojo(x,y,t){const c=t%90<6;g.fillStyle='#201820';g.fillRect(x-5,y-3,11,7);g.fillStyle='#f8f0d0';if(c)g.fillRect(x-4,y,9,1);else{g.fillRect(x-3,y-2,7,5);g.fillRect(x-4,y-1,9,3);g.fillStyle='#3a9a80';g.fillRect(x-1+rou(sen(t/20)),y-2,3,5);g.fillStyle='#201820';g.fillRect(x+rou(sen(t/20)),y-1,1,3)}}
function*elige(l,o={}){const w=max(...l.map(ancho))+30+(o.ico?14:0),h=l.length*14+10;SEL={l,i:o.i||0,o,w,h,e:0,x:o.x??(W-w-8),y:o.y??(H-h-10),t:0};SON.abre();yield*anima(6,k=>SEL.e=k);for(const k in pul)pul[k]=0;for(;;){SEL.t++;if(nav('ar')){SEL.i=(SEL.i+l.length-1)%l.length;SON.mueve()}if(nav('ab')){SEL.i=(SEL.i+1)%l.length;SON.mueve()}if(ace()){SON.ok();break}if(o.can&&(da('b')||da('c'))){SEL.i=-1;SON.no();break}yield}const r=SEL.i;SEL=null;yield;return r}
// recogida: la moneda-tercio decide; el objeto cae, rueda y se queda de canto en la mano
function*recibe(ic,s,n=1){const y=YO;y.dir=0;y.an='alza';const o={ic,t:0,s};MAP.cae=o;SON.moneda();yield*anima(34,t=>{o.p=t;o.t++});SON.ok();SON.moneda(.05);AVISO={s,ic,t:0,n:9999};for(const k in pul)pul[k]=0;while(!ace()&&!da('b')){o.t++;yield}MAP.cae=null;AVISO.n=AVISO.t+8;y.an='q'}
function cae_pinta(){const o=MAP&&MAP.cae;if(!o)return;const x=rou(YO.x-CAM.x),y=rou(YO.y-CAM.y),p=o.p||0;const h=p<.6?mix(-46,0,(p/.6)**2):-abs(sen((p-.6)/.4*Math.PI))*6*(1-p);const an=cos((1-p)*14);const w=max(2,abs(an)*24);g.drawImage(IMG.iconos,GEN.iconos.indexOf(o.ic)*24,0,24,24,rou(x-9-w/2),rou(y-54+h),rou(w),24)}
const avisa=(s,ic,n=130)=>{AVISO={s,ic,t:0,n}};
