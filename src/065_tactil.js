// ---------- mandos táctiles: cruceta y botones, en vertical y en horizontal
let TACTIL=false;
const TAC=(()=>{const el=document.createElement('div');el.id='tac';el.innerHTML='<div id="cruz"><i class="ar"></i><i class="de"></i><i class="ab"></i><i class="iz"></i><b></b></div><div class="bt" data-k="a">A</div><div class="bt" data-k="b">B</div><div class="bt" data-k="c">C</div><div class="bt" data-k="st"><s></s><s></s><s></s></div>';document.body.appendChild(el);
 const cruz=el.querySelector('#cruz'),bts=[...el.querySelectorAll('.bt')],dedos=new Map(),DIR=['ar','ab','iz','de'];let C=null,Bs=[];
 const mide=()=>{const r=cruz.getBoundingClientRect();C={x:r.x+r.width/2,y:r.y+r.height/2,r:r.width/2};Bs=bts.map(b=>{const r=b.getBoundingClientRect();return{k:b.dataset.k,x:r.x+r.width/2,y:r.y+r.height/2,r:Math.max(26,r.width/2)}})};
 const boton=(x,y)=>{let m=null,d0=1.45;for(const b of Bs){const d=Math.hypot(x-b.x,y-b.y)/b.r;if(d<d0){d0=d;m=b}}return m&&m.k};
 // andando se admiten diagonales; en menús y combate solo una dirección cada vez
 const direc=(x,y)=>{const dx=x-C.x,dy=y-C.y,ax=abs(dx),ay=abs(dy);if(Math.hypot(dx,dy)<C.r*.2)return[];const h=dx<0?'iz':'de',v=dy<0?'ar':'ab';if(MODO==='campo'&&!ESC&&min(ax,ay)>max(ax,ay)*.45)return[h,v];return[ax>ay?h:v]};
 const aplica=()=>{const on=new Set();for(const d of dedos.values())for(const k of d.ks)on.add(k);for(const k of[...DIR,'a','b','c','st'])if(!!tec[k]!==on.has(k)&&(on.has(k)||aplica.u.has(k)))pulsa(k,on.has(k)?1:0);aplica.u=on;for(const b of bts)b.classList.toggle('on',on.has(b.dataset.k));for(const k of DIR)cruz.classList.toggle('p'+k,on.has(k))};aplica.u=new Set();
 const pantalla=(x,y)=>{const r=pant.getBoundingClientRect();return x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom};
 const activa=()=>{if(TACTIL)return;TACTIL=true;document.body.classList.add('tactil');ajusta()};
 addEventListener('pointerdown',e=>{if(e.pointerType!=='touch')return;activa();e.preventDefault();const x=e.clientX,y=e.clientY,k=boton(x,y);if(k){dedos.set(e.pointerId,{t:'b',ks:[k]});navigator.vibrate&&navigator.vibrate(8)}
  else if(Math.hypot(x-C.x,y-C.y)<C.r*1.6)dedos.set(e.pointerId,{t:'d',ks:direc(x,y)});
  else if(pantalla(x,y)&&MODO==='titulo'&&TI.m&&TI.sal===undefined){const R=pant.getBoundingClientRect(),i=(x-R.left)/R.width<.5?0:1;if((y-R.top)/R.height>.72)if(TI.i===i)dedos.set(e.pointerId,{t:'p',ks:['a']});else dedos.set(e.pointerId,{t:'p',ks:[i?'de':'iz']});else return}
  else if(pantalla(x,y)&&(BOC||MODO==='titulo'&&!TI.m&&TI.sal===undefined||AVISO&&AVISO.n>9000))dedos.set(e.pointerId,{t:'p',ks:['a']});else return;aplica()},{passive:false});
 addEventListener('pointermove',e=>{const d=dedos.get(e.pointerId);if(!d)return;if(d.t==='d')d.ks=direc(e.clientX,e.clientY);else if(d.t==='b'){const k=boton(e.clientX,e.clientY);if(k&&k!=='st'&&d.ks[0]!=='st')d.ks=[k]}else return;aplica()});
 let llena=0;const fuera=e=>{if(e.pointerType==='touch'){AU.arranca();if(!llena&&/Android/.test(navigator.userAgent)&&!document.fullscreenElement&&document.documentElement.requestFullscreen){llena=1;document.documentElement.requestFullscreen({navigationUI:'hide'}).catch(()=>{})}}if(dedos.delete(e.pointerId))aplica()};addEventListener('pointerup',fuera);addEventListener('pointercancel',fuera);
 addEventListener('touchend',e=>{AU.arranca();if(e.cancelable)e.preventDefault()},{passive:false});for(const n of['touchmove','gesturestart','dblclick','contextmenu','selectstart'])addEventListener(n,e=>{if(TACTIL&&e.cancelable)e.preventDefault()},{passive:false});
 const suelta=()=>{dedos.clear();aplica()};addEventListener('blur',suelta);
 // al irse a otra aplicación: silencio y partida a salvo
 document.addEventListener('visibilitychange',()=>{if(document.hidden){suelta();if(TACTIL&&P&&MAP&&YO&&MODO==='campo'&&!ESC&&!BOC&&!P.flags.sinmenu)guardar();if(AU.cx)AU.cx.suspend()}else if(AU.cx)AU.cx.resume()});
 const pon=(o,x,y)=>{el.style.setProperty('--d',o.d+'px');el.style.setProperty('--b',o.b+'px');for(const[n,p]of[[cruz,o.cruz],...bts.map(b=>[b,o[{a:'A',b:'B',c:'C',st:'st'}[b.dataset.k]]])]){n.style.left=x+p[0]+'px';n.style.top=y+p[1]+'px'}mide()};
 return{mide,activa,suelta,pon}})();
// Reparto: se prueban los dos agarres (mandos debajo o a los lados) y gana el que deja el juego más grande. Los mandos nunca lo tapan.
let AGARRE='';
function reparto(aw,ah){const c=(v,a,b)=>max(a,min(b,v)),K=1.5;
 // debajo: pulgares en la mitad baja
 const V={};{const d=c(aw*.43,116,200),b=c(aw*.175,46,84),alto=max(d,b*2.25)+b*.55+34;V.w=min(aw,(ah-alto-8)*K);V.h=V.w/K;const hueco=ah-V.h-alto;V.x=(aw-V.w)/2;V.y=hueco*.3;
  const y0=V.y+V.h,mg=c(aw*.045,8,60),cy=min(y0+max(d,b*2.25)/2+14+hueco*.42,ah-b*.55-22-max(d,b*2.25)/2);
  Object.assign(V,{m:'vert',d,b,cruz:[mg+d/2,cy],A:[aw-mg-b*.5,cy-b*.12],B:[aw-mg-b*1.55,cy+b*.62],C:[aw-mg-b*1.3,cy-b*.75],st:[aw/2,min(ah-b*.27-10,cy+max(d,b*2.25)/2+b*.27+16)]})}
 // a los lados: una columna por mano, del ancho justo
 const L={};{const col=c(aw*.165,104,190),d=min(col-6,ah*.5),b=min((col-8)/2.06,ah*.2,84);L.w=min(aw-col*2,ah*K);L.h=L.w/K;const lado=(aw-L.w)/2;L.x=lado;L.y=(ah-L.h)/2;
  const cy=min(ah-d/2-10,max(ah*.6,ah-300)),cx=min(lado/2,d/2+34),R=aw-min(lado/2,b*1.03+34);
  Object.assign(L,{m:'lado',d,b,cruz:[cx,cy],A:[R+b*.53,cy-b*.1],B:[R-b*.53,cy+b*.62],C:[R-b*.4,cy-b*.72],st:[R,max(b*.26+8,min(cy-b*1.9,ah*.16))]})}
 return V.w>=L.w?V:L}
function ajusta(){const r=window.devicePixelRatio||1;
 if(!TACTIL){const e=max(1,flo(min(innerWidth*r/W,innerHeight*r/H)));pant.width=W*e;pant.height=H*e;pant.style.cssText=`width:${W*e/r}px;height:${H*e/r}px`;return}
 const cs=getComputedStyle(document.body),q=k=>parseFloat(cs.getPropertyValue('padding-'+k))||0,vv=window.visualViewport,zo=vv&&abs(vv.scale-1)<.01;
 const sl=q('left'),st_=q('top'),aw=innerWidth-sl-q('right'),ah=(zo?min(innerHeight,vv.height):innerHeight)-st_-q('bottom');if(aw<50||ah<50)return;
 const o=reparto(aw,ah);if(AGARRE&&AGARRE!==o.m)TAC.suelta();AGARRE=o.m;document.body.classList.toggle('vert',o.m==='vert');
 const e=max(1,Math.ceil(o.w*r/W-.02));if(pant.width!==W*e){pant.width=W*e;pant.height=H*e}pant.style.cssText=`position:fixed;width:${o.w}px;height:${o.h}px;left:${sl+o.x}px;top:${st_+o.y}px;image-rendering:${abs(o.w*r/W-e)<.03?'pixelated':'auto'}`;
 TAC.pon(o,sl,st_)}
if(matchMedia('(pointer:coarse)').matches&&!matchMedia('(any-pointer:fine)').matches)TAC.activa();
addEventListener('resize',ajusta);if(window.visualViewport)visualViewport.addEventListener('resize',ajusta);
// al girar, algunos navegadores tardan en dar las medidas buenas
addEventListener('orientationchange',()=>{for(const t of[60,250,600])setTimeout(ajusta,t)});
