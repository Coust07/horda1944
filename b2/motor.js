// No Man's Door 1944 · Versión Baraja — MOTOR (sin pantalla; también corre en node para las simulaciones)
// Reglas: DISENO.md. Todo lo que pasa se anota en G.ev para que la pantalla lo anime en orden.
(function(raiz){
'use strict';
const VERSION='0.3.0-b2';

// ---------- SOLDADOS (8 familias: cada una tiene un veterano con nombre y un recluta) ----------
// fr: solo ataca desde el frente · dist: le pega a la fila de atrás · punt: le pega a cualquiera, incluso a Mammon
// area: su ataque le pega a toda la fila del blanco · prov: Provocar (los zombis tienen que pegarle a él)
const SOLD={
 kaminski:{n:'Kaminski',cl:'Tirador',fam:'tirador',img:'s-tirador',m:3,a:3,v:3,punt:1,oculto:1,son:'arma-kar98k',
  x:'<b>Puntería:</b> le dispara a cualquiera, incluso a Mammon. <b>Oculto:</b> los zombis no lo ven hasta que dispara.'},
 r_tirador:{n:'Novata Ruiz',cl:'Tiradora · recluta',fam:'tirador',rec:1,img:'r-tirador',m:2,a:3,v:2,dist:1,son:'arma-kar98k',
  x:'<b>A distancia:</b> le dispara a cualquier zombi, de cualquier fila.'},
 novak:{n:'Novak',cl:'Granadero',fam:'granadero',img:'s-granadero',m:3,a:2,v:4,dist:1,entra:2,son:'arma-garand',
  x:'<b>Al entrar:</b> 2 de explosión a todo el frente enemigo. <b>A distancia.</b>'},
 r_granadero:{n:'Recluta Hale',cl:'Granadera · recluta',fam:'granadero',rec:1,img:'r-granadero',m:2,a:1,v:3,dist:1,entra:1,son:'arma-garand',
  x:'<b>Al entrar:</b> 1 de explosión a todo el frente enemigo. <b>A distancia.</b>'},
 dupree:{n:'Dupree',cl:'Escopetero',fam:'escopetero',img:'s-escopetero',m:2,a:4,v:4,fr:1,corredera:1,son:'arma-escopeta',
  x:'<b>Solo frente.</b> <b>Corredera:</b> si mata, ataca otra vez (1 vez por turno).'},
 r_escopetero:{n:'Recluta Ibarra',cl:'Escopetera · recluta',fam:'escopetero',rec:1,img:'r-escopetero',m:1,a:3,v:2,fr:1,son:'arma-escopeta',
  x:'<b>Solo frente.</b>'},
 viejo:{n:'El Viejo',cl:'Zapador',fam:'zapador',img:'s-zapador',m:2,a:2,v:6,fr:1,bl:1,cuerpo:1,sacos:1,son:'golpe',
  x:'<b>Solo frente.</b> <b>Blindaje 1.</b> <b>Al entrar:</b> los de al lado ganan Blindaje 1. Pala: recibe contragolpe.'},
 r_zapador:{n:'Recluta Moss',cl:'Zapadora · recluta',fam:'zapador',rec:1,img:'r-zapador',m:2,a:1,v:4,fr:1,bl:1,cuerpo:1,son:'golpe',
  x:'<b>Solo frente.</b> <b>Blindaje 1.</b> Pala: recibe contragolpe.'},
 lujan:{n:'Luján',cl:'Camillero',fam:'camillero',img:'s-camillero',m:2,a:2,v:4,dist:1,cura:2,son:'arma-garand',
  x:'<b>Al final de tu turno</b> cura 2 al más herido (soldado o Sánchez). <b>A distancia.</b>'},
 r_camillero:{n:'Recluta Duval',cl:'Camillera · recluta',fam:'camillero',rec:1,img:'r-camillero',m:1,a:1,v:3,dist:1,cura:1,son:'arma-garand',
  x:'<b>Al final de tu turno</b> cura 1 al más herido. <b>A distancia.</b>'},
 ortega:{n:'Ortega',cl:'Ametrallador',fam:'ametrallador',img:'s-ametrallador',m:3,a:2,v:5,dist:1,area:1,supr:1,son:'arma-mg42',
  x:'<b>Ráfaga:</b> le pega a toda la fila del blanco, y los que hiere pegan 1 menos en su turno. <b>A distancia.</b>'},
 r_ametrallador:{n:'Recluta Kowal',cl:'Ametralladora · recluta',fam:'ametrallador',rec:1,img:'r-ametrallador',m:2,a:1,v:4,dist:1,area:1,son:'arma-mg42',
  x:'<b>Ráfaga:</b> le pega a toda la fila del blanco. <b>A distancia.</b>'},
 reyes:{n:'Reyes',cl:'Lanzallamas',fam:'lanzallamas',img:'s-lanzallamas',m:3,a:2,v:5,fr:1,area:1,quema:2,son:'arma-lanzallamas',
  x:'<b>Solo frente.</b> Quema toda la fila del blanco y la deja <b>ardiendo 2</b>.'},
 r_lanzallamas:{n:'Recluta Brand',cl:'Lanzallamas · recluta',fam:'lanzallamas',rec:1,img:'r-lanzallamas',m:2,a:1,v:4,fr:1,area:1,quema:1,son:'arma-lanzallamas',
  x:'<b>Solo frente.</b> Quema toda la fila del blanco y la deja <b>ardiendo 1</b>.'},
 miller:{n:'Thomas Miller',cl:'Señalero',fam:'senalero',img:'s-radio',m:2,a:2,v:4,bl:1,prov:1,son:'arma-bengala-1',
  x:'<b>Provocar:</b> los zombis tienen que pegarle a él. <b>Blindaje 1.</b>'},
 r_senalero:{n:'Recluta Sato',cl:'Señalera · recluta',fam:'senalero',rec:1,img:'r-senalero',m:1,a:2,v:3,prov:1,son:'arma-garand',
  x:'<b>Provocar:</b> los zombis tienen que pegarle a ella.'},
 raso:{n:'Recluta raso',cl:'Refuerzo',fam:'heroe',ficha:1,img:'r-trinchero',m:1,a:2,v:2,son:'arma-garand',x:'Llegó con la bengala. Sin habilidad.'}};

// ---------- CARTAS (familias + órdenes de Sánchez) ----------
// obj: 'zany' zombi cualquiera · 'zfila' tocas un zombi y le pega a toda su fila · 'zfr' zombi del frente · 's' tu soldado · 'sf' tu soldado del frente
//      'a' soldado o Sánchez · null sin blanco. objSi(G): el blanco puede cambiar si hay o no alguien de la familia en la mesa.
const CARTAS={
 // Tirador
 mira:{n:'Mira telescópica',fam:'tirador',img:'c-springfield',m:1,obj:'s',x:'Un soldado: +2 de ataque para siempre. Si es Tirador, +3.'},
 marcado:{n:'Blanco marcado',fam:'tirador',img:'c-kar98k',m:1,obj:'zany',x:'Un zombi (cualquier fila): el siguiente golpe que reciba hace +3. Con un <b>Tirador</b> en la mesa, robas 1.'},
 respira:{n:'Respira y dispara',fam:'tirador',img:'c-paciencia',m:2,objSi:G=>tiene(G,'tirador')?null:'zany',x:'Tus <b>Tiradores</b> se ocultan y pueden disparar otra vez este turno. Sin ninguno: 3 de daño a un zombi.'},
 // Granadero
 granada:{n:'Granada Mk 2',fam:'granadero',img:'c-granada',m:2,obj:'zfila',son:'arma-granada',x:'2 de explosión a toda una fila enemiga. Con un <b>Granadero</b> en la mesa, 3.'},
 bolsa:{n:'Bolsa extra',fam:'granadero',img:'c-reabastecimiento',m:1,x:'Tus <b>Granaderos</b> lanzan otra vez su granada de entrada. Sin ninguno: robas 1.'},
 metralla:{n:'Metralla',fam:'granadero',img:'c-doblecarga',m:4,son:'arma-granada',x:'1 de daño a todos los zombis y a Mammon. Con un <b>Granadero</b> en la mesa, 2.'},
 // Escopetero
 cartuchos:{n:'Cartuchos de postas',fam:'escopetero',img:'c-escopeta',m:1,obj:'s',x:'Un soldado: +2 de ataque este turno. Si es Escopetero, además puede atacar aunque acabe de llegar.'},
 quemarropa:{n:'A quemarropa',fam:'escopetero',img:'c-ithaca',m:2,obj:'zfr',son:'arma-escopeta',x:'5 de daño a un zombi del frente. Con un <b>Escopetero</b> en la mesa cuesta 1.'},
 brecha:{n:'¡Cubran la brecha!',fam:'escopetero',img:'c-carga-muro',m:2,obj:'sf',x:'Un soldado del frente: +3 de vida y Blindaje 1. Con un <b>Escopetero</b> en la mesa, también él gana Blindaje 1.'},
 // Zapador
 sacos:{n:'Sacos de arena',fam:'zapador',img:'c-sacos',m:1,obj:'s',x:'Un soldado: Blindaje +1 (máximo 2). Con un <b>Zapador</b> en la mesa, +2.'},
 alambre:{n:'Alambre de púas',fam:'zapador',img:'e-trampa',m:1,obj:'sf',x:'Un soldado del frente: cada zombi que le pegue recibe 2.'},
 mina:{n:'Mina',fam:'zapador',img:'c-zanja',m:2,x:'El próximo zombi que baje la horda recibe 5. Con un <b>Zapador</b> en la mesa, 7.'},
 // Camillero
 botiquin:{n:'Botiquín',fam:'camillero',img:'c-botiquin',m:1,obj:'a',x:'Cura 5 a un soldado o a Sánchez. Con un <b>Camillero</b> en la mesa, 7.'},
 morfina:{n:'Morfina',fam:'camillero',img:'c-suero-lazaro',m:2,obj:'s',x:'Un soldado: la próxima vez que vaya a caer, se queda en 1.'},
 camilla:{n:'Camilla',fam:'camillero',img:'c-recuperar',m:1,obj:'s',x:'Regresa a un soldado tuyo a tu mano, curado (pierde sus mejoras). Con un <b>Camillero</b> en la mesa, robas 1.'},
 // Ametrallador
 trazadoras:{n:'Trazadoras',fam:'ametrallador',img:'c-caja-municion',m:1,obj:'s',x:'Un soldado: +1 de ataque para siempre. Con un <b>Ametrallador</b> en la mesa, +2.'},
 supresion:{n:'Fuego de supresión',fam:'ametrallador',img:'c-mg42',m:2,obj:'zfila',son:'arma-mg42',x:'Toda una fila enemiga pega 1 menos en su turno. Con un <b>Ametrallador</b> en la mesa, además 1 de daño.'},
 cinta:{n:'Cinta de 250',fam:'ametrallador',img:'c-carguen',m:2,x:'Tus <b>Ametralladores</b> pueden volver a atacar este turno. Sin ninguno: 1 de daño a todo el frente enemigo.'},
 // Lanzallamas
 combustible:{n:'Combustible',fam:'lanzallamas',img:'c-combustible',m:1,x:'Tus <b>Lanzallamas</b>: +2 de ataque este turno. Sin ninguno: robas 1.'},
 reguero:{n:'Reguero de gasolina',fam:'lanzallamas',img:'c-reguero',m:2,obj:'zfila',x:'Toda una fila enemiga queda <b>ardiendo 2</b>. Con un <b>Lanzallamas</b> en la mesa, ardiendo 3.'},
 fosforo:{n:'Fósforo blanco',fam:'lanzallamas',img:'c-fosforo',m:3,obj:'zany',son:'arma-molotov',x:'3 de fuego a un zombi y queda <b>ardiendo 2</b>. Con un <b>Lanzallamas</b> en la mesa, 4.'},
 // Señalero
 bengalav:{n:'Bengala verde',fam:'senalero',img:'c-bengala',m:2,son:'arma-bengala-1',x:'Baja un <b>Recluta raso</b> (2/2) en un hueco libre. Con un <b>Señalero</b> en la mesa, 2.'},
 pedirfuego:{n:'Pedir fuego',fam:'senalero',img:'c-pedirfuego',m:3,obj:'zany',son:'arma-granada',x:'Artillería: 3 al zombi y 1 a los demás de su fila. Con un <b>Señalero</b> en la mesa, 4 y 2.'},
 bengalar:{n:'Bengala roja',fam:'senalero',img:'c-relevoguardia',m:1,obj:'s',son:'arma-bengala-1',x:'Un soldado gana <b>Provocar</b> y +2 de vida, para siempre.'},
 // Órdenes de Sánchez
 todos:{n:'¡Todos a una!',fam:'heroe',img:'c-avanzar',m:3,obj:'zany',x:'Todos tus soldados que puedan atacar a ese zombi lo atacan ya.'},
 aliento:{n:'Segundo aliento',fam:'heroe',img:'c-bencedrina',m:1,obj:'s',x:'Un soldado que ya atacó puede atacar otra vez.'},
 firmes:{n:'¡Firmes!',fam:'heroe',img:'c-atrincherarse',m:2,x:'Tus soldados del frente: Blindaje +1 hasta tu próximo turno.'},
 molotov:{n:'Bomba molotov',fam:'heroe',img:'c-molotov',m:2,obj:'zfila',son:'arma-molotov',x:'2 de fuego a toda una fila enemiga y la deja <b>ardiendo 1</b>.'},
 refuerzos:{n:'Pedir refuerzos',fam:'heroe',img:'c-garand',m:3,son:'z-silbato',x:'Bajan 2 <b>Reclutas rasos</b> (2/2) en huecos libres.'}};
const FAM_NOM={tirador:'Tirador',granadero:'Granadero',escopetero:'Escopetero',zapador:'Zapador',camillero:'Camillero',ametrallador:'Ametrallador',lanzallamas:'Lanzallamas',senalero:'Señalero',heroe:'Sánchez',horda:'Horda'};
const FAMS=['tirador','granadero','escopetero','zapador','camillero','ametrallador','lanzallamas','senalero'];
const VETERANO={tirador:'kaminski',granadero:'novak',escopetero:'dupree',zapador:'viejo',camillero:'lujan',ametrallador:'ortega',lanzallamas:'reyes',senalero:'miller'};
const PELOTON_REC=['tirador','granadero','escopetero','zapador','camillero'];
const ORDENES=['todos','aliento','firmes','molotov','refuerzos'];
const FAMILIA={tirador:['mira','marcado','respira'],granadero:['granada','bolsa','metralla'],escopetero:['cartuchos','quemarropa','brecha'],zapador:['sacos','alambre','mina'],
 camillero:['botiquin','morfina','camilla'],ametrallador:['trazadoras','supresion','cinta'],lanzallamas:['combustible','reguero','fosforo'],senalero:['bengalav','pedirfuego','bengalar']};

// ---------- ZOMBIS ----------
const ZOMB={
 rezagado:{n:'Rezagado',img:'z-rezagado',m:1,a:1,v:2,c:4,x:''},
 enfermera:{n:'Enfermera infectada',img:'z-enfermera',m:1,a:1,v:4,c:3,suero:.4,x:'<b>Al morir</b> puede soltar suero: Sánchez cura 3.'},
 caminante:{n:'Caminante',img:'z-caminante',m:2,a:2,v:5,c:4,x:''},
 perro:{n:'Perro infectado',img:'z-perro',m:2,a:2,v:3,c:3,jauria:1,son:'z-perro-ladra',x:'<b>Jauría:</b> sale con otro Perro de la horda.'},
 portador:{n:'Portador',img:'z-portador',m:2,a:2,v:5,c:2,port:1,x:'+1 de ataque por cada otro Portador en la mesa.'},
 corredor:{n:'Corredor',img:'z-corredor',m:3,a:3,v:3,c:2,carga:1,son:'z-corredor',x:'<b>Carga:</b> pega el turno que sale.'},
 gaseado:{n:'Gaseado',img:'z-gaseado',m:3,a:2,v:4,c:2,atras:1,dist:1,acido:1,x:'Se queda atrás. <b>A distancia:</b> le pega a cualquiera. <b>Ácido:</b> le quita el blindaje y las mejoras.'},
 corneta:{n:'Corneta',img:'z-corneta',m:3,a:1,v:4,c:1,atras:1,llama:1,son:'z-corneta',x:'Se queda atrás. Al final del turno de la horda, llama a un Rezagado.'},
 tanquista:{n:'Tanquista infectado',img:'z-tanquista',m:4,a:3,v:6,c:2,ignifugo:1,x:'<b>Ignífugo:</b> no arde.'},
 soldado:{n:'Soldado infectado',img:'z-soldado',m:4,a:3,v:6,c:2,relevo:1,x:'<b>Al morir</b> sale el siguiente zombi de la horda.'},
 artillero:{n:'Artillero blindado',img:'z-artillero',m:5,a:3,v:7,c:1,bl:2,x:'<b>Blindaje 2.</b>'}};
// ---------- TRUCOS DE LA HORDA (también vienen en su baraja) ----------
// sec: trampa oculta (se queda boca abajo junto a Mammon hasta que se activa)
const TRUCOS={
 aullido:{n:'Aullido',img:'z-aullador',m:2,c:2,son:'z-aullido',x:'Este turno todos los zombis pegan +1.'},
 fosa:{n:'Fosa camuflada',img:'c-tr-falsa',m:2,c:2,sec:1,x:'<b>Trampa oculta.</b> El próximo soldado que bajes cae en la fosa: recibe 3.'},
 cuerda:{n:'Cuerda de tropiezo',img:'c-tr-cuerda',m:1,c:2,sec:1,x:'<b>Trampa oculta.</b> El próximo soldado que ataque tropieza: su ataque no hace nada.'},
 gas:{n:'Nube de gas',img:'c-humonegro',m:3,c:1,x:'1 de daño a todos tus soldados.'},
 despierta:{n:'La horda despierta',img:'e-horda',m:4,c:1,son:'z-grunido-2',x:'Salen 2 Rezagados.'},
 noche:{n:'Noche cerrada',img:'e-noche',m:2,c:1,x:'Tu próximo turno, tus soldados de atrás no ven: no pueden atacar.'},
 manos:{n:'Manos de Mammon',img:'c-sombra',m:2,c:2,son:'z-hurtador-ataca',x:'Te roba una carta al azar de la mano.'}};
const ALMA=1;
const JEFE={n:'Mammon, el Hurtador',img:'z-hurtador',v:40};

// ---------- azar con semilla (para repetir partidas en las pruebas) ----------
function rng(s){return function(){s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function barajar(G,a){for(let i=a.length-1;i>0;i--){const j=Math.floor(G.R()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}

let UID=1;
const clon=o=>JSON.parse(JSON.stringify(o));
function ev(G,t,d){if(!G.sinEv)G.ev.push(Object.assign({t,snap:clon(sinEv(G))},d||{}))}
function sinEv(G){const o={};for(const k in G)if(k!=='ev'&&k!=='R')o[k]=G[k];return o}
function log(G,s){G.log.push(s);if(G.log.length>40)G.log.shift()}

// ---------- partida nueva ----------
// fams: las 5 familias de tu pelotón. Cada una mete su veterano, su recluta y sus 3 cartas (25) + 5 órdenes de Sánchez = 30.
// ---------- BETA 2: la pelea sale de la campaña ----------
// cfg = {sold:[{id,fam,n,rg,img,frac}], heroe:{n,img,v,max}, lider:{n,img,v,max,sub,x}, modo:'jefe'|'horda', mammon, golpe, presion, horda:[claves], zombis:{clave:def}}
const RG_MOD={E:[-1,-1],D:[0,-1],C:[0,0],B:[0,1],A:[1,1],S:[1,2]};
function defZ(k,d){ZOMB[k]=Object.assign({c:0,x:''},d)}
function nuevaB2(semilla,cfg){
 for(const k in (cfg.zombis||{}))defZ(k,cfg.zombis[k]);
 const L=cfg.lider||{n:JEFE.n,img:JEFE.img,v:JEFE.v};
 const G={ver:VERSION,r:1,turno:'yo',fin:null,ev:[],log:[],R:rng(semilla||Date.now()),fams:[],b2:1,modo:cfg.modo||'horda',mammon:!!cfg.mammon,golpe:!!cfg.golpe,presion:!!cfg.presion,
  hamX:cfg.hambre||0,mando:1,mandoMax:1,poder:false,mazo:[],mano:[],cans:0,noche:0,bajas:{},caidos:[],quien:null,totalBajas:0,
  eMazo:[],eMano:[],hambre:1,minas:[],secretos:[],aullido:0,
  heroe:{id:'heroe',n:cfg.heroe.n,img:cfg.heroe.img,v:cfg.heroe.v,max:cfg.heroe.max,bl:0},
  jefe:{id:'jefe',n:L.n,img:L.img,v:L.v,max:L.max||L.v,robos:0,sub:L.sub||'',x:L.x||''},
  yo:[null,null,null,null,null],ene:[null,null,null,null,null]};
 const mz=[];
 cfg.sold.forEach(o=>{const t=SOLD[VETERANO[o.fam]];if(!t)return;const md=RG_MOD[o.rg]||[0,0],k='p_'+o.id,v0=Math.max(2,t.v+md[1]);
  SOLD[k]=Object.assign({},t,{n:o.n,cl:FAM_NOM[o.fam]+' · rango '+o.rg,img:o.img,a:Math.max(1,t.a+md[0]),v:Math.max(1,Math.round(v0*(o.frac==null?1:o.frac))),vmax:v0,sid:o.id,rg:o.rg});
  G.fams.push(o.fam);mz.push(k,'r_'+o.fam);FAMILIA[o.fam].forEach(c=>mz.push(c))});
 ORDENES.forEach(c=>mz.push(c));
 G.mazo=barajar(G,mz.map(k=>({u:UID++,k})));
 for(let n=0;n<2;n++){if(G.mazo.slice(0,4).filter(c=>SOLD[c.k]).length>n)continue;const i=G.mazo.findIndex((c,i)=>i>=4&&SOLD[c.k]);const j=G.mazo.findIndex((c,j)=>j<4&&!SOLD[c.k]);if(i<0||j<0)break;[G.mazo[i],G.mazo[j]]=[G.mazo[j],G.mazo[i]]}
 for(let i=0;i<4;i++)if(G.mazo.length)G.mano.push(G.mazo.shift());
 let ez=cfg.horda;if(!ez||!ez.length){ez=[];for(const k in ZOMB)for(let i=0;i<ZOMB[k].c;i++)ez.push(k);for(const k in TRUCOS)for(let i=0;i<TRUCOS[k].c;i++)ez.push(k)}
 G.eMazo=barajar(G,ez.map(k=>({u:UID++,k})));
 for(let i=0;i<3+(cfg.manoX||0)&&G.eMazo.length;i++)G.eMano.push(G.eMazo.shift());
 log(G,'Ronda 1. Empiezas tú.');ev(G,'inicio');
 return G}
// lo que la campaña necesita saber al terminar
function resultado(G){const S=[];for(const k in SOLD){const d=SOLD[k];if(!d.sid)continue;
  let u=null;for(const x of G.yo)if(x&&x.k===k)u=x;
  S.push({id:d.sid,cayo:G.caidos.includes(d.sid),jugo:!!u||G.caidos.includes(d.sid)||!!(G.bajados||{})[d.sid],v:u?u.v:d.v,max:u?u.max:d.vmax||d.v,bajas:G.bajas[d.sid]||0,pancho:!!(u&&u.pancho)})}
 return {fin:G.fin,r:G.r,heroeV:Math.max(0,G.heroe.v),heroeMax:G.heroe.max,bajas:G.totalBajas,robos:G.jefe.robos,sold:S}}
const hordaViva=G=>G.ene.some(z=>z)||G.eMazo.some(c=>ZOMB[c.k])||G.eMano.some(c=>ZOMB[c.k]);
function nueva(semilla,fams){if(fams&&!Array.isArray(fams))return nuevaB2(semilla,fams);fams=(fams&&fams.length===5?fams:PELOTON_REC).slice();
 const G={ver:VERSION,r:1,turno:'yo',fin:null,ev:[],log:[],R:rng(semilla||Date.now()),fams,
  mando:1,mandoMax:1,poder:false,mazo:[],mano:[],cans:0,noche:0,
  eMazo:[],eMano:[],hambre:1,minas:[],secretos:[],aullido:0,
  heroe:{id:'heroe',n:'Grimaldo Sánchez',img:'h-fusilero',v:30,max:30,bl:0},
  jefe:{id:'jefe',n:JEFE.n,img:JEFE.img,v:JEFE.v,max:JEFE.v,robos:0},
  yo:[null,null,null,null,null],ene:[null,null,null,null,null]};
 const mz=[];fams.forEach(f=>{mz.push(VETERANO[f],'r_'+f);FAMILIA[f].forEach(c=>mz.push(c))});ORDENES.forEach(c=>mz.push(c));
 G.mazo=barajar(G,mz.map(k=>({u:UID++,k})));
 // mano inicial: 4, con al menos 2 soldados
 for(let n=0;n<2;n++){if(G.mazo.slice(0,4).filter(c=>SOLD[c.k]).length>n)continue;const i=G.mazo.findIndex((c,i)=>i>=4&&SOLD[c.k]);const j=G.mazo.findIndex((c,j)=>j<4&&!SOLD[c.k]);if(i<0||j<0)break;[G.mazo[i],G.mazo[j]]=[G.mazo[j],G.mazo[i]]}
 for(let i=0;i<4;i++)G.mano.push(G.mazo.shift());
 const ez=[];for(const k in ZOMB)for(let i=0;i<ZOMB[k].c;i++)ez.push(k);for(const k in TRUCOS)for(let i=0;i<TRUCOS[k].c;i++)ez.push(k);
 G.eMazo=barajar(G,ez.map(k=>({u:UID++,k})));
 for(let i=0;i<3;i++)G.eMano.push(G.eMazo.shift());
 log(G,'Ronda 1. Empiezas tú.');ev(G,'inicio');
 return G;
}

// ---------- ayudas ----------
const famDe=k=>(SOLD[k]||{}).fam;
const tiene=(G,fam)=>G.yo.some(u=>u&&!u.pancho&&u.fam===fam);
const hayFrente=l=>l.slice(0,3).some(u=>u);
function buscar(G,id){if(id==='heroe')return{u:G.heroe,lado:'heroe'};if(id==='jefe')return{u:G.jefe,lado:'jefe'};
 for(const lado of['yo','ene'])for(let i=0;i<5;i++){const u=G[lado][i];if(u&&u.id===id)return{u,lado,i}}return null}
const costo=(G,k)=>k==='quemarropa'&&tiene(G,'escopetero')?1:(CARTAS[k]?CARTAS[k].m:SOLD[k]?SOLD[k].m:(ZOMB[k]||TRUCOS[k]).m);
const atq=u=>Math.max(0,u.a+(u.tmpA||0));
function atqZ(G,z){let a=z.a;if(z.port)a+=G.ene.filter(o=>o&&o!==z&&o.port).length;if(z.supr)a-=z.supr;if(G.aullido)a+=1;return Math.max(0,a)}
const nombre=k=>(CARTAS[k]||SOLD[k]||ZOMB[k]||TRUCOS[k]||{}).n||k;

function nuevoSold(k){const d=SOLD[k];return{id:'s'+(UID++),k,n:d.n,cl:d.cl,img:d.img,fam:d.fam,a:d.a,v:d.v,max:d.vmax||d.v,bl:d.bl||0,
 fr:d.fr||0,dist:d.dist||0,punt:d.punt||0,oculto:d.oculto||0,corredera:d.corredera||0,cuerpo:d.cuerpo||0,cura:d.cura||0,
 area:d.area||0,supr:d.supr||0,quema:d.quema||0,prov:d.prov||0,rec:d.rec||0,ficha:d.ficha||0,
 nuevo:1,ataques:1,tmpA:0,tmpBl:0,mejoras:[]}}
function nuevoZomb(k){const d=ZOMB[k];return{id:'z'+(UID++),k,n:d.n,img:d.img,a:d.a,v:d.v,max:d.v,bl:d.bl||0,
 atras:d.atras||0,dist:d.dist||0,acido:d.acido||0,carga:d.carga||0,port:d.port||0,llama:d.llama||0,relevo:d.relevo||0,suero:d.suero||0,jauria:d.jauria||0,ignifugo:d.ignifugo||0,nuevo:1}}

// ---------- quién le puede pegar a quién ----------
function puedeAtacar(G,i){const u=G.yo[i];if(!u||G.turno!=='yo'||G.fin)return false;
 if(u.ataques<=0||atq(u)<=0)return false;if(u.nuevo&&!u.carga)return false;if(u.fr&&i>2)return false;if(G.noche&&i>2)return false;return true}
function alcanza(G,alc,blanco){
 if(blanco==='jefe')return !(G.b2&&G.modo==='horda')&&(!!alc.punt||!hayFrente(G.ene));
 const b=buscar(G,blanco);if(!b||b.lado!=='ene')return false;
 if(b.i<3)return true;
 return !!(alc.punt||alc.dist||!hayFrente(G.ene));
}
function blancosDe(G,i){const u=G.yo[i];if(!puedeAtacar(G,i))return[];const r=[];
 G.ene.forEach(z=>{if(z&&alcanza(G,u,z.id))r.push(z.id)});if(!u.area&&alcanza(G,u,'jefe'))r.push('jefe');return r}

// ---------- daño ----------
function danar(G,id,n,o){o=o||{};const b=buscar(G,id);if(!b)return 0;const u=b.u;
 if(u.marcado&&!o.sinMarca){n+=3;u.marcado=0}
 const bl=(u.bl||0)+(u.tmpBl||0);if(!o.perfora)n=Math.max(0,n-bl);
 if(n<=0){ev(G,'bloquea',{a:id});return 0}
 u.v-=n;
 if(u.v<=0&&u.morfina){u.v=1;u.morfina=0;ev(G,'morfina',{a:id})}
 ev(G,'dano',{a:id,n,tipo:o.tipo||'bala'});
 if(u.v<=0)muere(G,b,o);
 return n}
function curar(G,id,n){const b=buscar(G,id);if(!b)return;const u=b.u;const c=Math.min(n,u.max-u.v);if(c<=0)return;u.v+=c;ev(G,'cura',{a:id,n:c})}
function arder(z,n){if(z&&!z.ignifugo)z.arde=Math.max(z.arde||0,n)}
function muere(G,b,o){const u=b.u;
 if(b.lado==='heroe'){G.fin='derrota';log(G,'Sánchez cayó.');ev(G,'fin',{r:'derrota'});return}
 if(b.lado==='jefe'){G.fin='victoria';log(G,'¡'+G.jefe.n+' cayó!');ev(G,'fin',{r:'victoria'});return}
 G[b.lado][b.i]=null;ev(G,'muere',{a:u.id,lado:b.lado,i:b.i,img:u.img});
 if(b.lado==='yo'){log(G,u.n+' cayó.');const d=SOLD[u.k];if(d&&d.sid&&!G.caidos.includes(d.sid))G.caidos.push(d.sid);return}
 log(G,u.n+' abatido.');G.totalBajas=(G.totalBajas||0)+1;if(G.quien)G.bajas[G.quien]=(G.bajas[G.quien]||0)+1;
 // cada zombi que cae le arranca un pedazo a Mammon: la horda es su cuerpo
 if(!o.sinJefe&&G.jefe.v>0){ev(G,'alma',{de:u.id});danar(G,'jefe',ALMA,{perfora:1,tipo:'alma'});if(G.fin)return}
 if(u.suero&&G.R()<u.suero){log(G,'La enfermera soltó suero.');curar(G,'heroe',3)}
 if(u.relevo){const i=G.eMazo.findIndex(c=>ZOMB[c.k]);if(i>=0){const c=G.eMazo[i];const h=hueco(G,'ene',ZOMB[c.k]);if(h>=0){G.eMazo.splice(i,1);ponZ(G,c.k,h,'Al morir sale otro de la horda')}}}
 if(G.b2&&G.modo==='horda'&&!G.fin&&!hordaViva(G)){G.fin='victoria';log(G,'La horda se rompió.');ev(G,'fin',{r:'victoria'})}
}
function hueco(G,lado,d){const L=G[lado];const orden=lado==='ene'&&d&&d.atras?[3,4,0,1,2]:[1,0,2,3,4];for(const i of orden)if(!L[i])return i;return -1}
const fila=(L,f)=>(f===0?[0,1,2]:[3,4]).map(i=>L[i]).filter(x=>x);

// ---------- tu turno ----------
function robar(G,n){for(let k=0;k<(n||1);k++){const c=G.mazo.shift();
 if(!c){G.cans++;log(G,'No quedan cartas: cansancio '+G.cans+'.');danar(G,'heroe',G.cans,{perfora:1,tipo:'cansancio'});if(G.fin)return;continue}
 if(G.mano.length>=8){log(G,'Mano llena: se quema '+nombre(c.k)+'.');ev(G,'quema',{k:c.k});continue}
 G.mano.push(c);ev(G,'roba',{u:c.u,k:c.k})}}

function objDe(G,k){const c=CARTAS[k];if(!c)return null;return c.objSi?c.objSi(G):(c.obj||null)}
function blancosCarta(G,k){const o=objDe(G,k);if(!o)return null;const r=[];
 if(o==='s')G.yo.forEach(u=>u&&r.push(u.id));
 if(o==='sf')G.yo.slice(0,3).forEach(u=>u&&r.push(u.id));
 if(o==='a'){G.yo.forEach(u=>u&&u.v<u.max&&r.push(u.id));if(G.heroe.v<G.heroe.max)r.push('heroe')}
 if(o==='zany'||o==='zfila')G.ene.forEach(z=>z&&r.push(z.id));
 if(o==='zfr')G.ene.slice(0,3).forEach(z=>z&&r.push(z.id));
 if(k==='aliento')return r.filter(id=>buscar(G,id).u.ataques<=0);
 return r}
function puedeJugar(G,j){const c=G.mano[j];if(!c||G.turno!=='yo'||G.fin)return false;if(costo(G,c.k)>G.mando)return false;
 if(SOLD[c.k]||c.k==='bengalav'||c.k==='refuerzos')return G.yo.some(u=>!u);
 const b=blancosCarta(G,c.k);if(b&&!b.length)return false;return true}
function huecosPara(G){const r=[];G.yo.forEach((u,i)=>{if(!u)r.push(i)});return r}

function jugar(G,j,obj){if(!puedeJugar(G,j))return false;const c=G.mano[j],k=c.k;
 if(SOLD[k]){if(typeof obj!=='number'||G.yo[obj])return false;G.mando-=costo(G,k);G.mano.splice(j,1);bajar(G,k,obj);return true}
 const b=blancosCarta(G,k);if(b&&!b.includes(obj))return false;
 G.mando-=costo(G,k);G.mano.splice(j,1);G.quien=null;ev(G,'carta',{k,obj});log(G,'Juegas '+CARTAS[k].n+'.');
 efecto(G,k,obj);return true}

function bajar(G,k,i){const u=nuevoSold(k);if(SOLD[k].sid)(G.bajados=G.bajados||{})[SOLD[k].sid]=1;G.yo[i]=u;ev(G,'baja',{a:u.id,k,i});log(G,'Baja '+u.n+' ('+u.cl+').');
 const d=SOLD[k];
 // trampa de la horda: fosa
 const f=G.secretos.findIndex(s=>s==='fosa');if(f>=0){G.secretos.splice(f,1);ev(G,'secreto',{k:'fosa'});log(G,u.n+' cae en la fosa.');danar(G,u.id,3,{tipo:'trampa'});if(!buscar(G,u.id))return}
 if(d.entra)granadaEntrada(G,d.entra);
 if(d.sacos){const vec=i<3?[i-1,i+1].filter(x=>x>=0&&x<3):[];vec.forEach(x=>{const o=G.yo[x];if(o){o.bl=Math.min(3,o.bl+1);o.mejoras.push('Sacos de El Viejo: Blindaje +1');ev(G,'mejora',{a:o.id,txt:'+1 BL'})}})}
}
function granadaEntrada(G,n){if(hayFrente(G.ene))filaDano(G,0,n,'expl');else if(fila(G.ene,1).length)filaDano(G,1,n,'expl')}
function filaDano(G,f,n,tipo){const ids=fila(G.ene,f).map(z=>z.id);ev(G,'explosion',{fila:f,ids});ids.forEach(id=>{if(!G.fin)danar(G,id,n,{tipo})})}
function rasos(G,n){for(let k=0;k<n;k++){const i=huecosPara(G).sort((a,b)=>[1,0,2,3,4].indexOf(a)-[1,0,2,3,4].indexOf(b))[0];if(i===undefined)return;bajar(G,'raso',i)}}

function efecto(G,k,obj){const B=obj?buscar(G,obj):null,u=B&&B.u;
 switch(k){
  case'mira':{const n=u.fam==='tirador'&&!u.pancho?3:2;u.a+=n;u.mejoras.push('Mira telescópica: +'+n+' ataque');ev(G,'mejora',{a:u.id,txt:'+'+n+' ATQ'});break}
  case'marcado':u.marcado=1;ev(G,'mejora',{a:u.id,txt:'MARCADO'});if(tiene(G,'tirador'))robar(G,1);break;
  case'respira':if(tiene(G,'tirador')){G.yo.forEach(s=>{if(s&&s.fam==='tirador'&&!s.pancho){s.oculto=1;s.ataques=Math.max(s.ataques,0)+1;ev(G,'mejora',{a:s.id,txt:'OCULTO'})}})}else danar(G,obj,3);break;
  case'granada':filaDano(G,B.i<3?0:1,tiene(G,'granadero')?3:2,'expl');break;
  case'bolsa':{const gs=G.yo.filter(s=>s&&s.fam==='granadero'&&!s.pancho);if(gs.length)gs.forEach(s=>{if(!G.fin)granadaEntrada(G,SOLD[s.k].entra)});else robar(G,1);break}
  case'metralla':{const n=tiene(G,'granadero')?2:1;ev(G,'explosion',{fila:-1,ids:G.ene.filter(z=>z).map(z=>z.id)});G.ene.filter(z=>z).map(z=>z.id).forEach(id=>{if(!G.fin)danar(G,id,n,{tipo:'expl'})});if(!G.fin&&!(G.b2&&G.modo==='horda'))danar(G,'jefe',n,{tipo:'expl'});break}
  case'cartuchos':u.tmpA+=2;if(u.fam==='escopetero'&&!u.pancho)u.carga=1;ev(G,'mejora',{a:u.id,txt:'+2 ATQ'});break;
  case'quemarropa':danar(G,obj,5);break;
  case'brecha':{u.max+=3;u.v+=3;u.bl=Math.min(3,u.bl+1);u.mejoras.push('¡Cubran la brecha!: +3 vida, Blindaje +1');ev(G,'mejora',{a:u.id,txt:'+3 VIDA +1 BL'});
   const d=G.yo.find(o=>o&&o.fam==='escopetero'&&!o.pancho);if(d&&d!==u){d.bl=Math.min(3,d.bl+1);ev(G,'mejora',{a:d.id,txt:'+1 BL'})}break}
  case'sacos':{const n=tiene(G,'zapador')?2:1;u.bl=Math.min(2,u.bl+n);u.mejoras.push('Sacos de arena: Blindaje +'+n);ev(G,'mejora',{a:u.id,txt:'+'+n+' BL'});break}
  case'alambre':u.alambre=(u.alambre||0)+2;u.mejoras.push('Alambre de púas: el que le pega recibe 2');ev(G,'mejora',{a:u.id,txt:'ALAMBRE'});break;
  case'mina':G.minas.push(tiene(G,'zapador')?7:5);ev(G,'mina');break;
  case'botiquin':curar(G,obj,tiene(G,'camillero')?7:5);break;
  case'morfina':u.morfina=1;ev(G,'mejora',{a:u.id,txt:'MORFINA'});break;
  case'camilla':{const con=tiene(G,'camillero');G.yo[B.i]=null;ev(G,'camilla',{a:u.id});if(SOLD[u.k].sid){SOLD[u.k].v=SOLD[u.k].vmax||SOLD[u.k].v}
   if(!u.pancho&&!SOLD[u.k].ficha&&G.mano.length<8)G.mano.push({u:UID++,k:u.k});if(con)robar(G,1);break}
  case'trazadoras':{const n=tiene(G,'ametrallador')?2:1;u.a+=n;u.mejoras.push('Trazadoras: +'+n+' ataque');ev(G,'mejora',{a:u.id,txt:'+'+n+' ATQ'});break}
  case'supresion':{const f=B.i<3?0:1;const con=tiene(G,'ametrallador');fila(G.ene,f).forEach(z=>{z.supr=(z.supr||0)+1;ev(G,'mejora',{a:z.id,txt:'-1 ATQ'})});if(con)filaDano(G,f,1,'bala');break}
  case'cinta':{const as=G.yo.filter(s=>s&&s.fam==='ametrallador'&&!s.pancho);if(as.length)as.forEach(s=>{s.ataques=1;ev(G,'mejora',{a:s.id,txt:'OTRA VEZ'})});else filaDano(G,0,1,'bala');break}
  case'combustible':{const ls=G.yo.filter(s=>s&&s.fam==='lanzallamas'&&!s.pancho);if(ls.length)ls.forEach(s=>{s.tmpA+=2;ev(G,'mejora',{a:s.id,txt:'+2 ATQ'})});else robar(G,1);break}
  case'reguero':{const n=tiene(G,'lanzallamas')?3:2;fila(G.ene,B.i<3?0:1).forEach(z=>{arder(z,n);ev(G,'mejora',{a:z.id,txt:z.ignifugo?'NO ARDE':'ARDE '+n})});break}
  case'fosforo':danar(G,obj,tiene(G,'lanzallamas')?4:3,{tipo:'fuego'});arder(buscar(G,obj)&&buscar(G,obj).u,2);break;
  case'bengalav':rasos(G,tiene(G,'senalero')?2:1);break;
  case'pedirfuego':{const con=tiene(G,'senalero');const f=B.i<3?0:1;const otros=fila(G.ene,f).filter(z=>z.id!==obj).map(z=>z.id);ev(G,'explosion',{fila:f,ids:[obj]});danar(G,obj,con?4:3,{tipo:'expl'});otros.forEach(id=>{if(!G.fin)danar(G,id,con?2:1,{tipo:'expl'})});break}
  case'bengalar':u.prov=1;u.max+=2;u.v+=2;u.mejoras.push('Bengala roja: Provocar y +2 vida');ev(G,'mejora',{a:u.id,txt:'PROVOCA +2'});break;
  case'todos':{const z=obj;for(let i=0;i<5;i++){if(G.fin||!buscar(G,z))break;const s=G.yo[i];if(s&&puedeAtacar(G,i)&&alcanza(G,s,z))golpear(G,i,z)}break}
  case'aliento':u.ataques=1;ev(G,'mejora',{a:u.id,txt:'OTRA VEZ'});break;
  case'firmes':G.yo.slice(0,3).forEach(s=>{if(s){s.tmpBl=(s.tmpBl||0)+1;ev(G,'mejora',{a:s.id,txt:'+1 BL'})}});break;
  case'molotov':{const f=B.i<3?0:1;const zs=fila(G.ene,f);filaDano(G,f,2,'fuego');zs.forEach(z=>arder(z,1));break}
  case'refuerzos':rasos(G,2);break;
 }}

// un soldado ataca
function golpear(G,i,blanco){const u=G.yo[i];const n=atq(u);u.ataques--;u.carga=0;G.quien=SOLD[u.k]&&SOLD[u.k].sid||null;
 if(u.oculto)u.oculto=0;
 ev(G,'ataque',{de:u.id,a:blanco,son:SOLD[u.k]&&!u.pancho?SOLD[u.k].son:'golpe',area:u.area});
 const c=G.secretos.indexOf('cuerda');if(c>=0){G.secretos.splice(c,1);ev(G,'secreto',{k:'cuerda'});log(G,u.n+' tropieza con la cuerda.');return}
 const z=buscar(G,blanco);const zatq=z&&z.lado==='ene'?atqZ(G,z.u):0;
 // ráfaga / llamas: toda la fila del blanco
 const ids=u.area&&z&&z.lado==='ene'?fila(G.ene,z.i<3?0:1).map(o=>o.id):[blanco];
 if(u.area)ev(G,u.quema?'llamas':'rafaga',{fila:z.i<3?0:1,ids});
 let mato=false;
 for(const id of ids){if(G.fin)return;const zz=buscar(G,id);if(!zz)continue;danar(G,id,n,{tipo:u.quema?'fuego':'bala'});const vivo=buscar(G,id);
  if(!vivo)mato=true;else{if(u.quema)arder(vivo.u,u.quema);if(u.supr&&!u.pancho)vivo.u.supr=(vivo.u.supr||0)+u.supr}}
 if(G.fin)return;
 if(u.cuerpo&&blanco!=='jefe'&&zatq>0&&G.yo[i]===u)danar(G,u.id,zatq,{tipo:'contra'});
 if(mato&&u.corredera&&!u.usoCorr&&G.yo[i]===u){u.usoCorr=1;u.ataques++;ev(G,'mejora',{a:u.id,txt:'¡CORREDERA!'})}
}
function atacar(G,i,blanco){if(!blancosDe(G,i).includes(blanco))return false;golpear(G,i,blanco);return true}

// poder de Sánchez: M1 Garand
const PODER={n:'M1 Garand',m:2,d:2,img:'c-garand',x:'2 de bala a un zombi alcanzable (o a Mammon si su frente está vacío). Una vez por turno.'};
function blancosPoder(G){if(G.poder||G.mando<PODER.m||G.turno!=='yo'||G.fin)return[];const r=[];
 G.ene.forEach(z=>{if(z&&alcanza(G,{},z.id))r.push(z.id)});if(alcanza(G,{},'jefe'))r.push('jefe');return r}
function poder(G,blanco){if(!blancosPoder(G).includes(blanco))return false;G.mando-=PODER.m;G.poder=true;G.quien=null;
 ev(G,'ataque',{de:'heroe',a:blanco,son:'arma-garand'});danar(G,blanco,PODER.d);return true}

// ---------- fin de tu turno → turno de la horda ----------
function finTurno(G){if(G.turno!=='yo'||G.fin)return;
 G.yo.forEach(u=>{if(u&&u.cura&&!u.pancho&&!G.fin){const h=[G.heroe,...G.yo.filter(o=>o)].filter(o=>o.v<o.max).sort((a,b)=>(b.max-b.v)-(a.max-a.v))[0];if(h){ev(G,'ataque',{de:u.id,a:h.id,son:null,cura:1});curar(G,h.id,u.cura)}}});
 G.yo.forEach(u=>{if(u){u.tmpA=0;u.usoCorr=0;u.carga=0}});G.noche=0;
 G.turno='ene';ev(G,'turno',{de:'ene'});
 turnoHorda(G);
 if(G.fin)return;
 G.r++;G.turno='yo';G.mandoMax=Math.min(10,G.r);G.mando=G.mandoMax;G.poder=false;
 G.yo.forEach(u=>{if(u){u.nuevo=0;u.ataques=1;u.tmpBl=0;u.carga=0}});
 log(G,'Ronda '+G.r+'.');ev(G,'turno',{de:'yo'});
 robar(G,1);
}

function ponZ(G,k,i,por){const z=nuevoZomb(k);G.ene[i]=z;ev(G,'zbaja',{a:z.id,k,i,son:ZOMB[k].son});if(por)log(G,por+': '+z.n+'.');
 if(G.minas.length){const n=G.minas.shift();log(G,'¡La mina estalla bajo '+z.n+'!');ev(G,'explosion',{fila:i<3?0:1,ids:[z.id]});danar(G,z.id,n,{tipo:'expl'})}
 return z}

// ¿vale la pena el truco ahora? (la horda no lo juega a lo tonto)
function trucoUtil(G,k,ham){const mios=G.yo.filter(u=>u),libres=G.ene.filter(z=>!z).length;
 switch(k){
  case'aullido':return G.ene.filter((z,i)=>z&&(!z.nuevo||z.carga)&&(i<3||z.dist)).length>=2;
  case'fosa':case'cuerda':return !G.secretos.includes(k);
  case'gas':return mios.length>=2;
  case'despierta':return libres>=2;
  case'noche':return mios.some((u,i)=>u)&&G.yo.slice(3).some(u=>u);
  case'manos':return G.mano.length>=2;}
 return false}
function jugarTruco(G,k){const t=TRUCOS[k];ev(G,'truco',{k,son:t.son});log(G,'La horda juega '+t.n+'.');
 switch(k){
  case'aullido':G.aullido=1;break;
  case'fosa':case'cuerda':G.secretos.push(k);break;
  case'gas':G.yo.filter(u=>u).map(u=>u.id).forEach(id=>{if(!G.fin)danar(G,id,1,{tipo:'gas'})});break;
  case'despierta':for(let n=0;n<2;n++){const i=hueco(G,'ene',{});if(i>=0)ponZ(G,'rezagado',i,'La horda despierta')}break;
  case'noche':G.noche=1;break;
  case'manos':{const j=Math.floor(G.R()*G.mano.length);const [c]=G.mano.splice(j,1);ev(G,'robada',{k:c.k});log(G,'Mammon se lleva '+nombre(c.k)+'.');break}
 }}

function turnoHorda(G){G.hambre=Math.min(10,G.r+(G.hamX||0));let ham=G.hambre;
 // 1. lo que arde
 G.ene.forEach(z=>{if(z&&z.arde&&!G.fin){const n=z.arde;z.arde=0;danar(G,z.id,n,{tipo:'fuego'})}});
 if(G.fin)return;
 // 2. avanzan los de atrás que no se quedan atrás
 for(const i of[3,4]){const z=G.ene[i];if(z&&!z.atras){const lib=[i===3?0:2,1,i===3?2:0].find(x=>!G.ene[x]);if(lib!==undefined){G.ene[lib]=z;G.ene[i]=null;ev(G,'avanza',{a:z.id,de:i,i:lib})}}}
 // 3. Mammon roba un nombre cada 3 rondas
 if(G.r%3===0&&(!G.b2||G.mammon)){const c=G.yo.filter(u=>u&&!u.pancho&&!u.ficha);if(c.length){const u=c[Math.floor(G.R()*c.length)];
  const antes=u.n;Object.assign(u,{pancho:1,n:'Pancho',cl:'Sin nombre',punt:0,dist:0,oculto:0,corredera:0,cura:0,fr:0,cuerpo:0,area:0,supr:0,quema:0,prov:0});G.jefe.robos++;
  log(G,'Mammon le roba el nombre a '+antes+'. Ahora es «Pancho».');ev(G,'robo',{a:u.id,antes})}}
 // 4. roba 1 y juega: primero los trucos que sirven, luego zombis de mayor a menor
 if(G.r>1){for(let n=0;n<(G.r>=7&&(!G.b2||G.presion)?2:1);n++){const c=G.eMazo.shift();if(c)G.eMano.push(c)}}
 const prio=c=>TRUCOS[c.k]?(trucoUtil(G,c.k,ham)?TRUCOS[c.k].m+1.5:-1):ZOMB[c.k].m;
 for(let guard=0;guard<20&&!G.fin;guard++){
  const ops=G.eMano.map((c,j)=>({c,j,p:prio(c)})).filter(o=>o.p>=0&&costo(G,o.c.k)<=ham&&(TRUCOS[o.c.k]||hueco(G,'ene',ZOMB[o.c.k])>=0)).sort((a,b)=>b.p-a.p);
  if(!ops.length)break;const {c,j}=ops[0];G.eMano.splice(j,1);ham-=costo(G,c.k);
  if(TRUCOS[c.k]){jugarTruco(G,c.k);continue}
  const d=ZOMB[c.k];ponZ(G,c.k,hueco(G,'ene',d),'La horda baja');
  if(d.jauria){let o=G.eMano.findIndex(x=>x.k==='perro'),src=G.eMano;if(o<0){o=G.eMazo.findIndex(x=>x.k==='perro');src=G.eMazo}
   const h=hueco(G,'ene',d);if(o>=0&&h>=0){src.splice(o,1);ponZ(G,'perro',h,'Jauría')}}}
 if(G.fin)return;
 // 5. pegan
 for(let i=0;i<5&&!G.fin;i++){const z=G.ene[i];if(!z)continue;if(z.nuevo&&!z.carga)continue;if(i>2&&!z.dist)continue;
  const a=atqZ(G,z);if(a<=0)continue;const bl=blancoZ(G,z,i);
  ev(G,'zataque',{de:z.id,a:bl,son:['z-ataque-1','z-ataque-2','z-ataque-3'][Math.floor(G.R()*3)]});
  const s=buscar(G,bl);danar(G,bl,a);
  if(s&&s.lado==='yo'&&!G.fin){const u=s.u;
   if(u.alambre&&buscar(G,z.id))danar(G,z.id,u.alambre,{tipo:'alambre'});
   if(z.acido&&buscar(G,u.id)&&(u.bl||u.mejoras.length||u.alambre)){u.bl=0;u.alambre=0;u.mejoras=[];ev(G,'mejora',{a:u.id,txt:'ÁCIDO'})}}}
 // Mammon pega desde la ronda 6 si su frente está vacío
 if(!G.fin&&G.r>=6&&(!G.b2||G.golpe)&&!hayFrente(G.ene)){const bl=blancoZ(G,{},1);ev(G,'zataque',{de:'jefe',a:bl,son:G.mammon||!G.b2?'z-hurtador-ataca':'z-ataque-3'});danar(G,bl,3)}
 if(G.fin)return;
 // 6. la Corneta llama
 G.ene.forEach(z=>{if(z&&z.llama&&!G.fin){const i=hueco(G,'ene',{});if(i>=0)ponZ(G,'rezagado',i,'La Corneta llama')}});
 G.ene.forEach(z=>{if(z){z.nuevo=0;z.carga=0;z.supr=0}});G.aullido=0;
 if(G.b2&&G.modo==='horda'&&!G.fin&&!hordaViva(G)){G.fin='victoria';ev(G,'fin',{r:'victoria'})}
}
// a quién le pega un zombi: Provocar primero; los de distancia a cualquiera; los del frente al de enfrente
function blancoZ(G,z,i){const vis=j=>G.yo[j]&&!G.yo[j].oculto;
 const prov=G.yo.filter(u=>u&&u.prov&&!u.oculto);if(prov.length)return prov[Math.floor(G.R()*prov.length)].id;
 if(z.dist){const c=G.yo.filter(u=>u&&!u.oculto);return c.length?c[Math.floor(G.R()*c.length)].id:'heroe'}
 const col=Math.min(i,2);if(vis(col))return G.yo[col].id;
 const otros=[0,1,2].filter(vis).sort((a,b)=>Math.abs(a-col)-Math.abs(b-col));
 return otros.length?G.yo[otros[0]].id:'heroe'}

const API={resultado,defZ,hordaViva,VERSION,SOLD,CARTAS,ZOMB,TRUCOS,JEFE,PODER,FAM_NOM,FAMS,VETERANO,FAMILIA,PELOTON_REC,ORDENES,nueva,jugar,atacar,poder,finTurno,puedeJugar,puedeAtacar,blancosDe,blancosCarta,blancosPoder,
 huecosPara,objDe,costo,atq,atqZ,buscar,tiene,nombre,alcanza,hayFrente,famDe};
if(typeof module!=='undefined')module.exports=API;else raiz.Motor=API;
})(this);
