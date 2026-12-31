// COMBATE CON DADOS · los letreros salen uno después del otro y el globo se quita del golpe (v0.99.206, Raúl, 29-dic 16:45: «dale» a los puntos 7 y 8 de la auditoría de animaciones).
// Antes la tirada, el daño y el estado salían juntos en el mismo lugar y no se leía nada. Ahora cada carta tiene dos renglones suyos: arriba el NÚMERO (o el resultado: FALLA, ¡PARRY!…), que sale en cuanto pega y nadie lo tapa;
// abajo lo demás, de uno en uno y en el orden en que pasó. Solo es cómo se ve: nadie espera a los letreros.
// DLET.pon(o) → true si lo pone · o: {id, t:texto, c:color, raiz, vel, em, donde:()=>rectángulo de su carta o null} · zonas() dónde hay letreros · limpia()
// DLET.lugar(o) → {x,y} para el globo: lejos del golpe, de los letreros y de las caras · o: {w,h, r:carta del que habla, cara:{x,y}, obs:[{r,p}], W,H, em, ya:{x,y} donde ya estaba (para que no brinque de un lado a otro)}
const DLET=(()=>{
const COL={},RAP=v=>v<=1?1:v<=2?1.4:1.8,ya=()=>performance.now();let RQ=0;
// un número de vida, con su apellido si lo trae («−11 LE DUELE», «+9 SUERO»). «−2 CA», «+1 CARTA» o «+1d4» no son vida: van abajo
const NUM=/^([−+]\d+)(?: (?!CA\b|CARTA|BALA|PARA |DADO|A LA |AC\b|CARD|ROUND|TO |DICE|DIE\b|ON |FREE|·)(.+))?$/,RES=/^(FALLA|¡LO PARA!|¡PARRY!|LA FOTO|MÁSCARA: NADA|MISS|PARRIED!|PARRY!|THE PHOTO|MASK: NOTHING)$/;
const VIDA={n:1150,r:1000,t:t=>Math.min(1350,820+t.length*22)},MIN={n:290,t:q=>q>2?320:q>1?400:480},SALE=190;
function mide(k){const r=k.o.donde();if(r&&r.width)k.r={l:r.left,t:r.top,w:r.width,h:r.height};const q=k.r;if(!q)return;const s=q.l+'|'+q.t+'|'+q.w+'|'+q.h;if(s===k.s)return;k.s=s;k.e.style.transform=`translate(${q.l.toFixed(1)}px,${q.t.toFixed(1)}px)`;k.e.style.width=q.w.toFixed(1)+'px';k.e.style.height=q.h.toFixed(1)+'px';k.e.style.setProperty('--w',q.w.toFixed(1)+'px');k.e.style.setProperty('--c',Math.max(.8,Math.min(1.1,q.w/(6.1*k.o.em))).toFixed(3))}
function paso(){RQ=0;let n=0;for(const id in COL){const k=COL[id];if(!k.e.isConnected){borra(k);continue}mide(k);n++}if(n)RQ=requestAnimationFrame(paso)}
function borra(k){for(const c of['n','t'])clearTimeout(k[c].tm);k.e.remove();if(COL[k.id]===k)delete COL[k.id]}
function columna(o){let k=COL[o.id];if(k&&!k.e.isConnected){borra(k);k=null}if(!k){const e=document.createElement('div');e.className='ddLt '+(o.id[0]==='u'?'u':'z');e.dataset.de=o.id;e.innerHTML='<div class="n"></div><div class="t"></div>';k=COL[o.id]={id:o.id,e,o,s:'',r:null,n:{q:[],c:null,e:e.firstChild},t:{q:[],c:null,e:e.lastChild}};o.raiz.append(e)}k.o=o;mide(k);if(!RQ)RQ=requestAnimationFrame(paso);return k}
const V=k=>RAP(k.o.vel||1);
function muestra(k,c,i){const L=k[c],b=document.createElement('div');b.className='i '+(i.c||'')+(i.r?' r':'');b.style.setProperty('--v',V(k));
 if(c==='n'){const x=document.createElement('b');x.textContent=i.n;b.append(x);if(i.a)i.a.split(' · ').forEach(s=>{const a=document.createElement('small');a.textContent=s;b.append(a)})}else i.t.split(' · ').forEach(s=>{const x=document.createElement('span');x.textContent=s;b.append(x)});
 L.e.append(b);L.c={i,b,t:ya()};
 // si no cabe entre las cartas de al lado se hace un poco más chico, nunca se encima
 if(k.r){const cabe=Math.min(k.r.w*1.14,innerWidth-8),w=b.offsetWidth;if(w>cabe)b.style.fontSize=Math.max(.62,cabe/w).toFixed(3)+'em';const m=b.offsetWidth/2,x=k.r.l+k.r.w/2;b.style.left=x-m<4?(4+m-x).toFixed(1)+'px':x+m>innerWidth-4?(innerWidth-4-m-x).toFixed(1)+'px':'0'}
 toca(k,c)}
function toca(k,c){const L=k[c];if(!L.c)return;clearTimeout(L.tm);const i=L.c.i,d=(L.q.length?(c==='n'?MIN.n:MIN.t(L.q.length)):c==='n'?i.r?VIDA.r:VIDA.n+(i.c==='cri'?250:0):VIDA.t(i.t))/V(k);L.tm=setTimeout(()=>quita(k,c),Math.max(0,d-(ya()-L.c.t)))}
function quita(k,c){const L=k[c],a=L.c;if(a){a.b.classList.add('va');setTimeout(()=>{a.b.remove();if(!k.n.c&&!k.t.c&&!k.n.q.length&&!k.t.q.length&&!k.e.querySelector('.i'))borra(k)},SALE/V(k))}L.c=null;if(L.q.length)muestra(k,c,L.q.shift())}
const parte=(t,c)=>{t=String(t).trim();const m=NUM.exec(t);return m?{n:m[1],a:m[2]?m[2].replace(/^· /,''):'',c,t}:RES.test(t)||c==='par'?{n:t,a:'',c,t,r:1}:{t,c}};
function pon(o){if(!o.raiz||!o.raiz.isConnected)return false;const r=o.donde();if((!r||!r.width)&&!(COL[o.id]&&COL[o.id].r))return false;const k=columna(o),i=parte(o.t,o.c),c=i.n?'n':'t',L=k[c];if(L.c){L.q.push(i);toca(k,c)}else muestra(k,c,i);log.push([o.id,i.t,c,ya()]);if(log.length>200)log.shift();return true}
// ---- para que nadie tape: por carta, el pedazo que ocupan sus letreros (los dos renglones aunque ahorita solo haya uno: el otro casi siempre viene detrás)
const zonas=()=>Object.values(COL).filter(k=>k.r&&(k.n.c||k.t.c)).map(k=>({id:k.id,l:k.r.l-k.r.w*.05,t:k.r.t+k.r.h*.06,r:k.r.l+k.r.w*1.05,b:k.r.t+k.r.h*.92}));
// ================= EL GLOBO =================
const cruza=(a,b)=>Math.max(0,Math.min(a.r,b.r)-Math.max(a.l,b.l))*Math.max(0,Math.min(a.b,b.b)-Math.max(a.t,b.t));
function lugar(o){const {w,h,r,cara,W,H,em}=o,rw=r.right-r.left,rh=r.bottom-r.top,cx=(r.left+r.right)/2,C=[],m=8;
 // arriba de su cabeza, corrido a un lado o al otro · a un lado de su carta · abajo
 for(const f of[-1.02,-.86,-.72,-.5,-.28,-.14,.02])C.push([cx+w*f,r.top+rh*.04-h,Math.abs(f+.5)*.1]);
 for(const s of[-1,1])for(const f of[-.62,-.2,.18])C.push([s<0?r.left-w*.985:r.right-w*.015,r.top+rh*f-h*.25,.16]);
 for(const f of[-.8,-.5,-.2])C.push([cx+w*f,r.bottom-rh*.24,.5]);
 let me=null;for(const [x0,y0,g] of C){const x=Math.max(m,Math.min(W-w-m,x0)),y=Math.max(m,Math.min(H-h-m,y0)),c={l:x,t:y,r:x+w,b:y+h},dx=Math.max(c.l-cara.x,0,cara.x-c.r),dy=Math.max(c.t-cara.y,0,cara.y-c.b);let p=g+Math.hypot(dx,dy)/(em*9)+(Math.abs(x-x0)+Math.abs(y-y0))/(em*14);if(!dx&&!dy)p+=3;if(o.ya)p+=Math.min(1.1,Math.hypot(x-o.ya.x,y-o.ya.y)/(em*13));for(const q of o.obs){const k=cruza(c,q.r)/Math.min(w*h,Math.max(1,(q.r.r-q.r.l)*(q.r.b-q.r.t)));p+=q.p*k+(q.p>=7&&k>.015?.6:0)}if(!me||p<me.p)me={x,y,p}}
 return me}
const limpia=()=>{for(const id in COL)borra(COL[id])},log=[];
return {pon,zonas,lugar,limpia,cruza,log,_:{COL,parte,NUM,RES,MIN,VIDA},get hay(){return Object.keys(COL).length}}})();
