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
  else if(pantalla(x,y)&&(BOC||MODO==='titulo'&&!TI.m&&TI.sal===undefined||AVISO&&AVISO.n>9000))dedos.set(e.pointerId,{t:'p',ks:['a']});else return;aplica()},{passive:false});
 addEventListener('pointermove',e=>{const d=dedos.get(e.pointerId);if(!d)return;if(d.t==='d')d.ks=direc(e.clientX,e.clientY);else if(d.t==='b'){const k=boton(e.clientX,e.clientY);if(k&&k!=='st'&&d.ks[0]!=='st')d.ks=[k]}else return;aplica()});
 const fuera=e=>{if(e.pointerType==='touch')AU.arranca();if(dedos.delete(e.pointerId))aplica()};addEventListener('pointerup',fuera);addEventListener('pointercancel',fuera);
 addEventListener('touchend',e=>{AU.arranca();if(e.cancelable)e.preventDefault()},{passive:false});for(const n of['touchmove','gesturestart','dblclick','contextmenu','selectstart'])addEventListener(n,e=>{if(TACTIL&&e.cancelable)e.preventDefault()},{passive:false});
 const suelta=()=>{dedos.clear();aplica()};addEventListener('blur',suelta);
 // al irse a otra aplicación: silencio y partida a salvo
 document.addEventListener('visibilitychange',()=>{if(document.hidden){suelta();if(TACTIL&&P&&MAP&&YO&&MODO==='campo'&&!ESC&&!BOC&&!P.flags.sinmenu)guardar();if(AU.cx)AU.cx.suspend()}else if(AU.cx)AU.cx.resume()});
 return{mide,activa,suelta}})();
function ajusta(){const r=window.devicePixelRatio||1,cs=getComputedStyle(document.body),q=k=>parseFloat(cs.getPropertyValue(k))||0;const st_=q('padding-top'),sb=q('padding-bottom'),sl=q('padding-left'),sr=q('padding-right'),aw=innerWidth-sl-sr,ah=innerHeight-st_-sb;
 if(!TACTIL){const e=max(1,flo(min(innerWidth*r/W,innerHeight*r/H)));pant.width=W*e;pant.height=H*e;pant.style.cssText=`width:${W*e/r}px;height:${H*e/r}px`;return}
 const vert=innerHeight>innerWidth;document.body.classList.toggle('vert',vert);
 // en vertical la pantalla va arriba a todo el ancho; en horizontal, al centro
 const w=vert?min(aw,(ah-230)*1.5):min(aw,ah*1.5),h=w/1.5,e=max(1,Math.ceil(w*r/W-.02));pant.width=W*e;pant.height=H*e;const suelto=ah-h;pant.style.cssText=`position:fixed;width:${w}px;height:${h}px;left:${sl+(aw-w)/2}px;top:${vert?st_+max(0,min(suelto*.14,(suelto-250)*.5)):st_+(ah-h)/2}px;image-rendering:${abs(w*r/W-e)<.03?'pixelated':'auto'}`;TAC.mide()}
if(matchMedia('(pointer:coarse)').matches&&!matchMedia('(any-pointer:fine)').matches)TAC.activa();
addEventListener('resize',ajusta);addEventListener('orientationchange',()=>setTimeout(ajusta,250));
