// COMBATE CON DADOS · EVENTOS RÁPIDOS (v0.99.129, 24-dic, Raúl: «quita los quick events en los eventos, nomás hay que dejarlos con los bosses, minibosses y élites; agrégalos a la beta 2 para calarlos»).
// Cuando un élite, un minijefe o un jefe lanza una habilidad fuerte, en vez de tirar el d20 para librarla la juegas tú:
//   le atinas = todos la libran (mitad de daño y sin el castigo) · fallas = les entra completa. Uno por ronda como mucho; el golpe que sueltan al llegar a la mitad siempre trae el suyo.
// Son 8 juegos (JG). MAPA dice cuál le toca a cada habilidad. Se apagan con el mismo botón de Reflejos del juego (localStorage horda1944_reflejos).
// Perillas: NIV = [élite, minijefe, jefe] de cada juego · c.w = más ancho si los que reciben son buenos en ese atributo (5 % por punto) · PRI = la primera vez de cada juego va más lento.
const DREF=(()=>{
const RK='horda1944_reflejos',VK='nmd1944_refl_visto',PRI=1.15;
// la dificultad (d: 0 fácil, 1 normal, 2 difícil) manda en la velocidad (v0.99.132, Raúl: «si un jugador le pone en difícil los quick event tienen que ser más rápidos»). VEL = tiempo, VEN = ancho de la ventana, SUA = cuánto le toca a cada juego (1 completo, 0 nada)
const VEL=[1,.84,.64],VEN=[1.1,1,.88],SUA={zafa:.5,puntos:.7,trilero:.7,quieto:0};
const on=()=>{try{return localStorage.getItem(RK)!=='0'}catch(e){return true}},cambia=()=>{try{localStorage.setItem(RK,on()?'0':'1')}catch(e){}};
// enemigo>habilidad=juego/lo suyo. aro/cuántos · esquiva/hacia dónde (h lados, v arriba o abajo, u salta, d agáchate, x cualquiera)/cuántas · puntos/qué te avienta/cuántos · quieto/imagen/carnada · trilero · ritmo/cuántos · zafa · aguanta
const TX=`Bruto>Barrida=esquiva/u|Lanza un escombro=puntos/piedra/3
Paracaidista infectado>Cae encima=esquiva/h
Comando infectado>Garrote por la espalda=zafa
Sargento infectado>Grito de instrucción=quieto/ojo/¡SALUDA!
Experimento fugado>Desgarrar=zafa
Oficial infectado>Sentencia=aro|Los fusilo a todos=esquiva/d
Centinela ciego>Barre con la lanza=esquiva/v
Madre de ratas>Alfombra de ratas=puntos/rata/4|Se le trepan todas=zafa
Usurero>Interés=aguanta|Embargo=trilero
Francotirador infectado>Te tiene en la mira=quieto/mira/¡CORRE!|Bala explosiva=esquiva/h
El Obús>Obús de mortero=aro|Fósforo blanco=puntos/brasa/4
La Barricada>Se te viene encima=zafa|Brazos del montón=puntos/mano/4
La Marea>Pasa por encima=aguanta|Los arrastra=zafa
El Carnicero>A la tabla=aro
El Susurrador>Le habla al oído=quieto/oido/¡CONTESTA!|Todos lo escuchan=ritmo
La Sirena>Ven conmigo=ritmo|Beso helado=aguanta
El Pánico>Todos a correr=puntos/ojo/5|Te aplasta el corazón=ritmo
El Sacristán>Réquiem=ritmo|Entiérrenlo=zafa
El Trapero>Al costal=zafa|Lluvia de trapos=puntos/trapo/5
Los Gemelos>Los dos a la vez=aro/2|Se cambian de lugar=trilero
El Zancudo>Pisotón=esquiva/h/2|Lo ensarta=aro
El Payaso>Carcajada=ritmo|Flor de ácido=esquiva/x|Truco de magia=trilero
El Impenitente>Arrodíllense=zafa|No me arrepiento=aguanta
El Notario>Cláusula final=aro/3|Firma aquí=quieto/firma/FIRMA AQUÍ|Embargo de armas=trilero
La Comadrona>Parto de sangre=aguanta|Canción de cuna=ritmo
El Coro>Nota sostenida=aguanta|Canon=ritmo|Silencio=quieto/boca/¡CANTA!
El Sastre>Costura=puntos/aguja/6|Le toma medidas=quieto/ojo/¡MUÉVETE!|Le cose los ojos=esquiva/x/3
El Tamborilero>Paso de carga=ritmo|A mi ritmo=ritmo/6
El Huésped>Se mete en ti=zafa|Todas las caras=trilero
Mammon>Onda del cobro=aro|Se cobra solo=zafa|Lo que más quieres=trilero
Abaddon>Plaga=aguanta|Se lo lleva la nube=puntos/langosta/6
Azazel>La hora=ritmo|Se te acabó el tiempo=aro|Ayer te vi morir=quieto/ojo/¡CORRE!
Legión>Somos muchos=puntos/cara/6|Uno de los nuestros=trilero
La Entidad>El otro lado=esquiva/x/4|Te enseña la puerta=quieto/ojo/¡ENTRA!|Se rompe el aire=aro/3`;
const MAPA={};TX.split('\n').forEach(l=>{const [n,r]=l.split('>');r.split('|').forEach(q=>{const [h,j]=q.split('='),[k,...p]=j.split('/');MAPA[n+'|'+h]={k,p}})});
const de=(n,h)=>MAPA[n+'|'+h.n]||null;
const esp=ms=>new Promise(r=>setTimeout(r,ms)),az=(a,b)=>a+Math.random()*(b-a),el=L=>L[Math.floor(Math.random()*L.length)];
const lim=(v,a,b)=>Math.max(a,Math.min(b,v)),son=(k,v,t)=>{try{DSON.son(k,v,t)}catch(e){}},sfx=(k,t,v)=>{try{const a=HORDA.sfx(k,null,t);if(v&&a&&'volume' in a)a.volume=v}catch(e){}};
// lo que dice cada juego: [orden, con qué se juega en la compu, cómo se llama en la ficha]
const TXT={aro:['¡TOCA CUANDO SE CIERRE!','clic o ESPACIO','toca a tiempo'],esquiva:['¡DESLIZA!','flechas, o arrastra','esquiva'],zafa:['¡ZÁFATE! TOCA RÁPIDO','clic o ESPACIO, muchas veces','záfate'],aguanta:['MANTÉN Y SUELTA EN LO VERDE','clic o ESPACIO','aguanta'],puntos:['¡DALE A TODOS!','clic en cada uno','dale a todos'],ritmo:['¡TOCA AL RITMO!','clic o ESPACIO','al ritmo'],quieto:['¡NO TOQUES NADA!','ni el teclado','no te muevas'],trilero:['¡NO LO PIERDAS!','clic, o 1, 2 y 3','no lo pierdas']};
const MANO='<svg class="qH" viewBox="0 0 52 66" aria-hidden="true"><path d="M23 4c3.4 0 5.6 2.3 5.6 5.6V28l12.2 3.6c4.6 1.4 6.8 4.6 5.8 9.4l-3 14c-1 4.4-4.2 7-8.8 7H23c-3.4 0-5.8-1.2-7.8-4L4.4 43c-2.4-3.6 1.4-8 5.6-5.6l7.4 4.2V9.6C17.4 6.300 19.600 4 23 4z" fill="#f6eeda" stroke="#15110b" stroke-width="4" stroke-linejoin="round"/><path d="M28 30v9M35 32v8M41 35v6" stroke="#15110b" stroke-width="3" stroke-linecap="round" fill="none"/></svg>';
const FLE='<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 6L92 50H68V94H32V50H8z" fill="#ffd36a" stroke="#15110b" stroke-width="7" stroke-linejoin="round"/><path d="M50 19L74 44H60V86" fill="none" stroke="#fff6da" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".75"/></svg>';
// lo que te avientan: dibujos con la misma tinta del juego, o las imágenes que ya hay
const tin='stroke="#0f0b08" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"',svg=(v,s)=>`<svg viewBox="${v}" aria-hidden="true">${tD`${s}`}</svg>`,im=(f,x)=>`<img src="${f}" alt="" ${x||''}>`;
const COSA={piedra:()=>im('fx/fx-tierra-'+el([7,8,9])+'.webp'),mano:()=>im('mam-garra.webp','style="transform:rotate(-90deg)"'),ojo:()=>im('fx/cz/est-expuesto.webp'),brasa:()=>im('fx/fx-bola.webp'),
 aguja:()=>svg('0 0 100 100',`<path d="M14 88L74 20c5-6 14 1 9 8L18 90z" fill="#dfe3e6" ${tin}/><path d="M70 28l7-7" stroke="#0f0b08" stroke-width="4"/><path d="M80 20c14-14 18 8 6 16s-20 24-6 34" fill="none" stroke="#a3180c" stroke-width="5" stroke-linecap="round"/>`),
 langosta:()=>svg('0 0 120 100',`<path d="M30 40C44 12 86 10 104 30 88 34 66 40 52 50z" fill="#c9c08a" ${tin}/><path d="M26 58c0-14 16-20 34-18s40 10 50 20c-14 8-34 12-54 12S26 70 26 58z" fill="#6f7a35" ${tin}/><path d="M58 70L44 92M74 70l8 22M78 60l22-24 10 34" fill="none" ${tin}/>${tD`<circle cx="26" cy="54" r="15" fill="#8a9542" ${tin}/><circle cx="21" cy="50" r="5" fill="#ff5a2a" stroke="#0f0b08" stroke-width="3"/>`}<path d="M18 40C10 28 6 20 4 8M30 39c-2-12 0-20 4-30" fill="none" ${tin}/>`),
 rata:()=>svg('0 0 120 100',`<path d="M88 66c22 2 26 18 10 26" fill="none" stroke="#0f0b08" stroke-width="11" stroke-linecap="round"/><path d="M88 66c22 2 26 18 10 26" fill="none" stroke="#a9746a" stroke-width="5" stroke-linecap="round"/><path d="M10 62c4-16 20-24 34-26 22-6 48 6 50 26 0 14-14 20-34 20H34c-12 0-20-6-24-20z" fill="#5b4a3f" ${tin}/>${tD`<circle cx="40" cy="34" r="11" fill="#a9746a" ${tin}/><circle cx="26" cy="55" r="4.500" fill="#ff4a2a"/>`}<path d="M10 62l-6 4M30 82v8M46 82v8M74 80v9" fill="none" ${tin}/><path d="M14 68l6 8 5-7 5 7 5-8" fill="#fff6da" stroke="#0f0b08" stroke-width="3"/>`),
 trapo:()=>svg('0 0 100 100',`<path d="M16 20l22 8 18-12 14 12 20-6-8 26 10 18-22 4-4 20-18-12-22 12 2-24-16-12 12-12z" fill="#8c7a5c" ${tin}/><path d="M34 40l30 24M58 30L38 66" stroke="#0f0b08" stroke-width="4" stroke-linecap="round"/><path d="M60 58l14 6" stroke="#a3180c" stroke-width="7" stroke-linecap="round"/>`),
 cara:()=>svg('0 0 100 120',`<path d="M50 6c26 0 36 20 34 46-2 30-16 62-34 62S18 82 16 52C14 26 24 6 50 6z" fill="#d8d3c8" ${tin}/><path d="M26 50c4-8 14-8 18 0-4 8-14 8-18 0zM56 50c4-8 14-8 18 0-4 8-14 8-18 0z" fill="#0f0b08"/><path d="M38 84c4-10 20-10 24 0-4 14-20 14-24 0z" fill="#0f0b08"/><path d="M50 52l-5 16h9" fill="none" stroke="#8d867a" stroke-width="4"/>`)};
const QUI={ojo:'fx/cz/est-expuesto.webp',mira:'fx/cz/est-va-por-ti.webp',oido:'fx/cz/est-no-oye.webp',boca:'fx/cz/est-callado.webp',firma:'fx/cz/est-nombres.webp'};
const cartita=(u,c)=>`<div class="qR ${c||''}">${tD`<i style="background-image:url(${u.img})"></i><b>${u.n}</b>`}</div>`,grupo=L=>`<div class="qG g${Math.min(6,L.length)}">${tD`${L.map(u=>cartita(u)).join('')}`}</div>`;
const late=(t0,L)=>L.map(d=>({t:t0+d,ya:0})),suenaL=(L,t)=>L.forEach((q,i)=>{if(!q.ya&&t>=q.t){q.ya=1;if(t-q.t<120)sfx('mam-latido',.94+i*.07)}});

// ================= los 8 juegos =================
// cada uno recibe su mesa (J, con el 0,0 al centro y todo en em) y c = {t: 0 élite · 1 minijefe · 2 jefe, w ancho de la ventana, f lentitud, L los que reciben, p lo suyo}; regresa lo que hace en cada cuadro y con cada toque. Se acaba llamando a fin(1 o 0)
const JG={
// el aro se cierra sobre ellos: toca cuando llega
aro(J,c,fin){const n=+c.p[0]||1,D0=[1500,1300,1150][c.t]*c.f,an=[245,220,195][c.t]*c.w,ta=[140,120,100][c.t]*c.w;J.innerHTML=`${tD`${grupo(c.L)}<i class="aB"></i><i class="aA"></i>${n>1?`<div class="qP">${tD`${'<s></s>'.repeat(n)}`}</div>`:''}`}`;
 const A=J.querySelector('.aA'),B=J.querySelector('.aB'),P=J.querySelectorAll('.qP s');let i=0,t0=0,d=D0,hit=0,L=[];const pon=(t,q)=>{t0=t+q;d=D0*Math.pow(.86,i);hit=0;L=late(t0+d,d>1150?[-900,-600,-300]:[-600,-300]);A.className='aA';B.className='aB'};
 return {ini:t=>pon(t,0),tick(t){const u=(t-t0)/d,tc=t0+d;if(!hit){A.style.opacity=u<0?0:Math.min(1,u*5);A.style.transform=`scale(${u<1?3-2*Math.max(0,u):Math.max(.86,1-(u-1)*.9)})`;suenaL(L,t);const y=t>=tc-an&&t<=tc+ta;A.classList.toggle('ya',y);B.classList.toggle('ya',y);if(t>tc+ta){hit=1;A.classList.add('no');B.classList.add('no');if(P[i])P[i].className='n';fin(0)}}},
  down(t){if(hit||t<t0)return;const tc=t0+d,ok=t>=tc-an&&t<=tc+ta;hit=1;[A,B].forEach(e=>{e.classList.remove('ya');e.classList.add(ok?'si':'no')});if(P[i])P[i].className=ok?'s':'n';if(!ok)return fin(0,tD('MUY PRONTO'));son('g-para',.8,1+i*.08);if(++i>=n)return fin(1);pon(t,240)},auto:t=>t>=t0+d-20}},
// el golpe viene de un lado: hazte para el otro
esquiva(J,c,fin){const Q={h:['l','r'],v:['u','d'],u:['u'],d:['d'],x:['l','r','u','d']}[c.p[0]||'h'],n=+c.p[1]||1,T=[1300,1120,980][c.t]*c.w*c.f*(n>2?.92:1),NOM={l:tD('¡A LA IZQUIERDA!'),r:tD('¡A LA DERECHA!'),u:tD('¡SALTA!'),d:tD('¡AGÁCHATE!')},GI={l:-90,r:90,u:0,d:180},V={l:[-1,0],r:[1,0],u:[0,-1],d:[0,1]};
 J.innerHTML=`<div class="eP"></div>${tD`${grupo(c.L)}`}<div class="eF">${tD`${FLE}`}</div>${tD`${n>1?`<div class="qP">${tD`${'<s></s>'.repeat(n)}`}</div>`:''}`}`;const F=J.querySelector('.eF'),Z=J.querySelector('.eP'),G=J.querySelector('.qG'),P=J.querySelectorAll('.qP s');let i=0,k='',t0=0,vivo=0,p0=null,ult='';
 const pon=t=>{do k=el(Q);while(Q.length>2&&k===ult);ult=k;t0=t;vivo=1;p0=null;F.className='eF';void F.offsetWidth;F.className='eF on '+k;F.style.setProperty('--g',GI[k]+'deg');c.di(NOM[k]);Z.className='eP on '+k;son('alza',.9,1.2)};
 const cae=ok=>{const [x,y]=V[k];son(ok?'g-aire':'g-golpe',1);const e=document.createElement('i');e.className='eT '+k;J.append(e);setTimeout(()=>e.remove(),420);if(ok)G.animate([{transform:'none'},{transform:`translate(${x*9}em,${y*5}em) scale(${y>0?.78:1})`,offset:.3},{transform:'none'}],{duration:480,easing:'ease-out'})};
 const va=(q,t)=>{if(!vivo)return;vivo=0;const ok=q===k;F.className='eF '+k+' '+(ok?'si':'no');Z.className='eP';if(P[i])P[i].className=ok?'s':'n';cae(ok);if(!ok)return fin(0,q?tD('PARA EL OTRO LADO'):tD('TARDE'));if(++i>=n)return fin(1);J.sig=t+330};
 return {ini:pon,tick(t){if(J.sig&&t>=J.sig){J.sig=0;pon(t)}if(vivo){const u=(t-t0)/T;Z.style.setProperty('--u',lim(u,0,1));if(u>1)va('',t)}},down(t,x,y){p0=x==null?null:{x,y}},
  move(t,x,y,U){if(!p0||!vivo)return;const a=x-p0.x,b=y-p0.y;if(Math.hypot(a,b)>U*1.9){p0=null;va(Math.abs(a)>Math.abs(b)?a>0?'r':'l':b>0?'d':'u',t)}},up(t,x,y,U){if(!p0||!vivo)return;p0=null;const r=J.getBoundingClientRect(),a=(x-r.left)/innerWidth,b=(y-r.top)/innerHeight;if(Math.hypot(a*innerWidth,b*innerHeight)>U*5)va(Math.abs(a)>Math.abs(b)?a>0?'r':'l':b>0?'d':'u',t)},
  dir:(t,q)=>va(q,t),get k(){return vivo?k:''}}},
// lo agarraron: tócale rápido para zafarlo
zafa(J,c,fin){const pu=[.092,.085,.08][c.t]*c.w,ca=[.16,.18,.2][c.t],T=[3700,3600,3500][c.t]*c.f;J.innerHTML=`${tD`${grupo(c.L)}`}<img class="zM i" src="mam-garra.webp" alt=""><img class="zM d" src="mam-garra.webp" alt=""><div class="zB"><i></i></div>`;const G=J.querySelector('.qG'),I=J.querySelector('.zM.i'),R=J.querySelector('.zM.d'),B=J.querySelector('.zB i');let m=.34,t0=0,ta=0,sa=0,ya=0,n=0;
 return {ini(t){t0=ta=t;son('e-atora',.9)},tick(t){const dt=(t-ta)/1000;ta=t;if(ya)return;m-=ca*dt*(1+(t-t0)/T*.5);sa*=Math.pow(.02,dt);const x=3.4+lim(m,0,1)*5.5+sa*1.6,j=(1-m)*.22+sa*.35;I.style.transform=`translate(${-x}em,${Math.sin(t*.03)*j}em) scaleX(-1) rotate(${-6+sa*8}deg)`;R.style.transform=`translate(${x}em,${Math.cos(t*.027)*j}em) rotate(${-6+sa*8}deg)`;G.style.transform=`translate(${(Math.random()-.5)*j*2}em,${(Math.random()-.5)*j}em) scale(${.86+m*.2},${1.02-m*.02})`;B.style.width=100*lim(m,0,1)+'%';B.className=m<.25?'p':m>.75?'b':'';
   if(m<=0||t-t0>T){ya=1;son('g-hueso',1);return fin(0)}},down(t){if(ya)return;m+=pu;sa=1;n++;son('g-cuerpo',.35+m*.4,.9+m*.7);if(m>=1){ya=1;[[I,-1],[R,1]].forEach(([e,s])=>e.animate([{opacity:1},{transform:`translate(${s*26}em,-6em) rotate(${s*60}deg)`,opacity:0}],{duration:380,fill:'forwards',easing:'ease-out'}));son('g-hueso',.9,1.2);fin(1)}}}},
// aguanta: deja apretado, se va llenando, y suelta dentro de lo verde
aguanta(J,c,fin){const T=[2100,1850,1650][c.t]*c.f,an=[.21,.18,.155][c.t]*c.w,a=az(.6,.94-an),q=x=>Math.round(x*270);J.innerHTML=`<div class="gA" style="--a:${q(a)}deg;--b:${q(a+an)}deg"><i class="gF"></i><i class="gV"></i><i class="gN"></i></div>${tD`${grupo(c.L)}`}<div class="gE">${tD`MANTÉN`}</div>`;const E=J.querySelector('.gA'),X=J.querySelector('.gE'),G=J.querySelector('.qG');let t0=0,h=0,p=0,ya=0,lt=0;
 return {ini(t){t0=t},tick(t){if(ya)return;if(!h){if(t-t0>2000*c.f){ya=1;return fin(0,tD('TARDE'))}return}p=Math.pow((t-h)/T,1.45);E.style.setProperty('--p',q(Math.min(1,p))+'deg');const v=p>=a&&p<=a+an;E.classList.toggle('ya',v);X.textContent=v?tD('¡SUELTA!'):tD('AGUANTA…');X.className='gE'+(v?' ya':'');const j=p*.35;G.style.transform=`translate(${(Math.random()-.5)*j}em,${(Math.random()-.5)*j}em) scale(${1+p*.08})`;if(t-lt>520-p*300){lt=t;sfx('mam-latido',.9+p*.35)}if(p>a+an+.02){ya=1;E.classList.add('no');return fin(0,tD('TE PASASTE'))}},
  down(t){if(!h&&!ya)h=t},up(t){if(!h||ya)return;ya=1;p=Math.pow((t-h)/T,1.45);const ok=p>=a-.012&&p<=a+an+.02;E.classList.add(ok?'si':'no');X.textContent='';fin(ok?1:0,ok?'':tD('MUY PRONTO'))},auto:()=>p>=a+an*.45}},
// te avientan cosas: dale a cada una antes de que llegue
puntos(J,c,fin){const n=+c.p[1]||4,mk=COSA[c.p[0]]||COSA.piedra,vi=[1650,1480,1330][c.t]*c.w*c.f,cd=[430,380,335][c.t]*c.f,de=n>=5?1:0;J.innerHTML='<div class="pF"></div>';const H=[[-17,-4],[-9,5],[1,-6],[11,3],[19,-4],[-21,5],[21,6],[-3,3],[8,-7],[-12,-7]].sort(()=>Math.random()-.5),O=[];let t0=0,ya=0,fa=0,bi=0;
 const nace=(i,t)=>{const e=document.createElement('div');e.className='pO';e.innerHTML=`<i class="pA"></i><div class="pI" style="--r:${az(-25,25)|0}deg">${tD`${mk()}`}</div>`;J.append(e);O.push({e,x:H[i][0]+az(-1.2,1.2),y:H[i][1]+az(-.8,.8),t,v:1});son('g-aire',.4,1.2)};
 return {ini:t=>t0=t,tick(t){if(ya)return;if(O.length<n&&t>=t0+O.length*cd)nace(O.length,t);O.forEach(o=>{if(!o.v)return;const u=(t-o.t)/vi,w=1-Math.pow(1-lim(u,0,1),2.2);o.e.style.transform=`translate(${o.x*w}em,${-3+(o.y+3)*w}em) scale(${.22+.95*w})`;o.e.firstChild.style.transform=`scale(${1.55-.6*lim(u,0,1)})`;o.e.classList.toggle('pr',u>.72);if(u>=1){o.v=0;fa++;o.e.classList.add('no');son('g-golpe',.8);setTimeout(()=>o.e.remove(),260);if(fa>de){ya=1;return fin(0)}}});if(!ya&&O.length===n&&O.every(o=>!o.v)){ya=1;fin(1)}},
  down(t,x,y,U){if(ya||x==null)return;const r=J.getBoundingClientRect();let b=null,bd=U*4.6;O.forEach(o=>{if(!o.v)return;const k=o.e.getBoundingClientRect(),d=Math.hypot(k.left+k.width/2-x,k.top+k.height/2-y);if(d<bd){bd=d;b=o}});if(!b)return;b.v=0;bi++;b.e.classList.add('si');son('g-para',.55,1+bi*.06);setTimeout(()=>b.e.remove(),300)},get O(){return O.filter(o=>o.v)}}},
// varios latidos seguidos: toca cada uno en su momento. Tocar a lo loco no sirve: el que tocas a destiempo se pierde
ritmo(J,c,fin){const n=+c.p[0]||[4,5,5][c.t],iv=[640,580,530][c.t]*c.f,v=[180,162,148][c.t]*c.w,N=Array.from({length:n},(_,i)=>i);J.innerHTML=`<div class="rL">${tD`${N.map(()=>'<div class="rO"><i class="rB"></i><i class="rA"></i><b></b></div>').join('')}`}</div>`;const O=[...J.querySelectorAll('.rO')],S=N.map(()=>0),aj=n>4?az(0,1)<.5?0:1:0,T=N.map(i=>iv*2+i*iv+(aj&&i>=n-2?-(i-n+3)*iv*.22:0));let t0=0,ya=0,ma=0,L=N.map(()=>0);
 const pon=(i,ok)=>{S[i]=ok?1:-1;O[i].classList.add(ok?'si':'no');if(!ok&&++ma>1&&!ya){ya=1;return fin(0,tD('PERDIÓ EL RITMO'))}if(!ya&&S.every(q=>q)){ya=1;fin(1)}};
 return {ini:t=>t0=t,tick(t){if(ya)return;N.forEach(i=>{const d=t0+T[i]-t,a=O[i].children[1];a.style.opacity=S[i]?0:lim((iv*1.25-d)/(iv*.3),0,1);a.style.transform=`scale(${1+Math.max(-.08,d/iv)*.95})`;O[i].classList.toggle('ya',!S[i]&&Math.abs(d)<=v);if(!L[i]&&d<=0){L[i]=1;sfx('mam-latido',i===n-1?1.12:1);son('g-cuerpo',.35,.8)}if(!S[i]&&d<-v)pon(i,0)})},
  down(t){if(ya)return;const i=S.indexOf(0);if(i<0)return;const d=t-t0-T[i];if(d<-iv*.95)return;pon(i,Math.abs(d)<=v)},get sig(){const i=S.indexOf(0);return i<0?1e12:t0+T[i]}}},
// te está viendo: no toques nada, aunque te lo pida
quieto(J,c,fin){const T=[2500,2900,3300][c.t],f=QUI[c.p[0]]||QUI.ojo,car=c.p[1]||tD('¡TOCA!'),oj=(c.p[0]||'ojo')==='ojo';J.innerHTML=`<div class="oL"></div><img class="oO ${oj?'':'fi'}" src="${f}" alt="">${tD`${grupo(c.L)}`}<div class="oB"><i></i></div>`;const O=J.querySelector('.oO'),B=J.querySelector('.oB i'),L=J.querySelector('.oL');let t0=0,ya=0,ce=[.16,.5,.78].map(u=>u*T),x=0,xb=0,tx=0;
 const cebo=()=>{const e=document.createElement('div');e.className='oC';e.innerHTML=`${tD`<i></i><b>${car}</b>`}`;e.style.left=az(-17,17)+'em';e.style.top=az(-9,1)+'em';J.append(e);son('alza',1,1.3);setTimeout(()=>e.remove(),720)};
 return {ini:t=>t0=t,tick(t){if(ya)return;const d=t-t0;while(ce.length&&d>=ce[0]){ce.shift();cebo()}if(t>tx){tx=t+az(380,760);xb=az(-9,9)}x+=(xb-x)*.13;const pa=oj&&Math.sin(d*.0021)>.985?.08:1;O.style.transform=`translateX(${x}em) scaleY(${pa})`;L.style.transform=`translateX(${x*1.4}em) rotate(${-x*1.4}deg)`;B.style.width=100*(1-d/T)+'%';if(d>=T){ya=1;fin(1)}},down(t){if(ya||t-t0<260)return;ya=1;O.classList.add('no');son('g-psi',.9);fin(0,tD('TE VIO MOVERTE'))},key(t){this.down(t)},auto:()=>false}},
// lo esconden entre tres cartas y las revuelven: ¿dónde quedó?
trilero(J,c,fin){const n=[4,5,6][c.t],ms=[400,345,300][c.t]*c.f,X=[-13,0,13],u=el(c.L);J.innerHTML=X.map(()=>`<div class="tC"><div class="tV">${tD`<i class="tR"></i>${cartita(u,'tF')}`}</div></div>`).join('');const K=[...J.querySelectorAll('.tC')],pos=[0,1,2];let bu=Math.floor(Math.random()*3),t0=0,fa='ve',i=0,a=0,b=0,ta=0,ya=0,te=0;const m=(k,x,y,s)=>K[k].style.transform=`translate(${x}em,${y}em) scale(${s||1})`;K.forEach((e,k)=>{e.classList.toggle('es',k===bu);m(k,X[k],0)});
 const elige=(p,t)=>{if(fa!=='di'||ya)return;ya=1;const k=pos.indexOf(p);K[k].classList.add('ab');son('robar',.9);setTimeout(()=>K[bu].classList.add('ab'),k===bu?0:380);fin(k===bu?1:0,k===bu?'':tD('NO ERA AHÍ'))};
 return {quien:u,ini(t){t0=t;K[bu].classList.add('ab')},tick(t){if(fa==='ve'){if(t-t0>850*c.f){fa='ta';ta=t;K[bu].classList.remove('ab');son('robar',.8)}return}if(fa==='ta'){if(t-ta<330)return;fa='mu';sig(t)}
   if(fa==='mu'){const w=lim((t-ta)/ms,0,1),e=w<.5?2*w*w:1-Math.pow(-2*w+2,2)/2,ar=Math.sin(e*Math.PI);m(a,X[pos[a]]+(X[pos[b]]-X[pos[a]])*e,-ar*3.6,1+ar*.06);m(b,X[pos[b]]+(X[pos[a]]-X[pos[b]])*e,ar*3.6,1-ar*.06);K[a].style.zIndex=3;K[b].style.zIndex=1;if(w>=1){[pos[a],pos[b]]=[pos[b],pos[a]];if(++i>=n){fa='di';te=t;J.classList.add('di');J.dispatchEvent(new CustomEvent('pregunta'))}else sig(t)}}
   if(fa==='di'&&!ya&&t-te>3600*c.f){ya=1;K[bu].classList.add('ab');fin(0,tD('TARDE'))}
   function sig(q){ta=q;const P=[[0,1],[1,2],[0,2]].filter(([p,z])=>!(pos.indexOf(p)===a&&pos.indexOf(z)===b||pos.indexOf(p)===b&&pos.indexOf(z)===a)||!i),[p,z]=el(P);a=pos.indexOf(p);b=pos.indexOf(z);son('fila',.45,1.1)}},
  down(t,x){if(x==null)return;const r=J.getBoundingClientRect(),U=parseFloat(getComputedStyle(J).fontSize),q=(x-r.left)/U;if(Math.abs(q)<21)elige(q<-6.5?0:q>6.5?2:1,t)},num:(t,q)=>elige(q,t),get ok(){return fa==='di'?pos[bu]:-1}}}};

// ================= la escena =================
const DE={golpe:'g',filo:'g',mordida:'g',expl:'f',fuego:'f','ácido':'v',veneno:'v','psíquico':'p','necrótico':'n','frío':'h',trueno:'f',sangre:'g'},INV={l:'r',r:'l',u:'d',d:'u'},FL={ArrowLeft:'l',ArrowRight:'r',ArrowUp:'u',ArrowDown:'d',a:'l',d:'r',w:'u',s:'d'};
const visto=()=>{try{return JSON.parse(localStorage.getItem(VK)||'{}')||{}}catch(e){return {}}};
let act=null,bot=null;const hist=[];
// o = {raiz, nom, img, t (0 élite · 1 minijefe · 2 jefe), h (la habilidad), q ({k,p} del MAPA), L (los que reciben: n, img, at)}; regresa 1 si la libran y 0 si les entra
async function juega(o){const q=o.q,h=o.h,vi=visto(),pri=!vi[q.k],at=Math.max(0,['FUE','DES','CON','INT','SAB','CAR'].indexOf(h.at)),mo=o.L.reduce((s,u)=>s+Math.floor((u.at[at]-10)/2),0)/o.L.length,df=o.d==null?1:o.d,sv=Math.pow(VEL[df],SUA[q.k]==null?1:SUA[q.k]),c={t:o.t,w:(1+.05*mo)*VEN[df],f:(pri?PRI:1)*sv,L:o.L,p:q.p||[],di:t=>{const b=e.querySelector('.qI b');b.textContent=t;b.animate([{transform:'scale(1.4)'},{transform:'none'}],{duration:200,easing:'ease-out'})}},[ord,tec]=TXT[q.k];
 const e=document.createElement('div');e.className=`ddQ j-${q.k} d-${DE[h.t]||'g'}`;e.innerHTML=`<div class="qF">${tD`<i style="background-image:url(${o.img})"></i>`}</div><div class="qN"></div><div class="qT">${tD`<small>${o.nom}</small><b>${h.n}</b>`}</div><div class="qJ"></div><div class="qI">${tD`${MANO}<span><b>${ord}</b><small>${tec}</small></span>`}</div>`;o.raiz.append(e);
 const J=e.querySelector('.qJ'),I=e.querySelector('.qI'),U=()=>parseFloat(getComputedStyle(e).fontSize)||10;let ok=null,por='',g=null,vivo=0,raf=0,sale;const termina=new Promise(r=>sale=r);
 g=JG[q.k](J,c,(r,m)=>{if(ok!=null)return;ok=r;por=m||'';vivo=0;sale()});if(q.k==='trilero'){I.querySelector('b').textContent=tD`¡NO PIERDAS A ${g.quien.n.toUpperCase()}!`;J.addEventListener('pregunta',()=>{I.querySelector('b').textContent=tD('¿DÓNDE QUEDÓ?');I.classList.add('pu')})}
 // todo toque es del evento: nada llega a la mesa mientras dura
 const T=['pointerdown','pointermove','pointerup','pointercancel','mousedown','mouseup','touchstart','touchmove','touchend','click','dblclick','contextmenu','keydown','keyup'];let kd={};const oye=ev=>{if(!e.isConnected)return;const k=ev.key,tk=ev.type[0]==='k';if(tk&&!FL[k]&&!FL[(k||'').toLowerCase()]&&!/^( |Enter|Spacebar|[123])$/.test(k)&&q.k!=='quieto')return;if(tk&&(ev.ctrlKey||ev.metaKey||/^F\d/.test(k)))return;ev.stopImmediatePropagation();if(ev.cancelable)ev.preventDefault();if(!vivo)return;const n=performance.now(),t=ev.timeStamp>n-120&&ev.timeStamp<=n?ev.timeStamp:n;
  if(ev.type==='pointerdown'&&ev.button>0)return;if(ev.type==='pointerdown')g.down&&g.down(t,ev.clientX,ev.clientY,U());else if(ev.type==='pointermove')g.move&&g.move(t,ev.clientX,ev.clientY,U());else if(ev.type==='pointerup'||ev.type==='pointercancel')g.up&&g.up(t,ev.clientX,ev.clientY,U());
  else if(ev.type==='keydown'){if(kd[k])return;kd[k]=1;const f=FL[k]||FL[k.toLowerCase()];if(g.key)g.key(t);else if(g.dir){if(f)g.dir(t,f)}else if(g.num&&/[123]/.test(k))g.num(t,+k-1);else if(/^( |Enter|Spacebar)$/.test(k)&&g.down)g.down(t,null,null,U())}else if(ev.type==='keyup'){kd[k]=0;if(/^( |Enter|Spacebar)$/.test(k)&&g.up&&!g.dir)g.up(t,null,null,U())}};
 T.forEach(k=>addEventListener(k,oye,{capture:true,passive:false}));act={o,g,e,c,q};son('tiembla',.9,.8);const lee=pri?1500:(o.prueba?900:820)*Math.sqrt(VEL[df]);e.classList.add('lee');await esp(lee);e.classList.remove('lee');e.classList.add('va');
 if(e.isConnected){const t0=performance.now();vivo=1;g.ini(t0);const paso=()=>{if(ok!=null||!e.isConnected){if(ok==null){ok=0;sale()}return}const t=performance.now();g.tick(t);if(bot&&ok==null)bot(g,t,q,U());raf=requestAnimationFrame(paso)};raf=requestAnimationFrame(paso);await termina;cancelAnimationFrame(raf)}
 vi[q.k]=1;try{localStorage.setItem(VK,JSON.stringify(vi))}catch(x){}hist.push([o.nom,h.n,q.k,ok]);if(hist.length>60)hist.shift();
 // el fallo se siente: el jefe se viene encima. Si la libran, se hace para atrás
 const uno=o.L.length===1,s=document.createElement('div');e.classList.add(ok?'bien':'mal');s.className='qZ '+(ok?'si':'no');s.innerHTML=`${tD`<b>${ok?uno?tD('¡LA LIBRÓ!'):tD('¡LA LIBRARON!'):uno?tD('¡LE ENTRÓ!'):tD('¡LES ENTRÓ!')}</b><small>${ok?h.d?tD`mitad de daño${h.ef.length?tD(', sin castigo'):''}`:uno?tD('no le pasa nada'):tD('no les pasa nada'):por?por.toLowerCase():tD('completo')}</small>`}`;await esp(ok?120:60);e.append(s);try{DSON.sale(ok?'si':'no')}catch(x){}if(!ok)son('g-hueso',.8);await esp(o.prueba?1050:ok?760:820);e.classList.add('fue');await esp(200);T.forEach(k=>removeEventListener(k,oye,{capture:true}));e.remove();act=null;return ok}
// para la ficha: a qué se juega
const nombre=q=>TXT[q.k][2];
// ya lo vio una vez (la primera va más lento). Con algo en p, lo apunta
const vio=(k,p)=>{const v=visto();if(p){v[k]=1;try{localStorage.setItem(VK,JSON.stringify(v))}catch(e){}}return !!v[k]};
return {on,cambia,vio,de,juega,nombre,MAPA,JG,TXT,INV,hist,get act(){return act},set bot(f){bot=f}}})();
