// EL MAPA DE LA CAMPAÑA · el pelotón camina de una casilla a otra (v0.99.209, Raúl, 30-dic: «Ahora el mapa de cuando salen» → «dale»).
// Son sus dibujos del cómic del principio (x4-tres y x5-cuatro: los cuatro de espaldas), cortados en cuerpo y dos piernas (corta.py). No se dibujó nada nuevo.
// El paso: la pierna de atrás se levanta y pasa para adelante; al plantar, las piernas se voltean (la que iba atrás ya va adelante) y así sigue. Cada quien trae su propio compás.
// MTROPA.carga(listo) · MTROPA.pinta(ctx,{q: a quiénes, em: tamaño de la letra en px, k: nitidez, t: cuántos pasos lleva (con decimales; null = parados), va: hacia dónde [-1 a 1]}) · MTROPA.ancho(cuántos) en em
const MTROPA=(()=>{
const P=/*PIEZAS*/{"miller":{"eje":156,"piso":852,"or_":483.5,"esc":1,"c":[772,2,292,528,6,7],"i":[942,680,98,417,57,435],"d":[838,680,100,421,148,432]},"sanchez":{"eje":271.5,"piso":921,"or_":526.9,"esc":1,"c":[2,2,452,674,6,6],"i":[498,680,120,442,155,481],"d":[367,680,127,463,266,483]},"viejo":{"eje":189,"piso":832,"or_":476.9,"esc":1,"c":[2,680,361,503,6,6],"i":[1044,680,123,402,76,431],"d":[2,1187,107,380,191,429]},"russo":{"eje":157.5,"piso":876,"or_":488.3,"esc":1.0132,"c":[458,2,310,530,3,5],"i":[726,680,108,424,55,454],"d":[622,680,100,425,158,445]}}/*FIN*/;
// pasa: con qué parte del paso va cada quien · br: cuánto sube el cuerpo · bal: cuánto se ladea (grados) · x,y: su lugar en el grupo (em; más abajo = más adelante de los otros)
const MODO={miller:{pasa:.12,br:1.15,bal:1.5},sanchez:{pasa:0,br:1,bal:1.2},russo:{pasa:.46,br:1.05,bal:1.4},viejo:{pasa:.7,br:.72,bal:1.9}};
const LUG={1:[0],2:[-1.15,1.15],3:[-2.45,0,2.35],4:[-3.5,-1.1,1.15,3.45]},ADEL={miller:-.14,sanchez:.26,russo:-.05,viejo:-.12},ALTO=5.1/921,PI=Math.PI,sen=Math.sin;
let IM=null,pide=0,HE={};
function carga(ok){if(IM)return ok&&ok();if(pide){ok&&pide.push(ok);return}pide=[ok].filter(Boolean);const m=(()=>{try{return Math.min(screen.width,screen.height)<600||location.search.includes('movil')}catch(e){return false}})(),i=new Image();
 i.onload=()=>{IM={i,f:m?i.naturalWidth/1240:1};pide.forEach(f=>f())};i.onerror=()=>{pide=[]};i.src='fx/mapa/tropa'+(m?'-m':'')+'.webp'}
// cada pieza se achica una sola vez al tamaño en que se va a ver (a la mitad, y a la mitad, y al final), para que la tinta no brinque al moverse
function achica(im,x,y,w,h,W,H){let c=document.createElement('canvas'),a=w,b=h;c.width=Math.ceil(a);c.height=Math.ceil(b);c.getContext('2d').drawImage(im,x,y,w,h,0,0,a,b);
 while(a>W*2&&b>H*2){const d=document.createElement('canvas');a/=2;b/=2;d.width=Math.ceil(a);d.height=Math.ceil(b);const g=d.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(c,0,0,c.width,c.height,0,0,a,b);c=d}
 const d=document.createElement('canvas');d.width=Math.max(1,Math.ceil(W));d.height=Math.max(1,Math.ceil(H));const g=d.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(c,0,0,a,b,0,0,W,H);return d}
function piezas(em){const id=Math.round(em*20);if(HE.id===id)return HE;const E=ALTO*em,f=IM.f;HE={id,E};for(const k in P){const p=P[k],e=E*p.esc,o=HE[k]={e,eje:p.eje*e,piso:p.piso*e,or:p.or_*e};
  for(const n of 'cid'){const [x,y,w,h,dx,dy]=p[n];o[n]={c:achica(IM.i,x*f,y*f,w*f,h*f,w*e,h*e),x:(dx-p.eje)*e,y:(dy-p.piso)*e,w:w*e,h:h*e}}
  // cuál pierna va atrás en el dibujo (la que enseña la suela)
  o.at={miller:'i',sanchez:'d',russo:'d',viejo:'d'}[k]}
 return HE}
// una persona, con los pies en (0,0). u = en qué parte del paso va (0 a 1) · vol = si van volteadas las piernas · a = qué tanto camina (0 parado, 1 andando) · va = para qué lado
function uno(x,k,Z,u,vol,a,va){const o=Z[k],M=MODO[k],H=o.piso,s=sen(PI*u)*a,al=o.at==='i'?-1:1,lado=(vol?-1:1)*al,       // lado = de qué lado queda la pierna que se levanta
  sube=-H*.021*M.br*s,cad=H-o.or;
 // las piernas nunca se ven más arriba de la orilla del saco
 x.save();x.beginPath();x.rect(-H,-cad+sube-H*.014,H*2,H*1.4);x.clip();
 for(const n of [o.at,o.at==='i'?'d':'i']){const q=o[n],atras=n===o.at;x.save();if(vol)x.scale(-1,1);
  if(atras){const lev=H*.062*s,en=1-.05*s;x.translate(0,-lev+sube*.4);x.scale(1,en)}                      // la de atrás: se levanta y se encoge tantito
  else{const es=1-sube/cad;x.scale(1,es)}                                                                // la que apoya: el pie quieto y la cadera sube
  x.drawImage(q.c,q.x,q.y,q.w,q.h);x.restore()}
 x.restore();
 x.save();x.translate(-lado*H*.011*s,sube);x.translate(0,-cad);x.rotate((-lado*M.bal*s+va*2.2*a)*PI/180);x.translate(0,cad);x.drawImage(o.c.c,o.c.x,o.c.y,o.c.w,o.c.h);x.restore()}
let TMP=null;
function pinta(x,o){if(!IM)return false;const em=o.em,k=o.k||1,Z=piezas(em*k),L=LUG[o.q.length]||LUG[4],an=o.t!=null,a=an?(o.a==null?1:o.a):0,G=o.q.map((n,i)=>({n,x:(L[i]||0)*em*k,y:ADEL[n]*em*k})).filter(g=>Z[g.n]);
 const w=Math.ceil(4.4*em*k),h=Math.ceil(6.6*em*k),bx=w/2,by=h-em*k*.75;if(!TMP)TMP=document.createElement('canvas');
 G.forEach(g=>{const M=MODO[g.n],t=(o.t||0)+M.pasa*a,u=an?t-Math.floor(t):0,vol=an&&Math.floor(t)%2===1,s=an?sen(PI*u)*a:0;
  // sombra en el suelo
  x.save();x.translate(g.x,g.y);const R=em*k*.95*(1-.06*s),gr=x.createRadialGradient(0,0,0,0,0,R);gr.addColorStop(0,'rgba(24,16,6,.62)');gr.addColorStop(.55,'rgba(24,16,6,.34)');gr.addColorStop(1,'rgba(24,16,6,0)');x.scale(1.12,.34);x.fillStyle=gr;x.fillRect(-R,-R,R*2,R*2);x.restore();
  if(TMP.width!==w||TMP.height!==h){TMP.width=w;TMP.height=h}const c=TMP.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,w,h);c.setTransform(1,0,0,1,bx,by);c.imageSmoothingQuality='high';uno(c,g.n,Z,u,vol,a,o.va||0);
  // una orillita clara, para que no se pierdan sobre las nubes ni sobre lo dibujado
  x.save();if(!o.sin){x.shadowColor='rgba(246,236,210,.95)';x.shadowBlur=em*k*.16;x.drawImage(TMP,g.x-bx,g.y-by);x.shadowBlur=em*k*.42;x.shadowColor='rgba(246,236,210,.6)'}x.drawImage(TMP,g.x-bx,g.y-by);x.restore()});
 return true}
return {carga,pinta,get listo(){return !!IM},ancho:n=>[0,2.6,4.6,7.2,9.4][Math.min(4,n)]||0,P,MODO,LUG,PASO:2.35}})();
