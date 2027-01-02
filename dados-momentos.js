// COMBATE CON DADOS · cada carta fuerte con su momento, lo que se avienta va pintado y la venda se ve (v0.99.205, Raúl, 29-dic 13:01: «dale» a los puntos 3, 4 y 5 de la auditoría de animaciones).
// Antes 28 de las 45 cartas de ataque eran el mismo fogonazo, la granada volaba como una ficha redonda y curar era un «+7». Solo es dibujo y sonido: aquí no se decide ningún daño.
// Las armas salieron de los dibujos de Raúl (la Ithaca, el Springfield con mira, el BAR, la Viuda, la bazuca y su cohete…): fx/mom/, las corta /home/claude/momentos/armas.py. Lo que no estaba dibujado (pico, venda limpia) lo hace props205.py.
// Cómo está hecho: un solo lienzo encima de las cartas; cada cosa que se mueve es una función del tiempo (pon) y cada momento es un guion con esperas (esp). Usa el reloj de DSALTO.
// DMOM.trae(cartas) baja lo suyo · sabe(a) ya está abajo · saca(o) el arma sale y apunta mientras caen los dados · ataca(o) y zona(o) → {pega,fin,re} · cura(o) la venda · reac(o) cómo se duele el que lo recibe · baja(id) guarda el arma · corta(id)
// o: {a,id,carta,blanco,L,x,y,capa,em,vel,falla,para,cri,rg,nue (ya tiene su dibujo de espaldas),suya() (v0.99.208: pega él con su propia pala: aquí nada más va lo que le hace al otro),tira(),nuestro(),so(nombre,tono,volumen),tiembla,boom,toca(i)}
const DMOM=(()=>{if(typeof DSALTO==='undefined'||!DSALTO._.poses)return null;
const {cl,L,sal,ent,io,reb,pista,entre}=DSALTO._,PI=Math.PI,sen=Math.sin,cos=Math.cos,abs=Math.abs,hyp=Math.hypot,at=Math.atan2,GR=180/PI,az=(a,b)=>a+Math.random()*(b-a),lin=t=>t;
const RAPIDO=v=>v<=1?1:v<=2?1.4:1.8,rel=()=>DSALTO.reloj();
// ================= LO QUE SE BAJA =================
const Q='fx/mom/',S='fx/salto/',TI=[1,2,3,4,5,6,8];
const FI={escopeta:Q+'escopeta',rojo:Q+'cartucho-rojo',springfield:Q+'springfield',cartucho:Q+'cartucho',bar:Q+'bar','viuda-a':Q+'viuda-a','viuda-b':Q+'viuda-b',carabina:Q+'carabina',bazuca:Q+'bazuca',cohete:Q+'cohete',obus:Q+'obus',lanza:Q+'lanza',humoB:Q+'bote-humo',fosfB:Q+'bote-fosforo',pistola:Q+'pistola-bengala',palo:Q+'torniquete',pico:Q+'pico',venda:Q+'venda-l',correa:Q+'correa',rollo:Q+'rollo-l',
 garand:S+'soldado-garand',pala:S+'zapador-pala',granada:S+'granada',dinamita:S+'dinamita',casquillo:S+'casquillo',polvo:S+'polvo',monton:S+'monton',escombro:S+'escombro',tabla:S+'tabla',corazon:S+'corazon',garra:'mam-garra',antebrazo:'mam-antebrazo',
 botella:'fx/fx-botella',flash:'fx/fx-flash',humo:'fx/fx-humo',bola:'fx/fx-bola',llama:'fx/fx-llama',l1:'fx/fx-lengua-1',l2:'fx/fx-lengua-2',l3:'fx/fx-lengua-3',golpe:'fx/fx-golpe-expl',fuego:'fx/fx-golpe-fuego',hoyo:'fx/imp/imp-agujero',perdig:'fx/imp/imp-perdigones',gota:'fx/imp/imp-gota',tajo1:'fx/imp/imp-tajo-1',tajo2:'fx/imp/imp-tajo-2',hollin:'fx/imp/imp-hollin-1'};
TI.forEach(i=>FI['t'+i]='fx/fx-tierra-'+i);
const BASE=['flash','humo','golpe','polvo','hoyo','gota','casquillo',...TI.map(i=>'t'+i)],IM={},OK={},PE={};
const baja1=k=>PE[k]||(PE[k]=new Promise(si=>{const i=new Image();i.onload=()=>{const f=()=>{OK[k]=1;si()};i.decode?i.decode().then(f,f):f()};i.onerror=()=>{delete PE[k];si()};i.src=FI[k]+'.webp';IM[k]=i}));
const quieto=()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){return false}};
const usa=m=>{const f=[m.f,m.z].flatMap(n=>FN[n]&&FN[n].im||[]);return [...new Set([...BASE,...(m.ar?AR[m.ar].im||[m.ar]:[]),...(m.ar&&AR[m.ar].c?[AR[m.ar].c]:[]),...f,...(m.k?[m.k]:[]),...(m.im||[])])]};
const trae=ids=>{if(!quieto())for(const i of new Set(ids)){const m=M[i];if(m)usa(m).forEach(baja1)}};
const sabe=a=>{const m=a&&M[a.id];if(!m||quieto())return false;const U=m._u||(m._u=usa(m));if(U.every(k=>OK[k]))return true;U.forEach(baja1);return false};
const CHI={},chica=(k,w)=>{const q=k+w;if(CHI[q])return CHI[q];const i=IM[k];if(!i||!i.naturalWidth)return null;const c=document.createElement('canvas');c.width=w;c.height=Math.max(1,Math.round(w*i.naturalHeight/i.naturalWidth));c.getContext('2d').drawImage(i,0,0,c.width,c.height);return CHI[q]=c},
 // el mismo humo pintado, pero blanco (fósforo, bengala, cohete)
 clara=(k,w,c)=>{const q='c'+k+w+(c||'');if(CHI[q])return CHI[q];const o=chica(k,w);if(!o)return null;const d=document.createElement('canvas');d.width=o.width;d.height=o.height;const x=d.getContext('2d');x.drawImage(o,0,0);x.globalCompositeOperation='source-atop';x.fillStyle=c||'rgba(243,239,226,.66)';x.fillRect(0,0,d.width,d.height);return CHI[q]=d};
// ================= EL LIENZO =================
let cv=null,cx=null,P=null,dp=1,LV=[],and=0,su=0,OR=0,V=1;const log=[];
function lienzo(p,vel){V=RAPIDO(vel||1);if(!cv){cv=document.createElement('canvas');cv.className='momL';cx=cv.getContext('2d')}if(cv.parentNode&&cv.parentNode!==p)p.appendChild(cv);cv.style.zIndex='';P=p;mide()}   // se cuelga hasta que hay algo que pintar (pon)
const nivel=z=>{if(cv)cv.style.zIndex=z||''};   // Mammon ya sin carta queda detrás de la fila de turnos: lo suyo también
function mide(){const w=P.clientWidth,h=P.clientHeight,d=Math.min(2,window.devicePixelRatio||1,Math.sqrt(4.6e6/Math.max(1,w*h)));dp=d;const a=Math.round(w*d),b=Math.round(h*d);if(cv.width!==a||cv.height!==b){cv.width=a;cv.height=b}}
const pon=(f,ms,o)=>{o=o||{};const c={f,ms,z:o.z||0,t0:rel()+(o.dl||0)/V,V,n:OR++};c.fin=new Promise(r=>c.si=r);LV.push(c);if(!cv.isConnected&&P&&P.isConnected)P.appendChild(cv);if(!and){and=1;requestAnimationFrame(paso)}return c},esp=ms=>pon(null,ms).fin,
 // hasta tantos ms después de t0: en una ráfaga cada tiro va a su hora aunque el teléfono pinte pocos cuadros
 hasta=(t0,ms)=>{const q=ms-(rel()-t0)*V;return q>1?esp(q):Promise.resolve()};
function paso(){const n=rel();if(!cv||!cv.isConnected){const q=LV;LV=[];and=0;q.forEach(c=>c.si());for(const k in AF)delete AF[k];return}
 mide();cx.setTransform(1,0,0,1,0,0);if(su)cx.clearRect(0,0,cv.width,cv.height);su=0;const T=LV.sort((a,b)=>a.z-b.z||a.n-b.n),K=[];LV=[];
 for(const c of T){const t=(n-c.t0)*c.V;if(t<0){K.push(c);continue}if(c.ya||t>=c.ms){c.si();continue}K.push(c);if(c.f){cx.setTransform(dp,0,0,dp,0,0);cx.globalAlpha=1;try{c.f(t,c)}catch(e){console.error('momento',e);c.ya=1}}}
 LV=K.concat(LV);if(LV.length)requestAnimationFrame(paso);else{and=0;if(su)cx.clearRect(0,0,cv.width,cv.height);su=0;cv.remove()}}
// una imagen: centro (o su punto px,py), ancho, giro en radianes, opacidad
const dib=(k,x,y,w,g,o,px,py,sx,sy)=>{const i=typeof k==='string'?IM[k]:k;if(!i||!(o>.004)||!(w>.2))return;su=1;const h=w*(i.naturalHeight||i.height)/(i.naturalWidth||i.width);cx.save();cx.globalAlpha=Math.min(1,o);cx.translate(x,y);if(g)cx.rotate(g);if(sx!=null)cx.scale(sx,sy);cx.drawImage(i,-w*(px==null?.5:px),-h*(py==null?.5:py),w,h);cx.restore()};
// pintar a mano, para los que dibujan en este lienzo desde otro archivo (dados-estados.js)
const con=f=>{su=1;cx.save();try{f(cx)}finally{cx.restore()}};
const caja=e=>{if(!e)return null;const r=e.getBoundingClientRect(),p=P.getBoundingClientRect();return {e,x:r.left-p.left+r.width/2,y:r.top-p.top+r.height/2,l:r.left-p.left,t:r.top-p.top,w:r.width,h:r.height}};
// dónde tiene la cabeza en su dibujo (para la mira y para la pala): de sus piezas, si las tiene
function cabeza(o,B){const f=DSALTO.FIG[o.img],W=880,H=660,vx=B.w*.04,vy=B.h*.03,wi=B.w*.92,hi=B.h*.58,k=Math.max(hi/H,wi/W),j=f&&f.cj&&f.cj.cabeza,p=j?[j[0]+j[2]/2,j[1]+j[3]*.46]:f&&f.ca?[f.ca[0],f.ca[1]-58]:[W*.5,H*.32],x=B.l+vx+(wi-W*k)/2+p[0]*k,y=B.t+vy+(hi-H*k)*.22+p[1]*k;return {x:Math.max(B.l+B.w*.2,Math.min(B.l+B.w*.8,x)),y:Math.max(B.t+B.h*.12,Math.min(B.t+B.h*.52,y))}}
// ================= LAS ARMAS =================
// w,h su dibujo (acostada, la boca a la derecha) · mu la boca · ag de dónde se agarra · ex por dónde bota el casquillo · la qué tan larga sale (en em) · s cómo suena · c su casquillo · g0 para dónde ve el dibujo, si no está acostado
const AR={
escopeta:{w:643,h:142,mu:[641,18],ag:[188,64],ex:[245,39],la:11.4,s:'arma-ithaca',c:'rojo',cw:1.25,gr:1},
viuda:{im:['viuda-a','viuda-b'],w:575,h:140,mu:[575,36],ag:[296,62],ex:[414,60],la:10.8,s:'arma-viuda',c:'rojo',cw:1.25,gr:1,dos:1},
springfield:{w:662,h:185,mu:[660,40],ag:[202,94],ex:[301,44],la:12.6,s:'arma-springfield',c:'casquillo',cw:1},
bar:{w:662,h:157,mu:[660,40],ag:[242,85],ex:[317,40],la:12,s:'arma-bar',c:'casquillo',cw:1},
carabina:{w:603,h:136,mu:[599,22],ag:[216,61],ex:[328,18],la:10,s:'arma-carabina',c:'casquillo',cw:.85},
garand:{w:625,h:127,mu:[621,37],ag:[190,70],ex:[300,30],la:11.4,s:'arma-garand',c:'casquillo',cw:1},
bazuca:{w:702,h:180,mu:[659,68],ag:[400,110],at:[6,67],la:12.4},
lanza:{w:641,h:148,mu:[639,30],ag:[88,62],la:11,s:'arma-lanzallamas'},
pistola:{w:424,h:317,mu:[419,40],ag:[68,152],la:5.4,s:'arma-bengala'},
pala:{w:133,h:390,mu:[77,386],ag:[36,40],la:9,g0:83.3,an:390},
pico:{w:360,h:430,mu:[350,146],ag:[165,392],la:9.4,g0:-90,an:430}};
const AF={};
function arma(k,E){const d=AR[k],e=E.em,s0=d.la*e/(d.an||d.w),g0=(d.g0||0)/GR,c0=cos(-g0),n0=sen(-g0),w={k,d,em:e,fl:1,fy:1,vi:0,vivo:1,ab:d.dos?1:0,nueva:1,de:null,a:{x:E.A.x,y:E.A.y,g:-PI/2,e:.35,o:0},t0:0,ms:1,cu:lin,pat:[],es:[]};
 w.est=n=>{if(!w.de)return w.a;const q=w.cu(cl((n-w.t0)*V/w.ms)),D=w.de,A=w.a;return {x:L(D.x,A.x,q),y:L(D.y,A.y,q)-(w.al||0)*sen(cl((n-w.t0)*V/w.ms)*PI),g:L(D.g,A.g,q),e:L(D.e,A.e,q),o:L(D.o,A.o,cl(q))}};
 // va(a dónde, en cuánto, curva, {largo: gira tal cual, sin buscar el camino corto · al: brinca})
 w.va=(to,ms,cu,x)=>{const n=rel(),p=w.est(n),A={...w.a,...to};if(to.g!=null&&!(x&&x.largo))A.g=p.g+Math.atan2(sen(to.g-p.g),cos(to.g-p.g));if(to.fl)w.fl=to.fl;delete A.fl;w.de=p;w.a=A;w.t0=n;w.ms=Math.max(1,ms);w.cu=cu||sal;w.al=x&&x.al||0;return esp(ms)};
 w.patea=(f,g,ms)=>w.pat.push({t:rel(),f:f*e,g:(g||0)/GR,ms:ms||300,d:w.est(rel()).g});
 w.pose=n=>{const p={...w.est(n)};w.pat=w.pat.filter(q=>(n-q.t)*V<q.ms);for(const q of w.pat){const t=(n-q.t)*V,c=t<36?sal(t/36):1-io((t-36)/(q.ms-36));p.x-=cos(q.d)*q.f*c;p.y-=sen(q.d)*q.f*c;p.g-=w.fl*q.g*c}if(w.vi){const t=n*.001;p.g+=sen(t*2.3)*.012;p.y+=sen(t*1.9)*.07*e;p.x+=cos(t*1.3)*.05*e}return p};
 w.pt=(q,p)=>{const x=(q[0]-d.ag[0])*s0*p.e,y=(q[1]-d.ag[1])*s0*p.e,a=x*c0-y*n0,b=(x*n0+y*c0)*w.fy;return {x:p.x+a*cos(p.g)-b*sen(p.g),y:p.y+a*sen(p.g)+b*cos(p.g)}};
 w.boca=()=>w.pt(d.mu,w.pose(rel()));w.lar=hyp(d.mu[0]-d.ag[0],d.mu[1]-d.ag[1])*s0;w.s0=s0;
 w.c=pon(()=>{const n=rel(),p=w.pose(n);w.fy+=(w.fl-w.fy)*.42;if(abs(w.fl-w.fy)<.03)w.fy=w.fl;
  // la estela del golpe: por dónde pasó la punta en los últimos 90 ms
  if(w.raya){w.es.push([n,w.pt(d.mu,p),w.pt(w.raya,p)]);w.es=w.es.filter(q=>(n-q[0])*V<95);if(w.es.length>2){su=1;for(let i=1;i<w.es.length;i++){const a=w.es[i-1],b=w.es[i],z=i/w.es.length;cx.globalAlpha=.62*z*z;cx.fillStyle=z>.7?'#fff6df':'#e9d9b4';cx.beginPath();cx.moveTo(a[1].x,a[1].y);cx.lineTo(b[1].x,b[1].y);cx.lineTo(b[2].x,b[2].y);cx.lineTo(a[2].x,a[2].y);cx.closePath();cx.fill()}}}else w.es=[];
  if(!(p.o>.01))return;su=1;const s=s0*p.e;cx.save();cx.globalAlpha=Math.min(1,p.o);cx.translate(p.x,p.y);cx.rotate(p.g);cx.scale(s,s*w.fy);if(g0)cx.rotate(-g0);cx.translate(-d.ag[0],-d.ag[1]);if(w.luz)cx.filter=`brightness(${w.luz})`;
  if(d.dos){const b=IM['viuda-b'];cx.save();cx.translate(414,66.3);cx.rotate(w.ab*39.6/GR);cx.scale(.6794,.6794);cx.drawImage(b,-113,-71.5);cx.restore();cx.drawImage(IM['viuda-a'],0,0)}else cx.drawImage(IM[(d.im||[k])[0]],0,0);if(w.encima)w.encima(p,s);cx.restore()},1e9,{z:30});
 w.guarda=(ms)=>{if(!w.vivo)return;w.vivo=0;w.vi=0;w.raya=null;const A=E.casa||(E.o.carta&&E.o.carta.isConnected?caja(E.o.carta):E.A);w.va({x:A.x,y:A.y-A.h*.05,e:.4,o:0},ms||230,io).then(()=>{w.c.ya=1})};
 return w}
// cómo se para para apuntarle a un punto · gap a cuánto queda la boca, en em (0 = tocando)
function apunta(w,E,p,gap){const A=E.A,d=w.d,s=w.s0,lx=(d.mu[0]-d.ag[0])*s,ly=(d.mu[1]-d.ag[1])*s,ax=A.x,ay=A.y-A.h*.1,dx=p.x-ax,dy=p.y-ay,D=Math.max(1,hyp(dx,dy)),fl=dx<-1?-1:1,g=at(dy,dx)-Math.asin(Math.max(-1,Math.min(1,ly*fl/D))),m=Math.max(lx*.62,Math.min(D-gap*E.em,lx+(gap?2.4*E.em:1e9)));return {x:ax+cos(g)*(m-lx),y:ay+sin2(g)*(m-lx),g,fl,e:1,o:1}}
const sin2=sen,posa=(w,E)=>{const f=E.B&&E.B.x<E.A.x?-1:1;return {x:E.A.x-f*E.em*1.2,y:E.A.t-E.em*1.1,g:f>0?-.16:PI+.16,fl:f,e:1,o:1}};
// el arma del soldado: la que ya trae afuera o una nueva que sale de su carta
function toma(E,m,p,gap,ms){let w=AF[E.o.id];if(w&&(w.k!==m.ar||!w.vivo)){w.guarda(120);w=null}if(!w){w=AF[E.o.id]=arma(m.ar,E);const q=m.dos?posa(w,E):apunta(w,E,p,gap);w.a={x:E.A.x,y:E.A.y,g:q.g+q.fl*.5,e:.4,o:0};w.fl=w.fy=q.fl}const q=m.dos?posa(w,E):apunta(w,E,p,gap),nu=w.nueva;w.nueva=0;w.va(q,ms||(nu?210:150),nu?reb:sal);return w}
const suelta=(E,w,dl)=>{if(!w)return;if(E.o.sigue){w.vi=1;return}if(AF[E.o.id]===w)delete AF[E.o.id];if(dl)esp(dl).then(()=>w.guarda());else w.guarda()};
const baja=id=>{const w=AF[id];if(w){delete AF[id];w.guarda()}};
// ================= LO QUE SUELTAN =================
// humo que se queda flotando · polvo · terrones · sangre: bolas que nacen en (x,y)
function nube(k,x,y,o){const n=o.n||3,e=o.em;for(let i=0;i<n;i++){const a=o.an==null?az(0,2*PI):o.an+az(-1,1)*(o.ab||.6),v=e*(o.v||2)*az(.5,1.2),w=e*(o.w||2.4)*az(.7,1.25),g=az(-3,3),ms=(o.ms||720)*az(.8,1.2),op=o.o||.6,im=chica(k,160);pon(t=>{const z=t/ms,q=sal(z);dib(im,x+cos(a)*v*q,y+sen(a)*v*q-e*(o.up==null?1.2:o.up)*z,w*(.4+.75*q),g+z*.7,op*Math.min(1,z*8)*(1-entre(z,.3,1)))},ms,{z:o.z||28,dl:(o.dl||0)+i*(o.cada||18)})}}
// lo que vuela y cae: o.v fuerza en em por segundo · o.an hacia dónde · o.ab qué tanto se abre · o.k imágenes o un color (astillas, vidrio)
function brota(x,y,o){const e=o.em,G=(o.G||62)*e,K=[].concat(o.k);for(let i=0;i<o.n;i++){const a=(o.an==null?-PI/2:o.an)+az(-.5,.5)*(o.ab==null?2.4:o.ab),v=e*(o.v||16)*az(.45,1.15),vx=cos(a)*v,vy=sen(a)*v,k=K[Math.floor(Math.random()*K.length)],im=FI[k]?chica(k,72):null,w=e*(o.w||.7)*az(.55,1.3),g=az(0,6),r=az(-14,14)*(o.r==null?1:o.r),ms=(o.ms||560)*az(.75,1.2),x0=x+az(-1,1)*e*(o.dx||0),y0=y+az(-1,1)*e*(o.dy||0),pi=o.pi==null?1e9:o.pi+az(-.5,.5)*e,f=[az(.5,1),az(.5,1),az(.4,.9)];
  pon(t=>{const s=t/1000,X=x0+vx*s;let Y=y0+vy*s+G*s*s/2,q=g+r*s;if(Y>pi)Y=pi;const op=1-entre(t/ms,.65,1);if(im)dib(im,X,Y,w,q,op);else{su=1;cx.save();cx.globalAlpha=op;cx.translate(X,Y);cx.rotate(q);cx.beginPath();cx.moveTo(-w*.5*f[0],w*.3);cx.lineTo(w*.05,-w*.55*f[1]);cx.lineTo(w*.55*f[2],w*.32);cx.closePath();cx.fillStyle=k;cx.fill();cx.lineWidth=e*.07;cx.strokeStyle='#17130f';cx.stroke();cx.restore()}},ms,{z:o.z||36,dl:(o.dl||0)+az(0,o.du||20)})}}
// chispas: rayitas calientes que se apagan
function chisp(x,y,o){const e=o.em;for(let i=0;i<o.n;i++){const a=(o.an||0)+az(-.5,.5)*(o.ab==null?6.28:o.ab),v=e*(o.v||22)*az(.4,1.1),ms=(o.ms||260)*az(.6,1.2),l=az(.6,1.5)*e*(o.l||1),c=o.c||'#ffe7a6';pon(t=>{const z=t/ms,d=v*ms/1000*sal(z),X=x+cos(a)*d,Y=y+sen(a)*d+(o.G||0)*e*z*z;su=1;cx.globalAlpha=1-z*z;cx.strokeStyle=c;cx.lineCap='round';cx.lineWidth=e*.15*(1-z*.6);cx.beginPath();cx.moveTo(X,Y);cx.lineTo(X-cos(a)*l*(1-z),Y-sen(a)*l*(1-z));cx.stroke()},ms,{z:o.z||35,dl:az(0,o.du||10)})}}
// el fogonazo va pegado a la boca aunque el arma patee
function fogonazo(w,k,o){const e=w.em;o=o||{};pon(t=>{const z=t/100,p=w.pose(rel()),b=w.pt(w.d.mu,p),s=e*(3.9+1.7*z)*k;dib('flash',b.x+cos(p.g)*s*.24,b.y+sen(p.g)*s*.24,s*1.25,p.g+z*.35,z<.5?1:2-2*z,.5,.5,1.15,.8)},100,{z:34});const b=w.boca(),g=w.est(rel()).g;nube('humo',b.x,b.y,{em:e,n:o.hu==null?3:o.hu,an:g,ab:.7,v:2.6*k,w:1.9*k,o:.5,ms:680,up:1.6})}
function casq(w,n){const d=w.d,e=w.em;if(!d.c)return;for(let i=0;i<(n||1);i++){const p=w.pose(rel()),q=w.pt(d.ex,p),l=cos(p.g)<0?1:-1,vx=l*az(3,7)*e,vy=-az(15,20)*e,r=az(8,15)*(l||1),im=chica(d.c,96),W=e*(d.cw||1);pon(t=>{const s=t/1000;dib(im,q.x+vx*s,q.y+vy*s+66*e*s*s/2,W,.6+r*s,1-entre(t,560,680))},680,{z:33,dl:i*30})}}
// la bala: una raya caliente que cruza
function traza(a,b,o){o=o||{};const e=o.em,d=hyp(b.x-a.x,b.y-a.y),g=at(b.y-a.y,b.x-a.x),ms=o.ms||Math.min(105,38+d/11),le=(o.le||6)*e,wi=(o.w||.24)*e,c=o.c||['255,190,90','#fffbe6'];return pon(t=>{const h=d*Math.min(1,t/ms),h0=Math.max(0,h-le),q=cx.createLinearGradient(h0,0,Math.max(h0+1,h),0);q.addColorStop(0,`rgba(${c[0]},0)`);q.addColorStop(.55,`rgba(${c[0]},.9)`);q.addColorStop(1,c[1]);su=1;cx.save();cx.translate(a.x,a.y);cx.rotate(g);cx.lineCap='round';cx.strokeStyle=q;for(const [l,k] of [[wi*3.2,.3],[wi,1]]){cx.globalAlpha=k*(o.o||1);cx.lineWidth=l;cx.beginPath();cx.moveTo(h0,0);cx.lineTo(h,0);cx.stroke()}cx.restore()},ms,{z:32,dl:o.dl}).fin}
const estalla=(x,y,w,ms,k,z)=>pon(t=>{const q=t/ms;dib(k||'golpe',x,y,w*(.55+.5*sal(Math.min(1,q*2))),q*.25,q<.5?1:2-2*q)},ms,{z:z||31});
const blanco=(o,ms)=>pon(t=>{su=1;cx.globalAlpha=o*(1-t/ms);cx.fillStyle='#fff7e6';cx.fillRect(0,0,P.clientWidth,P.clientHeight)},ms,{z:60});
// fallar: la bala se va de lado y levanta tierra atrás
const desvia=(E,p)=>{const l=p.x>P.clientWidth*.5?-1:1;return {x:p.x+(Math.random()<.65?l:-l)*E.em*az(4.6,6.2),y:p.y-E.em*az(.6,2)}};
const alPiso=(E,p)=>{nube('polvo',p.x,p.y,{em:E.em,n:3,v:1.6,w:2,o:.7,ms:560});brota(p.x,p.y,{em:E.em,n:4,k:TI.map(i=>'t'+i),v:12,w:.7})};
// ================= CÓMO SE DUELE EL QUE LO RECIBE =================
// Una copia de su carta con sus propias piezas (las de dados-salto.js), igual que cuando muere pero esta regresa. Los élites se mueven menos y los mini jefes casi nada
const RE={},peso=C=>[1,.74,.44][C.o.rg||0],Fx=()=>0;
const flojo=(C,cab,bra)=>{const f=C.f,Z={};f.pz.forEach(([n,p,pa])=>{if((f.nada||[]).includes(n)||n==='cuerpo'||!p)return;const q=.75+C.azar()*.5,l=p[0]<f.ci[0]?1:-1;Z[n]=/cabeza|cuello/.test(n)?cab.length>1?t=>cab(t,q):t=>[cab(t)*q]:/brazo|manga|hombro|alto|bulto/.test(n)&&!pa?t=>[l*bra(t)*q]:t=>[l*bra(t)*.35*q]});return Z};
const lado=(C,m)=>{const h=C.o.h||0;return (abs(h)<.15?(C.azar()<.5?-1:1):h<0?-1:1)*Math.max(m||.5,abs(h))};
const brinco=(C,t,k)=>{const z=1-entre(t,45,150);C.kk.style.filter=z>0?`brightness(${1+(k||1.3)*z}) saturate(${1-.6*z})`:''};
// los hoyos de bala van pegados a la carta mientras se mueve
const hoyos=C=>{(C.o.hoyos||[]).forEach(h=>{const i=document.createElement('i');i.className='momH';i.style.cssText=`left:${h.x*100}%;top:${h.y*100}%;width:${h.w}px;height:${h.w}px;background-image:url(${FI[h.k||'hoyo']}.webp)`;C.kk.appendChild(i);(C.hh=C.hh||[]).push(i)})},apagaH=(C,t,a,b)=>{if(C.hh){const o=1-entre(t,a,b);C.hh.forEach(i=>i.style.opacity=o)}};
const base=(C,CASA,o)=>({VE:1,PEGA:1,CASA,sale:1e9,sones:o.sones||[],K:o.K,T3:o.T3,B:o.B||(()=>[0,0,0,1]),Z:o.Z||{},monta:()=>{if(o.org)C.kk.style.transformOrigin=o.org;hoyos(C)},extra:t=>{brinco(C,t,o.br);apagaH(C,t,CASA-190,CASA-20);if(o.ex)o.ex(t)}});
const CO={
// escopetazo: lo avienta para el fondo y cae parado
moAtras(C){const k=peso(C)*(C.o.fz||1),d=lado(C,.4),SU=120,VU=300,CA=560,CASA=770,X=[[0,0],[SU,d*1.5*k,sal],[VU,d*1.9*k],[CA,0]],Y=[[0,0],[SU,-2.5*k,sal],[VU,-3*k],[CA,0,ent],[CA+80,-.24*k,sal],[CASA-30,0,ent]],R=[[0,0],[SU,d*7*k,sal],[VU,d*9.5*k],[CA,0],[CA+80,-d*1.5*k],[CASA-30,0]],SC=[[0,1],[SU,1-.13*k,sal],[VU,1-.18*k],[CA,1,ent]],RX=[[0,0],[SU,-27*k,sal],[VU,-20*k],[CA,7*k,ent],[CASA-30,0]],ES=[[0,1],[SU,1+.44*k,reb],[VU,1+.36*k],[CA-30,1.02]],GY=[[0,0],[SU,-.8*k,sal],[CA-30,0]],Gr=[[0,0],[SU,d*14*k,sal],[VU,d*10*k],[CA-30,0]],H=[[0,0],[70,-d*26*k,sal],[VU,d*22*k],[CA,0]],A=[[0,0],[SU,78*k,sal],[VU,54*k],[CA-10,0]];
 return base(C,CASA,{sones:[[CA-12,'g-cuerpo',1.12,.7*Math.min(1,k+.2)]],K:t=>[pista(X,t),pista(Y,t),pista(R,t)],T3:t=>` scale(${pista(SC,t).toFixed(3)}) perspective(${(C.ch*5).toFixed(0)}px) rotateX(${pista(RX,t).toFixed(2)}deg)`,B:t=>[0,pista(GY,t),pista(Gr,t),pista(ES,t)],Z:flojo(C,t=>pista(H,t),t=>pista(A,t)),ex:t=>{if(!C.po&&t>=CA){C.po=1;const y=C.oy+C.ch*.5;for(const l of[-1,1])nube('polvo',C.ox+l*C.cw*.3,y,{em:C.U*1.02,n:2,an:l>0?0:PI,ab:.5,v:2,w:2.4,o:.75,ms:520,z:26})}}})},
// tiro a la cabeza: la cabeza se le va para atrás y arrastra lo demás
moCabeza(C){const k=peso(C),d=lado(C,.7),CASA=560,X=[[0,0],[60,d*.45*k,sal],[440,0]],Y=[[0,0],[60,-.4*k,sal],[440,0]],R=[[0,0],[60,d*4*k,sal],[230,d*2.4*k],[CASA-40,0]],RX=[[0,0],[60,-15*k,sal],[260,-7*k],[CASA-40,0]],Gr=[[0,0],[80,d*13*k,sal],[260,d*8*k],[CASA-60,0]],ES=[[0,1],[80,1+.22*k,sal],[260,1.12],[CASA-60,1]],H=[[0,0],[58,d*52*k,sal],[190,d*34*k],[340,-d*9*k],[CASA-70,0]],A=[[0,0],[100,44*k,sal],[260,20*k],[CASA-60,0]];
 return base(C,CASA,{br:1.7,K:t=>[pista(X,t),pista(Y,t),pista(R,t)],T3:t=>` perspective(${(C.ch*5).toFixed(0)}px) rotateX(${pista(RX,t).toFixed(2)}deg)`,B:t=>[0,0,pista(Gr,t),pista(ES,t)],Z:flojo(C,t=>pista(H,t),t=>pista(A,t))})},
// a la pierna: se le va una rodilla
moRodilla(C){const k=peso(C),d=lado(C,.8),CASA=690,Y=[[0,0],[150,1.05*k,ent],[205,.8*k],[360,.95*k],[CASA-40,0]],R=[[0,0],[150,-d*10*k,ent],[205,-d*8*k],[360,-d*9*k],[CASA-40,0]],X=[[0,0],[150,-d*.5*k],[360,-d*.5*k],[CASA-40,0]],GY=[[0,0],[150,.9*k,ent],[360,.8*k],[CASA-70,0]],Gr=[[0,0],[150,-d*9*k,ent],[360,-d*8*k],[CASA-70,0]],H=[[0,0],[90,-d*10*k],[190,d*20*k,sal],[360,d*12*k],[CASA-70,0]],A=[[0,0],[160,30*k,sal],[360,22*k],[CASA-70,0]];
 return base(C,CASA,{sones:[[140,'g-cuerpo',1.25,.5]],K:t=>[pista(X,t),pista(Y,t),pista(R,t)],B:t=>[0,pista(GY,t),pista(Gr,t),1+.08*entre(t,0,120)*(1-entre(t,CASA-200,CASA-70))],Z:flojo(C,t=>pista(H,t),t=>pista(A,t)),org:'50% 96%'})},
// palazo en la cabeza: lo aplasta
moPlana(C){const k=peso(C),CASA=600,SX=[[0,1],[42,1+.11*k,sal],[120,1+.09*k],[260,1-.05*k],[400,1.012],[CASA-40,1]],SY=[[0,1],[42,1-.24*k,sal],[120,1-.20*k],[260,1+.07*k],[400,.985],[CASA-40,1]],H=[[0,0],[42,54*k,sal],[140,48*k],[330,-6*k],[CASA-60,0]],R=[[0,0],[70,9*k],[220,-7*k],[CASA-60,0]],A=[[0,0],[60,58*k,sal],[260,14*k],[CASA-60,0]];
 return base(C,CASA,{br:1.8,K:()=>[0,0,0],T3:t=>` scale(${pista(SX,t).toFixed(3)},${pista(SY,t).toFixed(3)})`,Z:flojo(C,(t,q)=>[pista(R,t)*q,0,pista(H,t)],t=>pista(A,t)),B:t=>[0,0,0,1+.05*entre(t,0,40)*(1-entre(t,CASA-220,CASA-60))],org:'50% 97%'})},
// golpe de lado: la carta gira y se arrastra
moLado(C){const k=peso(C)*(C.o.fz||1),d=lado(C,.9),CASA=640,X=[[0,0],[110,d*2.7*k,sal],[210,d*3*k],[CASA-60,0]],Y=[[0,0],[70,-.5*k,sal],[210,.15*k],[CASA-60,0]],R=[[0,0],[110,d*16*k,sal],[210,d*13*k],[CASA-60,0]],Gr=[[0,0],[120,d*15*k,sal],[230,d*8*k],[CASA-90,0]],ES=[[0,1],[110,1+.3*k,sal],[230,1.16],[CASA-90,1]],H=[[0,0],[60,-d*36*k,sal],[190,d*26*k],[330,0]],A=[[0,0],[110,64*k,sal],[260,22*k],[CASA-90,0]];
 return base(C,CASA,{K:t=>[pista(X,t),pista(Y,t),pista(R,t)],B:t=>[0,0,pista(Gr,t),pista(ES,t)],Z:flojo(C,t=>pista(H,t),t=>pista(A,t))})},
// ensartado: se dobla sobre la hoja y se queda ahí hasta que se la sacan
moClava(C){const k=peso(C),d=lado(C,.6),HO=C.o.ho||190,CASA=HO+430,X=[[0,0],[55,d*.6*k,sal],[HO,d*.45*k],[CASA-40,0]],Y=[[0,0],[55,-.75*k,sal],[HO,-.6*k],[HO+70,.3*k,sal],[CASA-40,0]],R=[[0,0],[55,d*4*k,sal],[HO,d*3*k],[CASA-40,0]],Gr=[[0,0],[80,-d*12*k,sal],[HO,-d*13*k],[CASA-60,0]],ES=[[0,1],[80,1+.2*k,sal],[HO,1+.2*k],[CASA-60,1]],H=[[0,0],[70,-d*26*k,sal],[HO,-d*20*k],[HO+90,d*14*k,sal],[CASA-60,0]],A=[[0,0],[80,40*k,sal],[HO,34*k],[CASA-60,0]];
 return base(C,CASA,{K:t=>[pista(X,t),pista(Y,t),pista(R,t)],B:t=>[0,0,pista(Gr,t),pista(ES,t)],Z:flojo(C,t=>pista(H,t),t=>pista(A,t))})},
// ráfaga: brinca con cada bala que le entra
moTiem(C){const k=peso(C),MS=C.o.ms||300,CAD=C.o.cad||70,CASA=MS+330,n=Math.ceil(MS/CAD)+1,J=Array.from({length:n},(_,i)=>[(i%2?1:-1)*(.24+.3*C.azar())*k,-(.1+.5*C.azar())*k,(i%2?1:-1)*(1.6+3*C.azar())*k,(C.azar()-.5)*60*k,20+40*C.azar()]),q=t=>{const i=Math.min(n-1,Math.floor(t/CAD)),z=1-(t%CAD)/CAD,a=t<MS?1:1-entre(t,MS,MS+240);return [J[i],(.35+.65*z)*a,a]};
 return base(C,CASA,{br:.9,K:t=>{const [j,z]=q(t);return [j[0]*z,j[1]*z,j[2]*z]},B:t=>{const a=q(t)[2];return [0,0,q(t)[0][2]*1.6*q(t)[1],1+.17*k*a*entre(t,0,60)]},Z:flojo(C,t=>{const [j,z]=q(t);return j[3]*z},t=>{const [j,z]=q(t);return j[4]*k*z})})}};
DSALTO.apunta({},CO);
const NOM={atras:'moAtras',cabeza:'moCabeza',rodilla:'moRodilla',plana:'moPlana',lado:'moLado',clava:'moClava',tiem:'moTiem'};
// o: {id,carta,capa,img,t,h,rg,vel,em,so,hoyos,ms,cad,ho}
function reac(o){const n=NOM[o.t];if(!n||quieto()||!o.carta||!o.capa||RE[o.id]&&RE[o.id].vivo&&o.t==='tiem'||DSALTO.ACT[o.id])return false;corta(o.id);lienzo(o.capa,o.vel);const g=DSALTO.golpe({id:o.id,clave:o.id+':re',carta:o.carta,blanco:o.carta,capa:o.capa,img:o.img,muere:1,co:n,vel:o.vel,modo:'si',h:o.h,rg:o.rg,hoyos:o.hoyos,ms:o.ms,cad:o.cad,ho:o.ho,fz:o.fz,suena:o.so});if(!g)return false;RE[o.id]=g;g.fin.then(()=>{if(RE[o.id]===g)delete RE[o.id]});return true}
const corta=id=>{const g=RE[id];if(g){delete RE[id];g.corta()}};
// a media sacudida su copia enseña la vida que le queda, no la que tenía
const alDia=id=>{const g=RE[id],c=g&&g.C.o.carta,k=g&&g.C.kk;if(c&&k)for(const q of ['.vi','.pg']){const a=c.querySelector(q),b=k.querySelector(q);if(a&&b){b.innerHTML=a.innerHTML;b.className=a.className}}};
// ================= LO QUE SIRVE PARA VARIOS MOMENTOS =================
const elip=(x,y,a,b,c,o)=>{if(!(o>0))return;su=1;cx.globalAlpha=o;cx.fillStyle=c;cx.beginPath();cx.ellipse(x,y,Math.max(.1,a),Math.max(.1,b),0,0,2*PI);cx.fill()};
const copia=e=>{const k=e.cloneNode(true);k.classList.remove('gol','tu','ap','am','v1','no');k.style.transition='none';for(const q of [k,...k.querySelectorAll('[data-id],[data-dd],[data-tip]')])['data-id','data-dd','data-tip'].forEach(a=>q.removeAttribute(a));return k};
// lo demás se oscurece y queda la luz en el blanco
function sombra(p,r,o,ms){let ya=0;const c=pon(t=>{const a=o*Math.min(1,t/90)*(ya?1-entre(rel(),ya,ya+130/V):1),q=cx.createRadialGradient(p.x,p.y,r*.45,p.x,p.y,r*1.5);q.addColorStop(0,'rgba(8,8,5,0)');q.addColorStop(1,'rgba(8,8,5,1)');su=1;cx.globalAlpha=a;cx.fillStyle=q;cx.fillRect(0,0,P.clientWidth,P.clientHeight);if(ya&&a<=0)c.ya=1},ms||4000,{z:12});return ()=>{ya=rel()}}
// la mira: adentro del círculo se ve al blanco de cerca (copia de su carta y del campo, agrandadas) y afuera todo se oscurece
function visor(E,p,o){const e=E.em,box=document.createElement('div'),dn=document.createElement('div'),ms=o.ms||430,r0=(o.r0||17)*e,r1=(o.r1||4.5)*e,de=o.de||[{x:p.x+az(-1,1)*e*7,y:p.y+e*az(1,4)}],T=[...de,p];box.className='momV';dn.className='momVi';box.appendChild(dn);const cam=P.querySelector('.cam');if(cam)dn.appendChild(cam.cloneNode(true));if(E.o.blanco&&E.o.blanco.cloneNode){dn.appendChild(copia(E.o.blanco));(E.o.otros||[]).forEach(q=>dn.appendChild(copia(q)))}dn.style.transformOrigin=`${p.x}px ${p.y}px`;P.appendChild(box);
 let ya=0,gx=0,gy=0;const c=pon(t=>{const z=cl(t/ms),q=io(z)*(T.length-1),i=Math.min(T.length-2,Math.floor(q)),f=q-i,te=1-z,x=L(T[i].x,T[i+1].x,f)+sen(t*.013)*e*.55*te+sen(t*.0021+1)*e*.07+gx,y=L(T[i].y,T[i+1].y,f)+cos(t*.0105)*e*.45*te+sen(t*.0029)*e*.06+gy,w=ya?entre(rel(),ya,ya+120/V):0,r=L(r0,r1,sal(z))*(1+.9*w),a=Math.min(1,z*2.6)*(1-w);
  if(w>=1){c.ya=1;box.remove();return}
  box.style.clipPath=`circle(${r.toFixed(1)}px at ${x.toFixed(1)}px ${y.toFixed(1)}px)`;box.style.opacity=entre(z,.16,.3)*(1-w);dn.style.transform=`scale(${(1+.36*io(entre(z,.26,1))).toFixed(3)})`;su=1;
  const W=P.clientWidth,H=P.clientHeight,ar=(R,l,s,o2)=>{cx.globalAlpha=a*(o2||1);cx.lineWidth=l;cx.strokeStyle=s;cx.beginPath();cx.arc(x,y,R,0,2*PI);cx.stroke()};
  cx.globalAlpha=.76*a;cx.fillStyle='#080905';cx.beginPath();cx.rect(0,0,W,H);cx.arc(x,y,r,0,2*PI,true);cx.fill('evenodd');
  const g=cx.createRadialGradient(x,y,r*.66,x,y,r);g.addColorStop(0,'rgba(6,7,4,0)');g.addColorStop(1,'rgba(6,7,4,.82)');cx.globalAlpha=a;cx.fillStyle=g;cx.beginPath();cx.arc(x,y,r,0,2*PI);cx.fill();
  ar(r+e*.16,e*.52,'#12110d');ar(r+e*.4,e*.1,'#77735c',.9);ar(r-e*.08,e*.06,'#8f8a6e',.5);
  // la cruz: fina en medio y gruesa en la orilla
  const cr=z>=1?1:.55+.45*z;for(const [l,k,s,d0,d1] of [[.30,.30,'#efe6cb',.34,1],[.11,1,'#0a0b07',.30,1],[.46,.26,'#efe6cb',.52,1],[.27,1,'#0a0b07',.55,1]]){cx.globalAlpha=a*k*cr;cx.strokeStyle=s;cx.lineWidth=l*e;cx.lineCap='butt';cx.beginPath();for(const [u,v] of [[1,0],[-1,0],[0,1],[0,-1]]){cx.moveTo(x+u*r*d0*(d0<.5?.16:1),y+v*r*d0*(d0<.5?.16:1));cx.lineTo(x+u*r*d1,y+v*r*d1)}cx.stroke()}
  cx.globalAlpha=a;cx.fillStyle='#b8291c';cx.beginPath();cx.arc(x,y,e*.13,0,2*PI);cx.fill()},1e9,{z:40});
 return {fijo:esp(ms),mueve(x,y){gx=x;gy=y},quita(){ya=rel()}}}
// ================= LOS MOMENTOS DE UNO =================
// cada uno es un guion: recibe E (dónde está cada quien), m (lo que pide la carta) y pega(), que se llama cuando el golpe llega
const conArma=(E,m)=>!(E.o.nue&&m.fu);
// un tiro o una ráfaga, con el arma de la carta o con él mismo si ya tiene su dibujo de espaldas
async function dispara(E,w,p,m,pega){const {o,em:e,fa}=E,n=m.n||1,cad=m.cad||84;E.hy=[(p.x-E.B.l)/E.B.w,(p.y-E.B.t)/E.B.h];let q=fa?desvia(E,p):p;
 let pz=null;const pesca=a=>{if(!fa||m.gr||!o.pesca)return;const r=P.getBoundingClientRect(),h=o.pesca({x:a.x+r.left,y:a.y+r.top});if(h)pz={x:h.x-r.left,y:h.y-r.top}};
 const llega=(b,i)=>{if(b===pz)return;if(fa){alPiso(E,b);return}estalla(b.x,b.y,e*(m.gr?4.4:2.7),110);if(m.rojo)estalla(b.x,b.y,e*3.4,190,'fuego');chisp(b.x,b.y,{em:e,n:4,v:20,ms:190});if(i<3||i%3===0)brota(b.x,b.y,{em:e,n:m.gr?5:2,k:'gota',v:13,w:.55,ms:430})};
 const rafa=n>1&&!fa&&o.id!=null&&o.reac;const tiem=()=>{if(rafa)o.reac({t:'tiem',ms:(n-1)*cad+60,cad})};
 const punto=i=>!i&&pz?pz:({x:q.x+(i?az(-1,1)*e*(m.abre||.9):0),y:q.y+(i?az(-1,1)*e*(m.abre||.9)*.8:0)}),raya=(a,b,i)=>traza(a,b,{em:e,ms:m.seco?46:0,w:m.seco?.42:m.w,le:m.seco?14:0,c:m.rojo?['255,96,40','#ffe2b0']:m.traz}).then(()=>{llega(b,i);if(m.cruza&&!fa){const g=at(b.y-a.y,b.x-a.x),c={x:b.x+cos(g)*e*17,y:b.y+sen(g)*e*17};traza(b,c,{em:e,ms:120,o:.85});chisp(b.x+cos(g)*e*1.5,b.y+sen(g)*e*1.5,{em:e,n:7,an:g,ab:.7,v:30,ms:240});brota(b.x,b.y,{em:e,n:6,k:'gota',an:g,ab:.6,v:22,w:.6})}});
 if(!w){if(n===1||fa||!o.nuestro){await o.tira();if(m.cruza&&!fa){const a={x:E.A.x,y:E.A.y-E.A.h*.4},g=at(p.y-a.y,p.x-a.x);traza(p,{x:p.x+cos(g)*e*17,y:p.y+sen(g)*e*17},{em:e,ms:120,o:.85});brota(p.x,p.y,{em:e,n:6,k:'gota',an:g,ab:.6,v:22,w:.6})}pega();return}
  const g=o.nuestro({n,cad});if(!g){await o.tira();pega();return}await g.pega;tiem();o.so(m.s||(n>8?'arma-browning':'arma-bar'),1);const t0=rel();let u;for(let i=0;i<n;i++){const b=punto(i);u=raya(g.bocaEn(i),b,i);if(i<n-1)await hasta(t0,(i+1)*cad)}await u;pega();return}
 w.vi=0;o.so(n>8?'arma-browning':w.d.s,az(.97,1.03));if(m.lento)await esp(m.lento);let u;
 pesca(w.boca());const tb=rel();for(let i=0;i<n;i++){const b=punto(i);fogonazo(w,m.gr?1.35:m.fg||1,{hu:n>1?1:3});w.patea(m.pt||(n>1?.45:1.15),m.sb==null?(n>1?2.2:7):m.sb,n>1?cad*1.4:320);if(!m.sinC)casq(w);if(m.gr)u=perdig(E,w.boca(),b,m).then(()=>llega(b,0));else u=raya(w.boca(),b,i);if(!i&&n>1)u.then(tiem);if(m.seco)blanco(.34,80);if(i<n-1)await hasta(tb,(i+1)*cad)}
 await u;pega();if(m.despues)await m.despues(E,w,p,m);
 // el cerrojo o la corredera: se echa para atrás y para adelante
 if(m.cerrojo){await esp(150);o.so('recarga',1.25,.5);w.va({x:w.a.x-cos(w.a.g)*e*.55,y:w.a.y-sen(w.a.g)*e*.55,g:w.a.g-w.fl*.07},90,sal);await esp(110);casq(w);await w.va({x:w.a.x+cos(w.a.g)*e*.55,y:w.a.y+sen(w.a.g)*e*.55,g:w.a.g+w.fl*.07},90,sal)}else await esp(170);
 suelta(E,w)}
// las postas: seis rayas que se abren
function perdig(E,a,b,m){const e=E.em,g=at(b.y-a.y,b.x-a.x),d=hyp(b.x-a.x,b.y-a.y),n=m.pd||7,ab=m.ab==null?2.1:m.ab,c=m.sal?['225,238,255','#ffffff']:m.lumbre?['255,110,30','#ffe6a0']:null;let u;for(let i=0;i<n;i++){const l=(i-(n-1)/2)/((n-1)/2)*ab*e*az(.8,1.1),k=d*(m.cruza?1.5:1.08),x={x:a.x+cos(g)*k-sen(g)*l,y:a.y+sen(g)*k+cos(g)*l};u=traza(a,x,{em:e,le:4.6,w:.17,c,dl:az(0,14)})}
 if(m.lumbre)for(let i=0;i<9;i++){const l=az(-1.6,1.6)*e,im=chica(['l1','l2','l3'][i%3],96),x=b.x-sen(g)*l,y=b.y+cos(g)*l,ms=az(150,260);pon(t=>{const z=t/ms;dib(im,L(a.x,x,z),L(a.y,y,z),e*(1+1.6*z),g+PI/2,1-entre(z,.7,1),.5,.6)},ms,{z:33,dl:i*9})}return u}
const DESTELLO=new Path2D('M0 -48C1 -9 9 -1 48 0C9 1 1 9 0 48C-1 9 -9 1 -48 0C-9 -1 -1 -9 0 -48Z');
const FN={
// ---- la mira se cierra sobre él y entonces dispara ----
mira:{im:[],f:async(E,m,pega)=>{const {o,em:e,B}=E,c=cabeza(o,B);if(m.torre&&conArma(E,m)){const l=B.x>P.clientWidth*.42?-1:1;E.casa=E.A={x:l<0?-e*2:P.clientWidth+e*2,y:e*5,w:e*6,h:0}}const p=m.abajo?{x:c.x+e*.3,y:B.y+B.h*.24}:c;let w=null;if(conArma(E,m))w=toma(E,m,p,5.6);
 if(m.carga)await FN.carga.f(E,m,w);if(m.latido)o.so('mam-latido',1,.8);else o.so('fino',1.1,.35);
 let de=null;if(m.busca&&o.otros&&o.otros.length)de=o.otros.slice(0,2).map(q=>{const b=caja(q);return {x:b.x,y:b.y-b.h*.16}});if(m.sigue){const l=Math.random()<.5?-1:1;de=[{x:p.x-l*e*6,y:p.y+e},{x:p.x+l*e*2.6,y:p.y-e*.4}]}if(m.alto)de=[{x:p.x+e*2,y:p.y+e*9}];
 const v=visor(E,p,{ms:(m.cierra||440)*(de&&m.busca?1.25:1),r0:m.r0,r1:m.r1,de});await v.fijo;o.so('vigila',1.25,.55);if(m.latido){await esp(150);o.so('mam-latido',1.05,.9)}
 if(E.fa){v.mueve(az(-1,1)*e*1.2,-e*.5)}await esp(m.pausa==null?120:m.pausa);v.quita();await dispara(E,w,p,m,pega)}},
// el último cartucho: lo ves dar vueltas y entrar
carga:{im:['cartucho'],f:async(E,m,w)=>{const {o,em:e}=E,a={x:E.A.x,y:E.A.y-E.A.h*.62},q=w?w.pt([300,44],w.pose(rel())):{x:E.A.x,y:E.A.y-E.A.h*.3};o.so('muni',1.1,.6);await pon(t=>{const z=t/430;if(z<.68){const k=z/.68;dib('cartucho',a.x,a.y-e*1.4*sen(k*PI*.5),e*3.3*(.5+.5*reb(Math.min(1,k*1.7))),-.5+k*2*PI*1.0,1)}else{const k=ent((z-.68)/.32);dib('cartucho',L(a.x,q.x,k),L(a.y-e*1.4,q.y,k),e*L(3.3,1.6,k),-.5+2*PI+(w?w.a.g+.5:0)*k,1-.6*k)}},430,{z:37}).fin;o.so('recarga',1.3,.6);if(w)w.patea(-.35,-2,160)}},
// ---- tiro normal con su arma (seco, ráfaga, dos en fila…) ----
tira:{f:async(E,m,pega)=>{const c=cabeza(E.o,E.B),p=m.pecho||m.gr?{x:E.B.x,y:E.B.y-E.B.h*.02}:c;let w=null;if(conArma(E,m)){const ya=AF[E.o.id];w=toma(E,m,p,m.gr?4.9:5.4);await esp(ya?130:230)}
 if(m.corredera&&w){E.o.so('recarga',1.15,.5);await w.va({x:w.a.x-cos(w.a.g)*E.em*.6,y:w.a.y-sen(w.a.g)*E.em*.6},85,sal);await w.va({x:w.a.x+cos(w.a.g)*E.em*.6,y:w.a.y+sen(w.a.g)*E.em*.6},85,sal)}
 if(m.brillo&&w){const q=w.pt([393,14],w.pose(rel()));pon(t=>{const z=t/190,s=E.em*2.5*sen(z*PI)/48;su=1;cx.save();cx.translate(q.x,q.y);cx.rotate(z*.9);cx.scale(s,s);cx.fillStyle='#fffdf0';cx.strokeStyle='#ffe9a8';cx.lineWidth=2;cx.fill(DESTELLO);cx.stroke(DESTELLO);cx.restore()},190,{z:41});await esp(110)}
 await dispara(E,w,p,m,pega)}},
// ---- ejecutar: le ponen el cañón en la frente ----
ejecuta:{f:async(E,m,pega)=>{const {o,em:e}=E,p=cabeza(o,E.B),fin=sombra(E.B,e*8,.7);if(!conArma(E,m)){await esp(300);o.so('mam-latido',.95,.8);await esp(230);fin();return dispara(E,null,p,m,pega)}
 const w=toma(E,m,p,3.4,200);await esp(210);const q=apunta(w,E,p,0);await w.va(q,150,io);w.vi=1;o.so('vigila',.8,.7);E.hy=[(p.x-E.B.l)/E.B.w,(p.y-E.B.t)/E.B.h];await esp(130);o.so('mam-latido',.95,.8);await esp(250);if(E.fa)await w.va({g:q.g+q.fl*.42,x:q.x+e*q.fl*.8},70,sal);fin();w.vi=0;o.so(w.d.s,.95);fogonazo(w,1.5,{hu:5});w.patea(1.9,11,380);casq(w);o.tiembla(.45,240);
 if(E.fa){const b=w.boca(),g=w.a.g;traza(b,{x:b.x+cos(g)*e*22,y:b.y+sen(g)*e*22},{em:e})}else{estalla(p.x,p.y,e*5.4,130);const g=q.g;brota(p.x,p.y,{em:e,n:11,k:'gota',an:g,ab:.9,v:24,w:.75})}pega();await esp(260);suelta(E,w)}},
// ---- a quemarropa: el cañón pegado a su carta ----
pegado:{f:async(E,m,pega)=>{const {o,em:e,B}=E,p={x:B.x+(E.A.x-B.x)*.06,y:B.y+B.h*.17};let w=toma(E,m,p,3.2,190);if(!m.dos)w.ab=0;
 // la Viuda llega abierta: le caen los dos cartuchos y se cierra de golpe
 if(m.dos){await esp(170);for(let i=0;i<2;i++){const im=chica('rojo',96);pon(t=>{const z=ent(t/150),q=w.pt([420,52],w.pose(rel()));dib(im,q.x+(1-z)*e*(i?1.6:-1.4)-w.fl*0,q.y-(1-z)*e*4.4,e*1.3,w.a.g+PI,1-entre(z,.8,1))},150,{z:35,dl:i*95})}o.so('muni',1.2,.7);await esp(270);const t0=rel();o.so('recarga',.8,.9);pon(t=>{w.ab=1-ent(Math.min(1,t/85))},100);await esp(95);w.ab=0;w.patea(-.4,5,170);await esp(110)}
 if(m.corredera){o.so('recarga',1.1,.6);await w.va({x:w.a.x-cos(w.a.g)*e*.7,y:w.a.y-sen(w.a.g)*e*.7},80,sal);await w.va({x:w.a.x+cos(w.a.g)*e*.7,y:w.a.y+sen(w.a.g)*e*.7},80,sal)}
 const q=apunta(w,E,p,0),u=[cos(q.g),sen(q.g)];await w.va({...q,x:q.x-u[0]*e*2.2,y:q.y-u[1]*e*2.2},100,sal);await w.va(q,95,ent);
 // se lo clava: la carta se hunde tantito
 o.so('g-golpe',.8,.6);o.empuja&&o.empuja(u[0]*e*.42,u[1]*e*.42,(m.espera||150)+60);w.vi=1;await esp(m.espera||150);w.vi=0;
 if(E.fa){await w.va({g:q.g+(q.fl>0?-1:1)*.62,x:q.x-u[0]*e*1.1,y:q.y-u[1]*e*1.1},75,sal);o.so('g-para',1,.6)}
 const T=m.tiros||1;for(let i=0;i<T;i++){const fz=(m.fz||1)*(T>1&&!i?.75:1),b=w.boca(),g=w.a.g;o.so(w.d.s,az(.96,1.04));fogonazo(w,1.75*fz,{hu:6});w.patea(2.4*fz,14*fz,430);casq(w,m.dos?2:1);o.tiembla(.8*fz,380);blanco(.3*fz,90);
  if(E.fa){for(let k=0;k<7;k++){const a=g+az(-.16,.16);traza(b,{x:b.x+cos(a)*e*24,y:b.y+sen(a)*e*24},{em:e,le:4.6,w:.17})}}
  else{estalla(b.x+u[0]*e*.6,b.y+u[1]*e*.6,e*8.4*fz,150);for(let k=0;k<6;k++){const a=g+az(-.32,.32);traza({x:b.x+cos(a)*e*4,y:b.y+sen(a)*e*4},{x:b.x+cos(a)*e*az(15,21),y:b.y+sen(a)*e*az(15,21)},{em:e,le:4,w:.15,dl:14,o:.9})}brota(b.x+u[0]*e*2,b.y+u[1]*e*2,{em:e,n:13*fz,k:'gota',an:g,ab:1.1,v:25,w:.8,ms:640});nube('humo',b.x,b.y,{em:e,n:4,an:g+PI,ab:1.6,v:4,w:3.2,o:.55,ms:820});if(m.dos)aro(b.x+u[0]*e*2,b.y+u[1]*e*2,e*11,460,{k:'humo',o:.7})}
  if(!i&&T>1){await esp(200);await w.va(q,70,ent)}}
 pega();await esp(m.dos?420:250);if(m.dos&&!E.fa){pon(t=>{w.ab=reb(Math.min(1,t/150))},170);o.so('recarga',.95,.6);await esp(200)}suelta(E,w)}},
// ---- lo que se levanta y se deja caer: pala, pico ----
encima:{f:async(E,m,pega)=>{const {o,em:e,B}=E,h=cabeza(o,B),s=E.A.x<B.x-e*2?-1:E.A.x>B.x+e*2?1:B.x<P.clientWidth*.5?1:-1,H={x:h.x+(E.fa?s*e*4.9:0),y:m.k2?h.y+e*1.1:Math.max(B.t+B.h*.05,h.y-e*1.5)+(E.fa?B.h*.62:0)};
 {const g=!m.k2&&o.suya&&o.suya();if(g){await g.pega;if(!E.fa){o.so('g-hueso',.9,1);o.so(m.s||'g-pesada',.95,1);o.tiembla(m.tb||.8,340);estalla(H.x,H.y,e*7,130);chisp(H.x,H.y,{em:e,n:9,v:26,ms:230});brota(H.x,H.y,{em:e,n:10,k:'gota',v:18,w:.7,ab:2.8});nube('polvo',B.x,B.t+B.h,{em:e,n:5,v:3.6,w:2.5,o:.7,an:-PI/2,ab:2.6})}pega();await g.fin;return}}
 let w=AF[o.id];if(!w||!w.vivo){w=AF[o.id]=arma(m.ar,E);w.a={x:E.A.x,y:E.A.y,g:-PI/2,e:.4,o:0}}w.nueva=0;w.fl=w.fy=m.ar==='pico'?-s:1;
 // con la punta en el blanco: a qué ángulo queda el mango y desde dónde
 const gF=s>0?PI+.10:-.10,g1=s>0?gF+2.55:gF-2.55,d=w.d,g0=(d.g0||0)/GR,X=(d.mu[0]-d.ag[0])*w.s0,Y=(d.mu[1]-d.ag[1])*w.s0,a=X*cos(-g0)-Y*sen(-g0),b=(X*sen(-g0)+Y*cos(-g0))*w.fl,pv=(g,p)=>({x:p.x-(a*cos(g)-b*sen(g)),y:p.y-(a*sen(g)+b*cos(g))}),F=pv(gF,H),ar={x:F.x+s*e*.9,y:F.y+e*(m.ar==='pico'?.2:1.2)};
 w.va({...ar,g:g1,e:1,o:1},m.sube||230,sal,{al:e*2});await esp(m.sube||230);w.va({x:ar.x+s*e*.35,y:ar.y+e*.3,g:g1+(s>0?.26:-.26)},m.aguanta||120,sal);await esp(m.aguanta||120);o.so('g-aire',.85,.9);w.raya=m.ar==='pico'?[250,80]:[60,200];let gT=gF;{const n0=w.a.g;if(s>0){while(gT>n0)gT-=2*PI;while(gT<n0-2*PI)gT+=2*PI}else{while(gT<n0)gT+=2*PI;while(gT>n0+2*PI)gT-=2*PI}}w.va({x:F.x,y:F.y,g:gT},78,ent,{largo:1});await esp(80);
 if(E.fa){o.so('g-cuerpo',.9,.7);o.tiembla(.25,180);nube('polvo',H.x,H.y,{em:e,n:5,v:3,w:2.6,o:.8});brota(H.x,H.y,{em:e,n:9,k:TI.map(i=>'t'+i),v:17,w:.8});pega();await esp(210)}
 else{o.so('g-hueso',.9,1);o.so(m.s||'g-pesada',.95,1);o.tiembla(m.tb||.7,320);estalla(H.x,H.y,e*(m.k2?4.6:6.6),130);chisp(H.x,H.y,{em:e,n:9,v:26,ms:230});brota(H.x,H.y,{em:e,n:9,k:'gota',v:18,w:.7,ab:2.8});if(!m.k2)nube('polvo',B.x,B.t+B.h,{em:e,n:4,v:3.4,w:2.4,o:.7,an:-PI/2,ab:2.6});pega();
  // el pico se queda clavado y se lo sacan de dos jalones
  if(m.k2){await esp(150);for(let i=0;i<2;i++){w.va({g:gF+(s>0?.13:-.13)},55,sal);await esp(60);o.so('g-para',1.5,.25);w.va({g:gF},45,sal);await esp(50)}chisp(H.x,H.y,{em:e,n:6,v:18});brota(B.l+B.w*.93,B.t+B.h*.07,{em:e,n:8,k:'#8fb4d6',v:13,w:.6,ms:620});o.so('g-metralla',1.3,.35)}else await esp(65)}
 w.raya=null;w.va({g:gF+(s>0?.42:-.42),x:F.x+s*e*.9,y:F.y+e*.2},130,sal);await esp(m.k2?120:170);suelta(E,w)}},
// ---- palazo parejo: le cruza la cara de lado ----
cruza:{f:async(E,m,pega)=>{const {o,em:e,B}=E,s=E.A.x<=B.x?1:-1,c={x:B.x+(E.fa?-s*e*1.4:0),y:B.y-B.h*(m.bajo?-.34:.1)+(E.fa?e*4.6:0)};
 {const g=o.suya&&o.suya();if(g){await g.pega;if(!E.fa){o.so(m.s||'g-pesada',1,1);o.so('g-hueso',1.05,.7);o.tiembla(.6,280);estalla(c.x,c.y,e*6.2,130);brota(c.x,c.y,{em:e,n:9,k:'gota',an:s>0?-.3:PI+.3,ab:1.2,v:22,w:.7});nube('polvo',B.x,B.t+B.h,{em:e,n:3,v:3,w:2.2,o:.6,an:s>0?0:PI,ab:.7})}pega();await g.fin;return}}
 let w=AF[o.id];if(!w||!w.vivo){w=AF[o.id]=arma(m.ar,E);w.a={x:E.A.x,y:E.A.y,g:-PI/2,e:.4,o:0}}w.nueva=0;w.fl=w.fy=s;
 const pv={x:c.x-s*e*(m.bajo?.8:.4),y:c.y+w.lar*.86},g0=-PI/2-s*1.75,gc=-PI/2,g1=-PI/2+s*1.5;w.va({...pv,x:pv.x-s*e,g:g0,e:1,o:1},m.sube||220,sal);await esp(m.sube||220);w.va({x:pv.x-s*e*1.5,g:g0-s*.25},110,sal);await esp(115);o.so('g-aire',.9,.9);w.raya=m.ar==='pala'?[60,190]:[330,40];{const n0=w.a.g,q=((g1-n0)*s%(2*PI)+2*PI)%(2*PI);w.va({x:pv.x+s*e*1.4,g:n0+s*q},150,lin,{largo:1})}await esp(82);
 if(E.fa){nube('polvo',c.x,c.y,{em:e,n:3,v:2,w:2,o:.6});pega()}else{o.so(m.s||'g-pesada',1,1);o.so('g-hueso',1.05,.7);o.tiembla(.5,260);estalla(c.x,c.y,e*(m.bajo?4.6:5.8),130);brota(c.x,c.y,{em:e,n:8,k:'gota',an:s>0?-.3:PI+.3,ab:1.2,v:22,w:.7});if(m.bajo)nube('polvo',B.x,B.t+B.h,{em:e,n:5,v:3.4,w:2.4,o:.75,an:s>0?0:PI,ab:.7});pega()}
 await esp(110);w.raya=null;await esp(90);suelta(E,w)}},
// ---- estocada: la bayoneta entra, se queda y sale ----
estoca:{f:async(E,m,pega)=>{const {o,em:e,B}=E,la=E.A.x<=B.x?-1:1;if(abs(E.A.x-B.x)<e*7)E.A={...E.A,x:B.x+la*e*7};const p={x:B.x+(E.fa?(E.A.x<=B.x?-1:1)*e*4.7:0),y:B.y-B.h*.02};
 {const g=o.suya&&o.suya();if(g){await g.pega;if(!E.fa){const q=g.C.ux||0,r=g.C.uy||0,an=at(r,q),x=p.x-q*e*.6,y=p.y-r*e*.6;o.so('z-carne',1,.9);o.tiembla(.4,230);estalla(x,y,e*4.4,110);brota(x,y,{em:e,n:7,k:'gota',an,ab:1,v:18,w:.6});pega();await esp(210);brota(x,y,{em:e,n:11,k:'gota',an:an+PI,ab:1.1,v:17,w:.75})}else pega();await g.fin;return}}
 const w=toma(E,m,p,3.6,200);await esp(200);const q=apunta(w,E,p,-1.7),u=[cos(q.g),sen(q.g)];w.va({...q,x:q.x-u[0]*e*6.4,y:q.y-u[1]*e*6.4,g:q.g-q.fl*.05},130,sal);await esp(150);o.so(w.d.s==='arma-garand'?'arma-bayoneta':'g-filo',1,.9);w.raya=[500,60];w.va(q,72,ent);await esp(74);w.raya=null;
 if(E.fa){o.so('g-aire',1.1,.6);pega();await esp(110)}else{o.so('z-carne',1,.9);o.tiembla(.35,220);estalla(p.x-u[0]*e*1.7,p.y-u[1]*e*1.7,e*3.6,110);brota(p.x,p.y,{em:e,n:7,k:'gota',an:q.g,ab:1,v:18,w:.6});pega();await esp(120);w.va({x:q.x+u[0]*e*.45,y:q.y+u[1]*e*.45,g:q.g+q.fl*.05},70,sal);await esp(90);brota(p.x-u[0]*e*1.6,p.y-u[1]*e*1.6,{em:e,n:10,k:'gota',an:q.g+PI,ab:1.1,v:17,w:.75,dl:30})}
 w.va({x:q.x-u[0]*e*5,y:q.y-u[1]*e*5},120,sal);await esp(150);suelta(E,w)}},
// ---- culatazo: la escopeta da la vuelta y entra con la culata ----
culata:{f:async(E,m,pega)=>{const {o,em:e,B}=E,p={x:B.x+(E.fa?(E.A.x<=B.x?-1:1)*e*4.7:0),y:B.y-B.h*.1},w=toma(E,m,p,3.2,190);await esp(190);const d=w.d,bu=[6,108],q=apunta(w,E,p,0),g=q.g+PI*q.fl,l=(bu[0]-d.ag[0])*w.s0,b=(bu[1]-d.ag[1])*w.s0*q.fl,F={x:p.x-(l*cos(g)-b*sen(g)),y:p.y-(l*sen(g)+b*cos(g))},u=[cos(q.g),sen(q.g)];w.va({x:F.x-u[0]*e*4.6,y:F.y-u[1]*e*4.6,g},210,sal,{largo:1});await esp(215);w.va({x:F.x-u[0]*e*5.6,y:F.y-u[1]*e*5.6},80,sal);await esp(85);o.so('g-aire',.95,.9);w.va({x:F.x+u[0]*e*.5,y:F.y+u[1]*e*.5},70,ent);await esp(72);
 if(E.fa){pega()}else{o.so('g-pesada',.9,1);o.so('g-hueso',1.05,.8);o.tiembla(.7,300);estalla(p.x,p.y,e*6.2,130);chisp(p.x,p.y,{em:e,n:7,v:24,an:q.g,ab:2});brota(p.x,p.y,{em:e,n:5,k:'#efe6cd',an:q.g,ab:1.4,v:19,w:.42});brota(p.x,p.y,{em:e,n:7,k:'gota',an:q.g,ab:1.3,v:19,w:.65});pega()}
 await esp(120);w.va({x:F.x-u[0]*e*3,y:F.y-u[1]*e*3},130,sal);await esp(130);suelta(E,w)}},
// ---- embestida: su propia carta agarra vuelo y lo choca ----
embiste:{f:async(E,m,pega)=>{const {o,em:e,A,B}=E,c=o.carta,g=at(B.y-A.y,B.x-A.x),D=hyp(B.x-A.x,B.y-A.y)-e*4.6,u=[cos(g),sen(g)],f=E.fa?-1:1,X=u[0]*D+(E.fa?(A.x<=B.x?-1:1)*e*4:0),Y=u[1]*D,gi=(B.x>=A.x?1:-1),z0=c.style.zIndex;c.style.zIndex=60;o.so('g-aire',.8,.9);const an=c.animate([{transform:'none'},{transform:`translate(${-u[0]*e*1.7}px,${-u[1]*e*1.7}px) rotate(${-gi*6}deg) scale(1.03)`,offset:.26,easing:'cubic-bezier(.6,0,1,.6)'},{transform:`translate(${X}px,${Y}px) rotate(${gi*11}deg) scale(1.1)`,offset:.46,easing:'cubic-bezier(0,.7,.4,1)'},{transform:`translate(${X-u[0]*e*.9}px,${Y-u[1]*e*.9}px) rotate(${gi*5}deg) scale(1.06)`,offset:.6,easing:'ease-in-out'},{transform:'none'}],{duration:640/V});an.finished.then(()=>{c.style.zIndex=z0},()=>{});
 await esp(150);for(let i=0;i<5;i++)nube('polvo',A.x+u[0]*D*i/5,A.y+A.h*.45+u[1]*D*i/5,{em:e,n:2,v:1.6,w:2.1,o:.7,ms:520,dl:i*26,z:14});await esp(145);if(!E.fa){const x=B.x-u[0]*e*3,y=B.y-u[1]*e*3;o.so('g-pesada',.9,1);o.so('g-cuerpo',1,.8);o.tiembla(.65,280);estalla(x,y,e*6,130);chisp(x,y,{em:e,n:8,v:26,an:g,ab:2.2})}pega();await esp(300)}},
// ---- la mano de Mammon le arranca algo ----
zarpa:{im:['garra','antebrazo','tajo1','tajo2'],f:async(E,m,pega)=>{const {o,em:e,B}=E,s=B.x<P.clientWidth*.5?1:-1,H={x:B.x+s*e*1.2+(E.fa?s*e*4:0),y:B.y-B.h*.18},st={x:B.x+s*e*17,y:B.y-e*7,g:-.35*s},c=pon(t=>{const z=t<190?0:t<290?1:2;let x,y,g,ab=1;if(t<190){const q=sal(t/190);x=L(st.x,H.x+s*e*2.6,q);y=L(st.y,H.y-e*3.4,q);g=L(st.g,-.25*s,q)}else if(t<275){const q=ent((t-190)/85);x=L(H.x+s*e*2.6,H.x,q);y=L(H.y-e*3.4,H.y,q);g=L(-.25*s,.12*s,q)}else if(t<420){const q=io((t-275)/145);x=L(H.x,H.x+s*e*2.4,q);y=L(H.y,H.y+e*3.6,q);g=L(.12*s,-.05*s,q)}else{const q=ent((t-420)/200);x=L(H.x+s*e*2.4,st.x,q);y=L(H.y+e*3.6,st.y,q);g=L(-.05*s,-.4*s,q);ab=1-entre(q,.6,1)}
  dib('antebrazo',x+s*e*3.9,y-e*.6,e*9.5,g*s,ab,0,.5,s,1);dib('garra',x,y,e*8.2,g,ab,.28,.55,s,1)},620,{z:33});o.so('mam-hueso',1,.8);await esp(195);o.so('g-zarpa',.8,1);await esp(85);if(E.fa){pega();return}o.so('z-carne',.9,.9);o.tiembla(.6,280);for(let i=0;i<4;i++){const x=H.x-s*e*(2.6-i*1.05);pon(t=>{const z=t/360,l=e*5.6*sal(Math.min(1,z*2.6)),a=1-entre(z,.55,1);su=1;cx.globalAlpha=a;cx.lineCap='round';for(const [c,w] of [['#1a0605',.62],['#a3180f',.34]]){cx.strokeStyle=c;cx.lineWidth=e*w*(1-.4*z);cx.beginPath();cx.moveTo(x,H.y-e*1.4);cx.quadraticCurveTo(x+s*e*.5,H.y+l*.3,x+s*e*1.5,H.y-e*1.4+l);cx.stroke()}},360,{z:27,dl:i*12})}brota(H.x,H.y,{em:e,n:12,k:'gota',an:PI/2,ab:2,v:15,w:.8});pega();await c.fin}}};
// el empujón de aire: una rueda de polvo que se abre a ras del suelo
const aro=(x,y,r,ms,o)=>{o=o||{};const n=o.n||16;for(let i=0;i<n;i++){const a=i/n*2*PI+az(-.12,.12),w=r*az(.24,.36),g=az(0,6),im=chica(o.k||'polvo',160),T=ms*az(.85,1.15);pon(t=>{const z=t/T,q=sal(z);dib(im,x+cos(a)*r*q,y+sen(a)*r*.56*q,w*(.35+.75*q),g+z,(o.o||.8)*Math.min(1,z*9)*(1-entre(z,.35,1)))},T,{z:o.z||29})}};
// ================= LO QUE SE AVIENTA =================
// vuela dando vueltas desde la carta de quien lo avienta, con su sombra en el suelo; regresa con cuánto giró
function vuela(E,k,q,m){m=m||{};const e=E.em,A=E.A,a={x:A.x+(q.x-A.x)*.05,y:A.y-A.h*.3},D=hyp(q.x-a.x,q.y-a.y),ms=m.ms||Math.min(540,340+D*.24),al=Math.max(e*5.5,D*.34),w=e*(m.w||2),g0=az(-.6,.6),vu=(m.vu||1.5)*2*PI*(q.x<a.x?-1:1),im=IM[k],s0=A.y+A.h*.3;E.o.so('g-aire',1.15,.5);if(E.o.carta)E.o.carta.animate([{transform:'none'},{transform:`translateY(${e*.5}px) rotate(-2deg)`,offset:.3},{transform:`translateY(${-e*.8}px) rotate(1.5deg)`,offset:.6},{transform:'none'}],{duration:300/V,easing:'ease-out'});
 return pon(t=>{const z=t/ms,x=L(a.x,q.x,z),y=L(a.y,q.y,z)-al*4*z*(1-z),s=1+.34*sen(z*PI),g=g0+vu*z;elip(x,L(s0,q.y+e*.4,z),w*.62*s,w*.2*s,'#0c0c07',.34*(1-.45*sen(z*PI)));dib(im,x,y,w*s,g,1);if(m.con)m.con(x,y,z,g,w*s,t)},ms,{z:31}).fin.then(()=>g0+vu)}
// cae, rebota una o dos veces y se queda quieto un instante
async function rebota(E,k,q,g,m){const e=E.em,w=e*(m.w||2),im=IM[k],n=m.bota==null?1:m.bota,T=[];let x=q.x,d=(q.x<E.A.x?-1:1);nube('polvo',q.x,q.y+e*.3,{em:e,n:2,v:1.4,w:1.5,o:.6,ms:420,z:26});E.o.so('choca-metal',.62,.5);
 for(let i=0;i<n;i++){const h=e*(i?.7:1.5),av=d*e*(i?.5:1.1),ms=i?95:145,x0=x,g0=g,gg=d*(i?1:2.2);await pon(t=>{const z=t/ms;elip(L(x0,x0+av,z),q.y+e*.4,w*.6,w*.2,'#0c0c07',.34);dib(im,L(x0,x0+av,z),q.y-h*4*z*(1-z),w,g0+gg*z,1)},ms,{z:31}).fin;x+=av;g+=gg;E.o.so('choca-metal',.72,.3)}
 const me=m.mecha==null?120:m.mecha;if(me)await pon(t=>{elip(x,q.y+e*.4,w*.6,w*.2,'#0c0c07',.34);dib(im,x+sen(t*.09)*e*.04,q.y,w,g,1);if(m.con)m.con(x,q.y,1,g,w,t)},me,{z:31}).fin;return {x,y:q.y}}
// la explosión de siempre (la pintada), en su lugar
const truena=(E,q,g)=>{const r=P.getBoundingClientRect();E.o.boom(q.x+r.left,q.y+r.top,g)};
// lumbre en los pies de cada carta: prende, baila y se apaga
const enPie=(E,b,o)=>{const e=E.em,n=o&&o.n||3,ms=o&&o.ms||900;for(let i=0;i<n;i++){const im=IM[['l3','l2','l1'][i%3]],x=b.x+(n>1?(i/(n-1)-.5):0)*b.w*.86+az(-.3,.3)*e,h=e*az(3.2,5.4)*(o&&o.k||1),f=az(0,6),d=(o&&o.dl||0)+i*22;pon(t=>{const z=t/ms,s=reb(Math.min(1,t/170))*(1-entre(z,.62,1)),q=1+.13*sen(t*.021+f);dib(im,x+sen(t*.012+f)*e*.12,b.t+b.h+e*.25,h*im.naturalWidth/im.naturalHeight*s*(1.05-.05*q),sen(t*.009+f)*.05,1-entre(z,.8,1),.5,.985,1,q)},ms,{z:27,dl:d})}};
const vidrios=(E,q)=>{brota(q.x,q.y,{em:E.em,n:13,k:['#5d7d55','#3f5c43','#7f9c6c'],v:17,w:.7,ms:620,pi:q.y+E.em*.7});chisp(q.x,q.y,{em:E.em,n:8,v:20,c:'#ffd27a'})};
const metra=(E,q)=>{for(let i=0;i<16;i++){const a=az(0,2*PI),c=cos(a),s=sen(a)*.7,D=E.em*az(11,20);traza({x:q.x+c*E.em*2,y:q.y+s*E.em*2},{x:q.x+c*D,y:q.y+s*D},{em:E.em,le:2.6,w:.2,ms:az(120,210),c:['150,160,165','#e9eef0'],dl:az(0,40)})}brota(q.x,q.y,{em:E.em,n:14,k:['#59636a','#8b969b','#3c4448'],v:27,w:.62,ab:6,ms:600})};
// quién queda más cerca de cada bala que barre la fila
const LZ=E=>E.L.slice().sort((a,b)=>a.x-b.x);
Object.assign(FN,{
// ---- granada, dinamita, botella, bote: m.k qué es · m.g qué tan fuerte ----
avienta:{im:[],f:async(E,m,pega)=>{const {o,em:e,q}=E;o.so(m.sa||'mina',1.1,.6);let con=null;
 if(m.trapo)con=(x,y,z,g,w)=>{const a=g-PI/2,h=w*3.15,X=x+cos(a)*h*.5,Y=y+sen(a)*h*.5,s=1+.16*sen(rel()*.03);dib('llama',X,Y+e*.2,e*1.9*s,sen(rel()*.011)*.25,1,.5,.92)};
 if(m.mecha0)con=(x,y,z,g,w,t)=>{const a=g-.45,X=x+cos(a)*w*.55,Y=y+sen(a)*w*.55;if(!(Math.floor(t/16)%2))chisp(X,Y,{em:e,n:2,v:9,ms:170,l:.6});dib('flash',X,Y,e*az(1,1.7),az(0,6),.95)};
 const g=await vuela(E,m.k,q,{w:m.w,vu:m.vu,con,ms:m.ms});
 if(m.trapo){const d=E.q;o.so('arma-molotov',1);vidrios(E,d);estalla(d.x,d.y-e,e*9,260,'fuego');o.tiembla(.45,260);LZ(E).forEach((b,i)=>enPie(E,b,{dl:Math.min(200,abs(b.x-d.x)/e*9)}));nube('humo',d.x,d.y-e*2,{em:e,n:4,v:4,w:4.5,o:.5,ms:1100,dl:180});await esp(210);return pega()}
 const f=await rebota(E,m.k,q,g,{w:m.w,bota:m.bota,mecha:m.mecha,con});
 if(m.ciega){blanco(.75,300);const r=P.getBoundingClientRect();o.so('arma-bengala',1.1);estalla(f.x,f.y-e,e*13,240,'flash');for(let i=0;i<10;i++){const a=i/10*2*PI;traza({x:f.x+cos(a)*e*2,y:f.y+sen(a)*e*2},{x:f.x+cos(a)*e*18,y:f.y+sen(a)*e*13},{em:e,le:7,w:.3,ms:190,c:['235,240,225','#ffffff']})}o.tiembla(.3,200);await esp(170);return pega()}
 truena(E,f,m.g||1);
 if(m.onda){aro(f.x,f.y,e*21,480,{n:22});aro(f.x,f.y,e*13,420,{n:14,o:.6});blanco(.3,120)}
 if(m.metra)metra(E,f);
 if(m.blanco){blanco(.35,150);for(let i=0;i<13;i++){const a=-PI/2+(i-6)*.24+az(-.08,.08),v=e*az(17,27),T=az(620,860),x0=f.x,y0=f.y-e;let ul=0;pon(t=>{const s=t/1000,x=x0+cos(a)*v*s,y=y0+sen(a)*v*s+38*e*s*s/2;su=1;if(t-ul>30){ul=t;const r=e*az(1.1,1.7),im=clara('humo',96),g=az(0,6);pon(u=>{const z=u/520;dib(im,x,y-e*.5*z,r*(.6+1.1*z),g+z,.72*(1-z))},520,{z:29})}dib('flash',x,y,e*1.5,a+t*.01,1-entre(t/T,.75,1))},T,{z:36,dl:i*5})}}
 await esp(150);pega();await esp(200)}},
// ---- la bomba que ya estaba puesta (la pegajosa y el regalo) ----
puesta:{im:['granada'],f:async(E,m,pega)=>{const e=E.em,b=E.B||LZ(E)[0],p={x:b.x+b.w*.12,y:b.y-b.h*.05};E.o.so('mina',1.3,.7);await pon(t=>dib('granada',p.x+sen(t*.12)*e*.08,p.y,e*1.9*(1+.05*sen(t*.05)),.3,Math.min(1,t/60)),230,{z:31}).fin;truena(E,p,1);await esp(140);pega()}},
// ---- la bazuca: sale el tubo, el fogonazo para atrás y el cohete con su estela ----
bazuca:{im:['cohete','l2','l3','bola'],f:async(E,m,pega)=>{const {o,em:e}=E,B=E.B,p0={x:B.x,y:B.y-B.h*(m.alto?.12:.02)},p=E.fa?{x:p0.x+(p0.x>P.clientWidth*.5?-1:1)*e*7,y:p0.y-e*6}:p0,w=toma(E,m,p,6.6);await esp(250);o.so('vigila',.9,.5);await esp(150);w.vi=0;const pw=w.pose(rel()),a=w.pt(w.d.mu,pw),r=w.pt(w.d.at,pw),g=at(p.y-a.y,p.x-a.x);o.so('arma-bengala',.72,1);o.so('arma-antitanque',1.25,.45);
 // por atrás sale la lumbre
 for(let i=0;i<9;i++){const k=az(-.22,.22),im=chica(['l2','l3'][i%2],128),d=e*az(3,7.5),ms=az(170,300);pon(t=>{const z=t/ms,q=sal(z);dib(im,r.x-cos(g+k)*d*q,r.y-sen(g+k)*d*q,e*(1.4+1.7*z),g-PI/2+k,1-entre(z,.5,1),.5,.6)},ms,{z:28,dl:i*9})}nube('humo',r.x-cos(g)*e*3,r.y-sen(g)*e*3,{em:e,n:7,an:g+PI,ab:.7,v:5,w:3.4,o:.6,ms:1000});fogonazo(w,1.1,{hu:4});w.patea(.9,3,340);o.tiembla(.35,220);
 const D=hyp(p.x-a.x,p.y-a.y),T=Math.min(340,160+D/e*7.5),wi=e*4.1;let ul=0,gi=0;
 await pon(t=>{const z=Math.pow(t/T,1.55),x=L(a.x,p.x,z),y=L(a.y,p.y,z)+sen(z*PI)*e*-.5,cx0=x-cos(g)*wi*.5,cy0=y-sen(g)*wi*.5;const di=hyp(cx0-(ul?ul.x:a.x),cy0-(ul?ul.y:a.y));if(di>e*.75||!ul){ul={x:cx0,y:cy0};const r0=e*az(.8,1.15),im=clara('humo',160,'rgba(236,230,212,.5)'),gg=az(0,6),dx=az(-.5,.5)*e,dy=az(-.9,.1)*e;pon(u=>{const k=u/900;dib(im,ul0.x+dx*k,ul0.y+dy*k,r0*(1.2+2.6*sal(k)),gg+k*.6,.72*(1-entre(k,.25,1)))},900,{z:28});const ul0={...ul}}
  dib('l2',cx0,cy0,e*(1.2+.3*sen(t*.09)),g-PI/2,1,.5,.96,1,1.1);dib('cohete',x,y,wi,g,1)},T,{z:33}).fin;
 truena(E,p,m.g||1.15);estalla(p.x,p.y,e*8,140);if(m.metra)metra(E,p);await esp(130);pega();await esp(260);suelta(E,w)}},
// ---- lo que cae del cielo: mortero, obús ----
cielo:{im:['obus'],f:async(E,m,pega)=>{const {o,em:e,q}=E,W=e*4;
 if(m.sale&&o.carta){const a={x:E.A.x,y:E.A.y-E.A.h*.4};o.so('g-pesada',.7,.9);estalla(a.x,a.y,e*4,130,'flash');nube('humo',a.x,a.y,{em:e,n:5,an:-PI/2,ab:.8,v:4,w:2.6,o:.6,ms:800});await pon(t=>{const z=t/190;dib('obus',a.x+(q.x-a.x)*.1*z,L(a.y,-e*4,sal(z)),W*.8,-PI/2,1)},190,{z:33}).fin;await esp(130)}
 o.so('arma-bengala',1.7,.35);const T=m.ms||400,g=1.42;await pon(t=>{const z=t/T,k=z*z;elip(q.x,q.y+e*.3,e*L(1,3.4,z),e*L(.3,1.05,z),'#0a0a06',.12+.4*z);const y=L(-e*5,q.y-e*.6,k),x=q.x-(q.y-y)*.15;dib('obus',x,y,W,g,1);su=1;cx.globalAlpha=.3*z;cx.strokeStyle='#efe6cb';cx.lineWidth=e*.14;for(const d of [-.55,.55]){cx.beginPath();cx.moveTo(x+d*e,y-e*2);cx.lineTo(x+d*e-e*.9,y-e*(4+4*z));cx.stroke()}},T,{z:33}).fin;truena(E,q,m.g||1.3);await esp(150);pega()}},
// ---- el cerro se viene abajo: piedras, tablas y tierra sobre toda la zona ----
derrumbe:{im:['escombro','tabla','monton'],f:async(E,m,pega)=>{const {o,em:e,q}=E,Q=LZ(E),x0=Q[0].l-e*2,x1=Q[Q.length-1].l+Q[0].w+e*2,pi=Math.max(...Q.map(b=>b.t+b.h));o.so('sacos',.6,1);o.tiembla(.35,520);for(let i=0;i<34;i++){const k=i%9===0?'escombro':i%7===0?'tabla':'t'+TI[i%TI.length],w=e*(k==='escombro'?az(3,4.4):k==='tabla'?az(.4,.6):az(1,2.1)),x=az(x0,x1),d=az(0,430),T=az(300,400),y1=pi-az(0,1)*e*6,g0=az(0,6),vg=az(-7,7),im=IM[k];pon(t=>{const z=t/T,s=Math.max(0,t-T)/1000;if(t<T)dib(im,x-(1-z)*e*3,L(-e*5,y1,z*z),w,g0+vg*z,1);else dib(im,x+vg*e*.25*s*3,y1-(6*s-30*s*s)*e*.5,w,g0+vg+vg*s,1-entre(t,T+260,T+430))},T+430,{z:34,dl:d})}
 for(let i=0;i<6;i++)nube('polvo',L(x0,x1,i/5),pi-e,{em:e,n:3,v:4,w:5,o:.75,ms:1000,dl:300+i*40,z:35});await esp(330);o.so('g-pesada',.6,1);o.tiembla(1,560);truena(E,{x:q.x,y:q.y},.7);Q.forEach((b,i)=>pon(t=>{const z=t/1300,s=reb(Math.min(1,t/210))*(1-entre(z,.8,1)*.3);dib('monton',b.x,b.t+b.h+e*.5,b.w*1.5,0,1-entre(z,.75,1),.5,1,1,s)},1300,{z:27,dl:i*40}));await esp(230);pega()}},
// ---- el tirón de alambre: se tensa de golpe a la altura de las piernas ----
alambre:{f:async(E,m,pega)=>{const {o,em:e}=E,Q=LZ(E),x0=Q[0].l-e*5,x1=Q[Q.length-1].l+Q[0].w+e*5,y=Math.max(...Q.map(b=>b.t+b.h))-e*2.1,T0=210;o.so('alambre',1.15,.8);const c=pon(t=>{const z=cl(t/T0),k=t<T0?1-ent(z):0,vi=t>T0?sen((t-T0)*.075)*e*.5*Math.exp(-(t-T0)/120):0,a=1-entre(t,560,760),yy=x=>{const u=(x-x0)/(x1-x0);return y+4*u*(1-u)*(k*e*4.6+vi)+k*e*.8};su=1;cx.globalAlpha=a;for(const [l,c] of [[.34,'#14110d'],[.16,'#8d8878']]){cx.lineWidth=e*l;cx.strokeStyle=c;cx.beginPath();for(let i=0;i<=26;i++){const x=L(x0,x1,i/26);i?cx.lineTo(x,yy(x)):cx.moveTo(x,yy(x))}cx.stroke()}
  cx.lineWidth=e*.16;cx.strokeStyle='#221d17';for(let x=x0+e*.8;x<x1;x+=e*1.35){const v=yy(x);cx.beginPath();cx.moveTo(x-e*.34,v-e*.42);cx.lineTo(x+e*.34,v+e*.42);cx.moveTo(x+e*.34,v-e*.42);cx.lineTo(x-e*.34,v+e*.42);cx.stroke()}},760,{z:33});await esp(T0);o.so('e-atora',1,.9);o.tiembla(.4,220);Q.forEach(b=>{chisp(b.x,y,{em:e,n:5,v:18});brota(b.x,y,{em:e,n:4,k:'gota',v:13,w:.55})});await esp(60);pega()}},
// ---- barrer: recorre la fila de lado a lado, los casquillos volando ----
barre:{f:async(E,m,pega)=>{const {o,em:e}=E,Q=LZ(E),n=m.n||15,cad=m.cad||46,m0=E.A.x>(Q[0].x+Q[Q.length-1].x)/2,a=Q[0].x-Q[0].w*.42,b=Q[Q.length-1].x+Q[0].w*.42,x0=m0?b:a,x1=m0?a:b,yc=Q.reduce((s,c)=>s+c.y,0)/Q.length,pi=Math.max(...Q.map(c=>c.t+c.h)),T=[],to=new Set();for(let i=0;i<n;i++)T.push({x:L(x0,x1,n>1?i/(n-1):.5),y:m.pies?pi+az(-.5,.3)*e:yc-e*.2+az(-1.5,1.3)*e});
 const da=i=>{const p=T[i],c=Q.find(c=>abs(c.x-p.x)<c.w*.52);if(c&&!m.pies){estalla(p.x,p.y,e*2.6,100);brota(p.x,p.y,{em:e,n:2,k:'gota',v:13,w:.55,ms:420})}else{nube('polvo',p.x,m.pies?p.y:pi,{em:e,n:2,an:-PI/2,ab:.9,v:3.2,w:1.7,o:.85,ms:480,z:33});brota(p.x,m.pies?p.y:pi,{em:e,n:2,k:TI.map(i=>'t'+i),v:12,w:.6})}if(c&&!to.has(c)){to.add(c);o.toca(E.L.indexOf(c),(n/Q.length)*cad+60,cad)}};
 let u;if(conArma(E,m)){const w=toma(E,m,T[0],5.6);await esp(230);w.vi=0;if(m.rojo)w.luz=1.1;o.so(m.s||'arma-browning',1);w.va({...apunta(w,E,T[n-1],5.6)},n*cad,lin);const t0=rel();for(let i=0;i<n;i++){fogonazo(w,1.05,{hu:i%3?0:1});w.pat.push({t:rel(),f:.4*e,g:1.6/GR,ms:cad*1.3,d:w.est(rel()).g});casq(w);u=traza(w.boca(),T[i],{em:e}).then(()=>da(i));if(i<n-1)await hasta(t0,(i+1)*cad)}await u;pega();await esp(150);suelta(E,w)}
 else{const g=o.nuestro({n,cad,a:m0?0:1});if(!g){await o.tira();pega();return}await g.pega;o.so(m.s||'arma-browning',1);const t0=rel();for(let i=0;i<n;i++){u=traza(g.bocaEn(i),T[i],{em:e}).then(()=>da(i));if(i<n-1)await hasta(t0,(i+1)*cad)}await u;pega()}}},
// ---- las postas a toda la zona: un solo escopetazo que se abre ----
cono:{f:async(E,m,pega)=>{const {o,em:e}=E,Q=LZ(E),p={x:Q.reduce((s,b)=>s+b.x,0)/Q.length,y:Q[0].y},w=toma(E,m,p,5.8);await esp(230);o.so('recarga',1.15,.5);await w.va({x:w.a.x-cos(w.a.g)*e*.6,y:w.a.y-sen(w.a.g)*e*.6},80,sal);await w.va({x:w.a.x+cos(w.a.g)*e*.6,y:w.a.y+sen(w.a.g)*e*.6},80,sal);w.vi=0;const a=w.boca();o.so(w.d.s,.95);fogonazo(w,1.9,{hu:6});w.patea(2.2,13,430);casq(w);o.tiembla(.7,360);blanco(.26,90);Q.forEach((b,j)=>{for(let i=0;i<5;i++){const c={x:b.x+az(-.42,.42)*b.w,y:b.y+az(-.32,.3)*b.h};traza(a,c,{em:e,le:4.4,w:.17,dl:az(0,18)}).then(()=>{estalla(c.x,c.y,e*1.9,100);if(i<3)brota(c.x,c.y,{em:e,n:2,k:'gota',v:14,w:.55,ms:430})})}esp(70).then(()=>o.toca(j,0))});await esp(105);pega();await esp(200);suelta(E,w)}},
// ---- el lanzallamas: a uno, a varios (recorre la fila) o al suelo ----
llama:{im:['l1','l2','l3','bola','fuego'],f:async(E,m,pega)=>{const {o,em:e}=E,Q=E.L&&E.L.length?LZ(E):null,piso=b=>({x:b.x,y:b.t+b.h-e}),c0=m.suelo?E.q:Q?{x:Q[0].x,y:Q[0].y+e}:{x:E.B.x,y:E.B.y+e*.6},c1=Q&&!m.suelo?{x:Q[Q.length-1].x,y:Q[Q.length-1].y+e}:c0,p=E.fa?{x:c0.x+(c0.x>P.clientWidth*.5?-1:1)*e*6,y:c0.y-e}:c0,w=toma(E,m,p,m.largo?7.5:6);await esp(210);
 // la flamita piloto y luego el chorro
 w.encima=(q,s)=>{const i=IM.llama;cx.save();cx.translate(w.d.mu[0]+2,w.d.mu[1]);cx.rotate(-q.g*w.fy);cx.scale(1,w.fy);const h=52*(1+.2*sen(rel()*.03));cx.drawImage(i,-h*.28,-h*.92,h*.55,h);cx.restore()};
 const T=m.ms||(Q&&Q.length>1?620:470),VI=230;w.vi=0;o.so('arma-lanzallamas',m.ton||1);if(Q&&Q.length>1&&!m.suelo)esp(120).then(()=>w.va({...apunta(w,E,c1,6)},T-120,io));let ul=-99,k=0;
 pon(t=>{const f=t/T;w.x0=0;while(ul<t-9){ul+=9;k++;const b=w.boca(),z=Q&&Q.length>1&&!m.suelo?io(cl((t-120)/(T-120))):0,d={x:L(p.x,c1.x,E.fa?0:z)+az(-1,1)*e*(m.suelo?4:1.5),y:L(p.y,c1.y,E.fa?0:z)+az(-1,1)*e*(m.suelo?.5:1.7)},g=at(d.y-b.y,d.x-b.x),im=chica(k%4===0?'bola':['l1','l2','l3'][k%3],160),bo=k%4===0,v=VI*az(.85,1.2),r=az(-.16,.16),cu=az(-1,1)*e*.8;pon(u=>{const z=u/v,s=e*(bo?L(.8,4.2,z):L(.9,3.1,z));dib(im,L(b.x,d.x,z)-sen(g)*cu*sen(z*PI),L(b.y,d.y,z)+cos(g)*cu*sen(z*PI)-e*.8*z*z,s,bo?r*9+z*2:g+PI/2+r,(bo?.92:1)*(1-entre(z,.72,1)),.5,bo?.5:.62)},v,{z:bo?31:32})}},T,{z:1});
 await esp(VI+70);const Pq=Q||(E.B?[E.B]:[]);if(!E.fa){if(m.suelo){for(let i=0;i<9;i++){const x=E.q.x+(i-4)*e*2.9;enPie(E,{x,w:0,t:E.q.y,h:0},{n:1,ms:1300,k:.85,dl:abs(i-4)*45})}}else{estalla(Pq[0].x,Pq[0].y,e*7,260,'fuego');Pq.forEach((b,i)=>enPie(E,b,{ms:820,dl:i*(T-150)/Math.max(1,Pq.length)}))}}o.tiembla(.22,260);await esp(Q&&Q.length>1?T-260:90);pega();await esp(Math.max(0,T-VI-160));w.encima=null;suelta(E,w,60)}},
// ---- brasas que llueven sobre los que ya arden ----
brasas:{im:['l1','l2','l3'],f:async(E,m,pega)=>{const {o,em:e}=E;o.so('arma-lanzallamas',1.1,.7);LZ(E).forEach((b,j)=>{for(let i=0;i<11;i++){const x=b.x+az(-.55,.55)*b.w,y1=b.y+az(-.3,.4)*b.h,T=az(240,360),im=chica(['l1','l2'][i%2],96),d=j*40+az(0,240);pon(t=>{const z=t/T,y=L(-e*3,y1,z*z);dib(im,x-(1-z)*e*2,y,e*az(.75,.95),PI+.35,1-entre(z,.92,1),.5,.8)},T,{z:34,dl:d});pon(null,1,{dl:d+T}).fin.then(()=>chisp(x,y1,{em:e,n:4,v:13,an:-PI/2,ab:2.4,c:'#ffb347'}))}enPie(E,b,{dl:260+j*40,ms:760})});await esp(430);pega()}},
// ---- la bengala: sale de la pistola, sube y se queda alumbrando ----
bengala:{f:async(E,m,pega)=>{const {o,em:e,q}=E,p={x:q.x,y:Math.max(e*5,q.y-e*11)},w=toma(E,m,p,7);await esp(220);w.vi=0;const b=w.boca(),c=m.c||'#fff4d0';o.so('arma-bengala',m.ton||1);fogonazo(w,.9);w.patea(1,10,320);let ul=0;await pon(t=>{const z=sal(t/300),x=L(b.x,p.x,z),y=L(b.y,p.y,z)-sen(z*PI)*e*2;if(t-ul>22){ul=t;const r=e*az(1,1.6),im=clara('humo',96),g=az(0,6);pon(u=>{const k=u/800;dib(im,x,y+e*.4*k,r*(.7+1.2*k),g+k,.6*(1-k))},800,{z:28})}dib('flash',x,y,e*2.6,t*.02,1)},300,{z:35}).fin;pega();suelta(E,w);
 pon(t=>{const z=t/1500,y=p.y+e*2.6*z,a=Math.min(1,t/90)*(1-entre(z,.72,1)),r=e*(17+1.2*sen(t*.03)),g=cx.createRadialGradient(p.x,y,0,p.x,y,r);g.addColorStop(0,m.c2||'rgba(255,240,190,.62)');g.addColorStop(.4,m.c3||'rgba(255,225,160,.22)');g.addColorStop(1,'rgba(255,220,150,0)');su=1;cx.globalAlpha=a;cx.fillStyle=g;cx.fillRect(p.x-r,y-r,r*2,r*2);dib('flash',p.x,y,e*(3+.5*sen(t*.05)),t*.004,a)},1500,{z:28})}},
// ---- la carnada: un corazón que cae cerca de él ----
carnada:{im:['corazon'],f:async(E,m,pega)=>{const g=await vuela(E,'corazon',E.q,{w:2.6,vu:.7});E.o.so('z-carne',1.1,.7);brota(E.q.x,E.q.y,{em:E.em,n:7,k:'gota',v:10,w:.7});pega();const e=E.em,q=E.q;await pon(t=>{const l=1+.09*Math.max(0,sen(t*.012));elip(q.x,q.y+e*.6,e*1.5,e*.42,'#0c0c07',.34);dib('corazon',q.x,q.y,e*2.6*l,g,1-entre(t,620,800))},800,{z:27}).fin}}});
// ================= LA VENDA (punto 5) =================
// el rollo sale de quien cura, le da vueltas a la carta (por enfrente se ve pasar, por atrás no) y se aprieta: la carta se encoge tantito y ahí sale el número
function venda(o,m){lienzo(o.capa,o.vel);m=m||{};const e=o.em,B=caja(o.blanco),A=o.carta&&o.carta!==o.blanco?caja(o.carta):null,ti=m.tira||'venda',n=m.n||3,VU=m.vuelta||165,h=e*(m.h||1.22),l0=B.l-e*.22,l1=B.l+B.w+e*.22,an=l1-l0,R={propio:1};let si;R.pega=new Promise(r=>si=r);
 const F=Array.from({length:n},(_,i)=>{const u=n>1?i/(n-1):.5,y=B.t+B.h*(m.arriba||.17)+u*B.h*(m.alto||.36),d=e*(i%2?-1:1)*(1.15+.25*i%2);return {y0:y-d*.5,y1:y+d*.5,g:Math.atan2(d,an),l:hyp(an,d)}});let ap=0,sue=0;
 const cinta=(f,z,ap,i)=>{const im=IM[ti],k=h/im.naturalHeight,wt=im.naturalWidth*k,al=1-.13*ap;cx.save();cx.translate(l0,f.y0);cx.rotate(f.g);cx.beginPath();cx.rect(-e*.1,-h,f.l*z+e*.1,h*2);cx.clip();for(let x=-((i*97)%100)/100*wt;x<f.l*z;x+=wt-1)cx.drawImage(im,x,-h/2*al,wt,h*al);
  // en las orillas da la vuelta: se oscurece
  for(const [a,b] of [[0,e*.95],[f.l,f.l-e*.95]]){const g=cx.createLinearGradient(a,0,b,0);g.addColorStop(0,'rgba(28,20,12,.62)');g.addColorStop(1,'rgba(28,20,12,0)');cx.fillStyle=g;cx.fillRect(Math.min(a,b),-h/2*al,e*.95,h*al)}cx.restore()};
 R.fin=(async()=>{if(A){const a={x:A.x,y:A.y-A.h*.1},b={x:l0-e*.5,y:F[0].y0};await pon(t=>{const z=io(t/210);dib(m.rollo||'rollo',L(a.x,b.x,z),L(a.y,b.y,z)-sen(z*PI)*e*2.4,e*2.1*(.55+.45*z),z*9,Math.min(1,t/50))},210,{z:38}).fin}
  o.so('cura',m.ton||1.1,.8);
  const t0=rel(),AT=70,c=pon(()=>{const t=(rel()-t0)*V;su=1;const fa=sue?1-entre(rel(),sue,sue+300/V):1;F.forEach((f,i)=>{const z=cl((t-i*(VU+AT))/VU);if(z<=0)return;cx.globalAlpha=fa;cinta(f,io(z),ap,i);if(z<1){const x=l0+f.l*io(z)*cos(f.g),y=f.y0+f.l*io(z)*sen(f.g),r=e*(2.1-.28*i);cx.globalAlpha=1;dib(m.rollo||'rollo',x,y-r*.06,r,z*7,1)}})},1e9,{z:36});
  await esp(n*(VU+AT)-AT+20);
  // se aprieta
  o.so(m.sn||'calma',1.15,.7);const t1=rel();const ape=pon(t=>{ap=t<90?sal(t/90):1-.45*entre(t,90,240)},240);if(m.palo){const y=(F[0].y0+F[n-1].y1)/2,g0=.5;pon(t=>{const z=Math.min(1,t/260);dib('palo',B.x,y,e*5.4,g0-2.6*io(z),Math.min(1,t/60)*(sue?1-entre(rel(),sue,sue+300/V):1))},1100,{z:37})}
  o.blanco.animate([{transform:'none'},{transform:'scale(.93,1.025)',offset:.28,easing:'ease-out'},{transform:'scale(1.02,.99)',offset:.62},{transform:'none'}],{duration:330/V,easing:'ease-out'});
  for(let i=0;i<8;i++)chisp(l0+Math.random()*an,F[0].y0+Math.random()*(F[n-1].y1-F[0].y0),{em:e,n:1,v:7,an:-PI/2,ab:2,c:'#efe6cb',ms:300,l:.4});await esp(95);R.ya=1;si();await esp(m.queda||430);sue=rel();await esp(310);c.ya=1})().catch(x=>{console.error('venda',x)}).finally(()=>si());return R}

// ================= QUÉ LE TOCA A CADA CARTA =================
// f a uno · z a una zona · ar el arma que sale · fu si es fusil: el que ya tiene su dibujo de espaldas (Grimaldo) la tira él mismo · re cómo se duele ('' = nada más el golpe de siempre, porque la regla lo mueve o lo tumba; 'ya' = lo va marcando el momento)
const chorro=async(E,w,p)=>{for(let i=0;i<4;i++)brota(p.x,p.y+E.em*.5,{em:E.em,n:6,k:'gota',an:-PI/2+(i%2?.7:-.7),ab:.5,v:19-i*2.4,w:.7,ms:620,dl:i*105,du:40})},
 rasga=async(E,w,p)=>{const e=E.em;E.o.so('z-carne',1,1);for(const [i,a] of [[0,.75],[1,-.6],[2,.1]])pon(t=>{const z=t/330,l=e*5.4*sal(Math.min(1,z*2.4)),o=1-entre(z,.5,1);su=1;cx.save();cx.translate(p.x,p.y+e*.4);cx.rotate(a);for(const [c,k] of [['#1a0605',.85],['#b0180f',.5]]){cx.globalAlpha=o;cx.fillStyle=c;cx.beginPath();cx.moveTo(-l*.5,0);cx.quadraticCurveTo(0,-e*k,l*.5,0);cx.quadraticCurveTo(0,e*k,-l*.5,0);cx.fill()}cx.restore()},330,{z:27,dl:i*45});brota(p.x,p.y,{em:e,n:13,k:'gota',v:18,w:.75,ab:6,ms:620})},
 vacio=async(E,w)=>{if(!w)return;for(let i=0;i<3;i++){await esp(75);E.o.so('g-para',1.9,.22);w.patea(.12,.5,70)}nube('humo',w.boca().x,w.boca().y,{em:E.em,n:4,an:-PI/2,ab:.6,v:1.2,w:1.6,o:.5,ms:1000,up:2.4})};
const M={
// ---- Tirador
cabeza:{f:'mira',ar:'springfield',fu:1,re:'cabeza',cierra:480,cerrojo:1},
perfor:{f:'mira',ar:'springfield',fu:1,re:'cabeza',cierra:300,pausa:60,cruza:1,w:.36,traz:['150,195,255','#ffffff'],cerrojo:1},
fila2:{f:'tira',ar:'springfield',fu:1,re:'cabeza',cruza:1},
ejec:{f:'ejecuta',ar:'springfield',fu:1,re:'cabeza'},
cazador:{f:'mira',ar:'springfield',fu:1,re:'lado',cierra:460,busca:1,pausa:60},
herida:{f:'tira',ar:'springfield',fu:1,re:'lado',pecho:1,despues:chorro},
pierna:{f:'mira',ar:'springfield',fu:1,re:'rodilla',cierra:340,abajo:1,r1:3.9,cerrojo:1},
vigila:{f:'tira',ar:'springfield',fu:1,re:'cabeza',brillo:1},
movil:{f:'mira',ar:'springfield',fu:1,re:'lado',cierra:520,sigue:1,pausa:40},
abrir:{f:'tira',ar:'springfield',fu:1,re:'lado',pecho:1,despues:rasga},
primer:{f:'tira',ar:'springfield',fu:1,re:'cabeza',seco:1},
ultimo:{f:'mira',ar:'springfield',fu:1,re:'atras',fz:1.15,cierra:600,pausa:230,carga:1,latido:1,seco:1,cruza:1,im:['cartucho']},
torre:{f:'mira',ar:'springfield',re:'plana',cierra:430,torre:1,r0:26,r1:4.9,cerrojo:1},
bajate:{f:'mira',ar:'springfield',fu:1,re:'',cierra:330,alto:1},
// ---- Escopetero
quema:{f:'pegado',ar:'escopeta',re:'atras',espera:170},
dcanon:{f:'pegado',ar:'escopeta',re:'atras',fz:1.15,tiros:2},
postas:{z:'cono',ar:'escopeta',re:'atras',rz:.7},
abanico:{f:'tira',ar:'escopeta',gr:1,re:'lado',corredera:1},
limpieza:{f:'tira',ar:'escopeta',gr:1,re:'atras',corredera:1},
incen:{f:'tira',ar:'escopeta',gr:1,re:'atras',lumbre:1,rojo:1,im:['l1','l2','l3','fuego']},
psal:{f:'tira',ar:'escopeta',gr:1,re:'cabeza',sal:1},
culatazo:{f:'culata',ar:'escopeta',re:''},
guardia:{f:'pegado',ar:'escopeta',re:'atras',espera:40},
barrida:{f:'cruza',ar:'escopeta',re:'',bajo:1},
embest:{f:'embiste',re:''},
debes:{f:'pegado',ar:'escopeta',re:'atras',fz:1.1,corredera:1,espera:240},
dosporuno:{f:'tira',ar:'escopeta',gr:1,re:'atras',cruza:1},
viuda:{f:'pegado',ar:'viuda',re:'',dos:1,espera:230,fz:1.35,im:['rojo']},
puerta:{f:'tira',ar:'escopeta',gr:1,re:'atras'},
// ---- Zapador
demol:{z:'avienta',k:'dinamita',re:'atras',rz:1.1,w:3.5,vu:1,g:1.45,mecha:330,mecha0:1},
palazo:{f:'cruza',ar:'pala',re:'lado',s:'arma-hacha'},
pcab:{f:'encima',ar:'pala',re:'plana',s:'arma-hacha',sube:240,aguanta:190},
pico:{f:'encima',ar:'pico',re:'clava',ho:300,k2:1,s:'arma-hacha'},
cerro:{z:'derrumbe',re:'plana'},
tiron:{z:'alambre',re:''},
// ---- Señalero
fuego:{z:'cielo',re:'atras'},barrera:{z:'cielo',re:'atras',ms:330},
beng:{z:'bengala',ar:'pistola'},panico:{z:'bengala',ar:'pistola',ton:.85,c2:'rgba(255,120,90,.62)',c3:'rgba(230,60,40,.24)'},
// ---- Sánchez y las de todos
mk2:{z:'avienta',k:'granada',re:'atras',rz:.8},
molo:{z:'avienta',k:'botella',re:'tiem',w:1.35,trapo:1,im:['llama','l1','l2','l3','fuego']},
bayo:{f:'estoca',ar:'garand',re:'clava',ho:200},
concu:{z:'avienta',k:'fosfB',re:'',w:3,g:.8,onda:1},
venganza:{f:'tira',ar:'garand',fu:1,re:'ya',cad:120,pecho:1},
garra:{f:'zarpa',re:'lado'},
cegadora:{z:'avienta',k:'humoB',re:'',w:2.9,ciega:1},
carnada:{z:'carnada'},
// ---- Granadero
frag:{z:'avienta',k:'granada',re:'atras',rz:.8},
rebot:{z:'avienta',k:'granada',re:'',bota:2,mecha:60},
dosvez:{z:'avienta',k:'granada',re:'atras',rz:.7},
tcarab:{f:'tira',ar:'carabina',fu:1,re:'ya',n:3,cad:105,pecho:1},
bazuca:{f:'bazuca',ar:'bazuca',re:'atras',fz:1.2},
mortero:{z:'cielo',re:'atras',sale:1},
pegajosa:{z:'puesta',re:'atras'},regalo:{z:'puesta',re:'atras'},
metra:{z:'avienta',k:'granada',re:'lado',metra:1},
cadena:{z:'avienta',k:'granada',re:'atras',g:1.1},
cohete:{f:'bazuca',ar:'bazuca',re:'',alto:1},
fosforo:{z:'avienta',k:'fosfB',re:'tiem',w:3,g:.75,blanco:1},
lagrande:{z:'avienta',k:'dinamita',re:'atras',rz:1.15,w:4.4,vu:1,g:1.7,mecha:190,mecha0:1},
// ---- Lanzallamas
chorro:{f:'llama',ar:'lanza',re:'tiem'},
barrfu:{f:'llama',ar:'lanza',re:'tiem',ms:360},
boquilla:{f:'llama',ar:'lanza',re:'tiem',largo:1,ton:.92},
nolev:{f:'llama',ar:'lanza',re:'tiem',ms:640},
brinca:{f:'llama',ar:'lanza',re:'tiem'},
botella:{z:'avienta',k:'botella',re:'tiem',w:1.35,trapo:1,im:['llama','l1','l2','l3','fuego']},
tquemada:{z:'llama',ar:'lanza',suelo:1},
atrasf:{z:'llama',ar:'lanza',re:''},
brasas:{z:'brasas',re:'tiem'},
ardatodo:{z:'llama',ar:'lanza',re:'tiem',ms:640},
// ---- Ametrallador
rafaga:{f:'tira',ar:'bar',fu:1,re:'ya',n:4,cad:62,pecho:1},
suprim:{z:'barre',ar:'bar',fu:1,re:'ya',n:16,pies:1},
tirot:{f:'tira',ar:'bar',fu:1,re:'ya',n:2,cad:170,pecho:1},
gatillo:{f:'tira',ar:'bar',fu:1,re:'ya',n:9,cad:54,pecho:1,abre:1.3},
barrer:{z:'barre',ar:'bar',fu:1,re:'ya',n:18,cad:44},
rojo:{f:'tira',ar:'bar',fu:1,re:'ya',n:11,cad:50,pecho:1,rojo:1,im:['fuego']},
clavar:{z:'barre',ar:'bar',fu:1,re:'ya',n:20,cad:40,pies:1},
acabar:{f:'tira',ar:'bar',fu:1,re:'ya',n:14,cad:46,pecho:1,abre:1.6,despues:vacio},
cruzado:{f:'tira',ar:'bar',fu:1,re:'ya',n:4,cad:66,pecho:1},
// ---- v0.99.218 · su ataque de siempre con un arma prestada (la que le diste en el búnker): sale el arma. Más cortos que los de las cartas
m97:{f:'tira',ar:'escopeta',gr:1,re:'atras',fz:.7},spring:{f:'tira',ar:'springfield',re:'lado'},carab:{f:'tira',ar:'carabina',re:'lado',pecho:1},bar0:{f:'tira',ar:'bar',re:'ya',n:3,cad:66,pecho:1},lanz0:{f:'llama',ar:'lanza',re:'tiem',ms:260},
nido:{z:'barre',ar:'bar',fu:1,re:'ya',n:14,cad:46},
hasta:{f:'tira',ar:'bar',fu:1,re:'ya',n:3,cad:62,pecho:1},
sierra:{f:'tira',ar:'bar',fu:1,re:'ya',n:3,cad:46,pecho:1}};
// las que curan: cuántas vueltas y con qué
const VE={'*':{n:3},doblev:{n:3,vuelta:140},torniq:{n:2,tira:'correa',palo:1,h:1.05,arriba:.27,alto:.10,ton:.95},ronda:{n:2,vuelta:130,queda:260},hospital:{n:1,vuelta:210,arriba:.3,queda:240},botiq:{n:3},reani:{n:4,vuelta:130,alto:.44}},VEI=['venda','rollo'];
// ================= POR FUERA =================
function ctx(o){lienzo(o.capa,o.vel);const E={o,em:o.em,fa:o.falla||o.para?1:0};E.A=o.carta&&o.carta.isConnected?caja(o.carta):{x:P.clientWidth/2,y:P.clientHeight*1.08,w:o.em*6.8,h:o.em*9};E.B=caja(o.blanco);if(o.L)E.L=o.L.map(caja).filter(Boolean);if(o.x!=null){const r=P.getBoundingClientRect();E.q={x:o.x-r.left,y:o.y-r.top}}return E}
function corre(n,E,m){const R={re:m.re||'',fz:m.rz||m.fz,ho:m.ho,m,get hy(){return E.hy}},id=E.o.a.id,t0=performance.now(),g=[id,n,t0,0,0];let si;log.push(g);if(log.length>60)log.shift();R.pega=new Promise(r=>si=r);const pega=()=>{if(!g[3])g[3]=performance.now()-t0;si()},T=setTimeout(()=>{if(!g[3]){console.error('momento: se tardó',id);pega()}},7000);
 R.fin=(async()=>{try{await FN[n].f(E,m,pega)}catch(e){console.error('momento',id,e);baja(E.o.id)}finally{clearTimeout(T);pega();g[4]=performance.now()-t0}})();return R}
const ataca=o=>{let m=M[o.a.id];if(!m||!m.f||!o.blanco||!sabe(o.a))return null;if(o.n)m={...m,n:o.n};return corre(m.f,ctx(o),m)},
 zona=o=>{const m=M[o.a.id];if(!m||!m.z||!sabe(o.a))return null;const E=ctx(o);if(!E.L||!E.L.length)E.L=[];return corre(m.z,E,m)},
 saca=o=>{const m=M[o.a.id];if(!m||!m.ar||!o.blanco||!sabe(o.a)||o.nue&&m.fu)return false;if(m.torre)return true;const E=ctx(o),w=toma(E,m,{x:E.B.x,y:E.B.y},6.2,240);w.vi=1;return true},
 cura=o=>{if(quieto())return null;const m={...VE['*'],...VE[o.a.id],...(o.caido?{queda:70}:null)},U=[m.tira||'venda',m.palo?'correa':'rollo',...(m.palo?['palo']:[])];if(!U.every(k=>OK[k])){U.forEach(baja1);return null}if(m.palo)m.rollo='palo';if(!o.blanco)return null;const R=venda(o,m),t0=performance.now();log.push([o.a.id,'venda',t0,0,0]);const g=log[log.length-1];R.pega.then(()=>g[3]=performance.now()-t0);R.fin.then(()=>g[4]=performance.now()-t0);return R};
return {trae:ids=>{trae(ids);if(!quieto())VEI.concat(['correa','palo']).forEach(baja1)},vende:()=>!quieto()&&VEI.every(k=>OK[k]),sabe,saca,ataca,zona,cura,reac,corta,alDia,baja,M,VE,FN,AR,FI,log,usa,arma,_:{lienzo,pon,esp,dib,AF,IM,OK,FI,con,chica,nube,brota,chisp,baja1,quieto,nivel},get vivas(){return LV.length}}})();
