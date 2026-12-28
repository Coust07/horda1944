// COMBATE CON DADOS · el enemigo que se sale de su carta para pegar (v0.99.194, idea de Raúl, 28-dic: «que los enemigos se salgan de su carta, la mitad, y golpeen así»).
// Voltea a ver a quién le va a pegar, brinca medio cuerpo fuera del marco, suelta el zarpazo y regresa. Usa el MISMO dibujo de su carta, partido en cuerpo, cabeza y brazos
// (fx/salto/, los saca /home/claude/blender/recorte/figura.py). Quien no está en FIG pega como siempre.
// DSALTO.trae(img) va cargando · DSALTO.listo(img) · DSALTO.golpe({id,carta,blanco,capa,img,vel,modo}) → {pega,fin}: promesas del golpe y del regreso. modo: 'si', 'falla' o 'para'.
const DSALTO=(()=>{
const DIR='fx/salto/',FIG={'z-corredor.jpg':{n:'corredor',w:880,h:660,ci:[430,330],ca:[498,188],i:[372,176],d:[560,225]}};
const PZ=['sombra','cuerpo','brazo-d','brazo-i','cabeza','fondo'],IM={},ACT={},quieto=()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){return false}};
let reloj=()=>performance.now();
const src=(f,p)=>DIR+f.n+'-'+p+'.webp';
function trae(img){const f=FIG[img];if(!f)return null;if(!IM[f.n]){const m=IM[f.n]={ok:0};m.p=Promise.all(PZ.map(p=>new Promise((si,no)=>{const i=new Image();i.onload=()=>i.decode?i.decode().then(si,si):si();i.onerror=no;i.src=src(f,p);m[p]=i}))).then(()=>{m.ok=1},()=>{delete IM[f.n]})}return IM[f.n].p}
const listo=img=>{const f=FIG[img];if(!f||quieto())return false;if(!IM[f.n]||!IM[f.n].ok){trae(img);return false}return true};
// ---------- curvas ----------
const cl=t=>Math.max(0,Math.min(1,t)),L=(a,b,t)=>a+(b-a)*t,sal=t=>1-Math.pow(1-t,3),ent=t=>t*t*t,io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,reb=t=>1+2.70158*Math.pow(t-1,3)+1.70158*Math.pow(t-1,2);
const pista=(T,t)=>{if(t<=T[0][0])return T[0][1];for(let i=1;i<T.length;i++)if(t<=T[i][0])return L(T[i-1][1],T[i][1],(T[i][2]||io)(cl((t-T[i-1][0])/(T[i][0]-T[i-1][0]))));return T[T.length-1][1]};
// tiempos (ms a velocidad normal): voltea a ver · brinca · pega · se queda un instante · regresa
const VE=240,ALTO=470,PEGA=570,SUELTA=730,CASA=1230;
const RAPIDO=v=>v<=1?1:v<=2?1.4:1.8;                    // en RÁPIDO corre más, pero no al doble: se tiene que alcanzar a ver
function golpe(o){const f=FIG[o.img],m=IM[f.n];if(ACT[o.id])ACT[o.id].corta();
 const P=o.capa,R=P.getBoundingClientRect(),c=o.carta.getBoundingClientRect(),v=o.blanco.getBoundingClientRect(),cw=c.width,ch=c.height,U=cw/7,V=RAPIDO(o.vel||1),mo=o.modo||'si';
 // hacia dónde y qué tan lejos: el brazo alcanza unos 5.2 a su lado y 5.2 para abajo; lo demás lo pone la carta al aventarse
 const dx=(v.left+v.width/2-c.left-cw/2)/U,dy=(v.top+v.height/2-c.top-ch/2)/U,s=dx>.6?1:-1,falta=mo==='falla'?1.7:0,tx=dx-s*5.2-s*falta*.6,ty=dy-5.2-falta;
 const S=document.createElement('div');S.className='salC';P.appendChild(S);
 const K=o.carta.cloneNode(true);K.classList.remove('gol','tu','ap','am','v1','no');K.classList.add('salK');K.removeAttribute('data-id');K.removeAttribute('data-dd');K.querySelectorAll('[data-dd]').forEach(e=>e.removeAttribute('data-dd'));S.appendChild(K);
 const oc=o.carta.animate([{opacity:0},{opacity:0}],{duration:60000,fill:'both'});          // la carta de verdad se esconde sin tocar su estilo: pinta() la puede redibujar mientras
 const wi=cw*.92,hi=ch*.58,k=Math.max(hi/f.h,wi/f.w),aw=f.w*k,ah=f.h*k,ax=(wi-aw)/2,ay=(hi-ah)*.22,yb=ch*.605;
 const fo=K.querySelector('.fo'),vivo=o.carta.querySelector('.fo'),fase=e=>{try{return e.getAnimations()[0].currentTime}catch(_){return null}};fo.style.backgroundImage=`url(${src(f,'fondo')})`;
 const F=document.createElement('div');F.className='salF';K.appendChild(F);
 const capa=(p,piv,op)=>{const w=document.createElement('div'),y=document.createElement('div'),b=document.createElement('div'),i=m[p].cloneNode();w.className='salW';y.className='salY';b.className='salB';y.style.cssText=`left:${ax}px;top:${ay}px;width:${aw}px;height:${ah}px;transform-origin:${f.ci[0]/f.w*100}% ${f.ci[1]/f.h*100}%`;if(piv)i.style.transformOrigin=`${piv[0]/f.w*100}% ${piv[1]/f.h*100}%`;y.appendChild(i);b.appendChild(y);w.appendChild(b);F.appendChild(w);if(op!=null)w.style.opacity=op;return {w,b,y,i}};
 const lado=s<0?['brazo-i',f.i]:['brazo-d',f.d],otro=s<0?['brazo-d',f.d]:['brazo-i',f.i];
 const so=capa('sombra',null,0),cu=capa('cuerpo'),b2=capa(otro[0],otro[1]),g2=capa(lado[0],lado[1],0),g1=capa(lado[0],lado[1],0),br=capa(lado[0],lado[1]),cb=capa('cabeza',f.ca),TO=[so,cu,b2,g2,g1,br,cb];
 {const t=fase(vivo);[fo,...TO.map(q=>q.b)].forEach(e=>{try{const a=e.getAnimations()[0];if(a&&t!=null)a.currentTime=t}catch(_){}})}
 // el zarpazo: tres garras gordas en medio y con punta
 let X=null;if(mo==='si'){X=document.createElementNS('http://www.w3.org/2000/svg','svg');X.setAttribute('class','salX');X.setAttribute('viewBox','0 0 100 128');X.style.cssText=`left:${v.left-R.left-v.width*.18}px;top:${v.top-R.top-v.height*.1}px;width:${v.width*1.36}px;height:${v.height*1.2}px${s>0?';transform:scaleX(-1)':''}`;
  X.innerHTML=[[12,10,40,64,52,116,9],[34,2,60,56,72,112,11],[58,4,80,48,88,96,8]].map(([x0,y0,x1,y1,x2,y2,g])=>`<path d="M${x0} ${y0}Q${x1+g*.5} ${y1-g*.4} ${x2} ${y2}Q${x1-g*.55} ${y1+g*.45} ${x0} ${y0}Z"/>`).join('');S.appendChild(X)}
 // pistas. Lo que va para un lado se voltea con s
 const pa=mo==='para',TX=[[0,0],[VE,-s*.35,sal],[VE+110,-s*.7,sal],[PEGA-15,tx,ent],[SUELTA,tx+s*(pa?-1.2:.3),sal],[CASA,0]],TY=[[0,0],[VE,-.2,sal],[VE+110,-.55,sal],[PEGA-15,ty,ent],[SUELTA,ty+(pa?-1.3:.4),sal],[CASA,0]],TR=[[0,0],[VE+110,-s*4,sal],[PEGA-15,s*7,ent],[SUELTA,s*(pa?-3:5),sal],[CASA,0]],
  ES=[[0,1],[VE,1.035,sal],[ALTO,2.15,reb],[PEGA,2.75,ent],[SUELTA,pa?2.45:2.8,sal],[CASA-70,1]],GX=[[0,0],[VE,0],[ALTO,-s*.4,sal],[PEGA,s*3.1,ent],[SUELTA,s*(pa?1.6:3.3),sal],[CASA-70,0]],GY=[[0,0],[VE,0],[ALTO,-1.2,sal],[PEGA,1,ent],[SUELTA,pa?-.6:1.25,sal],[CASA-70,0]],
  GR=[[0,0],[VE,-s*4,sal],[ALTO,-s*15,sal],[PEGA,s*34,ent],[SUELTA,s*(pa?6:38),sal],[CASA-70,0]],BR=s<0?[[0,0],[VE,14,sal],[ALTO-10,98,sal],[ALTO+20,100],[PEGA+5,-4,ent],[SUELTA,pa?66:-20,sal],[CASA-110,0]]:[[0,0],[VE,-12,sal],[ALTO-10,-118,sal],[ALTO+20,-120],[PEGA+5,-10,ent],[SUELTA,pa?-78:6,sal],[CASA-110,0]],
  B2=[[0,0],[VE,s*4,sal],[ALTO,s*20,sal],[PEGA,-s*22,ent],[SUELTA,-s*28,sal],[CASA-110,0]],
  // la cabeza: primero voltea a ver a quién y ya no lo pierde de vista (la barbilla le apunta a la cara, vaya donde vaya el cuerpo), sin pasarse de lo que da un cuello
  MIRA=[[0,0],[90,0],[VE-20,1,sal],[SUELTA,1],[CASA-60,0]],CX=[[0,0],[90,0],[VE-20,s*7,sal],[ALTO,s*5],[PEGA,s*8,ent],[SUELTA,s*9,sal],[CASA-60,0]],CY=[[0,0],[90,0],[VE-20,6,sal],[ALTO,3],[PEGA,11,ent],[SUELTA,12,sal],[CASA-60,0]],CS=[[0,1],[90,1],[VE-20,.945,sal],[ALTO,.955],[PEGA,.97],[SUELTA,.97],[CASA-60,1]],CA=[[0,1],[ALTO,1],[PEGA,.95,ent],[SUELTA,.95],[CASA-60,1]];
 const gi=(g,x,y)=>{const a=g*Math.PI/180;return [x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)]},LIM=(v,m)=>Math.max(-m,Math.min(m,v));
 // cuánto hay que girarle la cabeza en su cuello para que vea a la cara de su blanco en el momento t
 const mira=t=>{const w=pista(MIRA,t);if(!w)return 0;const gr=pista(GR,t),tr=pista(TR,t),e=pista(ES,t),q=gi(gr,(f.ca[0]-f.ci[0])*k,(f.ca[1]-58-f.ci[1])*k),h=gi(tr,ax+cw*.04+f.ci[0]*k+pista(GX,t)*U+q[0]*e-cw/2,ay+ch*.03+f.ci[1]*k+pista(GY,t)*U+q[1]*e-ch/2),
  a=dx*U-h[0]-pista(TX,t)*U,b=(dy-1.7)*U-h[1]-pista(TY,t)*U;return w*LIM(LIM(Math.atan2(-a,Math.max(b,U))*180/Math.PI,pista([[0,17],[ALTO,17],[PEGA,24]],t))-gr-tr,34)};
 let vivoA=1,pego=0,siP,siF;const pega=new Promise(r=>siP=r),fin=new Promise(r=>siF=r),t0=reloj();
 const cuadro=t=>{const n=cl((pista(ES,t)-1)/.5);
  K.style.transform=`translate(${pista(TX,t)*U}px,${pista(TY,t)*U}px) rotate(${pista(TR,t)}deg)`;
  const cuerpo=(q,x)=>{q.y.style.transform=`translate(${pista(GX,x)*U}px,${pista(GY,x)*U}px) rotate(${pista(GR,x)}deg) scale(${pista(ES,x)})`};
  cuerpo(so,t);cuerpo(cu,t);cuerpo(b2,t);cuerpo(br,t);cuerpo(cb,t);cuerpo(g1,t-26);cuerpo(g2,t-48);so.w.style.opacity=n*.9;
  br.i.style.transform=`rotate(${pista(BR,t)}deg)`;g1.i.style.transform=`rotate(${pista(BR,t-26)}deg)`;g2.i.style.transform=`rotate(${pista(BR,t-48)}deg)`;b2.i.style.transform=`rotate(${pista(B2,t)}deg)`;
  cb.i.style.transform=`translate(${pista(CX,t)*k}px,${pista(CY,t)*k}px) rotate(${mira(t)}deg) scale(${pista(CS,t)},${pista(CA,t)})`;
  const ra=t>ALTO+20&&t<PEGA+70;g1.w.style.opacity=ra?.34:0;g2.w.style.opacity=ra?.18:0;
  // dentro de la carta no se sale de su ventana; al brincar solo se le tapan las piernas con la parte de abajo
  const M=1600*n,a=cw*.04*(1-n)-M,b=cw-cw*.04*(1-n)+M,y=ch*.03*(1-n)-M,ab=`polygon(${a}px ${y}px,${b}px ${y}px,${b}px ${yb+M}px,${cw*.97}px ${yb+M}px,${cw*.97}px ${yb}px,${cw*.03}px ${yb}px,${cw*.03}px ${yb+M}px,${a}px ${yb+M}px)`;
  so.w.style.clipPath=cu.w.style.clipPath=ab;b2.w.style.clipPath=br.w.style.clipPath=cb.w.style.clipPath=n<.03?`polygon(${cw*.04}px ${ch*.03}px,${cw*.96}px ${ch*.03}px,${cw*.96}px ${yb}px,${cw*.04}px ${yb}px)`:'none';
  if(X){const z=cl((t-PEGA+30)/70);X.style.opacity=t>PEGA-30?1-cl((t-PEGA-220)/330):0;X.querySelectorAll('path').forEach((p,i)=>{const r=cl(z*1.5-i*.22);p.style.transform=`scale(${r})`;p.style.opacity=r>0?1:0})}};
 const acaba=()=>{if(!vivoA)return;vivoA=0;if(ACT[o.id]===yo)delete ACT[o.id];if(!pego){pego=1;siP()}S.remove();oc.cancel();siF()},yo={corta:acaba,cuadro};ACT[o.id]=yo;
 cuadro(0);const paso=()=>{if(!vivoA)return;if(!S.isConnected)return acaba();let t=(reloj()-t0)*V;
  // si cae a medio golpe (un contratiro), la figura se va con su carta
  if(!o.carta.isConnected||o.carta.classList.contains('sale')){if(!yo.cae){yo.cae=reloj();if(!pego){pego=1;siP()}}const q=cl((reloj()-yo.cae)/260);S.style.opacity=1-q;if(q>=1)return acaba()}
  if(t>=PEGA&&!pego){pego=1;siP()}if(t>=CASA)return acaba();cuadro(t);requestAnimationFrame(paso)};requestAnimationFrame(paso);return {pega,fin,PEGA:PEGA/V,CASA:CASA/V}}
return {trae,listo,golpe,FIG,ACT,CASA,PEGA,get reloj(){return reloj},set reloj(f){reloj=f}}})();
