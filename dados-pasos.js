// COMBATE CON DADOS · los enemigos dan pasos al avanzar (v0.99.207, Raúl, 29-dic 21:20: «Si» a los puntos 10 y 11 de la auditoría de animaciones).
// Antes la carta se resbalaba hacia ti. Ahora camina: se ladea sobre una esquina y luego sobre la otra, sube, baja y levanta tierra, y cada quien a su modo (QUIEN y AN). Solo es dibujo y sonido: a dónde llega y qué pasa ahí lo sigue diciendo dados.js.
// El camino lo sigue haciendo la transición de la carta (dados.css); aquí nada más se le cambia el ritmo, para que avance por pasos. El bamboleo va en translate/rotate/scale, aparte del transform de la carta. La tierra, en el lienzo de los momentos (DMOM._).
// DPASO.anda(o) → null (Mammon, o se pidió menos movimiento: se desliza como antes) o {ms, fin: cuándo ya llegó} · DPASO.de(nombre, ficha) → su modo de andar · DPASO.va(carta) → si viene caminando
// o: {nom, f: su ficha, e: su carta, capa, em, vel, sigue: todavía le falta otra fila, so(nombre,tono,volumen), tiembla(fuerza,ms)}
const DPASO=(()=>{if(typeof DMOM==='undefined'||!DMOM||!DMOM._.con||typeof DSALTO==='undefined')return null;
const {lienzo,nube,brota,baja1,OK,quieto}=DMOM._,{cl,L,sal,ent,io,reb,entre}=DSALTO._,PI=Math.PI,sen=Math.sin,az=(a,b)=>a+Math.random()*(b-a),RAP=v=>v<=1?1:v<=2?1.8:2.4;
// los pasos son pedacitos de lo que ya estaba grabado en sfx/dados.mp3: las botas en el lodo (fila) y en las tablas (relevo), y el que se arrastra (oculta)
if(typeof DSON!=='undefined'&&DSON.T.fila&&!DSON.T.paso){const T=DSON.T,c=(k,i,a,b)=>[T[k][i][0]+a,T[k][i][0]+b];T.paso=[c('fila',0,.025,.2),c('fila',1,.015,.15),c('fila',2,.03,.19),c('relevo',0,0,.1),c('relevo',0,.31,.42),c('relevo',0,.68,.78)];T.rastra=[c('oculta',0,.05,.5)]}
// ================= CÓMO ANDA CADA QUIEN =================
// ms por fila · P: pasos [empieza, planta (en partes de 1), hasta dónde del camino, cuánto se ladea (grados), cuánto sube (em), qué tan fuerte cae] · c: curva de cada tramo · q: cuánto se aplasta al caer
const AN={
cojo:{ms:720,c:io,q:.035,P:[[0,.42,.6,6.5,.45,1],[.47,.95,1,-3.6,.14,.6,'r']]},                              // el paso bueno y la pata que se le queda
marcha:{ms:640,c:io,q:.03,t:1.06,P:[[0,.45,.5,4,.36,.9],[.5,.95,1,-4,.36,.9]]},                             // derechito, como si siguiera formado
pesa:{ms:960,c:z=>Math.pow(z,1.7),q:.07,P:[[0,.43,.5,5,.62,2.2],[.51,.94,1,-5,.62,2.4]]},                   // sube despacio y cae de golpe
corre:{ms:450,c:z=>z,q:.03,t:1.15,P:[[0,.29,.34,5.5,.5,.6],[.33,.62,.68,-5.5,.5,.6],[.66,.95,1,4.5,.42,.8]]},
galopa:{ms:500,c:io,q:.07,g:1,t:1.3,P:[[0,.46,.52,3.5,1.05,.8],[.5,.95,1,-3.5,.9,.8]]},                     // dos saltos; caen las de adelante y luego las de atrás
trota:{ms:700,c:z=>z,q:.03,t:.86,P:[[0,.23,.26,3,.3,.9],[.25,.47,.5,-2.6,.24,.9],[.5,.72,.76,3,.3,.9],[.74,.95,1,-2.6,.24,1]]},
gatea:{ms:600,c:z=>z,q:.02,t:1.2,P:[[0,.21,.26,5,.2,.45],[.24,.46,.52,-5,.2,.45],[.49,.7,.77,5,.2,.45],[.73,.95,1,-5,.2,.5]]},
rastra:{ms:1000,c:sal,q:0,a:1,P:[[0,.42,.55,-4.5,0,.8,'j'],[.5,.94,1,4,0,.8,'j']]},                          // jala, descansa y vuelve a jalar
carga:{ms:820,c:io,q:.04,P:[[0,.42,.55,5.5,.4,1.3],[.48,.95,1,-4,.14,.8,'r']]},                              // lo mismo que el cojo, con algo a rastras
hinca:{ms:780,c:io,q:.03,P:[[0,.29,.34,4.5,.18,.6,'r'],[.34,.62,.67,-4.5,.18,.6],[.66,.95,1,4,.18,.6,'r']]},  // de rodillas
enjambre:{ms:640,c:io,q:0,h:1,t:1.35,P:[[0,.95,1,0,0,.35]]},                                                // muchos pies a la vez
zancos:{ms:880,c:z=>io(z),q:.02,k:1,P:[[0,.45,.5,9,1.25,1.5],[.5,.95,1,-9,1.25,1.5]]},
brinca:{ms:760,c:z=>z,q:.13,P:[[0,.44,.5,-7,1.35,1],[.5,.94,1,7,1.35,1]]},
flota:{ms:820,c:io,q:0,v:1,P:[[0,1,1,0,0,0]]}
};
const QUIEN={};const van=(k,...L)=>L.forEach(n=>QUIEN[n]=k);
van('marcha','Sargento infectado','Oficial infectado','Corneta','Centinela','Monaguillo','Pagador','Usurero','El Trapichero','Furriel infectado','Adiestrador','Francotirador infectado','La Sirena','El Sacristán','El Notario','El Tamborilero','El Sastre');
van('pesa','Bruto','Experimento fugado','Artillero blindado','Portaescudos infectado','Centinela ciego','Madre de ratas','El Carnicero','Remendado chico','Los Gemelos','El Impenitente','La Comadrona','El Coro','El Huésped');
van('corre','Corredor','Comando infectado','Paracaidista infectado','Emboscador','Carroñero','Cortacables','Ladrón de botas','El Pánico');
van('rastra','Rezagado','Desmembrado','Portador','Tanquista infectado','La Barricada');van('carga','Camillero infectado','Enterrador','Penitente','Saqueador infectado');
van('galopa','Perro infectado');van('trota','Mula de carga');van('gatea','Cavador','El Trapero');van('hinca','Aullador');van('enjambre','Ratas de trinchera','La Marea');van('zancos','El Zancudo','Abaddon');van('brinca','El Payaso');
van('flota','El Susurrador','Azazel','Legión','La Entidad');van('nada','Mammon');   // Mammon se queda como estaba: sus manos van por su cuenta
const de=(n,f)=>QUIEN[n]||(!f?'cojo':f.vel<=3?'rastra':f.vel>=12?'corre':/grande/.test(f.tipo||'')?'pesa':'cojo');
// cuánto lleva del camino en u (0 a 1)
const camino=(M,u)=>{let p=0;for(const [a,b,q] of M.P){if(u<a)return p;if(u<b)return L(p,q,M.c((u-a)/(b-a)));p=q}return 1};
// cómo va la carta en u: [x, y, giro, ancho, alto]. lado = con qué pie empieza · w,h el tamaño de su carta
function pose(M,u,lado,w,h,em,fa){let x=0,y=0,g=0,sx=1,sy=1;
 if(M.v){const k=sen(u*PI);return [sen(u*PI*2+fa)*em*.22*k,-em*(.55+.2*sen(u*PI*3+fa))*k,sen(u*PI*2+fa)*2.4*k,1,1]}
 if(M.h){const k=Math.min(1,u*7,(1-u)*7);return [sen(u*61+fa)*em*.11*k,-Math.abs(sen(u*47))*em*.13*k,(sen(u*53+fa)*1.5+sen(u*9)*1.2)*k,1,1]}
 M.P.forEach(([a,b,,l,al],i)=>{const z=(u-a)/(b-a);if(z>0&&z<1){
   if(M.a){const j=Math.exp(-z*3.4)*Math.min(1,z*9),d=sen(Math.min(1,z*1.25)*PI);g=lado*l*d;y=em*.1*d;sx=1-.03*j;sy=1+.055*j;x=lado*em*.18*d*(i%2?-1:1);return}
   const c=M.c===io?z:Math.pow(z,.8),s=sen(PI*c);g=lado*l*sen(PI*Math.pow(z,.85));
   // se apoya en la esquina que se queda: la carta sube lo que haga falta para no enterrarse
   y=-al*em*s-Math.abs(sen(g*PI/180))*w*.5;x=lado*Math.sign(l)*em*.16*s;if(M.g||M.q>.1){sx=1-.045*s;sy=1+.06*s}}
  // al plantar se aplasta tantito y se compone
  const t=(u-b)/.085;if(M.q&&t>=0&&t<1.6){const r=Math.exp(-t*2.1)*Math.cos(t*3.3);sx+=M.q*.7*r;sy-=M.q*r}});
 return [x,y,g,sx,sy]}
// lo que levanta cada paso, en la esquina que cae
function planta(o,M,i,lado,D,j){const e=o.e;if(!e.isConnected||!o.capa.isConnected)return;const [,,,l,,f,ex]=M.P[i],r=e.getBoundingClientRect(),c=o.capa.getBoundingClientRect(),s=lado*Math.sign(l||1),em=o.em,B=r.bottom-c.top-em*.12,X=s>0?.12:.88,q=Math.sqrt(f),T=M.t||1;lienzo(o.capa,o.vel);
 // el polvo sale para afuera por el lado de ese pie; al que se arrastra se le junta en toda la orilla
 const W=r.width,X0=r.left-c.left,k=ex==='j'?[[.05,-1],[.95,1]]:M.g?[[.1,-1],[.9,1]]:M.h?[[.06,-1],[.5,0],[.94,1]]:[[X,s>0?-1:1]];
 if(OK.polvo)k.forEach(([v,d])=>nube('polvo',X0+W*v+d*em*.35,B+em*.1,{em,n:Math.max(2,Math.round(1.2+q*1.3)),an:d<0?-PI*.93:d>0?-PI*.07:-PI/2,ab:d?.5:1.6,v:(d?2.3:1)*q,w:1.75*q,o:.72,up:.55,ms:560,z:26}));
 k.forEach(([v,d])=>brota(X0+W*v+d*em*.2,B,{em,n:Math.max(1,Math.round((1.5+f*2.4)/Math.sqrt(k.length))),k:TI,v:6*q+3,w:.42*q+.16,G:46,ms:430,z:27,an:-PI/2+d*.55,ab:1.7,dx:.4,pi:B+em*.45}));
 if(j)return;log.push([o.nom,i,Math.round(performance.now()),Math.round(D)]);if(log.length>120)log.shift();
 if(M.a||ex==='r')o.so('rastra',(M.a?.92:1.12)*az(.95,1.06),M.a?.95:.5);if(M.a)return o.nom==='La Barricada'&&o.so('sacos',.72,.6);
 if(M.k)return o.so('mam-hueso-'+(1+Math.floor(Math.random()*4)),1.12*az(.95,1.06),.5);
 if(f>=2){o.so('sacos',.7*az(.95,1.05),1);o.so('paso',.72,.8);return o.tiembla(.17+.05*(f-2),130)}
 if(M.h){for(let j=0;j<5;j++)setTimeout(()=>o.so('paso',T*az(.9,1.2),.24),j*D*.13);return}
 o.so('paso',T*az(.93,1.07),Math.min(.85,.34+.3*f));if(M.g)setTimeout(()=>o.so('paso',T*1.12*az(.95,1.05),.4),55*D/500);if(M.q>.1)o.so('g-cuerpo',1.25,.35)}
const TI=['t1','t4','t6','t9'],log=[],VA=new WeakMap(),va=e=>{const a=VA.get(e);return !!a&&a.playState==='running'};let van1=0;   // cuántos vienen caminando ahorita: si son varios, cada quien suena menos
function anda(o){const m=de(o.nom,o.f),M=AN[m];if(!M||quieto()||!o.e||!o.capa||!o.e.animate||!o.e.getAnimations)return null;baja1('polvo');TI.forEach(baja1);
 const D=M.ms*(o.sigue?.86:1)/RAP(o.vel||1),lado=Math.random()<.5?-1:1,fa=az(0,6),w=o.e.offsetWidth,h=o.e.offsetHeight,E='linear('+Array.from({length:33},(_,i)=>camino(M,i/32).toFixed(4)).join(',')+')';let hay=0;
 for(const a of o.e.getAnimations())if(/^(left|top|width|height)$/.test(a.transitionProperty||'')){hay=1;try{a.effect.updateTiming({duration:D,easing:E})}catch(x){try{a.effect.updateTiming({duration:D,easing:'cubic-bezier(.4,.1,.25,1)'})}catch(y){}}}
 if(!hay)return null;
 let A=null;const n=M.h?46:Math.round(D/22),V=VA.get(o.e);if(V)try{V.cancel()}catch(x){}
 try{A=o.e.animate(Array.from({length:n+1},(_,i)=>{const [x,y,g,sx,sy]=i===n?[0,0,0,1,1]:pose(M,i/n,lado,w,h,o.em,fa);return {translate:`${x.toFixed(2)}px ${y.toFixed(2)}px`,rotate:g.toFixed(2)+'deg',scale:sx.toFixed(4)+' '+sy.toFixed(4),transformOrigin:'50% 100%'}}),{duration:D});VA.set(o.e,A)}catch(x){return null}
 M.P.forEach(([,b],i)=>{if(!M.v)setTimeout(()=>{try{planta(o,M,i,lado,D)}catch(x){console.error('paso',x)}},(M.h?.1:M.a?M.P[i][0]+.05:b)*D);if(M.a)[.17,.29].forEach(q=>setTimeout(()=>{try{planta(o,M,i,lado,D,1)}catch(x){}},(M.P[i][0]+q)*D));if(M.h&&!i)[.36,.62,.88].forEach(q=>setTimeout(()=>{try{planta(o,M,i,lado,D,1)}catch(x){}},q*D))});
 van1++;setTimeout(()=>van1--,D);const so0=o.so;o.so=(n,r,v)=>so0(n,r,v/Math.sqrt(Math.max(1,van1*.7)));
 // ya llegó cuando la carta de veras acabó de moverse (el reloj del navegador puede ir atrasado); por si nunca avisa, un tope
 return {m,ms:D,fin:new Promise(r=>{const k=setTimeout(r,D*1.5),y=()=>{clearTimeout(k);r()};A.finished?A.finished.then(y,y):(clearTimeout(k),setTimeout(r,D))})}}
return {anda,va,de,AN,QUIEN,log,_:{camino,pose},get van(){return van1}}})();
