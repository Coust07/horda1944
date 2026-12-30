// COMBATE CON DADOS · el fuego, la sangre y el veneno se ven en la carta (v0.99.206, Raúl, 29-dic 16:45: «dale» a los puntos 7 y 8 de la auditoría de animaciones).
// Antes, al empezar su turno el que ardía, sangraba o estaba envenenado perdía vida y salían tres letreros encimados. Ahora cada cosa se ve, una después de la otra, y el número sale cuando toca. Solo es dibujo y sonido: cuánto quita lo sigue diciendo dados.js.
// Pinta en el mismo lienzo de los momentos (dados-momentos.js, DMOM._). Dibujos: lenguas de fuego (fx/), sangre que escurre (fx/dsg/), vapor y gotas verdes (fx/salto/) y la burbuja y la gota suelta (fx/est/, /home/claude/estados/piezas.py).
// DEST.trae() baja lo suyo · tic(o) → null (no han bajado o se pidió menos movimiento: se ve como antes) o {pega: cuándo sale el número, resto(ul): cuánto falta para lo que sigue; ul = es lo último y ya se va a mover, se espera un poco más para que se alcance a ver}
// o: {k:'que'|'san'|'tox', n:hemorragia 1-3, donde:()=>rectángulo de su carta, libres:()=>[rectángulos que no se tapan: su vida y su escudo], fuera:()=>ya se está saliendo de su carta, suelto, capa, em, vel, so(nombre,tono,volumen)}
const DEST=(()=>{if(typeof DMOM==='undefined'||!DMOM||!DMOM._.con)return null;
const {lienzo,pon,esp,dib,con,chica,nube,brota,chisp,baja1,FI,IM,OK,quieto,nivel}=DMOM._,{cl,L,sal,ent,io,reb,entre}=DSALTO._,PI=Math.PI,sen=Math.sin,cos=Math.cos,az=(a,b)=>a+Math.random()*(b-a);
Object.assign(FI,{escurre:'fx/dsg/sng-escurre',labio:'fx/dsg/sng-labio',labio4:'fx/dsg/sng-labio-4',gotaS:'fx/est/gota-sangre',burb1:'fx/est/burbuja-1',burb2:'fx/est/burbuja-2',vapor:'fx/salto/acido-vapor',verde1:'fx/salto/acido-gotita-1',verde2:'fx/salto/acido-gotita-2'});
const IMS={que:['l1','l2','l3','humo'],san:['escurre','labio','labio4','gotaS','gota'],tox:['burb1','burb2','vapor','verde1','verde2']};
const trae=()=>{if(!quieto())for(const k in IMS)IMS[k].forEach(baja1)},sabe=k=>{const U=IMS[k];if(!U||quieto())return false;if(U.every(q=>OK[q]))return true;U.forEach(baja1);return false};
const RAP=v=>v<=1?1:v<=2?1.4:1.8;let R=null;   // dónde está el campo, para pasar de la pantalla al lienzo
const cj=r=>r&&{l:r.left-R.left,t:r.top-R.top,w:r.width,h:r.height,x:r.left-R.left+r.width/2,b:r.top-R.top+r.height};
// Mammon ya sin carta: su jaula es una bola (rcDe trae su radio R). suelo y techo: la orilla de abajo y de arriba en ese punto
const bola=r=>{const c=cj(r),q=r.R,y=c.t+c.h/2;return {l:c.x-q*.86,t:y-q*.97,w:q*1.72,h:q*1.9,x:c.x,b:y+q*.93,R:q,y}},orilla=(b,x,k)=>Math.sqrt(Math.max(0,b.R*b.R*k*k-(x-b.x)*(x-b.x))),suelo=(b,x)=>b.R?b.y+orilla(b,x,.95):b.b,techo=(b,x)=>b.R?b.y-orilla(b,x,.98):b.t;
// adentro de la carta y sin tapar su vida ni su escudo (esos huecos se quedan limpios) · ar y ab: cuánto se puede salir por arriba y por abajo
function marco(cx,o,b,ar,ab){const r=b.w*.05;cx.beginPath();if(b.R)cx.arc(b.x,b.y,b.R*.985,0,2*PI);else if(o.suelto)cx.rect(b.l,b.t,b.w,b.h);else if(cx.roundRect)cx.roundRect(b.l+b.w*.015,b.t+b.h*.012-ar,b.w*.97,b.h*.976+ar+ab,r);else cx.rect(b.l,b.t-ar,b.w,b.h+ar+ab);cx.clip();for(const q of o.libres?o.libres():[]){const v=cj(q);if(!v||v.w<3)continue;cx.beginPath();cx.rect(-1e4,-1e4,3e4,3e4);cx.arc(v.x,v.t+v.h/2,Math.max(v.w,v.h)*.5,0,2*PI);cx.clip('evenodd')}}
const enHueco=(o,x,y,m)=>(o.libres?o.libres():[]).some(q=>{const v=cj(q);return v&&Math.hypot(x-v.x,y-v.t-v.h/2)<Math.max(v.w,v.h)*.5+m});
const F={
// lenguas que suben desde la orilla de abajo, bailan y se consumen; pavesas para arriba
que(o,B,e,vi){const N=o.suelto?7:6,MS=860,T=Array.from({length:N},(_,i)=>({x:(i+.5)/N+az(-.05,.05),h:(.44+.28*sen((i+.5)/N*PI))*az(.84,1.12),f:az(0,6),s:Math.random()<.5?-1:1,d:az(0,90),k:i}));
 pon(t=>{const b=B(),a=vi()*Math.min(1,t/160)*(1-entre(t,520,MS));con(cx=>{marco(cx,o,b,0,0);const g=cx.createLinearGradient(0,b.b,0,b.t+b.h*.05);g.addColorStop(0,'rgba(255,128,26,.62)');g.addColorStop(.45,'rgba(236,84,14,.30)');g.addColorStop(1,'rgba(150,30,6,0)');cx.globalCompositeOperation='screen';cx.globalAlpha=a*(.82+.18*sen(t*.05));cx.fillStyle=g;cx.fillRect(b.l-b.w*.1,b.t,b.w*1.2,b.h*1.05)})},MS,{z:14});
 for(const at of[1,0])pon(t=>{const b=B();con(cx=>{marco(cx,o,b,b.h*.16,b.h*.03);T.forEach(q=>{if(q.k%2!==at)return;const u=t-q.d,cre=u<=0?0:reb(Math.min(1,u/210))*(1-entre(u,500,MS-110))*vi(),im=IM[['l3','l1','l2'][(q.k+Math.floor((t+q.f*40)/92))%3]];if(cre<=.02)return;const h=b.h*q.h*(at?1.12:.9)*cre*(1+.10*sen(t*.024+q.f)),w=h*im.naturalWidth/im.naturalHeight*(1.12+.1*sen(t*.017+q.f));const X=b.l+b.w*q.x;dib(im,X+sen(t*.013+q.f)*e*.14,Math.max(suelo(b,X-w*.36),suelo(b,X+w*.36))+e*.22,w,sen(t*.011+q.f)*.07,(at?.92:1)*vi(),.5,.99,q.s,1)})})},MS,{z:at?26:28});
 const b=B();for(let i=0;i<10;i++)pon(null,1,{dl:90+i*52}).fin.then(()=>{const c=B(),x=c.l+c.w*az(.12,.88),y=c.b-c.h*az(.1,.5);if(!enHueco(o,x,y,e*.3))chisp(x,y,{em:e,n:1,an:-PI/2,ab:.7,v:15,ms:420,c:i%3?'#ffb347':'#ffe7a6'})});
 pon(null,1,{dl:600}).fin.then(()=>{const c=B();nube('humo',c.x,c.t+c.h*.42,{em:e,n:3,an:-PI/2,ab:1.2,v:1.6,w:2.1,o:.34,up:2.2,ms:620,z:25})});
 o.so('e-arde',1,.8);return {pega:240,resto:300,al(){o.so('g-fuego',1.1,.5)}}},
// la sangre se le junta arriba y escurre; con hemorragia baja toda una cortina
san(o,B,e,vi){const n=Math.max(1,Math.min(3,o.n||1)),N=[4,5,6][n-1],MS=940,T=Array.from({length:N},(_,i)=>({x:(i+.5)/N+az(-.07,.07),l:i%2?az(.52,.86):az(.86,1.12),d:az(0,130),v:az(380,520),w:az(.95,1.35),s:Math.random()<.5?-1:1,ya:0}));
 pon(t=>{const b=B(),op=vi()*(1-entre(t,650,MS));con(cx=>{marco(cx,o,b,0,e*.55);
   // las gotas que bajan: cada una es el dibujo entero asomándose por arriba
   T.forEach(q=>{const u=t-q.d;if(u<=0)return;const z=cl(u/q.v),y=techo(b,b.l+b.w*q.x)+b.h*(.02+q.l*(z<.35?ent(z/.35)*.22:.22+.78*io((z-.35)/.65)))+b.h*.05*entre(t,640,MS),im=IM.escurre,w=e*1.15*q.w;dib(im,b.l+b.w*q.x,y,w,0,op,.5,1,q.s,1);
    if(!q.ya&&y>suelo(b,b.l+b.w*q.x)){q.ya=1;const X=b.l+b.w*q.x,Y=suelo(b,X),g=chica('gotaS',55),W=e*.42;pon(s=>{const k=s/1000;dib(g,X,Y+e*2*k+58*e*k*k/2,W,0,1-entre(s,250,330),.5,.9)},330,{z:27})}});
   const im=IM[n>1?'labio':'labio4'],w=b.w*(n>1?1.04:1.08),h=w*im.naturalHeight/im.naturalWidth*(n===3?1.12:1),ba=n>1?-h+h*io(cl(t/430))*(n===3?1:.8):-h+h*sal(cl(t/220));dib(im,b.x,b.t+b.h*(b.R?.07:.012)+ba,w,0,op,.5,0)})},MS,{z:27});
 pon(t=>{const b=B();con(cx=>{marco(cx,o,b,0,0);const g=cx.createLinearGradient(0,b.t,0,b.t+b.h*.75);g.addColorStop(0,'rgba(120,8,8,.55)');g.addColorStop(1,'rgba(120,8,8,0)');cx.globalAlpha=vi()*entre(t,0,160)*(1-entre(t,600,MS));cx.fillStyle=g;cx.fillRect(b.l-b.w*.1,b.t,b.w*1.2,b.h)})},MS,{z:14});
 o.so('e-sangra',1,.85);return {pega:270,resto:300}},
// burbujas que suben y truenan, y el vaho verde desde abajo
tox(o,B,e,vi){const MS=980,N=13,T=Array.from({length:N},(_,i)=>({x:az(.10,.90),r:az(.5,1.12)*(i%4===0?1.3:1),d:i*34+az(0,50),v:az(400,560),y:i%3===0?az(-.07,.05):az(.10,.55),f:az(0,6),k:i%2?'burb1':'burb2',ya:0}));
 pon(t=>{const b=B(),a=vi()*entre(t,0,200)*(1-entre(t,640,MS));con(cx=>{marco(cx,o,b,0,0);const g=cx.createLinearGradient(0,b.b,0,b.t+b.h*.04);g.addColorStop(0,'rgba(116,150,24,.72)');g.addColorStop(.5,'rgba(96,128,22,.42)');g.addColorStop(1,'rgba(70,96,18,.08)');cx.globalAlpha=a;cx.fillStyle=g;cx.fillRect(b.l-b.w*.1,b.t,b.w*1.2,b.h*1.05);
  const im=chica('vapor',256);for(let i=0;i<4;i++){const q=(i+.5)/4;dib(im,b.l+b.w*q+sen(t*.004+i*2)*e*.5,b.b-b.h*(.05+.20*entre(t,0,700)*(1+.25*(i%2))),b.w*.62,sen(t*.002+i)*.3,a*.5)}})},MS,{z:15});
 T.forEach(q=>pon(t=>{const b=B(),z=t/q.v,x=b.l+b.w*q.x+sen(t*.012+q.f)*e*.22*z,y=L(suelo(b,x)-e*.3,b.t+b.h*q.y,z*(.72+.28*z)),r=e*q.r*Math.min(1,.35+z*1.5)*(1+.05*sen(t*.03+q.f));if(z>=1||y<-e)return;con(cx=>{marco(cx,o,b,b.h*.2,0);dib(IM[q.k],x,y,r,sen(t*.006+q.f)*.35,.98*vi(),.5,.5,1+.05*sen(t*.035+q.f),1-.05*sen(t*.035+q.f))})},q.v,{z:28,dl:q.d}).fin.then(()=>{if(vi()<.5)return;const b=B(),x=b.l+b.w*q.x+sen(q.v*.012+q.f)*e*.22,y=b.t+b.h*q.y,r=e*q.r*.5;if(enHueco(o,x,y,r*1.5))return;
  // truena: el aro se rompe en pedacitos y salpica
  pon(t=>{const z=t/130;con(cx=>{cx.lineCap='round';for(const [c,l] of[['#14180a',.17],['#cfdc68',.08]]){cx.strokeStyle=c;cx.lineWidth=e*l*(1-.5*z);cx.globalAlpha=1-z*z;for(let i=0;i<6;i++){const g=i/6*2*PI+q.f;cx.beginPath();cx.arc(x,y,r*(1+.5*sal(z)),g,g+.5*(1-.6*z));cx.stroke()}}})},130,{z:29});
  brota(x,y,{em:e,n:q.r>.8?4:2,k:['verde1','verde2'],v:8,w:.62,G:34,ms:340,z:29,ab:3})}));
 o.so('g-veneno',1,.9);return {pega:270,resto:300}}};
let CT=0;   // mientras se ve, la franja que explica los estados del que tiene el turno se quita: tapaba justo su carta (dados.css, data-est)
const claro=(c,ms)=>{c.dataset.est=1;clearTimeout(CT);CT=setTimeout(()=>delete c.dataset.est,ms)};
function tic(o){if(!F[o.k]||!o.capa||!sabe(o.k))return null;lienzo(o.capa,o.vel);R=o.capa.getBoundingClientRect();const mi=r=>r.R?bola(r):cj(r);let u=o.donde();if(!u||!u.width)return null;u=mi(u);nivel(u.R?44:0);const c0=u;let mv=0;
 // si la carta ya se mueve (avanza o se sale a pegar) el dibujo se apaga rápido: no se queda flotando
 const B=()=>{const r=o.donde();if(r&&r.width)u=mi(r);if(!mv&&(!u.R&&Math.abs(u.l-c0.l)+Math.abs(u.t-c0.t)>o.em*.35||o.fuera&&o.fuera()))mv=performance.now();return u},vi=()=>mv?1-cl((performance.now()-mv)*RAP(o.vel)/130):1,q=F[o.k](o,B,o.em,vi),g={n:o.k,t0:performance.now()};log.push(g);if(log.length>40)log.shift();claro(o.capa,(q.pega+q.resto+330)/RAP(o.vel));
 return {pega:esp(q.pega).then(()=>{g.pega=performance.now()-g.t0;if(q.al)q.al()}),resto:ul=>esp(q.resto+(ul?230:0))}}
const log=[];
return {trae,sabe,tic,IMS,log}})();
