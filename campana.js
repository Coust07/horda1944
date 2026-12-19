// ============================================================================
// NO MAN'S DOOR 1944 · CAMPAÑA (beta) — rebanada del fusilero: mapa 1 de Grimaldo Sánchez
// Vive aparte del juego base y se abre con el botón BETA GAME del menú. Solo LEE del juego base
// (window.HORDA: zombis, héroes y arte); no cambia sus reglas ni su partida guardada.
// Diseño: «Diseño maestro v0.4» y «Las 4 campañas y los 16 demonios» (14-dic-2026). Notas en BETA.md.
// La beta anterior («Modo General», batalla automática) quedó de respaldo en beta.js y ya no se carga.
// v0.1 (14-dic-2026): búnker por días, mapa de caminos, informe del explorador, combate por agrupaciones
//   con 8 clases de soldado y 7 zombis con reacción, y Mammon al final del mapa 1.
// ============================================================================
(function(){
'use strict';
const H=window.HORDA,{ZOMBIS,HEROES,ARTE,frente,frenteEne,esc,sonarMus,sDesliz,sGolpe,sVuelta}=H;
const D=(es,en)=>dual(es,en),TR=s=>{try{return LANG==='es'?s:tr(s)}catch(e){return s}};
const rnd=n=>Math.random()*n|0,elige=a=>a[rnd(a.length)],baraja=a=>{for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a};
let turbo=false;const espera=ms=>turbo?Promise.resolve():new Promise(r=>setTimeout(r,ms)),son=f=>{if(!turbo)try{f()}catch(e){}};

// ---------- perillas de balance (las pruebas las mueven por CAMP.T) ----------
const T={fx:1,jefeTope:3,jefeDos:1,jefeNom:1,mando:3,mano:5,entra1:2,ola2:4,grupo:3,beng:3,bengCd:2,quema:2,quemaR:2,cub:2,perc:3,sigilo:7,nocheAtq:1,nocheHp:.25,
 rac:10,racGana:2,racRecluta:3,paradasDia:3,marcha:3,marchaMas:2,hambre:2,cura:8,curaSold:3,infIni:3,infMax:10,dias:30,meta:6,reserva:20,pToca:.3,verRango:2,salidaMax:5,zBase:6,frena:2,vetRas:2,vetPas:3,vetApo:5,amuMax:3,puesto:1,pasiva:1,expPaga:1,grave:1,graveR:2,graveMax:3,graveNom:1,voces:1,limpio:1,racha:2,sangra:1,sangraR:2,acidoR:2,porque:1,bestia:1,dinamV:2,dinamZ:3,niebla:1,asoma:.8,nieblaMapa:0,exHabla:1,explMujer:.5,lenteRac:3,explResc:.25,explLlega:.08,ocultos:location.search.includes('prueba')?0:1,ocMin:2,ocMax:3,ocVe:[.3,.45,.6,.75,.9,1],ocLente:.05,pesoRefugio:[0,10,26,30,22,12],joTope:5,joPiso:2,joRota:1,botOc:0,enem1:location.search.includes('prueba')?0:1,madreTope:5,rangos:location.search.includes('prueba')?0:1,ascPel:{E:2,D:2,C:3,B:4},caracter:location.search.includes('prueba')?0:1,carBien:.45,carDoble:.30,mapas:location.search.includes('prueba')?1:5,mapaHp:[1,1.25,1.5,1.8,2.1],tbJefe:location.search.includes('prueba')?0:1,viejos:location.search.includes('prueba')?0:1,escudos:location.search.includes('prueba')?0:1,legend:location.search.includes('prueba')?0:1,rareza:location.search.includes('prueba')?0:1,musMapa:location.search.includes('prueba')?0:1,exTer:location.search.includes('prueba')?0:1,quim:location.search.includes('prueba')?0:1,fatiga:location.search.includes('prueba')?0:1,tbVaria:location.search.includes('prueba')?0:1,casTinta:location.search.includes('prueba')?0:1,mapaPropio:location.search.includes('prueba')?0:1,mapaPropioP:.55,eclMapa:location.search.includes('prueba')?0:1,azaCada:2,legCada:2,legMax:3,entCada:2,entMax:3,mapaAtq:[0,0,1,1,2],mapaZ:[0,1,1,2,2],herCada:2,herDano:6,herHorda:3,pagaMenos:5,pagaSuelta:10,
 // etapa 1 (16-dic): gustos de combate, reserva de 1, bengala verde, «conviene llevar» y elegir a tus 5. Con ?prueba todo viene apagado
 gusto:location.search.includes('prueba')?0:1,gustoMal:1,gustoDano:1,gustoVida:2,gustoRaro:.08,botGusto:1,resv:location.search.includes('prueba')?0:1,rel:location.search.includes('prueba')?0:1,relBeng:{E:1,D:1,C:2,B:2,A:3,S:3},botRel:1,conv:location.search.includes('prueba')?0:1,elige5:location.search.includes('prueba')?0:1,
 // contratos, camas, reloj y obstáculos (16-dic). Con ?prueba vienen apagados
 contrato:location.search.includes('prueba')?0:1,pagaCada:4,pagaDia:1,pagaS:2,pagaFuga:2,camasN:[12,16,20],camasCosto:[6,10],famMax:4,botPagaDeja:3,reloj:location.search.includes('prueba')?0:1,relojParadas:4,obst:location.search.includes('prueba')?0:1,obstN:[2,3],obstRac:3,
 // el cuartel (16-dic): radio, señales, mensajero, enfermería y misiones. Con ?prueba viene apagado
 cuartel:location.search.includes('prueba')?0:1,pStaff:.35,senMax:4,senDias:[3,5],senProb:.7,senFalsa:.15,senRac:4,senDano:2,auxMal:.4,misRiesgo:.3,enfCam:2,cirDias:2,pasAzar:3,pasElige:6,pasMas:2};
// BASE NUEVA (18-dic): se prende con ?nueva. parque = quemar cartas para cargar munición; guarda = cartas que conservas entre rondas; munTope = munición que se guarda
// v0.99: la base nueva es la que abre por defecto; la anterior queda con ?vieja. En las pruebas (?prueba) sigue como antes: la nueva solo con ?nueva.
const NV=(location.search.includes('prueba')?/[?&]nueva/.test(location.search):!/[?&]vieja/.test(location.search))?1:0;Object.assign(T,{parque:NV,guarda:2,munTope:30});
// libre = los soldados actúan sin Mando; zLibre = zombis de más por pelea; olaLibre = rondas que se adelanta la 2ª oleada; jefeLibre = vida de los jefes
Object.assign(T,{libre:NV,zLibre:2,olaLibre:1,jefeLibre:1.4});
// botin3 = tras la pelea ves 3 cartas y te llevas 1 (o ninguna), y en un rescate eliges 1 de 3; con la base nueva las rarezas de armas van apagadas (decisión de Raúl, 18-dic)
Object.assign(T,{botin3:NV,menor:NV,ev30:NV,trampas:NV?2:0,doctrinas:NV?1:0,pactos:NV?1:0,mapaG:NV,fusion:NV,recorte:NV,azar:location.search.includes('prueba')?0:NV,critBase:.1,critTir:.2,critX:1.5,rozaLejos:.35,rozaFat:.25,camBunker:location.search.includes('prueba')?0:NV,abanico:location.search.includes('prueba')?0:NV,sellos:2,botRem:2,camRgEnf:2,camRgLleno:4,oficio:location.search.includes('prueba')?0:NV,ofSube:{E:3,D:5,C:8,B:12,A:18},ofCam:2,ofCir:3,ofMsj:2,ofRad:1,armaNv:NV,armaTope:{E:1,D:2,C:3,B:4,A:5,S:5},armaCosto:[200,300,400,500],xp:NV,xpBaja:10,xpElite:30,xpJefe:50,xpCura:10,xpApoyo:5,xpVive:10,xpMvp:20,xpMis:30,xpSube:{E:100,D:150,C:220,B:300},herida:location.search.includes('prueba')?0:NV,herMitad:.3,herGrave:.6,herDuro:1/3,herTope:2});if(NV){T.rareza=location.search.includes('prueba')?0:1;T.rarExp=location.search.includes('prueba')?0:1;T.rarRem=1}
// SIN ADMINISTRACIÓN (v0.97, 18-dic): la base nueva se prueba con el combate limpio. Se apagan contratos (paga, camas, tope por familia), reloj, obstáculos, cuartel (radio, mensajero, enfermería, misiones), fatiga, carácter y puesto preferido con su química.
// El día conserva sus 4 paradas (las que daba el reloj) para no mover el ritmo de la campaña. Con ?nueva&admin todo vuelve a prenderse.
const SIN_ADMIN=NV&&!/[?&]admin/.test(location.search)?1:0;if(SIN_ADMIN){Object.assign(T,{contrato:0,reloj:0,obst:0,cuartel:T.camBunker?T.cuartel:0});if(!location.search.includes('prueba'))T.paradasDia=T.relojParadas}
// en qué mapa vas (1..5) y si la campaña ya encadena mapas (T.mapas>1; con ?prueba es 1 y todo queda como antes)
const mapaN=()=>(P&&P.mapa&&P.mapa.n)||1,multi=()=>T.mapas>1,mK=a=>multi()?(a[mapaN()-1]!=null?a[mapaN()-1]:a[a.length-1]):a[0];

// ---------- soldados ----------
const RG='EDCBAS',HP={E:6,D:7,C:8,B:9,A:10,S:12},BONO={E:-1,D:0,C:1,B:1,A:2,S:3},PESO_PUERTA=[22,26,24,16,9,3],PESO_RESCATE=[8,18,28,24,15,7];
const CL={
 senalero:{n:['Señalero','Signalman'],img:'s-radio.jpg',d:2,tipo:'bala',mun:10,fijo:2,x:['Al entrar prende la <b>bengala roja</b>: hasta 3 zombis forman una agrupación nueva y lo atacan a él. <b>Blindaje 2.</b> Pistola: 2 de bala (10).','On entry he lights the <b>red flare</b>: up to 3 zombies form a new cluster and attack him. <b>Armor 2.</b> Pistol: 2 bullet (10).']},
 tirador:{n:['Tirador','Marksman'],img:'s-tirador.jpg',d:7,tipo:'bala',mun:20,x:['Entra <b>oculto</b>. 7 de bala a uno (20). Si le dispara a un zombi provocado, sigue oculto. <b>Si su disparo mata, sigue oculto</b> o se vuelve a ocultar.','Enters <b>hidden</b>. 7 bullet to one (20). Stays hidden if he shoots a lured zombie. <b>If his shot kills, he stays hidden</b> or hides again.']},
 granadero:{n:['Granadero','Grenadier'],img:'s-granadero.jpg',d:4,tipo:'expl',mun:0,area:1,gran:2,x:['<b>Granada:</b> 4 de explosión a toda una agrupación. Lleva 2 por pelea; después, pistola: 2 de bala (10).','<b>Grenade:</b> 4 blast to a whole cluster. Carries 2 per fight; then pistol: 2 bullet (10).']},
 lanzallamas:{n:['Lanzallamas','Flamethrower'],img:'s-lanzallamas.jpg',d:2,tipo:'fuego',mun:20,area:1,x:['2 de fuego a toda una agrupación y la deja <b>ardiendo</b> 2 rondas (20). <b>Solo ataca desde el frente.</b>','2 fire to a whole cluster and leaves it <b>burning</b> for 2 rounds (20). <b>Front row only.</b>']},
 escopetero:{n:['Escopetero','Shotgunner'],img:'s-escopetero.jpg',d:6,tipo:'bala',mun:10,x:['6 de bala a uno (10). <b>Apunta entre dos zombis</b> de la misma agrupación y reparte mitad y mitad. <b>Solo ataca desde el frente.</b>','6 bullet to one (10). <b>Aim between two zombies</b> of the same cluster to split it half and half. <b>Front row only.</b>']},
 ametrallador:{n:['Ametrallador','Machine gunner'],img:'s-ametrallador.jpg',d:2,tipo:'bala',mun:20,area:1,supr:1,x:['2 de bala a toda una agrupación (20). Los que hiere pegan 1 menos este turno.','2 bullet to a whole cluster (20). Those he hits deal 1 less this turn.']},
 zapador:{n:['Zapador','Sapper'],img:'s-zapador.jpg',d:3,tipo:'filo',mun:0,x:['Al entrar pone sacos: <b>Blindaje 1</b> para él y para el de al lado. Pala: 3 de filo, sin munición. <b>Solo ataca desde el frente.</b>','On entry he lays sandbags: <b>Armor 1</b> for him and his neighbor. Shovel: 3 blade, no ammo. <b>Front row only.</b>']},
 camillero:{n:['Camillero','Stretcher bearer'],img:'s-camillero.jpg',d:2,tipo:'bala',cura:3,mun:10,x:['Su orden <b>cura 3</b> a un compañero o a ti, o <b>dispara su pistola</b>: 2 de bala (10). Con él vivo, el pelotón sana más cada noche.','His order <b>heals 3</b> on a comrade or on you, or he <b>fires his pistol</b>: 2 bullet (10). While he lives, the platoon heals more each night.']}};
const PANCHO={d:2,tipo:'filo',mun:0};
// ---------- veteranía: a las T.vetRas peleas gana un rasgo al azar; a las T.vetPas eliges 1 de 2 pasivas de su clase; a las T.vetApo, apodo y +1 de vida ----------
// los rasgos son las pasivas de soldado del juego principal, adaptadas a la campaña (los de daño solo para armas de un golpe)
const RASGOS={
 sangre:{n:['Sangre fría','Cold blood'],x:['+2 de daño contra agrupaciones de 3 o más.','+2 damage against clusters of 3 or more.'],dano:1},
 rematador:{n:['Rematador','Finisher'],x:['+3 de daño a los zombis heridos.','+3 damage to wounded zombies.'],dano:1},
 camarada:{n:['Buen camarada','Good comrade'],x:['Al entrar a la mesa, robas 1 carta.','When he enters the table, you draw 1 card.']},
 suertudo:{n:['Suertudo','Lucky'],x:['1 de cada 4 veces, su orden no gasta Mando.','1 time in 4, his order costs no Command.']},
 parque:{n:['Parque propio','Own ammo'],x:['Al entrar a la mesa te da +10 de munición.','When he enters the table he gives you +10 ammo.']},
 racha:{n:['En racha','On a roll'],get x(){return [`Cuando mata, el siguiente zombi de esa agrupación recibe ${T.racha}.`,`When he kills, the next zombie in that cluster takes ${T.racha}.`]}}};
const UN_GOLPE={senalero:1,tirador:1,escopetero:1,zapador:1};
const PASIVAS_C={
 senalero:[['humo',['Humo rojo','Red smoke'],['Los zombis que jala su bengala pegan 1 menos.','Zombies lured by his flare deal 1 less.']],['marcar',['Marcar','Mark'],['Su disparo marca al zombi: el siguiente ataque que reciba hace +3.','His shot marks the zombie: the next attack on it deals +3.']]],
 tirador:[['respira',['Respira y dispara','Breathe and fire'],['+3 de daño si la ronda pasada no actuó.','+3 damage if he did not act last round.']],['cazalideres',['Cazalíderes','Leader hunter'],['Daño doble contra élites y jefes.','Double damage against elites and bosses.']]],
 granadero:[['bolsa',['Bolsa extra','Extra pouch'],['Lleva 3 granadas por pelea.','Carries 3 grenades per fight.']],['metralla',['Metralla','Shrapnel'],['Si su granada mata a uno, los demás de la agrupación reciben 2 más.','If his grenade kills one, the rest of the cluster take 2 more.']]],
 lanzallamas:[['tierra',['Tierra quemada','Scorched earth'],['Lo que quema arde 3 rondas.','What he burns keeps burning for 3 rounds.']],['boquilla',['Boquilla larga','Long nozzle'],['También ataca desde atrás, pero a un solo zombi.','He can also attack from the rear, but only one zombie.']]],
 escopetero:[['quemarropa',['A quemarropa','Point blank'],['+2 de daño contra la agrupación de su sector.','+2 damage against the cluster of his sector.']],['corredera',['Corredera rápida','Quick pump'],['Si mata, dispara otra vez gratis. Una vez por ronda.','If he kills, he fires again for free. Once per round.']]],
 ametrallador:[['cinta',['Cinta larga','Long belt'],['Los que hiere pegan 2 menos en vez de 1.','Those he hits deal 2 less instead of 1.']],['rafaga',['Ráfaga corta','Short burst'],['Su ráfaga gasta 10 de munición en vez de 20.','His burst uses 10 ammo instead of 20.']]],
 zapador:[['mina',['Mina','Mine'],['Al entrar deja una mina: el primer zombi que lo ataque recibe 5.','On entry he lays a mine: the first zombie to attack him takes 5.']],['muro',['Muro','Wall'],['Frena a 3 zombis de su agrupación en vez de 2.','He holds 3 zombies of his cluster instead of 2.']]],
 camillero:[['morfina',['Morfina','Morphine'],['Una vez por pelea, un soldado que iba a caer se queda en 1.','Once per fight, a soldier about to fall stays at 1.']],['manos',['Manos firmes','Steady hands'],['Cura 5 en vez de 3.','Heals 5 instead of 3.']]]};
const APODOS={senalero:[['El Faro','Lighthouse'],['Chispa','Sparks']],tirador:[['Ojo de vidrio','Glass Eye'],['El Callado','The Quiet One']],granadero:[['Trueno','Thunder'],['Manos frías','Cold Hands']],lanzallamas:[['Brasas','Embers'],['El Fogonero','Stoker']],
 escopetero:[['Portazo','Doorslam'],['Doce','Twelve']],ametrallador:[['Aguacero','Downpour'],['El Sastre','The Tailor']],zapador:[['Topo','Mole'],['Cemento','Cement']],camillero:[['Doc','Doc'],['Santo','Saint']]};
// ---------- CARÁCTER (15-dic, idea de Raúl: «habilidades como en Pokémon, al azar por soldado, buenas o malas») ----------
// Cada soldado nace con UNA habilidad innata: buena (b), de doble filo (d) o mala (m). El rango no cambia la suerte.
// Sale como «?» hasta que se activa por primera vez o termina su primera pelea (s.carV). Con el nombre robado (Pancho) no cuenta.
// Tanda 1 (24): las que tocan daño, vida y blindaje. Con armas de agrupación, los bonos de daño valen la mitad (carMit).
const CARACTER={
 oficio:{t:'b',n:['De oficio','Tradesman'],x:['No pelea: trabaja en el búnker.','Does not fight: he works in the bunker.']},
 curado:{t:'b',n:['Curado','Mended'],x:['El Cirujano le quitó su mal. Ya no carga nada.','The Surgeon removed his bad trait. He carries nothing now.']},
 lealtad:{t:'b',n:['Lealtad','Loyalty'],x:['No cobra: se queda contigo sin paga.','Takes no pay: he stays with you for free.']},
 duro:{t:'b',n:['Duro de roer','Hard to kill'],x:['Casi nunca sale herido de una pelea: su riesgo de herida baja a la tercera parte.','He hardly ever comes out of a fight wounded: his wound risk drops to a third.']},
 acorralado:{t:'b',n:['Acorralado','Cornered'],x:['Con la mitad de la vida o menos hace +2 de daño.','At half health or less he deals +2 damage.']},
 fresco:{t:'b',n:['Fresco','Fresh'],x:['Con la vida completa hace +2 de daño.','At full health he deals +2 damage.']},
 emboscado:{t:'b',n:['Emboscado','Ambusher'],x:['Oculto hace +3 de daño. Si su clase no se oculta, +2 la ronda en que entra a la mesa.','Hidden he deals +3 damage. If his class cannot hide, +2 on the round he enters the table.']},
 agradecido:{t:'b',n:['Agradecido','Grateful'],x:['Cuando recibe blindaje, recibe el doble.','Whenever he receives armor, he receives double.']},
 sangrecal:{t:'b',n:['Sangre caliente','Hot blood'],x:['Cada zombi que mata le da +1 de daño el resto de la pelea (máximo +3).','Each zombie he kills gives him +1 damage for the rest of the fight (max +3).']},
 pieldura:{t:'b',n:['Piel dura','Thick skin'],x:['Con la vida completa, el golpe que recibe se reduce a la mitad.','At full health, the hit he takes is halved.']},
 terco:{t:'b',n:['Terco','Stubborn'],x:['Una vez por pelea, el golpe que lo tumbaría lo deja con 1 de vida.','Once per fight, the hit that would drop him leaves him at 1 health.']},
 cicatriza:{t:'b',n:['Cicatriza solo','Self-healing'],x:['Al terminar cada pelea recupera 2 de vida.','After every fight he recovers 2 health.']},
 cazador:{t:'b',n:['Cazador','Hunter'],x:['+2 de daño contra élites y jefes.','+2 damage against elites and bosses.']},
 curtido:{t:'b',n:['Curtido','Weathered'],x:['Entra a la mesa con Blindaje 1 propio.','He enters the table with Armor 1 of his own.']},
 espalda:{t:'b',n:['Espalda ancha','Broad back'],x:['+2 de vida máxima.','+2 max health.'],hp:2},
 arranque:{t:'d',n:['Arranque lento','Slow starter'],x:['No ataca en su primera ronda en la mesa; después su arma hace ×1.5.','He does not attack on his first round on the table; after that his weapon deals ×1.5.']},
 temerario:{t:'d',n:['Temerario','Reckless'],x:['+3 de daño, pero recibe 1 más de cada golpe.','+3 damage, but he takes 1 more from every hit.']},
 cristal:{t:'d',n:['Cristal','Glass'],x:['+2 de daño y −2 de vida máxima.','+2 damage and −2 max health.'],hp:-2},
 mula:{t:'d',n:['Mula','Mule'],x:['+3 de vida máxima y −1 de daño.','+3 max health and −1 damage.'],hp:3},
 supersticioso:{t:'d',n:['Supersticioso','Superstitious'],x:['+2 de daño contra zombis comunes; −2 contra élites y jefes.','+2 damage against common zombies; −2 against elites and bosses.']},
 primera:{t:'d',n:['De primera línea','Front-liner'],x:['+2 de daño al frente; −2 en la retaguardia.','+2 damage in the front; −2 in the rear.']},
 retaguardia:{t:'d',n:['De retaguardia','Rear-liner'],x:['+2 de daño en la retaguardia; −2 al frente.','+2 damage in the rear; −2 in the front.']},
 asusta:{t:'m',n:['Se asusta','Skittish'],x:['Con una cuarta parte de la vida o menos, no ataca.','At a quarter health or less, he does not attack.']},
 derrotista:{t:'m',n:['Derrotista','Defeatist'],x:['Con la mitad de la vida o menos hace −2 de daño.','At half health or less he deals −2 damage.']},
 blando:{t:'m',n:['Blando','Soft'],x:['−2 de vida máxima.','−2 max health.'],hp:-2},
 malajustado:{t:'m',n:['Mal ajustado','Ill-fitted'],x:['Recibe la mitad del blindaje, redondeado hacia abajo.','He receives half the armor, rounded down.']},
 pielfina:{t:'m',n:['Piel fina','Thin skin'],x:['Recibe 1 más de cada golpe de 3 o más.','He takes 1 more from every hit of 3 or more.']},
 miedogrande:{t:'m',n:['Miedo a los grandes','Fear of the big ones'],x:['No ataca a élites ni a jefes.','He does not attack elites or bosses.']}};
// las que solo sirven para atacar no le salen al Camillero; «De retaguardia» no le sale al que solo ataca desde el frente
const CAR_ATQ={acorralado:1,fresco:1,emboscado:1,sangrecal:1,cazador:1,arranque:1,cristal:1,supersticioso:1,primera:1,retaguardia:1,asusta:1,derrotista:1,miedogrande:1};
const CAR_T={b:['bueno','good'],d:['de doble filo','double-edged'],m:['malo','bad']},CAR_ICO={b:'▲',d:'◆',m:'▼',q:'?'};
const carOk=(k,cl)=>!((CL[cl]||{}).cura&&CAR_ATQ[k])&&!(k==='retaguardia'&&CORTO[cl])&&!(k==='lealtad'&&!T.contrato)&&!(k==='duro'&&!T.herida)&&k!=='oficio'&&k!=='curado';
// reparto: T.carBien buenas, T.carDoble de doble filo y el resto malas. k = forzar una (pruebas). Las de vida máxima se aplican aquí, una sola vez
function carPon(s,k){if(!T.caracter||!s||s.car)return s;const r=Math.random(),t=r<T.carBien?'b':r<T.carBien+T.carDoble?'d':'m',op=Object.keys(CARACTER).filter(q=>CARACTER[q].t===t&&carOk(q,s.cl));
 s.car=k&&CARACTER[k]?k:elige(op);const h=CARACTER[s.car].hp||0;if(h){s.hpMax=Math.max(1,s.hpMax+h);s.hp=Math.max(1,Math.min(s.hpMax,s.hp+h))}return s}
const FAT_N=[['verde','green'],['amarilla','yellow'],['roja','red']];
const fatT=s=>!T.fatiga||!s?0:(s.fat||0)>=6?2:(s.fat||0)>=3?1:0;
const fatD=u=>!u||u.pancho||!u.s?0:fatT(u.s)?1:0;
const fatBl=(s,k)=>!!s&&s.fatB===k&&fatT(s)===2;
function fatHabs(s){const L=[];if(s.pas)L.push('pas:'+s.pas);if(T.rangos&&s.pr)s.pr.slice(0,prN(s)).forEach(k=>L.push('pr:'+k));
 if(T.caracter&&s.car&&CARACTER[s.car]&&CARACTER[s.car].t!=='m'&&!['oficio','lealtad','curado'].includes(s.car))L.push('car:'+s.car);return L}
function fatPon(s){if(fatT(s)<2){delete s.fatB;return}const L=fatHabs(s);if(s.fatB&&L.includes(s.fatB))return;if(L.length)s.fatB=elige(L);else delete s.fatB}
function fatNom(s){const k=s&&s.fatB;if(!k)return '';const [t,c]=k.split(':');if(t==='pas'){const p=pasDe(s);return p?D(...p[1]):c}if(t==='pr')return PR[c]?D(...PR[c].n):c;return CARACTER[c]?D(...CARACTER[c].n):c}
function fatPelea(){if(!T.fatiga||!C||C.fatH||!P)return;C.fatH=1;(C.orden||[]).map(id=>P.plantel.find(x=>x.id===id)).filter(x=>x&&!x.caido).forEach(x=>{x.fat=(x.fat||0)+1+(x.hp>0&&x.hp<=x.hpMax/3?1:0);fatPon(x)})}
function fatDescansa(){if(!T.fatiga||!P)return;P.plantel.filter(x=>!x.caido&&!P.van.includes(x.id)&&P.res!==x.id&&(!cuTag(x)||herido(x))&&x.fat>0).forEach(x=>{x.fat=fatT(x)===2?3:0;fatPon(x)})}
const fatTag=s=>{if(!T.fatiga||!s)return '';const t=fatT(s);return `<i class="fat t${t}" title="${D('Fatiga','Fatigue')}">${[0,1,2].map(i=>`<u class="${i<=t?'on':''}"></u>`).join('')}</i>`};
const fatFila=(u,L)=>{if(fatD(u))L.push(['−1',D('fatiga '+FAT_N[fatT(u.s)][0],FAT_N[fatT(u.s)][1]+' fatigue')])};
const fatLin=s=>!T.fatiga||!s?'':`<br>${D('Fatiga','Fatigue')}: <b>${D(...FAT_N[fatT(s)])}</b> (${s.fat||0})${fatT(s)?D(' · −1 de daño',' · −1 damage'):''}${fatT(s)===2&&s.fatB?D(` · <b>${fatNom(s)}</b> bloqueada`,` · <b>${fatNom(s)}</b> blocked`):''}${fatT(s)?D(' · se repone si se queda un día en el búnker',' · recovers if he stays one day at the bunker'):''}`;
const tieneC=(u,k)=>!!T.caracter&&!!u&&!u.pancho&&!!u.s&&u.s.car===k&&!fatBl(u.s,'car:'+k);
const carMit=x=>x>0?Math.ceil(x/2):-Math.ceil(-x/2);
// lo que su carácter le suma (o le quita) a su daño ahora mismo, le tire a quien le tire
function carD(u,area){if(!T.caracter||!u||u.pancho||!C)return 0;const s=u.s;let b=0;
 switch(s.car){case 'acorralado':if(s.hp*2<=s.hpMax)b=2;break;case 'fresco':if(s.hp>=s.hpMax)b=2;break;
  case 'emboscado':b=u.oculto?3:(u.cl!=='tirador'&&u.entro===C.ronda?2:0);break;case 'sangrecal':b=Math.min(3,u.mato||0);break;
  case 'temerario':b=3;break;case 'cristal':b=2;break;case 'mula':b=-1;break;
  case 'primera':b=u.pos<3?2:-2;break;case 'retaguardia':b=u.pos>=3?2:-2;break;case 'derrotista':if(s.hp*2<=s.hpMax)b=-2;break}
 return area?carMit(b):b}
const carX=u=>tieneC(u,'arranque')&&!!C&&u.entro!=null&&C.ronda>u.entro?1.5:1;
// lo que cambia según a quién le tire
function carZ(u,z,area){if(!T.caracter||!u||u.pancho||!z)return 0;const g=!!(z.elite||z.jefe),b=(u.s.car==='cazador'&&!fatBl(u.s,'car:cazador'))?(g?2:0):(u.s.car==='supersticioso'&&!fatBl(u.s,'car:supersticioso'))?(g?-2:2):0;return area?carMit(b):b}
// daño de un arma de agrupación (granada, lanzallamas, ráfaga) con su carácter
const dArea=u=>{const cl=CL[u.cl];return Math.max(1,-fatD(u)+Math.ceil(Math.max(1,cl.d-luzAtras(u,cl.tipo)+carD(u,1))*carX(u))+prD(u,1,cl.tipo)+carMit(eqD(u))+gustoD(u,1)+quimD(u,1)+tipD(u,1)+docD(u))};
// por qué no ataca (o no le ataca a ese): null si sí puede. [aviso es, aviso en, [letrero es, en], porqué es, porqué en]
function noAtaca(u,z){if(!T.caracter||!u||u.pancho||!C)return null;const s=u.s;
 if((s.car==='asusta'&&!fatBl(s,'car:asusta'))&&s.hp*4<=s.hpMax)return ['ASUSTADO','SCARED','Se asusta: con tan poca vida no ataca. Cúralo.','Skittish: this hurt, he will not attack. Heal him.'];
 if((s.car==='arranque'&&!fatBl(s,'car:arranque'))&&u.entro===C.ronda)return ['ARRANQUE LENTO','SLOW START','Arranque lento: esta ronda, la primera en la mesa, no ataca.','Slow starter: on this round, his first on the table, he does not attack.'];
 if(z&&(s.car==='miedogrande'&&!fatBl(s,'car:miedogrande'))&&(z.elite||z.jefe))return ['NO SE ATREVE','WON\'T DARE','Miedo a los grandes: a ese no le ataca. Apúntale a otro.','Fear of the big ones: he will not attack that one. Aim at another.'];
 return null}
const carNom=s=>s.carV?D(...CARACTER[s.car].n):'???';
// se descubre: la primera vez que se activa (u = su ficha en la mesa, para el letrero) o al terminar su primera pelea
function carVe(s,u){if(!T.caracter||!s||!s.car||s.carV)return false;s.carV=1;const c=CARACTER[s.car];if(P&&P.stats)P.stats.carVistos=(P.stats.carVistos||0)+1;
 if(C){const tx=D(`Carácter de ${corto(s.nom)}: ${c.n[0]}. ${c.x[0]}`,`${corto(s.nom)}'s character: ${c.n[1]}. ${c.x[1]}`);C.carAv={t:tx,ms:performance.now()};aviso(tx);if(u&&!turbo){const id='u'+s.id;setTimeout(()=>{splat(id,D(...c.n).toUpperCase(),'txt');onda(id,c.t==='b'?'#8cff6e':c.t==='d'?'#f2b53a':'#ff5a4a')},260)}}return true}
// lo que el carácter le cambia a un golpe que va a recibir: antes del blindaje (crudo) y ya con el blindaje descontado (final)
const carCrudo=(u,d)=>d>0&&(tieneC(u,'temerario')||(tieneC(u,'pielfina')&&d>=3))?1:0;
const carFinal=(u,d,h)=>d>0&&tieneC(u,'pieldura')&&(h==null?u.s.hp:h)>=u.s.hpMax?Math.floor(d/2):d;
// para el número rojo de «lo que va a recibir»: mismas cuentas que el golpe de verdad; a.h lleva la vida que le iría quedando
const pegaria=(u,a,d0,perf,par)=>{d0=prNoc(u,d0);const d1=d0+carCrudo(u,d0),h=a.h==null?u.s.hp:a.h,d2=carFinal(u,perf?d1:Math.max(0,d1-blindDe(u)-(par||0)),h),d3=u.casco&&!a.cas&&d2>=4?(a.cas=1,2):d2;a.h=h-d3;return d3};
// al acabar una pelea (ganada o retirada): Cicatriza solo cura 2 y el carácter que seguía en «?» se descubre
function carFin(s,nuevos){if(!T.caracter||!s||!s.car||s.caido)return;let cur=0;if((s.car==='cicatriza'&&!fatBl(s,'car:cicatriza'))&&s.hp>0&&s.hp<s.hpMax){cur=Math.min(2,s.hpMax-s.hp);s.hp+=cur}
 if(!s.carV){s.carV=1;nuevos.push([s.id,'car'])}else if(cur)nuevos.push([s.id,'cic'])}
const carTag=s=>T.caracter&&s&&s.car?`<i class="crc cr${s.carV?CARACTER[s.car].t.toUpperCase():'Q'}">${CAR_ICO[s.carV?CARACTER[s.car].t:'q']}</i>`:'';
const carTxt=s=>!T.caracter||!s.car?'':s.carV?`<p><b>${D('Carácter','Character')}: ${D(...CARACTER[s.car].n)}</b> <span class="crt cr${CARACTER[s.car].t.toUpperCase()}">(${D(...CAR_T[CARACTER[s.car].t])})</span>. ${D(...CARACTER[s.car].x)}</p>`:`<p><b>${D('Carácter','Character')}: ???</b> ${D('Se descubre cuando se active por primera vez o al terminar su primera pelea.','Revealed the first time it triggers or after his first fight.')}</p>`;
// VER PELOTÓN (búnker): cada soldado con su clase, rango, vida, carácter, rasgo, pasiva y apodo
const pelLista=()=>`<h2>${D('TU PELOTÓN','YOUR PLATOON')}</h2>`+P.plantel.filter(s=>!s.caido).map(s=>{const c=T.caracter&&s.car?CARACTER[s.car]:null,p=pasDe(s);
 return `<p><b>${esc(s.nom)}</b>${s.apo?` «${esc(D(...s.apo))}»`:''} · ${D(...CL[s.cl].n)} · ${D('rango','rank')} ${s.pel>=T.verRango?s.rg:'?'} · ${D('vida','health')} ${s.hp}/${s.hpMax}${P.van.includes(s.id)?'':T.resv&&P.res===s.id?' · '+D('va de reserva','goes as reserve'):' · '+D('se queda en la puerta','stays at the door')}${pagaLin(s)}`+
  (c?'<br>'+(s.carV?`<span class="crt cr${c.t.toUpperCase()}">${CAR_ICO[c.t]} <b>${D(...c.n)}</b> (${D(...CAR_T[c.t])})</span>: ${D(...c.x)}`:`? <b>${D('Carácter','Character')}: ???</b> ${D('Se descubre cuando se active o al terminar su primera pelea.','Revealed when it triggers or after his first fight.')}`):'')+
  (s.ras?`<br>★ <b>${D(...RASGOS[s.ras].n)}</b>: ${D(...RASGOS[s.ras].x)}`:'')+(p?`<br>★ <b>${D(...p[1])}</b>: ${D(...p[2])}`:'')+prLin(s)+fatLin(s)+armaLin(s)+'</p>'}).join('');
// renglones del «porqué» del daño: lo que suma el carácter, el mínimo 1 y el ×1.5. sub = arma + rango + lo demás, antes del carácter
function carFilas(u,L,area,sub){const cd=carD(u,area),nm=u.pancho?'':carNom(u.s),sg=n=>(n>0?'+':'−')+Math.abs(n);if(cd)L.push([sg(cd),nm+(area&&cd!==carD(u)?D(' (a toda la agrupación: la mitad)',' (on a whole cluster: half)'):'')]);
 const t=sub+cd;if(t<1)L.push(['+'+(1-t),D('mínimo 1','minimum 1')]);const m=Math.max(1,t),x=carX(u);if(x!==1)L.push(['+'+(Math.ceil(m*x)-m),nm+' ×1.5'])}
// último renglón del «porqué»: el carácter completo (o «???»)
const carPq=u=>{const s=u.s,c=T.caracter&&!u.pancho&&s.car?CARACTER[s.car]:null;return c?`<p class="pqk"><i class="crc cr${s.carV?c.t.toUpperCase():'Q'}">${CAR_ICO[s.carV?c.t:'q']}</i><span>${s.carV?`<b>${D(...c.n)}.</b> ${D(...c.x)}`:D('<b>Carácter: ???</b> Se descubre cuando se active o al terminar su primera pelea.','<b>Character: ???</b> Revealed when it triggers or after his first fight.')}</span></p>`:''};
// ---------- amuletos de campaña: solo caben T.amuMax. Los generales los sueltan los élites; los que llevan 'de' los deja un soldado de esa clase al caer ----------
const AMU={
 reloj:{n:['El reloj que ya no camina','The watch that stopped'],x:['La segunda oleada llega una ronda más tarde.','The second wave arrives one round later.']},
 baraja:{n:['La baraja con una carta de menos','The deck missing a card'],x:['En la ronda 1 de cada pelea robas 2 cartas más.','In round 1 of each fight you draw 2 more cards.']},
 rosario:{n:['El rosario de su abuela','His grandmother’s rosary'],x:['Una vez por pelea, un soldado que iba a caer se queda en 1.','Once per fight, a soldier about to fall stays at 1.']},
 foto:{n:['La foto doblada en cuatro','The photo folded in four'],x:['El primer golpe que se te cuela en cada pelea no te hace daño.','The first hit that slips through to you each fight deals no damage.']},
 oro:{n:['Diente de oro','Gold tooth'],x:['Cada pelea ganada te deja 1 ración más.','Every fight you win leaves you 1 more ration.']},
 casquillo:{n:['Casquillo de la suerte','Lucky shell casing'],x:['1 de cada 4 zombis que matas suelta +10 de munición.','1 in 4 zombies you kill drops +10 ammo.']},
 armonica:{de:'senalero',n:['La armónica abollada','The dented harmonica'],x:['La bengala jala a 1 zombi más.','The flare lures 1 more zombie.']},
 mira:{de:'tirador',n:['La mira rayada','The scratched scope'],x:['Tu propio disparo hace +2.','Your own shot deals +2.']},
 anilla:{de:'granadero',n:['La anilla de la granada','The grenade pin'],x:['Las explosiones hacen +1.','Explosions deal +1.']},
 mechero:{de:'lanzallamas',n:['El mechero','The lighter'],x:['Arder hace 3 de daño por ronda en vez de 2.','Burning deals 3 damage per round instead of 2.']},
 cartuchos:{de:'escopetero',n:['Los cartuchos rojos','The red shells'],x:['Empiezas cada pelea con +10 de munición.','You start each fight with +10 ammo.']},
 eslabon:{de:'ametrallador',n:['El eslabón de la cinta','The belt link'],x:['En la ronda 1 de cada pelea nadie se te cuela.','In round 1 of each fight nobody slips through to you.']},
 pala:{de:'zapador',n:['Su pala','His shovel'],x:['El soldado del frente centro tiene Blindaje 1.','The front-center soldier has Armor 1.']},
 brazalete:{de:'camillero',n:['Su brazalete','His armband'],x:['Cada pelea ganada cura 1 a todos tus soldados.','Every fight you win heals all your soldiers by 1.']}};
if(NV)AMU.brujula={n:['La brújula rota','The broken compass'],x:['Empiezas cada pelea con una trampa de tu baraja, al azar, ya puesta.','You start each fight with a random trap from your deck already set.']};const AMU_GEN=Object.keys(AMU).filter(k=>!AMU[k].de),amu=k=>!!(P&&P.amu&&P.amu.includes(k)),blindDe=u=>u.acido>0?0:u.blind+u.fijo+(u.pos===1&&amu('pala')?1:0)+prB(u);
function legar(s){const k=Object.keys(AMU).find(k=>AMU[k].de===s.cl);if(!k||amu(k)||(P.legado||[]).some(o=>o.k===k))return;(P.legado=P.legado||[]).push({k,nom:s.nom})}
function soltarAmu(){const f=AMU_GEN.filter(k=>!amu(k)&&!(P.legado||[]).some(o=>o.k===k));if(f.length)(P.legado=P.legado||[]).push({k:elige(f),elite:1})}
function tomarAmu(suelta){const o=P.legado&&P.legado[0];if(!o)return;P.amu=P.amu||[];if(suelta!=null&&suelta>=0&&suelta<P.amu.length)P.amu.splice(suelta,1);if(P.amu.length<T.amuMax&&!P.amu.includes(o.k))P.amu.push(o.k);P.legado.shift();son(sVuelta);guardar();pintar()}
function dejarAmu(){if(P.legado)P.legado.shift();guardar();pintar()}
const amuLista=()=>sinLista2()+`<h2>${D('AMULETOS','AMULETS')} ${(P.amu||[]).length}/${T.amuMax}</h2>`+((P.amu||[]).length?P.amu.map(k=>`<p><b>${D(...AMU[k].n)}.</b> ${D(...AMU[k].x)}</p>`).join(''):`<p>${D(`No cargas ninguno. Los sueltan los élites, y cada soldado deja el suyo al caer. Solo caben ${T.amuMax}.`,`You carry none. Elites drop them, and each soldier leaves his own when he falls. Only ${T.amuMax} fit.`)}</p>`);
const sinLista2=()=>'';
function pLegado(){const o=P.legado[0],A=AMU[o.k],mios=P.amu||[],lleno=mios.length>=T.amuMax;
 const intro=o.elite?D('Entre lo que quedó del élite había algo que no era suyo:','Among what was left of the elite there was something that was not his:'):D(`<b>${esc(o.nom)}</b> cayó. El demonio se lleva su nombre, pero entre sus cosas quedó:`,`<b>${esc(o.nom)}</b> fell. The demon takes his name, but among his things was:`);
 return `<div class="cModal"><div class="caja"><h2>${o.elite?D('BOTÍN DEL ÉLITE','ELITE LOOT'):D('LO QUE DEJÓ','WHAT HE LEFT')}</h2><p>${intro}</p><p class="amuL"><b>${D(...A.n)}</b><br>${D(...A.x)}</p>`+
  (lleno?`<p>${D(`Ya cargas ${T.amuMax}. Para guardarlo, suelta uno:`,`You already carry ${T.amuMax}. To keep it, drop one:`)}</p><div class="ops">${mios.map((k,i)=>`<button class="chico" data-a="amuCambia" data-i="${i}">${D('SOLTAR','DROP')}: ${D(...AMU[k].n)}</button>`).join('')}</div>`:'')+
  `<div class="ops">${lleno?'':`<button class="rojo" data-a="amuSi">${D('GUARDARLO','KEEP IT')}</button>`}<button class="chico" data-a="amuNo">${D('DEJARLO','LEAVE IT')}</button></div></div></div>`}
const pasDe=s=>s.pas&&(PASIVAS_C[s.cl]||[]).find(o=>o[0]===s.pas),tiene=(u,k)=>!!u&&!u.pancho&&u.s.pas===k&&!fatBl(u.s,'pas:'+k);
const curaDe=u=>(CL[u.cl].cura||0)+(tiene(u,'manos')?2:0),robados=()=>C&&T.jefeNom?C.mesa.filter(u=>u.s.hp>0&&u.pancho).length:0,atqZ=z=>Math.max(0,(kz0(z).marea?mareaAtq(z):z.atq)-(z.supr||0)-(z.quema>0&&C&&T.rangos&&enPie().some(x=>tieneP(x,'cortina'))?1:0)-(z.prov>0&&z.humo?1:0)-(z.quema>0&&C&&C.humoN?1:0)+((grupoDe(z)||[]).some(x=>x!==z&&x.hp>0&&kz(x).oficial)?1:0)+(z.jefe?robados():0));
function veterania(s,nuevos){
 if(s.pel>=T.vetRas&&!s.ras){s.ras=elige(Object.keys(RASGOS).filter(k=>(!RASGOS[k].dano||UN_GOLPE[s.cl])&&(k!=='racha'||T.racha>0)));nuevos.push([s.id,'ras'])}
 if(s.pel>=T.vetPas&&!s.pas&&!(P.asc||[]).includes(s.id))(P.asc=P.asc||[]).push(s.id);
 if(s.pel>=T.vetApo&&!s.apo){s.apo=elige(APODOS[famDe(s.cl)]);s.hpMax++;s.hp++;nuevos.push([s.id,'apo'])}}
function elegirPasiva(id,j){const s=P.plantel.find(x=>x.id===id);if(s&&!s.pas&&PASIVAS_C[s.cl][j])s.pas=PASIVAS_C[s.cl][j][0];P.asc=(P.asc||[]).filter(x=>x!==id);son(sVuelta);guardar();pintar()}
const UNION=()=>!!(window.HORDA&&HORDA.union);
const INICIAL=[['Thomas Miller','senalero','D'],['Kaminski','tirador','D'],['Dupree','escopetero','E'],['Luján','camillero','D'],['El Viejo','zapador','C']];
const APELLIDOS=['Baker','Rossi','Novak','Murphy','Schmidt','Hernández','Johnson','Kowal','Petrov','Dubois','Larsen','Morales','Whitaker','Okonski','Tanner','Reid'];
const CLASES_REC=['granadero','lanzallamas','ametrallador','escopetero','granadero','tirador','zapador','senalero','camillero','ametrallador','lanzallamas'];
const corto=n=>n.split(' ').pop();
// ---------- formación (anexos de Raúl, 14-dic): 3 puestos al frente (0 izq, 1 centro, 2 der) y 2 en retaguardia (3 izq, 4 der) ----------
const TRAZ={tirador:1,escopetero:1,senalero:1},CORTO={escopetero:1,lanzallamas:1,zapador:1},ATRAS={tirador:1,camillero:1,granadero:1};   // CORTO: solo atacan desde el frente
const PCOL=[0,1,2,0,2],ADY={0:[1,3],1:[0,2],2:[1,4],3:[0,4],4:[2,3]};
const PNOM=[['frente izquierdo','front left'],['frente central','front center'],['frente derecho','front right'],['retaguardia izquierda','rear left'],['retaguardia derecha','rear right']];
// ---------- ETAPA 1 «ELEGIR IMPORTA» (16-dic, doc «Familias al máximo»): gustos de combate, reserva de 1, bengala verde (relevo), «conviene llevar» y elegir a tus 5 ----------
// GUSTOS DE COMBATE: cada soldado nace con un puesto preferido (s.gp, 0..4), siempre uno desde el que su clase puede atacar. En cualquier puesto sirve igual;
// en el suyo, las familias que atacan hacen T.gustoDano más y las que aguantan o apoyan (GUSTO_VIDA) tienen T.gustoVida más de vida mientras sigan ahí.
// La pasiva rara «En su sitio» (PR.sulugar) duplica el bono, solo para quien la tiene. Perilla T.gusto (con ?prueba viene en 0).
const GUSTO_VIDA={zapador:1,camillero:1,senalero:1};
function gpPon(s){if(!s||STAFF[s.cl])return s;const op=SOLO_ATRAS[s.cl]?[3,4]:CORTO[s.cl]?[0,1,2]:[0,1,2,3,4];if(s.gp==null)s.gp=op[rnd(op.length)];
 if(s.gm===undefined){const m=SOLO_ATRAS[s.cl]?[]:op.filter(p=>p!==s.gp);s.gm=m.length?m[rnd(m.length)]:null}return s}
const malOn=u=>!!T.gusto&&!!T.gustoMal&&!!u&&!u.pancho&&!!u.s&&u.s.gm!=null&&u.pos===u.s.gm&&!gpVale(u.s,u.pos);
const gustoOn=u=>!!T.gusto&&!!u&&!u.pancho&&!!u.s&&u.s.gp!=null&&gpVale(u.s,u.pos),gustoX=s=>prTiene(s,'sulugar')?2:1;
const gustoD=(u,area)=>{if(malOn(u))return GUSTO_VIDA[famDe(u.cl)]?0:-T.gustoDano;if(!gustoOn(u)||GUSTO_VIDA[famDe(u.cl)])return 0;const b=T.gustoDano*gustoX(u.s);return area?carMit(b):b};
const gustoFila=(u,L,area)=>{const g=gustoD(u,area);if(g>0)L.push(['+'+g,D('su puesto preferido','his favorite post')]);else if(g<0)L.push(['−'+(-g),D('su puesto malo','his bad post')])};
// la vida extra se da una vez por pelea, al pisar su puesto; si se va de ahí pierde lo que le quede por encima de su máximo y ya no vuelve en esa pelea.
// s.gx guarda cuánto trae puesto, para quitárselo aunque la pelea se corte (cerrar el juego, retirada).
function gxFuera(s){if(s&&s.gx){s.hpMax-=s.gx;if(s.hp>s.hpMax)s.hp=s.hpMax;delete s.gx}return s}
const gxLimpia=()=>{if(P&&P.plantel)P.plantel.forEach(s=>{gxFuera(s);qxFuera(s)})};
function gustoDa(u){if(malOn(u)&&GUSTO_VIDA[famDe(u.cl)]&&!u.gV&&u.s.hp>0){const s=u.s,v=Math.min(T.gustoVida,s.hpMax-1);if(v>0){u.gV=1;s.gx=-v;s.hpMax-=v;if(s.hp>s.hpMax)s.hp=s.hpMax;if(!turbo)setTimeout(()=>splat('u'+s.id,'−'+v,'txt'),160)}return}if(!gustoOn(u)||!GUSTO_VIDA[famDe(u.cl)]||u.gV||!(u.s.hp>0))return;const v=T.gustoVida*gustoX(u.s),s=u.s;u.gV=1;s.gx=v;s.hpMax+=v;s.hp+=v;if(!turbo)setTimeout(()=>splat('u'+s.id,'+'+v,'cura'),160)}
const quimN=()=>!T.quim||!C?0:enPie().filter(u=>!u.pancho&&gustoOn(u)).length;
const quimD=(u,area)=>!T.quim||!u||u.pancho||quimN()<3?0:1;
const quimFila=(u,L)=>{if(quimD(u))L.push(['+1',D('química de grupo ('+quimN()+'/5 en su puesto)','squad chemistry ('+quimN()+'/5 at their post)')])};
function qxFuera(s){if(s&&s.qx){s.hpMax-=s.qx;if(s.hp>s.hpMax)s.hp=s.hpMax;delete s.qx}return s}
function quimRev(){if(!T.quim||!C)return;const n=quimN();
 if(n>=3&&!C.q3){C.q3=1;if(!turbo)aviso(D('¡Química de grupo! Tres en su puesto preferido: todos pegan +1.','Squad chemistry! Three at their favorite post: everyone hits +1.'))}
 if(n>=5&&!C.q5){C.q5=1;enPie().filter(u=>!u.pancho).forEach(u=>{const s=u.s;s.qx=(s.qx||0)+1;s.hpMax++;s.hp++;if(!turbo)setTimeout(()=>splat('u'+s.id,'+1','cura'),200)});if(!turbo)aviso(D('¡Química completa! Los cinco en su puesto: +1 de vida a cada uno.','Full chemistry! All five at their post: +1 health each.'))}}
const quimForm=()=>{if(!T.quim||!C||!C.form)return '';const n=C.orden.map(id=>P.plantel.find(x=>x.id===id)).filter(s=>s&&gpVale(s,C.form[s.id])).length;return ` <small class="quim ${n>=3?'on':''}">${D('Química','Chemistry')} ${n}/5</small>`};
function gustoPos(...L){L.forEach(x=>{if(!x||x.pancho)return;if(x.gV===1&&x.s.gx<0){if(!malOn(x)){gxFuera(x.s);x.gV=0}}else if(x.gV===1&&!gustoOn(x)){x.gV=2;gxFuera(x.s)}gustoDa(x)});quimRev()}
const gpMal=(s,p)=>!!T.gustoMal&&!!s&&s.gm!=null&&p===s.gm&&!gpVale(s,p);
const gpTag=(s,pos)=>!T.gusto||!s||s.gp==null?'':`<i class="gp ${gpVale(s,pos)?'on':gpMal(s,pos)?'mal':''}">${[3,0,1,2,4].map(p=>`<u class="${p>2?'r':''} ${gpVale(s,p)?'y':gpMal(s,p)?'m':''}"></u>`).join('')}</i>`;
const gustoTxt=s=>!T.gusto||!s||s.gp==null?'':`<p><b>${D('Puesto preferido','Favorite post')}:</b> ${rasgoDe(s)?D(...RASGO_N[rasgoDe(s)])+([0,1,2,3,4].some(p=>gpVale(s,p))?'':D(' <b>(en este terreno no hay)</b>',' <b>(this ground has none)</b>')):D(...PNOM[s.gp])}. ${GUSTO_VIDA[famDe(s.cl)]?D(`Ahí tiene ${T.gustoVida*gustoX(s)} más de vida mientras no se mueva de su puesto.`,`There he has ${T.gustoVida*gustoX(s)} more health for as long as he holds it.`):D(`Ahí hace ${T.gustoDano*gustoX(s)} más de daño.`,`There he deals ${T.gustoDano*gustoX(s)} more damage.`)}</p>${T.gustoMal&&s.gm!=null&&!gpVale(s,s.gm)?`<p><b>${D('Puesto malo','Bad post')}:</b> ${D(...PNOM[s.gm])}. ${GUSTO_VIDA[famDe(s.cl)]?D(`Ahí tiene ${T.gustoVida} menos de vida mientras siga en él.`,`There he has ${T.gustoVida} less health for as long as he stays.`):D(`Ahí hace ${T.gustoDano} menos de daño.`,`There he deals ${T.gustoDano} less damage.`)}</p>`:''}`;
// el bot: manda a cada quien a su puesto preferido si está libre o si el que lo ocupa no lo prefiere (y sin mandar atrás a uno que solo ataca desde el frente)
function botGusto(){const van=C.orden.map(id=>P.plantel.find(s=>s.id===id));for(const s of van){const a=C.form[s.id],g=s.gp==null?null:gpMeta(s);if(g==null||gpVale(s,a))continue;const t=van.find(x=>C.form[x.id]===g);if(t&&(gpVale(t,g)||(CORTO[t.cl]&&a>2)||(SOLO_ATRAS[t.cl]&&a<3)))continue;C.form[s.id]=g;if(t)C.form[t.id]=a}
 if(T.gustoMal)for(const s of van){const a=C.form[s.id];if(!gpMal(s,a))continue;const cabe=(x,p)=>!(CORTO[x.cl]&&p>2)&&!(SOLO_ATRAS[x.cl]&&p<3);
  const t=van.find(x=>x!==s&&!gpVale(x,C.form[x.id])&&cabe(x,a)&&cabe(s,C.form[x.id])&&!gpMal(x,a)&&!gpMal(s,C.form[x.id]));if(t){C.form[s.id]=C.form[t.id];C.form[t.id]=a}}}
// RESERVA DE 1: sales con T.salidaMax y uno más (P.res) que no pelea; en el informe lo cambias por cualquiera, y si llegas con menos de T.salidaMax entra solo a cubrir la baja. Perilla T.resv.
const resS=()=>{if(!T.resv||!P||P.res==null)return null;const s=P.plantel.find(x=>x.id===P.res);return s&&!s.caido&&s.hp>0&&!P.van.includes(s.id)?s:null};
function resCubre(){const r=resS();if(!r)return null;P.van=P.van.filter(id=>vivosP().some(s=>s.id===id));if(P.van.length>=T.salidaMax)return null;P.van.push(r.id);P.res=null;P.stats.reservas=(P.stats.reservas||0)+1;return r.nom}
// el que entra hereda el puesto del que sale; si solo ataca desde el frente y le tocó atrás, pasa a un hueco del frente o cambia con uno que sí alcanza desde atrás
function formaCorto(id){formaAtras(id);const s=P.plantel.find(x=>x.id===id);if(!C||!s||!CORTO[s.cl]||!(C.form[id]>2))return;const lib=[0,1,2].find(p=>!Object.values(C.form).includes(p));if(lib!=null){C.form[id]=lib;return}
 const o=C.orden.map(i=>P.plantel.find(x=>x.id===i)).filter(x=>x&&x.id!==id&&C.form[x.id]<3&&!CORTO[x.cl]).sort((a,b)=>(ATRAS[b.cl]?1:0)-(ATRAS[a.cl]?1:0))[0];if(o){const q=C.form[o.id];C.form[o.id]=C.form[id];C.form[id]=q}}
function resCambia(id){const r=resS(),k=P.van.indexOf(id);if(!r||!C||fase!=='informe'||k<0)return false;
 P.van[k]=r.id;P.res=id;const o=C.orden.indexOf(id);if(o>=0)C.orden[o]=r.id;C.form[r.id]=C.form[id];delete C.form[id];formaCorto(r.id);C.swap=null;C.resSel=0;C.resEntra=null;
 P.stats.reservas=(P.stats.reservas||0)+1;son(sVuelta);guardar();pintar();return true}
// BENGALA VERDE (relevo): con un Señalero en la salida pides al búnker que alguien venga a cambiar a uno de los tuyos, herido o sano. Cuántas por salida: el rango del Señalero (T.relBeng). Perilla T.rel.
const relSen=()=>!T.rel||!P||!P.fuera?null:P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0&&s.cl==='senalero').sort((a,b)=>RG.indexOf(b.rg)-RG.indexOf(a.rg))[0]||null;
const relQuedan=()=>{const s=relSen();return s?Math.max(0,(T.relBeng[s.rg]||1)-(P.relUso||0)):0};
const relBanca=()=>vivosP().filter(s=>!P.van.includes(s.id)&&s.id!==P.res&&libreS(s));
function relHacer(sale,entra){const k=P.van.indexOf(sale),r=!!T.resv&&P.res===sale,a=P.plantel.find(s=>s.id===sale),b=relBanca().find(s=>s.id===entra);if((k<0&&!r)||!a||!b||relQuedan()<1)return false;
 if(r)P.res=entra;else{P.van[k]=entra;if(C&&fase==='informe'){const o=C.orden.indexOf(sale);if(o>=0)C.orden[o]=entra;C.form[entra]=C.form[sale];delete C.form[sale];formaCorto(entra);C.swap=null;C.resSel=0}}
 P.relUso=(P.relUso||0)+1;P.stats.relevos=(P.stats.relevos||0)+1;return [a,b]}
let RELV=null;
function relPinta(){const viv=s=>s&&!s.caido&&s.hp>0,van=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(viv),r=resS(),sen=relSen(),q=relQuedan();
 if(!RELV||!sen||q<1||!relBanca().length){modal=null;RELV=null;return pintar()}
 const sale=RELV.q!=null?P.plantel.find(s=>s.id===RELV.q):null;
 modal={no:1,t:D('BENGALA VERDE','GREEN FLARE'),x:(sale?D(`<b>${esc(corto(sale.nom))}</b> vuelve al búnker. ¿Quién viene a relevarlo?`,`<b>${esc(corto(sale.nom))}</b> goes back to the bunker. Who comes to relieve him?`):D(`<b>${esc(corto(sen.nom))}</b> dispara la bengala verde y el búnker manda un relevo. ¿A quién mandas de regreso?`,`<b>${esc(corto(sen.nom))}</b> fires the green flare and the bunker sends a relief. Who do you send back?`))+
  `</p><div class="cRelF">${(sale?relBanca():van.concat(r?[r]:[])).map(s=>fichaSold(s,T.resv&&P.res===s.id?'res':'',{a:sale?'relP':'relQ',tag:T.resv&&P.res===s.id?D('RESERVA','RESERVE'):''})).join('')}</div><p class="chi">`+D(`A ${esc(corto(sen.nom))} le ${q===1?'queda':'quedan'} <b>${q}</b> en esta salida; depende de su rango.`,`${esc(corto(sen.nom))} has <b>${q}</b> left this outing; it depends on his rank.`)};pintar()}
function relAbre(){if(ocupado||fase==='pelea')return;RELV={q:null};relPinta()}
function relElige(id){if(!RELV)return;if(RELV.q==null){RELV.q=id;son(sVuelta);return relPinta()}
 const r=relHacer(RELV.q,id);RELV=null;modal=null;
 if(r){modal={t:D('RELEVO','RELIEF'),x:D(`<b>${esc(corto(r[0].nom))}</b> volvió al búnker. <b>${esc(corto(r[1].nom))}</b> (${CL[r[1].cl].n[0]}) llegó a relevarlo.`,`<b>${esc(corto(r[0].nom))}</b> went back to the bunker. <b>${esc(corto(r[1].nom))}</b> (${CL[r[1].cl].n[1]}) came to relieve him.`)};son(sDesliz);guardar()}pintar()}
const relBoton=()=>{if(!T.rel||!relSen())return '';const q=relQuedan();return `<button class="chico beng" data-a="relv" ${q>0&&relBanca().length?'':'disabled'}>${D('BENGALA VERDE','GREEN FLARE')} <b>${q}</b></button>`};
// el renglón de reserva y relevo del informe
function infRes(){if(!T.resv&&!T.rel)return '';const r=resS(),sen=relSen(),q=relQuedan();
 const a=r?`<button class="chico cres ${C.resSel?'sel':''}" data-a="resv"><b>R</b> ${esc(corto(r.nom))} · ${D(...CL[r.cl].n)} · ♥ ${r.hp}</button>`:T.resv?`<span>${D('Sin reserva.','No reserve.')}</span>`:'';
 const b=T.rel&&sen?`<button class="chico cres beng" data-a="relv" ${q>0&&relBanca().length?'':'disabled'}>${D('BENGALA VERDE','GREEN FLARE')} <b>${q}</b></button>`:'';
 const t=C.resSel?D('ahora toca al soldado que sale','now tap the soldier who steps out'):C.resEntra?D(`${esc(corto(C.resEntra))} entró a cubrir la baja`,`${esc(corto(C.resEntra))} stepped in to fill the gap`):r?D('toca la reserva y luego al soldado que cambias','tap the reserve, then the soldier to swap'):'';
 return `<h3>${D('RESERVA Y RELEVO','RESERVE AND RELIEF')} <small>${t}</small></h3><div class="cRes">${a}${b}</div>`}
// el bot: mete la reserva por el más golpeado (gratis) y gasta la bengala verde cuando uno va muy mal y en el búnker hay alguien entero
function botCambios(){const viv=s=>s&&!s.caido&&s.hp>0,fr=s=>s.hp/s.hpMax,van=()=>P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(viv);
 const r=resS();if(r){const v=van(),peor=v.slice().sort((a,b)=>fr(a)-fr(b))[0];
  if(v.length<T.salidaMax)resCubre();else if(peor&&fr(peor)<=.5&&fr(r)>=fr(peor)+.25){P.van[P.van.indexOf(peor.id)]=r.id;P.res=peor.id;P.stats.reservas=(P.stats.reservas||0)+1}}
 if(T.rel&&T.botRel&&relQuedan()>0){const v=van(),sens=v.filter(s=>s.cl==='senalero').length,peor=v.filter(s=>s.cl!=='senalero'||sens>1).sort((a,b)=>fr(a)-fr(b))[0],mejor=relBanca().sort((a,b)=>fr(b)-fr(a))[0];
  if(peor&&mejor&&fr(peor)<=.4&&fr(mejor)>=.7)relHacer(peor.id,mejor.id)}}
// «CONVIENE LLEVAR»: qué familias responden mejor a lo que el Explorador vio. Solo cuenta a los enemigos cuya reacción ya conoces. Perilla T.conv.
// bandera del zombi (ZC o afijo de élite) -> si: clases que convienen · no: clases que mejor no · x: por qué
const CONV={
 acor:{si:['granadero','lanzallamas','zapador'],x:['las balas le hacen 2 menos; la explosión, el fuego y el filo le entran completos','bullets deal 2 less to it; blast, fire and blade land in full']},
 puerta:{si:['granadero','lanzallamas','zapador'],x:['cubre de las balas a su agrupación; la explosión, el fuego y el filo pasan por un lado','it shields its cluster from bullets; blast, fire and blade go around']},
 enj:{si:['lanzallamas','granadero','ametrallador'],x:['un golpe a ellas solas les quita 1; lo que le pega a toda la agrupación les entra completo','a hit on them alone takes 1; whatever hits the whole cluster lands in full']},
 cad:{si:['escopetero','ametrallador','granadero'],x:['hay que pegarles a los dos a la vez: la escopeta entre ambos o un arma de agrupación','you must hit both at once: the shotgun between them or a cluster weapon']},
 dinam:{si:['ametrallador','tirador'],x:['suprimido no explota, y si lo matas antes de su turno revienta entre los suyos','suppressed it does not blow, and killed before its turn it bursts among its own']},
 tope:{si:['lanzallamas','ametrallador'],x:['ningún golpe le quita más de 3: le ganan los golpes chicos y lo que quema ronda tras ronda','no hit takes more than 3 from it: small hits and burning wear it down']},
 luz:{si:['escopetero','granadero'],x:['mientras viva nadie se oculta y desde atrás se pega 1 menos: hay que quitarlo pronto','while it lives no one hides and the rear deals 1 less: take it out early']},
 bend:{si:['tirador','escopetero'],x:['su agrupación no arde ni queda suprimida: quítalo primero, de un golpe fuerte','its cluster cannot burn or be suppressed: remove it first with one strong hit']},
 jam:{si:['tirador','escopetero'],x:['mientras viva tienes 1 de Mando menos: quítalo primero','while it lives you have 1 less Command: remove it first']},
 oficial:{si:['tirador','escopetero'],x:['mientras viva los demás de su agrupación pegan 1 más: quítalo primero','while it lives the rest of its cluster hits 1 harder: remove it first']},
 entierra:{si:['tirador','escopetero'],x:['se cura cuando muere otro de su agrupación: mátalo antes, de un golpe fuerte','it heals when another of its cluster dies: kill it first with one strong hit']},
 ciego:{si:['zapador','lanzallamas'],x:['solo ataca si esa ronda le dispararon o le explotó algo; el filo y el fuego no lo despiertan','it only attacks if shot at or blasted that round; blade and fire do not wake it']},
 infil:{si:['senalero','tirador'],x:['va por tu retaguardia: la bengala roja puede jalarlo hacia el Señalero, y a un Tirador oculto no lo ve','it goes for your rear: the red flare can pull it to the Signalman, and it cannot see a hidden Marksman']},
 madre:{si:['lanzallamas','granadero'],x:['suelta Ratas cada ronda: el fuego y las explosiones las barren','it drops Rats every round: fire and blasts sweep them']},
 brecha:{si:['zapador'],x:['se cuela si el frente de su sector queda vacío: un Zapador ahí tapa el hueco y aguanta','it slips through if the front of its sector is empty: a Sapper there plugs the gap and holds']},
 sangra:{si:['camillero'],x:['deja sangrando a quien hiere: curarlo corta el sangrado','it leaves its victim bleeding: healing stops it']},
 acido:{si:['camillero'],x:['su ácido deshace el blindaje y las mejoras: curar al soldado lo limpia','its acid melts armor and upgrades: healing the soldier clears it']},
 perf:{si:['camillero'],x:['ignora el blindaje: lo que pega, entra','it ignores armor: what it hits, lands']},
 vol:{no:['granadero'],x:['si muere por explosión salen 2 Caminantes en su agrupación','if killed by a blast, 2 Walkers spawn in its cluster']},
 fenix:{no:['lanzallamas'],x:['si muere por fuego se levanta una vez, más fuerte','if killed by fire it rises once, stronger']},
 chill:{no:['senalero'],x:['si la bengala lo atrae, llama a un refuerzo','if the flare lures it, it calls a reinforcement']}};
const CONV_N={'El Remendado':{si:['tirador','escopetero'],x:['se remienda 3 cada vez que muere otro zombi: va primero, con golpes fuertes','it mends 3 whenever another zombie dies: it goes first, with strong hits']}};
function convDe(det){const si={},no={},ya={},pon=(o,c,z,x)=>{(o[c]=o[c]||[]).push([z,x])};
 det.forEach(z=>{if(ya[z.n]||!(P.visto[z.n]&&(P.reac[z.n]||(P.ident&&P.ident[z.n]))))return;ya[z.n]=1;const k=kz(z),L=Object.keys(CONV).filter(f=>k[f]).map(f=>T.tipos&&CONV_MAS[f]?Object.assign({},CONV[f],{si:CONV[f].si.concat(CONV_MAS[f])}):CONV[f]);if(CONV_N[z.n])L.push(CONV_N[z.n]);
  L.forEach(o=>{(o.si||[]).forEach(c=>pon(si,c,z,o.x));(o.no||[]).forEach(c=>pon(no,c,z,o.x))})});
 if(T.exTer&&T.tablero&&T.rasgo&&C&&!C.dmG&&C.tipo!=='jefe'){const c=tbCuenta(tbCual());
  if(c.alto)pon(si,'tirador',null,[c.alto===1?'hay un punto alto de tu lado: ahí rinde más':'hay '+c.alto+' puntos altos de tu lado: ahí rinde más',c.alto===1?'there is high ground on your side: he does better there':'there are '+c.alto+' high posts on your side: he does better there']);
  else pon(no,'tirador',null,['no hay punto alto de tu lado: no encuentra su puesto preferido','there is no high ground on your side: he finds no favorite post']);
  if(T.tipos)['mortero','pesada'].forEach(k=>{if(!CL[k])return;if(c.pozo)pon(si,k,null,['hay pozo atrás: ahí rinde más','there is a rear dugout: he does better there']);else pon(no,k,null,['atrás no hay pozo: no encuentra su puesto preferido','there is no rear dugout: he finds no favorite post'])})}
 return {si,no}}
const convEst=c=>{const viv=s=>s&&!s.caido&&s.hp>0,r=resS();return P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(viv).some(s=>s.cl===c)?'va':r&&r.cl===c?'rs':relBanca().some(s=>s.cl===c)?'bk':''};
function convLinea(det){if(!T.conv)return '';const o=convDe(det),ks=Object.keys(o.si).sort((a,b)=>o.si[b].length-o.si[a].length).slice(0,4),kn=Object.keys(o.no);if(!ks.length&&!kn.length)return '';
 const chip=(c,m)=>{const e=convEst(c);return `<button class="chico cconv ${m?(e==='va'?'mal':'malo'):e}" data-a="conv" data-id2="${c}"><i style="background-image:url(${CL[c].img})"></i>${D(...CL[c].n)}${!m&&e?` <b>${({va:'✓',rs:'R',bk:'B'})[e]}</b>`:''}</button>`};
 return `<div class="cConv">${ks.length?`<h4>${D('CONVIENE LLEVAR','WORTH BRINGING')}</h4>${ks.map(c=>chip(c,0)).join('')}`:''}${kn.length?`<h4 class="mal">${D('MEJOR NO','BETTER NOT')}</h4>${kn.map(c=>chip(c,1)).join('')}`:''}</div>`}
function convZoom(c){if(!C||!CL[c])return '';const o=convDe(C.grupos.flat().filter(z=>C.inf.includes(z.id))),f=L=>(L||[]).map(q=>`<p><b>${q[0]?esc(nomZ(q[0])):D('Terreno','Ground')}:</b> ${D(...q[1])}.</p>`).join(''),e=convEst(c);
 return `<h2>${D(...CL[c].n)}</h2>${o.si[c]?`<p><b>${D('Conviene, porque:','Worth it, because:')}</b></p>${f(o.si[c])}`:''}${o.no[c]?`<p><b>${D('Mejor no, porque:','Better not, because:')}</b></p>${f(o.no[c])}`:''}<p class="chi">${e==='va'?D('Ya lo llevas en esta salida.','You already have one on this outing.'):e==='rs'?D('Va de reserva: tócalo abajo y cámbialo por uno de los cinco.','He is your reserve: tap him below and swap him for one of the five.'):e==='bk'?D('Hay uno en el búnker: pídelo con la bengala verde.','There is one in the bunker: call him with the green flare.'):D('No tienes ninguno en el pelotón.','You have none in the platoon.')}</p>`}
// ELEGIR A TUS 5: al empezar hay dos caminos, el pelotón recomendado (el de siempre) o elegir 5 de los 8 tipos básicos, uno por familia. Se quedan contigo toda la campaña (s.ini). Perilla T.elige5.
const INI_FAM=['tirador','granadero','lanzallamas','escopetero','ametrallador','zapador','camillero','senalero'],INI_NOM={senalero:'Thomas Miller',tirador:'Kaminski',escopetero:'Dupree',camillero:'Luján',zapador:'El Viejo'};
const INI_TX={tirador:['7 de bala a uno. Entra oculto.','7 bullet to one. Enters hidden.'],granadero:['Granada: 4 a toda una agrupación. Lleva 2 por pelea.','Grenade: 4 to a whole cluster. Carries 2 per fight.'],
 lanzallamas:['2 de fuego a la agrupación y la deja ardiendo. Solo al frente.','2 fire to a cluster and leaves it burning. Front only.'],escopetero:['6 de bala; puede repartir entre dos. Solo al frente.','6 bullet; can split between two. Front only.'],
 ametrallador:['2 de bala a la agrupación; los que hiere pegan menos.','2 bullet to a cluster; those he hits strike weaker.'],zapador:['Sacos: Blindaje 1 para él y el de al lado. Pala: 3. Solo al frente.','Sandbags: Armor 1 for him and his neighbor. Shovel: 3. Front only.'],
 camillero:['Cura 3 a un compañero o a ti. El pelotón sana más cada noche.','Heals 3 on a comrade or you. The platoon heals more each night.'],capellan:['Cura 2 y le quita el sangrado y el ácido a toda su fila. O dispara su pistola: 2 de bala.','Heals 2 and clears bleeding and acid from his whole row. Or fires his pistol: 2 bullet.'],senalero:['Bengala roja: jala hasta 3 zombis hacia él. Blindaje 2.','Red flare: pulls up to 3 zombies to him. Armor 2.']};
function pInicio(){const I=P.inicio,un=!!P.union,corto=n=>n.startsWith('El ')?n.slice(3):n.split(' ').pop(),esq='<i class="esq a"></i><i class="esq b"></i><i class="esq c"></i><i class="esq d"></i>';
 const n=INICIAL.length,abanico=INICIAL.map((a0,k)=>{const a=T.camBunker&&a0[1]==='camillero'?[CAP_NOM,'capellan',a0[2]]:a0,cl=a[1],oro=un&&cl==='senalero',r=((k-(n-1)/2)*4.5).toFixed(1),y=(Math.abs(k-(n-1)/2)*.45).toFixed(2);
  return `<div class="cIC ${oro?'oro':''}" style="--r:${r}deg;--y:${y}em">${oro?`<b class="ya">${D('YA VA CONTIGO','ALREADY WITH YOU')}</b>`:''}<span class="no">${esc(corto(a[0]))}</span><i class="fo" style="background-image:url(${CL[cl].img})"></i><span class="ro">${D(...CL[cl].n)}</span></div>`}).join('');
 const rej=INI_FAM.map(cl=>{const sel=I.sel.includes(cl),fijo=un&&cl==='senalero';
  return `<div class="cIC ch ${sel?'sel':''} ${fijo?'fijo':''} ${I.ver===cl?'ver':''}" data-a="iniCl" data-id2="${cl}"><i class="fo" style="background-image:url(${CL[iniCl(cl)].img})"></i><span class="ro">${D(...CL[iniCl(cl)].n)}</span>${sel?'<b class="ok">✓</b>':''}</div>`}).join('');
 const v=I.ver&&CL[iniCl(I.ver)],desc=v?`<b>${D(...v.n)}${un&&I.ver==='senalero'?' · Thomas Miller':''}:</b> ${un&&I.ver==='senalero'?D('te sacó del cráter; ya va contigo.','he pulled you out of the crater; he is already with you.'):D(...INI_TX[iniCl(I.ver)])}`:D('Toca una carta para elegirla y ver qué hace.','Tap a card to pick it and see what it does.');
 return `<div class="cIni2"><h2>${D('¿CON QUIÉN SALES?','WHO GOES OUT WITH YOU?')}</h2><p class="sub">${D('Estos cinco se quedan contigo toda la campaña, a menos que caigan.','These five stay with you for the whole campaign, unless they fall.')}${T.camBunker?' '+D('<b>Luján</b>, el Camillero, se queda en la enfermería del búnker.','<b>Luján</b>, the Stretcher bearer, stays in the bunker infirmary.'):''}</p>${un?`<p class="mil">${D('Miller ya está contigo: él te sacó del cráter.','Miller is already with you: he pulled you out of the crater.')}</p>`:''}
  <div class="pans"><div class="cPan">${esq}<h3>${D('PELOTÓN RECOMENDADO','RECOMMENDED PLATOON')}</h3><p class="s">${D('Si todavía no conoces las familias','If you do not know the families yet')}</p><div class="abanico">${abanico}</div><button class="bPl rojo" data-a="iniRec">${D('SALIR CON ESTOS','GO WITH THESE')}</button></div>
  <div class="cPan">${esq}<h3>${D('ELEGIR A MIS 5','PICK MY 5')}</h3><p class="s">${D('Uno por familia, entre los 8 tipos básicos','One per family, from the 8 basic types')}</p><div class="rej">${rej}</div><button class="bPl osc" data-a="iniOk" ${I.sel.length===5?'':'disabled'}>${I.sel.length===5?D('SALIR CON MIS 5','GO WITH MY 5'):D(`ELEGIDOS ${I.sel.length}/5`,`PICKED ${I.sel.length}/5`)}</button></div></div>
  <div class="pie"><button class="bPl osc chi" data-a="cerrar">${D('MENÚ','MENU')}</button><p class="desc">${desc}</p></div></div>`}
const AYUDA1=()=>!(T.gusto||T.resv||T.rel||T.conv)?'':D(`<p><b>Puesto preferido:</b> cada soldado tiene un puesto donde rinde más; la figura de cinco cuadros de su ficha lo marca en amarillo. En cualquier puesto sirve igual. En el suyo, los que atacan hacen ${T.gustoDano} más de daño, y Zapadores, Camilleros y Señaleros tienen ${T.gustoVida} más de vida mientras no se muevan de ahí.</p><p><b>Reserva:</b> además de los ${T.salidaMax} que salen puedes llevar a uno de reserva. No pelea, pero en el informe lo cambias por cualquiera, y si llegas con menos de ${T.salidaMax} entra solo.</p><p><b>Bengala verde:</b> con un Señalero en la salida pides relevo al búnker, en el mapa o en el informe: mandas a uno de regreso y llega otro. Cuántas tienes por salida depende del rango del Señalero.</p><p><b>Conviene llevar:</b> el informe dice qué familias responden mejor a los enemigos cuya reacción ya conoces. ✓ ya lo llevas, R va de reserva, B está en el búnker.</p>`,
 `<p><b>Favorite post:</b> every soldier has a post where he does better; the five-square figure on his token marks it in yellow. He works the same anywhere. At his own, attackers deal ${T.gustoDano} more damage, and Sappers, Stretcher bearers and Signalmen have ${T.gustoVida} more health for as long as they hold it.</p><p><b>Reserve:</b> besides the ${T.salidaMax} who go out you may bring one in reserve. He does not fight, but in the report you can swap him for anyone, and if you arrive with fewer than ${T.salidaMax} he steps in by himself.</p><p><b>Green flare:</b> with a Signalman on the outing you call the bunker for relief, on the map or in the report: you send one back and another arrives. How many per outing depends on the Signalman's rank.</p><p><b>Worth bringing:</b> the report tells you which families answer best to the enemies whose reaction you already know. ✓ you have one, R is your reserve, B is in the bunker.</p>`);
// ---------- CONTRATOS, CAMAS, RELOJ Y OBSTÁCULOS (16-dic, doc «Familias al máximo») ----------
// CONTRATOS (perilla T.contrato): cada soldado cobra T.pagaDia raciones por día (T.pagaS los de rango S) y se le paga por T.pagaCada días, todos el mismo día.
// Al que no le pagas se va en T.pagaFuga días (s.seVa); puedes pagarle antes desde VER PELOTÓN. No cobran tus iniciales (s.ini) ni el que nació con «Lealtad».
// CAMAS: el búnker tiene T.camasN[nivel] camas (12, 16, 20); ampliarlo pide un Zapador vivo y raciones. LÍMITE: máximo T.famMax soldados por familia.
const cobraS=s=>!!T.contrato&&!!s&&!s.caido&&!s.ini&&s.car!=='lealtad',sueldo=s=>cobraS(s)?(s.rg==='S'?T.pagaS:T.pagaDia)*T.pagaCada:0;
const camas=()=>T.contrato?T.camasN[Math.min((P&&P.camasNv)||0,T.camasN.length-1)]:T.reserva,hayCama=()=>P.plantel.filter(s=>!s.caido).length<camas();
const famN=cl=>P.plantel.filter(s=>!s.caido&&PRF[s.cl]===PRF[cl]).length;
function recCl(){const L=T.contrato?CLASES_REC.filter(c=>famN(c)<T.famMax):CLASES_REC,c=elige(L.length?L:CLASES_REC);const ts=TIPOS_DE[c].filter(t=>!(T.recorte&&FUERA[t]));const r9=T.tipos&&ts.length&&Math.random()<T.tipoNuevo?elige(ts):c;return iniCl(r9)}
const nomina=()=>P.plantel.filter(cobraS).reduce((t,s)=>t+sueldo(s),0);
function contratosDia(){if(!T.contrato||!P.nota)return;if(P.pagaEn==null)P.pagaEn=P.dia+T.pagaCada;
 const idos=P.plantel.filter(s=>!s.caido&&s.seVa!=null&&P.dia>=s.seVa);
 idos.forEach(s=>{P.plantel.splice(P.plantel.indexOf(s),1);P.van=P.van.filter(i=>i!==s.id);if(P.res===s.id)P.res=null;P.stats.idos=(P.stats.idos||0)+1});
 if(idos.length){const n=idos.map(s=>esc(corto(s.nom))).join(D(' y ',' and '));P.nota.push(D(`<b>${n}</b> ${idos.length>1?'se fueron':'se fue'} en la noche. No hubo con qué pagar.`,`<b>${n}</b> left in the night. There was nothing to pay with.`))}
 if(P.dia>=P.pagaEn){P.pagaEn=P.dia+T.pagaCada;const L=P.plantel.filter(cobraS).sort((a,b)=>RG.indexOf(b.rg)-RG.indexOf(a.rg));
  P.plantel.forEach(s=>{if(!s.caido&&!s.ini&&s.car==='lealtad'&&!s.carV){s.carV=1;P.nota.push(D(`<b>${esc(corto(s.nom))}</b> no quiso cobrar: <b>Lealtad</b>.`,`<b>${esc(corto(s.nom))}</b> would not take pay: <b>Loyalty</b>.`))}});
  if(L.length){let q=P.rac;P.paga={si:{}};L.forEach(s=>{const c=sueldo(s);P.paga.si[s.id]=q>=c?1:0;if(q>=c)q-=c})}}}
function pagaCierra(){const g=P.paga;if(!g)return;let tot=0;const L=P.plantel.filter(s=>cobraS(s)&&g.si[s.id]!=null);L.forEach(s=>{if(g.si[s.id])tot+=sueldo(s)});if(tot>P.rac)return false;
 const no=[];L.forEach(s=>{if(g.si[s.id]){P.rac-=sueldo(s);delete s.seVa}else if(s.seVa==null){s.seVa=P.dia+T.pagaFuga;no.push(s)}});P.stats.paga=(P.stats.paga||0)+tot;P.paga=null;
 if(no.length&&P.nota)P.nota.push(D(`Sin paga: <b>${no.map(s=>esc(corto(s.nom))).join(', ')}</b>. ${no.length>1?'Se van':'Se va'} en ${T.pagaFuga} días si no le${no.length>1?'s':''} pagas antes (VER PELOTÓN).`,`Unpaid: <b>${no.map(s=>esc(corto(s.nom))).join(', ')}</b>. Leaving in ${T.pagaFuga} days unless you pay first (VIEW PLATOON).`));
 son(sVuelta);guardar();pintar();return true}
function pagaUno(id){const s=P.plantel.find(x=>x.id===id);if(!s||s.seVa==null||P.rac<sueldo(s))return false;P.rac-=sueldo(s);delete s.seVa;P.stats.paga=(P.stats.paga||0)+sueldo(s);son(sVuelta);guardar();zoom=pelLista();pintar();return true}
function pPaga(){const g=P.paga,L=P.plantel.filter(s=>cobraS(s)&&g.si[s.id]!=null),tot=L.reduce((t,s)=>t+(g.si[s.id]?sueldo(s):0),0);
 return `<div class="cModal"><div class="caja"><h2>${D('DÍA DE PAGA','PAYDAY')}</h2><p>${D(`Cada soldado cobra <b>${T.pagaDia}</b> ración por día (${T.pagaS} los de rango S) y se le paga por ${T.pagaCada} días. Al que no le pagues se va en ${T.pagaFuga} días. Tus iniciales no cobran. Toca a cada uno para decidir.`,`Each soldier takes <b>${T.pagaDia}</b> ration a day (${T.pagaS} for rank S), paid for ${T.pagaCada} days. Whoever goes unpaid leaves in ${T.pagaFuga} days. Your starters take no pay. Tap each one to decide.`)}</p>
 <div class="cPagaL">${L.map(s=>`<button class="chico cpg ${g.si[s.id]?'si':'no'}" data-a="pagaT" data-i="${s.id}"><i style="background-image:url(${fotoS(s)})"></i><span><b>${esc(corto(s.nom))}</b> · ${D(...CL[s.cl].n)} · ${s.pel>=T.verRango?s.rg:'?'}</span><em>${g.si[s.id]?D('SE QUEDA','STAYS'):D('SIN PAGA','UNPAID')} · ${sueldo(s)}</em></button>`).join('')}</div>
 <p><b>${D('Total','Total')}: ${tot}</b> · ${D('tienes','you have')} <b>${P.rac}</b> ${D('raciones','rations')}${tot>P.rac?` · <b style="color:#ff8a70">${D('no te alcanza','not enough')}</b>`:''}</p>
 <div class="ops"><button class="rojo" data-a="pagaOk" ${tot>P.rac?'disabled':''}>${D('PAGAR','PAY')} ${tot}</button></div></div></div>`}
function botPaga(){const g=P.paga;let q=P.rac;P.plantel.filter(s=>cobraS(s)&&g.si[s.id]!=null).sort((a,b)=>RG.indexOf(b.rg)-RG.indexOf(a.rg)).forEach(s=>{const c=sueldo(s),ok=q-c>=T.botPagaDeja;g.si[s.id]=ok?1:0;if(ok)q-=c});pagaCierra()}
function camasMas(){const nv=P.camasNv||0,c=T.camasCosto[nv];if(!T.contrato||c==null||P.rac<c||!vivosP().some(s=>famDe(s.cl)==='zapador'))return false;P.rac-=c;P.camasNv=nv+1;P.nota=(P.nota||[]).concat([D(`Los Zapadores cavaron otra galería: el búnker ahora tiene <b>${camas()} camas</b>.`,`The Sappers dug another gallery: the bunker now has <b>${camas()} beds</b>.`)]);son(sVuelta);guardar();pintar();return true}
const cuartelFila=()=>{if(!T.contrato)return '';const nv=P.camasNv||0,c=T.camasCosto[nv],zap=vivosP().some(s=>famDe(s.cl)==='zapador'),n=P.plantel.filter(s=>!s.caido).length,d=Math.max(0,(P.pagaEn==null?P.dia+T.pagaCada:P.pagaEn)-P.dia);
 return `<div class="cCuar"><span class="cch">${D('CAMAS','BEDS')} <b>${n}</b>/${camas()}</span>${c!=null?`<button class="chico" data-a="camas" ${P.rac>=c&&zap?'':'disabled'}>${D(`AMPLIAR A ${T.camasN[nv+1]} (−${c})`,`EXPAND TO ${T.camasN[nv+1]} (−${c})`)}${zap?'':' · '+D('falta un Zapador','needs a Sapper')}</button>`:''}<span class="cch">${D('PAGA EN','PAYDAY IN')} <b>${d}</b> ${D('D','D')} · ${D('nómina','payroll')} <b>${nomina()}</b></span></div>`};
// EL RELOJ (perilla T.reloj): el día se parte en mañana, tarde y noche. Avanza con tus paradas, no con el tiempo real. Con el reloj prendido el día tiene T.relojParadas paradas de luz.
const MOM={man:['MAÑANA','MORNING'],tar:['TARDE','AFTERNOON'],noc:['NOCHE','NIGHT']};
function horaAhora(){if(!P||!P.fuera)return 5.5;const dm=Math.max(1,diaMax()+(P.marcha||0)),h=P.hoy||0;return h<=dm?6+h*12/dm:18+(h-dm)*2}
const momento=()=>{const h=horaAhora()%24;return h>=18||h<5?'noc':h>=12?'tar':'man'};
const artArch=n=>RET_MOVIL?'movil/'+n+'.jpg':n+'.png';   // arte del 16-dic: el original (.png) en compu y tableta; en celular la copia ligera de movil/
const RELOJ_ART={ya:0,ok:0};
function relojHtml(){if(!T.reloj)return '';if(!RELOJ_ART.ya&&!turbo){RELOJ_ART.ya=1;try{const im=new Image();im.onload=()=>{RELOJ_ART.ok=1;if(!ocupado&&fase!=='pelea')pintar()};im.src=artArch('ui-reloj')}catch(e){}}
 const h=horaAhora(),m=momento(),ah=(h%12)/12*360,am=(h%1)*360,hh=Math.floor(h)%24,mm=Math.round((h%1)*60),tx=(hh<10?'0':'')+hh+':'+(mm<10?'0':'')+mm;
 if(RELOJ_ART.ok)return `<span class="cReloj arte ${m}" data-a="reloj"><svg viewBox="300 120 1460 1740"><defs><clipPath id="cRelC"><circle cx="1017" cy="1154" r="672"/><rect x="760" y="140" width="520" height="460" rx="180"/></clipPath></defs><image href="${artArch('ui-reloj')}" x="0" y="0" width="2048" height="2048" clip-path="url(#cRelC)"/><line x1="1017" y1="1154" x2="1017" y2="${1154-285}" stroke="#15100a" stroke-width="40" stroke-linecap="round" transform="rotate(${ah} 1017 1154)"/><line x1="1017" y1="1154" x2="1017" y2="${1154-430}" stroke="#15100a" stroke-width="22" stroke-linecap="round" transform="rotate(${am} 1017 1154)"/><circle cx="1017" cy="1154" r="34" fill="#6a4a18" stroke="#15100a" stroke-width="10"/></svg><b>${D(...MOM[m])}</b><em>${tx}</em></span>`;
 const cara=`<circle cx="20" cy="9" r="3.2" fill="none" stroke="#8a6a2a" stroke-width="1.6"/><rect x="18.3" y="9.5" width="3.4" height="4" fill="#a8842c"/><circle cx="20" cy="26" r="15" fill="#3a2c12" stroke="#b08a34" stroke-width="2.2"/><circle cx="20" cy="26" r="12.2" fill="#e9dcb8"/>${Array.from({length:12},(_,i)=>`<line x1="20" y1="15" x2="20" y2="${i%3?16.6:17.6}" stroke="#2a2010" stroke-width="${i%3?.6:1.1}" transform="rotate(${i*30} 20 26)"/>`).join('')}<path d="M29 16 L22 24 L24.5 27 L19 33 M22 24 L17 22" fill="none" stroke="rgba(30,22,10,.75)" stroke-width=".7"/>`;
 const cy=RELOJ_ART.ok?22:26;
 return `<span class="cReloj ${m}" data-a="reloj"><svg viewBox="0 0 40 44">${cara}<line x1="20" y1="${cy}" x2="20" y2="${cy-6.2}" stroke="#1a1206" stroke-width="1.7" stroke-linecap="round" transform="rotate(${ah} 20 ${cy})"/><line x1="20" y1="${cy}" x2="20" y2="${cy-9.6}" stroke="#1a1206" stroke-width="1" stroke-linecap="round" transform="rotate(${am} 20 ${cy})"/><circle cx="20" cy="${cy}" r="1.1" fill="#8a2d20"/></svg><b>${D(...MOM[m])}</b><em>${tx}</em></span>`}
// OBSTÁCULOS (perilla T.obst): cada mapa trae 2 o 3 a la vista, encima de una casilla. Solo los abre su familia, sin costo: el montículo guarda algo enterrado;
// las rocas y las ramas tapan un camino oculto o un atajo. M.O=[{n:id de casilla,t:tipo,ok}]
const OBST={tierra:{cl:'zapador',n:['MONTÍCULO DE TIERRA','EARTH MOUND'],c:['TIERRA','MOUND'],v:['CAVAR','DIG'],img:'e-ob-tierra.jpg'},
 rocas:{cl:'granadero',n:['DERRUMBE DE ROCAS','ROCKSLIDE'],c:['ROCAS','ROCKS'],v:['VOLAR LAS ROCAS','BLAST THE ROCKS'],img:'e-ob-rocas.jpg'},
 ramas:{cl:'lanzallamas',n:['RAMAS Y TRONCOS','FALLEN TREES'],c:['RAMAS','LOGS'],v:['QUEMAR EL PASO','BURN IT OPEN'],img:'e-ob-ramas.jpg'}};
function genObst(M,cols){if(!T.obst)return [];const cand=baraja(cols.slice(1,7).flat().filter(n=>n&&!n.sec)),k=T.obstN[0]+rnd(T.obstN[1]-T.obstN[0]+1),tipos=baraja(['tierra','rocas','ramas']).concat(['tierra']);
 return cand.slice(0,k).map((n,i)=>({n:n.id,t:tipos[i%tipos.length],ok:0}))}
const obstEn=id=>(T.obst&&P&&P.mapa&&(P.mapa.O||[]).find(o=>o.n===id))||null;
const marcas=nd=>{const o=obstEn(nd.id);const bj=o&&mxy(nd)[1]<36?' bajo':'';return (o?`<u class="obi${bj} ${o.ok?'ok':''}" style="background-image:url(e-ob-${o.t}${o.ok?'-abierta':''}-dib.png),radial-gradient(ellipse 50% 50% at 50% 52%,rgba(241,231,203,.98) 74%,rgba(241,231,203,0) 100%)"></u><i class="ob${bj} ${o.t} ${o.ok?'ok':''}">${D(...OBST[o.t].c).toLowerCase()}${o.ok?' ✓':''}</i>`:'')+senMarca(nd)};
const marcaCl=nd=>{const o=obstEn(nd.id);return (o&&!o.ok)||senEn(nd.id)?'marca':''};
const obstTiene=o=>P.van.map(id=>P.plantel.find(s=>s.id===id)).some(s=>s&&!s.caido&&s.hp>0&&famDe(s.cl)===OBST[o.t].cl);
function obstAbre(){const o=obstEn(P.pos);if(!o||o.ok||!P.fuera||!obstTiene(o))return false;const O=OBST[o.t],n=nodo(P.pos);o.ok=1;P.stats.obst=(P.stats.obst||0)+1;let tx,cartas=null;
 const botin=()=>{const r=Math.random();if(r<.3&&!turbo){cartas=baraja(PREMIOS.slice()).slice(0,3);return D('Debajo había un cajón envuelto en lona. Llévate una carta.','Under it was a crate wrapped in canvas. Take one card.')}
  if(r<.42&&T.niebla){P.lentes=(P.lentes||0)+1;return D('Debajo había un estuche con un <b>lente</b> entero.','Under it was a case with an intact <b>lens</b>.')}
  P.rac+=T.obstRac;return D(`Debajo había latas: <b>+${T.obstRac} raciones</b>.`,`Under it were tins: <b>+${T.obstRac} rations</b>.`)};
 if(o.t==='tierra')tx=botin();
 else{const oc=buscaOcultos(n,1),dest=P.mapa.N.filter(x=>x.c===n.c+2&&!x.sec&&x.t!=='jefe'&&!P.mapa.E.some(e=>e[0]===n.id&&e[1]===x.id));
  if(oc.length)tx=D('Detrás había un <b>camino oculto</b>. Ya está en tu mapa.','Behind it was a <b>hidden path</b>. It is on your map now.');
  else if(dest.length){P.mapa.E.push([n.id,elige(dest).id,3]);tx=D('Detrás había un <b>atajo</b>: desde aquí puedes saltarte una casilla.','Behind it was a <b>shortcut</b>: from here you can skip a node.')}
  else tx=D('El paso no lleva a ningún lado, pero entre los escombros quedó algo. ','The way leads nowhere, but something was left in the rubble. ')+botin()}
 if(!turbo)modal={t:D(...O.n),img:artArch('e-ob-'+o.t+'-abierta'),x:ofAbre(o)+tx,cartas:cartas||undefined};son(sVuelta);guardar();pintar();return true}
const obstBoton=()=>{const o=P.fuera?obstEn(P.pos):null;if(!o||o.ok)return '';const O=OBST[o.t],t=obstTiene(o);return `<button class="chico obst" data-a="obst" ${t?'':'disabled'}>${D(...O.v)}${t?'':' · '+D('falta un '+CL[O.cl].n[0],'needs a '+CL[O.cl].n[1])}</button>`};
const AYUDA2=()=>!(T.contrato||T.reloj||T.obst)?'':D(`<p><b>Contratos:</b> cada ${T.pagaCada} días es día de paga. Cada soldado cobra ${T.pagaDia} ración por día (${T.pagaS} los de rango S); al que no le pagues se va en ${T.pagaFuga} días. Tus iniciales y el que tenga «Lealtad» no cobran. El búnker tiene camas contadas (se amplía con un Zapador) y caben hasta ${T.famMax} soldados por familia.</p><p><b>El reloj:</b> el día tiene mañana, tarde y noche, y avanza con tus paradas. De noche la infección sube y las peleas son más duras.</p><p><b>Obstáculos:</b> el montículo de tierra lo cava un Zapador, las rocas las vuela un Granadero y las ramas las quema un Lanzallamas. No cuesta nada, pero sin esa familia en la salida no se abren. Se ven desde lejos, aun bajo la niebla.</p>`,
 `<p><b>Contracts:</b> every ${T.pagaCada} days is payday. Each soldier takes ${T.pagaDia} ration a day (${T.pagaS} for rank S); whoever goes unpaid leaves in ${T.pagaFuga} days. Your starters and anyone with “Loyalty” take no pay. The bunker has a set number of beds (a Sapper can expand it) and holds up to ${T.famMax} soldiers per family.</p><p><b>The watch:</b> the day has morning, afternoon and night, and moves with your stops. At night infection rises and fights are harder.</p><p><b>Obstacles:</b> a Sapper digs the earth mound, a Grenadier blasts the rocks and a Flamethrower burns the fallen trees. It costs nothing, but they do not open without that family on the outing. You can see them from afar, even under the fog.</p>`);
// las señales del radio llegan con el cuartel; mientras tanto no marcan nada
let senMarca=nd=>'',senEn=id=>null;
const pagaLin=s=>!T.contrato||!s||s.seVa==null?'':` · <b style="color:#ff8a70">${D('sin paga: se va en','unpaid: leaves in')} ${Math.max(0,s.seVa-P.dia)} ${D('días','days')}</b> <button class="chico" data-a="pagaUno" data-i="${s.id}" ${P.rac>=sueldo(s)?'':'disabled'}>${D('PAGARLE','PAY')} ${sueldo(s)}</button>`;
// ---------- EL CUARTEL (16-dic, doc «Familias al máximo»): radio y señales, mensajero, enfermería y misiones de la banca. Perilla T.cuartel ----------
// Tres tipos que NO pelean y viven en el búnker: Radioperador (capta señales cada mañana), Mensajero (va por lo que marca una señal) y Cirujano (opera en la enfermería).
// Llegan tocando la puerta, como cualquier recluta. P.sen = señales vivas en el mapa · P.msj = mensajero en camino · P.mis / P.misAct = misiones ofrecidas / en curso · P.cir = operación en curso
const STAFF={cirujano:1,radioperador:1,mensajero:1},esStaff=s=>!!s&&!!STAFF[s.cl],FAMX={cirujano:'san',radioperador:'senal',mensajero:'senal'};
const CAP_NOM='Brennan',iniCl=cl=>T.camBunker&&cl==='camillero'?'capellan':cl,camStaff=()=>T.camBunker?staffDe('camillero'):null;
if(T.camBunker){STAFF.camillero=1;Object.assign(CL.camillero,{staff:1,x:['<b>No pelea.</b> Atiende la enfermería del búnker. Con él, una herida de 2 días se queda en 1 y el pelotón sana 1 más cada noche. <b>Rango C:</b> los que se quedan en el búnker sanan 2 más cada noche. <b>Rango A:</b> los heridos amanecen con la vida completa.','<b>Does not fight.</b> He runs the bunker infirmary. With him, a 2-day wound becomes 1 and the platoon heals 1 more each night. <b>Rank C:</b> those who stay in the bunker heal 2 more each night. <b>Rank A:</b> the wounded wake up at full health.']})}
Object.assign(CL,{cirujano:{n:['Cirujano','Surgeon'],img:'ret/s-cirujano-h1.jpg',d:0,tipo:'bala',mun:0,staff:1,x:['<b>No pelea.</b> En la enfermería quita males, cierra cruces de herida y cambia pasivas. Opera a uno a la vez.','<b>Does not fight.</b> In the infirmary he removes bad traits, closes wound crosses and swaps passives. One patient at a time.']},
 radioperador:{n:['Radioperador','Radio operator'],img:'ret/s-radioperador-h1.jpg',d:0,tipo:'bala',mun:0,staff:1,x:['<b>No pelea.</b> Cada mañana capta señales: lanzamientos, auxilios, arsenales y misiones. Con mejor rango capta más y distingue las falsas.','<b>Does not fight.</b> Every morning he picks up signals: drops, distress calls, arsenals and missions. A higher rank hears more and spots the false ones.']},
 mensajero:{n:['Mensajero','Runner'],img:'ret/s-mensajero-h1.jpg',d:0,tipo:'bala',mun:0,staff:1,x:['<b>No pelea.</b> Va por lo que marca una señal y vuelve con ello. Con mejor rango tarda menos y corre menos riesgo.','<b>Does not fight.</b> He goes for what a signal marks and brings it back. A higher rank is faster and safer.']}});
const ocupadoS=s=>!!s&&(s.mis!=null||!!(P.cir&&P.cir.id===s.id)||herido(s)),libreS=s=>!!s&&!s.caido&&s.hp>0&&!esStaff(s)&&!ocupadoS(s);
const staffDe=cl=>T.cuartel?vivosP().filter(s=>s.cl===cl).sort((a,b)=>RG.indexOf(b.rg)-RG.indexOf(a.rg))[0]||null:null,rgI=s=>Math.max(0,RG.indexOf(s.rg));
function vanLimpia(){if(!P||!P.van)return;P.van=P.van.filter(id=>{const s=P.plantel.find(x=>x.id===id);return s&&!esStaff(s)&&!ocupadoS(s)});if(P.res!=null){const r=P.plantel.find(x=>x.id===P.res);if(!r||esStaff(r)||ocupadoS(r))P.res=null}}
const ofiNec=s=>(T.oficio&&s&&esStaff(s)&&T.ofSube[s.rg])||0;
function ofiQue(s){const r=rgI(s),p=r-1;if(s.cl==='camillero')return r===T.camRgEnf?D(` Ahora los que se quedan en el búnker sanan ${T.enfCam} más cada noche.`,` Now those who stay in the bunker heal ${T.enfCam} more each night.`):r===T.camRgLleno?D(' Ahora los heridos amanecen con la vida completa.',' Now the wounded wake up at full health.'):'';
 if(s.cl==='radioperador')return (RADIO_N[r]>RADIO_N[p]?D(` Ahora capta hasta ${RADIO_N[r]} por mañana.`,` Now he picks up as many as ${RADIO_N[r]} each morning.`):'')+(RADIO_SABE[r]>RADIO_SABE[p]?(RADIO_SABE[r]>=2?D(' Ahora distingue las señales falsas.',' Now he spots false signals.'):D(' Ahora sabe qué es cada señal y qué pide cada misión.',' Now he knows what each signal is and what each mission asks for.')):'');
 if(s.cl==='mensajero')return D(` Su riesgo en el camino baja a ${Math.round(msjRiesgo(s)*100)} %${r===3?' y tarda un día menos':''}.`,` His risk on the road drops to ${Math.round(msjRiesgo(s)*100)}%${r===3?' and he takes one day less':''}.`);
 if(s.cl==='cirujano')return r===3?D(' Ahora opera un día más rápido.',' Now he operates one day faster.'):'';return ''}
function ofiDa(s,n){if(!T.oficio||!P||!s||s.caido||!esStaff(s)||!(n>0))return;s.ofi=(s.ofi||0)+n;for(let q=0;q<5;q++){const need=ofiNec(s);if(!need||s.ofi<need)break;s.ofi-=need;s.rg=RG[RG.indexOf(s.rg)+1];P.stats.ofAsc=(P.stats.ofAsc||0)+1;
  if(P.nota)P.nota.push(D(`<b>${esc(corto(s.nom))}</b>, ${CL[s.cl].n[0]}, subió a <b>rango ${s.rg}</b> por su trabajo en el búnker.`,`<b>${esc(corto(s.nom))}</b>, ${CL[s.cl].n[1]}, rose to <b>rank ${s.rg}</b> for his work in the bunker.`)+ofiQue(s))}if(!ofiNec(s))s.ofi=0}
const camCuenta=()=>{if(!T.oficio||!camStaff())return 0;return vivosP().filter(s=>!esStaff(s)&&((s.hdia!=null&&s.hdia>=P.dia-1)||(!P.van.includes(s.id)&&s.hp<s.hpMax))).length};
const ofiTxt=s=>{const n=ofiNec(s);return !T.oficio||!s||!esStaff(s)?'':`<p><b>${D('Oficio','Trade')}:</b> ${n?`${s.ofi||0} / ${n} ${D('para rango','to rank')} ${RG[RG.indexOf(s.rg)+1]}. `:''}${D('No pelea ni sube de nivel: sube de rango con su trabajo en el búnker.','He does not fight or level up: he rises in rank through his work in the bunker.')}</p>`};
function staffPon(s){if(esStaff(s)){s.pr=[];s.car='oficio';s.carV=1;delete s.gp}return s}
// quién toca la puerta: si falta alguno de los tres del cuartel, a veces es él (el primer día que vuelves, siempre un Radioperador)
function staffToca(r){if(!T.cuartel||!r)return r;const falta=['radioperador','mensajero','cirujano'].concat(T.camBunker?['camillero']:[]).filter(c=>!P.plantel.some(s=>!s.caido&&s.cl===c));if(!falta.length)return r;
 if((falta[0]==='radioperador'&&!P.radioYa)||Math.random()<T.pStaff){P.radioYa=1;r.cl=falta[0]}return r}
// --- señales ---
const SEN={lanz:{n:['Lanzamiento','Supply drop'],p:30,m:1},aux:{n:['Auxilio','Distress call'],p:20,m:1},ars:{n:['Arsenal','Arsenal'],p:15,m:1},rel:{n:['Reliquia','Relic'],p:8},ras:{n:['Rastro','Trail'],p:8}};
const RADIO_N=[1,1,1,2,2,3],RADIO_SABE=[0,0,1,1,2,2];
const senVivas=()=>(P.sen||[]).filter(s=>s.mapa===mapaN());
function senNueva(sabe){const M=P.mapa,libres=M.N.filter(n=>n.t!=='ini'&&n.t!=='jefe'&&!n.sec&&!senVivas().some(s=>s.n===n.id));if(!libres.length)return null;
 const gua=(M.S||[]).find(s=>s.n.t==='guarida'&&!s.v),ks=Object.keys(SEN).filter(k=>k!=='ras'||(gua&&!senVivas().some(s=>s.t==='ras')));let tot=ks.reduce((t,k)=>t+SEN[k].p,0),r=Math.random()*tot,t=ks[0];for(const k of ks){if(r<SEN[k].p){t=k;break}r-=SEN[k].p}
 const n=t==='ras'?nodo(gua.a):elige(libres);return {id:(P.senId=(P.senId||0)+1),t,n:n.id,mapa:mapaN(),fin:P.dia+T.senDias[0]+rnd(T.senDias[1]-T.senDias[0]+1),falsa:t!=='ras'&&Math.random()<T.senFalsa?1:0,sabe}}
function radioDia(){if(!T.cuartel||!P.nota)return;const antes=(P.sen||[]).length;P.sen=(P.sen||[]).filter(s=>s.fin>P.dia&&s.mapa>=mapaN());P.mis=(P.mis||[]).filter(m=>m.fin>P.dia);
 if((P.sen||[]).length<antes)P.nota.push(D('Una señal se apagó: nadie llegó a tiempo.','A signal went dead: nobody got there in time.'));
 const r=staffDe('radioperador');if(!r)return;const sabe=RADIO_SABE[rgI(r)];let n=0,mi=0,av=0;
 for(let i=0;i<RADIO_N[rgI(r)];i++){if(Math.random()>=T.senProb)continue;const q=Math.random();
  if(q<.22&&(P.mis||[]).length<2){P.mis.push(misNueva(sabe));mi++}
  else if(q<.36&&T.niebla&&P.mapa.vis){const L=baraja(P.mapa.N.filter(x=>!conoce(x)&&!x.sec)).slice(0,2);if(L.length){L.forEach(verNodo);av+=L.length}}
  else if(senVivas().length<T.senMax){const s=senNueva(sabe);if(s){P.sen.push(s);n++}}}
 if(n||mi||av)P.nota.push(D(`<b>Parte del radio.</b> ${esc(corto(r.nom))} captó ${[n?n+(n>1?' señales nuevas':' señal nueva'):'',mi?(mi>1?mi+' misiones':'una misión'):'',av?'un aviso: ya sabes qué hay en '+av+(av>1?' casillas':' casilla'):''].filter(Boolean).join(', ')}. Míralo en el CUARTEL.`,`<b>Radio report.</b> ${esc(corto(r.nom))} picked up ${[n?n+(n>1?' new signals':' new signal'):'',mi?(mi>1?mi+' missions':'a mission'):'',av?'a warning: you now know what is in '+av+(av>1?' nodes':' node'):''].filter(Boolean).join(', ')}. See it in the QUARTERS.`)+ofCita(r,'senal'));if(n||mi||av)ofiDa(r,T.ofRad)}
senEn=id=>(T.cuartel&&P&&senVivas().find(s=>s.n===id))||null;
senMarca=nd=>{const s=senEn(nd.id);return s?`<u class="sen"></u><i class="ob sen">${s.sabe?D(...SEN[s.t].n).toUpperCase():D('SEÑAL','SIGNAL')}</i>`:''};
// lo que deja una señal. quien: 'tu' (llegaste caminando: eliges carta) o 'msj' (lo trae el mensajero)
function senBotin(t,quien){if(t==='lanz'){P.rac+=T.senRac;return D(`un lanzamiento: <b>+${T.senRac} raciones</b>`,`a supply drop: <b>+${T.senRac} rations</b>`)}
 if(t==='ars'){if(quien==='tu'&&!turbo)return {cartas:baraja(PREMIOS.slice()).slice(0,3),x:D('un arsenal abandonado. Llévate una carta.','an abandoned arsenal. Take one card.')};const k=elige(PREMIOS);P.mazo.push(k);return D(`un arsenal: la carta <b>${D(...CARTAS[k].n)}</b> para tu baraja`,`an arsenal: the card <b>${D(...CARTAS[k].n)}</b> for your deck`)}
 if(t==='aux'){if(!hayCama()){P.rac+=2;return D('alguien pedía auxilio, pero en el búnker ya no hay cama; dejó <b>2 raciones</b> y siguió su camino','someone called for help, but the bunker has no bed left; he left <b>2 rations</b> and moved on')}
  const q=recluta(PESO_RESCATE),s=sold(q.nom,q.cl,q.rg);s.hp=Math.max(1,Math.ceil(s.hpMax/2));let mal='';
  if(T.caracter&&Math.random()<T.auxMal){const ms=Object.keys(CARACTER).filter(k=>CARACTER[k].t==='m'&&carOk(k,s.cl)),h0=CARACTER[s.car]&&CARACTER[s.car].hp||0;if(h0){s.hpMax=Math.max(1,s.hpMax-h0);s.hp=Math.min(s.hp,s.hpMax)}s.car=null;carPon(s,elige(ms));s.carV=1;s.hp=Math.max(1,Math.min(s.hp,s.hpMax));mal=D(` Carga un mal: <b>${CARACTER[s.car].n[0]}</b>.`,` He carries a bad trait: <b>${CARACTER[s.car].n[1]}</b>.`)}
  P.plantel.push(s);P.stats.auxilios=(P.stats.auxilios||0)+1;return D(`a <b>${esc(s.nom)}</b> (${CL[s.cl].n[0]}), malherido.${mal} Ya está en el búnker`,`<b>${esc(s.nom)}</b> (${CL[s.cl].n[1]}), badly hurt.${mal} He is in the bunker now`)}
 return ''}
function senLlega(n){const s=senEn(n.id);if(!s)return;P.sen=P.sen.filter(x=>x!==s);P.stats.senales=(P.stats.senales||0)+1;let tx,cartas;
 if(s.falsa){P.salud=Math.max(1,P.salud-T.senDano);tx=D(`La señal era falsa. Alguien la puso ahí para ti: <b>−${T.senDano} de salud</b>.`,`The signal was false. Someone set it there for you: <b>−${T.senDano} health</b>.`)}
 else if(s.t==='rel'){const a=(P.legado||[]).length;soltarAmu();if((P.legado||[]).length>a)tx=D('La señal venía de un nicho tapiado. Dentro había un <b>amuleto</b>.','The signal came from a walled-up niche. Inside was an <b>amulet</b>.');else{P.rac+=4;tx=D('Ya cargas todos los amuletos que hay. Te llevas <b>4 raciones</b>.','You already carry every amulet there is. You take <b>4 rations</b>.')}}
 else if(s.t==='ras'){const r=buscaOcultos(n,1);tx=r.length?D('El rastro lleva a un <b>camino oculto</b>. Ya está en tu mapa.','The trail leads to a <b>hidden path</b>. It is on your map now.'):D('El rastro se pierde entre las piedras.','The trail fades among the stones.')}
 else{const b=senBotin(s.t,'tu');if(b&&b.cartas){cartas=b.cartas;tx=D('La señal venía de ','The signal came from ')+b.x}else tx=D('La señal venía de ','The signal came from ')+b+'.'}
 if(!turbo)modal={t:D('SEÑAL DEL RADIO','RADIO SIGNAL'),x:tx,cartas:cartas||undefined}}
// --- mensajero ---
const msjDias=(m,nd)=>Math.max(1,1+(nd&&nd.c>=4?1:0)-(rgI(m)>=3?1:0)),msjRiesgo=m=>[.25,.2,.15,.1,.05,.02][rgI(m)];
function msjManda(senId){const m=staffDe('mensajero'),s=(P.sen||[]).find(x=>x.id===senId);if(!m||P.msj||!s||P.fuera)return false;P.msj={t:s.t,falsa:s.falsa,vuelve:P.dia+msjDias(m,nodo(s.n)),id:m.id};if(SEN[s.t].m)P.sen=P.sen.filter(x=>x!==s);P.stats.mensajes=(P.stats.mensajes||0)+1;son(sVuelta);guardar();pintar();return true}
function msjDia(){const j=P.msj;if(!j||P.dia<j.vuelve||!P.nota)return;P.msj=null;const m=P.plantel.find(s=>s.id===j.id);if(!m||m.caido)return;const nm=esc(corto(m.nom));
 if(j.falsa||Math.random()<msjRiesgo(m)){m.caido=P.mapa.n;m.hp=0;P.stats.bajas++;P.van=P.van.filter(i=>i!==m.id);return void P.nota.push((j.falsa?D(`<b>${nm}</b> no volvió. La señal era falsa.`,`<b>${nm}</b> did not come back. The signal was false.`):D(`<b>${nm}</b> no volvió del camino.`,`<b>${nm}</b> did not come back from the road.`))+ofCita(staffDe('radioperador'),'baja'))}
 if(!SEN[j.t].m)return void P.nota.push(D(`<b>${nm}</b> volvió con las manos vacías: lo que marca esa señal no se puede cargar. Hay que ir tú.`,`<b>${nm}</b> came back empty-handed: what that signal marks cannot be carried. You must go yourself.`)+ofCita(m,'vacio'));
 const bot=senBotin(j.t,'msj');P.nota.push(D(`<b>${nm}</b> volvió. Traía ${bot}.`,`<b>${nm}</b> is back. He brought ${bot}.`)+ofCita(m,'vuelve'))}
// --- enfermería ---
const cirDias=k=>{const c=staffDe('cirujano');return Math.max(1,(k==='pas'?1:T.cirDias)-(c&&rgI(c)>=3?1:0))},pasCosto=(s,el)=>(el?T.pasElige:T.pasAzar)+T.pasMas*(s.pasCamb||0);
const pasOps=(s,slot,n)=>{const f=slot===2?'g':(PRF[s.cl]||'g');return baraja(Object.keys(PR).filter(k=>PR[k].f===f&&!PR[k].off&&!s.pr.includes(k)&&prVale(s.cl,k))).slice(0,n)};
const cirMal=s=>!!T.caracter&&!!s.carV&&!!CARACTER[s.car]&&CARACTER[s.car].t==='m';
function cirOpera(id,k,o){const s=P.plantel.find(x=>x.id===id);o=o||{};if(!staffDe('cirujano')||P.cir||!libreS(s)||P.fuera)return false;
 if(k==='mal'&&!cirMal(s))return false;if(k==='cruz'&&!(s.graves>0))return false;
 if(k==='pas'){if(!T.rangos||!s.pr||s.pr[o.slot]==null)return false;const c=pasCosto(s,o.elige),nv=o.elige?o.nueva:pasOps(s,o.slot,1)[0];if(P.rac<c||!nv||!PR[nv]||s.pr.includes(nv))return false;P.rac-=c;s.pasCamb=(s.pasCamb||0)+1;o.nueva=nv}
 P.cir={id,k,fin:P.dia+cirDias(k),slot:o.slot,nueva:o.nueva};vanLimpia();P.stats.cirugias=(P.stats.cirugias||0)+1;son(sVuelta);guardar();pintar();return true}
function cirDia(){const q=P.cir;if(!q||P.dia<q.fin||!P.nota)return;P.cir=null;const s=P.plantel.find(x=>x.id===q.id);if(!s||s.caido)return;const nm=esc(corto(s.nom));
 if(q.k==='mal'){const v=CARACTER[s.car],h=(v&&v.hp)||0;if(h){s.hpMax=Math.max(1,s.hpMax-h);s.hp=Math.max(1,Math.min(s.hpMax,s.hp-h))}s.car='curado';s.carV=1;P.nota.push(D(`<b>${nm}</b> salió de la enfermería sin su mal (${v.n[0]}).`,`<b>${nm}</b> left the infirmary free of his bad trait (${v.n[1]}).`)+ofCita(staffDe('cirujano'),'bien'))}
 else if(q.k==='cruz'){s.graves=Math.max(0,(s.graves||0)-1);P.nota.push(D(`El Cirujano le cerró una cruz a <b>${nm}</b>.`,`The Surgeon closed one of <b>${nm}</b>'s crosses.`)+ofCita(staffDe('cirujano'),'bien'))}
 else if(q.k==='pas'&&s.pr){s.pr[q.slot]=q.nueva;prAplica(s);P.nota.push(D(`<b>${nm}</b> salió de la enfermería con una pasiva nueva: <b>${PR[q.nueva].n[0]}</b>.`,`<b>${nm}</b> left the infirmary with a new passive: <b>${PR[q.nueva].n[1]}</b>.`)+ofCita(staffDe('cirujano'),'pasiva'))}}
function camLleno(){const c=camStaff();if(!c||rgI(c)<T.camRgLleno)return;const L=vivosP().filter(s=>s.hdia!=null&&s.hdia>=P.dia-1&&s.hp<s.hpMax);if(!L.length)return;L.forEach(s=>{s.hp=s.hpMax});
 if(P.nota&&!turbo)P.nota.push(D(`<b>${esc(corto(c.nom))}</b> no se despegó de ${L.length===1?'el herido':'los heridos'}: ${L.map(s=>esc(corto(s.nom))).join(', ')} ${L.length===1?'amanece':'amanecen'} con la vida completa.`,`<b>${esc(corto(c.nom))}</b> never left the wounded: ${L.map(s=>esc(corto(s.nom))).join(', ')} wake${L.length===1?'s':''} at full health.`))}
function enfDia(){if(!T.cuartel)return;camLleno();const c=T.camBunker?(camStaff()&&rgI(camStaff())>=T.camRgEnf?camStaff():null):vivosP().find(s=>s.cl==='camillero'&&!P.van.includes(s.id));if(!c)return;const L=vivosP().filter(s=>!P.van.includes(s.id)&&!esStaff(s)&&s.hp<s.hpMax);L.forEach(s=>{s.hp=Math.min(s.hpMax,s.hp+T.enfCam)});
 if(L.length&&P.nota&&T.ofHabla&&!turbo)P.nota.push(D(`<b>${esc(corto(c.nom))}</b> cuidó a ${L.length===1?'un herido':L.length+' heridos'} en la enfermería: +${T.enfCam} de salud.`,`<b>${esc(corto(c.nom))}</b> looked after ${L.length===1?'one wounded':L.length+' wounded'} in the infirmary: +${T.enfCam} health.`)+ofCita(c,'cura'))}
// --- misiones de la banca ---
function misNueva(sabe){const r=Math.random();return {id:(P.senId=(P.senId||0)+1),pide:baraja(INI_FAM.slice()).slice(0,2),dias:2+rnd(2),riesgo:T.misRiesgo,pr:r<.6?{rac:6+rnd(4)}:r<.85?{carta:1}:{recluta:1},fin:P.dia+3+rnd(3),sabe}}
function misRiesgoDe(m,ids){const L=ids.map(id=>P.plantel.find(s=>s.id===id)).filter(Boolean),cub=m.pide.filter(c=>L.some(s=>famDe(s.cl)===c)).length,rk=L.reduce((t,s)=>t+rgI(s),0)/Math.max(1,L.length);return Math.max(.05,m.riesgo-.1*cub-.03*rk-.03*(L.length-1))}
function misManda(mid,ids){const m=(P.mis||[]).find(x=>x.id===mid);ids=(ids||[]).filter(id=>libreS(P.plantel.find(s=>s.id===id))).slice(0,3);if(!T.cuartel||!m||!ids.length||P.fuera)return false;
 P.mis=P.mis.filter(x=>x!==m);(P.misAct=P.misAct||[]).push({id:m.id,ids,pide:m.pide,pr:m.pr,vuelve:P.dia+m.dias,riesgo:misRiesgoDe(m,ids)});ids.forEach(id=>{P.plantel.find(s=>s.id===id).mis=m.id});vanLimpia();P.stats.misiones=(P.stats.misiones||0)+1;son(sVuelta);guardar();pintar();return true}
function misDia(){if(!P.nota)return;const L=(P.misAct||[]).filter(a=>P.dia>=a.vuelve);if(!L.length)return;P.misAct=P.misAct.filter(a=>P.dia<a.vuelve);
 L.forEach(a=>{const vu=[],he=[],no=[];a.ids.forEach(id=>{const s=P.plantel.find(x=>x.id===id);if(!s||s.caido)return;delete s.mis;const r=Math.random();
   if(r<a.riesgo*.3){s.caido=P.mapa.n;s.hp=0;P.stats.bajas++;no.push(s)}else{if(r<a.riesgo){s.hp=Math.max(1,s.hp-Math.ceil(s.hpMax/2));he.push(s)}vu.push(s);s.pel++;const nv=[];veterania(s,nv);xpDa(s,T.xpMis,'mis');ascenso(s,nv,false)}});
  const cub=a.pide.filter(c=>a.ids.some(id=>{const s=P.plantel.find(x=>x.id===id);return s&&famDe(s.cl)===c})).length,nom=X=>X.map(s=>esc(corto(s.nom))).join(', ');let bot='';
  if(vu.length&&Math.random()<[.4,.7,1][cub]){if(a.pr.rac){P.rac+=a.pr.rac;bot=D(` Traen <b>${a.pr.rac} raciones</b>.`,` They bring <b>${a.pr.rac} rations</b>.`)}else if(a.pr.carta){const k=elige(PREMIOS);P.mazo.push(k);bot=D(` Traen una carta: <b>${D(...CARTAS[k].n)}</b>.`,` They bring a card: <b>${D(...CARTAS[k].n)}</b>.`)}
   else if(hayCama()){const q=recluta(PESO_RESCATE),s=sold(q.nom,q.cl,q.rg);P.plantel.push(s);bot=D(` Vuelven con <b>${esc(s.nom)}</b> (${CL[s.cl].n[0]}).`,` They return with <b>${esc(s.nom)}</b> (${CL[s.cl].n[1]}).`)}else{P.rac+=4;bot=D(' Traen <b>4 raciones</b>.',' They bring <b>4 rations</b>.')}}
  else if(vu.length)bot=D(' No encontraron nada que traer.',' They found nothing to bring back.');
  P.nota.push(D(`<b>Informe de misión.</b> ${vu.length?'Volvieron: '+nom(vu)+'.':'No volvió nadie.'}${he.length?' Heridos: '+nom(he)+'.':''}${no.length?' No volvieron: '+nom(no)+'.':''}${bot}`,`<b>Mission report.</b> ${vu.length?'Back: '+nom(vu)+'.':'Nobody came back.'}${he.length?' Wounded: '+nom(he)+'.':''}${no.length?' Did not return: '+nom(no)+'.':''}${bot}`))})}
function cuartelDia(){if(!T.cuartel)return;if(!P.radioYa&&!P.toca&&hayCama())P.toca=staffToca(recluta(PESO_PUERTA));{const n=camCuenta();enfDia();if(n)ofiDa(camStaff(),Math.min(T.ofCam,n))}herDia();{const q=P.cir;cirDia();if(q&&!P.cir)ofiDa(staffDe('cirujano'),T.ofCir)}{const j=P.msj,m=j&&P.plantel.find(s=>s.id===j.id);msjDia();if(j&&!P.msj&&m&&!m.caido)ofiDa(m,T.ofMsj)}misDia();radioDia();vanLimpia()}
// --- el bot ---
function botCuartel(){if(!T.cuartel||P.fuera)return;const fr=s=>s.hp/s.hpMax,lib=()=>vivosP().filter(libreS).sort((a,b)=>fr(b)-fr(a)),s0=senVivas().find(s=>!s.sabe||SEN[s.t].m);
 if(s0&&staffDe('mensajero')&&!P.msj&&!(s0.sabe>=2&&s0.falsa))msjManda(s0.id);
 const c=staffDe('cirujano');if(c&&!P.cir){const q=lib().slice(T.salidaMax).find(s=>cirMal(s)||s.graves>0);if(q)cirOpera(q.id,cirMal(q)?'mal':'cruz')}
 (P.mis||[]).slice().forEach(m=>{const banca=lib().slice(T.salidaMax+1).filter(s=>fr(s)>=.6);if(!banca.length)return;const g=banca.filter(s=>m.pide.includes(famDe(s.cl))).concat(banca.filter(s=>!m.pide.includes(famDe(s.cl)))).slice(0,2);misManda(m.id,g.map(s=>s.id))})}
// --- la pantalla del CUARTEL ---
let CU=null,SALA=null;const SALA_F={radio:'fondo-radio',enf:'fondo-enfermeria',hom:'fondo-homenaje'},SALA_N={radio:['RADIO Y MENSAJERO','RADIO AND RUNNER'],enf:['ENFERMERÍA','INFIRMARY'],hom:['HOMENAJE','MEMORIAL']};
const salaFl=dir=>{const n=window.HORDA&&HORDA.lugarN?HORDA.lugarN(dir):['',''];return `<button class="cFl ${dir<0?'izq':'der'}" data-a="salaIr" data-i="${dir}"><svg viewBox="0 0 20 32" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="${dir<0?'M15 3 4 16l11 13':'M5 3l11 13L5 29'}"/></svg><span>${D(...n)}</span></button>`};
const cuTag=s=>herido(s)?D('HERIDO','WOUNDED')+' · '+herDias(s)+D('d','d'):esStaff(s)?D('CUARTEL','QUARTERS'):s.mis!=null?D('EN MISIÓN','ON MISSION'):P.cir&&P.cir.id===s.id?D('ENFERMERÍA','INFIRMARY'):'';
const pideN=c=>D(...(T.tipos&&FAM_N[c]?FAM_N[c]:CL[c].n)),pideTx=m=>m.sabe?m.pide.map(pideN).join(D(' y ',' and ')):D('gente de ','people from ')+pideN(m.pide[0])+D(' y alguien más',' and someone else');
function camFila(){if(!T.camBunker)return '';const c=camStaff();if(!c)return `<p>${D('<b>No tienes Camillero.</b> Sin él, la herida grave deja 2 días fuera. Puede tocar la puerta cualquier día.','<b>You have no Stretcher bearer.</b> Without him a grave wound means 2 days out. One may knock any day.')}</p>`;
 const r=rgI(c),si=(ok,t)=>`<span class="camR ${ok?'on':''}">${ok?'✓':'✕'} ${t}</span>`,he=vivosP().filter(herido);
 return `<div class="camF"><p><b>${esc(corto(c.nom))}</b> · ${D('Camillero, rango','Stretcher bearer, rank')} <b>${c.rg}</b>. ${D('No pelea ni sube de nivel: lo que hace depende de su rango.','He does not fight or level up: what he does depends on his rank.')}${ofiNec(c)?' '+D(`Sube de rango atendiendo heridos: <b>${c.ofi||0} / ${ofiNec(c)}</b> para rango ${RG[r+1]}.`,`He rises in rank by tending the wounded: <b>${c.ofi||0} / ${ofiNec(c)}</b> to rank ${RG[r+1]}.`):''}</p>${si(1,D('La herida de 2 días se queda en 1, y el pelotón sana 1 más cada noche.','A 2-day wound becomes 1, and the platoon heals 1 more each night.'))}${si(r>=T.camRgEnf,D(`Rango C: los que se quedan en el búnker sanan ${T.enfCam} más cada noche.`,`Rank C: those who stay in the bunker heal ${T.enfCam} more each night.`))}${si(r>=T.camRgLleno,D('Rango A: los heridos amanecen con la vida completa.','Rank A: the wounded wake up at full health.'))}${he.length?`<p>${D('Heridos','Wounded')}: ${he.map(s=>`<b>${esc(corto(s.nom))}</b> (${herDias(s)} d)`).join(', ')}</p>`:''}</div>`}
function pCuartel(){const U=CU,rd=staffDe('radioperador'),ms=staffDe('mensajero'),ci=staffDe('cirujano'),tab=(k,t)=>`<button class="chico ${U.tab===k?'sel':''}" data-a="cuTab" data-id2="${k}">${t}</button>`,nm=s=>`<b>${esc(corto(s.nom))}</b> (${s.pel>=T.verRango||(T.camBunker&&esStaff(s))?s.rg:'?'}${ofiNec(s)?' · '+D('oficio','trade')+' '+(s.ofi||0)+'/'+ofiNec(s):''})`;let h='';
 if(U.tab==='radio'){h+=`<p>${rd?D(`${nm(rd)} escucha: capta hasta ${RADIO_N[rgI(rd)]} por mañana.`,`${nm(rd)} listens: up to ${RADIO_N[rgI(rd)]} each morning.`):D('<b>No tienes Radioperador.</b> Sin radio no llegan señales ni misiones. Puede tocar la puerta cualquier día.','<b>You have no Radio operator.</b> Without a radio no signals or missions arrive. One may knock any day.')} ${ms?(P.msj?D(`${nm(ms)} va en camino: vuelve en ${Math.max(1,P.msj.vuelve-P.dia)} d.`,`${nm(ms)} is on the road: back in ${Math.max(1,P.msj.vuelve-P.dia)} d.`):D(`${nm(ms)} está listo para salir.`,`${nm(ms)} is ready to go.`)):D('<b>No tienes Mensajero</b>: las señales solo se cobran si vas tú.','<b>You have no Runner</b>: signals are only collected if you go yourself.')}</p>`;
  const L=senVivas();h+=L.length?`<div class="cCuL">${L.map(s=>{const nd=nodo(s.n),d=ms&&nd?msjDias(ms,nd):0;return `<div class="cCuR"><span><b>${s.sabe?D(...SEN[s.t].n):D('Señal sin identificar','Unidentified signal')}</b> · ${D('columna','column')} ${nd?nd.c:'?'}${s.sabe?` · ${D('quedan','left')} ${s.fin-P.dia} d`:''}${s.sabe>=2?(s.falsa?` · <b style="color:#ff8a70">${D('ES FALSA','IT IS FALSE')}</b>`:` · ${D('verdadera','genuine')}`):''}${s.sabe&&!SEN[s.t].m?` · ${D('solo tú','only you')}`:''}</span>${ms&&!P.msj&&(!s.sabe||SEN[s.t].m)?`<button class="chico" data-a="cuMsj" data-i="${s.id}">${D(`MANDAR MENSAJERO (${d} d)`,`SEND RUNNER (${d} d)`)}</button>`:''}</div>`}).join('')}</div><p class="chi">${D('Las casillas con señal brillan en amarillo en el mapa. Si pasas por una, la cobras tú.','Nodes with a signal glow yellow on the map. Walk through one and you collect it.')}</p>`:`<p class="chi">${D('No hay señales vivas.','No live signals.')}</p>`}
 else if(U.tab==='mis'){const ac=P.misAct||[],of=P.mis||[];
  if(U.mis!=null){const m=of.find(x=>x.id===U.mis);if(!m){U.mis=null;return pCuartel()}const lib=vivosP().filter(libreS);
   h+=`<p>${D('Piden','They ask for')}: <b>${pideTx(m)}</b> · ${m.sabe?m.dias+' '+D('días','days'):D('días: no se sabe','days: unknown')}. ${D('Toca hasta 3 soldados; los que vayan no salen contigo.','Tap up to 3 soldiers; those who go will not come out with you.')}</p><div class="cCuL">${lib.map(s=>`<button class="chico cres ${U.sel.includes(s.id)?'sel':''}" data-a="cuSel" data-i="${s.id}">${esc(corto(s.nom))} · ${D(...CL[s.cl].n)} · ♥ ${s.hp}</button>`).join('')}</div>
    <p>${U.sel.length?(m.sabe>=2?D(`Riesgo por soldado: <b>${Math.round(misRiesgoDe(m,U.sel)*100)}%</b> de volver herido o no volver.`,`Risk per soldier: <b>${Math.round(misRiesgoDe(m,U.sel)*100)}%</b> of coming back wounded or not at all.`):D('El riesgo baja si llevas los tipos que piden, con mejor rango y en grupo.','Risk drops with the types they ask for, higher ranks and a bigger group.')):''}</p><div class="ops"><button class="chico" data-a="cuMisX">${D('VOLVER','BACK')}</button><button class="rojo" data-a="cuMisOk" ${U.sel.length?'':'disabled'}>${D('ENVIAR','SEND')}</button></div>`}
  else{h+=of.length?`<div class="cCuL">${of.map(m=>`<div class="cCuR"><span>${D('Piden','They ask for')} <b>${pideTx(m)}</b>${m.sabe?` · ${m.dias} d · ${D('se pierde en','gone in')} ${m.fin-P.dia} d`:''}</span><button class="chico" data-a="cuMis" data-i="${m.id}">${D('ARMAR GRUPO','FORM A GROUP')}</button></div>`).join('')}</div>`:`<p class="chi">${D('No hay misiones. Llegan por el radio.','No missions. They come in over the radio.')}</p>`;
   if(ac.length)h+=`<p><b>${D('En curso','Under way')}:</b> ${ac.map(a=>a.ids.map(id=>{const s=P.plantel.find(x=>x.id===id);return s?esc(corto(s.nom)):''}).filter(Boolean).join(', ')+' ('+D('vuelven en','back in')+' '+Math.max(1,a.vuelve-P.dia)+' d)').join(' · ')}</p>`}}
 else if(U.tab==='hom')h+=pHomenaje();
 else{h+=`<p>${ci?(P.cir?(()=>{const s=P.plantel.find(x=>x.id===P.cir.id);return D(`${nm(ci)} está operando a <b>${s?esc(corto(s.nom)):'?'}</b>: sale en ${Math.max(1,P.cir.fin-P.dia)} d.`,`${nm(ci)} is operating on <b>${s?esc(corto(s.nom)):'?'}</b>: out in ${Math.max(1,P.cir.fin-P.dia)} d.`)})():D(`${nm(ci)} está libre. Opera a uno a la vez; ese soldado no sale mientras tanto.`,`${nm(ci)} is free. One patient at a time; that soldier stays in meanwhile.`)):D('<b>No tienes Cirujano.</b> Puede tocar la puerta cualquier día.','<b>You have no Surgeon.</b> One may knock any day.')} ${T.camBunker?'':D(`Si dejas a un Camillero en el búnker, los que se quedan sanan ${T.enfCam} más.`,`Leave a Stretcher bearer in the bunker and those who stay heal ${T.enfCam} more.`)}</p>${camFila()}`;
  if(ci&&!P.cir){if(U.pas){const s=P.plantel.find(x=>x.id===U.pas.id);if(!s||!s.pr){U.pas=null;return pCuartel()}
    if(U.pas.slot==null)h+=`<p>${D(`¿Qué pasiva de <b>${esc(corto(s.nom))}</b> cambias?`,`Which of <b>${esc(corto(s.nom))}</b>'s passives do you swap?`)}</p><div class="cCuL">${s.pr.map((k,i)=>`<button class="chico cres" data-a="cuPasS" data-i="${i}">${i+1}. ${i<prN(s)?D(...PR[k].n):D('sin abrir','locked')}</button>`).join('')}</div><div class="ops"><button class="chico" data-a="cuPasX">${D('VOLVER','BACK')}</button></div>`;
    else h+=`<p>${D('Al azar sale más barato; elegida, escoges 1 de 3. Tarda','Random is cheaper; chosen, you pick 1 of 3. Takes')} ${cirDias('pas')} d.</p><div class="cCuL"><button class="chico cres" data-a="cuPasA" ${P.rac>=pasCosto(s,0)?'':'disabled'}>${D('AL AZAR','RANDOM')} (−${pasCosto(s,0)})</button>${U.pas.ops.map(k=>`<button class="chico cres" data-a="cuPasE" data-id2="${k}" ${P.rac>=pasCosto(s,1)?'':'disabled'}><b>${D(...PR[k].n)}</b> ${D(...PR[k].x)} (−${pasCosto(s,1)})</button>`).join('')}</div><div class="ops"><button class="chico" data-a="cuPasX">${D('VOLVER','BACK')}</button></div>`}
   else{const urg=s=>cirMal(s)||s.graves>0?1:0,L=vivosP().filter(libreS).sort((a,b)=>urg(b)-urg(a));h+=`<div class="cCuL">${L.map(s=>{const b=[];if(cirMal(s))b.push(`<button class="chico" data-a="cuOp" data-id2="mal" data-i="${s.id}">${D('QUITAR','REMOVE')} ${D(...CARACTER[s.car].n).toUpperCase()} (${cirDias('mal')} d)</button>`);if(s.graves>0)b.push(`<button class="chico" data-a="cuOp" data-id2="cruz" data-i="${s.id}">${D('CERRAR CRUZ','CLOSE A CROSS')} (${cirDias('cruz')} d)</button>`);if(T.rangos&&s.pr&&s.pr.length)b.push(`<button class="chico" data-a="cuPas" data-i="${s.id}">${D('CAMBIAR PASIVA','SWAP PASSIVE')}</button>`);return b.length?`<div class="cCuR"><span><b>${esc(corto(s.nom))}</b> · ${D(...CL[s.cl].n)}</span>${b.join('')}</div>`:''}).join('')}</div>`}}}
 if(SALA)return `<div class="cSala" style="background-image:url(${artArch(SALA_F[SALA])})"><div class="cSalaT"><h2>${D(...SALA_N[SALA])}</h2>${SALA==='radio'?`<div class="cCuT">${tab('radio',D('RADIO Y MENSAJERO','RADIO AND RUNNER'))}${tab('mis',D('MISIONES','MISSIONS')+((P.mis||[]).length?' · '+P.mis.length:''))}</div>`:''}</div><div class="cSalaP ${SALA==='hom'?'hom':''}">${ofGlobo(U.dice)}${h}</div>${salaFl(-1)}${salaFl(1)}</div>${pHomPlaca()}`;
 return `<div class="cModal"><div class="caja cCu" style="background:linear-gradient(rgba(16,14,9,.8),rgba(16,14,9,.9)),#1a1810 ${U.tab==='hom'?'':'url('+artArch(U.tab==='enf'?'fondo-enfermeria':'fondo-radio')+') center/cover'}"><h2>${D('CUARTEL','QUARTERS')}</h2><div class="cCuT">${tab('radio',D('RADIO Y MENSAJERO','RADIO AND RUNNER'))}${tab('mis',D('MISIONES','MISSIONS')+((P.mis||[]).length?' · '+P.mis.length:''))}${tab('enf',D('ENFERMERÍA','INFIRMARY'))}${T.homenaje?tab('hom',D('HOMENAJE','MEMORIAL')+(homLista().length?' · '+homLista().length:'')):''}</div>${ofGlobo(U.dice)}${h}<div class="ops"><button data-a="cuX">${D('CERRAR','CLOSE')}</button></div></div>${pHomPlaca()}</div>`}
// ---------- VOCES DEL CUARTEL Y DE LOS OBSTÁCULOS (16-dic): «que se sientan vivos» ----------
// Raúl: el Mensajero, el Cirujano, el Radioperador y el Camillero hablan cuando los visitas o hacen algo; el Zapador, el Granadero y el
// Lanzallamas, cuando cavan, truenan o queman. Frase = [subtítulo en español, voz en inglés]. Perilla T.ofHabla (0 con ?prueba).
// Voz (16-dic, ElevenLabs eleven_v4, una toma por frase): voz/of-<tipo>-<h|m>.mp3, 14 archivos; tramos en OF_T['<tipo>-<h|m>'][momento+n]=[inicio,fin].
// Guion, tomas crudas y herramientas: guion/cuartel/ (lineas.json, lineas_m.json, voces.json, armar.py, auditar.py, pon_tramos.py).
Object.assign(T,{ofHabla:location.search.includes('prueba')?0:1});
Object.assign(T,{mapaArte:location.search.includes('prueba')?0:1,fondo:location.search.includes('prueba')?0:1,alto:location.search.includes('prueba')?0:1,altoB:2,altoP:.5,homenaje:location.search.includes('prueba')?0:1,tipos:location.search.includes('prueba')?0:1,tipoNuevo:.5,sangZ:2,sangZR:2});
const OF_DICE={
 radioperador:{saluda:[["Pásale. No toques la perilla: me costó dos noches encontrar esa frecuencia.","Come in. Don't touch the dial: it took me two nights to find that frequency."],["Hay alguien del otro lado. No siempre contesta, pero está.","Someone's on the other end. They don't always answer, but they're there."],["La estática tiene ritmo, ¿sabías? Uno se acostumbra a oírla respirar.","Static has a rhythm, you know? You get used to hearing it breathe."],["Si buscas buenas noticias, vuelve mañana. Hoy solo tengo noticias.","If you want good news, come back tomorrow. Today I just have news."],["Traigo los audífonos puestos desde ayer. Ya ni siento las orejas.","I've had the headphones on since yesterday. Can't feel my ears anymore."],["Cada señal es alguien que todavía pide algo. Eso me gusta pensar.","Every signal is somebody still asking for something. I like to think that."],["Siéntate si quieres. Aquí lo único que se hace es esperar.","Sit if you want. All anyone does in here is wait."],["El aparato está viejo, pero oye mejor que todos nosotros juntos.","The set is old, but it hears better than all of us put together."]],senal:[["Entró limpia. Casi me tira de la silla.","It came in clean. Nearly knocked me off the chair."],["La agarré entre dos truenos. Apunta rápido.","Caught it between two thunderclaps. Write fast."],["Tres segundos de señal. Con eso me bastó.","Three seconds of signal. That was enough for me."],["Alguien allá afuera sigue transmitiendo. Bendita sea su terquedad.","Somebody out there is still transmitting. Bless their stubbornness."],["No prometo que sea buena. Prometo que la oí.","I don't promise it's good. I promise I heard it."],["Ya la tengo marcada. Lo demás es cosa tuya.","I've got it marked. The rest is up to you."]],mision:[["Piden gente. Siempre piden gente.","They're asking for hands. They're always asking for hands."],["No sé quién llama, pero se sabe nuestro indicativo.","I don't know who's calling, but they know our call sign."],["Yo solo paso el recado. A quién mandas lo decides tú.","I just pass the message. Who you send is your call."],["Los de la banca se están oxidando. Dales algo que hacer.","The ones on the bench are getting rusty. Give them something to do."],["Entre más del tipo que piden, mejor regresan. Siempre ha sido así.","The more of the kind they ask for, the better they come back. Always been that way."],["Si no contestamos pronto, dejan de llamar.","If we don't answer soon, they stop calling."]],manda:[["Ya salieron. Dejo el canal abierto, por si acaso.","They're out. I'm keeping the channel open, just in case."],["Les di la frecuencia. Ojalá la usen para avisar que ya vienen.","I gave them the frequency. I hope they use it to say they're coming back."],["Anotado. Ahora viene la parte fea: esperar.","Logged. Now comes the ugly part: waiting."],["Voy a contar las horas. Es lo único que sé hacer bien.","I'll count the hours. It's the only thing I do well."],["Que caminen de día. De noche el aparato solo me trae ruido.","Tell them to walk by day. At night the set brings me nothing but noise."]],baja:[["Llamé toda la noche. Nadie contestó.","I called all night. Nobody answered."],["Su hora de regreso pasó hace mucho. Ya dejé de mirar el reloj.","The return time passed long ago. I've stopped looking at the clock."],["Dejé prendida la luz de la entrada. Por si acaso.","I left the light on by the door. Just in case."],["Debí oír que esa señal sonaba rara. Debí oírlo.","I should have heard that signal sounded wrong. I should have heard it."]]},
 mensajero:{saluda:[["¿Hay recado? Dime a dónde y ya estoy de vuelta.","Got a message? Tell me where and I'm already back."],["Traigo las botas secas por primera vez en la semana. No me lo arruines.","My boots are dry for the first time this week. Don't ruin it for me."],["Me sé el camino de memoria. Lo malo es que el camino cambia.","I know the road by heart. Trouble is, the road changes."],["Corro más rápido cuando oigo algo detrás. O sea, siempre.","I run faster when I hear something behind me. So, always."],["No cargo fusil. Pesa, y lo mío es no estar ahí cuando lleguen.","I don't carry a rifle. It's heavy, and my job is not being there when they arrive."],["Dame una señal y un trago de agua. En ese orden.","Give me a signal and a sip of water. In that order."],["Estaba estirando las piernas. Si no, se les olvida para qué sirven.","I was stretching my legs. Otherwise they forget what they're for."],["La niebla no me asusta. Me asusta lo que camina sin hacer ruido.","Fog doesn't scare me. What scares me is what walks without a sound."]],sale:[["Voy y vengo. No me guardes cena, guárdame la cama.","There and back. Don't save me dinner, save me the bunk."],["Si no vuelvo a tiempo, no manden a nadie a buscarme.","If I'm not back on time, don't send anyone after me."],["Ya me aprendí la ruta. Nos vemos pronto.","I've got the route down. See you soon."],["Tú cuenta los días. Yo voy a contar los pasos.","You count the days. I'll count the steps."],["Sin peso y sin ruido. Así es como se regresa.","Light and quiet. That's how you make it back."],["Deséame suerte. No, mejor deséame piernas.","Wish me luck. No, wish me legs."]],vuelve:[["¡Abran, soy yo! Y no vengo con las manos vacías.","Open up, it's me! And I didn't come empty-handed."],["Estaba justo donde dijo el radio. Por una vez.","It was right where the radio said. For once."],["Pesaba más de lo que pensé. Valió cada paso.","Heavier than I thought. Worth every step."],["No me siguieron. Creo. No volteé a ver.","They didn't follow me. I think. I didn't look back."],["Aquí está. Ahora sí: ¿dónde quedó mi cama?","Here it is. Now, where's my bunk?"],["Corrí la mitad del camino. La otra mitad la corrí más rápido.","I ran half the way. The other half I ran faster."]],vacio:[["Llegué. Pero eso no cabe en una mochila.","I got there. But that's not something you carry in a pack."],["Ahí está, lo vi. Vas a tener que ir en persona.","It's there, I saw it. You'll have to go yourself."],["Mucho camino para volver con puro cansancio.","A long road to come back with nothing but tired legs."],["No pude traerlo. Te marco dónde está.","Couldn't bring it. I'll mark where it is."]]},
 cirujano:{saluda:[["Lávate las manos antes de tocar algo. Sí, tú también.","Wash your hands before you touch anything. Yes, you too."],["No me sobra morfina, así que tráeme pacientes valientes.","I've no morphine to spare, so bring me brave patients."],["Aquí adentro mando yo. Allá afuera, tú. Así nos llevamos bien.","In here I give the orders. Out there, you do. That's how we get along."],["Hoy no he perdido a nadie. No lo digas muy fuerte.","I haven't lost anyone today. Don't say it too loud."],["Coso carne, no milagros. Aunque a veces se parecen.","I stitch flesh, not miracles. Though sometimes they look alike."],["¿Vienes de visita o vienes sangrando? Necesito saber qué mesa usar.","Are you visiting or bleeding? I need to know which table to use."],["Me tiemblan las manos hasta que agarro el bisturí. Luego ya no.","My hands shake until I pick up the scalpel. Then they don't."],["Tengo hilo, alcohol y paciencia. Lo que me sobra es el hilo.","I have thread, alcohol and patience. Thread is the one I have plenty of."]],opera:[["A la mesa. Y que alguien le detenga los hombros.","On the table. And somebody hold the shoulders."],["Esto va a doler. Mentirte no te ayudaría en nada.","This is going to hurt. Lying to you wouldn't help."],["Dame un par de días. Va a salir de aquí mejor de como entró.","Give me a couple of days. They'll walk out better than they came in."],["Muerde esto. Y no me mires las manos.","Bite on this. And don't watch my hands."],["Cierro la cortina. Nadie entra hasta que yo salga.","I'm drawing the curtain. Nobody comes in until I come out."],["Ya he hecho esto antes. Casi siempre sale bien.","I've done this before. It almost always goes well."]],ocupado:[["Ahora no. Tengo a alguien abierto en la mesa.","Not now. I've got someone open on the table."],["Habla bajo. Apenas logró dormirse.","Keep your voice down. Sleep only just came."],["Va bien. Pregúntame mañana y te digo si sigue yendo bien.","It's going well. Ask me tomorrow and I'll tell you if it still is."],["Si no vienes a ayudar, no me tapes la luz.","If you're not here to help, don't block my light."],["De uno en uno. No tengo más que dos manos.","One at a time. I've only got two hands."]],bien:[["Listo. Hoy que no cargue nada pesado. Mañana, lo que quieras.","Done. No heavy lifting today. Tomorrow, whatever you want."],["Salió mejor que yo. Tampoco es tan difícil.","Came out better than me. Not that it's hard."],["Cerré bien. Si se abre, no fue culpa mía.","I closed it right. If it opens, that's not on me."],["Uno más que sale caminando. Llevo la cuenta, ¿sabes?","One more walking out. I keep count, you know."],["Ya está. Dile que me debe un cigarro.","It's done. Tell them they owe me a cigarette."],["No fue bonito, pero fue rápido.","It wasn't pretty, but it was quick."]],pasiva:[["No le cambié las manos. Le cambié la costumbre.","I didn't change the hands. I changed the habit."],["A veces basta con quitar lo que estorba.","Sometimes it's enough to take out what's in the way."],["Va a pelear distinto. Dale un día para acostumbrarse.","They'll fight differently now. Give it a day to settle."],["No me preguntes cómo funciona. Funciona.","Don't ask me how it works. It works."],["Cada vez cuesta más. El cuerpo se acuerda.","It costs more every time. The body remembers."]]},
 camillero:{saluda:[["Pasa. Aquí adentro se habla bajito.","Come in. We keep our voices low in here."],["Les cambié las vendas hace un rato. Están descansando.","I changed their bandages a while ago. They're resting."],["Si me dejas en el búnker, yo los cuido. Vete sin pendiente.","Leave me in the bunker and I'll look after them. Go easy."],["Cargo a los que ya no pueden caminar. Alguien tiene que hacerlo.","I carry the ones who can't walk anymore. Somebody has to."],["Les cuento historias para que se duerman. Casi todas son mentira.","I tell them stories so they'll sleep. Most of them are lies."],["No estudié medicina. Pero sé cuándo alguien necesita agua y cuándo compañía.","I never studied medicine. But I know when someone needs water and when they need company."],["Hoy nadie gritó en la noche. Es un buen día.","Nobody screamed in the night. That's a good day."],["Tengo la camilla lista. Ojalá hoy no se use.","The stretcher's ready. I hope it stays empty today."]],cura:[["Dormí poco, pero amanecieron mejor.","I slept little, but they woke up better."],["Agua limpia, vendas secas y alguien que escuche. No hay más secreto.","Clean water, dry bandages and someone to listen. That's the whole secret."],["Ya puede cerrar el puño. Mañana, el fusil.","They can make a fist again. Tomorrow, the rifle."],["La fiebre cedió en la madrugada. No me moví de ahí.","The fever broke before dawn. I didn't leave their side."],["Se quejan menos. Eso siempre es buena señal.","They complain less. That's always a good sign."],["Un día más en cama y salen caminando.","One more day in bed and they'll walk out."]]},
 zapador:{ob_ve:[["Esa tierra está removida. Ahí hay algo; déjamelo a mí.","That earth's been turned. Something's under there; leave it to me."],["Alguien enterró eso con prisa. Pásenme la pala.","Someone buried that in a hurry. Hand me the shovel."],["Un montón así no se hace solo. Yo lo abro.","A mound like that doesn't make itself. I'll open it."],["Diez minutos y te digo qué esconde.","Ten minutes and I'll tell you what it's hiding."]],ob_abre:[["¡Toqué madera! Ayúdenme a sacarlo.","I hit wood! Help me get it out."],["La pala no miente. Aquí estaba.","The shovel doesn't lie. Here it was."],["Tierra blanda arriba, dura abajo. Lo enterraron hace poco.","Soft earth on top, hard below. It was buried not long ago."],["He cavado trincheras más hondas que esto sin despertarme.","I've dug deeper trenches than this in my sleep."],["Ya está. Y de paso nos queda un hoyo para cubrirnos.","There. And now we've got a hole to take cover in."],["No sé quién lo dejó, pero gracias.","I don't know who left it, but thank you."],["Cuidado con la orilla, se desmorona. Listo, sáquenlo.","Mind the edge, it crumbles. Right, pull it out."],["Me duele la espalda y valió la pena.","My back hurts and it was worth it."]]},
 granadero:{ob_ve:[["Eso no se quita a mano. Se quita con ruido.","You don't move that by hand. You move it with noise."],["Denme dos granadas y diez pasos de distancia.","Give me two grenades and ten paces of distance."],["Conozco esas rocas. Sé dónde les duele.","I know rocks like those. I know where it hurts them."],["¿Quieren pasar? Tápense los oídos.","You want through? Cover your ears."]],ob_abre:[["¡Fuego en el hoyo!","Fire in the hole!"],["¡Al suelo! … Ya. Ya pueden mirar.","Everybody down! … There. You can look now."],["Ja. Les dije que se quitaba con ruido.","Ha. Told you noise would move it."],["Se abrió justo donde la puse. Qué belleza.","It split right where I set it. Beautiful."],["Si algo nos oyó, que venga. Todavía me quedan.","If anything heard that, let it come. I've got more."],["Esperen a que baje el polvo. No quiero sorpresas.","Wait for the dust to settle. I don't want surprises."],["Una menos en el cinturón, un camino más en el mapa.","One less on the belt, one more road on the map."],["Me zumban los oídos. Buena señal.","My ears are ringing. Good sign."]]},
 lanzallamas:{ob_ve:[["Madera seca. Me la dejaron de regalo.","Dry wood. They left it for me like a gift."],["Háganse para atrás. Esto prende rápido.","Step back. This catches fast."],["Yo abro ese paso. Nomás denme un minuto y aire.","I'll open that way. Just give me a minute and some air."],["Ramas amontonadas así… alguien no quería que pasáramos.","Branches piled like that… someone didn't want us through."]],ob_abre:[["Mírenlo arder. Nada estorba para siempre.","Watch it burn. Nothing stays in the way forever."],["Listo. Pisen donde ya no hay brasa.","Done. Step where the embers are out."],["El fuego no pregunta. Por eso lo cargo.","Fire doesn't ask questions. That's why I carry it."],["Olía a resina. Casi me dio lástima.","It smelled of resin. I almost felt sorry."],["Esperen a que baje el humo. Lo que haya detrás también espera.","Wait for the smoke to drop. Whatever's behind it is waiting too."],["Gasté poco tanque. Ardía con ganas.","Barely used the tank. It wanted to burn."],["Ya se ve el camino entre la ceniza. Vamos.","You can see the path through the ash. Let's go."],["Por un momento hizo calor de verdad.","For a moment it was actually warm."]]}};
// las mujeres dicen frases PROPIAS (mismos momentos y cantidades), como la Exploradora
const OF_DICE_M={
 radioperador:{saluda:[["Cierra la puerta despacio. El aparato se asusta con los portazos.","Close the door gently. The set gets jumpy when doors slam."],["Hay voces ahí adentro que no hablan ningún idioma. Yo las anoto igual.","There are voices in there that speak no language. I write them down anyway."],["No he dormido, pero tampoco se me ha escapado nada.","I haven't slept, but I haven't missed a thing either."],["Si vienes por noticias, siéntate. Si vienes por consuelo, también.","If you came for news, sit down. If you came for comfort, sit down too."],["Me sé la estática de memoria. Cuando cambia, lo noto antes que nadie.","I know the static by heart. When it changes, I notice before anyone."],["Alguien sigue llamando allá afuera. Mientras llamen, yo contesto.","Someone keeps calling out there. As long as they call, I answer."],["Tengo café frío y una frecuencia nueva. Escoge.","I've got cold coffee and a new frequency. Pick one."],["Este radio es terco. Nos entendemos bien.","This radio is stubborn. We understand each other."]],senal:[["Llegó clarita. Hasta gusto me dio.","It came through clear. Almost made me smile."],["La pesqué de madrugada. Por poco se me va.","I caught it before dawn. It nearly slipped away."],["Fue un parpadeo, pero la tengo.","It was a blink, but I've got it."],["Alguien no se rinde allá afuera. Nosotros tampoco.","Someone out there won't give up. Neither will we."],["No sé si es buena. Sé que es de verdad.","I can't say it's good. I can say it's real."],["Te la marqué en el mapa. Ve con cuidado.","I marked it on your map. Go carefully."]],mision:[["Otra vez piden manos. Nunca piden otra cosa.","They want hands again. They never ask for anything else."],["No dan nombre, pero se saben el nuestro.","They give no name, but they know ours."],["Yo transmito. La decisión es tuya, y qué bueno.","I transmit. The decision is yours, and I'm glad of it."],["Hay gente sentada sin hacer nada. Esto les vendría bien.","There are people sitting idle. This would do them good."],["Manda lo que piden y vuelven enteros. Casi siempre.","Send what they ask for and they come back whole. Nearly always."],["No van a esperar mucho. Nunca esperan.","They won't wait long. They never do."]],manda:[["Van en camino. No apago el aparato hasta que vuelvan.","They're on their way. I'm not switching off until they're back."],["Les dije que avisen cuando vengan de regreso. Más les vale.","I told them to call when they head back. They'd better."],["Apuntado. Ahora me toca lo de siempre: escuchar.","Noted. Now it's the usual for me: listening."],["Aquí voy a estar. No tengo otro lugar donde estar.","I'll be right here. I've nowhere else to be."],["Que no caminen de noche. De noche solo oigo cosas feas.","Don't let them walk at night. At night I only hear ugly things."]],baja:[["Repetí su indicativo hasta quedarme sin voz.","I repeated the call sign until my voice gave out."],["Ya tendría que haber llamado. Hace horas.","The call should have come by now. Hours ago."],["Dejé su taza servida. Ahí sigue.","I left the cup set out. It's still there."],["Esa señal sonaba demasiado limpia. Debí decirlo.","That signal sounded too clean. I should have said so."]]},
 mensajero:{saluda:[["¿Tienes algo para mí? Si no corro, se me duermen las piernas.","Got something for me? My legs go numb if I don't run."],["Conozco cada hoyo del camino. Los nuevos también.","I know every hole in the road. The new ones too."],["Dime a dónde, y no me digas cuánto pesa.","Tell me where, and don't tell me how heavy."],["Todavía no me alcanza nada. Pienso seguir así.","Nothing has caught me yet. I plan to keep it that way."],["Viajo ligera: una cantimplora y ganas de volver.","I travel light: a canteen and a will to come back."],["Estaba remendando las botas. Es lo único que me dolería perder.","I was mending my boots. They're the only thing I'd mind losing."],["Con niebla corro de oído. Funciona mejor de lo que crees.","In the fog I run by ear. It works better than you'd think."],["No me pidas que pelee. Pídeme que llegue.","Don't ask me to fight. Ask me to get there."]],sale:[["Me voy antes de pensarlo mucho.","I'm leaving before I think too hard about it."],["Si tardo, es que di un rodeo. No es que no vuelva.","If I'm late, I took the long way. It doesn't mean I'm not coming."],["Traigo la ruta en la cabeza. Guárdenme un lugar junto al fuego.","The route's in my head. Keep me a spot by the fire."],["Cuenten hasta que vuelva. Despacito.","Count until I'm back. Slowly."],["Paso corto y vista larga. Ya vuelvo.","Short steps, long eyes. I'll be back."],["No me despidan. Es de mala suerte.","Don't say goodbye. It's bad luck."]],vuelve:[["¡Soy yo, no disparen! Traigo cosas.","It's me, don't shoot! I brought things."],["El radio tenía razón. Apúntenlo, que no pasa seguido.","The radio was right. Write it down, it doesn't happen often."],["Casi lo suelto dos veces. Qué bueno que no.","I nearly dropped it twice. Glad I didn't."],["Algo me siguió un rato. Luego se aburrió.","Something followed me a while. Then it got bored."],["Entregado. Me deben una siesta.","Delivered. You owe me a nap."],["No paré ni a tomar agua. Ahora sí: denme agua.","I didn't even stop for water. Now give me water."]],vacio:[["Lo encontré. Pero eso no lo mueve una sola persona.","I found it. But one person can't move that."],["Está donde dijeron. Tienes que verlo con tus propios ojos.","It's where they said. You need to see it with your own eyes."],["Fui y vine de balde. Bueno, no tanto: ya me sé el camino.","There and back for nothing. Well, not nothing: I know the way now."],["No era para cargarse. Te digo cómo llegar.","It wasn't something to carry. I'll tell you how to get there."]]},
 cirujano:{saluda:[["Si no sangras, no toques nada. Si sangras, siéntate.","If you're not bleeding, don't touch anything. If you are, sit down."],["Hiervo el instrumental tres veces. La cuarta es por superstición.","I boil the instruments three times. The fourth is superstition."],["Aquí no hay rangos. Hay heridos y hay estorbos.","There are no ranks in here. There are wounded and there are obstacles."],["Hoy todos respiran. Toco madera.","Everyone's breathing today. Knock on wood."],["No hago magia. Hago costuras, y las hago bien.","I don't do magic. I do stitches, and I do them well."],["Dime dónde duele antes de que yo adivine. Adivinando soy peor.","Tell me where it hurts before I guess. I'm worse when I guess."],["Traigo el pulso firme y el humor pésimo. Aprovecha lo primero.","My hand is steady and my mood is foul. Make use of the first."],["Me quedan vendas para una semana. O para un mal día.","I've bandages for a week. Or for one bad day."]],opera:[["A la mesa, con cuidado. No es un costal.","Onto the table, gently. That's not a sack of flour."],["Va a doler y va a pasar. En ese orden.","It will hurt and it will pass. In that order."],["Dame un par de días. No prometo milagros, prometo trabajo.","Give me a couple of days. I don't promise miracles, I promise work."],["Aprieta los dientes y mira el techo.","Clench your teeth and look at the ceiling."],["Todos afuera. Necesito silencio y luz.","Everybody out. I need quiet and light."],["He cerrado cosas peores con menos hilo.","I've closed worse with less thread."]],ocupado:[["Ahorita no puedo. Tengo las manos adentro de alguien.","I can't right now. My hands are inside someone."],["Shh. Si despierta, me cuesta el doble.","Shh. If they wake up, it costs me double."],["Va saliendo. No me hagas decir más todavía.","It's coming along. Don't make me say more yet."],["O detienes la lámpara o te vas.","Either hold the lamp or leave."],["Espera tu turno. Aquí se entra de uno en uno.","Wait your turn. One at a time in here."]],bien:[["Terminé. Hoy, a dormir; y mañana, nada de hacerse el valiente.","Finished. Sleep today, and no playing the hero tomorrow."],["Quedó derechito. Me salió mejor de lo que esperaba.","It set straight. Better than I expected."],["La costura aguanta. Lo demás depende de que obedezca.","The stitching will hold. The rest depends on following orders."],["Uno más de vuelta en la fila. Me gusta cuando salen por su propio pie.","Another one back in line. I like it when they leave on their own feet."],["Listo. Que me pague con una ración decente.","Done. I'll take payment in a decent ration."],["Fue rápido. Casi ni gritó.","It was quick. Hardly a scream."]],pasiva:[["Le quité una maña y le dejé otra mejor.","I took out one habit and left a better one."],["El cuerpo aprende si una sabe dónde tocar.","The body learns if you know where to touch."],["Se va a mover distinto. Que no se asuste.","They'll move differently. Tell them not to be alarmed."],["No viene en los libros. Viene en mis manos.","It's not in the books. It's in my hands."],["La próxima va a costar más. No es capricho.","Next time it will cost more. It's not a whim."]]},
 camillero:{saluda:[["Pasa sin hacer ruido. Dos apenas se durmieron.","Come in quietly. Two of them just fell asleep."],["Les di caldo caliente. Es lo único que nunca falla.","I gave them hot broth. It's the one thing that never fails."],["Déjame aquí cuando salgas. Alguien tiene que velarlos.","Leave me here when you go out. Someone has to keep watch over them."],["He cargado gente más pesada que yo. No sé cómo, pero llegué.","I've carried people heavier than me. I don't know how, but I made it."],["Les canto bajito. Dicen que desafino, pero se duermen.","I sing to them softly. They say I'm off key, but they sleep."],["No sé de medicina. Sé quedarme.","I don't know medicine. I know how to stay."],["Anoche nadie me llamó. Casi no lo creo.","Nobody called for me last night. I can hardly believe it."],["Tengo las cobijas secas. Hoy eso es un lujo.","The blankets are dry. Today that's a luxury."]],cura:[["Pasé la noche en vela, pero valió la pena.","I sat up all night, but it was worth it."],["Les cambié las vendas y les oí las quejas. Las dos cosas curan.","I changed their bandages and listened to their complaints. Both heal."],["Hoy ya se sentó en la cama. Mañana se para.","They sat up in bed today. Tomorrow they'll stand."],["Le tuve la mano hasta que dejó de temblar.","I held their hand until the shaking stopped."],["Ya pidieron de comer. Esa es la mejor señal.","They asked for food. That's the best sign there is."],["Con otro día de descanso, vuelven contigo.","One more day of rest and they're back with you."]]},
 zapador:{ob_ve:[["Esa tierra no se asentó sola. Déjenme verla.","That earth didn't settle on its own. Let me look."],["Ahí enterraron algo. Traigo la pala.","Something's buried there. I've got the shovel."],["Es trabajo de una hora. De media, si nadie me habla.","It's an hour's work. Half, if nobody talks to me."],["Sé leer un montón de tierra. Este esconde algo.","I can read a mound of earth. This one's hiding something."]],ob_abre:[["¡Aquí hay algo duro! Vengan a jalar.","There's something solid here! Come and pull."],["Lo sabía. La tierra no engaña a quien la conoce.","I knew it. Earth doesn't fool those who know it."],["Lo taparon de prisa. Ni apisonaron.","They covered it in a rush. Didn't even tamp it down."],["Esto no es nada. He abierto zanjas bajo la lluvia.","This is nothing. I've dug ditches in the rain."],["Listo. Y el hoyo nos sirve de parapeto.","Done. And the hole will do as cover."],["Quien lo haya guardado, ojalá no vuelva por él.","Whoever stashed it, I hope they don't come back for it."],["Agárrenlo de ese lado. A la cuenta de tres.","Grab it from that side. On three."],["Traigo ampollas nuevas y no me quejo.","I've got new blisters and no complaints."]]},
 granadero:{ob_ve:[["Con las manos, nunca. Con esto, en un momento.","By hand, never. With this, in a moment."],["Aléjense. Más. Otro poquito más.","Move back. More. A little more."],["Toda pila de piedras tiene un punto débil. Ya lo vi.","Every pile of stones has a weak spot. I see it."],["Va a sonar fuerte. Avísenles a los nerviosos.","It's going to be loud. Warn the jumpy ones."]],ob_abre:[["¡Granada va!","Grenade out!"],["¡Cúbranse! … Listo. Ya pasó.","Take cover! … Done. It's over."],["¿Vieron? Limpio. Como cortar pan.","See that? Clean. Like slicing bread."],["Cayó para donde yo quería. Así da gusto.","It fell the way I wanted. That's satisfying."],["Nos oyeron hasta el otro lado del valle. Ni modo.","They heard us clear across the valley. Can't be helped."],["No pasen todavía, hay piedra suelta.","Don't cross yet, there's loose rock."],["Me queda una menos. Bien gastada.","I'm one short now. Well spent."],["Qué silencio queda después, ¿no?","Funny how quiet it gets afterwards, isn't it?"]]},
 lanzallamas:{ob_ve:[["Leña seca y viento a favor. Mejor, imposible.","Dry wood and the wind behind us. Couldn't be better."],["Todos atrás de mí. El fuego no distingue.","Everyone behind me. Fire doesn't choose."],["Eso lo abro yo. Tápense la nariz.","I'll open that. Cover your noses."],["Alguien apiló esas ramas con cuidado. Lástima de trabajo.","Someone stacked those branches with care. Pity about their work."]],ob_abre:[["Así. Que se consuma solo.","There. Let it burn itself out."],["Ya pueden pasar. Por la orilla, que el centro todavía quema.","You can cross now. Keep to the edge, the middle's still hot."],["No me gusta el fuego. Me gusta lo que deja libre.","I don't love fire. I love what it clears."],["Tronó la madera como si se quejara.","The wood cracked like it was complaining."],["Dejen que se vaya el humo. No quiero entrar a ciegas.","Let the smoke clear. I don't want to walk in blind."],["Bastó un soplo. Estaba pidiendo arder.","One breath was enough. It was begging to burn."],["Ceniza y camino. Adelante.","Ash and a road. Move on."],["Me calenté las manos. Algo es algo.","Warmed my hands, at least. That's something."]]}};
const OF_T={"radioperador-h":{"saluda1":[0.03,5.01],"saluda2":[5.37,9.96],"saluda3":[10.32,14.57],"saluda4":[14.93,19.57],"saluda5":[19.93,24.43],"saluda6":[24.79,29.62],"saluda7":[29.98,33.48],"saluda8":[33.84,37.95],"senal1":[38.31,41.72],"senal2":[42.08,45.11],"senal3":[45.47,48.49],"senal4":[48.85,53.25],"senal5":[53.61,57.01],"senal6":[57.37,60.01],"mision1":[60.37,64.41],"mision2":[64.77,68.23],"mision3":[68.59,72.3],"mision4":[72.66,76.4],"mision5":[76.76,81.84],"mision6":[82.2,85.21],"manda1":[85.57,89.21],"manda2":[89.57,93.7],"manda3":[94.06,97.84],"manda4":[98.2,101.52],"manda5":[101.88,106.75],"baja1":[107.11,110.4],"baja2":[110.76,115.29],"baja3":[115.65,119.31],"baja4":[119.67,124.06]},"mensajero-h":{"saluda1":[0.03,3.59],"saluda2":[3.95,8.31],"saluda3":[8.67,12.63],"saluda4":[12.99,17.03],"saluda5":[17.39,22.79],"saluda6":[23.15,26.62],"saluda7":[26.98,30.74],"saluda8":[31.1,35.86],"sale1":[36.22,40.36],"sale2":[40.72,44.57],"sale3":[44.93,48.21],"sale4":[48.57,52.13],"sale5":[52.49,55.98],"sale6":[56.34,60.14],"vuelve1":[60.5,63.9],"vuelve2":[64.26,67.56],"vuelve3":[67.92,72.18],"vuelve4":[72.54,76.56],"vuelve5":[76.92,80.87],"vuelve6":[81.23,85.23],"vacio1":[85.59,89.47],"vacio2":[89.83,93.44],"vacio3":[93.8,97.92],"vacio4":[98.28,101.17]},"cirujano-h":{"saluda1":[0.03,4.06],"saluda2":[4.42,8.23],"saluda3":[8.59,13.62],"saluda4":[13.98,17.53],"saluda5":[17.89,22.39],"saluda6":[22.75,26.85],"saluda7":[27.21,31.42],"saluda8":[31.78,37.04],"opera1":[37.4,40.0],"opera2":[40.36,43.45],"opera3":[43.81,47.22],"opera4":[47.58,50.26],"opera5":[50.62,54.5],"opera6":[54.86,58.19],"ocupado1":[58.55,61.53],"ocupado2":[61.89,65.15],"ocupado3":[65.51,69.37],"ocupado4":[69.73,72.53],"ocupado5":[72.89,75.81],"bien1":[76.17,81.01],"bien2":[81.37,84.43],"bien3":[84.79,88.73],"bien4":[89.09,92.48],"bien5":[92.84,95.9],"bien6":[96.26,98.95],"pasiva1":[99.31,102.49],"pasiva2":[102.85,105.9],"pasiva3":[106.26,109.36],"pasiva4":[109.72,112.45],"pasiva5":[112.81,116.49]},"camillero-h":{"saluda1":[0.03,2.94],"saluda2":[3.3,6.68],"saluda3":[7.04,10.63],"saluda4":[10.99,15.15],"saluda5":[15.51,19.53],"saluda6":[19.89,25.33],"saluda7":[25.69,28.99],"saluda8":[29.35,32.67],"cura1":[33.03,36.5],"cura2":[36.86,42.25],"cura3":[42.61,46.62],"cura4":[46.98,50.78],"cura5":[51.14,54.3],"cura6":[54.66,57.38]},"zapador-h":{"ob_ve1":[0.03,4.04],"ob_ve2":[4.4,7.61],"ob_ve3":[7.97,11.36],"ob_ve4":[11.72,14.31],"ob_abre1":[14.67,17.22],"ob_abre2":[17.58,20.82],"ob_abre3":[21.18,26.68],"ob_abre4":[27.04,30.61],"ob_abre5":[30.97,35.65],"ob_abre6":[36.01,39.01],"ob_abre7":[39.37,43.62],"ob_abre8":[43.98,47.38]},"granadero-h":{"ob_ve1":[0.03,3.86],"ob_ve2":[4.22,7.37],"ob_ve3":[7.73,11.23],"ob_ve4":[11.59,14.19],"ob_abre1":[14.55,15.91],"ob_abre2":[16.27,19.88],"ob_abre3":[20.24,23.58],"ob_abre4":[23.94,28.38],"ob_abre5":[28.74,33.72],"ob_abre6":[34.08,38.46],"ob_abre7":[38.82,42.99],"ob_abre8":[43.35,47.01]},"lanzallamas-h":{"ob_ve1":[0.03,3.58],"ob_ve2":[3.94,6.51],"ob_ve3":[6.87,10.37],"ob_ve4":[10.73,14.96],"ob_abre1":[15.32,19.42],"ob_abre2":[19.78,22.84],"ob_abre3":[23.2,27.22],"ob_abre4":[27.58,31.49],"ob_abre5":[31.85,36.37],"ob_abre6":[36.73,40.43],"ob_abre7":[40.79,44.25],"ob_abre8":[44.61,47.2]},"radioperador-m":{"saluda1":[0.03,4.25],"saluda2":[4.61,9.42],"saluda3":[9.78,13.78],"saluda4":[14.14,19.51],"saluda5":[19.87,24.94],"saluda6":[25.3,30.03],"saluda7":[30.39,34.61],"saluda8":[34.97,38.69],"senal1":[39.05,42.52],"senal2":[42.88,46.41],"senal3":[46.77,49.14],"senal4":[49.5,52.85],"senal5":[53.21,57.13],"senal6":[57.49,60.33],"mision1":[60.69,65.0],"mision2":[65.36,68.39],"mision3":[68.75,72.88],"mision4":[73.24,76.7],"mision5":[77.06,81.67],"mision6":[82.03,84.87],"manda1":[85.23,88.86],"manda2":[89.22,92.78],"manda3":[93.14,97.29],"manda4":[97.65,100.8],"manda5":[101.16,105.69],"baja1":[106.05,109.63],"baja2":[109.99,113.55],"baja3":[113.91,117.39],"baja4":[117.75,121.53]},"mensajero-m":{"saluda1":[0.03,3.8],"saluda2":[4.16,7.6],"saluda3":[7.96,10.78],"saluda4":[11.14,14.8],"saluda5":[15.16,18.88],"saluda6":[19.24,23.07],"saluda7":[23.43,27.18],"saluda8":[27.54,30.62],"sale1":[30.98,33.63],"sale2":[33.99,37.94],"sale3":[38.3,41.86],"sale4":[42.22,45.06],"sale5":[45.42,48.92],"sale6":[49.28,51.84],"vuelve1":[52.2,55.04],"vuelve2":[55.4,59.74],"vuelve3":[60.1,63.63],"vuelve4":[63.99,68.46],"vuelve5":[68.82,71.77],"vuelve6":[72.13,75.61],"vacio1":[75.97,79.59],"vacio2":[79.95,83.83],"vacio3":[84.19,89.43],"vacio4":[89.79,93.43]},"cirujano-m":{"saluda1":[0.03,4.65],"saluda2":[5.01,9.38],"saluda3":[9.74,14.26],"saluda4":[14.62,17.81],"saluda5":[18.17,22.46],"saluda6":[22.82,26.9],"saluda7":[27.26,32.23],"saluda8":[32.59,36.63],"opera1":[36.99,40.78],"opera2":[41.14,44.62],"opera3":[44.98,49.42],"opera4":[49.78,52.17],"opera5":[52.53,55.53],"opera6":[55.89,58.1],"ocupado1":[58.46,61.91],"ocupado2":[62.27,65.56],"ocupado3":[65.92,69.14],"ocupado4":[69.5,71.8],"ocupado5":[72.16,75.19],"bien1":[75.55,80.04],"bien2":[80.4,83.63],"bien3":[83.99,88.37],"bien4":[88.73,93.1],"bien5":[93.46,96.92],"bien6":[97.28,100.01],"pasiva1":[100.37,103.38],"pasiva2":[103.74,106.51],"pasiva3":[106.87,110.32],"pasiva4":[110.68,113.93],"pasiva5":[114.29,117.71]},"camillero-m":{"saluda1":[0.03,3.45],"saluda2":[3.81,8.3],"saluda3":[8.66,13.14],"saluda4":[13.5,18.45],"saluda5":[18.81,23.48],"saluda6":[23.84,26.83],"saluda7":[27.19,31.23],"saluda8":[31.59,35.57],"cura1":[35.93,39.38],"cura2":[39.74,44.8],"cura3":[45.16,49.31],"cura4":[49.67,52.75],"cura5":[53.11,57.47],"cura6":[57.83,61.12]},"zapador-m":{"ob_ve1":[0.03,3.26],"ob_ve2":[3.62,6.62],"ob_ve3":[6.98,10.48],"ob_ve4":[10.84,14.64],"ob_abre1":[15.0,17.94],"ob_abre2":[18.3,22.5],"ob_abre3":[22.86,26.83],"ob_abre4":[27.19,30.92],"ob_abre5":[31.28,34.63],"ob_abre6":[34.99,39.09],"ob_abre7":[39.45,42.32],"ob_abre8":[42.68,46.08]},"granadero-m":{"ob_ve1":[0.03,4.22],"ob_ve2":[4.58,8.27],"ob_ve3":[8.63,12.48],"ob_ve4":[12.84,16.32],"ob_abre1":[16.68,17.93],"ob_abre2":[18.29,21.58],"ob_abre3":[21.94,26.3],"ob_abre4":[26.66,31.24],"ob_abre5":[31.6,35.8],"ob_abre6":[36.16,39.54],"ob_abre7":[39.9,43.75],"ob_abre8":[44.11,48.32]},"lanzallamas-m":{"ob_ve1":[0.03,4.17],"ob_ve2":[4.53,8.12],"ob_ve3":[8.48,10.93],"ob_ve4":[11.29,15.82],"ob_abre1":[16.18,19.13],"ob_abre2":[19.49,23.61],"ob_abre3":[23.97,27.86],"ob_abre4":[28.22,31.23],"ob_abre5":[31.59,35.5],"ob_abre6":[35.86,40.0],"ob_abre7":[40.36,43.39],"ob_abre8":[43.75,47.06]}},ofUlt={},ofSx=s=>/-m\d/.test((s&&s.rt)||'')?'m':'h',ofArch=l=>'voz/of-'+l.cl+'-'+l.sx+'.mp3',ofTramo=l=>(OF_T[l.cl+'-'+l.sx]||{})[l.k+(l.i+1)]||null;
// una frase del momento k de ese soldado, sin repetir hasta agotar las de ese momento
function ofLinea(s,k){const sx=ofSx(s),cf=s&&(OF_DICE[s.cl]?s.cl:famDe(s.cl)),L=s&&((sx==='m'?OF_DICE_M:OF_DICE)[cf]||{})[k]||[];if(!L.length)return null;const u=ofUlt[sx+s.cl+k]=ofUlt[sx+s.cl+k]||[];if(u.length>=L.length)u.length=0;let i;do{i=rnd(L.length)}while(u.includes(i));u.push(i);return {cl:cf,k,i,sid:s.id,sx,es:L[i][0],en:L[i][1]}}
function ofSuena(l){if(turbo||!l||!T.voces||!H.vozTramo)return;const tm=ofTramo(l);if(tm){try{H.vozTramo(ofArch(l),tm[0],tm[1])}catch(e){}}}
// al abrir el cuartel o salir al mapa se precargan los archivos de voz de los que pueden hablar ahí
const OF_PRE={};function ofPre(L){if(turbo||!T.ofHabla||!T.voces||!H.precargaVoz)return;(L||[]).forEach(s=>{if(!s)return;const k=s.cl+'-'+ofSx(s),src='voz/of-'+k+'.mp3';if(OF_T[k]&&!OF_PRE[src]){OF_PRE[src]=1;try{H.precargaVoz(src)}catch(e){}}})}
// la dice ahora (con su voz, si ya está grabada) · la deja escrita en el parte de la mañana (sin voz)
function ofHabla(s,k){if(!T.ofHabla||turbo||!s)return null;const l=ofLinea(s,k);if(l)ofSuena(l);return l}
const ofTxt=l=>D('«'+esc(l.es)+'»','“'+esc(l.en)+'”'),ofCita=(s,k)=>{if(!T.ofHabla||turbo||!s)return '';const l=ofLinea(s,k);return l?` <i class="cDijo">${ofTxt(l)}</i>`:''};
const ofGlobo=l=>{const s=l&&P.plantel.find(x=>x.id===l.sid);return s?`<div class="cOf"><i style="background-image:url(${fotoS(s)})"></i><span><b>${esc(corto(s.nom)).toUpperCase()} · ${D(...CL[s.cl].n).toUpperCase()}</b>${ofTxt(l)}</span></div>`:''};
// música del cuartel (Raúl, 16-dic): «Static in the Bunker» en la sala de radio y misiones, «Candlelight in the Trenches» en la enfermería; al cerrar vuelve la del búnker.
// Temas 'sala-radio' y 'enfermeria' de la tabla MUS de index.html. Perilla T.cuMus (0 con ?prueba).
Object.assign(T,{cuMus:location.search.includes('prueba')?0:1});

// ---------- HOMENAJE (16-dic, idea de Raúl): en el cuartel, un muro con la placa de identificación de cada caído ----------
// Tocas una placa: se acerca hasta que lees el nombre; la tocas otra vez y se voltea: rango, edad, familia y cómo cayó.
// La edad se genera sola la primera vez y se queda guardada en el soldado. Perilla T.homenaje (0 con ?prueba). Música: mus/m-homenaje.mp3.
// Arte de Raúl (16-dic): fondo-homenaje.png (muro) y las placas ui-placa / ui-placa-dorso, recortadas por código en placa-v.png (colgada),
// placa-h.png y placa-dorso-h.png (acostadas, para leerlas de cerca). En celular, las copias de movil/.
// Letra (Raúl, 16-dic: «como se graban en la vida real»): monoespaciada y en relieve, como la de las máquinas de estampar placas (Share Tech Mono).
const homLista=()=>P.plantel.filter(s=>s.caido).sort((a,b)=>(a.cayoDia||0)-(b.cayoDia||0)||a.id-b.id);
function edadDe(s){if(!s)return 0;if(!s.edad){let h=s.id*7;for(const c of String(s.nom))h=(h*31+c.charCodeAt(0))%9973;s.edad=18+(h%8)+(h%3===0?h%13:0)+({E:0,D:0,C:2,B:4,A:6,S:9})[s.rg]}return s.edad}
const homFam=s=>FAM[s.cl]?D(...FAM_N[FAM[s.cl]])+(FAM[s.cl]!==s.cl?' · '+D(...CL[s.cl].n):''):D(...((CL[s.cl]||{}).n||['','']));
const plArch=n=>(RET_MOVIL?'movil/':'')+n+'.png';
function pHomenaje(){const L=homLista();if(!L.length)return `<p class="chi cHomN">${D('El muro está vacío. Que siga así.','The wall is empty. May it stay that way.')}</p>`;
 return `<p class="chi">${D('Una placa por cada uno que no volvió. Toca una para leerla.','One tag for each one who did not come back. Tap one to read it.')}</p><div class="cHom" style="--pl:url(${plArch('placa-v')});background-image:linear-gradient(rgba(12,10,7,.3),rgba(12,10,7,.5)),url(${artArch('fondo-homenaje')})">${L.map((s,i)=>`<button class="cPl" data-a="homVer" data-i="${s.id}" style="animation-delay:${-((s.id*37)%40)/10}s;animation-duration:${3.6+(s.id%5)*.35}s"><i class="clv"></i><b>${esc(corto(s.nom))}</b></button>`).join('')}</div>`}
function pHomPlaca(){const s=CU&&CU.hom!=null&&P.plantel.find(x=>x.id===CU.hom);if(!s)return '';const o=CU.homO||[0,0],L=[];
 L.push([D('RANGO','RANK'),s.rg]);L.push([D('EDAD','AGE'),edadDe(s)]);if(FAM[s.cl]){const f=D(...FAM_N[FAM[s.cl]]),t=D(...CL[s.cl].n);L.push([D('FAMILIA','FAMILY'),FAM[s.cl]===s.cl?f:f+' · '+t])}else L.push([D('PUESTO','POST'),D(...((CL[s.cl]||{}).n||['','']))]);L.push([D('PELEAS','FIGHTS'),s.pel||0]);
 if(s.cayoDia)L.push([D('CAYÓ','FELL'),D(`día ${s.cayoDia}`,`day ${s.cayoDia}`)+(s.cayoPor?D(' · ante ',' · to ')+nomZn(s.cayoPor):'')]);const tam=(v,b)=>{const n=String(v).length;return n>11?`style="font-size:${((b||1)*Math.max(.5,11/n)).toFixed(2)}em"`:''};
 return `<div class="cHomV" data-a="homX"><div class="cPlW" style="--dx:${o[0]}px;--dy:${o[1]}px;--pf:url(${plArch('placa-v')});--pb:url(${plArch('placa-dorso-v')})"><div class="cPlG ${CU.homV?'vta':''}" data-a="homGira"><div class="cPlF"><b>${esc(s.nom).toUpperCase().split(' ').map(w=>`<i ${tam(w+'xxxx')}>${w}</i>`).join('')}</b><small>${D(...((CL[s.cl]||{}).n||['',''])).toUpperCase()}</small><em>${D('toca para voltear','tap to turn over')}</em></div><div class="cPlB">${L.map(x=>`<p><span>${x[0]}</span><b ${tam(x[1],.8)}>${esc(String(x[1]))}</b></p>`).join('')}</div></div></div></div>`}
const nomZn=n=>TR(n);
let CU_MUS='';function cuMus(){if(turbo||!T.cuMus)return;const n=CU?(CU.tab==='hom'?'homenaje':CU.tab==='enf'?'enfermeria':'sala-radio'):'menu';if(CU_MUS===n)return;CU_MUS=n;son(()=>sonarMus(n))}
// al entrar al cuartel o cambiar de pestaña te recibe alguno de los que están ahí
function cuHabla(){if(!CU)return;if(CU.tab==='hom'){CU.dice=null;return}const rd=staffDe('radioperador'),ms=staffDe('mensajero'),ci=staffDe('cirujano'),cam=T.camBunker?camStaff():vivosP().find(s=>s.cl==='camillero'&&libreS(s)),ops=[];
 if(CU.tab==='radio'){if(rd)ops.push([rd,'saluda']);if(ms&&!P.msj)ops.push([ms,'saluda'])}
 else if(CU.tab==='mis'){if(rd)ops.push([rd,'mision'])}
 else{if(ci)ops.push([ci,P.cir?'ocupado':'saluda']);if(cam)ops.push([cam,'saluda'])}
 const q=ops.length?elige(ops):null;CU.dice=q?ofHabla(q[0],q[1]):null}
// obstáculos: el que lo va a abrir lo dice al llegar (rótulo del mapa, con su nombre) y otra vez al abrirlo (en la ventana)
// jefes derrotados (Raúl, 16-dic): el demonio del mapa y los jefes ocultos quedan dibujados en el mapa como apunte de libreta, igual que los obstáculos.
// Apunte = <imagen>-dib.png, sacado por código de su pintura (parches/etapa8/dibuja.py). Perilla T.jefeDib (0 con ?prueba).
Object.assign(T,{jefeDib:location.search.includes('prueba')?0:1});
const JEFE_DIB={'z-hurtador.jpg':1,'z-anomalia.jpg':1,'j-sacristan.jpg':1,'j-trapero.jpg':1,'j-gemelos.jpg':1,'j-zancudo.jpg':1,'z-payaso.jpg':1};
const jefeDib=nd=>{if(!T.jefeDib||!P.limpios.includes(nd.id))return '';const im=nd.t==='jefe'?demDef().img:nd.t==='guarida'?(Z_EXTRA[(JO[nd.jo]||{}).z]||{}).img:'';return JEFE_DIB[im]?im.replace('.jpg','-dib.png'):''};
const obstQuien=o=>P.van.map(id=>P.plantel.find(s=>s.id===id)).find(s=>s&&!s.caido&&s.hp>0&&famDe(s.cl)===OBST[o.t].cl)||null;
function ofAlLlegar(n){if(turbo||!T.ofHabla||!T.obst||!P.fuera)return;const o=obstEn(n.id);if(!o||o.ok)return;const s=obstQuien(o),l=s&&ofLinea(s,'ob_ve');if(!l)return;ofPre([s]);const tm=ofTramo(l);
 MAPA.dice={es:l.es,en:l.en,k:'ob_ve',i:l.i,q:corto(s.nom),t0:0,voz:tm?[ofArch(l),tm[0],tm[1]]:null}}
function ofAbre(o){if(turbo||!T.ofHabla)return '';const s=obstQuien(o),l=s&&ofLinea(s,'ob_abre');if(!l)return '';ofSuena(l);return `<span class="cOfM"><b>${esc(corto(s.nom))}:</b> <i class="cDijo">${ofTxt(l)}</i></span>`}
const AYUDA_AB=()=>!T.abanico?'':D(`<p><b>El mapa:</b> de la puerta salen <b>4 caminos</b> que se abren en abanico. Cada uno termina en un <b>remate</b> (marcado con un rombo dorado): una guarida, un rescate o un élite. El demonio espera arriba, al fondo, y su camino <b>solo se abre cuando limpias ${T.sellos} remates</b>; los otros son opcionales: más botín, más días gastados. Hay desvíos que rodean una casilla, callejones con premio, cruces al camino de junto y un atajo peligroso (en rojo). Cada mañana sigues donde te quedaste o, sin gastar parada, <b>sales otra vez desde la puerta</b> para tomar otro camino. Arrastra el mapa para recorrerlo; <b>VER TODO</b> lo enseña entero.</p>${T.rarExp?'<p><b>Rarezas:</b> las armas y las trampas <b>poco comunes, raras y épicas solo se encuentran explorando</b>: en los alijos (al fondo de un callejón o en un camino oculto), al limpiar un remate y al vencer a un jefe oculto. En las peleas normales y con el Intendente todo sale común. El arma mejor pega más y gasta menos munición; la trampa mejor se dispara 2, 3 o 4 veces antes de gastarse. Las legendarias solo están en los alijos ocultos y con los jefes ocultos.</p>':''}`,`<p><b>The map:</b> <b>4 paths</b> fan out from the door. Each ends in a <b>capstone</b> (marked with a gold diamond): a lair, a rescue or an elite. The demon waits at the far top, and its path <b>only opens once you clear ${T.sellos} capstones</b>; the others are optional: more loot, more days spent. There are detours around a node, dead ends with a prize, crossings to the next path and one dangerous shortcut (in red). Each morning you carry on where you stopped or, at no cost, <b>start again from the door</b> to take another path. Drag the map to move around; <b>SEE ALL</b> shows the whole of it.</p>${T.rarExp?'<p><b>Rarities:</b> <b>uncommon, rare and epic weapons and traps are only found by exploring</b>: in caches (at the end of a dead end or on a hidden path), by clearing a capstone and by beating a hidden boss. In normal fights and at the Quartermaster everything is common. A better weapon hits harder and uses less ammo; a better trap fires 2, 3 or 4 times before it is used up. Legendaries are only in hidden caches and with hidden bosses.</p>':''}`);
const AYUDA3=()=>!T.cuartel?'':D(`<p><b>El cuartel:</b> tres tipos no pelean y viven en el búnker. El <b>Radioperador</b> capta señales cada mañana; las casillas con señal brillan en amarillo y las cobras al pasar. El <b>Mensajero</b> va por ellas sin gastar tu salida, con días y riesgo según su rango; a una señal falsa no vuelve. El <b>Cirujano</b> quita males, cierra cruces y cambia pasivas, a uno por vez.${T.camBunker?' El <b>Camillero</b> atiende la enfermería: acorta las heridas y, con mejor rango, cura más a los que se quedan. Los cuatro <b>suben de rango con su trabajo</b>: señales captadas, viajes, operaciones y heridos atendidos.':''} Por el radio llegan también <b>misiones</b> para los que no salen contigo: piden tipos concretos, tardan días, y los que vuelven suben de nivel y traen botín.</p>`,
 `<p><b>The quarters:</b> three types do not fight and live in the bunker. The <b>Radio operator</b> picks up signals every morning; nodes with a signal glow yellow and you collect them by walking through. The <b>Runner</b> fetches them without spending your outing, with days and risk set by his rank; from a false signal he does not return. The <b>Surgeon</b> removes bad traits, closes crosses and swaps passives, one at a time.${T.camBunker?' The <b>Stretcher bearer</b> runs the infirmary: he shortens wounds and, at a higher rank, heals those who stay behind. All four <b>rise in rank through their work</b>: signals caught, trips, operations and wounded tended.':''} The radio also brings <b>missions</b> for those who stay behind: they ask for specific types, take days, and whoever returns levels up and brings loot.</p>`);
const ZMOD={'Paracaidista infectado':{vida:9,atq:3},'Gaseado':{vida:7,atq:2}};   // números de la beta, no los del juego base

// ---------- zombis de la campaña: usan los del juego base, con la reacción del combate nuevo ----------
const ZC={
 'Caminante':{x:['Sin reacción.','No reaction.']},
 'Rezagado':{err:1,x:['<b>Errante:</b> la bengala no lo atrae.','<b>Straggler:</b> the flare does not lure it.']},
 'Perro infectado':{olf:1,sangra:1,x:['<b>Olfatea:</b> antes de atacar busca a un soldado oculto y puede descubrirlo. <b>Muerde:</b> si le hace daño a un soldado, lo deja sangrando.','<b>Sniffs:</b> before attacking it looks for a hidden soldier and may reveal him. <b>Bites:</b> if it wounds a soldier, he is left bleeding.']},
 'Enfermera infectada':{suero:.35,x:['Puede soltar <b>suero</b> al morir.','May drop <b>serum</b> when killed.']},
 'Portador':{vol:1,x:['<b>Volátil:</b> si muere por explosión, salen 2 Caminantes en su agrupación.','<b>Volatile:</b> if killed by a blast, 2 Walkers spawn in its cluster.']},
 'Tanquista infectado':{fenix:1,x:['<b>Fénix:</b> si muere por fuego, se levanta una vez, más fuerte.','<b>Phoenix:</b> if killed by fire, it rises once, stronger.']},
 'Comando infectado':{perf:1,x:['<b>Perforador:</b> ignora el blindaje.','<b>Piercer:</b> ignores armor.']},
 'Corneta':{chill:1,x:['<b>Chillón:</b> si la bengala lo atrae, llama a un refuerzo.','<b>Screamer:</b> if lured by the flare, it calls a reinforcement.']},
 'Artillero blindado':{acor:2,x:['<b>Acorazado:</b> las balas le hacen 2 menos.','<b>Armored:</b> bullets deal 2 less.']},
 'Soldado infectado':{x:['Sin reacción.','No reaction.']},
 'Corredor':{brecha:1,sangra:1,x:['<b>Brecha:</b> si el puesto del frente de su sector está vacío, se cuela y le pega a la retaguardia. Tapa el hueco y pierde el paso. <b>Desgarra:</b> si le hace daño a un soldado, lo deja sangrando.','<b>Breach:</b> if the front post of its sector is empty, it slips through and hits the rear. Fill the gap and it loses the way in. <b>Tears:</b> if it wounds a soldier, he is left bleeding.']},
 'Paracaidista infectado':{infil:1,x:['<b>Infiltración:</b> cae en tu retaguardia y le pega a un soldado de atrás. No ve a los ocultos.','<b>Infiltration:</b> drops behind your line and hits a soldier in the rear. It cannot see hidden ones.']},
 'Gaseado':{dist:1,acido:1,x:['<b>A distancia:</b> le pega a cualquiera de las dos filas y no ve a los ocultos. <b>Ácido:</b> al soldado que toca le deshace el blindaje y lo que le pusiste (sacos, trazadoras, bayoneta, mina, alambre), y 2 rondas no se le puede poner nada. Curarlo lo limpia.','<b>Ranged:</b> hits either row and cannot see hidden soldiers. <b>Acid:</b> the soldier it touches loses his armor and whatever you put on him (sandbags, tracers, bayonet, mine, wire), and for 2 rounds nothing can be put on him. Healing washes it off.']}};
const POZO=[['Caminante','Rezagado','Rezagado','Perro infectado','Enfermera infectada','Portador'],
 ['Caminante','Portador','Perro infectado','Artillero blindado','Corneta','Tanquista infectado','Rezagado','Enfermera infectada','Gaseado'],
 ['Soldado infectado','Comando infectado','Tanquista infectado','Artillero blindado','Portador','Corredor','Perro infectado','Corneta','Paracaidista infectado','Gaseado']];
const REMENDADO={n:'El Remendado',img:'z-remendado.jpg',vida:24,atq:4,elite:1,x:['<b>Élite.</b> Cada vez que muere otro zombi, se <b>remienda 3</b>. La bengala no lo atrae.','<b>Elite.</b> Whenever another zombie dies, it <b>mends 3</b>. The flare does not lure it.']};
const BELIAL={n:'Mammon, el Hurtador',en:'Mammon, the Thief',img:'z-hurtador.jpg',anom:'hurtador',vida:48,atq:3,jefe:1,x:['<b>Demonio del mapa 1.</b> Pega <b>dos veces</b> por ronda, a dos soldados distintos. Cada ronda te roba el nombre de un soldado: se vuelve «Pancho», sin clase ni habilidad. <b>Por cada nombre que guarda, pega 1 más y cada golpe le hace 1 menos.</b> Gasta 1 de Mando en <b>decir su nombre</b> y se lo quitas. Ningún golpe le quita más de un tercio de su vida. Si Mammon cae, los demás huyen.','<b>Demon of map 1.</b> He strikes <b>twice</b> a round, at two different soldiers. Each round he steals a soldier\'s name: he becomes “Pancho”, with no class or ability. <b>For every name he holds he hits 1 harder and every hit on him deals 1 less.</b> Spend 1 Command to <b>say his name</b> and take it back. No single hit takes more than a third of his health. If Mammon falls, the rest flee.']};
// lo que dice Mammon al robar un nombre: sus líneas del juego base (con su voz grabada), [tipo, número]
const BELIAL_DICE=[['ataca',0],['ataca',1],['ataca',2],['golpe',0]];
const demLinea=(k,i,a)=>{const d=(H.DEMONIOS||{})[a||'hurtador'];return d?D(...d[k][i]):''},demVoz=(z,k,i)=>{if(turbo||!H.lineaDem)return;try{H.lineaDem(z,k,i)}catch(e){}};

// ---------- la baraja del líder ----------
const CARTAS={
 mun10:{n:['Munición x10','Ammo x10'],t:'mun',v:10,img:'c-mun10.jpg',x:['+10 de munición.','+10 ammo.']},
 mun20:{n:['Munición x20','Ammo x20'],t:'mun',v:20,img:'c-mun20.jpg',x:['+20 de munición.','+20 ammo.']},
 garand:{n:['M1 Garand','M1 Garand'],t:'arma',d:4,mun:10,obj:'z',img:'c-garand.jpg',x:['Disparas tú: 4 de bala a un zombi. No gasta Mando.','You fire: 4 bullet to one zombie. No Command needed.']},
 todos:{n:['¡Todos a una!','All together!'],t:'orden',m:2,obj:'z',area:1,img:'c-avanzar.jpg',x:['Tus soldados que no han actuado atacan todos a una agrupación.','Every soldier who has not acted attacks one cluster.']},
 cubierto:{n:['¡A cubierto!','Take cover!'],t:'orden',m:1,img:'c-granada-humo.jpg',x:['Todos tus soldados: Blindaje 2 este turno.','All your soldiers: Armor 2 this turn.']},
 aliento:{n:['Segundo aliento','Second wind'],t:'orden',m:1,obj:'u',img:'c-bencedrina.jpg',x:['Un soldado que ya actuó puede actuar otra vez.','A soldier who already acted may act again.']},
 sacos:{n:['Sacos de arena','Sandbags'],t:'escudo',img:'c-sacos.jpg',x:['Tú: Cobertura 3 este turno.','You: Cover 3 this turn.']},
 botiquin:{n:['Botiquín','Medkit'],t:'cura',obj:'a',gasta:1,img:'c-botiquin.jpg',x:['Cura 5 a un soldado o a ti. Se gasta para siempre.','Heal 5 on a soldier or yourself. Used up for good.']},
 trazadora:{n:['Munición trazadora','Tracer rounds'],t:'mejora',obj:'u',img:'c-caja-municion.jpg',x:['Tirador, Escopetero o Señalero: +2 de daño toda la pelea. Una por soldado.','Marksman, Shotgunner or Signalman: +2 damage all fight. One per soldier.']},
 bengala:{n:['Bengala de señales','Signal flare'],t:'orden',m:0,img:'c-bengala.jpg',x:['Tu señalero vuelve a prender la bengala roja, sin gastar su orden.','Your signalman relights the red flare without using his order.']}};
Object.assign(CARTAS,{
 molotov:{n:['Bomba molotov','Molotov cocktail'],t:'orden',m:1,obj:'z',img:'c-molotov.jpg',x:['La lanzas tú: 2 de fuego a toda una agrupación y la deja ardiendo.','You throw it: 2 fire damage to a whole cluster and sets it burning.']},
 granada:{n:['Granada Mk 2','Mk 2 grenade'],t:'orden',m:1,obj:'z',img:'c-granada.jpg',x:['La lanzas tú: 4 de explosión a toda una agrupación.','You throw it: 4 explosion damage to a whole cluster.']},
 humo:{n:['Granada de humo','Smoke grenade'],t:'orden',m:0,img:'c-granada-humo.jpg',x:['Esta ronda nadie se cuela a pegarte.','This round nobody slips through to you.']},
 alambre:{n:['Alambre de púas','Barbed wire'],t:'orden',m:1,obj:'u',img:'e-trampa.jpg',x:['Elige a un soldado: toda la pelea, el primer zombi que le pegue a su puesto cada ronda recibe 3.','Pick a soldier: all fight long, the first zombie to hit his post each round takes 3.']},
 relevo:{n:['Relevo','Relief'],t:'orden',m:0,img:'c-reabastecimiento.jpg',x:['Esta ronda puedes mover a dos soldados, gratis.','This round you may move two soldiers, for free.']},
 bayoneta:{n:['Bayoneta','Bayonet'],t:'orden',m:1,obj:'u',img:'c-bayoneta.jpg',x:['Un soldado del frente: toda la pelea devuelve 1 de daño a quien le pegue.','A front soldier: all fight long he deals 1 damage back to whoever hits him.']}});
// ---------- CARTAS NUEVAS, TANDA 1 (0.20, 15-dic): 5 órdenes y 4 armas, pensadas como respuesta a lo que viene (doc aprobado) ----------
// Van ANTES de las mejoras para que cada una tenga también sus variantes «+». Arte: las 4 armas usan el del juego base; las órdenes, prestado.
Object.assign(CARTAS,{
 silencio:{n:['Silencio','Silence'],t:'orden',m:1,img:'c-recuperar.jpg',x:['Hasta tu próximo turno nadie llama a nadie: ni la campana, ni la Corneta, ni el Aullador.','Until your next turn nobody calls anybody: no bell, no Bugler, no Howler.']},
 cobertura:{n:['Fuego de cobertura','Covering fire'],t:'orden',m:1,obj:'z',area:1,img:'c-browning.jpg',x:['Suprime a toda una agrupación: pegan 1 menos esta ronda.','Suppresses a whole cluster: they hit 1 less this round.']},
 firmes:{n:['¡Firmes!','Stand fast!'],t:'orden',m:1,img:'c-carga-muro.jpg',x:['Tus soldados del frente: Blindaje 2 este turno.','Your front soldiers: Armor 2 this turn.']},
 marcado:{n:['Blanco marcado','Marked target'],t:'orden',m:1,obj:'z',img:'c-kar98k.jpg',x:['El siguiente ataque contra ese zombi hace 3 más.','The next attack on that zombie deals 3 more.']},
 cafe:{n:['Café','Coffee'],t:'orden',m:0,rob:2,img:'c-reabastecimiento.jpg',x:['Robas 2 cartas.','Draw 2 cards.']},
 thompson:{n:['Thompson','Thompson'],t:'arma',d:2,mun:15,obj:'z',area:1,img:'c-thompson.jpg',x:['Disparas tú: 2 de bala a tres zombis de una agrupación. No gasta Mando.','You fire: 2 bullet to three zombies of a cluster. No Command needed.']},
 bazuca:{n:['Bazuca','Bazooka'],t:'arma',d:8,mun:20,obj:'z',area:1,gasta:1,img:'c-antitanque.jpg',x:['Disparas tú: 8 de explosión a un zombi y 3 a los demás de su agrupación. Se gasta para siempre.','You fire: 8 explosion to one zombie and 3 to the rest of its cluster. Used up for good.']},
 cuchillo:{n:['Cuchillo de trinchera','Trench knife'],t:'arma',d:3,mun:0,obj:'z',img:'c-cuchillo.jpg',x:['Golpeas tú: 3 de filo a un zombi. No gasta munición ni Mando.','You strike: 3 blade to one zombie. No ammo or Command needed.']},
 petardos:{n:['Ristra de petardos','String of firecrackers'],t:'arma',d:2,mun:10,img:'c-gasolina.jpg',x:['La avientas tú: 2 de explosión a todos los enemigos de la mesa.','You throw it: 2 explosion to every enemy on the table.']}});
// ---------- CARTAS NUEVAS, TANDA 2 (0.21): 2 órdenes, 1 arma, 3 de equipo para un soldado y 2 de curación ----------
Object.assign(CARTAS,{
 discrecion:{n:['Fuego a discreción','Fire at will'],t:'orden',m:2,obj:'z',img:'c-mg42.jpg',x:['Todos los que no han actuado le tiran al mismo zombi, con 1 menos cada uno.','Everyone who has not acted fires at the same zombie, each with 1 less.']},
 repliegue:{n:['Repliegue','Fall back'],t:'orden',m:1,obj:'u',img:'c-carabina.jpg',x:['Un soldado de un costado cambia de fila con el de atrás (o adelante), sin gastar su acción ni tu movimiento de la ronda.','A soldier on a flank swaps rows with the man behind (or in front), without using his action or your move for the round.']},
 springfield:{n:['Springfield con mira','Scoped Springfield'],t:'arma',d:6,mun:15,obj:'z',perf:1,img:'c-springfield.jpg',x:['Disparas tú: 6 de bala a un zombi, ignora el blindaje. No gasta Mando.','You fire: 6 bullet to one zombie, ignores armor. No Command needed.']},
 mira:{n:['Mira telescópica','Telescopic sight'],t:'mejora',obj:'u',img:'c-kar98k.jpg',x:['Un soldado: desde atrás hace 2 más toda la pelea. Una por soldado.','A soldier: from the rear he deals 2 more all fight. One per soldier.']},
 casco:{n:['Casco de acero','Steel helmet'],t:'mejora',obj:'u',img:'c-lastre.jpg',x:['Un soldado: el primer golpe de 4 o más que reciba se queda en 2. Uno por soldado.','A soldier: the first hit of 4 or more he takes is cut to 2. One per soldier.']},
 placas:{n:['Placas','Plates'],t:'mejora',obj:'u',img:'c-sacos.jpg',x:['Un soldado: 1 de blindaje toda la pelea. Unas por soldado.','A soldier: 1 armor all fight. One set per soldier.']},
 sulfamida:{n:['Sulfamida','Sulfa powder'],t:'cura',v:1,img:'c-suero-lazaro.jpg',x:['Quita el sangrado y el ácido a todo el pelotón y cura 1 a cada soldado.','Clears bleeding and acid from the whole platoon and heals 1 on each soldier.']},
 torniquete:{n:['Torniquete','Tourniquet'],t:'cura',v:2,obj:'u',img:'c-suero-furia.jpg',x:['Un soldado: corta el sangrado, cura 2 y ya no vuelve a sangrar en esta pelea.','A soldier: stops the bleeding, heals 2 and he cannot bleed again this fight.']}});
const CARTAS_T2=['discrecion','repliegue','springfield','mira','casco','placas','sulfamida','torniquete'];
['discrecion','repliegue','mira','casco','placas','sulfamida','torniquete'].forEach(k=>{try{const im=new Image();im.onload=()=>{Object.keys(CARTAS).forEach(q=>{if(q===k||CARTAS[q].base===k||q.indexOf(k+'+')===0)CARTAS[q].img='c-'+k+'.jpg'})};im.src='c-'+k+'.jpg'}catch(e){}});
const CARTAS_T1=['silencio','cobertura','firmes','marcado','cafe','thompson','bazuca','cuchillo','petardos'];
// arte propio de las órdenes nuevas: si el archivo c-<carta>.jpg existe en la carpeta, sustituye al prestado (también en sus variantes «+») sin tocar código
['silencio','cobertura','firmes','marcado','cafe','petardos'].forEach(k=>{try{const im=new Image();im.onload=()=>{Object.keys(CARTAS).forEach(q=>{if(q===k||CARTAS[q].base===k||q.indexOf(k+'+')===0)CARTAS[q].img='c-'+k+'.jpg'})};im.src='c-'+k+'.jpg'}catch(e){}});
// ---------- mejoras de carta (los holos del juego principal, adaptados): cada carta admite UNA; la variante vive en CARTAS como 'base+mejora' ----------
const CAT=c=>c.t==='acc'?'acc':c.t==='mun'?'mun':c.t==='arma'?'arma':c.t==='cura'?'cura':'orden';
// ---------- ARMAS DEL JUEGO BASE QUE FALTABAN Y LEGENDARIAS (0.55, 17-dic). Perilla T.legend ----------
// normales: tienda, botín y alijos · legendarias: solo en los alijos de los caminos ocultos y de los jefes ocultos
Object.assign(CARTAS,{"colt": {"n": ["Colt M1911", "Colt M1911"], "t": "arma", "d": 3, "mun": 10, "img": "c-colt.jpg", "nv": "colt", "x": ["Disparas tú: 3 de bala a un zombi y robas 1 carta.", "You fire: 3 bullet to one zombie and draw 1 card."], "obj": "z", "son": "arma-colt"}, "coltm": {"n": ["Colt de mando", "Command Colt"], "t": "arma", "d": 4, "mun": 10, "img": "c-colt.jpg", "nv": "coltm", "x": ["Disparas tú: 4 de bala. Tu soldado más fuerte que ya actuó vuelve a estar listo.", "You fire: 4 bullet. Your strongest soldier who already acted is ready again."], "obj": "z", "son": "arma-colt"}, "revolver": {"n": ["Revólver M1917", "M1917 Revolver"], "t": "arma", "d": 3, "mun": 10, "img": "c-revolver.jpg", "nv": "revolver", "x": ["<b>Bala saltarina:</b> 3 de bala a un zombi y rebota 2 a otro de la mesa. Si el primero muere, el rebote hace 3.", "<b>Ricochet:</b> 3 bullet to one zombie and it bounces 2 to another on the table. If the first dies, the bounce deals 3."], "obj": "z", "son": "arma-revolver"}, "kar98k": {"n": ["Kar 98k con mira", "Scoped Kar 98k"], "t": "arma", "d": 7, "mun": 15, "img": "c-kar98k.jpg", "nv": "kar98k", "x": ["Disparas tú: 7 de bala. Si mata, tu Tirador descubierto se vuelve a ocultar.", "You fire: 7 bullet. If it kills, your exposed Marksman hides again."], "obj": "z", "son": "arma-kar98k"}, "carabina": {"n": ["Carabina M1", "M1 Carbine"], "t": "arma", "d": 4, "mun": 5, "img": "c-carabina.jpg", "nv": "carabina", "x": ["Disparas tú: 4 de bala. Solo gasta 5 de munición.", "You fire: 4 bullet. Only uses 5 ammo."], "obj": "z", "son": "arma-carabina"}, "bar18": {"n": ["BAR M1918", "BAR M1918"], "t": "arma", "d": 3, "mun": 15, "img": "c-bar.jpg", "nv": "bar18", "x": ["Disparas tú: 3 de bala y lo deja <b>suprimido</b>: pega 1 menos esta ronda.", "You fire: 3 bullet and leaves it <b>suppressed</b>: it hits 1 less this round."], "obj": "z", "son": "arma-bar"}, "browning": {"n": ["Browning M1919", "Browning M1919"], "t": "arma", "d": 2, "mun": 30, "img": "c-browning.jpg", "nv": "browning", "x": ["Disparas tú: 2 de bala a toda una agrupación y la deja <b>suprimida</b>. Pide 30 de munición.", "You fire: 2 bullet to a whole cluster and leaves it <b>suppressed</b>. Needs 30 ammo."], "obj": "z", "area": 1, "son": "arma-browning"}, "escopeta": {"n": ["Escopeta M1897", "M1897 Shotgun"], "t": "arma", "d": 5, "mun": 10, "img": "c-escopeta.jpg", "nv": "escopeta", "x": ["Disparas tú: 3 al que apuntas y 3 al más débil de su agrupación. Si está solo, 5.", "You fire: 3 to your target and 3 to the weakest of its cluster. If it is alone, 5."], "obj": "z", "son": "arma-escopeta"}, "ithaca": {"n": ["Escopeta Ithaca 37", "Ithaca 37 Shotgun"], "t": "arma", "d": 4, "mun": 10, "img": "c-ithaca.jpg", "nv": "ithaca", "x": ["Disparas tú: 4 de bala. La primera vez en cada ronda <b>vuelve a tu mano</b>.", "You fire: 4 bullet. The first time each round it <b>returns to your hand</b>."], "obj": "z", "son": "arma-ithaca"}, "m2": {"n": ["Lanzallamas M2", "M2 Flamethrower"], "t": "arma", "d": 2, "mun": 20, "img": "c-lanzallamas.jpg", "nv": "m2", "x": ["Lo usas tú: 2 de fuego a toda una agrupación y la deja <b>ardiendo 2 rondas</b>.", "You use it: 2 fire to a whole cluster and sets it <b>burning for 2 rounds</b>."], "obj": "z", "area": 1, "son": "arma-lanzallamas"}, "hacha": {"n": ["Hacha de trinchera", "Trench axe"], "t": "arma", "d": 3, "mun": 0, "img": "c-hacha.jpg", "nv": "hacha", "x": ["Golpeas tú: 3 de filo, <b>+3</b> si el zombi ya está herido. Si mata, <b>vuelve a tu mano</b>.", "You strike: 3 blade, <b>+3</b> if the zombie is already wounded. If it kills, it <b>returns to your hand</b>."], "obj": "z", "son": "arma-hacha"}, "m3": {"n": ["Subfusil M3", "M3 Grease gun"], "t": "arma", "d": 2, "mun": 15, "img": "c-m3.jpg", "nv": "m3", "x": ["Disparas tú: 2 de bala, <b>+1</b> por cada zombi en su agrupación.", "You fire: 2 bullet, <b>+1</b> for each zombie in its cluster."], "obj": "z", "son": "arma-m3"}, "luger": {"n": ["Luger capturada", "Captured Luger"], "t": "arma", "d": 3, "mun": 10, "img": "c-luger.jpg", "nv": "luger", "x": ["Disparas tú: 3 de bala y robas 1. Si ya gastaste Mando esta ronda, hace <b>el doble</b>.", "You fire: 3 bullet and draw 1. If you already spent Command this round, it deals <b>double</b>."], "obj": "z", "son": "arma-luger"}, "motosierra": {"n": ["Motosierra", "Chainsaw"], "t": "arma", "d": 6, "mun": 10, "img": "c-motosierra.jpg", "nv": "motosierra", "x": ["<b>Legendaria.</b> 6 de filo. Si mata, <b>sigue con el siguiente</b> de la agrupación, y así mientras siga matando.", "<b>Legendary.</b> 6 blade. If it kills, it <b>moves on to the next</b> in the cluster, and keeps going while it keeps killing."], "obj": "z", "leg": 1, "son": "arma-motosierra"}, "katana": {"n": ["Katana", "Katana"], "t": "arma", "d": 4, "mun": 0, "img": "c-katana.jpg", "nv": "katana", "x": ["<b>Legendaria. Corte limpio:</b> 4 de filo a toda una agrupación. Los que mata <b>no hacen nada al morir</b>: ni explotan, ni se levantan, ni revientan.", "<b>Legendary. Clean cut:</b> 4 blade to a whole cluster. Those it kills <b>do nothing when they die</b>: no blasts, no rising, no bursting."], "obj": "z", "area": 1, "leg": 1, "son": "arma-katana"}, "mg42": {"n": ["MG 42 capturada", "Captured MG 42"], "t": "arma", "d": 3, "mun": 40, "img": "c-mg42.jpg", "nv": "mg42", "x": ["<b>Legendaria.</b> 3 de bala <b>5 veces</b> a zombis al azar; todos los que toca quedan <b>suprimidos</b>. Pide 40 de munición.", "<b>Legendary.</b> 3 bullet <b>5 times</b> to random zombies; every one it touches is <b>suppressed</b>. Needs 40 ammo."], "leg": 1, "son": "arma-mg42"}, "boys": {"n": ["Rifle antitanque", "Anti-tank rifle"], "t": "arma", "d": 20, "mun": 30, "img": "c-antitanque.jpg", "nv": "boys", "x": ["<b>Legendaria.</b> 20 de bala que <b>ignora el blindaje</b>. Lo que sobra pasa al siguiente de la agrupación.", "<b>Legendary.</b> 20 bullet that <b>ignores armor</b>. Whatever is left over passes to the next in the cluster."], "obj": "z", "perf": 1, "leg": 1, "son": "arma-antitanque"}, "mosin": {"n": ["Mosin del Fantasma", "The Ghost's Mosin"], "t": "arma", "d": 10, "mun": 20, "img": "c-kar98k.jpg", "nv": "mosin", "x": ["<b>Legendaria.</b> 10 de bala. Tus Tiradores <b>se ocultan</b> y esta ronda nadie se te cuela a ti.", "<b>Legendary.</b> 10 bullet. Your Marksmen <b>go hidden</b> and this round nobody slips through to you."], "obj": "z", "leg": 1, "son": "arma-mosin"}, "viuda": {"n": ["«La Viuda», doble cañón", "«The Widow», double barrel"], "t": "arma", "d": 6, "mun": 20, "img": "c-ithaca.jpg", "nv": "viuda", "x": ["<b>Legendaria.</b> 6 y 6 a dos zombis. Si matas a los dos, <b>robas 2</b>.", "<b>Legendary.</b> 6 and 6 to two zombies. If you kill both, <b>draw 2</b>."], "obj": "z", "leg": 1, "son": "arma-viuda"}});
const CARTAS_T3=["colt", "coltm", "revolver", "kar98k", "carabina", "bar18", "browning", "escopeta", "ithaca", "m2", "hacha", "m3", "luger"],ARMA_LEG=["motosierra", "katana", "mg42", "boys", "mosin", "viuda"];
const legLibre=()=>{if(!P)return null;const ya=new Set((P.mazo||[]).map(k=>(CARTAS[k]&&CARTAS[k].base)||k)),l=ARMA_LEG.filter(k=>!ya.has(k));return l.length?elige(l):null};
async function armaNv(c,k0,z,gasta){const nv=c.nv;if(nv!=='mg42'&&!z)return;if(C.muni<c.mun)return faltaMun(c.mun,'heroe');
 const g=z?(grupoDe(z)||[z]).filter(x=>x.hp>0):[],vis=()=>vivos().filter(x=>!x.ocu&&!x.tierra&&!trasBarr(x)),pf=c.perf,G=async(x,d,tp)=>{if(x&&x.hp>0){await golpe(x,d,tp||'bala',pf);if(c.quema&&x.hp>0)x.quema=T.quemaR}},
  vuelve=()=>{const j=C.desc.lastIndexOf(k0);if(j>=0){C.desc.splice(j,1);C.mano.push(k0);pintar()}},sup=x=>{if(x&&x.hp>0)x.supr=Math.max(x.supr||0,1)};
 C.muni-=c.mun;gasta('heroe');C.quien='heroe';
 try{
 if(nv==='colt'||nv==='coltm'||nv==='carabina'||nv==='bar18'||nv==='kar98k'||nv==='luger'||nv==='m3'||nv==='mosin'){
  let d=c.d;if(nv==='luger'&&C.mando0!=null&&C.mando<C.mando0){d*=2;aviso(D('La Luger hace el doble: ya mandaste esta ronda.','The Luger deals double: you already gave orders this round.'))}if(nv==='m3')d+=g.length;
  await fxTiro('heroe',[z],nv==='kar98k'||nv==='mosin'?'franco':nv==='carabina'||nv==='bar18'||nv==='m3'?'fusil':'pistola',c.son);await G(z,d);
  if(nv==='colt'||nv==='luger')robar(1);
  if(nv==='bar18'&&z.hp>0){sup(z);aviso(D('El BAR lo deja suprimido.','The BAR pins it down.'))}
  if(nv==='coltm'){const u=enPie().filter(u=>u.usado&&!tendido(u)&&!u.pancho).sort((a,b)=>danoVer(b).d-danoVer(a).d)[0];if(u){u.usado=false;aviso(D(`¡${corto(u.s.nom)}, otra vez!`,`${corto(u.s.nom)}, again!`));if(!turbo)splat('u'+u.s.id,D('LISTO','READY'),'txt')}}
  if(nv==='kar98k'&&z.hp<=0&&!hayLuz()){const u=enPie().find(u=>famDe(u.cl)==='tirador'&&!u.oculto&&!u.pancho);if(u){u.oculto=true;aviso(D(`${corto(u.s.nom)} se vuelve a ocultar.`,`${corto(u.s.nom)} slips back into hiding.`))}}
  if(nv==='mosin'){C.humoR=1;if(!hayLuz())enPie().filter(u=>famDe(u.cl)==='tirador'&&!u.pancho).forEach(u=>{u.oculto=true});aviso(D('Un solo disparo y nadie sabe de dónde vino: tus Tiradores se ocultan y esta ronda nadie se te cuela.','One shot and nobody knows where it came from: your Marksmen hide and nobody slips through to you this round.'))}}
 else if(nv==='revolver'){await fxTiro('heroe',[z],'pistola',c.son);await G(z,c.d);const o=elige(vis().filter(x=>x!==z));if(o){await G(o,z.hp<=0?c.d:Math.max(1,c.d-1));aviso(D('¡La bala rebota!','The bullet ricochets!'))}}
 else if(nv==='escopeta'||nv==='viuda'){const o=g.filter(x=>x!==z).sort((a,b)=>a.hp-b.hp)[0]||(nv==='viuda'?vis().filter(x=>x!==z).sort((a,b)=>a.hp-b.hp)[0]:null);
  await fxTiro('heroe',o?[z,o]:[z],'escopeta',c.son);PAR=o?[z,o]:null;const d=nv==='escopeta'&&o?c.d-2:c.d;await G(z,d);if(o)await G(o,d);PAR=null;
  if(nv==='viuda'&&o&&z.hp<=0&&o.hp<=0){robar(2);aviso(D('«La Viuda» se lleva a los dos: robas 2.','«The Widow» takes them both: draw 2.'))}}
 else if(nv==='ithaca'){await fxTiro('heroe',[z],'escopeta',c.son);await G(z,c.d);if(C.ithR!==C.ronda){C.ithR=C.ronda;vuelve()}}
 else if(nv==='hacha'){await fxTiro('heroe',[z],'filo',c.son);const d=c.d+(z.hp<z.max?3:0);await G(z,d,'filo');if(z.hp<=0)vuelve()}
 else if(nv==='m2'||nv==='browning'){await fxArea('heroe',g,nv==='m2'?'lanzallamas':'ametrallador');C.area=1;for(const x of g){if(nv==='m2'&&x.hp>0)x.quema=Math.max(x.quema||0,2);await G(x,c.d,nv==='m2'?'fuego':'bala');if(nv==='browning')sup(x)}C.area=0}
 else if(nv==='motosierra'){await fxTiro('heroe',[z],'filo',c.son);let x=z,n=0;while(x&&x.hp>0&&n<8){n++;await G(x,c.d,'filo');if(x.hp>0)break;x=g.find(y=>y.hp>0)}if(n>1)aviso(D(`La motosierra no se detiene: ${n} de un jalón.`,`The chainsaw doesn't stop: ${n} in one pull.`))}
 else if(nv==='katana'){await fxTiro('heroe',g,'filo',c.son);C.limpio=1;C.area=1;for(const x of g)await G(x,c.d,'filo');C.limpio=0;C.area=0}
 else if(nv==='mg42'){const L=[];for(let j=0;j<5;j++){const t=elige(vis());if(t)L.push(t)}if(!L.length)return;await fxArea('heroe',[...new Set(L)],'ametrallador',c.son);for(const t of L){await G(t,c.d);sup(t)}}
 else if(nv==='boys'){await fxTiro('heroe',[z],'franco',c.son);let x=z,d=c.d,n=0;while(x&&d>0&&n<6){n++;const h=x.hp;await golpe(x,d,'bala',1);if(x.hp>0)break;d-=h;x=g.find(y=>y.hp>0)}if(n>1)aviso(D('La bala del antitanque sigue de largo.','The anti-tank round keeps going.'))}
 }finally{if(C){C.quien=null;C.area=0;C.limpio=0}}
 pintar();if(z&&z.hp<=0&&!z.jefe)heDice('mata',.3);await reviso()}
// ---------- RAREZAS DE LAS ARMAS (0.57, 17-dic). Raúl: «si la encuentras mejor ya tendrá más daño o habilidades
// dependiendo de la rareza; las legendarias no, esas son únicas y doradas». Común (gris) · Poco común (verde) · Rara (azul) · Épica (morada) · Legendaria (dorada)
const RAR_OK=['thompson','bazuca','cuchillo','petardos','springfield'].concat(CARTAS_T3),
 RAR_W={poc:{n:['Poco común','Uncommon'],d:1,mun:0},rar:{n:['Rara','Rare'],d:2,mun:5},epi:{n:['Épica','Epic'],d:3,mun:5,extra:1}};
for(const k of RAR_OK){const b=CARTAS[k];if(!b)continue;for(const r in RAR_W){const R=RAR_W[r],ex=R.extra?(b.perf?{quema:1}:{perf:1}):{},
  exT=R.extra?(b.perf?[' Además <b>incendiaria</b>: deja ardiendo 2 rondas.',' Also <b>incendiary</b>: sets it burning for 2 rounds.']:[' Además <b>perforante</b>: ignora el blindaje.',' Also <b>piercing</b>: ignores armor.']):['',''],
  dT=b.d?[`+${R.d} de daño`,`+${R.d} damage`]:['',''],mT=R.mun&&b.mun?[`, gasta ${R.mun} menos de munición`,`, uses ${R.mun} less ammo`]:['',''];
 CARTAS[k+'@'+r]=Object.assign({},b,ex,{base:k,rar:r,d:(b.d||0)+(b.d?R.d:0),mun:Math.max(0,(b.mun||0)-R.mun),x:[`<b>${R.n[0]}:</b> ${dT[0]}${mT[0]}.${exT[0]} `+b.x[0],`<b>${R.n[1]}:</b> ${dT[1]}${mT[1]}.${exT[1]} `+b.x[1]]})}}
// qué rareza sale según de dónde venga el arma
const RAR_P={tienda:[.6,.3,.1,0],botin:[.5,.35,.15,0],elite:[0,.4,.45,.15],alijo:[0,0,.6,.4],callejon:[0,.5,.4,.1],remate:[0,.35,.45,.2]};
const rarVale=k=>RAR_OK.includes(k)||(!!T.rarExp&&typeof TRAMPAS!=='undefined'&&TRAMPAS.includes(k)&&!!CARTAS[k+'@poc']);
function conRar(k,de){if(!T.rareza||!k||!rarVale(k))return k;if(T.rarExp&&(de==='tienda'||de==='botin'||!de))return k;const p=RAR_P[de]||RAR_P.botin;let x=Math.random();for(let i=0;i<4;i++){x-=p[i];if(x<0)return i?k+'@'+['','poc','rar','epi'][i]:k}return k}
try{Object.assign(H.FILO,{rpc:'rgba(0,0,0,.55)',rra:'rgba(0,0,0,.55)',rep:'rgba(0,0,0,.55)',rlg:'rgba(0,0,0,.55)'});const ch=(c,n)=>`<svg width="26" height="${n>2?24:22}" viewBox="0 0 26 ${n>2?24:22}" fill="none" stroke="${c}" stroke-width="3">`+[[9,18],[8,15,22]][n>2?1:0].slice(0,n).map(y=>`<path d="M3 ${y}l10-${n>2?5:6} 10 ${n>2?5:6}"/>`).join('')+'</svg>';
 Object.assign(H.RAR,{rlg:H.RAR.leg,rpc:ch('#5FBF4A',2),rra:ch('#4A8FE0',3),rep:'<svg width="50" height="24" viewBox="0 0 50 24"><path d="M10 4l6 8-6 8-6-8z" fill="#A45BE0"/><g fill="none" stroke="#A45BE0" stroke-width="3"><path d="M25 8l10-5 10 5"/><path d="M25 15l10-5 10 5"/><path d="M25 22l10-5 10 5"/></g></svg>'})}catch(e){}
const RZ_F={com:'grayscale(1) brightness(.6) contrast(1.15)',poc:'hue-rotate(100deg) saturate(1.15) brightness(.85)',rar:'hue-rotate(200deg) saturate(1.35) brightness(.85)',epi:'hue-rotate(265deg) saturate(1.3) brightness(.8)',leg:'sepia(1) saturate(2.6) hue-rotate(8deg) brightness(1.1) contrast(1.05)'};
const RZ_C={poc:'#3f9a2e',rar:'#2f6fd0',epi:'#8a3fd0',leg:'#d9a520'};
if(NV){CARTAS.todos.x=['Elige una agrupación: esta ronda tus soldados le disparan <b>sin gastar munición</b>.','Pick a cluster: this round your soldiers fire at it <b>without using ammo</b>.'];
 CARTAS.discrecion.x=['Elige un zombi: esta ronda cada ataque de tus soldados contra él hace <b>+2</b>.','Pick a zombie: this round every soldier attack on it deals <b>+2</b>.'];
 RASGOS.suertudo.x=['1 de cada 4 veces, su disparo no gasta munición.','1 time in 4, his shot uses no ammo.']}
const TRAMPAS=['tr_emb','tr_beng','tr_senuelo','tr_reac','tr_nido','tr_cuerda','tr_falsa','tr_minado','tr_bidon','tr_ultima'];
if(NV)Object.assign(CARTAS,{
 tr_emb:{n:['Emboscada','Ambush'],t:'trampa',m:1,doc:'emb',img:'e-acorralado.jpg',x:['<b>Trampa.</b> Cuando un zombi se te cuela, recibe 6 y no te pega.','<b>Trap.</b> When a zombie slips through to you, it takes 6 and does not hit you.']},
 tr_beng:{n:['Bengala de tropiezo','Trip flare'],t:'trampa',m:0,doc:'emb',img:'c-bengala.jpg',x:['<b>Trampa.</b> Cuando un zombi sale de bajo tierra o cae en tu retaguardia, queda marcado (+3) y pierde ese ataque.','<b>Trap.</b> When a zombie bursts out of the ground or drops behind your line, it is marked (+3) and loses that attack.']},
 tr_senuelo:{n:['Señuelo','Decoy'],t:'trampa',m:0,doc:'emb',img:'e-trampa.jpg',x:['<b>Trampa.</b> Cuando un zombi llama a otros (Corneta, Aullador, Adiestrador), el llamado no llega.','<b>Trap.</b> When a zombie calls others (Bugler, Howler, Handler), the call does not arrive.']},
 tr_reac:{n:['Fuego de reacción','Reaction fire'],t:'trampa',m:1,obj:'u',doc:'asalto',img:'c-browning.jpg',x:['<b>Trampa de soldado.</b> Pónsela a un soldado: cuando un zombi lo ataque, el compañero que más pega le dispara antes, sin gastar munición.','<b>Soldier trap.</b> Set it on a soldier: when a zombie attacks him, your hardest-hitting other soldier shoots it first, without using ammo.']},
 tr_nido:{n:['Nido de ametralladora','Machine-gun nest'],t:'trampa',m:2,doc:'asalto',img:'c-mg42.jpg',x:['<b>Trampa.</b> Al empezar el turno enemigo, si hay una agrupación de 3 o más: 2 de bala a toda ella y quedan suprimidos.','<b>Trap.</b> At the start of the enemy turn, if there is a cluster of 3 or more: 2 bullet to all of it and they are suppressed.']},
 tr_cuerda:{n:['Cuerda de tropiezo','Tripwire'],t:'trampa',m:0,obj:'u',doc:'fortin',img:'e-trampa.jpg',x:['<b>Trampa de soldado.</b> Pónsela a un soldado: el primer zombi que lo ataque queda suprimido y pierde ese ataque.','<b>Soldier trap.</b> Set it on a soldier: the first zombie to attack him is suppressed and loses that attack.']},
 tr_falsa:{n:['Trinchera falsa','Decoy trench'],t:'trampa',m:1,obj:'u',doc:'fortin',img:'c-sacos.jpg',x:['<b>Trampa de soldado.</b> Pónsela a un soldado: cuando iba a quedar herido de gravedad, se queda en 1 y cambia de fila con el de atrás.','<b>Soldier trap.</b> Set it on a soldier: when he would be gravely wounded, he stays at 1 and switches rows with the man behind.']},
 tr_minado:{n:['Campo minado','Minefield'],t:'trampa',m:1,doc:'arti',img:'c-granada.jpg',x:['<b>Trampa.</b> Cuando llegan zombis nuevos (una oleada o un llamado), cada uno recibe 3 de explosión.','<b>Trap.</b> When new zombies arrive (a wave or a call), each one takes 3 explosion.']},
 tr_bidon:{n:['Bidón enterrado','Buried drum'],t:'trampa',m:1,doc:'fuego',img:'c-gasolina.jpg',x:['<b>Trampa.</b> Cuando muere un zombi que estaba ardiendo: 3 de fuego a su agrupación y quedan ardiendo.','<b>Trap.</b> When a burning zombie dies: 3 fire to its cluster and they keep burning.']},
 tr_ultima:{n:['Última bala','Last bullet'],t:'trampa',m:0,img:'c-colt.jpg',x:['<b>Trampa.</b> Cuando tu salud baja a 4 o menos, tu arma dispara gratis, con daño doble, al que te pegó.','<b>Trap.</b> When your health drops to 4 or less, your weapon fires for free, with double damage, at whoever hit you.']}});
const TR_RAR={poc:{n:['Poco común','Uncommon'],u:2},rar:{n:['Rara','Rare'],u:3},epi:{n:['Épica','Epic'],u:4}};
if(NV)TRAMPAS.forEach(k=>{const b=CARTAS[k];if(!b)return;for(const r in TR_RAR){const R=TR_RAR[r];CARTAS[k+'@'+r]=Object.assign({},b,{base:k,rar:r,usos:R.u,x:[`<b>${R.n[0]}:</b> se dispara <b>${R.u} veces</b> antes de gastarse. `+b.x[0],`<b>${R.n[1]}:</b> fires <b>${R.u} times</b> before it is used up. `+b.x[1]]})}});
const trN=o=>o?(o.n!=null?o.n:((CARTAS[o.k]||{}).usos||1)):0;
// ---------- DOCTRINAS: las 25 cartas nuevas (etapa 9, solo con ?nueva). Arte prestado hasta que llegue c-<carta>.jpg ----------
if(NV)Object.assign(CARTAS,{
 combustible:{n:['Combustible','Fuel'],t:'orden',m:1,obj:'z',area:1,img:'c-gasolina.jpg',x:['Una agrupación: los que arden, arden 2 rondas más; los que no, quedan ardiendo 1 ronda.','A cluster: the burning ones burn 2 more rounds; the rest burn for 1 round.']},
 soplar:{n:['Soplar las brasas','Fan the embers'],t:'orden',m:1,img:'c-lanzallamas.jpg',x:['Cada zombi ardiendo recibe ahora su daño de fuego de esta ronda, sin perder rondas.','Every burning zombie takes its fire damage now, without losing rounds.']},
 reguero:{n:['Reguero','Fuel trail'],t:'orden',m:0,img:'c-gasolina.jpg',x:['Esta ronda, cuando muere un zombi ardiendo, el fuego salta al siguiente de su agrupación.','This round, when a burning zombie dies, the fire jumps to the next in its cluster.']},
 humonegro:{n:['Humo negro','Black smoke'],t:'orden',m:1,img:'c-granada-humo.jpg',x:['Toda la pelea: los zombis ardiendo pegan 1 menos.','All fight long: burning zombies hit 1 less.']},
 zanja:{n:['Zanja de fuego','Fire ditch'],t:'orden',m:2,img:'c-molotov.jpg',x:['Toda la pelea: los zombis que entran a la mesa llegan ardiendo 1 ronda.','All fight long: zombies that reach the table arrive burning for 1 round.']},
 gasolina:{n:['Lata de gasolina','Gas can'],t:'orden',m:1,obj:'z',area:1,gasta:1,img:'c-gasolina.jpg',x:['Empapa una agrupación: el próximo daño de fuego que reciba cada uno se duplica. Se gasta para siempre.','Soaks a cluster: the next fire damage each one takes is doubled. Used up for good.']},
 fosforo:{n:['Fósforo blanco','White phosphorus'],t:'arma',d:3,mun:20,obj:'z',area:1,img:'c-lanzallamas.jpg',x:['Disparas tú: 3 de fuego a toda una agrupación y arden 3 rondas. No gasta Mando.','You fire: 3 fire to a whole cluster and they burn 3 rounds. No Command needed.']},
 correccion:{n:['Corrección de tiro','Fire correction'],t:'orden',m:0,img:'c-granada.jpg',x:['Los morteros en el aire caen ahora, con +1 de daño.','Mortar rounds in the air land now, with +1 damage.']},
 pedirfuego:{n:['Pedir fuego','Call for fire'],t:'orden',m:1,obj:'z',area:1,img:'c-bengala.jpg',x:['Marca una agrupación: al empezar tu próximo turno recibe 3 de explosión cada uno; 5 si tienes un Señalero en la mesa.','Mark a cluster: at the start of your next turn each takes 3 explosion; 5 if you have a Signalman on the table.']},
 doblecarga:{n:['Doble carga','Double charge'],t:'orden',m:0,img:'c-granada.jpg',x:['La próxima explosión de esta ronda hace +2 y deja suprimidos a los que sobrevivan.','The next explosion this round deals +2 and suppresses the survivors.']},
 crater:{n:['Cráter','Crater'],t:'orden',m:1,img:'c-antitanque.jpg',x:['Después de una explosión tuya esta ronda: los que queden en esa agrupación pegan 1 menos y no se cuelan.','After one of your explosions this round: the survivors of that cluster hit 1 less and cannot slip through.']},
 cargahueca:{n:['Carga hueca','Shaped charge'],t:'mejora',obj:'u',img:'c-antitanque.jpg',x:['Un Granadero: sus explosiones ignoran el blindaje toda la pelea.','A Grenadier: his explosions ignore armor all fight.']},
 barrera:{n:['Barrera rodante','Rolling barrage'],t:'orden',m:2,img:'c-granada.jpg',x:['2 de explosión a todos los enemigos al empezar tu próximo turno, y otra vez el siguiente.','2 explosion to every enemy at the start of your next turn, and again the one after.']},
 nadievio:{n:['Nadie los vio','Nobody saw them'],t:'orden',m:0,img:'c-kar98k.jpg',x:['Si un soldado oculto mató esta ronda, robas 2.','If a hidden soldier made a kill this round, draw 2.']},
 paciencia:{n:['Paciencia','Patience'],t:'orden',m:1,obj:'u',img:'c-springfield.jpg',x:['Un Tirador que no dispare esta ronda hace el doble en su siguiente disparo.','A Marksman who holds fire this round deals double on his next shot.']},
 sombra:{n:['Sombra','Shadow'],t:'orden',m:1,obj:'u',img:'c-granada-humo.jpg',x:['Un soldado cualquiera se oculta hasta que ataque. No funciona con el Reflector vivo.','Any soldier hides until he attacks. Does not work while the Searchlight lives.']},
 gracia:{n:['Tiro de gracia','Coup de grâce'],t:'orden',m:1,img:'c-bala-becker.jpg',x:['Todos los zombis marcados reciben 3, sin contar blindaje, y siguen marcados.','Every marked zombie takes 3, ignoring armor, and stays marked.']},
 contragolpe:{n:['Contragolpe','Counterblow'],t:'orden',m:1,obj:'z',area:1,img:'c-sacos.jpg',x:['Haces a una agrupación daño igual al Blindaje total de tu frente, máximo 6.','Deal damage to a cluster equal to your front\'s total Armor, max 6.']},
 zonabatida:{n:['Zona batida','Beaten zone'],t:'orden',m:1,img:'c-browning.jpg',x:['Toda la pelea: los zombis suprimidos reciben +1 de cada ataque.','All fight long: suppressed zombies take +1 from every attack.']},
 relevoguardia:{n:['Relevo de guardia','Changing of the guard'],t:'orden',m:0,obj:'u',img:'c-reabastecimiento.jpg',x:['Un soldado de un costado del frente cambia de puesto con el de atrás y le pasa su Blindaje.','A soldier on a flank of the front swaps posts with the man behind and hands him his Armor.']},
 atrincherarse:{n:['Atrincherarse','Dig in'],t:'orden',m:2,img:'c-carga-muro.jpg',x:['El Blindaje de tus soldados no se pierde al final de esta ronda.','Your soldiers\' Armor is not lost at the end of this round.']},
 rematar:{n:['Rematar','Finish off'],t:'orden',m:0,obj:'z',img:'c-cuchillo.jpg',x:['Un soldado ataca otra vez, sin munición, a un zombi con 3 o menos de vida.','A soldier attacks again, with no ammo, a zombie with 3 or less health.']},
 carguen:{n:['¡Carguen!','Charge!'],t:'orden',m:1,img:'c-avanzar.jpg',x:['Tus soldados del frente hacen +2 esta ronda y no pueden resguardarse.','Your front soldiers deal +2 this round and cannot take cover.']},
 impetu:{n:['Ímpetu','Momentum'],t:'orden',m:1,img:'c-caja-municion.jpg',x:['Toda la pelea: la primera baja de cada ronda te da +10 de munición.','All fight long: the first kill each round gives you +10 ammo.']},
 sincuartel:{n:['Sin cuartel','No quarter'],t:'orden',m:1,img:'c-hacha.jpg',x:['Esta ronda cada baja te devuelve 1 de Mando, máximo 2.','This round each kill gives you back 1 Command, max 2.']}});
if(NV)['combustible','soplar','reguero','humonegro','zanja','gasolina','fosforo','correccion','pedirfuego','doblecarga','crater','cargahueca','barrera','nadievio','paciencia','sombra','gracia','contragolpe','zonabatida','relevoguardia','atrincherarse','rematar','carguen','impetu','sincuartel'].forEach(k=>{try{const f='c-'+k+'.jpg',im=new Image();im.onload=()=>{Object.keys(CARTAS).forEach(q=>{if(q===k||CARTAS[q].base===k)CARTAS[q].img=f})};im.src=f}catch(e){}});
const MEJ={
 cal:{c:'arma',n:['Calibrada','Calibrated'],x:['+2 de daño.','+2 damage.'],f:c=>({d:c.d+2})},
 lig:{c:'arma',n:['Ligera','Light'],x:['No gasta munición.','Uses no ammo.'],f:c=>({mun:0})},
 inc:{c:'arma',n:['Incendiaria','Incendiary'],x:['Deja al zombi ardiendo 2 rondas.','Sets the zombie on fire for 2 rounds.'],f:c=>({quema:1})},
 perf:{c:'arma',n:['Perforante','Piercing'],x:['Ignora el blindaje contra balas (Artillero blindado y élites acorazados).','Ignores bullet armor (Armored gunner and armored elites).'],f:c=>({perf:1})},
 llena:{c:'mun',n:['Caja llena','Full crate'],x:['+10 de munición extra.','+10 extra ammo.'],f:c=>({v:c.v+10})},
 emp:{c:'mun',n:['Bien empacada','Well packed'],x:['Robas 1 carta.','Draw 1 card.'],f:c=>({rob:1})},
 doble:{c:'cura',n:['Dosis doble','Double dose'],x:['Cura 2 más.','Heals 2 more.'],f:c=>({v:(c.v||5)+2})},
 est:{c:'cura',n:['Estabilizadora','Stabilizing'],x:['Baja 1 tu infección.','Lowers your infection by 1.'],f:c=>({inf:1})},
 agil:{c:'orden',n:['Ágil','Nimble'],x:['Robas 1 carta.','Draw 1 card.'],f:c=>({rob:1})},
 parq:{c:'orden',n:['Con parque','With ammo'],x:['+10 de munición.','+10 ammo.'],f:c=>({masMun:10})},
 atr:{c:'orden',n:['Atrincherada','Entrenched'],x:['Tú: Cobertura 2 este turno.','You: Cover 2 this turn.'],f:c=>({cob:2})}};
for(const k of Object.keys(CARTAS))for(const m in MEJ)if(MEJ[m].c===CAT(CARTAS[k])){const b=CARTAS[k],M=MEJ[m];
 CARTAS[k+'+'+m]=Object.assign({},b,M.f(b),{base:b.base||k,mej:m,n:[b.n[0]+' +',b.n[1]+' +'],x:[b.x[0]+' <b>'+M.n[0]+':</b> '+M.x[0],b.x[1]+' <b>'+M.n[1]+':</b> '+M.x[1]]})}
const baseDe=k=>(CARTAS[k]&&CARTAS[k].base)||k;
const MAZO_INI=['mun10','mun10','mun10','mun10','mun10','mun20','mun20','garand','garand','todos','cubierto','cubierto','aliento','sacos','botiquin','trazadora'];
// valor de parque de cada carta (lo que carga al quemarla): 30 las básicas, 10 las fuertes y legendarias, 20 las demás
const PQ30=['cubierto','sacos','cuchillo','firmes','humo','relevo','repliegue','bengala','placas'],PQ10=['todos','discrecion','granada','bazuca','springfield','coltm','kar98k','bar18','browning','escopeta','ithaca','m2','m3','motosierra','katana','mg42','boys','mosin','viuda'];
const parqueDe=k=>{const c=CARTAS[k];if(!c)return 0;if(c.t==='mun')return c.v;const b=c.base||k;return PQ30.includes(b)?30:PQ10.includes(b)?10:20};
const MAZO_PQ=['garand','garand','cubierto','cubierto','sacos','cuchillo','aliento','botiquin','trazadora','cafe','marcado','todos'];
const PREMIOS=[...(NV?[]:['mun20']),'todos','cubierto','aliento','botiquin','trazadora','garand','sacos','bengala'];
const TIPO_TXT={acc:['ACCESORIO','ATTACHMENT'],trampa:['TRAMPA','TRAP'],mun:['MUNICIÓN','AMMO'],arma:['ARMA','WEAPON'],orden:['ORDEN','ORDER'],escudo:['ESCUDO','SHIELD'],cura:['CURACIÓN','HEALING'],mejora:['MEJORA','UPGRADE']};

// ---------- partida ----------
let P=null,C=null,fase='bunker',zoom=null,modal=null,ocupado=false;
// CADA BASE GUARDA SU CAMPAÑA APARTE (v0.98): el mazo se arma al empezar la campaña, así que una partida empezada en la base anterior
// seguía con sus cartas de Munición aunque entraras con ?nueva. Ahora ?nueva tiene su propia partida y la anterior no se toca.
const CLAVE_V='nmd1944_campana',CLAVE_N='nmd1944_campana_nv',CLAVE=NV?CLAVE_N:CLAVE_V;
// una sola vez: si la partida guardada en el lugar viejo se empezó con la base nueva (su mazo no trae Munición), se pasa a su lugar
(function(){if(location.search.includes('prueba'))return;try{const raw=localStorage.getItem(CLAVE_V);if(!raw||localStorage.getItem(CLAVE_N))return;const p=JSON.parse(raw);if(!p||!Array.isArray(p.mazo))return;
 const esNv=p.base!=null?!!p.base:!p.mazo.some(k=>CARTAS[k]&&CARTAS[k].t==='mun');if(esNv){localStorage.setItem(CLAVE_N,raw);localStorage.removeItem(CLAVE_V)}}catch(e){}})();
// LETRERO DE VERSIÓN en la esquina (v0.98): SUBIR ESTE NÚMERO EN CADA COMMIT. Dice también qué base está corriendo.
const VERSION='0.99.17';
const verTxt=()=>{let b=NV?(SIN_ADMIN?['base nueva','new base']:['base nueva + administración','new base + admin']):['base anterior','old base'];try{b=D(b[0],b[1])}catch(e){b=b[0]}return 'v'+VERSION+' · '+b};
function verPon(){try{if(document.getElementById('nmdVer'))return;const e=document.createElement('div');e.id='nmdVer';e.textContent=verTxt();
 let ch=false;try{ch=Math.min(screen.width,screen.height)<600}catch(e2){}
 e.style.cssText='position:fixed;right:3px;bottom:1px;z-index:99999;font:600 '+(ch?'9px':'11px')+'/1 "Source Sans 3",sans-serif;letter-spacing:.06em;color:#f3e6c4;background:rgba(0,0,0,.6);padding:'+(ch?'2px 5px':'3px 6px')+';border-radius:4px;pointer-events:none;opacity:.85;white-space:nowrap';document.body.appendChild(e)}catch(e){}}
if(document.body)verPon();else document.addEventListener('DOMContentLoaded',verPon);
const cta=(k,q,v)=>{if(!P||!P.stats)return;const o=P.stats[k]=P.stats[k]||{};o[q]=(o[q]||0)+(v==null?1:v)},quienK=()=>!C||!C.quien?null:C.quien==='heroe'?'heroe':C.quien.pancho?'pancho':C.quien.cl;
// ---------- RETRATOS POR SOLDADO (15-dic, arte de Raúl: 5 por tipo, hombres y mujeres) ----------
// Cada soldado nace con su sexo y su retrato (s.sx, s.rt) y los conserva toda la campaña. Los apellidos no tienen género.
// Solo se sortea entre los retratos que existen; si su tipo aún no tiene, usa la imagen de la clase. Los tipos que todavía
// no son clase (antitanque, rastreador, bazuquero, mortero, incendiario, cremador) ya tienen su lista para cuando existan.
const RET={telefonista:{h:['ret/s-telefonista-h1.png','ret/s-telefonista-h2.png','ret/s-telefonista-h3.png'],m:['ret/s-telefonista-m1.png','ret/s-telefonista-m2.png']},guia:{h:['ret/s-guia-h1.png','ret/s-guia-h2.png','ret/s-guia-h3.png'],m:['ret/s-guia-m1.png','ret/s-guia-m2.png']},practicante:{h:['ret/s-practicante-h1.png','ret/s-practicante-h2.png','ret/s-practicante-h3.png'],m:['ret/s-practicante-m1.png','ret/s-practicante-m2.png']},ametrallador:{h:['ret/s-ametrallador-h1.jpg','ret/s-ametrallador-h2.jpg','ret/s-ametrallador-h3.jpg'],m:['ret/s-ametrallador-m2.jpg']},antitanque:{h:['ret/s-antitanque-h1.png','ret/s-antitanque-h2.png','ret/s-antitanque-h3.png'],m:['ret/s-antitanque-m1.png','ret/s-antitanque-m2.png']},bar:{h:['ret/s-bar-h1.jpg','ret/s-bar-h2.jpg','ret/s-bar-h3.jpg'],m:['ret/s-bar-m1.jpg','ret/s-bar-m2.jpg']},bazuquero:{h:['ret/s-bazuquero-h1.png','ret/s-bazuquero-h2.png','ret/s-bazuquero-h3.png'],m:['ret/s-bazuquero-m1.png','ret/s-bazuquero-m2.png']},camillero:{h:['ret/s-camillero-h1.jpg','ret/s-camillero-h2.jpg','ret/s-camillero-h3.jpg'],m:['ret/s-camillero-m1.jpg','ret/s-camillero-m2.jpg']},capellan:{h:['ret/s-capellan-h1.jpg','ret/s-capellan-h2.jpg','ret/s-capellan-h3.jpg'],m:['ret/s-capellan-m1.jpg','ret/s-capellan-m2.jpg']},cirujano:{h:['ret/s-cirujano-h1.jpg','ret/s-cirujano-h3.jpg'],m:['ret/s-cirujano-m1.jpg','ret/s-cirujano-m2.jpg']},cremador:{h:['ret/s-cremador-h1.png','ret/s-cremador-h2.png','ret/s-cremador-h3.png'],m:['ret/s-cremador-m1.png','ret/s-cremador-m2.png']},escopetero:{h:['ret/s-escopetero-h1.png','ret/s-escopetero-h2.png','ret/s-escopetero-h3.png'],m:['ret/s-escopetero-m1.jpg','ret/s-escopetero-m2.jpg']},granadero:{h:['ret/s-granadero-h1.png','ret/s-granadero-h2.png','ret/s-granadero-h3.jpg'],m:['ret/s-granadero-m1.png','ret/s-granadero-m2.png']},incendiario:{h:['ret/s-incendiario-h1.png','ret/s-incendiario-h2.png','ret/s-incendiario-h3.png'],m:['ret/s-incendiario-m1.png','ret/s-incendiario-m2.png']},lanzallamas:{h:['ret/s-lanzallamas-h1.png','ret/s-lanzallamas-h2.png','ret/s-lanzallamas-h3.png'],m:['ret/s-lanzallamas-m1.png','ret/s-lanzallamas-m2.png']},mensajero:{h:['ret/s-mensajero-h1.jpg','ret/s-mensajero-h2.jpg','ret/s-mensajero-h3.jpg'],m:['ret/s-mensajero-m1.jpg','ret/s-mensajero-m2.jpg']},minador:{h:['ret/s-minador-h1.jpg','ret/s-minador-h2.jpg','ret/s-minador-h3.jpg'],m:['ret/s-minador-m1.jpg','ret/s-minador-m2.jpg']},mortero:{h:['ret/s-mortero-h1.png','ret/s-mortero-h2.png','ret/s-mortero-h3.png'],m:['ret/s-mortero-m1.png','ret/s-mortero-m2.png']},parapetero:{h:['ret/s-parapetero-h1.jpg','ret/s-parapetero-h3.jpg'],m:['ret/s-parapetero-m1.jpg','ret/s-parapetero-m2.jpg']},pesada:{h:['ret/s-pesada-h1.jpg','ret/s-pesada-h2.jpg'],m:['ret/s-pesada-m1.jpg','ret/s-pesada-m2.jpg']},radioperador:{h:['ret/s-radioperador-h1.jpg','ret/s-radioperador-h2.jpg','ret/s-radioperador-h3.jpg'],m:['ret/s-radioperador-m1.jpg','ret/s-radioperador-m2.jpg']},rastreador:{h:['ret/s-rastreador-h1.png','ret/s-rastreador-h2.png','ret/s-rastreador-h3.png'],m:['ret/s-rastreador-m1.png','ret/s-rastreador-m2.png']},senalero:{h:['ret/s-senalero-h1.jpg','ret/s-senalero-h2.jpg','ret/s-senalero-h3.jpg'],m:['ret/s-senalero-m1.jpg','ret/s-senalero-m2.jpg']},subfusilero:{h:['ret/s-subfusilero-h1.jpg','ret/s-subfusilero-h2.jpg','ret/s-subfusilero-h3.jpg'],m:['ret/s-subfusilero-m1.jpg','ret/s-subfusilero-m2.jpg']},tirador:{h:['ret/s-tirador-h1.png','ret/s-tirador-h2.png','ret/s-tirador-h3.png'],m:['ret/s-tirador-m1.png','ret/s-tirador-m2.png']},trinchero:{h:['ret/s-trinchero-h1.jpg','ret/s-trinchero-h2.jpg','ret/s-trinchero-h3.jpg'],m:['ret/s-trinchero-m1.jpg','ret/s-trinchero-m2.jpg']},zapador:{h:['ret/s-zapador-h1.jpg','ret/s-zapador-h2.jpg','ret/s-zapador-h3.jpg'],m:['ret/s-zapador-m1.jpg','ret/s-zapador-m2.jpg']}};
function retPon(s){if(!s||(s.rt&&(!RET[s.cl]||Object.values(RET[s.cl]).flat().includes(s.rt))))return s;const r=RET[s.cl]||RET[famDe(s.cl)];if(!r)return s;const sx=Object.keys(r);
 let h=0;for(const ch of String(s.id)+s.nom)h=(h*31+ch.charCodeAt(0))>>>0;   // sale siempre igual para el mismo soldado (partidas guardadas)
 if(!s.sx||!r[s.sx])s.sx=sx[h%sx.length];s.rt=r[s.sx][(h>>>3)%r[s.sx].length];return s}
// en el celular (pantalla corta de menos de 600 px) se usa la copia ligera de ret/movil/ (1000×750); en compu y tableta, el original
const RET_MOVIL=(()=>{try{return Math.min(screen.width,screen.height)<600||location.search.includes('movil')}catch(e){return false}})();
const retArch=r=>RET_MOVIL?r.replace('ret/','ret/movil/').replace(/\.(png|jpe?g)$/,'.jpg'):r;
if(RET_MOVIL)['cirujano','radioperador','mensajero'].forEach(k=>{if(CL[k]&&/^ret\/s-/.test(CL[k].img||''))CL[k].img=retArch(CL[k].img)});
const fotoS=s=>{if(!s)return '';retPon(s);const r=RET[s.cl]||RET[famDe(s.cl)];return s.rt&&r&&Object.values(r).flat().includes(s.rt)?retArch(s.rt):(CL[s.cl]||{}).img};
// ---------- NIVEL DE ARMA (etapa 89, v0.99.11, 19-dic-2026). Perilla T.armaNv ----------
// Idea de Raúl (estilo God of War): el rango da vida y habilidades; el DAÑO lo da el nivel del arma, y se sube gastando los puntos que el soldado ganó peleando.
//  · todas las armas empiezan en nivel 1, también la de un recluta que llega con rango alto: hay que invertirle
//  · cada nivel da +1 de daño (nivel 5 = +4). Tope por rango: E 1 · D 2 · C 3 · B 4 · A y S 5
//  · costo: 200, 300, 400 y 500 puntos. Los puntos son el XP ganado (s.xpT) menos lo ya gastado (s.gasto): gastar NO baja la barra de rango
//  · se sube en el búnker, en VER PELOTÓN. Antes el rango daba el daño (E −1 … S +3): con T.armaNv ya no.
const nvArma=s=>(s&&s.arma)||1;
const bonoD=s=>T.armaNv?nvArma(s)-1:BONO[s.rg];
const armaPts=s=>Math.max(0,((s&&s.xpT)||0)-((s&&s.gasto)||0));
const armaTopeS=s=>T.armaTope[s.rg]||1;
const armaCosto=s=>T.armaCosto[nvArma(s)-1]||0;
const armaVale=s=>!!T.armaNv&&!!s&&!s.caido&&!STAFF[s.cl]&&!!CL[s.cl];
// 'ok' se puede subir · 'pts' le faltan puntos · 'rango' topado por su rango · 'max' ya está en 5
const armaPuede=s=>!armaVale(s)?'no':nvArma(s)>=5?'max':nvArma(s)>=armaTopeS(s)?'rango':armaPts(s)<armaCosto(s)?'pts':'ok';
function armaSube(id){const s=P&&P.plantel.find(x=>x.id===id);if(!s||C||armaPuede(s)!=='ok')return false;s.gasto=(s.gasto||0)+armaCosto(s);s.arma=nvArma(s)+1;P.stats.armas=(P.stats.armas||0)+1;return true}
function armaPon(s){if(s&&s.arma==null&&!STAFF[s.cl])s.arma=1;return s}
// partidas de antes de este sistema: nadie pierde daño al despertar (su arma queda en el nivel que iguala lo que le daba el rango)
function armaIniPon(){if(!P||!T.armaNv||!Array.isArray(P.plantel))return;if(!P.armaIni){P.plantel.forEach(s=>{if(s.arma==null&&!STAFF[s.cl])s.arma=Math.max(1,Math.min(5,1+Math.max(0,(BONO[s.rg]||0))))});P.armaIni=1}P.plantel.forEach(armaPon)}
const armaPips=s=>`<span class="anv">${[1,2,3,4,5].map(i=>`<u class="${i<=nvArma(s)?'on':i<=armaTopeS(s)?'':'x'}"></u>`).join('')}</span>`;
function armaLin(s){if(!armaVale(s))return '';const q=armaPuede(s),n=nvArma(s),c=armaCosto(s),p=armaPts(s);
 return `<br><span class="arl">${armaPips(s)} <b>${D('Arma nivel','Weapon level')} ${n}</b>${n>1?` (+${n-1} ${D('de daño','damage')})`:''} · ${D('puntos','points')}: <b>${p}</b> `+
  (q==='ok'?(C?D(`· puede subir a nivel ${n+1} en el búnker (${c}).`,`· can go to level ${n+1} at the bunker (${c}).`):`<button class="chico arB" data-a="armasube" data-i="${s.id}">${D('SUBIR A NIVEL','RAISE TO LEVEL')} ${n+1} · ${c}</button>`)
   :q==='pts'?D(`· nivel ${n+1}: ${c} (le faltan ${c-p}).`,`· level ${n+1}: ${c} (${c-p} short).`)
   :q==='rango'?D(`· topada por su rango (${s.rg}): tiene que ascender para pasar de nivel ${n}.`,`· capped by his rank (${s.rg}): he must be promoted to go past level ${n}.`)
   :D('· al máximo.','· maxed.'))+'</span>'}
const armaN=()=>!T.armaNv||!P?0:P.plantel.filter(s=>armaPuede(s)==='ok').length;
// el bot sube el arma de quien pueda, primero al que más ha ganado
function botArmas(){if(!T.armaNv||!P||C)return;for(let q=0;q<20;q++){const s=P.plantel.filter(x=>armaPuede(x)==='ok').sort((a,b)=>(b.xpT||0)-(a.xpT||0))[0];if(!s||!armaSube(s.id))break}}
function sold(nom,cl,rg){const v=HP[rg]-(ecl(2)?1:0),o={id:++P.nid,nom,cl,rg,hp:v,hpMax:v,pel:0,caido:0};return STAFF[cl]?retPon(staffPon(o)):armaPon(gpPon(retPon(prPon(carPon(o)))))}
// ---------- colección: lo descubierto se guarda aparte de la campaña y se queda entre campañas ----------
const CLAVE_K='nmd1944_coleccion';let K=null;
function colLee(){if(K)return K;K={ident:{},visto:{},reac:{},muertos:{},sin:{},amu:{},pas:{},eclMax:0,ganadas:0};if(!turbo)try{const k=JSON.parse(localStorage.getItem(CLAVE_K)||'null');if(k&&k.ident)Object.assign(K,k)}catch(e){}return K}
function colSync(){const k=colLee();if(!P)return k;for(const c of ['ident','visto','reac','sin'])for(const x in (P[c]||{}))if(P[c][x])k[c][x]=1;
 for(const x in (P.muertos||{}))k.muertos[x]=Math.max(k.muertos[x]||0,P.muertos[x]);(P.amu||[]).forEach(a=>k.amu[a]=1);(P.plantel||[]).forEach(q=>{if(q.pas)k.pas[q.pas]=1});
 if(!turbo)try{localStorage.setItem(CLAVE_K,JSON.stringify(k))}catch(e){}return k}
function colCarga(){const k=colLee();expIni();for(const c of ['ident','visto','reac','muertos','sin']){P[c]=P[c]||{};Object.assign(P[c],k[c])}}
function colGana(){const k=colLee();k.ganadas=(k.ganadas||0)+1;k.eclMax=Math.min(ECL.length,Math.max(k.eclMax||0,(P.ecl||0)+1));colSync();return k}
// ---------- niveles de Eclipse: cada mapa ganado abre uno; cada nivel suma una regla en contra (se acumulan) ----------
const ECL=[['Penumbra','Penumbra',['Un zombi más en cada pelea.','One more zombie in every fight.']],
 ['Hambre','Hunger',['Empiezas con 4 raciones menos y cada soldado tiene 1 menos de vida.','You start with 4 fewer rations and every soldier has 1 less health.']],
 ['Noche larga','Long night',['La noche llega una parada antes.','Night falls one stop earlier.']],
 ['Élites dobles','Double elites',['Los élites con afijo traen dos, y El Remendado tiene 8 más de vida.','Affix elites carry two, and the Patchwork has 8 more health.']],
 ['Eclipse total','Total eclipse',['Todas las peleas son de noche. Mammon tiene 10 más de vida y roba nombres desde la primera ronda.','Every fight is a night fight. Mammon has 10 more health and steals names from round one.']]];
const ecl=k=>!!P&&(P.ecl||0)>=k,diaMax=()=>(T.reloj?T.relojParadas:T.paradasDia)-(ecl(3)?1:0),eclLibre=()=>!P.fuera&&P.dia<=1&&!P.stats.peleas;
function ponEclipse(k){if(!eclLibre())return false;k=Math.max(0,Math.min(k,colLee().eclMax||0));const antes=ecl(2);P.ecl=k;const dh=ecl(2)&&!antes?-1:!ecl(2)&&antes?1:0;if(dh){P.rac+=4*dh;P.plantel.forEach(q=>{q.hpMax+=dh;q.hp=q.hpMax})}guardar();return true}
const colLista=()=>{const k=colSync(),c=o=>Object.keys(o||{}).filter(x=>o[x]).length;return `<h2>${D('COLECCIÓN','COLLECTION')}</h2><p>${D('Expedientes identificados','Files identified')}: <b>${EXP.filter(e=>k.ident[e.n]).length}/${EXP.length}</b> · ${D('Sinergias','Synergies')}: <b>${c(k.sin)}/${Object.keys(SIN).length}</b> · ${D('Amuletos vistos','Amulets seen')}: <b>${c(k.amu)}/${Object.keys(AMU).length}</b> · ${D('Pasivas vistas','Passives seen')}: <b>${c(k.pas)}/16</b> · ${D('Mapas ganados','Maps won')}: <b>${k.ganadas||0}</b></p>`+
 `<p>${D('Un zombi identificado se queda identificado en todas tus campañas: le haces +1 de daño y tu Explorador siempre lo detecta.','An identified zombie stays identified in all your campaigns: you deal +1 damage to it and your Scout always spots it.')}</p>`+
 `<h2>ECLIPSE ${P.ecl||0}/${k.eclMax||0}</h2>`+((k.eclMax||0)?ECL.slice(0,k.eclMax).map((e,i)=>`<p><b>${i+1}. ${D(e[0],e[1])}.</b> ${D(...e[2])}${(P.ecl||0)>i?' ✔':''}</p>`).join(''):`<p>${D('Gana el mapa para abrir el primer nivel: más difícil, y con sello en tu colección.','Win the map to open the first level: harder, and with a seal in your collection.')}</p>`)};
function elElite(tier,noche){if(T.demMenor&&!T.dmGuarida&&Math.random()<T.dmElite)return zom(Z_EXTRA[elige(DEMONIOS)],noche);
 if(T.bestia3&&Math.random()<T.b3Elite)return zom(Z_EXTRA[elige(ELITES_B3)],noche);
 if(Math.random()<.5){const z=zom(REMENDADO,noche);if(ecl(4)){z.max+=8;z.hp+=8}return z}
 const z=eliteAfijo(elige(POZO[tier].filter(x=>x!=='Rezagado'&&x!=='Mula de carga')),noche);
 if(ecl(4)||(P.eliteAf&&!(P.eliteAf=0))){const k2=elige(Object.keys(AFIJOS).filter(a=>a!==z.afk&&!(ZC[z.n]||{})[a])),A=AFIJOS[k2];z.af[k2]=A.v;z.x=[z.x[0]+' <b>'+A.n[0]+':</b> '+A.x[0],z.x[1]+' <b>'+A.n[1]+':</b> '+A.x[1]]}return z}
// el demonio de cada mapa: los del juego principal. Lo que es solo de Mammon (dos golpes, nombres, jaula) va con esMam
const DEMS={1:BELIAL},demDef=()=>DEMS[mapaN()]||BELIAL,esMam=z=>!!(z&&z.jefe&&z.anom==='hurtador'),demCorto=d=>{d=d||demDef();return D(d.n,d.en).split(',')[0]};
function jefeZ(noche){const z=zom(demDef(),noche);if(ecl(5)){z.max+=10;z.hp+=10}return z}
function expIni(){P.muertos=P.muertos||{};P.ident=P.ident||{};P.expVisto=P.expVisto||{}}
function nueva(){const h=HEROES.find(x=>x.id===((!turbo&&colLee().heroe)||'fusilero'))||HEROES[0];
 P={v:1,nid:0,dia:1,rac:T.rac,salud:h.salud,saludMax:h.salud,inf:T.infIni,binos:2,mazo:(T.parque?mazoHe(h.id):MAZO_INI).slice(),plantel:[],van:[],visto:{},reac:{},mapa:null,pos:'ini',limpios:[],fuera:false,hoy:0,marcha:0,toca:null,nota:null,stats:{peleas:0,bajas:0},fin:null,heroe:h.id,base:NV?1:0,trIni:1,fuIni:1,armaIni:1,herFix:1,camIni:1};armaHeroe();
 if(UNION()&&!turbo)P.union=1;
 if(T.elige5&&!turbo){P.inicio={libre:0,sel:P.union?['senalero']:[]};C=null;fase='inicio';return}
 iniciaCon(INICIAL)}
function iniciaCon(L){P.inicio=null;P.pagaEn=1+T.pagaCada;P.camasNv=0;if(T.camBunker)L=L.map(a=>a[1]==='camillero'?[CAP_NOM,'capellan',a[2]]:a);L.forEach(a=>{const s=sold(...a);s.ini=1;P.plantel.push(s)});P.van=P.plantel.map(s=>s.id);if(T.camBunker){const st=sold('Luján','camillero','D');st.ini=1;P.plantel.push(st)}expIni();if(!turbo)colCarga();P.mapa=genMapa();nieblaIni();
 P.nota=[P.union?D('Miller te trajo hasta aquí. Afuera, otros cuatro hacen guardia de espaldas a la puerta. No recuerdas haberlos visto llegar.','Miller got you this far. Outside, four more stand guard with their backs to the door. You don\'t remember seeing them arrive.'):D('Afuera hay cinco hombres de espaldas a la puerta, haciendo guardia. No recuerdas haberlos visto llegar.','Outside, five men stand guard with their backs to the door. You don\'t remember seeing them arrive.')];
 C=null;fase='bunker';guardar()}
const estado=()=>{if(!P)cargar();return P&&!P.inicio?{fase,dia:P.dia,rac:P.rac,salud:P.salud,saludMax:P.saludMax,inf:P.inf,fin:!!P.fin,heroe:P.heroe}:null};
function abrirEn(k){abrir();if(fase==='bunker'&&AC[k])AC[k]()}
function unionNueva(){P=null;try{localStorage.removeItem(CLAVE)}catch(e){}abrir()}
function hayCamp(){try{const p=JSON.parse(localStorage.getItem(CLAVE)||'null');return p&&p.v===1&&p.plantel&&p.mapa&&!p.fin?{dia:p.dia,heroe:p.heroe}:null}catch(e){return null}}
function guardar(){if(turbo||(P&&P.inicio))return;try{localStorage.setItem(CLAVE,JSON.stringify(P))}catch(e){}colSync()}
function cargar(){try{const p=JSON.parse(localStorage.getItem(CLAVE)||'null');if(p&&p.v===1&&p.plantel&&p.mapa){P=p;P.plantel.forEach(s=>{if(!s.caido&&!(s.hp>0))s.hp=1});P.plantel.forEach(s=>{carPon(s);prPon(s);gpPon(s);gxFuera(s)});expIni();armaHeroe();if(T.pactos)pacAsegura();if(NV){trIniPon();fusIniPon()}armaIniPon();herArregla();camIniPon();nieblaIni();return true}}catch(e){}return false}
const vivosP=()=>P.plantel.filter(s=>!s.caido&&s.hp>0),fecha=d=>d<=13?`${17+d} JUN`:`${d-13} JUL`;
const pesoAzar=w=>{let r=Math.random()*w.reduce((a,b)=>a+b,0);for(let i=0;i<w.length;i++)if((r-=w[i])<0)return RG[i];return 'D'};
function recluta(pesos){const usados=P.plantel.map(s=>s.nom);return {nom:elige(APELLIDOS.filter(a=>!usados.includes(a))),cl:recCl(),rg:pesoAzar(pesos)}}

// ---------- MAPA GORDO (etapa 83, v0.99.6, 19-dic): pedido de Raúl — «más ancho, con muchos caminos, caminos por donde sea, uno sin salida y te tengas que regresar» ----------
// Con T.mapaG (base nueva): columnas de 3 o 4 casillas (antes 2 o 3), cada casilla sale a 1 o 2 de la siguiente columna, y 2 o 3 CALLEJONES SIN SALIDA
// con premio (alijo, suministros o refugio). Se puede REGRESAR a una casilla ya limpia: cuesta la parada y la ración de siempre, sin pelear.
// El mapa viejo (M.g vacío) se camina igual que antes: solo hacia adelante.
function genMapaG(nn){const N=[],E=[],cols=[[{id:'ini',c:0,r:0,k:1,t:'ini'}]];let id=0;
 const ks=[1,3,0,0,0,0,3];for(let c=2;c<=5;c++)ks[c]=3+rnd(2);if(ks.slice(2,6).filter(k=>k===4).length<2){ks[2+rnd(2)]=4;ks[4+rnd(2)]=4}
 for(let c=1;c<=6;c++){cols[c]=[];for(let r=0;r<ks[c];r++){const n={id:'n'+(++id),c,r,k:ks[c],t:'combate'};N.push(n);cols[c].push(n)}}
 const jefe={id:'jefe',c:7,r:0,k:1,t:'jefe'};N.push(jefe);cols[7]=[jefe];
 // los callejones: en columnas distintas de 4 casillas, siempre en la orilla de arriba o de abajo
 {const cc=baraja([2,3,4,5].filter(c=>ks[c]===4)).slice(0,2+rnd(2)),pr=baraja(['alijo','sumin','refugio']);cc.forEach((c,i)=>{const n=cols[c][Math.random()<.5?0:3];n.cj=1;n.t=pr[i%pr.length]})}
 const paso=c=>cols[c].filter(n=>!n.cj);
 const libres=baraja(N.filter(n=>n.c>1&&n.c<7&&!n.cj)),pon=(t,f)=>{const n=libres.find(n=>n.t==='combate'&&f(n)&&paso(n.c).some(m=>m!==n&&m.t==='combate'));if(n)n.t=t};
 pon('elite',n=>n.c===4||n.c===5);pon('elite',n=>n.c===3||n.c===6);pon('socorro',n=>n.c>=3&&n.c<=5);pon('sumin',n=>n.c<=3);pon('sumin',n=>n.c>=4);pon('rescate',n=>n.c>=2&&n.c<=4);pon('evento',n=>n.c<=3);pon('evento',n=>n.c>=4);pon('evento',n=>true);
 {const usadas={};dmGuaridas(nn||1).forEach(d=>{const vale=n=>n.t==='combate'&&n.c>=3&&!usadas[n.c],n=libres.find(n=>vale(n)&&paso(n.c).some(m=>m!==n&&m.t==='combate'))||libres.find(n=>vale(n)&&paso(n.c).length>1);if(n){n.t='guarida';n.dm=d;usadas[n.c]=1}})}
 const y=n=>(n.r+1)/(n.k+1),hay=(a,b)=>E.some(e=>e[0]===a.id&&e[1]===b.id),cerca=(n,L)=>L.slice().sort((p,q)=>Math.abs(y(p)-y(n))-Math.abs(y(q)-y(n))||p.r-q.r);
 for(let c=0;c<7;c++){const A=paso(c),B=cols[c+1],Bp=paso(c+1);
  A.forEach(a=>{const L=cerca(a,Bp);E.push([a.id,L[0].id]);if(L[1]&&Math.random()<.6&&!hay(a,L[1]))E.push([a.id,L[1].id])});
  B.forEach(b=>{if(!E.some(e=>e[1]===b.id))E.push([cerca(b,A)[0].id,b.id])})}   // a los callejones les llega el camino de la casilla más cercana
 const c0=2+rnd(2);{const a=elige(paso(c0)),b=elige(paso(c0+2));E.push([a.id,b.id,1])}   // el atajo peligroso
 const M={n:nn||1,N:[cols[0][0],...N],E,sem:rnd(1e9),g:1};M.S=genSecretos(M,cols.map(L=>L.filter(n=>!n.cj)));M.O=genObst(M,cols);return M}
// por dónde se puede regresar: a una casilla ya limpia que te trajo hasta aquí (el atajo no se desanda)
const mapaAtras=()=>{const L=[];if(!T.mapaG||!P||!P.mapa||!P.mapa.g)return L;P.mapa.E.forEach(e=>{if(e[1]===P.pos&&e[2]!==1&&(e[0]==='ini'||P.limpios.includes(e[0]))&&!L.some(a=>a.n.id===e[0])){const n=P.mapa.N.find(x=>x.id===e[0]);if(n)L.push({n,atras:true})}});return L};
// de dónde se llegó a la casilla i de lo caminado (ya no siempre es la anterior: se puede regresar y tomar otro ramal)
const rAnt=(ruta,i)=>{for(let j=i-1;j>=0;j--)if(P.mapa.E.some(e=>e[0]===ruta[j]&&e[1]===ruta[i]))return ruta[j];return ruta[i-1]};
// el bot, cuando ya no tiene nada nuevo adelante: el primer paso hacia la casilla limpia más cercana que sí tenga algo sin limpiar adelante
function botMapaPaso(){const lim=id=>id==='ini'||P.limpios.includes(id),E=P.mapa.E,noJefe=!!P.mapa.ab&&(jefeCerrado()||remN()<Math.min(4,T.botRem)),ady=x=>{const L=[];E.forEach(e=>{if(e[0]===x&&lim(e[1]))L.push(e[1]);if(e[1]===x&&e[2]!==1&&lim(e[0]))L.push(e[0])});return L},nuevo=x=>E.some(e=>e[0]===x&&!lim(e[1])&&!(noJefe&&e[1]==='jefe'));
 const visto={[P.pos]:1},cola=[[P.pos,null]];while(cola.length){const [x,p]=cola.shift();if(x!==P.pos&&nuevo(x))return p;for(const v of ady(x)){if(visto[v])continue;visto[v]=1;cola.push([v,p||v])}}return null}
// ---------- MAPA EN ABANICO (etapa 94, v0.99.16, 19-dic): pedido de Raúl — «semi redondo y no nomás largo a la derecha… unos 4 caminos y esos caminos
// tengan más caminos y unos atajos… que la exploración premie». El búnker queda abajo al centro y de la puerta salen 4 CAMINOS que se abren en abanico.
// Cada camino tiene 5 o 6 casillas y termina en un REMATE (guarida, rescate o élite). Hay desvíos que rodean una casilla, callejones con premio,
// cruces de un camino al de junto y un atajo peligroso. El DEMONIO está arriba al fondo y solo se abre al limpiar T.sellos remates (2 de 4).
// Sigue siendo el mismo grafo por anillos (c = qué tan lejos de la puerta; de c siempre se pasa a c+1), así que niebla, explorador, huellas, regresar,
// ocultos, señales y dificultad por profundidad funcionan igual. Lo nuevo es la forma: cada casilla lleva su ángulo (an) y su ranura (sl, 12 de 15°).
// Al empezar el día (P.hoy===0) puedes salir otra vez DESDE LA PUERTA sin gastar parada: así cambias de camino sin desandar el que ya limpiaste.
const AB_G={cx:50,cy:92.5,rx:46,ry:79,d:7.6,o:.6},AB_SL=i=>i===0?5.5:i===11?174.5:7.5+15*i,AB_TR=[10,7,4,1];
const abRho=c=>(c+AB_G.o)/AB_G.d,abPol=(an,ro)=>{const a=an*Math.PI/180;return [AB_G.cx+Math.cos(a)*ro*AB_G.rx,AB_G.cy-Math.sin(a)*ro*AB_G.ry]};
const abAng=p=>Math.atan2((AB_G.cy-p[1])/AB_G.ry,(p[0]-AB_G.cx)/AB_G.rx)*180/Math.PI;
const remN=()=>P&&P.mapa?P.mapa.N.filter(n=>n.rem&&P.limpios.includes(n.id)).length:0,jefeCerrado=()=>!!(P&&P.mapa&&P.mapa.ab)&&remN()<T.sellos;
function genMapaAb(nn){const N=[],E=[],occ={},ini={id:'ini',c:0,r:0,k:1,t:'ini',an:90};let id=0;
 const libre=(sl,c)=>sl>=0&&sl<=11&&!occ[sl+'|'+c],mk=(c,sl,b,t)=>{const n={id:'n'+(++id),c,r:0,k:1,t:t||'combate',an:AB_SL(sl),sl,b};N.push(n);occ[sl+'|'+c]=n;return n};
 const largo=baraja([5,5,6,6]),R=[];
 for(let b=0;b<4;b++){const L=largo[b],tr=[];for(let c=1;c<=L;c++)tr.push(mk(c,AB_TR[b],b));E.push(['ini',tr[0].id]);for(let i=0;i<L-1;i++)E.push([tr[i].id,tr[i+1].id]);tr[L-1].rem=1;R.push(tr)}
 // remates: las guaridas de los demonios menores de este mapa, un rescate y élites
 {const K=dmGuaridas(nn||1).slice(0,2).map(d=>({t:'guarida',dm:d})).concat([{t:'rescate'},{t:'elite'},{t:'elite'},{t:'elite'}]).slice(0,4);baraja(R.slice()).forEach((tr,i)=>{const n=tr[tr.length-1];n.t=K[i].t;if(K[i].dm)n.dm=K[i].dm})}
 // en cada camino, 2 casillas que no son pelea: una al principio y otra más adentro
 {const pool=baraja(['evento','evento','evento','evento','sumin','sumin','sumin','socorro']);R.forEach(tr=>{const L=tr.length;tr[rnd(2)].t=pool.pop();tr[2+rnd(L-3)].t=pool.pop()})}
 // cruces de un camino al de junto (siempre hacia adentro) y el atajo peligroso, que se salta un anillo. Van primero y apartan su carril entre los dos caminos
 {const pares=baraja([0,1,2]);pares.forEach((b,q)=>{const A0=R[b],B0=R[b+1],dir=Math.random()<.5,A=dir?A0:B0,Bq=dir?B0:A0,s1=AB_TR[b]-1,s2=AB_TR[b+1]+1;
   const tapa=(c,n)=>{for(let k=c;k<=c+n;k++){occ[s1+'|'+k]=1;occ[s2+'|'+k]=1}};
   if(q===0){const c=1+rnd(2);E.push([A[c-1].id,Bq[c+1].id,1]);tapa(c,2)}else{const c=1+rnd(2);E.push([A[c-1].id,Bq[c].id]);tapa(c,1)}})}
 // desvíos y callejones: cada camino tiene una ranura a cada lado; se ponen donde el carril esté libre y todos los caminos llevan al menos uno
 {const lados=baraja(R.flatMap((tr,b)=>[[b,1],[b,-1]])),prim=[];[0,1,2,3].forEach(b=>{const i=lados.findIndex(x=>x[0]===b);prim.push(lados.splice(i,1)[0])});
  const feats=baraja(['cj','cj','des','des']).concat(baraja(['cj','des','cj','des'])),prem=baraja(['alijo','refugio','sumin','alijo','refugio','sumin']);let hechas=0;
  const con={},pon=ld=>{const b=ld[0],tr=R[b],L=tr.length,sl=AB_TR[b]+ld[1],f=feats[hechas%feats.length],pelea=x=>x.t==='combate'||x.t==='elite';
   const cj=()=>{const cs=baraja([2,3,4]).filter(c=>c<=L-2&&c+1<=5&&libre(sl,c+1));if(!cs.length)return false;const c=cs[0],hondo=c+2<=5&&libre(sl,c+2)&&Math.random()<.55,s1=mk(c+1,sl,b);E.push([tr[c-1].id,s1.id]);let fin=s1;
    if(hondo){s1.t=Math.random()<.7?'combate':'evento';fin=mk(c+2,sl,b);E.push([s1.id,fin.id])}fin.cj=1;fin.t=prem.pop()||'alijo';return true};
   const des=()=>{const cs=baraja([2,3]).filter(c=>c+2<=L&&libre(sl,c+1));if(!cs.length)return false;const c=cs[0],dos=c+3<=L&&c+2<=5&&libre(sl,c+2)&&Math.random()<.5,s1=mk(c+1,sl,b);E.push([tr[c-1].id,s1.id]);
    s1.t=pelea(tr[c])?elige(['evento','sumin','evento']):'combate';
    if(dos){const s2=mk(c+2,sl,b);s2.t=pelea(tr[c+1])?'evento':'combate';E.push([s1.id,s2.id],[s2.id,tr[c+2].id])}else E.push([s1.id,tr[c+1].id]);return true};
   if(f==='cj'?(cj()||des()):(des()||cj())){hechas++;con[b]=1}};
  prim.forEach(pon);lados.filter(x=>!con[x[0]]).forEach(pon);baraja(lados.filter(x=>con[x[0]])).forEach(ld=>{if(hechas<6)pon(ld)})}
 const jefe={id:'jefe',c:7,r:0,k:1,t:'jefe',an:90};R.forEach(tr=>E.push([tr[tr.length-1].id,'jefe']));
 const cols=[[ini]];for(let c=1;c<=6;c++)cols[c]=N.filter(n=>n.c===c);cols[7]=[jefe];N.push(jefe);
 const M={n:nn||1,N:[ini,...N],E,sem:rnd(1e9),g:1,ab:1};M.S=genSecretosAb(M,libre,occ);M.O=genObst(M,cols);return M}
// caminos ocultos: salen de una casilla a media profundidad hacia la ranura libre de junto y desembocan en el anillo siguiente, en el camino más cercano
function genSecretosAb(M,libre,occ){const S=[];if(!T.ocultos)return S;const k=T.ocMin+rnd(T.ocMax-T.ocMin+1),lair=rnd(k),tipos=baraja(['alijo','reliquia','refugio']),usa={};
 const cand=baraja(M.N.filter(n=>n.t!=='jefe'&&n.t!=='ini'&&!n.rem&&!n.cj&&n.c>=2&&n.c<=5));
 for(let i=0;i<k;i++){const esL=i===lair;let a=null,sl=null;for(const x of cand){if(usa[x.id]||(esL&&x.c<2))continue;const d=baraja([1,-1]).find(d=>libre(x.sl+d,x.c)&&libre(x.sl+d,x.c+1));if(d==null)continue;a=x;sl=x.sl+d;break}
  if(!a)continue;usa[a.id]=1;occ[sl+'|'+a.c]=1;occ[sl+'|'+(a.c+1)]=1;
  const sal=M.N.filter(n=>n.c===a.c+1&&!n.sec&&n.t!=='jefe').sort((p,q)=>Math.abs(p.sl-sl)-Math.abs(q.sl-sl)),b=sal[1]&&Math.abs(sal[1].sl-sl)<=2&&Math.random()<.5?sal[1]:sal[0];if(!b)continue;
  const n={id:'s'+(i+1),c:a.c+.5,r:0,k:1,an:AB_SL(sl),sl,t:esL?'guarida':tipos[i%tipos.length],sec:1};if(esL)n.jo=joCual(M.n);
  S.push({a:a.id,b:b.id,n,v:0})}
 return S}
// el letrero de «camino limpio» al volver al mapa después de un remate
function remRotulo(){const d=MAPA.remAv;if(!d||modal||!P||!P.mapa||!P.mapa.ab)return '';if(!d.t0)d.t0=Date.now();const tr=Date.now()-d.t0;if(tr>6000){MAPA.remAv=null;return ''}const n=remN(),ab=n>=T.sellos;
 return `<div class="cRemD${ab?' ab':''}" style="animation-delay:-${tr}ms"><b>${D('CAMINO LIMPIO','PATH CLEARED')} · ${Math.min(n,4)}/${T.sellos}</b>${ab?(d.n===T.sellos?D('El camino al demonio está abierto.','The way to the demon is open.'):D('Otro camino limpio. El demonio sigue esperando.','Another path cleared. The demon is still waiting.')):D(`Limpia ${T.sellos-n} más para abrir el camino al demonio.`,`Clear ${T.sellos-n} more to open the way to the demon.`)}</div>`}
const remChip=()=>{if(!P||!P.mapa||!P.mapa.ab)return '';const n=remN();return `<span class="cch${n>=T.sellos?' oroC':''}">${n>=T.sellos?D('DEMONIO ABIERTO','DEMON OPEN'):D('CAMINOS','PATHS')+` <b>${n}/${T.sellos}</b>`}</span>`};
// ---------- mapa de caminos ----------
function genMapa(nn){if(T.abanico)return genMapaAb(nn);if(T.mapaG)return genMapaG(nn);const N=[],E=[],cols=[[{id:'ini',c:0,r:0,k:1,t:'ini'}]];let id=0;
 for(let c=1;c<=6;c++){const k=c===1?2:2+rnd(2);cols[c]=[];for(let r=0;r<k;r++){const n={id:'n'+(++id),c,r,k,t:'combate'};N.push(n);cols[c].push(n)}}
 const jefe={id:'jefe',c:7,r:0,k:1,t:'jefe'};N.push(jefe);cols[7]=[jefe];
 const libres=baraja(N.filter(n=>n.c>1&&n.c<7)),pon=(t,f)=>{const n=libres.find(n=>n.t==='combate'&&f(n)&&cols[n.c].some(m=>m!==n&&m.t==='combate'));if(n)n.t=t};
 pon('elite',n=>n.c===4||n.c===5);pon('socorro',n=>n.c>=3&&n.c<=5);pon('sumin',n=>n.c<=3);pon('sumin',n=>n.c>=4);pon('rescate',n=>n.c>=2&&n.c<=4);pon('evento',n=>true);
 {const usadas={};dmGuaridas(nn||1).forEach(d=>{const vale=n=>n.t==='combate'&&n.c>=3&&!usadas[n.c],n=libres.find(n=>vale(n)&&cols[n.c].some(m=>m!==n&&m.t==='combate'))||libres.find(n=>vale(n)&&cols[n.c].length>1);if(n){n.t='guarida';n.dm=d;usadas[n.c]=1}})}
 for(let c=0;c<7;c++){const A=cols[c],B=cols[c+1],hay=(a,b)=>E.some(e=>e[0]===a.id&&e[1]===b.id);
  A.forEach((a,i)=>E.push([a.id,B[Math.round(i*(B.length-1)/Math.max(1,A.length-1))].id]));
  B.forEach((b,j)=>{if(!E.some(e=>e[1]===b.id))E.push([A[Math.round(j*(A.length-1)/Math.max(1,B.length-1))].id,b.id])});
  if(A.length>1&&B.length>1&&Math.random()<.6){const i=rnd(A.length),j=Math.max(0,Math.min(B.length-1,i+(Math.random()<.5?1:-1)));if(!hay(A[i],B[j]))E.push([A[i].id,B[j].id])}}
 const c0=2+rnd(2);E.push([elige(cols[c0]).id,elige(cols[c0+2]).id,1]);   // el atajo peligroso
 const M={n:nn||1,N:[cols[0][0],...N],E,sem:rnd(1e9)};M.S=genSecretos(M,cols);M.O=genObst(M,cols);return M}
const nodo=id=>P.mapa.N.find(n=>n.id===id),alcanzables=()=>{let L=P.mapa.E.filter(e=>e[0]===P.pos).map(e=>({n:nodo(e[1]),atajo:e[2]===1}));if(!P.mapa.ab)return L.concat(mapaAtras());
 if(jefeCerrado())L=L.filter(a=>a.n.t!=='jefe');L=L.concat(mapaAtras());if(P.fuera&&P.hoy===0&&P.pos!=='ini'){const i0=L.find(a=>a.n.id==='ini');if(i0)i0.puerta=true;else L.push({n:nodo('ini'),atras:true,puerta:true})}return L};
const esNoche=()=>P.hoy>diaMax()+P.marcha;
const NODO={combate:['COMBATE','COMBAT','e-horda.jpg'],elite:['ÉLITE','ELITE','z-remendado.jpg'],sumin:['SUMINISTROS','SUPPLIES','e-lanzamiento.jpg'],socorro:['SOCORRO','AID POST','e-socorro.jpg'],rescate:['RESCATE','RESCUE','e-prisionero.jpg'],evento:['EVENTO','EVENT','e-patrulla.jpg'],jefe:['MAMMON','MAMMON','z-hurtador.jpg'],ini:['LA PUERTA','THE DOOR','e-puerta.jpg']};
function salir(){if(P.fin||(P.paga&&!turbo))return;vanLimpia();P.van=P.van.filter(id=>vivosP().some(s=>s.id===id)).slice(0,T.salidaMax);
 if(!P.van.length)P.van=vivosP().filter(libreS).slice(0,T.salidaMax).map(s=>s.id);
 if(!resS())P.res=null;P.relUso=0;gxLimpia();
 P.fuera=true;P.hoy=0;P.marcha=0;P.toca=null;P.nota=null;P.cayeronHoy=[];fase='mapa';exDice(P.miradas>0&&Math.random()<.4?'elige':'sale');son(sDesliz);guardar();pintar()}
async function irA(id){const al=alcanzables().find(a=>a.n.id===id);if(!al||P.fin)return;const n=al.n;if(n.t==='guarida'&&T.guaAvisa&&!turbo&&MAPA.guaOk!==n.id&&!P.limpios.includes(n.id)&&(!T.niebla||conoce(n))){guaAviso(n);return}MAPA.guaOk=null;MAPA.otea=false;MAPA.sel=null;MAPA.ciego=!!T.niebla&&!conoce(n);
 if(al.puerta){P.pos='ini';MAPA.pos='ini';MAPA.visto=false;MAPA.anim=null;MAPA.paso=null;MAPA.ciego=false;P.stats.puerta=(P.stats.puerta||0)+1;if(T.niebla)explorar();son(sDesliz);guardar();pintar();return}
 if(P.rac>0){if(!prComePoco())P.rac--}else{P.salud-=T.hambre;if(P.salud<=0)return acabar('hambre')}
 P.hoy++;const noche=esNoche();if(noche){P.inf++;if(P.inf>=T.infMax)return acabar('infeccion')}
 son(sDesliz);
 if(P.limpios.includes(n.id)){llegar(n);guardar();pintar();return}   // casilla ya limpia (solo pasa al volver a un mapa terminado): se cruza sin pelear
 if(al.atajo)return prepararPelea(n,'emb',noche||ecl(5));
 if(n.t==='guarida')return prepararPelea(n,'oculto',noche||ecl(5));
 if(n.t==='combate'||n.t==='elite'||n.t==='rescate'||n.t==='jefe')return prepararPelea(n,n.t==='combate'&&P.prox&&P.prox.emb?'emb':n.t,noche||ecl(5));
 llegar(n);
 if(n.t==='socorro'){P.salud=Math.min(P.saludMax,P.salud+4);vivosP().forEach(s=>s.hp=Math.min(s.hpMax,s.hp+3));
  modal={t:D('PUESTO DE SOCORRO','AID POST'),img:'e-socorro.jpg',x:D('Una carpa con la cruz pintada chueca. Tú recuperas 4 de salud y cada soldado 3.','A tent with a crooked painted cross. You recover 4 health and each soldier 3.')}}
 else if(n.t==='sumin')suministros();
 else if(n.t==='evento')evento();
 else if(SEC_FN[n.t])SEC_FN[n.t](n);
 guardar();pintar()}
function llegar(n){P.pos=n.id;if(!P.limpios.includes(n.id)){P.limpios.push(n.id);if(n.rem&&P.mapa.ab){MAPA.remAv={n:remN()};P.stats.remates=(P.stats.remates||0)+1}}if(T.niebla){const antes=new Set(P.mapa.N.filter(conoce).map(x=>x.id));explorar();exAlLlegar(antes)}ocAlLlegar(n);senLlega(n);ofAlLlegar(n)}
// ---------- EL CAMINO EN NIEBLA (15-dic) ----------
// No sabes qué hay adelante: cada casilla es «???» hasta que tu Explorador la ve. Siempre se ven la forma del camino, la puerta y dónde está el demonio.
// RANGO del Explorador = cuántas casillas ve por parada (VISTA): primero las siguientes y, si le sobra, las de más allá; un «.5» es 50% de ver una más. LENTE (P.binos 2..5) = cuánto detalle: tipo · cuántos zombis · el peor · los dos peores.
// Si no le alcanza para ver todas las siguientes, tú eliges a cuál mirar (P.miradas). Una vez por mapa puede OTEAR una casilla lejana (P.otear).
// El lente se mejora en la puerta con 1 lente (sale en SUMINISTROS) + T.lenteRac raciones. Perilla T.niebla: en 0 el mapa se ve entero, como antes.
const VISTA={E:1,D:1.5,C:2,B:2.5,A:3,S:4},vistaTx=rg=>{const v=VISTA[rg]||1,k=Math.floor(v);return v%1?D(`${k} o ${k+1}`,`${k} or ${k+1}`):''+k},MAPA={sx:0,pos:null,sem:null,puffs:null,tam:'',raf:0,ult:0,mx:-1e5,my:-1e5,otea:false,visto:false,paso:null,nuevo:{},anim:null,cl:[],clT:{},hue:[],dr:null};
// ---------- LO QUE DICE EL EXPLORADOR (15-dic 11:06, Raúl: «mucha línea para que varíe mucho lo que digan») ----------
// Texto en el idioma del jugador; la voz (ElevenLabs, en inglés) llegará después por tramos en EX_T, igual que la de los héroes.
// Reglas de la historia: nunca dice que están muertos ni dónde están; a lo más, que la memoria le falla.
const EX_DICE={
 ve_combate:[['Hay movimiento adelante. Muchos.','Movement ahead. A lot of it.'],['Ahí están. Parados, como esperando.','There they are. Just standing. Like they\'re waiting.'],['Cuento varios. No me gusta cómo se mueven.','I count several. I don\'t like how they move.'],['Están en el camino. No hay forma de rodearlos.','They\'re on the road. No way around.'],['Los veo. Ellos todavía no nos ven.','I see them. They don\'t see us yet.'],['Algo se arrastra allá. Más de uno.','Something\'s crawling out there. More than one.'],['Lo de adelante va a doler. Trae a todos.','What\'s ahead is going to hurt. Bring everyone.'],['Bultos entre la niebla. Se están volteando hacia acá.','Shapes in the fog. They\'re turning this way.']],
 ve_elite:[['Hay uno grande. No se parece a los otros.','There\'s a big one. Not like the others.'],['Ese de allá no es normal. Mira cómo respira.','That one\'s not right. Look at it breathe.'],['Uno solo… y los demás no se le acercan.','Just one… and the others keep away from it.'],['No sé qué es eso. Y llevo rato mirándolo.','I don\'t know what that is. And I\'ve been looking a while.'],['Algo pesado camina allá. Lo siento en el suelo.','Something heavy is walking out there. I feel it in the ground.'],['Si vamos por ahí, vamos por él.','If we go that way, we go through him.']],
 ve_sumin:[['Cajas. Alguien se fue con prisa.','Crates. Somebody left in a hurry.'],['Hay un paracaídas colgado. Trae carga.','There\'s a chute hung up. Still has its load.'],['Suministros, y nadie cuidándolos. Raro.','Supplies, and nobody guarding them. Strange.'],['Veo latas. Te juro que veo latas.','I see tins. I swear I see tins.'],['Un lanzamiento que nadie recogió. Es nuestro.','A drop nobody collected. It\'s ours.'],['Ahí hay algo que nos sirve. Vale el rodeo.','There\'s something useful there. Worth the detour.'],['Lona, cuerdas, cajas. Hoy cenamos.','Canvas, rope, crates. We eat tonight.']],
 ve_socorro:[['Una cruz roja. Sigue en pie.','A red cross. Still standing.'],['Un puesto de socorro. Hay luz adentro.','An aid post. There\'s a light inside.'],['Vendas tendidas, una camilla. Ahí podemos respirar.','Bandages on a line, a stretcher. We can breathe there.'],['Ese lugar se ve tranquilo. Demasiado, pero tranquilo.','That place looks quiet. Too quiet, but quiet.'],['Si alguien viene herido, es por allá.','If anyone\'s hurt, that\'s the way.'],['Un catre y una lámpara. No veo a nadie.','A cot and a lamp. I don\'t see anyone.']],
 ve_rescate:[['Hay alguien vivo allá. Está haciendo señas.','Someone\'s alive out there. He\'s waving.'],['Uno de los nuestros. Lo tienen rodeado.','One of ours. They\'ve got him surrounded.'],['Oigo a alguien gritar un nombre. No es el mío.','I hear someone shouting a name. Not mine.'],['Un hombre solo, acorralado. Aguanta, pero no mucho.','One man, cornered. He\'s holding, but not for long.'],['Ese sigue respirando. Si vamos ya, lo sacamos.','That one\'s still breathing. If we go now, we get him out.'],['Alguien dispara allá. Alguien que todavía apunta.','Somebody\'s shooting out there. Somebody who still aims.'],['No lo conozco… creo. Pero es de los nuestros.','I don\'t know him… I think. But he\'s one of ours.']],
 ve_evento:[['Hay algo ahí, pero no sé decirte qué.','Something\'s there, but I can\'t tell you what.'],['Veo una luz que no debería estar.','I see a light that shouldn\'t be there.'],['Alguien dejó cosas en el camino. A propósito.','Someone left things on the road. On purpose.'],['No son ellos. Tampoco somos nosotros.','It\'s not them. It\'s not us either.'],['Se mueve algo, despacio. No parece tener prisa.','Something\'s moving, slow. Doesn\'t seem in a hurry.'],['Ese lugar… ya lo había visto. Creo.','That place… I\'ve seen it before. I think.'],['Puede ser bueno o puede ser una trampa. Tú dices.','Could be good, could be a trap. Your call.']],
 demonio:[['Es él. No me preguntes cómo lo sé.','It\'s him. Don\'t ask me how I know.'],['Allá adelante ya no hay niebla. Hay otra cosa.','There\'s no fog ahead anymore. There\'s something else.'],['No quiero mirar más. Ya sabe que estamos aquí.','I don\'t want to look anymore. He knows we\'re here.'],['Se me empañan los lentes cada vez que apunto hacia allá.','The lenses fog up every time I point them that way.'],['Lo que sea que nos espera, tiene nuestros nombres.','Whatever\'s waiting, it has our names.'],['Ya llegamos. Ojalá no.','We\'re here. I wish we weren\'t.']],
 elige:[['No me da para ver los dos. Dime cuál.','Can\'t cover both. Tell me which.'],['Solo alcanzo uno. ¿A dónde apunto?','I only get one. Where do I point?'],['Con estos lentes, uno a la vez. Tú eliges.','With these lenses, one at a time. You choose.'],['Hay más de un camino y poca luz. Escoge.','More than one road and not much light. Pick.'],['Puedo mirar uno bien, o los dos mal.','I can look at one properly, or both badly.'],['Dame una dirección y te digo qué hay.','Give me a direction and I\'ll tell you what\'s there.'],['La niebla no deja. Uno nada más.','Fog won\'t let me. Just the one.'],['¿Por dónde miro? No me alcanza para todo.','Where do I look? I can\'t cover it all.']],
 nada:[['Nada nuevo. Lo que ves es lo que hay.','Nothing new. What you see is what there is.'],['Ya está visto. Adelante.','Already scouted. Go ahead.'],['Sin cambios. Eso no me tranquiliza.','No change. That doesn\'t comfort me.'],['Todo igual que hace rato. Creo.','Same as before. I think.'],['No veo más de lo que ya te dije.','I can\'t see more than I told you.'],['La niebla se cerró otra vez. Seguimos.','Fog closed in again. We move.'],['Aquí no hay más que mirar.','Nothing more to look at here.']],
 otea:[['Dame un segundo. Voy a subirme a algo.','Give me a second. I\'ll climb something.'],['Voy a mirar lejos. Que nadie haga ruido.','I\'m taking a long look. Nobody make a sound.'],['Solo puedo hacer esto una vez. Dime a dónde.','I can only do this once. Tell me where.'],['Aguanta la respiración… a ver.','Hold your breath… let\'s see.'],['Hay un hueco en la niebla. Lo aprovecho.','There\'s a gap in the fog. I\'ll use it.'],['Lejos, ¿eh? Va. Pero no me pidas otra.','Far, huh? Fine. But don\'t ask me for another.']],
 sale:[['Voy adelante. Si levanto la mano, nadie se mueve.','I\'ll take point. If I raise my hand, nobody moves.'],['Otra vez la niebla. Péguense a mí.','Fog again. Stay close to me.'],['No se ve nada, como siempre. Vamos.','Can\'t see a thing, as usual. Let\'s go.'],['Yo miro, ustedes disparan. Ese es el trato.','I look, you shoot. That\'s the deal.'],['Huele a mar y a pólvora. Por aquí.','Smells like sea and powder. This way.'],['Despacio. La niebla esconde cosas que no hacen ruido.','Slow. The fog hides things that make no noise.'],['Juraría que ayer este camino iba para otro lado.','I\'d swear this road went the other way yesterday.'],['Cuéntense al salir. Me gusta saber cuántos somos.','Count off as we leave. I like knowing how many we are.']],
 noche:[['Ya oscureció. De noche veo la mitad.','It\'s dark. At night I see half as much.'],['De noche se mueven distinto. Más seguros.','They move differently at night. Surer.'],['Sin luz, mis ojos no sirven de mucho.','Without light my eyes aren\'t much use.'],['Deberíamos estar adentro a esta hora.','We should be inside by now.'],['La noche les gusta. A mí no.','They like the night. I don\'t.'],['Cada sombra parece uno de ellos. Algunas lo son.','Every shadow looks like one of them. Some are.']],
 ciegas:[['No vi lo que hay. Entramos a ciegas.','I didn\'t see what\'s there. We go in blind.'],['No me diste tiempo de mirar. Ojalá sea poco.','You didn\'t give me time to look. Let\'s hope it\'s not much.'],['A ciegas, entonces. Mantén a la gente junta.','Blind, then. Keep the men together.'],['No sé qué hay adelante. Eso es lo que me asusta.','I don\'t know what\'s ahead. That\'s what scares me.'],['Sin mirar primero. Así se pierde gente.','Without looking first. That\'s how you lose men.'],['Voy delante, pero no prometo nada.','I\'ll go first, but I promise nothing.'],['Lo que salga, salió.','Whatever comes, comes.']],
 informe:[['Vi <b>{n}</b>. Puede haber más.','I saw <b>{n}</b>. There may be more.'],['Conté <b>{n}</b> antes de que la niebla los tapara.','I counted <b>{n}</b> before the fog covered them.'],['<b>{n}</b> a la vista. Los demás, a saber.','<b>{n}</b> in sight. The rest, who knows.'],['Distingo <b>{n}</b>. Detrás hay ruido.','I can make out <b>{n}</b>. There\'s noise behind them.'],['Son <b>{n}</b> por lo menos. Nunca son solo los que se ven.','At least <b>{n}</b>. It\'s never just the ones you see.'],['<b>{n}</b> al frente. No apuesto por lo que viene atrás.','<b>{n}</b> up front. I wouldn\'t bet on what\'s behind.'],['Te doy <b>{n}</b> seguros. Lo demás es niebla.','I\'ll give you <b>{n}</b> for sure. The rest is fog.'],['Alcancé a ver <b>{n}</b>. Uno me vio a mí.','I managed to see <b>{n}</b>. One of them saw me.']],
 informe_nada:[['No se ve nada. Están ahí, pero no los distingo.','Can\'t see a thing. They\'re out there, but I can\'t make them out.'],['Niebla cerrada. Los oigo, nada más.','Solid fog. I can hear them, that\'s all.'],['No te puedo dar un número. Perdón.','I can\'t give you a number. Sorry.'],['Algo hay. Cuánto, no sé.','Something\'s there. How much, I don\'t know.'],['Mis lentes no dan para esto.','My lenses aren\'t up to this.'],['Solo sombras. Prepárate para lo peor.','Only shadows. Get ready for the worst.']],
 lente:[['Con este vidrio veo hasta lo que no quiero.','With this glass I see even what I don\'t want to.'],['Mucho mejor. Ahora sí distingo las caras… lástima.','Much better. Now I can make out faces… pity.'],['Otro mundo. Gracias.','A different world. Thanks.'],['Ahora sí. Antes era adivinar.','Now we\'re talking. Before, it was guessing.'],['Lo voy a cuidar más que a mi rifle.','I\'ll look after it better than my rifle.']]};
// ---------- LO QUE DICE LA EXPLORADORA (15-dic 11:59, Raúl: «que no sean exactamente las mismas del hombre») ----------
// Mismos momentos y la misma cantidad por momento que EX_DICE, pero otra persona: cazadora, seca, cuenta todo, manda callar.
// Mismas reglas de la historia: nunca dice que están muertos ni dónde están.
const EX_DICE_M={
 ve_combate:[['Los tengo. Vienen en fila, sin prisa.','Got them. Coming in a line, no hurry.'],['Cuenta conmigo: uno, dos… demasiados.','Count with me: one, two… too many.'],['Están justo donde yo los pondría.','They\'re right where I\'d put them.'],['Huellas frescas. Y los dueños, enfrente.','Fresh tracks. And their owners, straight ahead.'],['No nos han olido. Todavía.','They haven\'t caught our scent. Not yet.'],['Ese bulto se movió. Y el de al lado también.','That shape just moved. So did the one next to it.'],['Por ahí hay pelea, quieras o no.','There\'s a fight that way, like it or not.'],['Se están juntando. Algo los llama.','They\'re bunching up. Something\'s calling them.']],
 ve_elite:[['Ese no es del montón. Fíjate en los hombros.','That one\'s not from the herd. Look at the shoulders.'],['Los demás le abren paso. Mala señal.','The others make way for it. Bad sign.'],['He cazado toda mi vida. Eso no lo conozco.','I\'ve hunted all my life. I don\'t know that thing.'],['Pisa hondo. Pesa como tres.','It treads deep. Weighs like three.'],['Uno solo, quieto, mirando para acá.','Just one, standing still, looking this way.'],['A ese no lo quiero cerca. Pero está en nuestro camino.','I don\'t want that one close. But it\'s on our road.']],
 ve_sumin:[['Lona verde entre las ramas. Es carga.','Green canvas in the branches. That\'s cargo.'],['Cajones sin abrir. Hoy sí hay suerte.','Unopened crates. Luck\'s with us today.'],['Alguien soltó su mochila y corrió. Peor para él.','Somebody dropped their pack and ran. Their loss.'],['Un contenedor entero. Nadie alrededor.','A whole canister. Nobody around it.'],['Huele a grasa de fusil. Por ahí hay algo bueno.','Smells like gun oil. Something good\'s that way.'],['Provisiones. No preguntes de quién eran.','Provisions. Don\'t ask whose they were.'],['Veo munición apilada. Yo digo que la tomemos.','I see ammo stacked up. I say we take it.']],
 ve_socorro:[['Una tienda con la cruz pintada. Sigue entera.','A tent with the cross painted on. Still in one piece.'],['Hay un quinqué prendido. Alguien cuidó ese lugar.','There\'s a lamp burning. Somebody kept that place up.'],['Sábanas limpias. No me lo creo, pero las veo.','Clean sheets. I don\'t believe it, but I see them.'],['Ahí se puede coser a los heridos.','We can stitch up the wounded there.'],['Un puesto médico. Sin gritos, sin ruido.','A medical post. No screaming, no noise.'],['Si necesitas parar, que sea ahí.','If you need to stop, make it there.']],
 ve_rescate:[['Alguien pide ayuda con un espejo. Sabe lo que hace.','Somebody\'s signaling with a mirror. Knows what they\'re doing.'],['Uno de los nuestros, arriba de un techo. Y abajo lo esperan.','One of ours, up on a roof. And they\'re waiting below.'],['Disparos sueltos. A alguien le quedan pocas balas.','Scattered shots. Somebody\'s running low.'],['Un casco como el nuestro. Y todavía se mueve.','A helmet like ours. And it\'s still moving.'],['Escucho rezar. Los de ellos no rezan.','I hear praying. Their kind doesn\'t pray.'],['Está contra un muro. Si vamos, vamos ya.','Pinned against a wall. If we\'re going, we go now.'],['Yo no lo dejaría ahí. Pero mandas tú.','I wouldn\'t leave them there. But you give the orders.']],
 ve_evento:[['Hay algo raro adelante. Ni bueno ni malo: raro.','Something odd ahead. Not good, not bad. Odd.'],['Una fogata sin nadie. Todavía humea.','A campfire with nobody at it. Still smoking.'],['Veo una puerta en medio de la nada.','I see a door in the middle of nowhere.'],['Alguien nos dejó una señal. No sé leerla.','Somebody left us a mark. I can\'t read it.'],['Eso no estaba en ningún mapa.','That wasn\'t on any map.'],['Se oye música. Bajito. No me gusta.','I hear music. Faint. I don\'t like it.'],['Puede ser un regalo. Puede ser un anzuelo.','Could be a gift. Could be bait.']],
 demonio:[['Ahí está. Los pájaros se callaron hace rato.','There it is. The birds went quiet a while back.'],['Para eso no necesito lentes. Se siente.','I don\'t need lenses for that. You can feel it.'],['Todas las huellas van hacia allá. Ninguna regresa.','Every track leads that way. None come back.'],['Me tiemblan las manos, y no es el frío.','My hands are shaking, and it\'s not the cold.'],['Nos está dejando llegar. Eso es lo peor.','He\'s letting us come. That\'s the worst part.'],['Llegamos. Quédense detrás de mí hasta que yo diga.','This is it. Stay behind me until I say.']],
 elige:[['Dos rastros y un solo par de ojos. ¿Cuál?','Two trails and one pair of eyes. Which?'],['Elige un camino y te digo qué lo pisa.','Pick a road and I\'ll tell you what walks it.'],['No me alcanza para todo. Señálame uno.','I can\'t stretch to all of it. Point me at one.'],['Izquierda o derecha. Rápido, que la niebla vuelve.','Left or right. Quick, the fog\'s coming back.'],['Uno lo veo claro. El otro será sorpresa.','One I\'ll see clear. The other\'s a surprise.'],['Tú mandas. ¿A dónde miro?','Your call. Where am I looking?'],['Con esta luz, una sola mirada. Úsala bien.','In this light, one look. Use it well.'],['Dime cuál te preocupa más.','Tell me which one worries you more.']],
 nada:[['Nada que reportar. Sigue igual.','Nothing to report. Same as it was.'],['Lo mismo que te dije. No ha cambiado.','Same as I told you. Hasn\'t changed.'],['Sin novedad. Y no me fío.','Nothing new. And I don\'t trust it.'],['Ya lo revisé. Camina.','I already checked. Walk.'],['Quieto todo. Demasiado quieto para mi gusto.','All still. Too still for my taste.'],['La niebla no suelta más. Avancemos.','The fog won\'t give up any more. Let\'s move.'],['No hay rastro nuevo.','No new tracks.']],
 otea:[['Súbeme a ese muro y te digo qué hay lejos.','Boost me up that wall and I\'ll tell you what\'s far off.'],['Voy a mirar hasta donde dé. Silencio.','I\'m looking as far as it goes. Quiet.'],['Una sola vez. Escoge bien el rumbo.','One time only. Choose the heading well.'],['Se abrió la niebla un momento. Ahora.','The fog just opened up. Now.'],['Desde aquí alcanzo a ver. No se muevan.','I can see from here. Don\'t move.'],['Lejos, entonces. Luego no pidas otra.','Far, then. Don\'t ask for another after.']],
 sale:[['Yo abro camino. Pisen donde yo piso.','I break trail. Step where I step.'],['Niebla baja. Mejor: ellos tampoco nos ven.','Low fog. Good. They can\'t see us either.'],['Fusiles listos y bocas cerradas.','Rifles ready and mouths shut.'],['Si me agacho, se agachan. Sin preguntar.','If I drop, you drop. No questions.'],['El viento viene de frente. Nos conviene.','Wind\'s in our faces. That helps us.'],['Despacio. Lo que corre, hace ruido.','Slow. Whatever runs makes noise.'],['Juraría que ayer había menos alambre.','I\'d swear there was less wire yesterday.'],['Salimos todos, volvemos todos. Ese es el plan.','We all go out, we all come back. That\'s the plan.']],
 noche:[['De noche escucho mejor de lo que veo.','At night I hear better than I see.'],['Sin luna. Voy de oído.','No moon. I\'m going by ear.'],['A oscuras se acercan más. Ojo.','In the dark they come closer. Watch it.'],['No prendan nada. Ni un cigarro.','Don\'t light anything. Not even a cigarette.'],['Ya es tarde para andar afuera.','It\'s late to be out here.'],['Brillan ojos allá. No son de animal.','Eyes shining out there. Not an animal\'s.']],
 ciegas:[['Sin mirar. Como quieras, pero luego no reclames.','Without a look. Have it your way, but don\'t complain later.'],['No alcancé a ver nada. Vamos con lo puesto.','I didn\'t get a look. We go with what we\'ve got.'],['A ciegas no sirvo. Todos con los ojos abiertos.','Blind, I\'m no use. Everybody keep your eyes open.'],['Sea lo que sea, nos va a ver primero.','Whatever it is, it sees us first.'],['Entramos sin saber. Juntos y callados.','We go in not knowing. Together and quiet.'],['No me gusta adivinar. Hoy toca.','I don\'t like guessing. Today we guess.'],['A oscuras, pues. Dedo en el gatillo.','In the dark, then. Finger on the trigger.']],
 informe:[['Son <b>{n}</b>. Los conté dos veces.','There are <b>{n}</b>. I counted twice.'],['<b>{n}</b> al descubierto. Y algo se mueve atrás.','<b>{n}</b> in the open. And something moving behind.'],['Anota <b>{n}</b>. Si salen más, no fue por mí.','Write down <b>{n}</b>. If more show up, that\'s not on me.'],['Veo <b>{n}</b> desde aquí.','I see <b>{n}</b> from here.'],['<b>{n}</b>, repartidos. No van en grupo.','<b>{n}</b>, spread out. Not in a pack.'],['Cuento <b>{n}</b> rastros distintos.','I count <b>{n}</b> different sets of tracks.'],['<b>{n}</b> y contando. Mejor no esperamos a ver cuántos más.','<b>{n}</b> and counting. Better not wait to see how many more.'],['<b>{n}</b> a tiro. Prepárense.','<b>{n}</b> in range. Get ready.']],
 informe_nada:[['No distingo nada. Solo sé que hay.','I can\'t make out a thing. I just know they\'re there.'],['La niebla ganó esta vez.','The fog won this one.'],['Oigo pasos. Contarlos, imposible.','I hear footsteps. Counting them, impossible.'],['Sin número. Piensa en lo peor.','No number. Think the worst.'],['Con estos lentes no llego.','These lenses won\'t reach.'],['Sombras y ruido. Es todo lo que tengo.','Shadows and noise. That\'s all I\'ve got.']],
 lente:[['Esto sí es ver. Gracias.','Now this is seeing. Thank you.'],['Con esto les cuento hasta los dientes.','With this I can count their teeth.'],['Buen vidrio. Ojalá no me arrepienta de ver tanto.','Good glass. Hope I don\'t regret seeing this much.'],['Ya no adivino. Ahora sé.','No more guessing. Now I know.'],['Lo voy a cuidar como a mis ojos.','I\'ll guard it like my own eyes.']]};
const EX_T={"h":{"ve_combate1":[0.03,2.37],"ve_combate2":[2.73,6.45],"ve_combate3":[6.81,10.12],"ve_combate4":[10.48,13.08],"ve_combate5":[13.44,16.16],"ve_combate6":[16.52,19.68],"ve_combate7":[20.04,23.12],"ve_combate8":[23.48,26.54],"ve_elite1":[0.03,2.95],"ve_elite2":[3.31,6.28],"ve_elite3":[6.64,9.63],"ve_elite4":[9.99,13.37],"ve_elite5":[13.73,17.82],"ve_elite6":[18.18,20.95],"ve_sumin1":[0.03,2.85],"ve_sumin2":[3.21,6.4],"ve_sumin3":[6.76,10.82],"ve_sumin4":[11.18,14.31],"ve_sumin5":[14.67,17.8],"ve_sumin6":[18.16,21.26],"ve_sumin7":[21.62,25.3],"ve_socorro1":[0.03,2.57],"ve_socorro2":[2.93,5.46],"ve_socorro3":[5.82,9.66],"ve_socorro4":[10.02,13.93],"ve_socorro5":[14.29,16.5],"ve_socorro6":[16.86,20.13],"ve_rescate1":[0.03,2.63],"ve_rescate2":[2.99,5.58],"ve_rescate3":[5.94,8.74],"ve_rescate4":[9.1,12.6],"ve_rescate5":[12.96,16.57],"ve_rescate6":[16.93,20.53],"ve_rescate7":[20.89,24.45],"ve_evento1":[0.03,3.12],"ve_evento2":[3.48,5.74],"ve_evento3":[6.1,9.48],"ve_evento4":[9.84,12.61],"ve_evento5":[12.97,17.06],"ve_evento6":[17.42,21.2],"ve_evento7":[21.56,24.76],"demonio1":[0.03,2.62],"demonio2":[2.98,6.71],"demonio3":[7.07,10.33],"demonio4":[10.69,13.64],"demonio5":[14.0,16.81],"demonio6":[17.17,19.79],"elige1":[0.03,2.29],"elige2":[2.65,5.58],"elige3":[5.94,9.3],"elige4":[9.66,13.14],"elige5":[13.5,16.74],"elige6":[17.1,19.72],"elige7":[20.08,22.54],"elige8":[22.9,25.61],"nada1":[0.03,3.3],"nada2":[3.66,5.9],"nada3":[6.26,9.35],"nada4":[9.71,12.09],"nada5":[12.45,14.56],"nada6":[14.92,17.51],"nada7":[17.87,19.66],"otea1":[0.03,2.48],"otea2":[2.84,6.09],"otea3":[6.45,9.7],"otea4":[10.06,12.38],"otea5":[12.74,15.25],"otea6":[15.61,19.56],"sale1":[0.03,3.57],"sale2":[3.93,6.34],"sale3":[6.7,10.1],"sale4":[10.46,13.49],"sale5":[13.85,16.78],"sale6":[17.14,20.87],"sale7":[21.23,24.23],"sale8":[24.59,27.94],"noche1":[0.03,3.1],"noche2":[3.46,6.36],"noche3":[6.72,9.26],"noche4":[9.62,11.56],"noche5":[11.92,14.36],"noche6":[14.72,18.31],"ciegas1":[0.03,3.13],"ciegas2":[3.49,7.0],"ciegas3":[7.36,9.84],"ciegas4":[10.2,13.3],"ciegas5":[13.66,16.81],"ciegas6":[17.17,19.96],"ciegas7":[20.32,22.67],"informe_nada1":[0.03,3.94],"informe_nada2":[4.3,7.56],"informe_nada3":[7.92,10.43],"informe_nada4":[10.79,14.11],"informe_nada5":[14.47,16.35],"informe_nada6":[16.71,19.7],"lente1":[0.03,3.3],"lente2":[3.66,7.86],"lente3":[8.22,10.67],"lente4":[11.03,14.29],"lente5":[14.65,16.85]},"m":{"ve_combate1":[0.03,2.9],"ve_combate2":[3.26,7.53],"ve_combate3":[7.89,9.7],"ve_combate4":[10.06,13.74],"ve_combate5":[14.1,16.78],"ve_combate6":[17.14,20.61],"ve_combate7":[20.97,23.42],"ve_combate8":[23.78,26.66],"ve_elite1":[0.03,3.24],"ve_elite2":[3.6,6.67],"ve_elite3":[7.03,10.44],"ve_elite4":[10.8,13.63],"ve_elite5":[13.99,17.52],"ve_elite6":[17.88,21.21],"ve_sumin1":[0.03,3.29],"ve_sumin2":[3.65,6.88],"ve_sumin3":[7.24,10.73],"ve_sumin4":[11.09,14.11],"ve_sumin5":[14.47,17.73],"ve_sumin6":[18.09,20.75],"ve_sumin7":[21.11,24.49],"ve_socorro1":[0.03,3.71],"ve_socorro2":[4.07,7.39],"ve_socorro3":[7.75,11.54],"ve_socorro4":[11.9,13.86],"ve_socorro5":[14.22,17.86],"ve_socorro6":[18.22,20.72],"ve_rescate1":[0.03,3.43],"ve_rescate2":[3.79,7.46],"ve_rescate3":[7.82,10.53],"ve_rescate4":[10.89,14.02],"ve_rescate5":[14.38,17.72],"ve_rescate6":[18.08,21.34],"ve_rescate7":[21.7,24.85],"ve_evento1":[0.03,4.65],"ve_evento2":[5.01,8.91],"ve_evento3":[9.27,11.86],"ve_evento4":[12.22,15.63],"ve_evento5":[15.99,17.94],"ve_evento6":[18.3,21.85],"ve_evento7":[22.21,24.91],"demonio1":[0.03,3.19],"demonio2":[3.55,6.68],"demonio3":[7.04,10.47],"demonio4":[10.83,13.95],"demonio5":[14.31,17.56],"demonio6":[17.92,20.9],"elige1":[0.03,3.15],"elige2":[3.51,6.24],"elige3":[6.6,9.63],"elige4":[9.99,12.9],"elige5":[13.26,16.43],"elige6":[16.79,19.01],"elige7":[19.37,22.62],"elige8":[22.98,25.03],"nada1":[0.03,2.59],"nada2":[2.95,5.87],"nada3":[6.23,9.24],"nada4":[9.6,11.79],"nada5":[12.15,15.25],"nada6":[15.61,18.47],"nada7":[18.83,20.21],"otea1":[0.03,3.17],"otea2":[3.53,6.42],"otea3":[6.78,9.74],"otea4":[10.1,12.76],"otea5":[13.12,15.6],"otea6":[15.96,19.03],"sale1":[0.03,2.78],"sale2":[3.14,6.65],"sale3":[7.01,9.43],"sale4":[9.79,12.85],"sale5":[13.21,16.13],"sale6":[16.49,19.76],"sale7":[20.12,22.72],"sale8":[23.08,26.84],"noche1":[0.03,2.67],"noche2":[3.03,5.69],"noche3":[6.05,8.68],"noche4":[9.04,12.07],"noche5":[12.43,14.21],"noche6":[14.57,18.03],"ciegas1":[0.03,4.23],"ciegas2":[4.59,7.53],"ciegas3":[7.89,11.7],"ciegas4":[12.06,14.82],"ciegas5":[15.18,18.49],"ciegas6":[18.85,21.93],"ciegas7":[22.29,25.32],"informe_nada1":[0.03,3.52],"informe_nada2":[3.88,5.5],"informe_nada3":[5.86,9.59],"informe_nada4":[9.95,12.81],"informe_nada5":[13.17,15.07],"informe_nada6":[15.43,18.37],"lente1":[0.03,2.94],"lente2":[3.3,5.66],"lente3":[6.02,9.4],"lente4":[9.76,12.45],"lente5":[12.81,15.09]}},exUlt={};   // EX_T[sexo]: tramos de voz por frase («momento»+número); el archivo es voz/expl-<sexo>-<momento>.mp3
const exArch=(sx,k)=>'voz/expl-'+sx+'-'+k+'.mp3';
// una frase del momento k sin repetir hasta agotar todas las de ese momento
function exLinea(k){const sx=exM()?'m':'h',L=(sx==='m'?EX_DICE_M:EX_DICE)[k]||(EX_MAS[sx]||{})[k]||[];if(!L.length)return null;const u=exUlt[sx+k]=exUlt[sx+k]||[];if(u.length>=L.length)u.length=0;let i;do{i=rnd(L.length)}while(u.includes(i));u.push(i);return {k,i,sx,es:L[i][0],en:L[i][1]}}
// la voz de una frase ya elegida (informe de la pelea, binoculares): suena una vez, si esa frase tiene tramo
function exSuena(l){if(turbo||!l||!T.voces||!H.vozTramo)return;const tm=(EX_T[l.sx]||{})[l.k+(l.i+1)];if(tm){try{H.vozTramo(exArch(l.sx,l.k),tm[0],tm[1])}catch(e){}}}
// la dice en el mapa (rótulo abajo a la izquierda). luego = se dijo con el mapa fuera de vista: su reloj empieza cuando el mapa se pinte
function exDice(k,o){if(turbo||!P||!T.niebla||!T.exHabla)return null;const l=exLinea(k);if(!l)return null;o=o||{};MAPA.dice={es:l.es,en:l.en,k,i:l.i,t0:o.luego?0:Date.now()};
 const tm=(EX_T[l.sx]||{})[k+(l.i+1)];MAPA.dice.voz=tm?[exArch(l.sx,k),tm[0],tm[1]]:null;if(tm&&T.voces&&H.precargaVoz){try{H.precargaVoz(exArch(l.sx,k))}catch(e){}}if(!o.luego)exVoz();return l}
// suena la frase pendiente (una sola vez): al decirla, o cuando el mapa por fin queda a la vista
function exVoz(){const d=MAPA.dice;if(!d||!d.voz||!T.voces||!H.vozTramo)return;const v=d.voz;d.voz=null;try{H.vozTramo(v[0],v[1],v[2])}catch(e){}}
// al llegar a una casilla: lo más importante que haya que decir
function exAlLlegar(antes){if(turbo||!T.niebla)return;const al=alcanzables().map(a=>a.n),nuevos=P.mapa.N.filter(x=>x.t!=='jefe'&&x.t!=='ini'&&x.id!==P.pos&&conoce(x)&&!antes.has(x.id)),pr=['elite','rescate','sumin','socorro','evento','combate'];
 if(al.some(x=>x.t==='jefe'))return exDice('demonio',{luego:1});
 if(nuevos.length)return exDice('ve_'+nuevos.sort((a,b)=>pr.indexOf(a.t)-pr.indexOf(b.t))[0].t,{luego:1});
 if(P.miradas>0)return exDice('elige',{luego:1});
 return exDice(esNoche()&&Math.random()<.5?'noche':'nada',{luego:1})}
const exM=()=>!!P&&!!P.expl&&P.expl.sx==='m',exTit=()=>exM()?D('Exploradora','Scout'):D('Explorador','Scout');
function nieblaIni(){if(!P)return;P.expl=P.expl||{nom:'Hollis',rg:'E'};if(!P.expl.sx)P.expl.sx='h';if(P.lentes==null)P.lentes=0;if(P.otear==null)P.otear=1;if(P.miradas==null)P.miradas=0;
 if(P.mapa&&!P.mapa.vis){P.mapa.vis={};if(!P.mapa.sem)P.mapa.sem=rnd(1e9);if(T.niebla)explorar()}}
const conoce=nd=>!T.niebla||!nd||nd.t==='ini'||nd.t==='jefe'||nd.id===P.pos||P.limpios.includes(nd.id)||!!(P.mapa.vis&&P.mapa.vis[nd.id]);
const preNodo=nd=>{if((nd.t==='combate'||nd.t==='rescate')&&!nd.z)nd.z=nombresOlas(nd.t,nd.c)};
function verNodo(nd){if(!nd||conoce(nd))return false;P.mapa.vis[nd.id]=1;preNodo(nd);MAPA.nuevo[nd.id]=Date.now();P.stats.vistas=(P.stats.vistas||0)+1;return true}
function explorar(){if(!P||!P.mapa)return;P.mapa.vis=P.mapa.vis||{};const v=VISTA[(P.expl||{}).rg]||1,n=Math.floor(v)+(Math.random()<v%1?1:0),sig=alcanzables().map(a=>a.n),osc=sig.filter(x=>!conoce(x));
 if(osc.length<=n){osc.forEach(verNodo);P.miradas=0}else P.miradas=n;
 let resto=n-sig.length;if(resto>0){const mas=[];sig.forEach(x=>P.mapa.E.filter(e=>e[0]===x.id).forEach(e=>{const m=nodo(e[1]);if(m&&m.t!=='jefe'&&!sig.includes(m)&&!mas.includes(m))mas.push(m)}));
  resto-=mas.filter(conoce).length;if(resto>0)baraja(mas.filter(m=>!conoce(m))).slice(0,resto).forEach(verNodo)}}
const alOtear=nd=>{const c0=(nodo(P.pos)||{c:0}).c;return !conoce(nd)&&nd.c>c0&&nd.c<=c0+3};
function mirarNodo(id,callado){const nd=nodo(id);if(!nd||conoce(nd)||P.fin)return false;MAPA.sel=null;
 if(MAPA.otea){if(!(P.otear>0)||!alOtear(nd))return false;P.otear--;MAPA.otea=false;verNodo(nd)}
 else{if(!(P.miradas>0)||!alcanzables().some(a=>a.n===nd))return false;P.miradas--;verNodo(nd)}
 if(!callado){exDice('ve_'+nd.t);son(sVuelta);guardar();pintar()}return true}
const nomN=x=>Z_EXTRA[x]&&Z_EXTRA[x].en?D(x,Z_EXTRA[x].en):TR(x);
// lo que los binoculares dejan leer de una casilla de pelea que ya ves
function detNodo(nd){if(!T.niebla||P.limpios.includes(nd.id)||!(nd.t==='combate'||nd.t==='rescate'))return '';const b=P.binos||2;if(b<3)return '';preNodo(nd);
 const todos=nd.z.flat(),num=todos.reduce((t,x)=>t+(ZC[x]&&(ZC[x].cad||ZC[x].cami)?2:1),0);let tx=`${num} ${D('zombis','zombies')}`;
 if(b>=4){const fu=x=>{const c=ZOMBIS.find(z=>z.n===x)||Z_EXTRA[x]||{};return (c.vida||0)+(c.atq||0)*2},u=[...new Set(todos)].sort((p,q)=>fu(q)-fu(p)).slice(0,b>=5?2:1);
  tx+=' · '+u.map(x=>P.visto[x]?esc(nomN(x)):D('algo nuevo','something new')).join(', ')}
 return tx}
function mejoraLente(){if(!(P.lentes>0)||P.binos>=5||P.rac<T.lenteRac)return false;P.lentes--;P.rac-=T.lenteRac;P.binos++;const lx=exLinea('lente');exSuena(lx);if(lx)(P.nota=P.nota||[]).push(`<b>${esc(P.expl.nom)}</b> ${D('prueba los binoculares','tries the binoculars')}: ${D('«'+lx.es+'»','“'+lx.en+'”')}`);son(sVuelta);guardar();pintar();return true}
// llega un Explorador (rescatado o a la puerta): si es mejor que el que tienes, toma los binoculares
function llegaExpl(pesos){const us=P.plantel.map(q=>q.nom).concat([P.expl.nom]),nu={nom:elige(APELLIDOS.filter(a=>!us.includes(a))),rg:pesoAzar(pesos),sx:Math.random()<T.explMujer?'m':'h'};
 if(RG.indexOf(nu.rg)<=RG.indexOf(P.expl.rg))return null;const v=P.expl;P.expl=nu;P.stats.expl=(P.stats.expl||0)+1;if(T.niebla)explorar();
 return [`<b>${esc(nu.nom)}</b>, ${nu.sx==='m'?'exploradora':'explorador'} de rango ${nu.rg}, toma los binoculares: ahora ves ${vistaTx(nu.rg)} casillas por parada. ${esc(v.nom)} se queda cuidando la puerta.`,`<b>${esc(nu.nom)}</b>, a rank ${nu.rg} scout, takes the binoculars: you now see ${vistaTx(nu.rg)} nodes per stop. ${esc(v.nom)} stays to guard the door.`]}
function suministros(){const r=Math.random();let x;
 if(r<.25&&(T.niebla?P.binos+(P.lentes||0)<5:P.binos<3)){if(T.niebla){P.lentes=(P.lentes||0)+1;x=D(`Entre las cajas, un <b>lente mejorado</b> envuelto en un trapo. En la puerta, con ${T.lenteRac} raciones, te mejoran los binoculares.`,`Among the crates, an <b>upgraded lens</b> wrapped in a rag. At the door, for ${T.lenteRac} rations, they will upgrade your binoculars.`)}else{P.binos=3;x=D('Unos <b>binoculares militares</b> en su estuche. Hollis ahora detecta 3 zombis.','A pair of <b>military binoculars</b> in their case. Hollis now spots 3 zombies.')}}
 else if(r<.42){P.inf=Math.max(0,P.inf-2);x=D('Una ampolleta de <b>suero</b> entera. Tu infección baja 2.','An unbroken vial of <b>serum</b>. Your infection drops 2.')}
 else if(r<.6){modal={t:D('SUMINISTROS','SUPPLIES'),img:'e-lanzamiento.jpg',x:D('Una caja sellada. Elige una carta para tu baraja.','A sealed crate. Pick a card for your deck.'),cartas:baraja(PREMIOS.slice()).slice(0,3)};return}
 else{P.rac+=3;x=D('Latas, galletas y café. <b>+3 raciones.</b>','Tins, crackers and coffee. <b>+3 rations.</b>')}
 modal={t:D('SUMINISTROS','SUPPLIES'),img:'e-lanzamiento.jpg',x}}
// EVENTOS CON DECISIÓN: cada uno ofrece salidas con costo; una vez por mapa, alguien propone un trato por la radio (el demonio solo insinúa)
const EVS={
 mochila:{t:['UNA MOCHILA','A PACK'],img:'e-patrulla.jpg',x:['Una mochila colgada de un poste, con el nombre raspado a navaja. Adentro hay comida.','A pack hanging from a post, the name scraped off with a knife. There is food inside.'],
  o:[[['Llevarte la comida','Take the food'],['+2 raciones.','+2 rations.']],[['Buscar al dueño','Look for the owner'],['Gastas una parada. Puede que lo encuentres.','Costs one stop. You may find him.']]]},
 alambre:{t:['ALAMBRE','WIRE'],img:'e-trampa.jpg',x:['El paso está cerrado con alambre de púas viejo, medio enterrado en la arena.','The way is closed with old barbed wire, half buried in the sand.'],
  o:[[['Cruzarlo','Cross it'],['Pierdes 2 de salud.','You lose 2 health.']],[['Rodearlo','Go around'],['Gastas una parada.','Costs one stop.']]]},
 trato:{t:['UNA VOZ EN LA RADIO','A VOICE ON THE RADIO'],img:'e-eclipse.jpg',x:['Entre la estática habla alguien que no es de los tuyos. «Tú tienes de sobra. Yo tengo algo que te hace falta. Cambiemos.»','Through the static speaks someone who is not one of yours. “You have plenty. I have something you need. Let us trade.”'],
  o:[[['Darle una carta','Give him a card'],['Pierdes una carta al azar de tu baraja. Ganas un amuleto.','You lose a random card from your deck. You gain an amulet.']],[['Darle un nombre','Give him a name'],['Un soldado al azar se va con él. Ganas un amuleto y recuperas toda tu salud.','A random soldier goes with him. You gain an amulet and recover all your health.']],[['Apagar la radio','Switch off the radio'],['No pasa nada.','Nothing happens.']]]}};
// ---------- EVENTOS NUEVOS (etapa 70, 18-dic): 22 eventos del «Diseño cerrado de la base nueva», con T.ev30 (solo con ?nueva) ----------
// Cada evento vive en EV2 con su texto, condición, opciones y efecto. No se repiten en la campaña (P.evHechos).
// {s} = un soldado de la salida al azar (o el que pida el evento); {v} = el de la salida con más peleas. Los textos cambian si es mujer (s.sx==='m').
// Los 5 eventos de demonio entran con los pactos (etapa 10). Arte propio: si existe ev-<nombre>.png (o movil/ev-<nombre>.jpg) sustituye al prestado.
const GS=(s,m,f)=>s&&s.sx==='m'?f:m,nmS=s=>`<b>${esc(corto(s.nom))}</b>`;
const evVan=()=>P.van.map(id=>P.plantel.find(q=>q.id===id)).filter(q=>q&&!q.caido&&q.hp>0);
const evFam=(f,no)=>evVan().find(q=>q!==no&&famDe(q.cl)===f),evCl=(c,no)=>evVan().find(q=>q!==no&&q.cl===c);
function evFat(s,t){if(!s)return;if(!T.fatiga){if(t==null)s.hp=Math.min(s.hpMax,s.hp+3);else if(t<0)s.hp=Math.min(s.hpMax,s.hp+2*-t);else if(t>0)s.hp=Math.max(1,s.hp-t);return}s.fat=Math.max(0,t==null?0:(s.fat||0)+3*t);fatPon(s)}
// con la fatiga (o el carácter) apagados, el texto de los eventos dice lo que de verdad pasa
const EV_SIN_F=[[[/su fatiga baja a cero/gi,'se cura 3'],[/su fatiga baja un tramo/gi,'se cura 2'],[/(la salida) baja un tramo de fatiga/gi,'$1 se cura 2'],[/bajan un tramo de fatiga/gi,'se curan 2'],[/suben su fatiga/gi,'pierden 1 de vida'],[/sube su fatiga/gi,'pierde 1 de vida'],[/su fatiga sube/gi,'pierde 1 de vida'],[/la otra mitad, sube\b/gi,'la otra mitad, pierde 1 de vida']],
 [[/their fatigue drops to zero/gi,'they heal 3'],[/fatigue drops to zero/gi,'heals 3'],[/their fatigue drops a level/gi,'they heal 2'],[/fatigue drops a level/gi,'heals 2'],[/their fatigue rises/gi,'they lose 1 health'],[/fatigue rises/gi,'loses 1 health'],[/sortie drops a fatigue level/gi,'sortie heals 2'],[/drop a fatigue level/gi,'heal 2'],[/the other half, it rises/gi,'the other half, they lose 1 health']]];
const EV_SIN_C=[[[/ ?La mitad de las veces trae un carácter malo\./g,'']],[[/ ?Half the time he brings a bad character\./g,'']]];
function evSin(par){if(!Array.isArray(par)||(T.fatiga&&T.caracter))return par;return par.map((t,i)=>{if(typeof t!=='string')return t;const R=[].concat(T.fatiga?[]:EV_SIN_F[i]||[],T.caracter?[]:EV_SIN_C[i]||[]);R.forEach(([re,por])=>{t=t.replace(re,(m,...g)=>{let r=por.replace('$1',g[0]||'');const c=m.replace(/^\s+/,'')[0];return r&&c&&c!==c.toLowerCase()?r[0].toUpperCase()+r.slice(1):r})});return t})}
function evProx(k,v){P.prox=P.prox||{};P.prox[k]=(P.prox[k]||0)+v}
const evFuerte=()=>elige(PQ10.filter(k=>CARTAS[k]&&!ARMA_LEG.includes(k)));
// casillas que quedan a la vista: las siguientes del camino, el camino al jefe, o los caminos ocultos del mapa
function evVer(n){P.mapa.vis=P.mapa.vis||{};const M=P.mapa,vis=new Set([P.pos]),q=[P.pos];let k=0;while(q.length&&k<n){const a=q.shift();for(const e of M.E.filter(e=>e[0]===a&&e[2]!==2)){if(vis.has(e[1]))continue;vis.add(e[1]);q.push(e[1]);const nd=nodo(e[1]);if(nd&&verNodo(nd))k++;if(k>=n)break}}return k}
function evJefe(){P.mapa.vis=P.mapa.vis||{};const M=P.mapa,j=M.N.find(x=>x.t==='jefe');if(!j)return 0;const pa={},q=[P.pos];pa[P.pos]=-1;while(q.length){const a=q.shift();if(a===j.id)break;for(const e of M.E.filter(e=>e[0]===a)){if(pa[e[1]]!=null)continue;pa[e[1]]=a;q.push(e[1])}}
 let k=0,x=pa[j.id]!=null?j.id:null;while(x!=null&&x!==P.pos&&x!==-1){const nd=nodo(x);if(nd&&verNodo(nd))k++;x=pa[x]}return k}
const evHayOcultos=()=>!!(T.ocultos&&P.mapa&&P.mapa.S&&P.mapa.S.some(s=>!s.v));
function evOcultos(){const M=P.mapa;let k=0;if(!M||!M.S)return 0;[...new Set(M.S.filter(s=>!s.v).map(s=>s.a))].forEach(a=>{const nd=nodo(a);if(nd)k+=buscaOcultos(nd,1).length});return k}
const evNuevo=()=>P.plantel.filter(q=>!q.caido&&!STAFF[q.cl]).sort((a,b)=>b.id-a.id)[0];
Object.assign(AMU,{perro:{de:'evento',n:['El perro','The dog'],x:['Los enemigos ocultos y bajo tierra salen siempre en el informe.','Hidden and underground enemies always show up in the report.']}});
const EV2={
 pozo:{t:['EL POZO','THE WELL'],img:'e-patrulla.jpg',a:'ev-pozo',x:()=>['Un pozo con la cuerda todavía húmeda. Abajo se oye agua, y algo que respira.','A well with the rope still wet. Down below you hear water, and something breathing.'],
  o:[{t:['Beber','Drink'],d:['+3 de salud. Puede que algo más.','+3 health. Maybe something else.'],f:()=>{P.salud=Math.min(P.saludMax,P.salud+3);if(Math.random()<1/3&&P.inf<T.infMax-1){P.inf++;return ['El agua está fría y sabe a hierro. <b>+3 de salud.</b> Algo se te queda en la garganta: <b>+1 de infección.</b>','The water is cold and tastes of iron. <b>+3 health.</b> Something stays in your throat: <b>+1 infection.</b>']}return ['El agua está fría y limpia. <b>+3 de salud.</b>','The water is cold and clean. <b>+3 health.</b>']}},
   {t:['Llenar cantimploras','Fill the canteens'],d:['+2 raciones.','+2 rations.'],f:()=>{P.rac+=2;return ['Llenan todas las cantimploras. <b>+2 raciones.</b>','They fill every canteen. <b>+2 rations.</b>']}},
   {t:['Seguir','Move on'],d:['Nada.','Nothing.'],f:()=>['Nadie se asoma. Siguen.','Nobody looks down. You move on.']}]},
 camion:{t:['EL CAMIÓN VOLCADO','THE OVERTURNED TRUCK'],img:'e-lanzamiento.jpg',a:'ev-camion',x:()=>['Un camión de suministros volcado en la cuneta. La lona se mueve.','A supply truck overturned in the ditch. The canvas is moving.'],
  o:[{t:['Abrir la lona','Pull back the canvas'],d:['Pelea corta contra 3 zombis. Al ganar, eliges 1 de 3 cartas.','A short fight against 3 zombies. Win and pick 1 of 3 cards.'],f:()=>'pelea'},
   {t:['Tomar lo que está a la vista','Take what you can see'],d:['+10 de munición al empezar tus 2 próximas peleas.','+10 ammo at the start of your next 2 fights.'],f:()=>{evProx('munN',2);return ['Cajas sueltas de cartuchos, sin tocar la lona. <b>+10 de munición al empezar tus 2 próximas peleas.</b>','Loose boxes of cartridges, without touching the canvas. <b>+10 ammo at the start of your next 2 fights.</b>']}},
   {t:['Dejarlo','Leave it'],d:['Nada.','Nothing.'],f:()=>['La lona se queda quieta cuando se alejan.','The canvas goes still as you walk away.']}]},
 puente:{t:['EL PUENTE','THE BRIDGE'],img:'e-trampa.jpg',a:'ev-puente',x:()=>['El puente aguanta, pero no a todos a la vez.','The bridge holds, but not everyone at once.'],
  o:[{t:['Cruzar de uno en uno','Cross one at a time'],d:['Pierdes una parada.','You lose one stop.'],f:()=>{P.hoy++;return ['Cruzan despacio, uno por uno. <b>Perdiste una parada.</b>','You cross slowly, one by one. <b>One stop lost.</b>']}},
   {t:['Cruzar corriendo','Run across'],d:['Un soldado al azar recibe 2.','A random soldier takes 2.'],f:()=>{const q=elige(evVan());if(!q)return ['Cruzan sin problema.','You make it across.'];q.hp=Math.max(1,q.hp-2);return [`Una tabla cede bajo ${nmS(q)}. <b>Recibe 2.</b>`,`A plank gives way under ${nmS(q)}. <b>Takes 2.</b>`]}},
   {t:c=>[`Que lo apuntale ${esc(corto(c.z.nom))}`,`Have ${esc(corto(c.z.nom))} shore it up`],d:['Sin costo y +1 ración.','No cost and +1 ration.'],req:c=>!!(c.z=evFam('zapador')),f:c=>{P.rac++;return [`${nmS(c.z)} clava dos estacas y el puente deja de crujir. Abajo encuentra una lata. <b>+1 ración.</b>`,`${nmS(c.z)} drives in two stakes and the bridge stops creaking. Underneath there is a tin. <b>+1 ration.</b>`]}}]},
 cocina:{t:['LA COCINA','THE KITCHEN'],img:'fogata-noche.jpg',a:'ev-cocina',x:()=>['Una granja con la mesa puesta para seis. La sopa todavía está tibia.','A farmhouse with the table set for six. The soup is still warm.'],
  o:[{t:['Comer','Eat'],d:['Cada soldado recupera 2.','Each soldier recovers 2.'],f:()=>{vivosP().forEach(q=>q.hp=Math.min(q.hpMax,q.hp+2));return ['Comen sin hablar. Nadie pregunta para quién era. <b>Cada soldado recupera 2.</b>','You eat without talking. Nobody asks who it was for. <b>Each soldier recovers 2.</b>']}},
   {t:['Vaciar la despensa','Empty the pantry'],d:['+3 raciones.','+3 rations.'],f:()=>{P.rac+=3;return ['Latas, pan duro y un frasco de manteca. <b>+3 raciones.</b>','Tins, hard bread and a jar of lard. <b>+3 rations.</b>']}},
   {t:['Revisar el sótano','Check the cellar'],d:['Pierdes una parada. La mitad de las veces hay una carta fuerte.','You lose one stop. Half the time there is a strong card.'],f:()=>{P.hoy++;if(Math.random()<.5){const k=evFuerte();P.mazo.push(k);return [`Detrás de los costales hay un baúl. <b>${D(...CARTAS[k].n)}</b> entra a tu baraja. Perdiste una parada.`,`Behind the sacks there is a trunk. <b>${D(...CARTAS[k].n)}</b> joins your deck. One stop lost.`]}return ['Solo hay agua estancada y un zapato de niño. Perdiste una parada.','Only standing water and a child’s shoe. One stop lost.']}}]},
 placas:{t:['LAS PLACAS','THE DOG TAGS'],img:'fondo-homenaje.png',a:'ev-placas',cond:()=>!P.placas,x:()=>['Una cerca llena de placas de identificación. Todas tienen el nombre raspado.','A fence covered in dog tags. Every name has been scraped off.'],
  o:[{t:['Grabar los nombres de tu pelotón en las lisas','Scratch your platoon’s names into the blank ones'],d:['Pierdes una parada. El resto de la campaña, el primer «Pancho» de cada pelea recupera su nombre solo.','You lose one stop. For the rest of the campaign, the first "Pancho" of each fight gets their name back on their own.'],f:()=>{P.hoy++;P.placas=1;return ['Con la punta de la bayoneta, un nombre por placa. Tardan. Nadie se queja. <b>El primer «Pancho» de cada pelea recuperará su nombre solo.</b>','With the tip of a bayonet, one name per tag. It takes a while. Nobody complains. <b>The first "Pancho" of each fight will get their name back on their own.</b>']}},
   {t:['Seguir','Move on'],d:['Nada.','Nothing.'],f:()=>['Las placas suenan con el viento cuando se alejan.','The tags clink in the wind as you walk away.']}]},
 niebla:{t:['NIEBLA CERRADA','THICK FOG'],img:'e-noche.jpg',a:'ev-niebla',cond:()=>!!T.niebla,x:()=>{const e=esc((P.expl||{nom:'Hollis'}).nom);return [`No se ve ni la punta del fusil. ${e} dice que puede guiar, pero despacio.`,`You cannot see the tip of your rifle. ${e} says they can lead, but slowly.`]},
  o:[{t:['Seguir al explorador','Follow the scout'],d:['Pierdes una parada. Las 2 casillas siguientes quedan a la vista.','You lose one stop. The next 2 spaces become visible.'],f:()=>{P.hoy++;const k=evVer(2);return [`Paso a paso. Perdiste una parada; <b>${k} casillas quedan a la vista.</b>`,`Step by step. One stop lost; <b>${k} spaces are now visible.</b>`]}},
   {t:['Avanzar a ciegas','Push on blind'],d:['Tu próxima pelea es una emboscada.','Your next fight is an ambush.'],f:()=>{P.prox=P.prox||{};P.prox.emb=1;return ['Avanzan a ciegas. Algo los siguió en la niebla. <b>Tu próxima pelea es una emboscada.</b>','You push on blind. Something followed you in the fog. <b>Your next fight is an ambush.</b>']}},
   {t:c=>[`Que guíe ${esc(corto(c.z.nom))}`,`Let ${esc(corto(c.z.nom))} lead`],d:['Sin costo. 2 casillas quedan a la vista.','No cost. 2 spaces become visible.'],req:c=>!!(c.z=evFam('senalero')),f:c=>{const k=evVer(2);return [`${nmS(c.z)} conoce el truco: seguir el cable del teléfono. <b>${k} casillas quedan a la vista.</b>`,`${nmS(c.z)} knows the trick: follow the telephone wire. <b>${k} spaces are now visible.</b>`]}}]},
 deposito:{t:['EL DEPÓSITO','THE AMMO DUMP'],img:'e-oculta-1.jpg',a:'ev-deposito',x:()=>['Un depósito de munición con la puerta entreabierta. Adentro hay una vela encendida.','An ammo dump with the door ajar. Inside, a candle is burning.'],
  o:[{t:['Cargar lo que puedan','Carry what you can'],d:['+20 de munición al empezar la próxima pelea.','+20 ammo at the start of the next fight.'],f:()=>{evProx('muni',20);return ['Llenan los morrales sin mirar la vela. <b>+20 de munición al empezar la próxima pelea.</b>','You fill your packs without looking at the candle. <b>+20 ammo at the start of the next fight.</b>']}},
   {t:c=>[`Que lo vuele ${esc(corto(c.z.nom))}`,`Have ${esc(corto(c.z.nom))} blow it`],d:['En la próxima pelea, la primera oleada llega con 3 de daño.','In the next fight, the first wave arrives with 3 damage.'],req:c=>!!(c.z=evFam('granadero')),f:c=>{evProx('d3',1);return [`${nmS(c.z)} deja la mecha larga. La explosión se oye hasta el búnker. <b>La primera oleada de tu próxima pelea llega con 3 de daño.</b>`,`${nmS(c.z)} leaves a long fuse. The blast is heard all the way to the bunker. <b>The first wave of your next fight arrives with 3 damage.</b>`]}},
   {t:['Apagar la vela y seguir','Snuff the candle and move on'],d:['Nada.','Nothing.'],f:()=>['La vela se vuelve a prender cuando cierran la puerta.','The candle lights itself again as you close the door.']}]},
 carta:{t:['LA CARTA','THE LETTER'],img:'fogata-noche.jpg',a:'ev-carta',ctx:'s',x:c=>[`${nmS(c.s)} lleva días con una carta sin abrir dentro del casco. Hoy te pregunta si debería leerla.`,`${nmS(c.s)} has carried an unopened letter inside ${GS(c.s,'his','her')} helmet for days. Today ${GS(c.s,'he','she')} asks if ${GS(c.s,'he','she')} should read it.`],
  o:[{t:['«Léela»','"Read it"'],d:['La mitad de las veces su fatiga baja a cero y gana +1 de vida máxima. La otra mitad, sube su fatiga.','Half the time their fatigue drops to zero and they gain +1 max health. The other half, their fatigue rises.'],f:c=>{if(Math.random()<.5){evFat(c.s,null);c.s.hpMax++;c.s.hp++;return [`${nmS(c.s)} la lee dos veces y la guarda junto al pecho. <b>Su fatiga baja a cero y gana +1 de vida máxima.</b>`,`${nmS(c.s)} reads it twice and tucks it against ${GS(c.s,'his','her')} chest. <b>Fatigue drops to zero and +1 max health.</b>`]}evFat(c.s,1);return [`${nmS(c.s)} la lee y ya no dice nada en todo el día. <b>Su fatiga sube.</b>`,`${nmS(c.s)} reads it and says nothing for the rest of the day. <b>Fatigue rises.</b>`]}},
   {t:['«Guárdala para cuando salgamos»','"Save it for when we get out"'],d:['+1 de daño en su próxima pelea.','+1 damage in their next fight.'],f:c=>{c.s.evNext=(c.s.evNext||0)+1;return [`${nmS(c.s)} asiente y vuelve a meterla en el casco. <b>+1 de daño en su próxima pelea.</b>`,`${nmS(c.s)} nods and puts it back in the helmet. <b>+1 damage in ${GS(c.s,'his','her')} next fight.</b>`]}}]},
 botas:{t:['LAS BOTAS','THE BOOTS'],img:'e-patrulla.jpg',a:'ev-botas',ctx:'s',pide:s=>(s.fat||0)>0,x:c=>[`Las botas de ${nmS(c.s)} ya no dan más. Junto al camino hay un par casi nuevo, bien acomodado al pie de una cruz.`,`${nmS(c.s)}’s boots are done for. By the road there is an almost new pair, neatly placed at the foot of a cross.`],
  o:[{t:['Tomarlas','Take them'],d:['Su fatiga baja a cero. Tu próxima pelea trae 1 zombi más.','Their fatigue drops to zero. Your next fight brings 1 more zombie.'],f:c=>{evFat(c.s,null);evProx('z',1);return [`Le quedan perfectas. Demasiado perfectas. <b>Su fatiga baja a cero; tu próxima pelea trae 1 zombi más.</b>`,`They fit perfectly. Too perfectly. <b>Fatigue drops to zero; your next fight brings 1 more zombie.</b>`]}},
   {t:['Dejarlas','Leave them'],d:['Nada.','Nothing.'],f:c=>[`${nmS(c.s)} se amarra las suyas con alambre y sigue.`,`${nmS(c.s)} ties ${GS(c.s,'his','her')} own together with wire and keeps going.`]}]},
 apuesta:{t:['LA APUESTA','THE BET'],img:'fogata-noche.jpg',a:'ev-apuesta',ctx:'sv',x:c=>[`${nmS(c.s)} y ${nmS(c.v)} discuten quién ha tumbado más. Quieren que tú lo digas.`,`${nmS(c.s)} and ${nmS(c.v)} argue about who has dropped more. They want you to settle it.`],
  o:[{t:c=>[`Darle la razón a ${esc(corto(c.s.nom))}`,`Side with ${esc(corto(c.s.nom))}`],d:c=>[`${esc(corto(c.s.nom))}: +1 de daño en su próxima pelea. ${esc(corto(c.v.nom))}: sube su fatiga.`,`${esc(corto(c.s.nom))}: +1 damage next fight. ${esc(corto(c.v.nom))}: fatigue rises.`],f:c=>{c.s.evNext=(c.s.evNext||0)+1;evFat(c.v,1);return [`${nmS(c.s)} sonríe toda la tarde. ${nmS(c.v)} no.`,`${nmS(c.s)} grins all afternoon. ${nmS(c.v)} does not.`]}},
   {t:c=>[`Darle la razón a ${esc(corto(c.v.nom))}`,`Side with ${esc(corto(c.v.nom))}`],d:c=>[`${esc(corto(c.v.nom))}: +1 de daño en su próxima pelea. ${esc(corto(c.s.nom))}: sube su fatiga.`,`${esc(corto(c.v.nom))}: +1 damage next fight. ${esc(corto(c.s.nom))}: fatigue rises.`],f:c=>{c.v.evNext=(c.v.evNext||0)+1;evFat(c.s,1);return [`${nmS(c.v)} sonríe toda la tarde. ${nmS(c.s)} no.`,`${nmS(c.v)} grins all afternoon. ${nmS(c.s)} does not.`]}},
   {t:['«Los dos, a limpiar las armas»','"Both of you, clean your weapons"'],d:['+10 de munición al empezar la próxima pelea.','+10 ammo at the start of the next fight.'],f:()=>{evProx('muni',10);return ['Limpian en silencio y encuentran cartuchos sueltos en los morrales. <b>+10 de munición al empezar la próxima pelea.</b>','They clean in silence and find loose cartridges in their packs. <b>+10 ammo at the start of the next fight.</b>']}}]},
 nodormir:{t:['NO PUEDO DORMIR','I CAN’T SLEEP'],img:'e-noche.jpg',a:'ev-nodormir',ctx:'s',x:c=>[`${nmS(c.s)} lleva tres noches sin dormir. Dice que alguien ${GS(c.s,'lo','la')} llama por su nombre desde afuera.`,`${nmS(c.s)} has not slept for three nights. ${GS(c.s,'He','She')} says someone outside keeps calling ${GS(c.s,'his','her')} name.`],
  o:[{t:c=>[`Hacer guardia con ${GS(c.s,'él','ella')}`,`Keep watch with ${GS(c.s,'him','her')}`],d:['Tú pierdes 2 de salud. Su fatiga baja a cero.','You lose 2 health. Their fatigue drops to zero.'],f:c=>{P.salud=Math.max(1,P.salud-2);evFat(c.s,null);return [`Se quedan despiertos juntos. Nadie llama. ${nmS(c.s)} por fin duerme. <b>Pierdes 2 de salud; su fatiga baja a cero.</b>`,`You stay up together. Nobody calls. ${nmS(c.s)} finally sleeps. <b>You lose 2 health; fatigue drops to zero.</b>`]}},
   {t:['Darle tu ración de vino','Give your wine ration'],d:['−2 raciones. Su fatiga baja un tramo.','−2 rations. Their fatigue drops a level.'],req:()=>P.rac>=2,f:c=>{P.rac-=2;evFat(c.s,-1);return [`El vino le calienta las manos. <b>−2 raciones; su fatiga baja un tramo.</b>`,`The wine warms ${GS(c.s,'his','her')} hands. <b>−2 rations; fatigue drops a level.</b>`]}},
   {t:['Ordenarle dormir','Order them to sleep'],d:['La mitad de las veces su fatiga baja un tramo; la otra mitad, sube.','Half the time their fatigue drops a level; the other half, it rises.'],f:c=>{if(Math.random()<.5){evFat(c.s,-1);return [`${nmS(c.s)} obedece y duerme de corrido. <b>Su fatiga baja un tramo.</b>`,`${nmS(c.s)} obeys and sleeps straight through. <b>Fatigue drops a level.</b>`]}evFat(c.s,1);return [`${nmS(c.s)} cierra los ojos toda la noche. No duerme. <b>Su fatiga sube.</b>`,`${nmS(c.s)} keeps ${GS(c.s,'his','her')} eyes shut all night. No sleep. <b>Fatigue rises.</b>`]}}]},
 novato:{t:['EL NOVATO','THE GREENHORN'],img:'e-acorralado.jpg',a:'ev-novato',ctx:'sv',pide:s=>s.rg==='E'||s.rg==='D',x:c=>[`${nmS(c.s)} se quedó ${GS(c.s,'quieto','quieta')} en la última pelea. Te lo dice ${GS(c.s,'él mismo','ella misma')}, sin que nadie le pregunte.`,`${nmS(c.s)} froze in the last fight. ${GS(c.s,'He','She')} tells you so, without anyone asking.`],
  o:[{t:['«A todos nos pasó»','"It happened to all of us"'],d:['Gana 1 pelea de veteranía.','Gains 1 fight of veterancy.'],f:c=>{c.s.pel=(c.s.pel||0)+1;return [`${nmS(c.s)} respira hondo. <b>Gana 1 pelea de veteranía.</b>`,`${nmS(c.s)} takes a deep breath. <b>Gains 1 fight of veterancy.</b>`]}},
   {t:c=>[`Ponerlo junto a ${esc(corto(c.v.nom))}`,`Put them beside ${esc(corto(c.v.nom))}`],d:['El resto de la campaña, los dos hacen +1 de daño cuando están lado a lado.','For the rest of the campaign, both deal +1 damage when side by side.'],f:c=>{c.s.lazo=c.v.id;c.v.lazo=c.s.id;return [`${nmS(c.v)} le pone la mano en el hombro. <b>Lado a lado, los dos hacen +1 de daño.</b>`,`${nmS(c.v)} puts a hand on ${GS(c.s,'his','her')} shoulder. <b>Side by side, both deal +1 damage.</b>`]}},
   {t:['Mandarlo al búnker','Send them to the bunker'],d:['Deja esta salida. Su fatiga baja a cero.','Leaves this sortie. Their fatigue drops to zero.'],req:()=>evVan().length>=2,f:c=>{const j=P.van.indexOf(c.s.id);if(j>=0)P.van.splice(j,1);evFat(c.s,null);return [`${nmS(c.s)} regresa ${GS(c.s,'solo','sola')} al búnker. Nadie le reprocha nada.`,`${nmS(c.s)} walks back to the bunker alone. Nobody blames ${GS(c.s,'him','her')}.`]}}]},
 foto:{t:['LA FOTO','THE PHOTO'],img:'fondo-homenaje.png',a:'ev-foto',ctx:'s',x:c=>[`${nmS(c.s)} te enseña una foto. No se acuerda de quién es la mujer que sale ${GS(c.s,'con él','con ella')}.`,`${nmS(c.s)} shows you a photo. ${GS(c.s,'He','She')} cannot remember who the woman beside ${GS(c.s,'him','her')} is.`],
  o:[{t:['Ayudarle a recordar','Help them remember'],d:c=>[`Pierdes una parada. ${esc(corto(c.s.nom))} ya no puede volverse «Pancho» en esta campaña.`,`You lose one stop. ${esc(corto(c.s.nom))} can no longer become a "Pancho" this campaign.`],f:c=>{P.hoy++;c.s.noPancho=1;return [`Le preguntas por la casa, por la calle, por el perro. Al final dice un nombre y llora. <b>${esc(corto(c.s.nom))} ya no puede volverse «Pancho».</b>`,`You ask about the house, the street, the dog. In the end ${GS(c.s,'he','she')} says a name and cries. <b>${esc(corto(c.s.nom))} can no longer become a "Pancho".</b>`]}},
   {t:['«Ya te acordarás»','"It will come back to you"'],d:['Nada.','Nothing.'],f:c=>[`${nmS(c.s)} guarda la foto boca abajo.`,`${nmS(c.s)} puts the photo away face down.`]},
   {t:c=>[`Que rece con ${GS(c.s,'él','ella')} ${esc(corto(c.z.nom))}`,`Have ${esc(corto(c.z.nom))} pray with ${GS(c.s,'him','her')}`],d:['Su fatiga baja un tramo y gana +1 de vida máxima.','Their fatigue drops a level and they gain +1 max health.'],req:c=>!!(c.z=evCl('capellan',c.s)),f:c=>{evFat(c.s,-1);c.s.hpMax++;c.s.hp++;return [`${nmS(c.z)} reza bajito. ${nmS(c.s)} repite cada palabra. <b>Su fatiga baja un tramo y gana +1 de vida máxima.</b>`,`${nmS(c.z)} prays softly. ${nmS(c.s)} repeats every word. <b>Fatigue drops a level and +1 max health.</b>`]}}]},
 venda:{t:['SANGRE EN LA VENDA','BLOOD ON THE BANDAGE'],img:'fondo-enfermeria.png',a:'ev-venda',ctx:'s',pide:s=>s.hp<s.hpMax,x:c=>[`La herida de ${nmS(c.s)} huele mal.`,`${nmS(c.s)}’s wound smells bad.`],
  o:[{t:['Limpiarla aquí','Clean it here'],d:['−2 raciones. Cura 4.','−2 rations. Heals 4.'],req:()=>P.rac>=2,f:c=>{P.rac-=2;c.s.hp=Math.min(c.s.hpMax,c.s.hp+4);return [`Hierven agua con lo que traen. <b>−2 raciones; ${esc(corto(c.s.nom))} cura 4.</b>`,`You boil water with what you carry. <b>−2 rations; ${esc(corto(c.s.nom))} heals 4.</b>`]}},
   {t:['Aguantar hasta el búnker','Hold out until the bunker'],d:c=>[`${esc(corto(c.s.nom))} empieza su próxima pelea sangrando.`,`${esc(corto(c.s.nom))} starts the next fight bleeding.`],f:c=>{c.s.evSang=1;return [`${nmS(c.s)} aprieta la venda y dice que no es nada. <b>Empezará su próxima pelea sangrando.</b>`,`${nmS(c.s)} tightens the bandage and says it is nothing. <b>${GS(c.s,'He','She')} will start the next fight bleeding.</b>`]}},
   {t:c=>[`Que la vea ${esc(corto(c.z.nom))}`,`Have ${esc(corto(c.z.nom))} look at it`],d:['Cura 3, sin costo.','Heals 3, no cost.'],req:c=>!!(c.z=evFam('camillero',c.s)),f:c=>{c.s.hp=Math.min(c.s.hpMax,c.s.hp+3);return [`${nmS(c.z)} limpia, cose y no dice nada. <b>${esc(corto(c.s.nom))} cura 3.</b>`,`${nmS(c.z)} cleans, stitches and says nothing. <b>${esc(corto(c.s.nom))} heals 3.</b>`]}}]},
 desertor:{t:['EL DESERTOR','THE DESERTER'],img:'e-puerta.jpg',a:'ev-desertor',cond:()=>hayCama(),x:()=>['Un soldado con tu mismo uniforme pide unirse. No quiere decir de qué pelotón viene.','A soldier in your own uniform asks to join. He will not say which platoon he comes from.'],
  o:[{t:['Aceptarlo','Take him in'],d:['Se une con rango oculto. La mitad de las veces trae un carácter malo.','Joins with a hidden rank. Half the time he brings a bad character.'],f:()=>{const r=recluta(PESO_RESCATE),mal=Math.random()<.5,b=T.carBien,d=T.carDoble;if(mal){T.carBien=0;T.carDoble=0}let q;try{q=sold(r.nom,r.cl,r.rg)}finally{T.carBien=b;T.carDoble=d}P.plantel.push(q);if(P.van.filter(i=>vivosP().some(x=>x.id===i)).length<T.salidaMax)P.van.push(q.id);return [`<b>${esc(q.nom)}</b>, ${CL[q.cl].n[0]}, se une al pelotón. Nadie le pregunta más.`,`<b>${esc(q.nom)}</b>, ${CL[q.cl].n[1]}, joins the platoon. Nobody asks him anything else.`]}},
   {t:['Darle comida y que siga','Feed him and send him on'],d:['−2 raciones. Te cuenta lo que vio: 3 casillas a la vista.','−2 rations. He tells you what he saw: 3 spaces become visible.'],req:()=>P.rac>=2,f:()=>{P.rac-=2;const k=evVer(3);return [`Come rápido y habla de lo que hay adelante. <b>−2 raciones; ${k} casillas quedan a la vista.</b>`,`He eats fast and talks about what lies ahead. <b>−2 rations; ${k} spaces are now visible.</b>`]}},
   {t:['Rechazarlo','Turn him away'],d:['Nada.','Nothing.'],f:()=>['Se va sin discutir. Nadie lo ve irse.','He leaves without arguing. Nobody sees him go.']}]},
 frecuencia:{t:['FRECUENCIA EQUIVOCADA','WRONG FREQUENCY'],img:'fondo-radio.png',a:'ev-frecuencia',x:()=>['La radio agarra una voz que dicta coordenadas. Son las de tu búnker.','The radio catches a voice reading out coordinates. They are your bunker’s.'],
  o:[{t:['Seguir escuchando','Keep listening'],d:['El camino hasta el jefe de este mapa queda a la vista.','The way to this map’s boss becomes visible.'],f:()=>{const k=evJefe();return [`La voz sigue dictando, punto por punto, hasta el final. <b>${k} casillas del camino al jefe quedan a la vista.</b>`,`The voice keeps reading, point by point, to the end. <b>${k} spaces on the way to the boss are now visible.</b>`]}},
   {t:['Cambiar de frecuencia','Change the frequency'],d:['Sale música. Los soldados de esta salida bajan un tramo de fatiga.','Music comes on. The soldiers on this sortie drop a fatigue level.'],f:()=>{evVan().forEach(q=>evFat(q,-1));return ['Una orquesta lejana. Alguien silba. <b>Los soldados de la salida bajan un tramo de fatiga.</b>','A distant orchestra. Someone whistles along. <b>Your sortie drops a fatigue level.</b>']}},
   {t:['Apagarla','Switch it off'],d:['Nada.','Nothing.'],f:()=>['El silencio dura más de lo normal.','The silence lasts longer than it should.']}]},
 encargo:{t:['EL ENCARGO','THE PARCEL'],img:'vendedor.jpg',a:'ev-encargo',cond:()=>!P.encargo,x:()=>['Antes de salir, el Intendente te dio un paquete cerrado. «No es para ti. Tú sabrás para quién.» Hoy pesa más.','Before you left, the Quartermaster gave you a sealed parcel. "It is not for you. You will know who it is for." Today it weighs more.'],
  o:[{t:['Abrirlo','Open it'],d:['Una carta fuerte. El Intendente te cobra 1 ración más por todo en este mapa.','A strong card. The Quartermaster charges 1 more ration for everything on this map.'],f:()=>{const k=evFuerte();P.mazo.push(k);P.intMas=mapaN();return [`Adentro: <b>${D(...CARTAS[k].n)}</b>. Va a tu baraja. El Intendente se va a enterar.`,`Inside: <b>${D(...CARTAS[k].n)}</b>. It goes into your deck. The Quartermaster will find out.`]}},
   {t:['Guardarlo','Keep it'],d:['Si lo llevas hasta tu próximo rescate, el Intendente te regala una mejora.','Carry it to your next rescue and the Quartermaster gives you an upgrade.'],f:()=>{P.encargo=1;return ['Lo vuelves a guardar en el morral. Pesa lo mismo que antes.','You put it back in your pack. It weighs what it did before.']}},
   {t:['Tirarlo','Throw it away'],d:['Nada.','Nothing.'],f:()=>['Lo dejas en una zanja. No suena al caer.','You leave it in a ditch. It makes no sound when it lands.']}]},
 lanzamiento:{t:['EL LANZAMIENTO','THE SUPPLY DROP'],img:'e-lanzamiento.jpg',a:'ev-lanzamiento',x:()=>['Un paracaídas enredado en un árbol, con el cajón intacto.','A parachute tangled in a tree, the crate intact.'],
  o:[{t:['Bajarlo con cuidado','Lower it carefully'],d:['Pierdes una parada. 3 cartas boca abajo: te llevas una sin verlas.','You lose one stop. 3 cards face down: take one without looking.'],f:()=>{P.hoy++;return 'ciegas'}},
   {t:['Cortar las cuerdas','Cut the ropes'],d:['El cajón se rompe. +3 raciones.','The crate breaks. +3 rations.'],f:()=>{P.rac+=3;return ['El cajón revienta contra el suelo. Lo que no se rompió es comida. <b>+3 raciones.</b>','The crate bursts on the ground. What did not break is food. <b>+3 rations.</b>']}},
   {t:c=>[`Que lo baje ${esc(corto(c.z.nom))} de un tiro`,`Have ${esc(corto(c.z.nom))} shoot it down`],d:['Sin perder la parada: 3 cartas boca abajo.','Without losing the stop: 3 cards face down.'],req:c=>!!(c.z=evFam('tirador')),f:()=>'ciegas'}]},
 cancion:{t:['LA CANCIÓN','THE SONG'],img:'fondo-radio.png',a:'ev-cancion',x:()=>['La radio toca una canción que todos conocen y nadie sabe de dónde.','The radio plays a song everyone knows and nobody can place.'],
  o:[{t:['Dejarla sonar','Let it play'],d:['Los soldados de esta salida bajan un tramo de fatiga. Tu próxima pelea trae 1 zombi más.','Your sortie drops a fatigue level. Your next fight brings 1 more zombie.'],f:()=>{evVan().forEach(q=>evFat(q,-1));evProx('z',1);return ['Suena completa. Alguien la tararea al final. Algo más también la oyó. <b>La salida baja un tramo de fatiga; tu próxima pelea trae 1 zombi más.</b>','It plays all the way through. Someone hums the last line. Something else heard it too. <b>Your sortie drops a fatigue level; your next fight brings 1 more zombie.</b>']}},
   {t:['Cantarla bajito','Sing it under your breath'],d:['+1 de Mando en la ronda 1 de tu próxima pelea.','+1 Command in round 1 of your next fight.'],f:()=>{evProx('mando',1);return ['Bajito, para que no se oiga lejos. <b>+1 de Mando en la ronda 1 de tu próxima pelea.</b>','Quietly, so it does not carry. <b>+1 Command in round 1 of your next fight.</b>']}},
   {t:['Apagarla','Switch it off'],d:['Nada.','Nothing.'],f:()=>['Nadie dice nada. Todos la siguen oyendo un rato.','Nobody says a word. Everyone keeps hearing it for a while.']}]},
 circo:{t:['EL CIRCO','THE CIRCUS'],img:'e-oculta-2.jpg',a:'ev-circo',cond:()=>evHayOcultos(),x:()=>['Un cartel de circo pegado a un muro. Función esta noche. La fecha es la de hoy.','A circus poster pasted to a wall. Show tonight. The date is today’s.'],
  o:[{t:['Arrancar el cartel','Tear down the poster'],d:['Los caminos ocultos de este mapa quedan a la vista.','This map’s hidden paths become visible.'],f:()=>{const k=evOcultos();return [`Detrás del cartel alguien dibujó un mapa con carbón. <b>${k} caminos ocultos quedan a la vista.</b>`,`Behind the poster someone drew a map in charcoal. <b>${k} hidden paths are now visible.</b>`]}},
   {t:['Seguir','Move on'],d:['Nada.','Nothing.'],f:()=>['Cuando voltean, el cartel ya no está.','When you look back, the poster is gone.']}]},
 perro:{t:['EL PERRO','THE DOG'],img:'e-patrulla.jpg',a:'ev-perro',cond:()=>!amu('perro')&&!(P.legado||[]).some(o=>o.k==='perro')&&P.rac>=1,x:()=>['Un perro flaco los sigue desde hace una hora. No está infectado. Todavía mueve la cola.','A skinny dog has followed you for an hour. It is not infected. It still wags its tail.'],
  o:[{t:['Darle de comer','Feed it'],d:['−1 ración. Ganas el amuleto «El perro»: los enemigos ocultos y bajo tierra salen siempre en el informe.','−1 ration. You gain the amulet "The dog": hidden and underground enemies always show up in the report.'],f:()=>{P.rac--;(P.legado=P.legado||[]).push({k:'perro'});return ['Come de tu mano y ya no se va. <b>Ganas el amuleto «El perro».</b>','It eats from your hand and does not leave again. <b>You gain the amulet "The dog".</b>']}},
   {t:['Espantarlo','Shoo it away'],d:['Nada.','Nothing.'],f:()=>['Se aleja despacio, volteando cada tantos pasos.','It walks off slowly, looking back every few steps.']}]},
 letra:{t:['TU LETRA','YOUR HANDWRITING'],img:'e-oculta-3.jpg',a:'ev-letra',x:()=>['En la pared de una casa, escritos con carbón, están los nombres de tu pelotón. Es tu letra. No recuerdas haber pasado por aquí.','On the wall of a house, written in charcoal, are the names of your platoon. It is your handwriting. You do not remember ever passing through here.'],
  o:[{t:['Agregar el nombre que falta','Add the missing name'],d:c=>[`Tu recluta más nuevo, ${esc(corto(c.z.nom))}, ya no puede volverse «Pancho» en esta campaña.`,`Your newest recruit, ${esc(corto(c.z.nom))}, can no longer become a "Pancho" this campaign.`],req:c=>{c.z=evNuevo();return !!c.z&&!c.z.noPancho},f:c=>{c.z.noPancho=1;return [`Escribes <b>${esc(c.z.nom)}</b> al final de la lista. El carbón no tiembla.`,`You write <b>${esc(c.z.nom)}</b> at the end of the list. The charcoal does not shake.`]}},
   {t:['Leerlos en voz alta','Read them out loud'],d:['Cada soldado de esta salida tiene +1 de vida hasta volver al búnker.','Each soldier on this sortie has +1 health until you return to the bunker.'],f:()=>{evVan().forEach(q=>{if(!q.evHp){q.evHp=1;q.hpMax++;q.hp++}});return ['Cada quien contesta «presente» al oír su nombre. <b>+1 de vida para la salida hasta volver al búnker.</b>','Each one answers "present" at their name. <b>+1 health for the sortie until you return to the bunker.</b>']}},
   {t:['Seguir','Move on'],d:['Nada.','Nothing.'],f:()=>['No miras atrás.','You do not look back.']}]}};
// arte propio de los eventos: si existe el archivo, sustituye al prestado
Object.keys(EV2).forEach(k=>{const E=EV2[k];if(!E.a)return;try{const im=new Image();im.onload=()=>{E.img=artArch(E.a)};im.src=artArch(E.a)}catch(e){}});
const EV_VIEJOS=['mochila','alambre','trato'];
function evCtx(E){const van=evVan(),c={};if(!E.ctx)return c;let L=van.filter(q=>!E.pide||E.pide(q));if(!L.length)return null;c.s=elige(L);
 if(E.ctx.includes('v')){const o=van.filter(q=>q!==c.s).sort((a,b)=>(b.pel||0)-(a.pel||0));if(!o.length)return null;c.v=o[0]}return c}
function evOps(E,c){const r=[];E.o.forEach((o,i)=>{if(!o.req||o.req(c))r.push(i)});return r}
const evTxt=(v,c)=>typeof v==='function'?v(c):v;
function evento2(){P.evHechos=P.evHechos||[];const vale=k=>!P.evHechos.includes(k)&&(k!=='trato'||!P.trato),cand=[],ctx={};
 EV_VIEJOS.filter(vale).forEach(k=>cand.push(k));Object.keys(EV2).filter(vale).forEach(k=>{const E=EV2[k];if(E.cond&&!E.cond())return;const c=evCtx(E);if(c==null)return;if(evOps(E,c).length<2)return;ctx[k]=c;cand.push(k)});
 const k=cand.length?elige(cand):'mochila';P.evHechos.push(k);cta('ev',k);if(!EV2[k])return evento(k);
 const E=EV2[k],c=ctx[k]||{},ops=evOps(E,c);P.ev=k;P.evD={s:c.s&&c.s.id,v:c.v&&c.v.id,ops};evPinta()}
function evCtxDe(){const d=P.evD||{},c={};if(d.s)c.s=P.plantel.find(q=>q.id===d.s);if(d.v)c.v=P.plantel.find(q=>q.id===d.v);return c}
function evPinta(){const k=P.ev,E=EV2[k];if(!E)return;const c=evCtxDe(),ops=(P.evD||{}).ops||[];ops.forEach(i=>{const o=E.o[i];if(o.req)o.req(c)});
 modal={t:D(...E.t),img:E.img,sinOk:1,x:D(...evSin(E.x(c)))+`</p><div class="bot3">${ops.map((oi,j)=>{const o=E.o[oi];return `<button class="opB" data-a="ev" data-i="${j}"><b style="padding-top:.55em">${D(...evTxt(o.t,c))}</b><span>${D(...evSin(evTxt(o.d,c)))}</span></button>`}).join('')}</div><p>`}}
function resolverEv2(i){const k=P.ev,E=EV2[k],d=P.evD||{},oi=(d.ops||[])[i];if(!E||oi==null)return;const o=E.o[oi],c=evCtxDe();if(o.req&&!o.req(c))return;P.ev=null;P.evD=null;cta('evo',k+':'+oi);
 const r=o.f(c);
 if(r==='pelea'){const n=nodo(P.pos);modal=null;prepararPelea(n,'combate',esNoche()||ecl(5));const zs=C.olas[0].flat().slice(0,3);C.olas=[[zs]];C.grupos=C.olas[0];C.todos=zs.map(z=>z.n);C.inf=C.inf.filter(id=>zs.some(z=>z.id===id));C.evCartas=1;son(sVuelta);guardar();pintar();return}
 if(typeof r==='string'&&r.indexOf('pacto:')===0){modal=null;pacOfrece(r.slice(6),E.dem);son(sVuelta);guardar();pintar();return}
 if(r==='pelea:ecos'||r==='pelea:elite'){const n=nodo(P.pos);modal=null;if(r==='pelea:elite'){prepararPelea(n,'elite',esNoche()||ecl(5));C.evFuerte=1}else{prepararPelea(n,'combate',esNoche()||ecl(5));const zs=[zom('Eco',C.noche),zom('Eco',C.noche)];C.olas=[[zs]];C.grupos=C.olas[0];C.todos=zs.map(z=>z.n);C.inf=[];C.evAmu=1}son(sVuelta);guardar();pintar();return}
 if(r==='ciegas'){const L=[];for(let q=0;q<30&&L.length<3;q++){const x=elige(PREMIOS);if(!L.includes(x))L.push(x)}P.evCiega=L;evCiegaPinta(E);son(sVuelta);guardar();pintar();return}
 modal={t:D(...E.t),img:E.img,x:D(...evSin(r))};son(sVuelta);guardar();pintar()}
function evCiegaPinta(E){modal={t:D(...(E?E.t:['EL LANZAMIENTO','THE SUPPLY DROP'])),img:(E||EV2.lanzamiento).img,sinOk:1,evc:1,x:D('Tres cartas boca abajo dentro del cajón. Te llevas una sin verla.','Three cards face down inside the crate. Take one without looking.')+`</p><div class="bot3">${[0,1,2].map(j=>`<button class="opB evc" data-a="evc" data-i="${j}"><i style="background-image:url(dorso.jpg)"></i><b style="padding-top:.35em;text-align:center">?</b></button>`).join('')}</div><p>`}}
function evCiega(i){const L=P.evCiega;if(!L||!L[i])return;const k=L[i];P.evCiega=null;P.mazo.push(k);cta('el',baseDe(k));modal={t:D('TE TOCÓ','YOU GOT'),img:CARTAS[k].img,x:D(`<b>${CARTAS[k].n[0]}</b> entra a tu baraja. Las otras dos eran ${D(...CARTAS[L[(i+1)%3]].n)} y ${D(...CARTAS[L[(i+2)%3]].n)}.`,`<b>${CARTAS[k].n[1]}</b> joins your deck. The other two were ${D(...CARTAS[L[(i+1)%3]].n)} and ${D(...CARTAS[L[(i+2)%3]].n)}.`)};son(sVuelta);guardar();pintar()}
// bonos de los eventos en la pelea: +daño de la próxima pelea y el lazo entre dos soldados que pelean lado a lado
const evD=u=>!u||u.pancho||!u.s?0:(u.s.evAhora||0)+(u.s.lazo&&u.pos!=null&&ADY[u.pos]&&ADY[u.pos].some(q=>enPie().some(x=>x.pos===q&&x.s.id===u.s.lazo&&!x.pancho))?1:0);
// ---------- TRAMPAS BOCA ABAJO (etapa 71, 18-dic): del «Diseño cerrado de la base nueva», con T.trampas (solo con ?nueva) ----------
// Se colocan en tu turno pagando su Mando, quedan boca abajo junto a tu ficha (2 espacios; 3 con un Minador en la mesa) y se disparan
// solas una vez, en el turno enemigo, cuando el enemigo cumple su condición. Con el Reflector vivo no se disparan.
const trMax=()=>(T.trampas||0)+(C&&enPie().some(u=>u.cl==='minador'&&!u.pancho)?1:0);
const trLuz=()=>!!C&&vivos().some(z=>kz(z).luz);
// TRAMPAS DE SOLDADO (v0.99.3): las que piden soldado (obj:'u') guardan a quién se le pusieron en o.u y solo se disparan cuando lo atacan a él.
const trSold=k=>{const c=CARTAS[k];return !!c&&c.t==='trampa'&&c.obj==='u'};
// una trampa de soldado sin dueño (la que pone la brújula rota al empezar) se la queda el primero del frente
function trDueno(o){if(!trSold(o.k))return null;if(o.u==null){const u=enPie().filter(x=>!tendido(x)&&!C.tr.some(q=>q!==o&&q.u===x.s.id)).sort((a,b)=>a.pos-b.pos)[0];if(u)o.u=u.s.id}return o.u}
const trEs=(o,k,u)=>baseDe(o.k)===k&&(!trSold(o.k)||(!!u&&trDueno(o)===u.s.id));
const trDe=u=>(T.trampas&&C&&C.tr&&u?C.tr.filter(o=>trSold(o.k)&&trDueno(o)===u.s.id):[]);
// el dueño ya no está en la mesa (cayó o se fue con relevo): su trampa regresa al descarte
function trLimpia(){if(!C||!C.tr||!C.tr.length)return;C.tr=C.tr.filter(o=>{if(!trSold(o.k)||o.u==null)return true;if(enMesa().some(x=>x.s.id===o.u))return true;C.desc.push(o.k);aviso(D(`${CARTAS[o.k].n[0]} se pierde: el soldado que la llevaba ya no está.`,`${CARTAS[o.k].n[1]} is lost: the soldier carrying it is gone.`));return false})}
function trHay(k,u){return !!(T.trampas&&C&&C.tr&&C.tr.some(o=>trEs(o,k,u)))&&!trLuz()}
function trUsa(k,u){if(!trHay(k,u))return false;const j=C.tr.findIndex(o=>trEs(o,k,u)),o=C.tr[j];o.n=trN(o)-1;if(o.n<=0){C.tr.splice(j,1);C.desc.push(o.k)}cta('tf',k);P.stats.trampas=(P.stats.trampas||0)+1;
 aviso(D(`¡Trampa! ${CARTAS[o.k].n[0]}.${o.n>0?` Le queda${o.n>1?'n':''} ${o.n} disparo${o.n>1?'s':''}.`:''}`,`Trap! ${CARTAS[o.k].n[1]}.${o.n>0?` ${o.n} shot${o.n>1?'s':''} left.`:''}`));if(!turbo){splat('trampas',D('¡TRAMPA!','TRAP!'),'txt');son(sVuelta)}pintar();return true}
const trSen=()=>trUsa('tr_senuelo');
// en el ataque de cada zombi, antes del golpe. Devuelve true si ese ataque ya no ocurre (lo cancela la trampa o el zombi muere)
async function trampaZ(z,obj,cs){const primero=C.atqR!==C.ronda;C.atqR=C.ronda;if(!C.tr||!C.tr.length||trLuz())return false;const k=kz(z);let corta=false;
 for(const o of C.tr.slice()){if(corta||z.hp<=0)break;const b=baseDe(o.k);
  if(b==='tr_cuerda'&&obj&&trEs(o,b,obj)){trUsa(b,obj);z.supr=Math.max(z.supr||0,1);if(!turbo)splat(z.id,D('TROPIEZA','TRIPPED'),'txt');corta=true}
  else if(b==='tr_emb'&&!obj&&cs.length){trUsa(b);C.quien='heroe';await golpe(z,6,'bala');if(!C||fase!=='pelea')return true;C.quien=null;corta=true}
  else if(b==='tr_beng'&&obj&&obj.pos>=3&&(k.infil||k.brecha)&&!(z.prov>0)){trUsa(b);z.marca=1;P.reac[z.n]=1;if(!turbo)fxMarca(z.id);corta=true}
  else if(b==='tr_reac'&&obj&&trEs(o,b,obj)){const u=enPie().filter(u=>u!==obj&&!u.pancho&&!tendido(u)&&CL[u.cl]&&(CL[u.cl].d||0)>0).sort((a,c)=>danoVer(c).d-danoVer(a).d)[0];
   if(u){trUsa(b,obj);const cl=CL[u.cl];C.quien=u;await golpe(z,danoA(u,z,cl.d,cl.tipo),cl.tipo);if(!C||fase!=='pelea')return true;C.quien=null}}}
 return corta||z.hp<=0}
// al empezar el turno enemigo: el nido le tira a la agrupación más numerosa si es de 3 o más
async function trNido(){if(!trHay('tr_nido'))return false;const g=C.grupos.map(g=>g.filter(z=>z.hp>0)).filter(g=>g.length>=3).sort((a,b)=>b.length-a.length)[0];if(!g)return false;
 trUsa('tr_nido');await fxArea('heroe',g,'ametrallador');C.quien='heroe';C.area=1;for(const x of g){await golpe(x,2,'bala');if(!C||fase!=='pelea')return true;if(x.hp>0)x.supr=Math.max(x.supr||0,1)}C.area=0;C.quien=null;return await reviso()}
// al empezar cada ronda: los zombis que acaban de llegar (oleada o llamado). El Zapador infectado desarma tu trampa más vieja; el campo minado les pega 3
async function trNuevos(){trLimpia();C.zVis=C.zVis||{};const L=vivos(),nuevos=L.filter(z=>!C.zVis[z.id]);L.forEach(z=>{C.zVis[z.id]=1});if(C.ronda<=1||!nuevos.length)return false;
 if(nuevos.some(z=>kz(z).zapa)&&C.tr&&C.tr.length){const o=C.tr.shift();C.desc.push(o.k);P.reac['Zapador infectado']=1;aviso(D(`El Zapador infectado encuentra tu ${CARTAS[o.k].n[0]} y la desarma.`,`The infected Sapper finds your ${CARTAS[o.k].n[1]} and disarms it.`));pintar()}
 if(!trHay('tr_minado'))return false;trUsa('tr_minado');C.quien='heroe';C.area=1;for(const z of nuevos){if(z.hp<=0)continue;if(!turbo)fxMina(z);await golpe(z,3,'expl');if(!C||fase!=='pelea')return true}C.area=0;C.quien=null;return await reviso()}
// trinchera falsa: el que iba a quedar herido de gravedad se queda en 1 y cambia de fila con el de atrás
function trFalsa(u){const p={0:3,3:0,2:4,4:2,1:null}[u.pos];if(p==null)return;const v=enPie().find(x=>x.pos===p&&x!==u);if(v)v.pos=u.pos;u.pos=p;aviso(D(`${corto(u.s.nom)} se tira a la trinchera falsa y cambia de fila.`,`${corto(u.s.nom)} dives into the decoy trench and switches rows.`));pintar()}
// última bala: tu arma dispara gratis, con daño doble, al que te pegó
async function trUltima(z){if(!z||z.hp<=0||P.salud>4||!trHay('tr_ultima'))return;trUsa('tr_ultima');const a=ARMA_H[P.heroe||'fusilero']||{d:4};await fxTiro('heroe',[z],'fusil');C.quien='heroe';await golpe(z,2*(a.d||4),'bala');if(C)C.quien=null}
// los espacios junto a tu ficha
function trHtml(){const n=trMax(),L=C.tr||[];return `<div class="cTr ${trLuz()?'luz':''}" data-id="trampas" data-a="trv" title="${D('Trampas','Traps')}">${Array.from({length:n},(_,i)=>`<i class="${L[i]?'on':''}"${L[i]&&CARTAS[L[i].k].rar?` style="border-color:${RZ_C[CARTAS[L[i].k].rar]}"`:''}>${L[i]&&trN(L[i])>1?`<b>${trN(L[i])}</b>`:''}</i>`).join('')}</div>`}
function trZoom(){const L=C.tr||[];return `<h2>${D('TRAMPAS','TRAPS')} · ${L.length}/${trMax()}</h2><p>${D('Están boca abajo: el enemigo no las ve. Cada una se dispara sola, en el turno enemigo, cuando se cumple su condición: la común una vez; las de rareza, varias.','They lie face down: the enemy cannot see them. Each one fires on its own, during the enemy turn, when its condition is met: a common one once; the rarer ones, several times.')}${trLuz()?' <b>'+D('El Reflector está vivo: mientras viva, tus trampas no se disparan.','The Searchlight is alive: while it lives, your traps do not fire.')+'</b>':''}</p>`+
 (L.length?L.map(o=>{const du=trSold(o.k)?C.mesa.find(x=>x.s.id===trDueno(o)):null;return `<p><b>${D(...CARTAS[o.k].n)}</b>${du?' → <b>'+esc(du.pancho?'Pancho':corto(du.s.nom))+'</b>':''}${(CARTAS[o.k].usos||1)>1?' · <b>'+D(`le quedan ${trN(o)} de ${CARTAS[o.k].usos}`,`${trN(o)} of ${CARTAS[o.k].usos} left`)+'</b>':''} · ${D(...CARTAS[o.k].x)}</p>`}).join(''):`<p>${D('No tienes trampas puestas. Juega una carta de trampa para ponerla aquí.','You have no traps set. Play a trap card to set it here.')}</p>`)}
// ---------- DOCTRINAS (base nueva, etapa 9 · 18-dic). Solo con ?nueva (T.doctrinas) ----------
// etiqueta por carta, 25 cartas nuevas, 8 cartas que pagan al quemarlas, botín por familia, Intendente por héroe y mazos por héroe
const DOC_N={fuego:['Fuego','Fire','#d9741f'],emb:['Emboscada','Ambush','#3f7a3a'],fortin:['Fortín','Fort','#8a98a6'],asalto:['Asalto','Assault','#c0392b'],arti:['Artillería','Artillery','#c49a2c']};
const DOC={molotov:'fuego',m2:'fuego',
 marcado:'emb',silencio:'emb',humo:'emb',kar98k:'emb',mosin:'emb',springfield:'emb',bengala:'emb',mira:'emb',trazadora:'emb',
 cubierto:'fortin',firmes:'fortin',sacos:'fortin',alambre:'fortin',bayoneta:'fortin',placas:'fortin',casco:'fortin',cobertura:'fortin',browning:'fortin',bar18:'fortin',mg42:'fortin',
 todos:'asalto',discrecion:'asalto',aliento:'asalto',escopeta:'asalto',ithaca:'asalto',viuda:'asalto',thompson:'asalto',m3:'asalto',hacha:'asalto',cuchillo:'asalto',motosierra:'asalto',katana:'asalto',luger:'asalto',coltm:'asalto',
 granada:'arti',bazuca:'arti',petardos:'arti',boys:'arti',
 combustible:'fuego',soplar:'fuego',reguero:'fuego',humonegro:'fuego',zanja:'fuego',gasolina:'fuego',fosforo:'fuego',
 correccion:'arti',pedirfuego:'arti',doblecarga:'arti',crater:'arti',cargahueca:'arti',barrera:'arti',
 nadievio:'emb',paciencia:'emb',sombra:'emb',gracia:'emb',contragolpe:'fortin',zonabatida:'fortin',relevoguardia:'fortin',atrincherarse:'fortin',
 rematar:'asalto',carguen:'asalto',impetu:'asalto',sincuartel:'asalto'};
const DOCS_NUEVAS=['combustible','soplar','reguero','humonegro','zanja','gasolina','fosforo','correccion','pedirfuego','doblecarga','crater','cargahueca','barrera','nadievio','paciencia','sombra','gracia','contragolpe','zonabatida','relevoguardia','atrincherarse','rematar','carguen','impetu','sincuartel'];
const FAM_DOC={lanzallamas:'fuego',tirador:'emb',senalero:'emb',zapador:'fortin',ametrallador:'fortin',escopetero:'asalto',granadero:'arti'};
const HE_DOC={fusilero:['fortin','asalto'],medico:['fortin'],demoliciones:['fuego','arti'],francotirador:['emb','asalto']};
const FLEX_H={fusilero:['cafe','marcado','cuchillo'],medico:['sulfamida','torniquete','firmes'],demoliciones:['granada','molotov','doblecarga'],francotirador:['marcado','paciencia','humo']};
const QUEMA_X={cafe:['Robas 1 carta.','Draw 1 card.'],sacos:['Tú: Cobertura 1 esta ronda.','You: Cover 1 this round.'],molotov:['Un zombi al azar queda ardiendo 1 ronda.','A random zombie is left burning 1 round.'],
 combustible:['Tu próximo daño de fuego de esta ronda hace +1.','Your next fire damage this round deals +1.'],nadievio:['Un Tirador descubierto se vuelve a ocultar.','A spotted Marksman hides again.'],
 rematar:['El próximo zombi que entre a la mesa recibe 2.','The next zombie to reach the table takes 2.'],impetu:['+10 de munición si ya hubo una baja esta ronda.','+10 ammo if there was already a kill this round.'],
 doblecarga:['La próxima explosión de esta ronda hace +1.','The next explosion this round deals +1.']};
const docDe=k=>{const c=CARTAS[k];if(!c)return null;const b=c.base||k;return DOC[b]||c.doc||null};
const docTx=k=>{const d=docDe(k);return d?D(DOC_N[d][0],DOC_N[d][1]):''};
// mazo inicial: las 3 cartas flexibles salen de las doctrinas del héroe (las de Sánchez son las de MAZO_PQ)
// las 2 trampas con las que empieza cualquier héroe (v0.99.2). Solo si las trampas están prendidas.
const TR_INI=['tr_minado','tr_cuerda'];
function trIniPon(){if(!P||P.trIni||!T.trampas||!Array.isArray(P.mazo))return;TR_INI.forEach(k=>{if(CARTAS[k])P.mazo.push(k)});P.trIni=1}
function mazoHe(id){const m=MAZO_PQ.slice();if(T.trampas)TR_INI.forEach(k=>{if(CARTAS[k])m.push(k)});if(T.fusion)FUS_INI.forEach(k=>{if(CARTAS[k])m.push(k)});if(!T.doctrinas)return m;const f=FLEX_H[id]||FLEX_H.fusilero,base=FLEX_H.fusilero;base.forEach((k,j)=>{const i=m.indexOf(k);if(i>=0)m[i]=f[j]});return m}
function docCambiaHe(de,a){if(!T.doctrinas||!P||!P.mazo||(P.stats&&P.stats.peleas))return;const A=FLEX_H[de]||FLEX_H.fusilero,B=FLEX_H[a]||FLEX_H.fusilero;A.forEach((k,j)=>{const i=P.mazo.indexOf(k);if(i>=0)P.mazo[i]=B[j]})}
// botín 1 de 3: primero cartas de las doctrinas de las familias que llevas (si no llevas ninguna, las de tu héroe)
function docFams(){const s=new Set();(P.van||[]).map(id=>P.plantel.find(x=>x.id===id)).forEach(x=>{if(x&&!x.caido){const d=FAM_DOC[famDe(x.cl)];if(d)s.add(d)}});if(!s.size)(HE_DOC[P.heroe||'fusilero']||[]).forEach(d=>s.add(d));return [...s]}
function docL(k){if(!T.doctrinas)return [k];const ds=docFams(),pool=PREMIOS.filter(q=>ds.includes(docDe(q))),L=[];for(let q=0;q<20&&L.length<2&&pool.length;q++){const o=elige(pool);if(!L.includes(o))L.push(o)}if(!L.length)L.push(k);return L}
function docTienda(){const ds=HE_DOC[P.heroe||'fusilero']||[],pool=PREMIOS.filter(q=>ds.includes(docDe(q)));return pool.length?conRar(elige(pool),'tienda'):null}
// ---------- efectos ----------
const docVivo=k=>C&&C[k]&&C[k].r===C.ronda;
function docPre(z,d,tipo,perf){if(!C)return [d,perf];
 if(tipo==='fuego'){if(z.empapa){d*=2;z.empapa=0;if(!turbo)splat(z.id,'×2','txt')}if(C.quien&&docVivo('combB')){d+=1;C.combB.u=1}}
 if(tipo==='expl'&&C.quien){if(docVivo('doble')){d+=C.doble.v;C.doble.u=1;if(C.doble.s)z.dbS=1}if(docVivo('crat')){C.crat.u=1;z.crat=1}if(C.quien.hueca)perf=1}
 if(C.zonaB&&z.supr>0&&C.quien)d+=1;
 return [d,perf]}
function docPost(z){if(z.hp>0){if(z.dbS)z.supr=Math.max(z.supr||0,1);if(z.crat){z.supr=Math.max(z.supr||0,1);z.noCuela=C.ronda}}z.dbS=0;z.crat=0}
function docMata(){if(!C||!C.quien)return;const ya=C.bajaR===C.ronda;C.bajaR=C.ronda;
 if(C.impetu&&!ya){C.muni+=pagaM(10);if(!turbo)setTimeout(()=>splat('muni','+10','bloq'),150)}
 if(docVivo('sinC')&&C.sinC.n<2){C.sinC.n++;C.mando++;if(!turbo)setTimeout(()=>splat('heroe','+1','txt'),150)}}
function docRev(){if(!C)return;['doble','crat','combB'].forEach(k=>{if(C[k]&&(C[k].u||C[k].r!==C.ronda))C[k]=null})}
function docMuere(z,g){if(!C||!g||!(z.quema>0)||C.reguero!==C.ronda)return;const nx=g.find(x=>x!==z&&x.hp>0&&!(x.quema>0));if(nx){nx.quema=Math.max(nx.quema||0,T.quemaR);if(!turbo)splat(nx.id,D('REGUERO','TRAIL'),'txt')}}
// al empezar tu turno: Pedir fuego y Barrera rodante
async function docInicio(){if(!C)return false;
 if(C.pedir&&C.pedir.r===C.ronda){const pf=C.pedir;C.pedir=null;const g=pf.g.filter(x=>x.hp>0&&vivos().includes(x));if(g.length){const d=enPie().some(u=>famDe(u.cl)==='senalero'&&!u.pancho)?5:3;aviso(D(`¡Llega el fuego pedido! ${d} de explosión a la agrupación.`,`The fire mission lands! ${d} explosion on the cluster.`));if(!turbo)await fxArea('heroe',g,'granadero');C.quien='heroe';C.area=1;for(const x of g){await golpe(x,d,'expl');if(!C||fase!=='pelea')return true}if(C){C.area=0;C.quien=null}if(await reviso())return true}}
 if(C.barr&&C.barr.includes(C.ronda)){C.barr=C.barr.filter(r=>r>C.ronda);if(!C.barr.length)C.barr=null;const g=vivos().filter(x=>!x.tierra);if(g.length){aviso(D('Barrera rodante: 2 de explosión a todos.','Rolling barrage: 2 explosion to everyone.'));if(!turbo)await fxArea('heroe',g,'granadero');C.quien='heroe';C.area=1;for(const x of g){await golpe(x,2,'expl');if(!C||fase!=='pelea')return true}if(C){C.area=0;C.quien=null}if(await reviso())return true}}
 return false}
// zombis que llegan: Zanja de fuego y el «Rematar» quemado
async function docNuevos(){C.zVisD=C.zVisD||{};const L=vivos(),nv=L.filter(z=>!C.zVisD[z.id]);L.forEach(z=>{C.zVisD[z.id]=1});if(C.ronda<=1&&!C.docIni){C.docIni=1;return false}if(!nv.length)return false;
 if(C.zanja)nv.forEach(z=>{z.quema=Math.max(z.quema||0,1);if(!turbo)splat(z.id,D('ARDE','BURNS'),'txt')});
 if(C.remB>0){const z=nv[0];C.remB--;C.quien='heroe';await golpe(z,2,'bala');if(C)C.quien=null;return await reviso()}
 return false}
function docVer(){if(!C)return;C.zVisD=C.zVisD||{};vivos().forEach(z=>{C.zVisD[z.id]=1});C.docIni=1}
function docFin(u){if(u.paciX&&u.usado&&u.paciR!==C.ronda)u.paciX=0;if(u.paciR===C.ronda&&!u.usado){u.paciX=1;u.paciR=0}}
const docD=u=>C&&C.carg===C.ronda&&u.pos<3?2:0;
// al quemarla (solo desde la mano, con el botón QUEMAR)
function docQuema(k){if(!T.doctrinas||!C||!QUEMA_X[k])return;cta('qf',k);
 if(k==='cafe')robar(1);
 else if(k==='sacos'){C.heroCob+=1;if(!turbo)setTimeout(()=>splat('heroe','+1','bloq'),200)}
 else if(k==='molotov'){const z=elige(vivos().filter(x=>!x.tierra&&!(x.quema>0)))||null;if(z){z.quema=Math.max(z.quema||0,1);if(!turbo)splat(z.id,D('ARDE','BURNS'),'txt')}}
 else if(k==='combustible')C.combB={r:C.ronda};
 else if(k==='nadievio'){if(!hayLuz()){const u=enPie().find(u=>famDe(u.cl)==='tirador'&&!u.oculto&&!u.pancho);if(u){u.oculto=true;if(!turbo)splat('u'+u.s.id,D('OCULTO','HIDDEN'),'txt')}}}
 else if(k==='rematar')C.remB=(C.remB||0)+1;
 else if(k==='impetu'){if(C.bajaR===C.ronda){C.muni+=pagaM(10);if(!turbo)setTimeout(()=>splat('muni','+10','bloq'),200)}}
 else if(k==='doblecarga')C.doble={r:C.ronda,v:1,s:0};
 aviso(D('Al quemarla: '+QUEMA_X[k][0],'When burned: '+QUEMA_X[k][1]))}
// jugar una carta de doctrina nueva
async function docJuega(c,k0,key,obj,gasta){const z=obj&&obj.z,u=obj&&obj.u,G=z?(grupoDe(z)||[z]).filter(x=>x.hp>0):[];const paga=()=>{C.mando-=prCosto(c)};
 const fin=t=>{son(sVuelta);pintar();if(t)aviso(t)};
 if(key==='combustible'){if(!z)return;paga();gasta('heroe');G.forEach(x=>{x.quema=x.quema>0?x.quema+2:Math.max(x.quema||0,1)});return fin(D('Combustible: los que ardían arden 2 rondas más; los demás quedan ardiendo.','Fuel: the burning ones burn 2 more rounds; the rest catch fire.'))}
 if(key==='soplar'){const L=vivos().filter(x=>x.quema>0);if(!L.length)return aviso(D('No hay zombis ardiendo.','No zombie is burning.'));paga();gasta('heroe');C.quien='heroe';C.area=1;for(const x of L){if(x.hp<=0)continue;await golpe(x,T.quema+(amu('mechero')?1:0)+(x.qmas||0),'fuego');if(!C||fase!=='pelea')return}C.area=0;C.quien=null;pintar();return void await reviso()}
 if(key==='reguero'){paga();C.reguero=C.ronda;gasta('heroe');return fin(D('Reguero: esta ronda, cuando muere un zombi ardiendo, el fuego salta al siguiente.','Fuel trail: this round, when a burning zombie dies the fire jumps to the next.'))}
 if(key==='humonegro'){paga();C.humoN=1;gasta('heroe');return fin(D('Humo negro: toda la pelea, los zombis ardiendo pegan 1 menos.','Black smoke: all fight long, burning zombies hit 1 less.'))}
 if(key==='zanja'){paga();C.zanja=1;docVer();gasta('heroe');return fin(D('Zanja de fuego: los zombis que lleguen entrarán ardiendo.','Fire ditch: zombies that arrive will come in burning.'))}
 if(key==='gasolina'){if(!z)return;paga();gasta('heroe');G.forEach(x=>{x.empapa=1});return fin(D('Lata de gasolina: el próximo daño de fuego que reciba cada uno se duplica.','Gas can: the next fire damage each of them takes is doubled.'))}
 if(key==='fosforo'){if(!z)return;if(C.muni<c.mun)return faltaMun(c.mun,'heroe');C.muni-=c.mun;gasta('heroe');if(!turbo)await fxArea('heroe',G,'molotov');C.quien='heroe';C.area=1;for(const x of G){if(x.hp<=0)continue;await golpe(x,3,'fuego');if(!C||fase!=='pelea')return;if(x.hp>0)x.quema=Math.max(x.quema||0,3)}C.area=0;C.quien=null;pintar();return void await reviso()}
 if(key==='correccion'){if(!(C.mort||[]).length)return aviso(D('No tienes morteros en el aire.','You have no mortar rounds in the air.'));paga();gasta('heroe');C.morMas=1;await morCae();if(C)C.morMas=0;pintar();return void await reviso()}
 if(key==='pedirfuego'){if(!z)return;paga();gasta('heroe');C.pedir={g:G.slice(),r:C.ronda+1};if(!turbo)G.forEach(x=>fxMarca(x.id));return fin(D('Fuego pedido: al empezar tu próximo turno le cae a esa agrupación.','Fire mission called: it lands on that cluster at the start of your next turn.'))}
 if(key==='doblecarga'){paga();C.doble={r:C.ronda,v:2,s:1};gasta('heroe');return fin(D('Doble carga: tu próxima explosión de esta ronda hace +2 y suprime.','Double charge: your next explosion this round deals +2 and suppresses.'))}
 if(key==='crater'){paga();C.crat={r:C.ronda};gasta('heroe');return fin(D('Cráter: tras tu próxima explosión, los que queden pegan 1 menos y no se cuelan.','Crater: after your next explosion, the survivors hit 1 less and cannot slip through.'))}
 if(key==='cargahueca'){if(!u)return;if(famDe(u.cl)!=='granadero'||u.pancho)return aviso(D('La carga hueca es para un Granadero.','The shaped charge is for a Grenadier.'));if(u.hueca)return aviso(D(`${corto(u.s.nom)} ya la lleva.`,`${corto(u.s.nom)} already has it.`));paga();u.hueca=1;gasta('u'+u.s.id);if(!turbo)setTimeout(()=>splat('u'+u.s.id,D('PERFORA','PIERCES'),'expl'),300);return fin()}
 if(key==='barrera'){paga();C.barr=[C.ronda+1,C.ronda+2];gasta('heroe');return fin(D('Barrera rodante: 2 de explosión a todos al empezar tus dos próximos turnos.','Rolling barrage: 2 explosion to everyone at the start of your next two turns.'))}
 if(key==='nadievio'){if(C.ocuMato!==C.ronda)return aviso(D('Todavía ningún soldado oculto ha matado esta ronda.','No hidden soldier has made a kill this round yet.'));paga();gasta('heroe');robar(2);return fin(D('Nadie los vio: robas 2.','Nobody saw them: you draw 2.'))}
 if(key==='paciencia'){if(!u)return;if(famDe(u.cl)!=='tirador'||u.pancho)return aviso(D('Paciencia es para un Tirador.','Patience is for a Marksman.'));if(u.usado)return aviso(D(`${corto(u.s.nom)} ya disparó esta ronda.`,`${corto(u.s.nom)} already fired this round.`));paga();u.paciR=C.ronda;gasta('u'+u.s.id);return fin(D(`${corto(u.s.nom)} espera: si no dispara esta ronda, su siguiente disparo hace el doble.`,`${corto(u.s.nom)} waits: if he holds fire this round, his next shot deals double.`))}
 if(key==='sombra'){if(!u)return;if(hayLuz())return aviso(D('Con el Reflector vivo nadie se puede esconder.','With the Searchlight alive nobody can hide.'));if(u.oculto)return aviso(D(`${corto(u.s.nom)} ya está oculto.`,`${corto(u.s.nom)} is already hidden.`));paga();u.oculto=true;u.sombra=1;gasta('u'+u.s.id);return fin(D(`${corto(u.s.nom)} se oculta hasta que ataque.`,`${corto(u.s.nom)} hides until he attacks.`))}
 if(key==='gracia'){const L=vivos().filter(x=>x.marca&&!x.ocu&&!x.tierra);if(!L.length)return aviso(D('No hay zombis marcados.','No zombie is marked.'));paga();gasta('heroe');C.quien='heroe';C.area=1;for(const x of L){const m=x.marca;x.marca=0;await golpe(x,3,'bala',1);if(!C||fase!=='pelea')return;if(x.hp>0)x.marca=m}C.area=0;C.quien=null;pintar();return void await reviso()}
 if(key==='contragolpe'){if(!z)return;const b=Math.min(6,enPie().filter(x=>x.pos<3&&!tendido(x)).reduce((a,x)=>a+blindDe(x),0));if(!b)return aviso(D('Tu frente no tiene Blindaje.','Your front has no Armor.'));paga();gasta('heroe');C.quien='heroe';C.area=1;for(const x of G){if(x.hp<=0)continue;await golpe(x,b,'bala');if(!C||fase!=='pelea')return}C.area=0;C.quien=null;pintar();return void await reviso()}
 if(key==='zonabatida'){paga();C.zonaB=1;gasta('heroe');return fin(D('Zona batida: toda la pelea, los suprimidos reciben +1 de cada ataque.','Beaten zone: all fight long, suppressed zombies take +1 from every attack.'))}
 if(key==='relevoguardia'){if(!u)return;const p={0:3,2:4}[u.pos];if(p==null)return aviso(D('Elige a un soldado de un costado del frente.','Pick a soldier on a flank of the front.'));const v=enMesa().find(x=>x.pos===p&&x!==u);if(!v)return aviso(D('No hay nadie detrás para relevarlo.','There is nobody behind to relieve him.'));
  paga();const a=u.pos;u.pos=p;v.pos=a;v.blind+=u.blind;u.blind=0;[u,v].forEach(x=>{x.seMovio=1;x.sost=0;x.ultAt=-9});gustoPos(u,v);sacosZap();gasta('u'+v.s.id);son(sDesliz);pintar();return aviso(D(`${corto(v.s.nom)} releva a ${corto(u.s.nom)} y toma su Blindaje.`,`${corto(v.s.nom)} relieves ${corto(u.s.nom)} and takes his Armor.`))}
 if(key==='atrincherarse'){paga();C.atrin=C.ronda;gasta('heroe');return fin(D('Atrincherados: el Blindaje no se pierde al final de esta ronda.','Dug in: Armor is not lost at the end of this round.'))}
 if(key==='rematar'){if(!z)return;if(z.hp>3)return aviso(D('Solo a un zombi con 3 o menos de vida.','Only a zombie with 3 or less health.'));const s=enPie().filter(x=>!x.pancho&&!tendido(x)&&!esCur(x)&&alcanza(x)&&llega(x,z)&&!noAtaca(x,z)).sort((a,b)=>(b.usado?1:0)-(a.usado?1:0)||(CL[b.cl].d||0)-(CL[a.cl].d||0))[0];
  if(!s)return aviso(D('Ningún soldado le llega.','No soldier can reach it.'));paga();gasta('u'+s.s.id);const ya=s.usado;s.usado=false;await atacar(s,z,false,true);if(C&&fase==='pelea'&&ya)s.usado=true;return}
 if(key==='carguen'){paga();C.carg=C.ronda;gasta('heroe');return fin(D('¡Carguen! El frente hace +2 esta ronda y nadie se resguarda.','Charge! The front deals +2 this round and nobody takes cover.'))}
 if(key==='impetu'){paga();C.impetu=1;gasta('heroe');return fin(D('Ímpetu: la primera baja de cada ronda te da +10 de munición.','Momentum: the first kill each round gives you +10 ammo.'))}
 if(key==='sincuartel'){paga();C.sinC={r:C.ronda,n:0};gasta('heroe');return fin(D('Sin cuartel: esta ronda cada baja te devuelve 1 de Mando (máximo 2).','No quarter: this round each kill gives you back 1 Command (max 2).'))}}
// el bot: jugadas sencillas para medir
async function docBot(f){if(!T.doctrinas||!C||fase!=='pelea')return;const vale=()=>C&&fase==='pelea'&&vivos().length>0;
 const idx=k=>C.mano.findIndex(x=>baseDe(x)===k),ok=k=>{const i=idx(k);return i>=0&&C.mando>=prCostoVer(CARTAS[C.mano[i]])},
  vis=()=>vivos().filter(z=>!z.ocu&&!z.tierra&&!trasBarr(z)),gg=()=>C.grupos.map(g=>g.filter(z=>z.hp>0&&!z.ocu&&!z.tierra)).filter(g=>g.length).sort((a,b)=>b.length-a.length)[0],
  juega=async(k,o)=>{if(!vale()||!ok(k))return;await jugarCarta(idx(k),o)};
 if(f===0){
  for(const k of ['impetu','humonegro','zonabatida'])if(!C[{impetu:'impetu',humonegro:'humoN',zonabatida:'zonaB'}[k]])await juega(k);
  if(vale()&&C.ronda<=2&&C.ola<C.olas.length)await juega('zanja');
  if(vale()&&vivos().length>=3)await juega('sincuartel');
  if(vale()&&enPie().filter(u=>u.pos<3&&!tendido(u)).length>=2)await juega('carguen');
  if(!vale())return;if(enPie().some(u=>famDe(u.cl)==='granadero'&&!u.usado)){await juega('doblecarga');await juega('crater')}
  if(!vale())return;{const u=enPie().find(u=>famDe(u.cl)==='granadero'&&!u.hueca&&!u.pancho);if(vale()&&u)await juega('cargahueca',{u})}
  if(vale()&&(C.mort||[]).length)await juega('correccion');
  if(!vale())return;{const g=gg();if(vale()&&g&&g.length>=2){if(g.some(z=>z.quema>0))await juega('combustible',{z:g[0]});else await juega('gasolina',{z:g[0]})}}
  if(!vale())return;{const g=gg();if(vale()&&g&&g.length>=2&&C.muni>=20)await juega('fosforo',{z:g[0]})}
  if(!vale())return;{const g=gg();if(vale()&&g&&g.length>=2)await juega('pedirfuego',{z:g[0]})}
  if(vale()&&vivos().length>=4)await juega('barrera');
  if(!vale())return;{const u=enPie().find(u=>!u.oculto&&!u.pancho&&!tendido(u)&&u.pos<3);if(vale()&&u&&!hayLuz())await juega('sombra',{u})}
  return}
 if(!vale())return;if(vivos().filter(z=>z.quema>0).length>=2){await juega('reguero');await juega('soplar')}
 if(vale()&&vivos().some(z=>z.marca))await juega('gracia');
 if(vale()&&C.ocuMato===C.ronda)await juega('nadievio');
 if(!vale())return;{const z=vis().filter(z=>z.hp<=3).sort((a,b)=>a.hp-b.hp)[0];if(vale()&&z)await juega('rematar',{z})}
 if(!vale())return;{const b=enPie().filter(x=>x.pos<3&&!tendido(x)).reduce((a,x)=>a+blindDe(x),0),g=gg();if(vale()&&b>=3&&g)await juega('contragolpe',{z:g[0]})}
 if(vale()&&vivos().length>=5)await juega('atrincherarse')}

// ---------- PACTOS CON DEMONIOS (base nueva, etapa 10 · 18-dic). Solo con ?nueva (T.pactos) ----------
// Un pacto ocupa el lugar de la mejora (la variante vive en CARTAS como 'base+pac_<pacto>'). Máximo 3 en la baraja.
// El precio se lee completo en la carta. Solo los ofrecen los demonios: la radio, las guaridas de los demonios menores y 5 eventos.
const PAC_K=['hambrienta','sinnombre','prestada','eco','ceniza','susurro'];
const PAC_DEM={mammon:{n:['Mammon','Mammon'],img:'z-hurtador.jpg',i:'M',f:['Cargas tanto. Déjame guardarte un poco.','You carry so much. Let me hold a little of it.']},
 notario:{n:['El Notario','The Notary'],img:artArch('z-notario'),i:'N',f:['Aquí todo está firmado ya. Solo me falta tu mano.','Everything here is already signed. I only need your hand.']},
 legion:{n:['Legión','Legion'],img:'z-espejo.jpg',i:'L',f:['Esto ya lo hicimos, tú y yo. Antes eras más valiente.','We have done this before, you and I. You were braver then.']},
 abaddon:{n:['Abaddon','Abaddon'],img:'z-anomalia.jpg',i:'A',f:['Todo fuego necesita a alguien que se le acerque.','Every fire needs someone to stand close to it.']},
 azazel:{n:['Azazel','Azazel'],img:'z-acechador.jpg',i:'Z',f:['Te diré dónde están. Yo siempre sé dónde está cada quien.','I will tell you where they are. I always know where everyone is.']}};
const PAC={hambrienta:{n:['Hambrienta','Hungry'],dem:'mammon',sirve:['armas','weapons'],da:['+50 % de daño.','+50% damage.'],cobra:['cada uso te quita 1 de salud.','every use costs you 1 health.']},
 sinnombre:{n:['Sin nombre','Nameless'],dem:'notario',sirve:['órdenes','orders'],da:['cuesta 0 de Mando.','costs 0 Command.'],cobra:['al jugarla, un soldado al azar de la mesa es «Pancho» hasta tu siguiente turno.','when played, a random soldier on the table becomes "Pancho" until your next turn.']},
 prestada:{n:['Prestada','Borrowed'],dem:'notario',sirve:['cualquier carta','any card'],da:['su efecto ocurre dos veces.','its effect happens twice.'],cobra:['solo se puede jugar una vez por pelea.','it can only be played once per fight.']},
 eco:{n:['Eco','Echo'],dem:'legion',sirve:['cualquier carta','any card'],da:['la primera vez de cada ronda que la juegas, vuelve a tu mano.','the first time you play it each round, it comes back to your hand.'],cobra:['si la jugaste en la pelea, +1 de infección al terminar.','if you played it in the fight, +1 infection when it ends.']},
 ceniza:{n:['Ceniza','Ash'],dem:'abaddon',sirve:['cartas de área','area cards'],da:['+2 de daño a cada enemigo.','+2 damage to each enemy.'],cobra:['cada soldado de tu frente recibe 1.','each soldier on your front takes 1.']},
 susurro:{n:['Susurro','Whisper'],dem:'azazel',sirve:['cualquier carta','any card'],da:['al jugarla robas 2.','when played you draw 2.'],cobra:['esta ronda tus soldados frenan a un zombi menos.','this round your soldiers hold one zombie less.']}};
// qué cartas admiten cada pacto
const PAC_AREA=['granada','molotov','petardos','barrera','fosforo','combustible','gasolina','contragolpe','pedirfuego'];
function pacOk(k,p){const c=CARTAS[k];if(!c||c.mej||c.pac||c.menor||c.t==='trampa'||c.t==='mun'||c.t==='mejora'||c.t==='acc')return false;const b=c.base||k;
 if(p==='hambrienta')return c.t==='arma'&&(c.d||0)>0;
 if(p==='sinnombre')return c.t==='orden'&&(c.m||0)>=1;
 if(p==='ceniza')return !!c.area||PAC_AREA.includes(b);
 if(p==='prestada')return !c.gasta&&b!=='nadievio';
 if(p==='eco')return !c.gasta;
 return true}
const pacN=()=>(P&&P.mazo||[]).filter(k=>CARTAS[k]&&CARTAS[k].pac).length;
function pacGen(k,p,re){const b=CARTAS[k].base||k,c=CARTAS[b],K=b+'+pac_'+p;if(CARTAS[K]&&!re)return K;const A=PAC[p],ex={};
 if(p==='hambrienta')ex.d=Math.ceil((c.d||0)*1.5);if(p==='sinnombre')ex.m=0;
 CARTAS[K]=Object.assign({},c,ex,{base:b,mej:'pac_'+p,pac:p,n:[c.n[0]+' ✠',c.n[1]+' ✠'],x:[c.x[0]+` <b>Pacto · ${A.n[0]}:</b> ${A.da[0]} <b>Precio:</b> ${A.cobra[0]}`,c.x[1]+` <b>Pact · ${A.n[1]}:</b> ${A.da[1]} <b>Price:</b> ${A.cobra[1]}`]});return K}
function pacAsegura(){if(!P||!P.mazo)return;P.mazo.forEach(k=>{if(!CARTAS[k]){const m=/^(.+)\+pac_(\w+)$/.exec(k);if(m&&CARTAS[m[1]])pacGen(m[1],m[2])}})}
// la oferta: 1 de 3 cartas tuyas, o rechazarla
function pacOfrece(p,dem){if(!T.pactos||!PAC[p])return;dem=dem||PAC[p].dem;const D0=PAC_DEM[dem]||PAC_DEM.mammon,A=PAC[p];cta('po',p);pacVoz(dem);
 const idx=[];P.mazo.forEach((k,i)=>{if(pacOk(k,p)&&!idx.some(j=>P.mazo[j]===k))idx.push(i)});const is=baraja(idx).slice(0,3);
 const pre=`<i style="display:block;font-style:normal;color:#e9b48a;margin-bottom:.4em">«${D(...D0.f)}»</i>`+D(`<b>Pacto «${A.n[0]}»</b> (para ${A.sirve[0]}). <b>Da:</b> ${A.da[0]} <b>Cobra:</b> ${A.cobra[0]}`,`<b>"${A.n[1]}" pact</b> (for ${A.sirve[1]}). <b>Gives:</b> ${A.da[1]} <b>Costs:</b> ${A.cobra[1]}`);
 if(pacN()>=3||!is.length){modal={t:D(...D0.n).toUpperCase(),img:D0.img,x:pre+'<br>'+(pacN()>=3?D('Ya cargas 3 pactos. No te cabe otro.','You already carry 3 pacts. There is no room for another.'):D('No tienes ninguna carta que le sirva.','You have no card it can use.'))};return}
 P.pacOf={p,dem,is};
 modal={t:D(...D0.n).toUpperCase(),img:D0.img,sinOk:1,pac:1,x:pre+`</p><div class="bot3">${is.map((j,q)=>{const c=CARTAS[P.mazo[j]];return `<button class="opB" data-a="pac" data-i="${q}"><i style="background-image:url(${c.img})"></i><small>${D('PACTO EN','PACT ON')}</small><b>${D(...c.n)}</b><span>${D(...c.x)}</span></button>`}).join('')}</div><div class="ops"><button class="chico" data-a="pac" data-i="-1">${D('RECHAZARLO','REFUSE IT')}</button></div><p>`}}
function pacElige(q){const o=P.pacOf;if(!o)return;P.pacOf=null;const D0=PAC_DEM[o.dem]||PAC_DEM.mammon,A=PAC[o.p];
 if(q<0||o.is[q]==null){cta('pr',o.p);modal={t:D(...D0.n).toUpperCase(),img:D0.img,x:D('Le dices que no. Se ríe, como si ya supiera que vas a volver.','You tell him no. He laughs, as if he already knew you would be back.')};son(sVuelta);guardar();pintar();return}
 const j=o.is[q],k=P.mazo[j];if(!k||!pacOk(k,o.p)){modal=null;pintar();return}const nk=pacGen(k,o.p);P.mazo[j]=nk;cta('pa',o.p);
 modal={t:D(...D0.n).toUpperCase(),img:CARTAS[nk].img,x:D(`<b>${CARTAS[nk].n[0]}</b> lleva ahora el pacto «${A.n[0]}». <b>Da:</b> ${A.da[0]} <b>Cobra:</b> ${A.cobra[0]}`,`<b>${CARTAS[nk].n[1]}</b> now carries the "${A.n[1]}" pact. <b>Gives:</b> ${A.da[1]} <b>Costs:</b> ${A.cobra[1]}`)};son(sVuelta);guardar();pintar()}
// jugar una carta con pacto: el premio y el precio
async function pacJuega(i,obj,k,c){const p=c.pac;C.prest=C.prest||{};
 if(p==='prestada'&&C.prest[k])return aviso(D('Prestada: ya la usaste en esta pelea.','Borrowed: you already used it this fight.'));
 const n0=C.mano.filter(x=>x===k).length,m0=C.mando,mu0=C.muni;C.pacAct=p==='ceniza'?1:0;
 try{await jugarCarta0(i,obj)}finally{if(C)C.pacAct=0}
 const jugo=!C||C.mano.filter(x=>x===k).length<n0;if(!jugo)return;cta('pj',p);
 if(p==='hambrienta'){P.salud=Math.max(1,P.salud-1);if(!turbo&&C)splat('heroe','−1','txt');if(C)aviso(D('La carta Hambrienta cobra: −1 de salud.','The Hungry card takes its due: −1 health.'))}
 if(!C||fase!=='pelea')return;
 if(p==='sinnombre'){const u=elige(enPie().filter(x=>!x.pancho&&!tendido(x)));if(u){u.pancho=true;(C.pacPancho=C.pacPancho||[]).push(u.s.id);aviso(D(`Sin nombre: ${corto(u.s.nom)} es «Pancho» hasta tu siguiente turno.`,`Nameless: ${corto(u.s.nom)} is "Pancho" until your next turn.`));if(!turbo)splat('u'+u.s.id,'PANCHO','txt')}}
 if(p==='susurro'){robar(2);C.susR=C.ronda;aviso(D('Susurro: robas 2. Esta ronda tus soldados frenan a uno menos.','Whisper: you draw 2. This round your soldiers hold one less.'))}
 if(p==='ceniza'){for(const u of enPie().filter(x=>x.pos<3&&!tendido(x))){u.s.hp-=1;herSuma(u.s,1);if(!turbo)splat('u'+u.s.id,'−1','txt');if(u.s.hp<=0){const gr=puedeGrave(u);if(gr)tumba(u);else{cta('cc',u.pancho?'pancho':u.cl);caer(u)}}}pintar();if(await reviso())return}
 if(p==='eco'){C.ecoUso=1;C.ecoR=C.ecoR||{};if(C.ecoR[k]!==C.ronda){C.ecoR[k]=C.ronda;const j=C.desc.lastIndexOf(k);if(j>=0){C.desc.splice(j,1);C.mano.push(k);aviso(D('Eco: la carta vuelve a tu mano.','Echo: the card comes back to your hand.'))}}}
 if(p==='prestada'){C.prest[k]=1;const b=c.base||k;let o2=obj;
  if(obj&&obj.z&&obj.z.hp<=0){const g=(grupoDe(obj.z)||[]).filter(x=>x.hp>0&&!x.ocu&&!x.tierra);const z2=g[0]||vivos().filter(x=>!x.ocu&&!x.tierra&&!trasBarr(x))[0];o2=z2?Object.assign({},obj,{z:z2}):null}
  if(obj&&obj.z&&!o2)return;if(!vivos().length)return;
  if(C.mando<m0)C.mando+=Math.min(m0-C.mando,c.m||0);if(C.muni<mu0)C.muni+=Math.min(mu0-C.muni,c.mun||0);
  C.mano.push(b);const ix=C.mano.length-1;aviso(D('Prestada: el efecto ocurre otra vez.','Borrowed: the effect happens again.'));await jugarCarta0(ix,o2||undefined);
  if(!C)return;const h=C.mano.lastIndexOf(b);if(h===ix&&C.mano[h]===b)C.mano.splice(h,1);else{const d=C.desc.lastIndexOf(b);if(d>=0)C.desc.splice(d,1)}}}
function pacRonda(){if(!C||!C.pacPancho)return;C.mesa.forEach(u=>{if(C.pacPancho.includes(u.s.id))u.pancho=false});C.pacPancho=null}
function pacEmpieza(){if(!T.pactos||!C)return;if(P.monedaP){P.monedaP=0;const u=elige(C.cola.filter(x=>!x.pancho));if(u){u.pancho=true;aviso(D(`La moneda: ${corto(u.s.nom)} empieza la pelea como «Pancho».`,`The coin: ${corto(u.s.nom)} starts the fight as "Pancho".`))}}if(P.cuelaProx){P.cuelaProx=0;C.cuelaEv=1}}
const pacCuela=()=>!!(C&&C.cuelaEv&&C.ronda===1&&!C.cuelaH&&(C.cuelaH=1));
// romper un pacto: el Capellán, en el búnker, por 3 raciones
const capellanVivo=()=>!!P&&P.plantel.some(s=>!s.caido&&s.cl==='capellan');
// ---------- los 5 eventos de demonio ----------
const DEM_PAC=k=>({dem:k});
Object.assign(EV2,{
 espejo:{t:['EL ESPEJO EN EL BARRO','THE MIRROR IN THE MUD'],img:'z-espejo.jpg',a:'ev-espejo',dem:'legion',cond:()=>!!T.pactos,x:()=>['Un espejo de cuerpo entero, de pie en medio del lodo, sin una mancha. Tu reflejo tarda un momento en imitarte.','A full-length mirror standing in the middle of the mud, without a speck on it. Your reflection takes a moment to copy you.'],
  o:[{t:['Mirarte','Look at yourself'],d:['Pacto «Eco» en 1 de 3 cartas tuyas.','"Echo" pact on 1 of 3 of your cards.'],f:()=>'pacto:eco'},
   {t:['Romperlo','Break it'],d:['Pelea contra 2 Ecos; al ganar, un amuleto.','Fight 2 Echoes; win and you get an amulet.'],f:()=>'pelea:ecos'},
   {t:['Rodearlo','Go around it'],d:['Pierdes una parada.','You lose a stop.'],f:()=>{P.hoy++;return ['Le das la vuelta largo. Cuando miras atrás, el espejo ya no está.','You give it a wide berth. When you look back, the mirror is gone.']}}]},
 contrato:{t:['EL CONTRATO','THE CONTRACT'],img:artArch('z-notario'),a:'ev-contrato',dem:'notario',cond:()=>!!T.pactos,x:()=>['Sobre un escritorio, en mitad del camino, hay un contrato con tu firma. Tú no has firmado nada.','On a desk in the middle of the road lies a contract with your signature. You have signed nothing.'],
  o:[{t:['Leer la letra chica','Read the small print'],d:['Pacto «Prestada» en 1 de 3 cartas.','"Borrowed" pact on 1 of 3 cards.'],f:()=>'pacto:prestada'},
   {t:['Firmar la otra hoja','Sign the other page'],d:['Pacto «Sin nombre» en 1 de 3 órdenes.','"Nameless" pact on 1 of 3 orders.'],f:()=>'pacto:sinnombre'},
   {t:['Quemarlo','Burn it'],d:['El próximo élite llega con un afijo más.','The next elite arrives with one more affix.'],f:()=>{P.eliteAf=1;return ['El papel no arde a la primera. Cuando por fin prende, huele a algo que ya conoces. <b>El próximo élite llega con un afijo más.</b>','The paper will not catch at first. When it finally does, it smells of something you know. <b>The next elite arrives with one more affix.</b>']}}]},
 moneda:{t:['LA MONEDA','THE COIN'],img:'amu-moneda.jpg',a:'ev-moneda',dem:'mammon',ctx:'s',cond:()=>!!T.pactos,x:c=>['Una moneda de oro en el centro del camino. Cada soldado jura que es suya.','A gold coin in the middle of the road. Every soldier swears it is his.'],
  o:[{t:['Tomarla tú','Take it yourself'],d:['+5 raciones. Un soldado al azar empieza la próxima pelea como «Pancho».','+5 rations. A random soldier starts the next fight as "Pancho".'],f:()=>{P.rac+=5;P.monedaP=1;return ['Pesa más de lo que debería. <b>+5 raciones.</b> Alguien de la salida ya no recuerda bien su nombre.','It weighs more than it should. <b>+5 rations.</b> Someone on the sortie no longer quite remembers his name.']}},
   {t:c=>[`Dársela a ${esc(corto(c.s.nom))}`,`Give it to ${esc(corto(c.s.nom))}`],d:c=>[`${esc(corto(c.s.nom))}: +2 de daño en la próxima pelea y sube su fatiga.`,`${esc(corto(c.s.nom))}: +2 damage next fight and their fatigue rises.`],f:c=>{c.s.evNext=(c.s.evNext||0)+2;evFat(c.s,1);return [`${nmS(c.s)} la aprieta en el puño y no la suelta en toda la noche. <b>+2 de daño en su próxima pelea; sube su fatiga.</b>`,`${nmS(c.s)} grips it and does not let go all night. <b>+2 damage next fight; fatigue rises.</b>`]}},
   {t:['Enterrarla','Bury it'],d:['Nada.','Nothing.'],f:()=>['La entierran hondo. Nadie dice nada en el resto del día.','They bury it deep. Nobody says a word for the rest of the day.']}]},
 detras:{t:['EL QUE CAMINA DETRÁS','THE ONE WHO WALKS BEHIND'],img:'z-acechador.jpg',a:'ev-detras',dem:'azazel',cond:()=>!!T.pactos,x:()=>['Tu explorador cuenta las huellas. Hay un par de más. Vienen con ustedes desde la playa.','Your scout counts the tracks. There is one pair too many. It has been with you since the beach.'],
  o:[{t:['Tenderle una emboscada','Set an ambush'],d:['Pierdes una parada. Pelea de élite; al ganar, una carta fuerte.','You lose a stop. Elite fight; win and you get a strong card.'],f:()=>{P.hoy++;return 'pelea:elite'}},
   {t:['Apurar el paso','Pick up the pace'],d:['Dos soldados al azar suben su fatiga.','Two random soldiers get more tired.'],f:()=>{const L=baraja(evVan()).slice(0,2);L.forEach(q=>evFat(q,1));return [`Caminan sin parar hasta que oscurece. ${L.map(nmS).join(D(' y ',' and '))} ${D('suben su fatiga.','get more tired.')}`,`They march without rest until dark. ${L.map(nmS).join(' and ')} get more tired.`]}},
   {t:['Hacer como que no lo sabes','Pretend you do not know'],d:['En la próxima pelea se te cuela 1 zombi en la ronda 1.','In the next fight 1 zombie slips past you in round 1.'],f:()=>{P.cuelaProx=1;return ['Siguen caminando. Las huellas de más también.','You keep walking. So do the extra tracks.']}}]},
 toque:{t:['EL TOQUE','THE CALL'],img:'e-noche.jpg',a:'ev-toque',dem:'abaddon',cond:()=>!!T.pactos,x:()=>['A lo lejos alguien toca a reunión. Es la señal de tu compañía. La que no has visto en semanas.','In the distance someone sounds assembly. It is your company’s call. The one you have not seen in weeks.'],
  o:[{t:['Seguir el toque','Follow the call'],d:['Pierdes una parada. La mitad de las veces hay un alijo; la otra mitad, una emboscada.','You lose a stop. Half the time there is a cache; the other half, an ambush.'],f:()=>{P.hoy++;if(Math.random()<.5){const k=evFuerte();P.mazo.push(k);P.rac+=3;return [`Llegas a un claro vacío. Solo una caja: <b>${D(...CARTAS[k].n)}</b> y <b>3 raciones</b>.`,`You reach an empty clearing. Just a crate: <b>${D(...CARTAS[k].n)}</b> and <b>3 rations</b>.`]}return 'pelea'}},
   {t:['Taparse los oídos','Cover your ears'],d:['Nada.','Nothing.'],f:()=>['El toque sigue un rato. Luego se calla de golpe.','The call goes on for a while. Then it stops all at once.']},
   {t:['Contestar con la bengala','Answer with the flare'],req:()=>!!evFam('senalero'),d:['Necesita un Señalero. Pacto «Ceniza» en 1 de 3 cartas de área.','Needs a Signalman. "Ash" pact on 1 of 3 area cards.'],f:()=>'pacto:ceniza'}]}});
if(NV)EVS.trato.o.push([['Escuchar su precio','Hear his price'],['Un pacto con un demonio en 1 de 3 cartas tuyas. El precio se lee antes de aceptar.','A pact with a demon on 1 of 3 of your cards. The price is read before you accept.']]);
const PAC_GUA={'El Notario':'prestada','La Comadrona':'eco','El Sastre':'hambrienta'};

function evento(k){if(!k&&T.ev30)return evento2();k=k||(!P.trato&&Math.random()<.34?'trato':Math.random()<.5?'mochila':'alambre');if(k==='trato')P.trato=1;P.ev=k;const E=EVS[k];
 modal={t:D(...E.t),img:E.img,sinOk:1,x:D(...E.x)+`</p><div class="bot3">${E.o.map((o,i)=>`<button class="opB" data-a="ev" data-i="${i}"><b style="padding-top:.55em">${D(...o[0])}</b><span>${D(...o[1])}</span></button>`).join('')}</div><p>`}}
function resolverEv(i){const k=P.ev;if(!k)return;if(EV2[k])return resolverEv2(i);P.ev=null;let x;
 if(k==='mochila'){if(i===0){P.rac+=2;x=D('Te llevas la comida. <b>+2 raciones.</b>','You take the food. <b>+2 rations.</b>')}
  else{P.hoy++;if(Math.random()<.5&&hayCama()){const r=recluta(PESO_RESCATE),q=sold(r.nom,r.cl,r.rg);P.plantel.push(q);x=D(`Lo encuentras escondido en un cráter. <b>${esc(q.nom)}</b>, ${CL[q.cl].n[0]}, se une al pelotón.`,`You find him hiding in a crater. <b>${esc(q.nom)}</b>, ${CL[q.cl].n[1]}, joins the platoon.`)}
   else x=D('Sigues sus huellas hasta que la arena se las traga. Perdiste la parada.','You follow his tracks until the sand swallows them. The stop is lost.')}}
 else if(k==='alambre'){if(i===0){P.salud=Math.max(1,P.salud-2);x=D('Pasas rasgándote los brazos. <b>Pierdes 2 de salud.</b>','You get through, tearing your arms. <b>You lose 2 health.</b>')}else{P.hoy++;x=D('Das la vuelta larga. Perdiste una parada.','You take the long way round. One stop lost.')}}
 else if(i===3&&T.pactos){pacOfrece(elige(PAC_K));son(sVuelta);guardar();pintar();return}else{if(i===0&&P.mazo.length>6){const j=rnd(P.mazo.length),c=P.mazo.splice(j,1)[0];soltarAmu();x=D(`La voz se ríe bajito. Tu <b>${CARTAS[c].n[0]}</b> ya no está en la baraja. A tus pies hay algo que antes no estaba.`,`The voice laughs softly. Your <b>${CARTAS[c].n[1]}</b> is gone from the deck. At your feet lies something that was not there before.`)}
  else if(i===1&&vivosP().length>1){const q=elige(vivosP());q.caido=P.mapa.n;q.hp=0;soltarAmu();P.salud=P.saludMax;x=D(`Dices su nombre en voz alta. Cuando volteas, <b>${esc(q.nom)}</b> ya no está. Te sientes entero, y eso es lo peor.`,`You say his name out loud. When you turn, <b>${esc(q.nom)}</b> is gone. You feel whole, and that is the worst part.`)}
  else x=D('Apagas la radio. La estática tarda un rato en callarse.','You switch off the radio. The static takes a while to go quiet.')}
 modal={t:D(...EVS[k].t),img:EVS[k].img,x};son(sVuelta);guardar();pintar()}
// EL INTENDENTE: al volver al búnker ofrece 3 cosas por raciones: una carta, mejorar una carta, o quitar una de tu baraja
const PRECIO={carta:4,carta2:4,mejora:5,quitar:3,romper:3};let tiendaV=null;const precioDe=q=>PRECIO[q]+(P&&P.intMas===mapaN()?1:0);
function surtir(){const mejs=k=>Object.keys(MEJ).filter(m=>MEJ[m].c===CAT(CARTAS[k])),cand=[];P.mazo.forEach((k,i)=>{if(!CARTAS[k].mej)mejs(k).forEach(m=>cand.push([i,m]))});P.tienda={k:conRar(elige(PREMIOS),'tienda'),k2:T.doctrinas?docTienda():null,mj:cand.length?elige(cand):null,ya:{}}}
function comprar(q,i){const Tn=P.tienda;if(!Tn||Tn.ya[q]||P.rac<precioDe(q))return false;
 if(q==='carta')P.mazo.push(Tn.k);else if(q==='carta2'){if(!Tn.k2)return false;P.mazo.push(Tn.k2)}else if(q==='mejora'){if(!Tn.mj||CARTAS[P.mazo[Tn.mj[0]]].mej)return false;P.mazo[Tn.mj[0]]+='+'+Tn.mj[1]}else if(q==='romper'){if(i==null||!P.mazo[i]||!CARTAS[P.mazo[i]].pac||!capellanVivo())return false;cta('pk',CARTAS[P.mazo[i]].pac);P.mazo[i]=baseDe(P.mazo[i])}else{if(i==null||!P.mazo[i]||P.mazo.length<=8)return false;P.mazo.splice(i,1);if(Tn.mj&&Tn.mj[0]>=i)Tn.mj=null}
 P.rac-=precioDe(q);Tn.ya[q]=1;tiendaV='menu';son(sVuelta);guardar();pintar();return true}
function pTienda(){const Tn=P.tienda||{ya:{}},op=(q,t,nn,x,img,dis)=>`<button class="opB" data-a="tCompra" data-id2="${q}" ${dis||Tn.ya[q]||P.rac<precioDe(q)?'disabled':''}><i style="background-image:url(${img})"></i><small>${t} · ${precioDe(q)} ${D('raciones','rations')}</small><b>${Tn.ya[q]?D('Vendido','Sold'):nn}</b><span>${x}</span></button>`;
 if(tiendaV==='romper')return `<div class="cModal"><div class="caja"><h2>${D('¿QUÉ PACTO ROMPE EL CAPELLÁN?','WHICH PACT DOES THE CHAPLAIN BREAK?')}</h2><p>${D('La carta queda sin mejora ni pacto.','The card is left with no upgrade and no pact.')}</p><div class="ops tq">${P.mazo.map((k,i)=>CARTAS[k].pac?`<button class="chico" data-a="tRompe" data-i="${i}">${D(...CARTAS[k].n)}</button>`:'').join('')}</div><div class="ops"><button class="chico" data-a="tienda">${D('VOLVER','BACK')}</button></div></div></div>`;
 if(tiendaV==='quitar')return `<div class="cModal"><div class="caja"><h2>${D('¿QUÉ CARTA LE DEJAS?','WHICH CARD DO YOU LEAVE HIM?')}</h2><div class="ops tq">${P.mazo.map((k,i)=>`<button class="chico" data-a="tQuita" data-i="${i}">${D(...CARTAS[k].n)}</button>`).join('')}</div><div class="ops"><button class="chico" data-a="tienda">${D('VOLVER','BACK')}</button></div></div></div>`;
 const c=CARTAS[Tn.k]||CARTAS.sacos,mc=Tn.mj&&CARTAS[P.mazo[Tn.mj[0]]];
 return `<div class="cModal"><div class="caja"><h2>${D('EL INTENDENTE','THE QUARTERMASTER')}</h2><p>${D('«Aquí nada se regala.»','“Nothing here is free.”')} ${D('Tienes','You have')} <b>${P.rac}</b> ${D('raciones.','rations.')}</p><div class="bot3">`+
  op('carta',D('CARTA','CARD'),D(...c.n),D(...c.x),c.img)+(Tn.k2&&CARTAS[Tn.k2]?op('carta2',D('CARTA · ','CARD · ')+docTx(Tn.k2).toUpperCase(),D(...CARTAS[Tn.k2].n),D(...CARTAS[Tn.k2].x),CARTAS[Tn.k2].img):'')+(mc?op('mejora',D('MEJORA','UPGRADE'),D(...mc.n)+' → '+D(...MEJ[Tn.mj[1]].n),D(...MEJ[Tn.mj[1]].x),mc.img,!!mc.mej):'')+
  (T.pactos&&capellanVivo()&&pacN()?op('romper',D('ROMPER PACTO','BREAK PACT'),D('El Capellán reza por ti','The Chaplain prays for you'),D('Una carta con pacto queda sin pacto.','A card with a pact loses its pact.'),'cuartel.jpg'):'')+op('quitar',D('QUITAR','REMOVE'),D('Dejarle una carta','Leave him a card'),D(`Sale de tu baraja para siempre. Tienes ${P.mazo.length} cartas.`,`It leaves your deck for good. You have ${P.mazo.length} cards.`),'cuartel.jpg',P.mazo.length<=8)+
  `</div><div class="ops"><button class="chico" data-a="tX">${D('CERRAR','CLOSE')}</button></div></div></div>`}
// LOS 4 HÉROES MANDAN DISTINTO: una pasiva fija y una orden especial de un solo uso por pelea. Se elige en el búnker antes de la primera salida.
const ORDEN_H=['fusilero','medico','demoliciones','francotirador'],HE=()=>HEROES.find(x=>x.id===((P&&P.heroe)||'fusilero'))||HEROES[0],esH=id=>!!T.pasiva&&((P&&P.heroe)||'fusilero')===id;
const MANDO_H={
 fusilero:{pas:['Cada 3 cartas que juegas, el siguiente ataque de un soldado a un solo zombi hace +2.','Every 3 cards you play, the next soldier attack on a single zombie deals +2.'],on:['¡AGUANTEN!','HOLD THE LINE!'],ox:['Esta ronda tus soldados frenan a uno más por agrupación y todos ganan Blindaje 2.','This round your soldiers hold one more per cluster and everyone gains Armor 2.']},
 medico:{pas:['Al empezar cada ronda, el soldado más herido en la mesa recupera 1.','At the start of each round, the most wounded soldier on the table recovers 1.'],on:['TRIAJE','TRIAGE'],ox:['Cura 2 a todos tus soldados en la mesa.','Heals 2 on all your soldiers on the table.']},
 demoliciones:{pas:['Las explosiones de tu pelotón y las tuyas hacen +1.','Your platoon’s explosions and your own deal +1.'],on:['CARGA','CHARGE'],ox:['4 de explosión a la agrupación más numerosa (5 con tu pasiva).','4 explosion damage to the largest cluster (5 with your passive).']},
 francotirador:{pas:['El primer disparo de bala a un solo zombi en cada ronda hace +2.','The first single-target bullet shot of each round deals +2.'],on:['BLANCO MARCADO','MARKED TARGET'],ox:['Esta ronda, el zombi con más vida recibe el doble de daño.','This round, the zombie with the most health takes double damage.']}};
// EL ARMA DE CADA HÉROE: es la misma carta de la baraja ('garand'), con el nombre, el arte y los números de su arma (los del juego principal, a la escala de la campaña).
const ARMA_H={
 fusilero:{n:'M1 Garand',img:'c-garand.jpg',d:4,mun:10,x:['Disparas tú: 4 de bala a un zombi. No gasta Mando.','You fire: 4 bullet to one zombie. No Command needed.']},
 medico:{n:'Colt M1911',img:'c-colt.jpg',d:2,mun:10,rob:1,x:['Disparas tú: 2 de bala a un zombi y robas 1 carta. No gasta Mando.','You fire: 2 bullet to one zombie and draw 1 card. No Command needed.']},
 demoliciones:{n:'Escopeta M1897',img:'c-escopeta.jpg',d:3,mun:10,otro:2,x:['Disparas tú: 3 de bala a un zombi y 2 a otro de su agrupación. No gasta Mando.','You fire: 3 bullet to one zombie and 2 to another in its cluster. No Command needed.']},
 francotirador:{n:'Springfield M1903',img:'c-springfield.jpg',d:6,mun:20,x:['Disparas tú: 6 de bala a un zombi. Pide 20 de munición. No gasta Mando.','You fire: 6 bullet to one zombie. Needs 20 ammo. No Command needed.']}};
function armaHeroe(){const a=ARMA_H[(P&&P.heroe)||'fusilero']||ARMA_H.fusilero,b=CARTAS.garand;Object.assign(b,{n:[a.n,a.n],img:a.img,d:a.d,mun:a.mun,rob:a.rob||0,otro:a.otro||0,x:a.x.slice()});
 for(const m in MEJ)if(MEJ[m].c==='arma'){const M=MEJ[m];CARTAS['garand+'+m]=Object.assign({},b,M.f(b),{base:'garand',mej:m,n:[b.n[0]+' +',b.n[1]+' +'],x:[b.x[0]+' <b>'+M.n[0]+':</b> '+M.x[0],b.x[1]+' <b>'+M.n[1]+':</b> '+M.x[1]]})}
 try{if(T.pactos)PAC_K.forEach(p=>{if(CARTAS['garand+pac_'+p])pacGen('garand',p,1)})}catch(e){}}
function ponHeroe(id){if(!eclLibre()||!MANDO_H[id])return false;const h=HEROES.find(x=>x.id===id);if(!h)return false;docCambiaHe(P.heroe,id);P.heroe=id;P.saludMax=h.salud;P.salud=h.salud;colLee().heroe=id;armaHeroe();guardar();return true}
const conPunto=t=>/[!?.]$/.test(t)?t:t+'.';
function heroLista(){const act=P.heroe||'fusilero',libre=eclLibre();
 return `<h2>${libre?D('ELIGE A TU HÉROE','CHOOSE YOUR HERO'):D('LOS HÉROES','THE HEROES')}</h2><p class="hNota">${libre?D('Toca uno. Podrás cambiarlo hasta tu primera salida.','Tap one. You can change it until your first sortie.'):D('Ya saliste: tu héroe se queda hasta que empieces otra campaña.','You already left: your hero stays until you start another campaign.')}</p><div class="hLista">`+ORDEN_H.map((id,i)=>{const h=HEROES.find(x=>x.id===id),M=MANDO_H[id],A=ARMA_H[id];
  return `<div class="hFila ${id===act?'on':''}" ${libre?`data-a="heroePon" data-i="${i}"`:''}><div class="hRet" style="background-image:url(${h.img})"></div><div class="hTxt"><b>${esc(h.nom)}</b><small>${D('Vida','Health')} ${h.salud}${id===act?' · '+D('ELEGIDO','CHOSEN'):''}</small><p><b>${A.n}.</b> ${D(...A.x)}</p><p><b>${D('Pasiva','Passive')}.</b> ${D(...M.pas)}</p><p><b>${conPunto(D(...M.on))}</b> ${D(...M.ox)}</p></div></div>`}).join('')+`</div>`}
function heroZoom(){const id=(P.heroe||'fusilero'),M=MANDO_H[id];return `<h2>${esc(HE().nom)}</h2><p>${TXT_HEROE()}</p><p><b>${D('Pasiva','Passive')}.</b> ${D(...M.pas)}${id==='fusilero'?' '+D(`Llevas ${(C.cj||0)%3} de 3${C.bono3?' y el +2 está listo':''}.`,`You have ${(C.cj||0)%3} of 3${C.bono3?' and the +2 is ready':''}.`):''}</p><p><b>${D('Orden especial, una vez por pelea','Special order, once per fight')}: ${conPunto(D(...M.on))}</b> ${D(...M.ox)}</p>${C.espec||C.turnoZ?'':`<div class="ops"><button class="rojo" data-a="espec">${D(...M.on)}</button></div>`}`}
function ordenEspecial(){if(!C||C.espec||C.turnoZ)return false;const id=(P.heroe||'fusilero');
 if(id==='medico'&&!enMesa().some(u=>u.s.hp<u.s.hpMax||conEstado(u))){zoom=null;aviso(D('Nadie está herido: guarda el Triaje para cuando haga falta.','Nobody is wounded: save Triage for when it is needed.'));return false}
 if((id==='demoliciones'||id==='francotirador')&&!vivos().length)return false;C.espec=1;zoom=null;son(sVuelta);heDice('orden');
 if(id==='medico'){enMesa().forEach(u=>{alzar(u);limpiaEst(u);u.s.hp=Math.min(u.s.hpMax,u.s.hp+2)});aviso(D('Triaje: +2 a todos tus soldados en la mesa.','Triage: +2 to all your soldiers on the table.'));return true}
 if(id==='demoliciones'){const g=C.grupos.map(g=>g.filter(z=>z.hp>0)).filter(g=>g.length).sort((a,b)=>b.length-a.length||b.reduce((t,z)=>t+z.hp,0)-a.reduce((t,z)=>t+z.hp,0))[0];if(!g)return true;
  return (async()=>{aviso(D('¡Carga de demolición!','Demolition charge!'));await fxArea('heroe',g,'carga');C.quien='heroe';C.area=1;for(const z of g)await golpe(z,4,'expl');C.area=0;C.quien=null;await reviso();return true})()}
 if(id==='francotirador'){const z=vivos().sort((a,b)=>b.hp-a.hp)[0];if(z){z.doble=1;fxMarca(z.id);aviso(D(`Blanco marcado: ${nomZ(z)} recibe el doble de daño esta ronda.`,`Marked target: ${nomZ(z)} takes double damage this round.`))}return true}
 C.aguanta=1;enPie().forEach(u=>masB(u,2,'aguanten'));aviso(D(`¡Aguanten! Esta ronda frenan a ${T.frena+1} por agrupación y todos ganan Blindaje 2.`,`Hold the line! This round they hold ${T.frena+1} per cluster and everyone gains Armor 2.`));return true}
function marchaForzada(){if(P.marcha||P.hoy<diaMax()||P.salud<=T.marcha)return;P.salud-=T.marcha;P.marcha=T.marchaMas;son(sVuelta);guardar();pintar()}
function regresar(retirada){if(P.fin)return;P.plantel.forEach(q=>{if(q.evHp){q.hpMax=Math.max(1,q.hpMax-1);q.hp=Math.min(q.hp,q.hpMax);delete q.evHp}});if(C)fatPelea();fatDescansa();gxLimpia();surtir();tiendaV=null;const cay=P.cayeronHoy||[],carg=salvaTendidos();P.fuera=false;P.dia++;C=null;
 const cam=vivosP().some(s=>s.cl==='camillero');P.salud=Math.min(P.saludMax,P.salud+T.cura);vivosP().forEach(s=>s.hp=Math.min(s.hpMax,s.hp+T.curaSold+(cam?1:0)));
 P.nota=[];if(retirada)P.nota.push(D('Te retiraste. La puerta se cerró detrás de ti.','You fell back. The door shut behind you.'));
 if(retirada&&T.caracter){const nv=[];P.van.map(id=>P.plantel.find(s=>s.id===id)).forEach(s=>carFin(s,nv));nv.filter(x=>x[1]==='car').forEach(x=>{const q=P.plantel.find(s=>s.id===x[0]),c=CARACTER[q.car];P.nota.push(D(`En la retirada conociste a <b>${esc(corto(q.nom))}</b>: <b>${c.n[0]}</b> (${CAR_T[c.t][0]}). ${c.x[0]}`,`In the retreat you got to know <b>${esc(corto(q.nom))}</b>: <b>${c.n[1]}</b> (${CAR_T[c.t][1]}). ${c.x[1]}`))})}
 if(T.niebla&&P.expl&&Math.random()<T.explLlega){const m=llegaExpl(PESO_PUERTA);if(m)P.nota.push(D('Alguien tocó la puerta mientras no estabas. ','Someone knocked on the door while you were out. ')+D(...m))}
 if(carg.length)P.nota.push(D(`Sacaste cargando a ${carg.map(corto).join(' y a ')}. Respira${carg.length>1?'n':''}.`,`You carried ${carg.map(corto).join(' and ')} out. Still breathing.`));
 if(cay.length){const v=vivosP().slice(0,2).map(s=>corto(s.nom));
  P.nota.push(D(`Repasas la lata antes de dormir: «${v.join('… ')}… y luego alguien. Había alguien.»`,`You go over the tin before sleep: “${v.join('… ')}… and then somebody. There was somebody.”`))}
 else P.nota.push(elige([D('No recuerdas el camino. Solo que saliste, y que te duelen las manos.','You don\'t remember the road. Only that you went out, and that your hands hurt.'),
  D('El Intendente te ve entrar: «Ya volviste. No, no me cuentes. No podrías aunque quisieras.»','The Quartermaster watches you come in: “You\'re back. No, don\'t tell me. You couldn\'t if you tried.”'),
  D('Traes arena en las botas y no sabes de qué playa.','There is sand in your boots and you can\'t say from which beach.')]));
 P.van=P.van.filter(id=>vivosP().some(s=>s.id===id));
 contratosDia();P.toca=null;if(hayCama()&&(vivosP().length<3||Math.random()<T.pToca))P.toca=staffToca(recluta(PESO_PUERTA));cuartelDia();
 if(P.dia>T.dias)return acabar('tiempo');
 fase='bunker';son(()=>sonarMus('menu'));guardar();pintar()}
function abrirPuerta(si){const r=P.toca;if(!r)return;P.van=P.van.filter(id=>vivosP().some(s=>s.id===id));if(si){if(P.rac<T.racRecluta)return;P.rac-=T.racRecluta;const s=sold(r.nom,r.cl,r.rg);P.plantel.push(s);if(P.van.length<T.salidaMax)P.van.push(s.id);
  P.nota=[D(`En la lata hay un nombre nuevo con tu letra: ${r.nom}. No recuerdas haberlo escrito.`,`There is a new name in the tin, in your handwriting: ${r.nom}. You don't remember writing it.`)]}
 P.toca=null;son(sVuelta);guardar();pintar()}
function acabar(r){gxLimpia();if(r==='mapa1'&&!MAPAS[mapaN()+1]){colLee().ent=1;colSync()}if(r==='mapa1'){const m0=colLee().eclMax||0;if(colGana().eclMax>m0)P.eclNuevo=colLee().eclMax}P.fin=r;P.fuera=false;C=null;fase='fin';son(()=>sonarMus(r==='mapa1'?'victoria':'derrota'));guardar();pintar()}

// ---------- zombis que vienen del juego principal, con su reacción de campaña ----------
Object.assign(ZC,{'Bruto':{carga:1,x:['Pega muy fuerte, pero una ronda sí y otra no.','Hits very hard, but only every other round.']},
 'Médico infectado':{medico:3,x:['Al acabar su turno cura 3 al más herido de su agrupación.','At the end of its turn it heals 3 on the most wounded of its cluster.']},
 'Aullador':{aulla:1,x:['Al llegar llama a un Caminante a su agrupación.','On arrival it calls a Walker into its cluster.']},
 'Oficial infectado':{oficial:1,x:['Mientras viva, los demás de su agrupación pegan +1.','While it lives, the rest of its cluster deal +1.']},
 'Emboscador':{embos:1,x:['Cada vez que ataca, tu siguiente mano trae una carta menos.','Each time it attacks, your next hand has one card less.']},
 'Mula de carga':{mula:1,x:['No ataca y huye a la tercera ronda. Si la matas antes, deja 3 raciones.','Does not attack and flees on the third round. Kill it first for 3 rations.']}});
POZO[0].push('Aullador','Mula de carga');POZO[1].push('Médico infectado','Bruto','Mula de carga','Aullador');POZO[2].push('Oficial infectado','Emboscador','Bruto','Médico infectado');
const kz0=z=>z.af?Object.assign({},ZC[z.n],z.af):(ZC[z.n]||{}),kz=z=>{const k=kz0(z);if(!C||!(zSinR(z)||zCalla(z)))return k;const o=Object.assign({},k);if(zSinR(z))REAC_K.forEach(x=>{delete o[x]});if(zCalla(z))ESP_K.forEach(x=>{delete o[x]});return o},noPega=z=>!!(kz(z).mula||(kz(z).carga&&z.descansa)||(kz(z).dinam&&z.supr>0)||(kz(z).ciego&&z.oyo!==C.ronda)||(alFondo(z)&&!kz(z).dist)||!!kz0(z).nopega);
// ---------- élites con afijo: cualquier zombi, más fuerte y con una reacción prestada ----------
const AFIJOS={acor:{v:2,n:['Acorazado','Armored'],x:['Las balas le hacen 2 menos.','Bullets deal 2 less to it.']},
 fenix:{v:1,n:['Fénix','Phoenix'],x:['Si muere por fuego, se levanta una vez, más fuerte.','If it dies by fire, it rises once, stronger.']},
 perf:{v:1,n:['Perforante','Piercing'],x:['Ignora el blindaje.','Ignores armor.']},
 olf:{v:1,n:['Rastreador','Tracker'],x:['Olfatea a los ocultos.','Sniffs out the hidden.']},
 dist:{v:1,n:['Tirador','Ranged'],x:['Le pega a cualquiera de las dos filas.','Hits either row.']}};
function eliteAfijo(nom,noche,k){const z=zom(nom,noche);k=k||elige(Object.keys(AFIJOS).filter(a=>!(ZC[nom]||{})[a]));const A=AFIJOS[k];z.elite=1;z.af={[k]:A.v};z.afk=k;z.max=z.hp=Math.round(z.max*1.6)+4;z.atq+=1;
 z.nom=D(nom+' '+A.n[0],A.n[1]+' '+tr(nom));z.x=[(z.x?z.x[0]+' ':'')+'<b>'+A.n[0]+':</b> '+A.x[0],(z.x?z.x[1]+' ':'')+'<b>'+A.n[1]+':</b> '+A.x[1]];return z}
function llegan(gs){for(const g of gs)for(const z of g.slice()){llegaM1(z,g);llegaB3(z,g);if(z.hp>0&&kz(z).adi&&!z.adiYa){z.adiYa=1;P.reac[z.n]=1;if(C.silencio!==C.ronda-1&&!trSen()){g.push(zom('Perro infectado',C.noche));if(FXK())sfxS('z-perro-ladra')}g.forEach(x=>{if(x!==z&&x.hp>0&&!x.adiB){x.adiB=z.id;x.max+=2;x.hp+=2}});aviso(D('¡El Adiestrador suelta a su Perro! Su agrupación pega +1 y tiene +2 de salud mientras él viva.','The Handler lets loose his Dog! His cluster deals +1 and has +2 health while he lives.'))}if(z.hp>0&&kz(z).aulla&&!z.aullo){z.aullo=1;if(C.silencio===C.ronda-1||trSen())continue;const c=zom('Caminante',C.noche);c.hp=c.max=5;g.push(c);P.reac[z.n]=1;if(FXK())sfxS('z-aullido');aviso(D('¡El Aullador llama a un Caminante!','The Howler calls a Walker!'))}}}
// ---------- sinergias con nombre: por estado, por pareja en puestos vecinos y por puesto ----------
const SIN={avivar:[['Avivar','Stoke'],['Explosión sobre un zombi que arde: +2 de daño y arde una ronda más.','Explosion on a burning zombie: +2 damage and it burns one more round.']],
 fijo:[['Blanco fijo','Pinned target'],['Bala de un tiro contra un suprimido: +2 de daño.','Single bullet against a suppressed zombie: +2 damage.']],
 juntos:[['Todos juntos','Bunched up'],['Ataque de área contra los que jaló la bengala: +1 a cada uno.','Area attack against those lured by the flare: +1 each.']],
 trinchera:[['Trinchera','Trench'],['Zapador junto a Escopetero: si el Escopetero mata, los dos ganan Blindaje 1 esta ronda.','Sapper next to Shotgunner: if the Shotgunner kills, both gain Armor 1 this round.']],
 parapeto:[['Parapeto','Parapet'],['Señalero junto a Zapador: Blindaje +1 contra los que jaló su bengala.','Signalman next to Sapper: Armor +1 against those his flare lured.']],
 cruzado:[['Fuego cruzado','Crossfire'],['Tirador junto a Ametrallador: no se descubre al dispararle a un suprimido.','Marksman next to Machine gunner: he stays hidden when shooting a suppressed zombie.']],
 tormenta:[['Tormenta','Firestorm'],['Granadero junto a Lanzallamas: su primera granada sobre zombis que arden no se gasta.','Grenadier next to Flamethrower: his first grenade on burning zombies is not spent.']],
 hombro:[['Mano en el hombro','Hand on the shoulder'],['Camillero detrás de un soldado: al curarlo también le da Blindaje 1.','Stretcher bearer behind a soldier: healing him also gives Armor 1.']],
 ancla:[['El ancla','The anchor'],['Frente centro: frena a 3 zombis de su agrupación en vez de 2.','Front center: holds 3 zombies of his cluster instead of 2.']],
 flanco:[['Flanco','Flank'],['Flancos del frente: +1 de daño contra la agrupación de su sector.','Front flanks: +1 damage against the cluster of their sector.']],
 apoyo:[['Por encima del hombro','Over the shoulder'],['Retaguardia: +1 de daño de bala si el puesto de enfrente está ocupado.','Rear: +1 bullet damage if the post in front is occupied.']],
 limpio:[['Tiro limpio','Clean shot'],['Tirador: si su disparo mata, sigue oculto, o se vuelve a ocultar.','Marksman: if his shot kills, he stays hidden, or hides again.']]};
function sinergia(k,id){P.sin=P.sin||{};const nueva=!P.sin[k];P.sin[k]=1;if(turbo||!C)return;const t=D(...SIN[k][0]);if(id)setTimeout(()=>splat(id,t,'txt'),140);if(nueva)aviso(D(`Sinergia descubierta: ${t}. ${SIN[k][1][0]}`,`Synergy discovered: ${t}. ${SIN[k][1][1]}`))}
const vecino=(u,cl)=>!!u&&!u.pancho&&ADY[u.pos].some(q=>enPie().some(x=>x.pos===q&&famDe(x.cl)===cl&&!x.pancho)),parap=(u,z)=>z.prov>0&&u.cl==='senalero'&&vecino(u,'zapador')?1:0;
const sinLista=()=>{const ks=Object.keys(SIN),v=ks.filter(k=>(P.sin||{})[k]);return `<h2>${D('SINERGIAS','SYNERGIES')} ${v.length}/${ks.length}</h2>`+ks.map(k=>(P.sin||{})[k]?`<p><b>${D(...SIN[k][0])}.</b> ${D(...SIN[k][1])}</p>`:`<p><b>???</b></p>`).join('')};
// ---------- la pelea ----------
let zid=0;
const Z_EXTRA={'Mula de carga':{n:'Mula de carga',vida:12,atq:0,img:'z-mula.jpg'}};
// ---------- BESTIARIO NUEVO, TANDA 1 (15-dic): 8 monstruos, cada uno con su contrarresto ----------
// Todavía no tienen arte: su ficha es un pictograma dibujado aquí mismo (no pesa en el juego). Cuando Raúl genere la imagen, basta poner img:'z-….jpg'.
// Perilla T.bestia: en 0 no salen (sirve para medir con el bot la misma versión con y sin ellos).
const PIC_D={
 ratas:'<ellipse cx="92" cy="150" rx="32" ry="16"/><path d="M124 150q26 8 40-12M66 142l-10-10"/><ellipse cx="196" cy="196" rx="34" ry="17"/><path d="M230 196q24 10 36-10M168 188l-10-10"/><ellipse cx="104" cy="238" rx="34" ry="17"/><path d="M138 238q26 8 40-12M76 230l-10-10"/><ellipse cx="204" cy="282" rx="30" ry="15"/><path d="M234 282q22 8 32-10M178 274l-10-10"/>',
 portero:'<g transform="rotate(-7 150 200)"><rect x="92" y="92" width="116" height="214" rx="4"/><rect x="110" y="112" width="80" height="74"/><rect x="110" y="204" width="80" height="82"/><circle cx="194" cy="200" r="5" fill="#d8cba6"/></g>',
 encadenados:'<circle cx="84" cy="150" r="32"/><circle cx="216" cy="150" r="32"/><path d="M84 182v96M216 182v96M52 214h64M184 214h64"/><ellipse cx="128" cy="262" rx="15" ry="9"/><ellipse cx="150" cy="270" rx="15" ry="9"/><ellipse cx="172" cy="262" rx="15" ry="9"/>',
 dinamitero:'<rect x="98" y="150" width="32" height="138" rx="6"/><rect x="134" y="150" width="32" height="138" rx="6"/><rect x="170" y="150" width="32" height="138" rx="6"/><path d="M90 196h120M90 242h120M150 150q4-40 38-50"/><path d="M196 92l12-12M202 106l18-2M190 86l-2-16" stroke="#ffb14a"/>',
 buzo:'<circle cx="150" cy="170" r="72"/><circle cx="150" cy="170" r="34"/><path d="M150 136v68M116 170h68"/><circle cx="90" cy="170" r="11"/><circle cx="210" cy="170" r="11"/><path d="M84 252h132l14 44H70z"/>',
 reflector:'<circle cx="98" cy="232" r="44"/><circle cx="98" cy="232" r="22"/><path d="M98 276v36M66 312h64"/><path d="M134 206L258 104M140 258L266 306" stroke="#ffe9a0"/><path d="M150 222l100-74M154 244l104 28" stroke="#ffe9a0" opacity=".45"/>',
 capellan:'<path d="M150 92v214M100 156h100"/><path d="M112 306h76"/><path d="M104 112q46 34 92 0" opacity=".5"/>',
 interferencia:'<path d="M150 306V158M118 306h64M150 158l-28 148M150 158l28 148"/><path d="M108 128q42-42 84 0M86 102q64-64 128 0"/><path d="M40 226l22-16 22 16 22-16M194 226l22-16 22 16 22-16" stroke="#ff8a6a"/>'};
const sinArte=k=>'data:image/svg+xml,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 400"><defs><radialGradient id="g" cx=".5" cy=".42" r=".85"><stop offset="0" stop-color="#4c4634"/><stop offset="1" stop-color="#13100b"/></radialGradient></defs><rect width="300" height="400" fill="url(#g)"/><g fill="none" stroke="#d8cba6" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity=".92">${PIC_D[k]}</g><text x="150" y="352" text-anchor="middle" font-family="Oswald,Arial,sans-serif" font-size="21" letter-spacing="6" fill="#8a7a56">SIN ARTE</text></svg>`).replace(/[()']/g,c=>'%'+c.charCodeAt(0).toString(16));
Object.assign(Z_EXTRA,{
 'Ratas de trinchera':{n:'Ratas de trinchera',en:'Trench rats',vida:4,atq:2,img:artArch('z-ratas')},
 'El Portero':{n:'El Portero',en:'The Doorman',vida:10,atq:2,img:sinArte('portero')},
 'Encadenados':{n:'Encadenados',en:'The Chained',vida:6,atq:2,img:sinArte('encadenados')},
 'Dinamitero':{n:'Dinamitero',en:'Dynamiter',vida:5,atq:5,img:sinArte('dinamitero')},
 'El Buzo':{n:'El Buzo',en:'The Diver',vida:14,atq:3,img:sinArte('buzo')},
 'El Reflector':{n:'El Reflector',en:'The Searchlight',vida:8,atq:2,img:sinArte('reflector')},
 'Capellán infectado':{n:'Capellán infectado',en:'Infected chaplain',vida:9,atq:2,img:sinArte('capellan')},
 'La Interferencia':{n:'La Interferencia',en:'The Interference',vida:7,atq:2,img:sinArte('interferencia')}});
Object.assign(ZC,{
 'Ratas de trinchera':{enj:1,sangra:1,x:['<b>Enjambre:</b> un golpe a ellas solas les quita 1; el fuego, las explosiones y las armas de agrupación, completo. <b>Muerden:</b> si hieren a un soldado, lo dejan sangrando.','<b>Swarm:</b> a hit aimed at them alone takes 1; fire, blasts and cluster weapons deal full damage. <b>Bite:</b> if they wound a soldier, he is left bleeding.']},
 'El Portero':{puerta:2,x:['<b>La puerta:</b> mientras viva, los demás de su agrupación reciben 2 menos de bala. El fuego, la explosión y el filo no pasan por la puerta: pasan por un lado.','<b>The door:</b> while it lives, the others in its cluster take 2 less from bullets. Fire, blasts and blades do not go through the door: they go around it.']},
 'Encadenados':{cad:1,x:['<b>Cadena:</b> si le pegas a uno solo, el otro lo jala y el golpe hace la mitad. Si el mismo ataque les pega a los dos (la escopeta entre ambos o un arma de agrupación), cada uno recibe lo suyo.','<b>Chain:</b> hit one alone and the other yanks him away: the hit deals half. If the same attack hits both (the shotgun between them, or a cluster weapon), each takes his full share.']},
 'Dinamitero':{dinam:1,x:['<b>Explota:</b> no pega; en su turno revienta (5 al soldado que alcanza, 2 a los de al lado) y muere. Si lo matas antes, revienta entre los suyos: 3 a su agrupación. <b>Suprimido no explota.</b>','<b>Blows up:</b> it does not hit; on its turn it bursts (5 to the soldier it reaches, 2 to those beside him) and dies. Kill it first and it bursts among its own: 3 to its cluster. <b>Suppressed, it does not blow.</b>']},
 'El Buzo':{tope:3,x:['<b>Escafandra:</b> ningún golpe le quita más de 3. Le ganan los golpes chicos y lo que quema ronda tras ronda.','<b>Diving suit:</b> no hit takes more than 3 from it. Small hits and what burns round after round wear it down.']},
 'El Reflector':{luz:1,x:['<b>Alumbra:</b> mientras viva nadie puede estar oculto y los disparos desde atrás hacen 1 menos.','<b>Lights you up:</b> while it lives nobody can stay hidden and shots from the rear deal 1 less.']},
 'Capellán infectado':{bend:1,x:['<b>Bendice:</b> los de su agrupación no arden, no quedan suprimidos ni marcados.','<b>Blesses:</b> those in its cluster do not burn and cannot be suppressed or marked.']},
 'La Interferencia':{jam:1,err:1,x:['<b>Interferencia:</b> mientras viva tienes 1 de Mando menos. La bengala no lo atrae.','<b>Jamming:</b> while it lives you have 1 less Command. The flare does not lure it.']}});
const POZO_N=[['Ratas de trinchera','El Portero'],['Ratas de trinchera','El Portero','Encadenados','Dinamitero','El Buzo'],['Encadenados','Dinamitero','El Buzo','El Reflector','Capellán infectado','La Interferencia']],pozo=t=>multi()?mapaPozo(t):(T.bestia?POZO[t].concat(POZO_N[t]):POZO[t]).concat(T.enem1?POZO_M1[t]:[]);
// ---------- ENEMIGOS DEL MAPA 1 (0.21, 15-dic): «la horda que no se acaba» — 5 que llaman, crecen o esperan ----------
// Doc aprobado por Raúl. Sin arte todavía: pictograma dibujado aquí, como los 8 del bestiario. Perilla T.enem1 (0 con ?prueba).
Object.assign(PIC_D,{
 monaguillo:'<circle cx="132" cy="128" r="30"/><path d="M100 300l32-142 32 142z"/><path d="M206 190q24 6 24 36h-48q0-30 24-36M206 226v16"/><path d="M164 214l20-12" opacity=".6"/>',
 enterrador:'<path d="M204 92L118 258"/><path d="M96 246l42 24-22 36q-36-12-20-60z"/><path d="M66 316q84-60 168 0"/>',
 centinela:'<circle cx="150" cy="138" r="40"/><path d="M106 130h88M194 130l24 14M194 130l22-12"/><path d="M150 178v124M108 224h84"/>',
 cavador:'<path d="M56 304q94-92 188 0"/><path d="M150 250v-70M130 196v-36M150 184v-46M170 196v-36M188 212v-22"/>',
 madre:'<ellipse cx="140" cy="196" rx="64" ry="38"/><path d="M204 196q40 14 56-24M82 180l-18-18M96 170l-8-24"/><ellipse cx="92" cy="284" rx="22" ry="11"/><ellipse cx="158" cy="298" rx="22" ry="11"/><ellipse cx="224" cy="282" rx="22" ry="11"/>'});
Object.assign(Z_EXTRA,{
 'Monaguillo':{n:'Monaguillo',en:'Altar boy',vida:4,atq:1,img:artArch('z-monaguillo')},
 'Enterrador':{n:'Enterrador',en:'Gravedigger',vida:9,atq:2,img:artArch('z-enterrador')},
 'Centinela ciego':{n:'Centinela ciego',en:'Blind sentry',vida:10,atq:3,img:artArch('z-centinela-ciego')},
 'Cavador':{n:'Cavador',en:'Burrower',vida:6,atq:2,img:artArch('z-cavador')},
 'Madre de ratas':{n:'Madre de ratas',en:'Rat mother',vida:8,atq:1,img:artArch('z-madre-ratas')}});
Object.assign(ZC,{
 'Monaguillo':{oficial:1,x:['<b>Campanilla:</b> mientras viva, los demás de su agrupación pegan 1 más. Quítalo primero.','<b>Hand bell:</b> while it lives, the others in its cluster hit 1 harder. Take it out first.']},
 'Enterrador':{entierra:2,x:['<b>Entierra:</b> cada vez que muere otro de su agrupación, se cura 2. Mátalo antes que a los demás, o de un solo golpe fuerte.','<b>Buries:</b> whenever another of its cluster dies, it heals 2. Kill it before the others, or with one strong hit.']},
 'Centinela ciego':{ciego:1,x:['<b>Oye, no ve:</b> solo ataca si esa ronda alguien le disparó o le explotó algo a su agrupación. El filo y el fuego no lo despiertan.','<b>Hears, cannot see:</b> it only attacks if someone shot at or blew up its cluster that round. Blades and fire do not wake it.']},
 'Cavador':{cava:1,infil:1,x:['<b>Bajo tierra:</b> la ronda en que llega no se le puede pegar. Sale en tu retaguardia y le pega a un soldado de atrás. El alambre de púas o una mina en ese puesto lo reciben.','<b>Underground:</b> the round it arrives it cannot be hit. It comes up behind your line and hits a rear soldier. Barbed wire or a mine on that post greets it.']},
 'Madre de ratas':{madre:1,x:['<b>Camada:</b> cada ronda suelta unas Ratas de trinchera en su agrupación. El fuego y las explosiones las barren; la carta Silencio la calla una ronda.','<b>Litter:</b> each round it drops Trench rats into its cluster. Fire and blasts sweep them; the Silence card stops it for a round.']}});
// arte propio: si existe z-<nombre>.jpg en la carpeta, sustituye al pictograma sin tocar código
[['Monaguillo','z-monaguillo.jpg'],['Enterrador','z-enterrador.jpg'],['Centinela ciego','z-centinela-ciego.jpg'],['Cavador','z-cavador.jpg'],['Madre de ratas','z-madre-ratas.jpg']].forEach(([n,f])=>{try{const im=new Image();im.onload=()=>{Z_EXTRA[n].img=f};im.src=f}catch(e){}});
const POZO_M1=[['Monaguillo','Cavador'],['Monaguillo','Enterrador','Centinela ciego','Cavador','Madre de ratas'],['Enterrador','Centinela ciego','Madre de ratas']];
// ---------- 0.22 (15-dic) · LOS MAPAS EN LOOP ----------
// Raúl: «30 días por todos; al matar a cada jefe de campaña te regresa al búnker como si nada hubiera pasado, un loop hasta la Entidad».
// Jefes de campaña = los demonios del juego principal: 1 Mammon · 2 Abaddon (Heraldo) · 3 Azazel (Acechador) · 4 Legión (Espejo) · 5 la Entidad.
// Cada mapa: sus enemigos (60 % propios, 30 % del anterior, 10 % de adelanto del siguiente), su jefe oculto (JO[k].mapa) y más vida/ataque/zombis (T.mapaHp/Atq/Z).
// T.mapas = cuántos mapas existen hoy. Con ?prueba vale 1: nada de esto se enciende y las pruebas viejas no se mueven.
const MAPAS={1:['La playa de las placas','The beach of tags'],2:['La acería','The steel mill'],3:['El salón de baile','The ballroom'],4:['El periódico','The newspaper'],5:['La puerta','The door']};
// ---- enemigos del mapa 2: «te quitan lo tuyo» (doc aprobado). Pictograma mientras llega su arte ----
Object.assign(PIC_D,{
 carronero:'<circle cx="118" cy="150" r="22"/><path d="M130 170q62 18 72 88M108 174l-30 62M202 258l-18 46M152 242l-14 62"/><path d="M196 184l46-18 6 26-46 18z"/>',
 pagador:'<circle cx="150" cy="140" r="24"/><rect x="92" y="196" width="116" height="84" rx="6"/><path d="M92 222h116M150 240v22M138 251h24"/>',
 cortacables:'<path d="M92 300l116-146M208 300L92 154"/><circle cx="86" cy="142" r="17"/><circle cx="214" cy="142" r="17"/><path d="M54 232h54M192 232h54"/>',
 botas:'<path d="M112 136h54v112h62q24 4 24 36H112z"/><path d="M112 250h54M112 162h54"/>',
 usurero:'<path d="M150 138v164M108 302h84M88 172h124M88 172l-26 60h52zM212 172l-26 60h52z"/><circle cx="150" cy="132" r="9"/>'});
Object.assign(Z_EXTRA,{
 'Carroñero':{n:'Carroñero',en:'Scavenger',vida:7,atq:2,img:artArch('z-carronero')},
 'Pagador':{n:'Pagador',en:'Paymaster',vida:9,atq:2,img:artArch('z-pagador')},
 'Cortacables':{n:'Cortacables',en:'Wire cutter',vida:6,atq:3,img:artArch('z-cortacables')},
 'Ladrón de botas':{n:'Ladrón de botas',en:'Boot thief',vida:5,atq:2,img:artArch('z-ladron-botas')},
 'Usurero':{n:'Usurero',en:'Usurer',vida:12,atq:2,img:artArch('z-usurero')}});
Object.assign(ZC,{
 'Carroñero':{roba:5,x:['<b>Saquea:</b> si le hace daño a un soldado, te quita 5 de munición. Si el blindaje o los sacos paran el golpe, no roba.','<b>Loots:</b> if it damages a soldier, it takes 5 of your ammo. If armor or sandbags stop the blow, it steals nothing.']},
 'Pagador':{pagador:1,x:['<b>Se queda la paga:</b> mientras viva, tus cartas de munición dan 5 menos. Al morir suelta 10 de munición. Túmbalo rápido.','<b>Keeps the pay:</b> while it lives, your ammo cards give 5 less. It drops 10 ammo when it dies. Bring it down fast.']},
 'Cortacables':{corta:1,x:['<b>Corta la línea:</b> va por tu Señalero si lo alcanza; si le hace daño, la ronda siguiente tienes 1 de Mando menos. Señalero atrás y alguien duro delante.','<b>Cuts the line:</b> it goes for your Signalman if it can reach him; if it damages him, next round you have 1 less Command. Signalman in the rear, someone tough in front.']},
 'Ladrón de botas':{botas:1,x:['<b>Al descuidado:</b> va por el soldado que no hizo nada esta ronda, esté al frente o atrás. Si todos actúan, ataca como cualquiera.','<b>The careless one:</b> it goes for the soldier who did nothing this round, front or rear. If everyone acts, it attacks like any other.']},
 'Usurero':{usura:1,x:['<b>Interés:</b> cada ronda que vive, la orden más cara de tu mano cuesta 1 de Mando más. La carta Silencio lo calla una ronda.','<b>Interest:</b> every round it lives, the most expensive order in your hand costs 1 more Command. The Silence card shuts it up for a round.']}});
[['Carroñero','z-carronero.jpg'],['Pagador','z-pagador.jpg'],['Cortacables','z-cortacables.jpg'],['Ladrón de botas','z-ladron-botas.jpg'],['Usurero','z-usurero.jpg']].forEach(([n,f])=>{try{const im=new Image();im.onload=()=>{Z_EXTRA[n].img=f};im.src=f}catch(e){}});
// los enemigos de cada mapa, por tramo del camino (inicio, medio, final)
const POZO_M={
 1:[['Caminante','Rezagado','Rezagado','Perro infectado','Enfermera infectada','Ratas de trinchera','Aullador','Mula de carga','Monaguillo','Cavador'],
  ['Caminante','Portador','Perro infectado','Corneta','Enfermera infectada','Ratas de trinchera','Aullador','Mula de carga','Monaguillo','Enterrador','Centinela ciego','Cavador','Madre de ratas'],
  ['Portador','Corneta','Perro infectado','Caminante','Caminante','Aullador','Enterrador','Centinela ciego','Madre de ratas','Monaguillo']],
 2:[['Soldado infectado','Gaseado','Caminante','Perro infectado','Carroñero','Ladrón de botas'],
  ['Soldado infectado','Comando infectado','Gaseado','Corredor','Emboscador','Mula de carga','Carroñero','Pagador','Cortacables','Ladrón de botas'],
  ['Comando infectado','La Interferencia','Corredor','Emboscador','Oficial infectado','Carroñero','Pagador','Cortacables','Usurero']]};
// ---------- ZOMBIS DEL JUEGO BASE QUE FALTABAN (0.53, 17-dic): su habilidad original llevada al tablero. Perilla T.viejos ----------
Object.assign(ZC,{
 'Zapador infectado':{zapa:3,x:['<b>Carga explosiva:</b> al morir explota: <b>3</b> a ti y a los demás de su agrupación.','<b>Demolition charge:</b> when it dies it explodes: <b>3</b> to you and to the rest of its cluster.']},
 'Saqueador infectado':{saq:10,x:['<b>Saqueo:</b> cada vez que ataca te roba <b>10</b> de munición. Si lo matas, la recuperas toda.','<b>Looter:</b> every time it attacks it steals <b>10</b> ammo. Kill it and you get it all back.']},
 'Desmembrado':{manos:1,x:['<b>Manos reptantes:</b> mientras viva, tus manos traen <b>1 carta menos</b> (máx. 2 entre todos). Si lo matas, sus manos se van.','<b>Crawling hands:</b> while it lives, your hands hold <b>1 card less</b> (max. 2 in all). Kill it and its hands go away.']},
 'Sargento infectado':{blin:1,x:['<b>Blindaje 1:</b> cada golpe que recibe hace 1 menos. Perforar lo ignora.','<b>Armor 1:</b> every hit it takes deals 1 less. Piercing ignores it.']},
 'Experimento fugado':{regen:1,x:['<b>Regenera:</b> si pasa una ronda sin recibir daño, vuelve a su salud completa.','<b>Regenerates:</b> if a round goes by without it taking damage, it returns to full health.']},
 'Adiestrador':{adi:1,oficial:1,x:['<b>Al llegar suelta un Perro.</b> Mientras viva, los demás de su agrupación pegan <b>+1</b> y tienen <b>+2</b> de salud.','<b>On arrival it lets loose a Dog.</b> While it lives, the rest of its cluster deal <b>+1</b> and have <b>+2</b> health.']},
 'Camillero infectado':{cami:4,x:['<b>Sale con su pareja.</b> Si al final de la ronda solo cayó uno, el otro lo <b>levanta</b> con 4 de salud. Mátalos en la misma ronda.','<b>Comes with its partner.</b> If only one has fallen by the end of the round, the other <b>lifts it back up</b> with 4 health. Kill both in the same round.']},
 'Alambrado':{puas:2,x:['<b>Púas:</b> cada golpe <b>de filo</b> que le das le devuelve <b>2</b> a quien pegó.','<b>Barbs:</b> every <b>blade</b> hit you land on it deals <b>2</b> back to whoever struck.']},
 'Centinela':{blin:2,vigia:1,x:['<b>Blindaje 2.</b> <b>Vigía:</b> mientras viva, tus soldados no ganan los bonos de flanco, apoyo, avivar, blanco fijo ni todos juntos.','<b>Armor 2.</b> <b>Lookout:</b> while it lives, your soldiers get no Flank, Support, Stoke, Pinned target or Bunched up bonuses.']}});
if(T.viejos)[[1,1,['Saqueador infectado','Zapador infectado','Médico infectado']],[1,2,['Bruto','Desmembrado','Tanquista infectado','Zapador infectado']],
 [2,0,['Saqueador infectado','Zapador infectado','Médico infectado']],[2,1,['Artillero blindado','Adiestrador','Camillero infectado','Desmembrado','Alambrado','Bruto']],
 [2,2,['Paracaidista infectado','Sargento infectado','Centinela','Experimento fugado','Alambrado','Adiestrador']]].forEach(([m,t,L])=>POZO_M[m][t].push(...L));
const vigia=()=>!!C&&vivos().some(z=>kz(z).vigia),desmN=()=>C?Math.min(2,vivos().filter(z=>kz(z).manos).length):0;
// daño directo al líder o a un soldado (lo que no pasa por el ataque normal de un zombi)
function heroDa(d){if(!C||P.fin)return true;const a=Math.min(C.heroCob||0,d);C.heroCob-=a;d-=a;if(d<=0)return false;P.salud-=d;P.stats.heridas=(P.stats.heridas||0)+d;pintar();if(!turbo)splat('heroe','−'+d,'txt');if(P.salud<=0){P.salud=0;acabar('caiste');return true}return false}
function solDa(v,d){if(!v||!v.s||v.s.hp<=0||d<=0)return;v.s.hp-=d;herSuma(v.s,d);if(v.s.hp<=0){if(puedeGrave(v))tumba(v);else{cta('cc',v.pancho?'pancho':v.cl);caer(v)}}pintar();if(!turbo)splat('u'+v.s.id,'−'+d,'txt')}
async function puasDa(z,n){const q=C.quien;P.reac[z.n]=1;if(q==='heroe'){aviso(D(`Las púas del Alambrado te devuelven ${n}.`,`The Barbed One's wire deals ${n} back to you.`));heroDa(n);return}if(!q||!q.s||q.s.hp<=0)return;aviso(D(`Las púas del Alambrado le devuelven ${n} a ${corto(q.s.nom)}.`,`The Barbed One's wire deals ${n} back to ${corto(q.s.nom)}.`));solDa(q,n);if(!turbo)await espera(260)}
// ---------- BLINDAJE ENEMIGO (0.54, 17-dic). Raúl: «ocupamos uno que les dé blindaje como yo a mis soldados» ----------
// arte de Raúl del 17-dic (original .png en compu, copia ligera en movil/)
Object.assign(Z_EXTRA,{
 'Portaescudos infectado':{n:'Portaescudos infectado',en:'Shield bearer',vida:10,atq:2,img:artArch('z-portaescudos')},
 'Furriel infectado':{n:'Furriel infectado',en:'Quartermaster',vida:8,atq:1,img:artArch('z-furriel')}});
Object.assign(ZC,{
 'Portaescudos infectado':{escudo:1,x:['<b>Escudo de trinchera:</b> mientras viva, cada golpe a los demás de su agrupación hace <b>1 menos</b> (perforar lo ignora). Al morir suelta el escudo: el soldado del frente de su sector gana <b>Blindaje 1</b> el resto de la pelea.','<b>Trench shield:</b> while it lives, every hit on the rest of its cluster deals <b>1 less</b> (piercing ignores it). When it dies it drops the shield: the front soldier of its sector gains <b>Armor 1</b> for the rest of the fight.']},
 'Furriel infectado':{furriel:2,x:['<b>Reparte cascos:</b> al empezar cada ronda le pone un casco a <b>2 zombis</b> de la mesa (los que más pegan): <b>Blindaje 2</b> esa ronda. Si lo suprimes o lo matas, los cascos se caen.','<b>Hands out helmets:</b> at the start of each round it puts a helmet on <b>2 zombies</b> on the table (the hardest hitters): <b>Armor 2</b> that round. Suppress it or kill it and the helmets fall off.']}});
if(T.escudos){POZO_M[1][2].push('Portaescudos infectado');POZO_M[2][1].push('Portaescudos infectado','Furriel infectado');POZO_M[2][2].push('Portaescudos infectado','Furriel infectado')}
// casco del Furriel: vale mientras ese Furriel viva y no esté suprimido
const cascoZ=z=>{if(!C||!z.casco)return 0;const f=vivos().find(x=>x.id===z.casco);return f&&!(f.supr>0)?kz(f).furriel:0};
function furReparte(){if(!C)return;vivos().forEach(z=>{z.casco=0});const fs=vivos().filter(z=>kz(z).furriel);if(!fs.length)return;const ya=new Set();
 for(const f of fs){const c=vivos().filter(z=>z!==f&&!ya.has(z.id)&&!z.jefe&&!kz(z).mula).sort((a,b)=>(atqZ(b)-atqZ(a))||(a.hp/a.max-b.hp/b.max)).slice(0,2);
  c.forEach(z=>{z.casco=f.id;ya.add(z.id)});if(c.length){P.reac[f.n]=1;aviso(D(`El Furriel le pone casco a ${c.map(z=>z.nom||z.n).join(' y ')}: Blindaje 2 esta ronda.`,`The Quartermaster helmets ${c.map(z=>z.nom||z.n).join(' and ')}: Armor 2 this round.`))}}}
// escudo que suelta el Portaescudos: Blindaje 1 al soldado del frente de su sector
function escSuelta(z,g){const gs=C.grupos.filter(x=>x===g||x.some(y=>y.hp>0)),gi=gs.indexOf(g),col=gi<0?1:Math.min(gi,2),u=enPie().find(x=>x.pos===col&&!x.pancho)||enPie().find(x=>x.pos<3&&!x.pancho);if(!u)return;u.fijo=(u.fijo||0)+1;
 aviso(D(`${corto(u.s.nom)} levanta el escudo del Portaescudos: Blindaje 1 el resto de la pelea.`,`${corto(u.s.nom)} picks up the Shield bearer's shield: Armor 1 for the rest of the fight.`));if(!turbo)splat('u'+u.s.id,D('ESCUDO','SHIELD'),'txt')}
const _pz={};[3,4,5].forEach(n=>{if(!POZO_M[n])POZO_M[n]=[0,1,2].map(t=>[...new Set(POZO_M[1][t].concat(POZO_M[2][t]))])});
function mapaPozo(t){const n=Math.min(mapaN(),T.mapas),key=n+'|'+t+'|'+T.mapas+'|'+(T.bestia3?1:0);if(_pz[key])return _pz[key];
 const own=(POZO_M[n]||POZO_M[1])[t].concat(T.bestia3?(POZO_B3[n]||POZO_B3[1])[t]:[]),pv=n>1&&POZO_M[n-1]?POZO_M[n-1][t]:null,nx=n<T.mapas&&POZO_M[n+1]?POZO_M[n+1][t]:null,o=[];
 [[own,pv&&nx?.6:pv?.7:nx?.9:1],[pv,.3],[nx,.1]].forEach(([l,p])=>{if(l){const c=Math.max(1,Math.round(p*180/l.length));l.forEach(x=>{for(let i=0;i<c;i++)o.push(x)})}});return _pz[key]=o}
function m2Golpe(z,k,obj,d){if(!(d>0))return;
 if(k.roba&&C.muni>0){const q=Math.min(C.muni,k.roba);C.muni-=q;P.reac[z.n]=1;aviso(D(`El Carroñero te arranca ${q} de munición.`,`The Scavenger rips ${q} ammo off you.`));if(!turbo)splat('muni','−'+q,'txt')}
 if(k.corta&&PRF[obj.cl]==='senal'&&!obj.pancho){C.corte=C.ronda;P.reac[z.n]=1;aviso(D('El Cortacables le corta la línea a tu Señalero: la próxima ronda tienes 1 de Mando menos.','The Wire cutter cuts your Signalman\'s line: next round you have 1 less Command.'))}}
function pagaM(v){if(C&&vivos().some(z=>kz(z).pagador)){P.reac['Pagador']=1;return Math.max(0,v-T.pagaMenos)}return v}
function usuraPon(){C.usuK=null;const us=vivos().find(z=>kz(z).usura);if(!us||C.silencio===C.ronda-1||hayTel())return;let b=null;C.mano.forEach(k=>{const c=CARTAS[k];if(c&&c.m>0&&(!b||c.m>CARTAS[b].m))b=k});
 if(b){C.usuK=b;P.reac[us.n]=1;aviso(D(`El Usurero cobra interés: ${CARTAS[b].n[0]} cuesta 1 de Mando más esta ronda.`,`The Usurer charges interest: ${CARTAS[b].n[1]} costs 1 more Command this round.`))}}
function usuraDe(c){return C&&C.usuK&&CARTAS[C.usuK]===c&&vivos().some(z=>kz(z).usura)?1:0}
function blancos(z,gi){const k=kz(z);if(T.bestia3&&!(z.prov>0)){const b=blancosB3(z,k);if(b)return b}const c=blancos0(z,gi);if(z.prov>0||!c.length)return c;
 if(k.botas){const pie=enPie().filter(u=>!u.oculto),oc=pie.filter(u=>!u.usado);if(oc.length&&oc.length<pie.length)return oc}   // si todos actuaron (o nadie todavía), ataca como cualquiera
 if(k.corta){const s2=c.filter(u=>PRF[u.cl]==='senal'&&!u.pancho);if(s2.length)return s2}
 return c}
// ---- ABADDON, EL HERALDO: demonio del mapa 2 (en el juego principal: pega 5 e ignora tu Cobertura; aquí además anuncia dónde cae el cielo) ----
const ABADDON={n:'Abaddon, el Heraldo',en:'Abaddon, the Herald',img:'z-anomalia.jpg',anom:'heraldo',vida:64,atq:4,jefe:1,x:['<b>Demonio del mapa 2.</b> Pega desde arriba: su golpe <b>ignora el blindaje y los sacos</b>. Cada 2 rondas <b>el ojo de su anillo se abre sobre un puesto</b>: al final de esa ronda le caen <b>6</b> a quien esté parado ahí, sin blindaje que valga. Mueve a tu gente: tú decides quién lo recibe, o deja el puesto vacío. A media vida <b>abre el abismo</b> y sube otra horda. Ningún golpe le quita más de un tercio de su vida. Si Abaddon cae, los demás huyen.','<b>Demon of map 2.</b> He strikes from above: his blow <b>ignores armor and sandbags</b>. Every 2 rounds <b>the eye in his ring opens over a post</b>: at the end of that round whoever stands there takes <b>6</b>, and no armor helps. Move your men: you decide who takes it, or leave the post empty. At half health he <b>opens the abyss</b> and another horde climbs out. No single hit takes more than a third of his health. If Abaddon falls, the rest flee.']};
DEMS[2]=ABADDON;ZC[ABADDON.n]={perf:1,x:ABADDON.x};
// ---- 17-dic · MAPAS 3 A 5: los jefes son las anomalías del juego principal (arte y voz ya hechos) ----
const AZAZEL={n:'Azazel, el Acechador',en:'Azazel, the Stalker',img:'z-acechador.jpg',anom:'acechador',vida:90,atq:6,jefe:1,x:['<b>Demonio del mapa 3.</b> <b>Se esconde una ronda sí y otra no:</b> esa ronda no se le puede apuntar ni le llegan las explosiones, y cuando ataca va por <b>tu soldado con menos vida</b>, esté donde esté. Al atacar se deja ver hasta la ronda siguiente. Con un <b>Rastreador</b> en pie no se puede esconder. Ningún golpe le quita más de un tercio de su vida. Si Azazel cae, los demás huyen.','<b>Demon of map 3.</b> <b>He hides every other round:</b> that round he cannot be targeted and blasts do not reach him, and when he attacks he goes for <b>your soldier with the least health</b>, wherever he stands. Once he attacks he shows himself until the next round. With a <b>Tracker</b> standing he cannot hide. No single hit takes more than a third of his health. If Azazel falls, the rest flee.']};
const LEGION={n:'Legión, el Espejo',en:'Legion, the Mirror',img:'z-espejo.jpg',anom:'espejo',vida:80,atq:4,jefe:1,x:['<b>Demonio del mapa 4.</b> Cada 2 rondas <b>copia a uno de los zombis de la mesa</b>: el Reflejo entra a su agrupación con la vida completa (hasta 3). <b>Mientras tenga Reflejos vivos, cada golpe que le das le hace la mitad.</b> Primero rompe los espejos. Ningún golpe le quita más de un tercio de su vida. Si Legión cae, los demás huyen.','<b>Demon of map 4.</b> Every 2 rounds he <b>copies one of the zombies on the table</b>: the Reflection joins his cluster at full health (up to 3). <b>While he has living Reflections, every hit on him deals half.</b> Break the mirrors first. No single hit takes more than a third of his health. If Legion falls, the rest flee.']};
const ENTIDAD={n:'La Entidad',en:'The Entity',img:'z-entidad.jpg',anom:'entidad',vida:90,atq:4,jefe:1,x:['<b>El final del camino.</b> Su golpe <b>ignora el blindaje y los sacos</b>. Cada 2 rondas <b>se desdobla</b>: deja un Eco en su agrupación (hasta 3). <b>Cada Eco vivo le suma 1 a su golpe.</b> Ningún golpe le quita más de un tercio de su vida. Si la Entidad cae, los demás se apagan.','<b>The end of the road.</b> Her blow <b>ignores armor and sandbags</b>. Every 2 rounds she <b>splits</b>: she leaves an Echo in her cluster (up to 3). <b>Every living Echo adds 1 to her blow.</b> No single hit takes more than a third of her health. If the Entity falls, the rest go dark.']};
DEMS[3]=AZAZEL;DEMS[4]=LEGION;DEMS[5]=ENTIDAD;ZC[AZAZEL.n]={x:AZAZEL.x};ZC[LEGION.n]={x:LEGION.x};ZC[ENTIDAD.n]={perf:1,x:ENTIDAD.x};
if(!ZOMBIS.find(z=>z.n==='Eco')&&!Z_EXTRA['Eco'])Z_EXTRA['Eco']={n:'Eco',en:'Echo',vida:6,atq:2,img:'z-entidad.jpg'};
ZC['Eco']=ZC['Eco']||{x:['<b>Eco:</b> una copia de la Entidad. Mientras viva, ella pega 1 más. No vuelve a la horda.','<b>Echo:</b> a copy of the Entity. While it lives, she hits 1 harder. It does not return to the horde.']};
const esAza=z=>!!(z&&z.jefe&&z.anom==='acechador'&&z.hp>0),azaEsc=z=>esAza(z)&&z.ocu===3,esLeg=z=>!!(z&&z.jefe&&z.anom==='espejo'&&z.hp>0),esEnt=z=>!!(z&&z.jefe&&z.anom==='entidad'&&z.hp>0);
const legN=()=>C?vivos().filter(x=>x.refl).length:0,ecoN=()=>C?vivos().filter(x=>x.eco).length:0,entMas=z=>esEnt(z)?ecoN():0,demHabl=z=>!!z&&(z.anom==='acechador'||z.anom==='espejo');
function azaBlanco(){const c=enPie().filter(u=>!u.oculto);if(!c.length)return [];const m=Math.min(...c.map(u=>u.s.hp));return [elige(c.filter(u=>u.s.hp===m))]}
function azaSale(z){z.ocu=0;P.reac[z.n]=1;aviso(D('¡Azazel sale de las sombras justo detrás de ti!','Azazel steps out of the shadows right behind you!'));if(!turbo)splat(z.id,D('TE ENCONTRÓ','FOUND YOU'),'txt')}
function entPresenta(jz){aviso(D('«La puerta es para ti. Solo para ti. Ellos ya murieron: no pueden cruzar. Si te quedas con ellos, tendrás que pasar sobre mí.»','“The door is for you. Only for you. They are already dead: they cannot cross. If you stay with them, you will have to go through me.”'),1)}
function dmCopia(z,nom,marca){const g=grupoDe(z);if(!g||!nom)return null;const c=zom(nom,C.noche);c[marca]=1;g.push(c);llegan([[c]]);return c}
async function dmRondaX(){const r=C.ronda;
 const a=vivos().find(esAza);if(a){if(r%T.azaCada===1){if(enPie().some(u=>u.cl==='rastreador'&&!u.pancho)){if(a.ocu===3)a.ocu=0;aviso(D('Azazel quiere esconderse, pero tu Rastreador no le pierde el rastro.','Azazel tries to hide, but your Tracker never loses his trail.'))}
   else if(a.ocu!==3){a.ocu=3;aviso(D('Azazel se mete en las sombras: esta ronda no se le puede apuntar.','Azazel slips into the shadows: he cannot be targeted this round.'));pintar();if(!turbo){splat(a.id,D('SE ESCONDE','HIDES'),'txt');await espera(600)}}}}
 const l=vivos().find(esLeg);if(l&&r>=2&&r%T.legCada===0&&legN()<T.legMax){const f=vivos().filter(x=>!x.jefe&&!x.refl&&!JO_Z[x.n]),nom=f.length?elige(f).n:elige(pozo(2).filter(x=>!(ZC[x]||{}).cad));const c=dmCopia(l,nom,'refl');
   if(c){aviso(D(`Legión se mira en ${esc(c.nom||c.n)} y sale otro igual: un Reflejo. Mientras tenga Reflejos, tus golpes le hacen la mitad.`,`Legion looks into ${esc(c.nom||c.n)} and an identical one steps out: a Reflection. While he has Reflections, your hits deal half.`));pintar();if(!turbo){splat(c.id,D('REFLEJO','REFLECTION'),'txt');await espera(700)}}}
 const e=vivos().find(esEnt);if(e&&r>=2&&r%T.entCada===0&&ecoN()<T.entMax){const c=dmCopia(e,'Eco','eco');
   if(c){aviso(D(`La Entidad se desdobla: deja un Eco. Cada Eco vivo le suma 1 a su golpe (${ecoN()}).`,`The Entity splits: she leaves an Echo. Every living Echo adds 1 to her blow (${ecoN()}).`));pintar();if(!turbo){splat(c.id,D('ECO','ECHO'),'txt');await espera(700)}}}}

const esHer=z=>!!(z&&z.jefe&&z.anom==='heraldo'&&z.hp>0);
function dmPresenta(jz){if(turbo)return;if(jz.anom==='entidad')return entPresenta(jz);aviso(D('Yo anuncio lo que viene. Siempre lo he anunciado. Mira hacia arriba.','I announce what is coming. I always have. Look up.'),1)}
async function dmRonda(){if(C&&!P.fin&&C.tipo==='jefe')await dmRondaX();if(!C)return;const z=C&&vivos().find(esHer);if(!z||P.fin)return;const r=C.ronda;
 if(!C.abismo&&z.hp<=z.max/2){C.abismo=1;const h=grupos(Array.from({length:T.herHorda},()=>elige(pozo(2).filter(x=>!(ZC[x]||{}).cad))),C.noche);C.grupos.push(...h);llegan(h);
  aviso(D('Abaddon abre el abismo: sube otra horda.','Abaddon opens the abyss: another horde climbs out.'));pintar();if(!turbo){sfxS('z-heraldo-aparece');tiembla(2);await banner(D('SE ABRE EL ABISMO','THE ABYSS OPENS'),'rojo',1)}}
 if(r>=2&&r%T.herCada===0){const c=enPie();if(c.length){const u=elige(c);C.anun={pos:u.pos,r};
   aviso(D(`El ojo del anillo se abre sobre ${corto(u.s.nom)}: al final de esta ronda caen ${T.herDano} en ese puesto. Mueve a quien quieras que lo reciba.`,`The eye in the ring opens over ${corto(u.s.nom)}: at the end of this round ${T.herDano} falls on that post. Move whoever you want to take it.`));
   pintar();if(!turbo){sfxS('z-heraldo-ataca');onda('u'+u.s.id,'#ffd27a');splat('u'+u.s.id,D('EL OJO','THE EYE'),'txt');await espera(900)}}}}
async function dmGolpeOjo(){const a=C.anun;if(!a||a.r!==C.ronda)return;C.anun=null;const jz=vivos().find(esHer);if(!jz)return;const v=enPie().find(u=>u.pos===a.pos);
 if(!v){aviso(D('El cielo cae en un puesto vacío.','The sky falls on an empty post.'));pintar();if(!turbo){tiembla(1);await espera(520)}return}
 let d=T.herDano;if(v.casco&&d>=4){d=2;v.casco=0;v.cascoU=1}
 aviso(D(`¡El cielo cae sobre ${corto(v.s.nom)}! ${d}, sin blindaje que valga.`,`The sky falls on ${corto(v.s.nom)}! ${d}, and no armor helps.`));if(!turbo){sfxS('z-heraldo-ataca');tiembla(2);await espera(260)}
 cta('zd',jz.n,d);v.s.hp-=d;herSuma(v.s,d);if(v.s.hp<=0){if(puedeGrave(v))tumba(v);else{cta('zk',jz.n);cta('cc',v.pancho?'pancho':v.cl);caer(v)}}if(!turbo)splat('u'+v.s.id,'−'+d,'txt');pintar();if(!turbo)await espera(420)}
// ---- el loop: cae el demonio → estás otra vez en el búnker, como si nada; afuera el camino ya es otro ----
function entreMapas(){P.loop={n:P.mapa.n,dia:P.dia,dem:demCorto()};P.fuera=false;fase='entre';MAPA.carta=false;son(()=>sonarMus('victoria'));guardar();pintar()}
function pEntre(){const R=P.premio||{},L=P.loop||{},n=L.n||mapaN(),atr=(L.dia||P.dia)-T.meta*n,dem=L.dem||demCorto(),asc=(R.nuevos||[]).filter(x=>x[1]==='rg').map(x=>P.plantel.find(s=>s.id===x[0])).filter(Boolean);
 const x=`<p>${D(`${esc(dem)} cayó el <b>día ${L.dia}</b> (meta: día ${T.meta*n}). ${atr>0?`Vas atrasado ${atr} días.`:'Vas a tiempo.'}`,`${esc(dem)} fell on <b>day ${L.dia}</b> (target: day ${T.meta*n}). ${atr>0?`You are ${atr} days behind.`:'You are on time.'}`)}</p>`+
  (R.vuelven&&R.vuelven.length?`<p>${D('Los nombres vuelven a la lata','The names return to the tin')}: <b>${R.vuelven.map(s=>esc(s.nom)).join(', ')}</b>.</p>`:'')+
  (asc.length?`<p>${D('Ascensos','Promotions')}: <b>${asc.map(s=>esc(corto(s.nom))+' → '+s.rg).join(', ')}</b>.</p>`:'')+
  `<p>${D('Das un paso sobre lo que queda de él… y estás otra vez frente a la puerta del búnker. El Intendente no levanta la vista: «Ya volviste.» Nadie pregunta nada. Nadie recuerda nada. Afuera, el camino ya es otro.','You take one step over what is left of him… and you are standing at the bunker door again. The Quartermaster does not look up: “You\'re back.” Nobody asks. Nobody remembers. Outside, the road is already a different one.')}</p>`+
  `<p>${D('Sigue','Next')}: <b>${D('MAPA','MAP')} ${n+1}/5 · ${D(...MAPAS[n+1])}</b></p>`;
 return `<div class="cModal" style="position:relative;flex:1;min-height:0;background:none"><div class="caja"><h2>${esc(dem.toUpperCase())} ${D('CAYÓ','HAS FALLEN')}</h2>${x}<div class="ops"><button class="oro" data-a="carta">${D('VER LA CARTA','SEE THE MAP')}</button><button class="rojo" data-a="otroMapa">${D('SEGUIR','GO ON')}</button></div></div></div>`}
function sigMapa(){if(!P||!P.loop||P.fin)return;herMapa();(P.stats.mapaDia=P.stats.mapaDia||[]).push(P.dia);const n=P.mapa.n+1;P.loop=null;P.premio=null;MAPA.carta=false;if(T.volver)hechosGuarda();P.frente=n;P.mapa=genMapa(n);P.pos='ini';P.limpios=[];P.hoy=0;P.marcha=0;P.otear=1;P.miradas=0;nieblaIni();
 regresar(false);if(P.fin)return;
 P.nota.unshift(D(`<b>MAPA ${n} de 5 · ${MAPAS[n][0]}.</b> ${demCorto()} espera al final del camino.`,`<b>MAP ${n} of 5 · ${MAPAS[n][1]}.</b> ${demCorto()} waits at the end of the road.`));guardar();pintar()}
// lo que les pasa al llegar o al empezar cada ronda (lo llama llegan(), una vez por zombi y ronda)
function llegaM1(z,g){if(z.hp<=0)return;const k=kz(z);if(k.cava&&z.tierra==null)z.tierra=1;
 if(k.madre){if(z.vioR!=null&&z.vioR<C.ronda&&z.camR!==C.ronda&&C.silencio!==C.ronda-1&&g.filter(x=>x.hp>0).length<T.madreTope){z.camR=C.ronda;g.push(zom('Ratas de trinchera',C.noche));P.reac[z.n]=1;aviso(D('La Madre de ratas suelta otra camada.','The Rat mother drops another litter.'))}if(z.vioR==null)z.vioR=C.ronda}}

// ---------- ASCENSOS Y PASIVAS POR RANGO (0.19, 15-dic) ----------
// Aprobado por Raúl (doc «Enemigos por mapa, cartas nuevas y pasivas por rango»): cada soldado nace con 3 pasivas de rango,
// 2 sorteadas de la bolsa de su FAMILIA y 1 de la bolsa GENERAL. Se abren en orden al llegar a rango C, B y A; un S trae además
// la tercera (la general) mejorada. Se asciende por peleas terminadas con vida (T.ascPel); a S solo llega quien esté en la mesa
// cuando cae un jefe (el del mapa o el oculto). Tandas 1 y 2: 40 de familia + 10 generales; las dos que llevan off:1 (Pies firmes, Guardaespaldas) siguen en espera
// y no entran al sorteo. Hoy hay una clase por familia; cuando existan los otros tipos heredan la bolsa de su familia.
// Perilla T.rangos: con ?prueba viene en 0 para no mover las pruebas viejas.
const PRF={senalero:'senal',tirador:'tir',granadero:'gra',lanzallamas:'lan',escopetero:'esc',ametrallador:'ame',zapador:'zap',camillero:'san'};
const PR={
 // rara y de cualquier familia: no sale del sorteo normal; ocupa el primer lugar (se abre en rango C) con probabilidad T.gustoRaro y no les toca a las armas de agrupación
 sulugar:{f:'x',n:['En su sitio','Right where he belongs'],x:['En su puesto preferido, el bono vale el doble.','At his favorite post, the bonus is doubled.']},
 // Tiradores
 puntoalto:{f:'tir',n:['Punto alto','High ground'],x:['Desde atrás hace 1 más.','Deals 1 more from the rear.']},
 cabeza:{f:'tir',n:['A la cabeza','Headshot'],x:['Contra un zombi con la vida completa hace 2 más.','Deals 2 more to a zombie at full health.']},
 untiro:{f:'tir',n:['Un tiro, una baja','One shot, one kill'],x:['Si mata de un solo disparo recuperas 1 de Mando. Una vez por ronda.','If he kills with a single shot you get 1 Command back. Once per round.']},
 halcon:{f:'tir',n:['Ojo de halcón','Hawk eye'],x:['Si va en la salida, el informe antes de la pelea identifica a un zombi más.','If he is in the outing, the report before the fight identifies one more zombie.']},
 contratiro:{f:'tir',n:['Contratiro','Counter-shot'],x:['Una vez por pelea, al zombi que le pegue de lejos le devuelve su disparo.','Once per fight he shoots back at a zombie that hits him from range.']},
 // Granaderos
 mecha:{f:'gra',n:['Mecha corta','Short fuse'],x:['Sus explosiones hacen 1 más.','His blasts deal 1 more.']},
 onda:{f:'gra',n:['Onda','Shockwave'],x:['Los que sobreviven a su granada pegan 1 menos esa ronda.','Those who survive his grenade hit 1 less that round.']},
 recoge:{f:'gra',n:['Recoge lo que hay','Scavenger'],x:['Si va en la salida, empiezas cada pelea con 5 de munición.','If he is in the outing, you start each fight with 5 ammo.']},
 brazo:{f:'gra',n:['Brazo largo','Long arm'],x:['Sus explosiones le hacen 1 también a la agrupación vecina.','His blasts also deal 1 to the neighboring cluster.']},
 cuidado:{f:'gra',n:['Con cuidado','Careful hands'],x:['Sus explosiones no activan lo malo: el Portador no suelta Caminantes.','His blasts do not trigger the bad stuff: the Carrier spawns no Walkers.']},
 // Lanzallamas
 mechalenta:{f:'lan',n:['Mecha lenta','Slow burn'],x:['Lo que él prende pierde 1 más por ronda.','What he sets alight loses 1 more per round.']},
 cortina:{f:'lan',n:['Cortina de fuego','Wall of fire'],x:['Mientras esté en pie, los zombis que arden pegan 1 menos.','While he stands, burning zombies hit 1 less.']},
 ceniza:{f:'lan',n:['Ceniza','Ashes'],x:['Mientras esté en pie, lo que muere ardiendo no se levanta ni renace.','While he stands, what dies burning does not rise again.']},
 tanque:{f:'lan',n:['Tanque lleno','Full tank'],x:['Su primer ataque de la pelea no gasta munición.','His first attack of the fight uses no ammo.']},
 cauteriza:{f:'lan',n:['Cauteriza','Cauterize'],x:['Al atacar le quita el sangrado a un compañero vecino.','When he attacks he stops a neighbor\'s bleeding.']},
 // Escopeteros
 meladebes:{f:'esc',n:['Me la debes','Payback'],x:['2 más contra el zombi que le pegó la ronda anterior.','2 more against the zombie that hit him last round.']},
 culatazo:{f:'esc',n:['Culatazo','Rifle butt'],x:['El zombi al que le apunta, si sobrevive, ataca con 1 menos esa ronda.','The zombie he aims at, if it survives, attacks with 1 less that round.']},
 cartucho:{f:'esc',n:['Cartucho en el bolsillo','Spare shell'],x:['Una vez por pelea dispara aunque no alcance la munición.','Once per fight he fires even when ammo is short.']},
 limpia:{f:'esc',n:['Limpia trincheras','Trench sweeper'],x:['Si mata, el daño que sobra pasa al siguiente de la agrupación.','If he kills, the leftover damage carries to the next in the cluster.']},
 tapon:{f:'esc',n:['Tapón','Stopper'],x:['Mientras esté al frente, nadie se cuela por su sector.','While he is at the front, nobody slips through his sector.']},
 // Ametralladores
 sostenido:{f:'ame',n:['Fuego sostenido','Sustained fire'],x:['1 más por cada ronda seguida disparando, hasta 2. Se pierde si se mueve o deja de disparar.','1 more per consecutive round firing, up to 2. Lost if he moves or stops firing.']},
 artillero:{f:'ame',n:['Pulso de artillero','Gunner\'s nerve'],x:['1 más contra agrupaciones de 3 o más.','1 more against clusters of 3 or more.']},
 emplazado:{f:'ame',n:['Emplazado','Dug in'],x:['1 de blindaje mientras no se mueva en la pelea.','1 armor as long as he does not move during the fight.']},
 barrido:{f:'ame',n:['Barrido','Sweep'],x:['Su ráfaga suprime también a la agrupación vecina.','His burst also suppresses the neighboring cluster.']},
 caliente:{f:'ame',n:['Cañón caliente','Hot barrel'],x:['A la tercera ronda seguida disparando, su ataque prende.','On his third consecutive round firing, his attack ignites.']},
 // Zapadores
 terreno:{f:'zap',n:['Buen terreno','Good ground'],x:['Al entrar pone un saco más.','On entry he lays one more sandbag.']},
 alambre2:{f:'zap',n:['Segundo alambre','Second wire'],x:['Al entrar tiende alambre de púas en su puesto.','On entry he strings barbed wire on his post.']},
 pala:{f:'zap',n:['Pala afilada','Sharpened spade'],x:['2 más contra los suprimidos y los que arden.','2 more against suppressed or burning zombies.']},
 tunel:{f:'zap',n:['Túnel','Tunnel'],x:['Una vez por ronda cambia de puesto con un compañero sin gastar Mando.','Once per round he swaps posts with a comrade at no Command cost.']},
 desactivador:{f:'zap',n:['Desactivador','Defuser'],x:['El Dinamitero que lo alcanza no explota.','A Dynamiter that reaches him does not blow up.']},
 // Sanitarios
 buenojo:{f:'san',n:['Buen ojo','Sharp eye'],x:['Al empezar la pelea, el compañero más herido recupera 1.','When the fight starts, the most wounded comrade recovers 1.']},
 vendaje:{f:'san',n:['Vendaje preventivo','Field dressing'],x:['A quien cura le da 1 de blindaje esa ronda.','Whoever he heals gets 1 armor that round.']},
 bolsallena:{f:'san',n:['Bolsa llena','Full kit'],x:['Una vez por pelea, curar no gasta Mando.','Once per fight, healing costs no Command.']},
 palabras:{f:'san',n:['Últimas palabras','Last words'],x:['Mientras esté en pie, si cae un compañero todos hacen 1 más el resto de la pelea.','While he stands, if a comrade falls everyone deals 1 more for the rest of the fight.']},
 triage:{f:'san',n:['Triage','Triage'],x:['Al curar a un herido de gravedad lo levanta con 2 más de vida.','Healing a gravely wounded man gets him up with 2 more health.']},
 // Señaleros
 bengala2:{f:'senal',n:['Segunda bengala','Second flare'],x:['Su bengala recarga una ronda antes.','His flare recharges one round sooner.']},
 linea:{f:'senal',n:['Línea abierta','Open line'],x:['Si va en la salida, tu primera mano trae una carta más.','If he is in the outing, your first hand has one more card.']},
 luz:{f:'senal',n:['Luz roja','Red light'],x:['Mientras esté en pie, los zombis que jala una bengala reciben 1 más de cada soldado.','While he stands, zombies lured by a flare take 1 more from each soldier.']},
 clave:{f:'senal',n:['Clave','Code word'],x:['Una vez por pelea, la primera orden que juegues cuesta 1 de Mando menos.','Once per fight, the first order you play costs 1 less Command.']},
 corre:{f:'senal',n:['Corre y avisa','Runner'],x:['Al entrar, el siguiente de la fila entra con él.','When he enters, the next man in line enters with him.']},
 // Bolsa general (la tercera, la que mejora en rango S)
 veterano:{f:'g',n:['Veterano','Veteran'],x:['1 más de vida máxima.','1 more max health.'],s:['2 de vida máxima en vez de 1.','2 max health instead of 1.']},
 buenpulso:{f:'g',n:['Buen pulso','Steady hand'],x:['1 más en su primer ataque de cada pelea.','1 more on his first attack of each fight.'],s:['2 más en vez de 1.','2 more instead of 1.']},
 comepoco:{f:'g',n:['Come poco','Light eater'],x:['Si va en la salida, 1 de cada 4 paradas no gasta ración.','If he is in the outing, 1 in 4 stops costs no ration.'],s:['1 de cada 3.','1 in 3.']},
 nocturno:{f:'g',n:['Ojo nocturno','Night eyes'],x:['De noche los zombis no le pegan de más.','At night zombies do not hit him harder.'],s:['Y de noche él hace 1 más.','And at night he deals 1 more.']},
 pato:{f:'g',n:['Sangre de pato','Thick blood'],x:['No sangra.','He does not bleed.'],s:['Y 1 más de vida máxima.','And 1 more max health.']},
 estomago:{f:'g',n:['Estómago de hierro','Iron stomach'],x:['El ácido le dura una ronda menos.','Acid lasts one round less on him.'],s:['El ácido no le hace nada.','Acid does nothing to him.']},
 hermano:{f:'g',n:['Hermano de armas','Brother in arms'],x:['1 más si el de al lado es de su misma familia.','1 more if the man beside him is of his own family.'],s:['2 más en vez de 1.','2 more instead of 1.']},
 ultimo:{f:'g',n:['Último en caer','Last man standing'],x:['Si es el único en pie: 2 más de daño y 1 de blindaje.','If he is the only one standing: 2 more damage and 1 armor.'],s:['3 más de daño en vez de 2.','3 more damage instead of 2.']},
 madrugador:{f:'g',n:['Madrugador','Early riser'],x:['En la ronda 1 actúa sin gastar Mando.','In round 1 he acts without spending Command.'],s:['También en la ronda 2.','In round 2 as well.']},
 pies:{f:'g',off:1,n:['Pies firmes','Firm footing'],x:['No lo pueden mover ni empujar.','He cannot be moved or pushed.']},
 guardaespaldas:{f:'g',off:1,n:['Guardaespaldas','Bodyguard'],x:['Una vez por pelea recibe el golpe que iba para ti.','Once per fight he takes the hit meant for you.']},
 manosrapidas:{f:'g',n:['Manos rápidas','Quick hands'],x:['Una vez por pelea ataca y se resguarda en la misma ronda.','Once per fight he attacks and takes cover in the same round.']}};
function prN(s){return T.rangos&&s&&s.pr?({C:1,B:2,A:3,S:3})[s.rg]||0:0}
function prTiene(s,k){if(!T.rangos||!s||!s.pr||fatBl(s,'pr:'+k))return false;const i=s.pr.indexOf(k);return i>=0&&i<prN(s)}
function tieneP(u,k){return !!u&&!u.pancho&&!!u.s&&prTiene(u.s,k)}
function nvP(u,k){return tieneP(u,k)?(u.s.rg==='S'&&PR[k].f==='g'?2:1):0}
// lo que se aplica una sola vez al soldado (vida máxima): se ajusta por diferencia, así sirve al nacer, al ascender y al cargar partida
function prAplica(s){if(!T.rangos||!s||!s.pr)return;const S=s.rg==='S',q=(prTiene(s,'veterano')?(S?2:1):0)+(S&&prTiene(s,'pato')?1:0),d=q-(s.prHp||0);if(d){s.hpMax+=d;s.hp=Math.max(s.caido?0:1,s.hp+d);s.prHp=q}}
function prPon(s){if(!T.rangos||!s||s.pr)return s;const de=f=>Object.keys(PR).filter(k=>PR[k].f===f&&!PR[k].off);
 s.pr=baraja(de(PRF[s.cl]||'g').filter(k=>prVale(s.cl,k))).slice(0,2).concat([elige(de('g'))]);if(T.gusto&&!CL[s.cl].area&&Math.random()<T.gustoRaro)s.pr[0]='sulugar';prAplica(s);return s}
// ---------- XP POR MÉRITO Y HERIDAS POR DÍAS (etapa 87, v0.99.9, 19-dic-2026). Perillas T.xp y T.herida ----------
// Pedido de Raúl: «al final todos suben al mismo tiempo y los rangos no tienen sentido». Ahora cada quien gana lo que hace, sin tope,
// con los puntos saliendo arriba de su carta, y la barra de rango es larga (T.xpSube). A rango S se sigue llegando igual: estar en la mesa cuando cae un jefe.
//  · baja común +10, élite +30, jefe +50 · curar +10 · dar sacos, cubrir a un vecino o jalar un zombi con la bengala +5
//  · estar en la mesa y salir vivo +10 · destacado de la pelea +20 · lo que mata el héroe o una trampa no le da XP a nadie
//  · lo que remata el fuego o el sangrado es del último soldado que hirió a ese zombi
// s.xp = barra hacia el siguiente rango; s.xpT = total ganado en la campaña (de ahí saldrán los puntos para subir el arma).
// HERIDAS: al ganar, el que recibió daño por la mitad de su vida o más tiene T.herMitad de salir herido (1 día); el que cayó herido de gravedad, T.herGrave (2 días).
// «Duro de roer» (carácter bueno) baja ese riesgo a la tercera parte. Con un Camillero vivo, la herida de 2 días se queda en 1. Nunca más de T.herTope heridos a la vez.
// Los días cuentan desde hoy: 1 = se pierde lo que falta de la salida y vuelve mañana; 2 = tampoco sale mañana.
const XP_T={baja:['baja','kill'],elite:['élite','elite'],jefe:['jefe','boss'],cura:['cura','heal'],apoyo:['apoyo','support'],vive:['sale vivo','made it out'],mvp:['destacado','standout'],mis:['misión','mission']};
const xpNec=s=>(T.xp&&T.rangos&&s&&T.xpSube[s.rg])||0;
const XPB={},XPT={};
function xpDa(u,n,por){if(!T.xp||!n||!u)return;const s=u.s||u;if(!s||s.caido||STAFF[s.cl])return;s.xp=(s.xp||0)+n;s.xpT=(s.xpT||0)+n;
 if(C){const g=C.xpG=C.xpG||{},o=g[s.id]=g[s.id]||{t:0,p:{}};o.t+=n;o.p[por]=(o.p[por]||0)+1}
 if(!turbo&&C&&fase==='pelea'){const id=s.id;XPB[id]=(XPB[id]||0)+n;clearTimeout(XPT[id]);XPT[id]=setTimeout(()=>{const v=XPB[id];delete XPB[id];if(C&&fase==='pelea')splat('u'+id,'+'+v+' XP','xp')},420)}}
function xpBaja(z){if(!T.xp||!C)return;let u=C.quien&&C.quien.s?C.quien:null;if(!u&&!C.quien&&C.tick&&z.xpU!=null)u=C.mesa.find(x=>x.s.id===z.xpU&&!x.s.caido)||null;if(!u)return;
 xpDa(u,z.jefe?T.xpJefe:z.elite?T.xpElite:T.xpBaja,z.jefe?'jefe':z.elite?'elite':'baja')}
// al ganar: el bono por salir vivo, el destacado y el resumen que enseña la pantalla de premio
function xpFin(R){if(!T.xp||!C)return;const van=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido);
 van.forEach(s=>{if(s.hp>0&&C.mesa.some(u=>u.s===s))xpDa(s,T.xpVive,'vive')});
 const g=C.xpG||{},top=van.filter(s=>g[s.id]&&g[s.id].t>T.xpVive).sort((a,b)=>g[b.id].t-g[a.id].t)[0];if(top)xpDa(top,T.xpMvp,'mvp');
 R.xp=van.filter(s=>g[s.id]).map(s=>({id:s.id,t:g[s.id].t,p:Object.assign({},g[s.id].p),mvp:!!top&&top===s})).sort((a,b)=>b.t-a.t)}
function xpResumen(R){if(!T.xp||!R||!R.xp||!R.xp.length)return '';const pl=(n,k)=>k==='vive'||k==='mvp'?D(...XP_T[k]):n+' '+D(...XP_T[k])+(n>1&&k!=='apoyo'?'s':'');
 return `<div class="xpR"><b>${D('Experiencia de la pelea','Experience from the fight')}</b>${R.xp.map(o=>{const s=P.plantel.find(q=>q.id===o.id);if(!s)return '';const nec=xpNec(s);
  return `<p class="${o.mvp?'mvp':''}"><i>${o.mvp?'★':''}</i><b>${esc(corto(s.nom))}</b> <u>+${o.t} XP</u> <small>${['jefe','elite','baja','cura','apoyo','vive','mvp'].filter(k=>o.p[k]).map(k=>pl(o.p[k],k)).join(' · ')}</small>${nec?`<em>${s.xp||0}/${nec} → ${RG[RG.indexOf(s.rg)+1]}</em>`:''}</p>`}).join('')}</div>`}
const xpBar=s=>{const n=xpNec(s);return n?`<i class="xpb" title="XP ${s.xp||0}/${n}"><u style="width:${Math.max(0,Math.min(100,Math.round((s.xp||0)*100/n)))}%"></u></i>`:''};
const xpTxt=s=>{if(s&&STAFF[s.cl])return ofiTxt(s);if(!T.xp||!T.rangos||!s)return '';const n=xpNec(s);return `<p><b>XP:</b> ${n?`${s.xp||0} / ${n} ${D('para rango','to rank')} ${RG[RG.indexOf(s.rg)+1]}`:s.rg==='A'?D('rango A. A rango S solo llega quien esté en la mesa cuando caiga un jefe.','rank A. Only those on the table when a boss falls reach rank S.'):D('rango máximo.','top rank.')} <small>(${D('ganado en total','earned in total')}: ${s.xpT||0})</small></p>`};
// --- heridas por días ---
const herido=s=>!!T.herida&&!!s&&!s.caido&&s.hdia!=null&&!!P&&P.dia<=s.hdia;
const herDias=s=>herido(s)?s.hdia-P.dia+1:0;
const herSuma=(s,d)=>{if(C&&s&&d>0){const r=C.rec=C.rec||{};r[s.id]=(r[s.id]||0)+d}};
function camIniPon(){if(!P||!T.camBunker||P.camIni||!Array.isArray(P.plantel))return;P.plantel.filter(s=>s.cl==='camillero').forEach(c=>{const vivo=!c.caido,iba=P.van.indexOf(c.id),res=P.res===c.id;
  if(vivo){const us=P.plantel.map(s=>s.nom),q=sold(us.includes(CAP_NOM)?elige(APELLIDOS.filter(a=>!us.includes(a))):CAP_NOM,'capellan',c.rg);['xp','xpT','gasto','pel','asc','graves'].forEach(k=>{if(c[k]!=null)q[k]=c[k]});if(c.arma!=null)q.arma=c.arma;q.hp=Math.max(1,Math.min(q.hpMax,c.hp));if(c.hdia!=null)q.hdia=c.hdia;
   P.plantel.push(q);if(iba>=0)P.van[iba]=q.id;if(res)P.res=q.id;['xp','xpT','gasto','arma','gp','gm','gx','hdia','graves'].forEach(k=>{delete c[k]});c.pel=0;c.hp=c.hpMax}
  staffPon(c)});P.camIni=1}
function herArregla(){if(!P||P.herFix||!Array.isArray(P.plantel))return;if(!((P.stats||{}).heridasC>0))P.plantel.forEach(q=>{if(q.her>0){if(P.dia<=q.her)q.hdia=q.her;q.her=0}});P.herFix=1}
function herFin(nuevos){if(!T.herida||!C||!P)return;const cam=vivosP().some(s=>s.cl==='camillero');
 P.van.slice().map(id=>P.plantel.find(s=>s.id===id)).forEach(s=>{if(!s||s.caido||!(s.hp>0))return;
  if(P.plantel.filter(q=>herido(q)).length>=T.herTope||P.van.filter(id=>vivosP().some(q=>q.id===id)).length<=2)return;
  const gr=!!(C.cayoG&&C.cayoG[s.id]),rec=(C.rec&&C.rec[s.id])||0;let p=gr?T.herGrave:rec*2>=s.hpMax?T.herMitad:0;if(!p)return;if(s.car==='duro'){p*=T.herDuro;if(!s.carV)s.carV=1}
  if(Math.random()>=p)return;let n=gr?2:1;if(cam&&n>1)n=1;s.hdia=P.dia+n-1;P.van=P.van.filter(i=>i!==s.id);if(P.res===s.id)P.res=null;P.stats.heridos=(P.stats.heridos||0)+1;nuevos.push([s.id,'her'])})}
const herTxt=s=>herido(s)?`<p><b>${D('Herido','Wounded')}.</b> ${herDias(s)>1?D('No puede salir hoy ni mañana.','He cannot go out today or tomorrow.'):D('No puede salir hoy; vuelve mañana.','He cannot go out today; he is back tomorrow.')}</p>`:'';
function asciende(s,nuevos){const n0=prN(s),v=RG[RG.indexOf(s.rg)+1],dh=HP[v]-HP[s.rg];s.rg=v;s.asc=0;s.hpMax+=dh;s.hp+=dh;prAplica(s);P.stats.ascensos=(P.stats.ascensos||0)+1;
 nuevos.push([s.id,'rg']);if(prN(s)>n0)nuevos.push([s.id,'pr'])}
function ascenso(s,nuevos,jefe){if(!T.rangos||!s||s.caido)return;
 if(T.xp){for(let q=0;q<5;q++){const need=T.xpSube[s.rg];if(!need||(s.xp||0)<need)break;s.xp-=need;asciende(s,nuevos)}if(s.rg==='A'&&jefe)asciende(s,nuevos);return}
 s.asc=(s.asc||0)+1;const need=T.ascPel[s.rg];if(!((need&&s.asc>=need)||(s.rg==='A'&&jefe)))return;asciende(s,nuevos)}
function sostB(u){const r=C.ronda;return u.ultAt===r-1?Math.min(2,u.sost||0):u.ultAt===r?Math.min(2,Math.max(0,(u.sost||0)-1)):0}
// bono parejo al daño (no depende de a quién le tire). Va fuera del multiplicador del carácter, así el porqué siempre cuadra.
function prD(u,area,tipo){if(!T.rangos||!u||u.pancho||!C||!u.s||!u.s.pr)return 0;let b=0;const n=k=>nvP(u,k),pie=enPie();
 if(n('puntoalto')&&u.pos>=3)b+=1;
 if(n('buenpulso')&&!u.ataco)b+=n('buenpulso');
 if(n('hermano')&&pie.some(x=>x!==u&&(ADY[u.pos]||[]).includes(x.pos)&&PRF[x.cl]===PRF[u.cl]))b+=n('hermano');
 if(n('ultimo')&&pie.length===1&&pie[0]===u)b+=1+n('ultimo');

 if(n('mecha')&&tipo==='expl')b+=1;
 if(n('nocturno')===2&&C.noche)b+=1;
 if((C.caidos||[]).length&&pie.some(x=>tieneP(x,'palabras')))b+=1;
 return (area?carMit(b):b)+(n('sostenido')?sostB(u):0)}   // Fuego sostenido va entero: es de un arma de agrupación y ya está medido para ella
// bono según a quién le tire
function prZ(u,z,area){if(!T.rangos||!u||u.pancho||!z||!C||!u.s||!u.s.pr)return 0;let b=0;
 if(tieneP(u,'cabeza')&&z.hp>=z.max)b+=2;
 if(tieneP(u,'meladebes')&&u.pegoZ===z.id&&u.pegoR===C.ronda-1)b+=2;
 if(tieneP(u,'pala')&&(z.supr>0||z.quema>0))b+=2;
 if(tieneP(u,'artillero')&&(grupoDe(z)||[]).filter(x=>x.hp>0).length>=3)b+=1;
 if(z.prov>0&&enPie().some(x=>tieneP(x,'luz')))b+=1;
 return area?carMit(b):b}
function prB(u){if(!T.rangos||!u||!C||!u.s||!u.s.pr)return 0;return (tieneP(u,'emplazado')&&!u.seMovio?1:0)+(tieneP(u,'ultimo')&&enPie().length===1&&enPie()[0]===u?1:0)}
function prNoc(u,d){return C&&C.noche&&tieneP(u,'nocturno')?Math.max(0,d-T.nocheAtq):d}
function prMun(u,m){u.cartVa=0;if(!m)return m;if(tieneP(u,'tanque')&&!u.ataco)return 0;if(tieneP(u,'cartucho')&&!u.cart&&C.muni<m){u.cartVa=1;return 0}return m}
const hayCeniza=()=>!!C&&enPie().some(x=>tieneP(x,'ceniza')||(!x.pancho&&!!CL[x.cl].salta)),prLinea=()=>!!C&&C.cola.concat(C.mesa).some(u=>tieneP(u,'linea'));
function prComePoco(){if(!T.rangos)return false;const L=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0&&prTiene(s,'comepoco'));if(!L.length)return false;
 if(Math.random()>=(L.some(s=>s.rg==='S')?1/3:.25))return false;P.stats.comePoco=(P.stats.comePoco||0)+1;return true}
// al empezar la pelea: Buen ojo y Recoge lo que hay
function prInicio(ord){if(!T.rangos)return;if(ord.some(s=>prTiene(s,'recoge')))C.muni+=5;
 const bo=ord.find(s=>prTiene(s,'buenojo'));if(bo){const h=ord.filter(s=>s!==bo&&s.hp>0&&s.hp<s.hpMax).sort((a,b)=>a.hp/a.hpMax-b.hp/b.hpMax)[0];if(h)h.hp++}}
// al terminar de atacar: banderas de la pelea y lo que deja el golpe
async function prTrasAtq(u,z,gran,g,area){if(!C||!T.rangos||!u||u.pancho)return;const r=C.ronda;
 if(u.ultAt!==r){u.sost=(u.ultAt===r-1?(u.sost||0):0)+1;u.ultAt=r}u.ataco=1;
 if(!area&&z&&z.hp>0&&tieneP(u,'culatazo'))z.supr=(z.supr||0)+1;
 if(gran&&tieneP(u,'onda'))g.forEach(x=>{if(x.hp>0)x.supr=(x.supr||0)+1});
 const G=u.gsAt||[],i=u.giAt,vec=i>=0?(G[i+1]||G[i-1]||[]).filter(x=>x.hp>0&&vivos().includes(x)):[];
 if(area&&CL[u.cl].supr&&tieneP(u,'barrido'))vec.forEach(x=>{x.supr=Math.max(x.supr||0,1)});
 if(area&&tieneP(u,'caliente')&&u.sost>=3)g.forEach(x=>{if(x.hp>0)x.quema=Math.max(x.quema||0,T.quemaR)});
 if(tieneP(u,'cauteriza')){const v=enPie().find(x=>x!==u&&(ADY[u.pos]||[]).includes(x.pos)&&x.sangra>0);if(v){v.sangra=0;if(!turbo)splat('u'+v.s.id,D('CAUTERIZA','CAUTERIZED'),'cura')}}
 if(gran&&tieneP(u,'brazo'))for(const x of vec)await golpe(x,1,'expl')}
async function prLimpia(z,tipo,gL){const u=C&&C.quien;if(!u||!u.s||C.area||C.limp||!(z.hp<0)||!tieneP(u,'limpia'))return;const nx=(gL||[]).find(x=>x!==z&&x.hp>0&&vivos().includes(x));if(!nx)return;
 C.limp=1;try{if(!turbo)splat(nx.id,D('LIMPIA','SWEEP'),'txt');await golpe(nx,-z.hp,tipo)}finally{if(C)C.limp=0}}
function prTunel(u,p){return tieneP(u,'tunel')&&u.tunR!==C.ronda&&enMesa().some(x=>x.pos===p&&x!==u&&x.s.hp>0)}
function prRap(u){return tieneP(u,'manosrapidas')&&!u.mrap&&u.ultAt===C.ronda&&u.s.hp>0}
const prClaveHay=()=>!!C&&!!T.rangos&&!C.claveU&&enPie().some(u=>tieneP(u,'clave')),prCostoVer=c=>Math.max(0,(c.m||0)-(c.m>0&&prClaveHay()?1:0))+usuraDe(c)+coroDe(c);
function prCosto(c){const v=prCostoVer(c);if(v<(c.m||0))C.claveU=1;return v}
function prUnTiro(u,z){if(z.hp>0||!tieneP(u,'untiro')||u.unT===C.ronda)return;u.unT=C.ronda;if(C.mando<T.mando){C.mando++;if(!turbo)splat('mando','+1','bloq')}}
function prFilas(u,L,area,tipo){if(!T.rangos||!u||u.pancho||!u.s||!u.s.pr)return;const n=k=>nvP(u,k),pie=enPie(),F=[],nm=k=>D(...PR[k].n);
 if(n('puntoalto')&&u.pos>=3)F.push([1,nm('puntoalto')]);
 if(n('buenpulso')&&!u.ataco)F.push([n('buenpulso'),nm('buenpulso')]);
 if(n('hermano')&&pie.some(x=>x!==u&&(ADY[u.pos]||[]).includes(x.pos)&&PRF[x.cl]===PRF[u.cl]))F.push([n('hermano'),nm('hermano')]);
 if(n('ultimo')&&pie.length===1&&pie[0]===u)F.push([1+n('ultimo'),nm('ultimo')]);

 if(n('mecha')&&tipo==='expl')F.push([1,nm('mecha')]);
 if(n('nocturno')===2&&C.noche)F.push([1,nm('nocturno')]);
 if((C.caidos||[]).length&&pie.some(x=>tieneP(x,'palabras')))F.push([1,nm('palabras')]);
 const tot=F.reduce((t,x)=>t+x[0],0);
 if(tot){if(area&&carMit(tot)!==tot)L.push(['+'+carMit(tot),F.map(x=>x[1]).join(', ')+D(' (a toda la agrupación: la mitad)',' (on a whole cluster: half)')]);else F.forEach(x=>L.push(['+'+x[0],x[1]]))}
 if(n('sostenido')&&sostB(u))L.push(['+'+sostB(u),nm('sostenido')])}
function prTxt(s){if(!T.rangos||!s||!s.pr)return '';if(s.pel<T.verRango)return `<p><b>${D('Pasivas de rango','Rank passives')}:</b> ${D('todavía no lo conoces lo suficiente.','you do not know him well enough yet.')}</p>`;const n=prN(s);
 return `<p><b>${D('Pasivas de rango','Rank passives')}</b> · ${n}/3</p>`+s.pr.map((k,i)=>{const p=PR[k],ab=i<n;return `<p class="${ab?'':'prX'}">${ab?'●':'○'} <b>${D(...p.n)}</b>${ab?'':' · '+D('se abre en rango ','opens at rank ')+'CBA'[i]}: ${D(...p.x)}${ab&&s.rg==='S'&&p.s?' <b>'+D('Rango S:','Rank S:')+'</b> '+D(...p.s):''}</p>`}).join('')+
  (T.xp?'':T.ascPel[s.rg]?`<p><small>${D('Asciende en','Promoted in')} ${Math.max(1,T.ascPel[s.rg]-(s.asc||0))} ${D('peleas más.','more fights.')}</small></p>`:s.rg==='A'?`<p><small>${D('A rango S solo llega quien esté en la mesa cuando caiga un jefe.','Only those on the table when a boss falls reach rank S.')}</small></p>`:'')}
function prLin(s){if(!T.rangos||!s||!s.pr||s.pel<T.verRango)return '';const n=prN(s);return s.pr.map((k,i)=>'<br>'+(i<n?'● <b>'+D(...PR[k].n)+'</b>: '+D(...PR[k].x):'<span class="prX">○ <b>'+D(...PR[k].n)+'</b> · '+D('rango ','rank ')+'CBA'[i]+'</span>')).join('')}
// ---------- CAMINOS OCULTOS Y JEFES OCULTOS (0.18, 15-dic) ----------
// Cada mapa esconde ramales que NO están en P.mapa.N/E: se sortean con el mapa y viven aparte, en P.mapa.S, hasta que el Explorador
// los encuentra al pararse en la casilla de donde salen. Así la niebla, el dibujo, el Explorador y el bot no los ven antes de tiempo.
// Uno de los ramales es la GUARIDA del jefe oculto del mapa. Uno por mapa: 1 Sacristán · 2 Trapero · 3 Gemelos · 4 Zancudo · 5 Payaso.
// Mientras la beta solo tenga el mapa 1, T.joRota=1 va rotando cuál de los cinco sale (uno distinto por campaña) para poder probarlos
// todos; ?jefe=payaso en la dirección fija uno. Con T.joRota=0 cada mapa saca el suyo.
// Cada jefe pelea distinto (inspirado en cómo lo hacen los jefes de Monster Train, Slay the Spire y Darkest Dungeon):
//  · Sacristán: manda desde un lado (no se le puede pegar), toca la campana y llega otro; baja cuando acabas con su horda; a media vida se retira una vez.
//  · Trapero: ladrón; cada ronda te quita una carta y con el costal lleno pega más.
//  · Gemelos: son dos; el que queda vivo levanta al otro si no lo tumbas a tiempo.
//  · Zancudo: uno solo, muy duro; su golpe ignora el blindaje y cada 2 rondas da un pisotón a todo el frente (si arde, no pisa).
//  · Payaso: con Payasitos en la mesa le pegan la mitad; a media vida se esconde tras el telón, manda más y vuelve más fuerte.
const JO={
 sacristan:{z:'El Sacristán',mapa:1,mus:'jefe-sacristan',sfx:'z-sacristan-aparece'},
 trapero:{z:'El Trapero',mapa:2,mus:'jefe-trapero',sfx:'z-trapero-aparece'},
 gemelos:{z:'Los Gemelos',mapa:3,mus:'jefe-gemelos',sfx:'z-gemelos-aparece'},
 zancudo:{z:'El Zancudo',mapa:4,mus:'jefe-zancudo',sfx:'z-zancudo-aparece'},
 payaso:{z:'El Payaso',mapa:5,mus:'payaso',sfx:'z-payaso-risa-1'}};
Object.assign(Z_EXTRA,{
 'El Sacristán':{n:'El Sacristán',en:'The Sexton',vida:34,atq:5,img:'j-sacristan.jpg',elite:1},
 'El Trapero':{n:'El Trapero',en:'The Rag Man',vida:52,atq:3,img:'j-trapero.jpg',elite:1},
 'Los Gemelos':{n:'Los Gemelos',en:'The Twins',vida:30,atq:3,img:'j-gemelos.jpg',elite:1},
 'El Zancudo':{n:'El Zancudo',en:'The Stilt Walker',vida:48,atq:5,img:'j-zancudo.jpg',elite:1},
 'El Payaso':{n:'El Payaso',en:'The Clown',vida:40,atq:4,img:'z-payaso.jpg',elite:1},
 'Payasito':{n:'Payasito',en:'Little Clown',vida:6,atq:2,img:'z-payasito.jpg'}});
Object.assign(ZC,{
 'El Sacristán':{err:1,x:['<b>Jefe oculto. Manda desde un lado:</b> empieza fuera de la mesa y ahí no se le puede pegar. Cada ronda toca la campana y llega otro zombi (hasta 5 en la mesa). Cuando acabas con su horda, <b>baja a pelear</b>. A media vida se regresa al campanario y llama a una horda más grande; la segunda vez que baja ya no se va.','<b>Hidden boss. Commands from the side:</b> he starts off the table, where he cannot be hit. Each round he rings the bell and another zombie comes (up to 5 on the table). Wipe out his horde and <b>he comes down to fight</b>. At half health he goes back to the belfry and calls a bigger horde; the second time he comes down, he stays.']},
 'El Trapero':{err:1,x:['<b>Jefe oculto. Ladrón:</b> cada ronda te quita una carta de la mano y la echa a su costal (vuelve a tu baraja al acabar la pelea). <b>Por cada 2 cartas en el costal pega 1 más</b> (hasta +3). Mientras más tardes, menos mano y más golpe.','<b>Hidden boss. Thief:</b> each round he takes a card from your hand into his sack (it returns to your deck when the fight ends). <b>For every 2 cards in the sack he hits 1 harder</b> (up to +3). The longer you take, the smaller your hand and the harder he hits.']},
 'Los Gemelos':{err:1,x:['<b>Jefe oculto. Son dos:</b> si matas a uno y el otro sigue vivo, lo levanta con media vida al terminar la ronda siguiente. Tienes que tumbar al segundo antes de que eso pase.','<b>Hidden boss. There are two:</b> kill one while the other lives and he raises him at half health when the next round ends. You must drop the second before that happens.']},
 'El Zancudo':{err:1,perf:1,x:['<b>Jefe oculto. Uno solo, muy duro:</b> su golpe ignora el blindaje y el parapeto. Cada 2 rondas da un <b>pisotón</b>: 2 a todos los del frente, sin blindaje que valga. <b>Si está ardiendo, no pisa.</b>','<b>Hidden boss. Just one, very tough:</b> his hit ignores armor and cover. Every 2 rounds he <b>stomps</b>: 2 to everyone in the front row, armor or not. <b>While he burns, he does not stomp.</b>']},
 'El Payaso':{err:1,telon:1,x:['<b>Jefe oculto. La función:</b> mientras haya un Payasito en la mesa, todo golpe le hace la mitad. A media vida se esconde tras el telón (ahí no se le puede pegar), manda 3 Payasitos y, mientras se ríe, robas una carta menos. Cuando caen, vuelve y pega 1 más.','<b>Hidden boss. The show:</b> while a Little Clown is on the table, every hit deals half to him. At half health he hides behind the curtain (he cannot be hit there), sends 3 Little Clowns and, while he laughs, you draw one card less. When they fall he comes back hitting 1 harder.']},
 'Payasito':{x:['Mientras viva, al Payaso le pegan la mitad.','While it lives, the Clown takes half damage.']}});
const joNom=k=>{const c=Z_EXTRA[JO[k].z];return D(c.n,c.en)},joPend=()=>!!(C&&C.lado&&C.lado.hp>0),joTier=c=>c<=2?0:c<=4?1:2;
function joCual(nm){const ks=Object.keys(JO),q=(location.search.match(/[?&]jefe=([a-z]+)/)||[])[1];if(q&&JO[q])return q;
 if(!T.joRota||T.mapas>1)return ks.find(k=>JO[k].mapa===nm)||(nm>2?elige(ks):ks[0]);if(turbo)return elige(ks);
 try{const i=(+(localStorage.getItem('nmd1944_jo')||-1)+1)%ks.length;localStorage.setItem('nmd1944_jo',i);return ks[i]}catch(e){return elige(ks)}}
function joJefe(k,noche){const z=zom(Z_EXTRA[JO[k].z],noche);z.capo=k;return z}
function joHorda(n,c,noche){return grupos(Array.from({length:n},()=>elige(pozo(joTier(c)))),noche)}
function joOlas(nd,noche){if(nd.dm)return [[[zom(Z_EXTRA[nd.dm],noche)],...joHorda(2,nd.c,noche)]];const k=nd.jo||'sacristan',c=nd.c,py=()=>zom(Z_EXTRA.Payasito,noche);
 if(k==='sacristan')return [joHorda(3,c,noche)];                      // él empieza a un lado: lo crea joIni
 if(k==='gemelos'){const a=joJefe(k,noche),b=joJefe(k,noche);a.nom=D('Gemelo zurdo','Left twin');b.nom=D('Gemelo diestro','Right twin');return [[[a,b]]]}
 if(k==='payaso')return [[[joJefe(k,noche)],[py(),py()]]];
 return [[[joJefe(k,noche)],...joHorda(2,c,noche)]]}
function joIni(n){if(n.dm){C.dmG=n.dm;P.stats.guaridas=(P.stats.guaridas||0)+1;C.capo=null;C.lado=null;son(()=>sonarMus('jefe'));return}const k=n.jo||'sacristan';C.jo=k;P.stats.guaridas=(P.stats.guaridas||0)+1;C.capo=C.olas.flat(2).find(z=>z.capo)||null;C.lado=null;
 if(k==='sacristan'){C.capo=joJefe(k,C.noche);C.lado=C.capo}
 son(()=>sonarMus(JO[k].mus))}
function joInforme(){const z=C.capo;if(!z)return '';return `<p><b>${esc(joNom(C.jo))}</b> · ${D('vida','health')} ${z.max} · ${D('pega','hits')} ${z.atq}. ${D(...ZC[JO[C.jo].z].x)}</p>`}
function joLadoTx(){return C.jo==='payaso'?D('TRAS EL TELÓN','BEHIND THE CURTAIN'):D('EN EL CAMPANARIO','IN THE BELFRY')}
function joLado(){const z=C&&C.lado;if(!z||!(z.hp>0))return '';
 return `<div class="grp lado"><span class="gl">${D('A UN LADO','ASIDE')}<i> ▸ ${D('INTOCABLE','UNTOUCHABLE')}</i></span><div class="ft z eli jlado" data-a="jlado" data-id="${z.id}" style="background-image:url(${z.img})${zBp(z)}"><b>${esc(nomZ(z))}</b><i class="cin t">${joLadoTx()}</i><span class="bd atq">${atqZ(z)}</span><span class="bd vid ${z.hp<z.max?'her':''}">${z.hp}</span></div></div>`}
function joInfo(){if(!C||!C.jo||!C.capo)return;modal={t:esc(joNom(C.jo)),img:C.capo.img,x:D(...ZC[JO[C.jo].z].x)};pintar()}
function joTag(z){if(!C||!C.jo||!z.capo)return '';const k=C.jo;
 if(k==='gemelos'){const d=(C.gemM||[]).find(x=>x.hp<=0);return d?`<i class="cin t">${D('LO LEVANTA EN','RAISES HIM IN')} ${Math.max(1,d.cayoR+2-C.ronda)}</i>`:''}
 if(k==='zancudo')return C.ronda%2&&!(z.quema>1)?`<i class="cin t">${D('PISA LA PRÓXIMA','STOMPS NEXT')}</i>`:'';
 if(k==='trapero')return (C.costal||[]).length?`<i class="cin g">${D('COSTAL','SACK')} ${C.costal.length}</i>`:'';
 if(k==='payaso')return vivos().some(x=>x.n==='Payasito')?`<i class="cin g">${D('LE PEGAN LA MITAD','TAKES HALF')}</i>`:'';
 return ''}
// lo que hace el jefe al empezar cada ronda (ya pasó el turno enemigo: lo que llegue ahora te deja una ronda para responder)
async function joRonda(){const k=C.jo,J=JO[k],z=C.capo,r=C.ronda;if(!z||P.fin)return;const nm=joNom(k).toUpperCase(),pausa=async ms=>{if(!turbo)await espera(ms)};
 const baja=async tx=>{C.lado=null;C.grupos.push([z]);z.bajo=r;P.visto[z.n]=1;aviso(tx);pintar();if(!turbo){sfxS(J.sfx);onda(z.id,'#ff6a4a');await banner(D(nm+' BAJA A PELEAR',nm+' COMES DOWN'),'rojo',1)}};
 const retira=async(tx,horda)=>{C.grupos=C.grupos.map(g=>g.filter(x=>x!==z)).filter(g=>g.length);C.lado=z;z.huyo=1;z.quema=0;z.prov=0;z.supr=0;z.marca=0;z.doble=0;C.grupos.push(...horda);llegan(horda);if(C.sel&&C.sel.t==='z')C.sel=null;aviso(tx);pintar();if(!turbo){sfxS(J.sfx);await banner(D(nm+' SE RETIRA',nm+' WITHDRAWS'),'rojo',1)}};
 if(k==='sacristan'){
  if(C.lado){
   if(!vivos().length)await baja(D('Ya no le queda quién pelee por él: el Sacristán baja del campanario.','Nobody is left to fight for him: the Sexton comes down from the belfry.'));
   else if(r>1&&vivos().length<T.joTope&&C.silencio!==r-1){const n=zom(elige(pozo(joTier(C.col)).filter(x=>!(ZC[x]||{}).cad)),C.noche);let g=C.grupos.find(g=>g.some(x=>x.hp>0)&&g.filter(x=>x.hp>0).length<T.grupo);if(!g){g=[];C.grupos.push(g)}g.push(n);llegan([g]);
    aviso(D('El Sacristán toca la campana: llega otro.','The Sexton rings the bell: another one comes.'));pintar();if(!turbo){sfxS('z-sacristan-ataca');onda(n.id,'#ffd27a');await espera(520)}}}
  else if(z.hp>0&&!z.huyo&&z.hp<=z.max/2)await retira(D('El Sacristán se regresa al campanario y llama a una horda más grande.','The Sexton goes back to the belfry and calls a bigger horde.'),joHorda(5,C.col,C.noche))}
 else if(k==='payaso'){
  if(C.lado){
   if(!vivos().length){z.atq++;await baja(D('Se acabó la función: el Payaso sale de atrás del telón, furioso.','The show is over: the Clown steps out from behind the curtain, furious.'))}
   else{C.menos=(C.menos||0)+1;aviso(D('El Payaso se ríe tras el telón: la próxima ronda robas una carta menos.','The Clown laughs behind the curtain: next round you draw one card less.'));pintar();if(!turbo){sfxS('z-payaso-risa-'+(1+rnd(2)));await espera(450)}}}
  else if(z.hp>0&&!z.huyo&&z.hp<=z.max/2)await retira(D('El Payaso se esconde tras el telón y manda a sus Payasitos.','The Clown hides behind the curtain and sends in his Little Clowns.'),[[0,0,0].map(()=>zom(Z_EXTRA.Payasito,C.noche))])}
 else if(k==='trapero'){
  if(z.hp>0&&r>1&&C.mano.length&&!hayTel()){const q=C.mano.splice(rnd(C.mano.length),1)[0];(C.costal=C.costal||[]).push(q);if(z.atq0==null)z.atq0=z.atq;z.atq=z.atq0+Math.min(3,Math.floor(C.costal.length/2));if(C.sel&&C.sel.t==='c')C.sel=null;
   aviso(D(`El Trapero echa tu ${CARTAS[q].n[0]} a su costal (${C.costal.length}).`,`The Rag Man drops your ${CARTAS[q].n[1]} into his sack (${C.costal.length}).`));pintar();if(!turbo){sfxS('z-trapero-ataca');onda(z.id,'#c9a227');await espera(520)}}}
 else if(k==='gemelos'){const vivo=vivos().find(x=>x.capo);
  for(const d of (C.gemM||[]).slice()){if(!vivo||r<d.cayoR+2)continue;d.hp=Math.ceil(d.max/2);d.quema=0;d.supr=0;d.prov=0;let g=grupoDe(vivo);if(!g){g=[];C.grupos.push(g)}g.push(d);C.gemM=C.gemM.filter(x=>x!==d);P.reac[d.n]=1;
   aviso(D('¡Su hermano lo levanta!','His brother pulls him back up!'));pintar();if(!turbo){sfxS('z-gemelos-aparece');onda(d.id,'#8fe07a');splat(d.id,D('SE LEVANTA','RISES'),'txt');await espera(650)}}}
 else if(k==='zancudo'){
  if(z.hp>0&&r>1&&r%2===0){
   if(z.quema>0){P.reac[z.n]=1;aviso(D('El Zancudo arde: no puede pisar.','The Stilt Walker is burning: he cannot stomp.'));pintar();await pausa(380)}
   else{const fr=enPie().filter(u=>u.pos<3);if(fr.length){aviso(D(`¡Pisotón! ${T.joPiso} a todos los del frente.`,`Stomp! ${T.joPiso} to everyone in the front row.`));if(!turbo){sfxS('z-zancudo-ataca');tiembla(2);await espera(260)}
     for(const v of fr){const d=T.joPiso;cta('zd',z.n,d);v.s.hp-=d;herSuma(v.s,d);if(v.s.hp<=0){if(puedeGrave(v))tumba(v);else{cta('zk',z.n);cta('cc',v.pancho?'pancho':v.cl);caer(v)}}if(!turbo)splat('u'+v.s.id,'−'+d,'txt')}
     pintar();await pausa(420)}}}}}
// ---- los ramales ----
Object.assign(NODO,{guarida:['GUARIDA','LAIR','e-trampa.jpg'],alijo:['ALIJO','CACHE','e-bunker.jpg'],reliquia:['RELIQUIA','RELIC','amu-moneda.jpg'],refugio:['REFUGIO','SHELTER','e-acorralado.jpg']});
// arte propio de cada casilla oculta: si el archivo existe en la carpeta, sustituye al provisional sin tocar código
['guarida','alijo','reliquia','refugio'].forEach(t=>{try{const im=new Image();im.onload=()=>{NODO[t][2]='e-'+t+'.jpg'};im.src='e-'+t+'.jpg'}catch(e){}});
function genSecretos(M,cols){const S=[];if(!T.ocultos)return S;
 const k=T.ocMin+rnd(T.ocMax-T.ocMin+1),lair=rnd(k),tipos=baraja(['alijo','reliquia','refugio']),cand=baraja(M.N.filter(n=>n.t!=='jefe'&&n.t!=='ini'&&n.c>=1&&n.c<=5)),lados={},usa={};
 const DMG=[];for(let i=0;i<k+DMG.length;i++){const dmN=i>=k?DMG[i-k]:null,esL=i===lair||!!dmN,a=cand.find(n=>!usa[n.id]&&(!esL||n.c>=2)&&!(lados[n.c+'a']&&lados[n.c+'b']));if(!a)continue;usa[a.id]=1;
  const ya=(a.r+1)/(a.k+1),lado=lados[a.c+'a']?'b':lados[a.c+'b']?'a':ya<.5||(ya===.5&&Math.random()<.5)?'a':'b';lados[a.c+lado]=1;
  const n={id:'s'+(i+1),c:a.c+.5,r:lado==='a'?1:12,k:14,t:esL?'guarida':tipos[i%tipos.length],sec:1};if(dmN)n.dm=dmN;else if(esL)n.jo=joCual(M.n);
  S.push({a:a.id,b:elige(cols[a.c+1]).id,n,v:0})}
 return S}
const ocPista=()=>!!P&&!!P.mapa&&(P.mapa.S||[]).some(s=>s.a===P.pos&&s.pista&&!s.v);
// al pararte en la casilla de origen el Explorador tira por cada ramal; forzar = BUSCAR EL PASO (gasta 1 de OTEAR LEJOS y lo encuentra seguro)
function buscaOcultos(n,forzar){const M=P.mapa,r=[];if(!T.ocultos||!M||!M.S||!n)return r;
 M.S.filter(s=>s.a===n.id&&!s.v).forEach(s=>{const p=forzar?1:(T.ocVe[RG.indexOf((P.expl||{}).rg||'E')]||0)+Math.max(0,(P.binos||2)-2)*T.ocLente;
  if(Math.random()<p){s.v=1;s.pista=0;M.N.push(s.n);M.E.push([s.a,s.n.id,2],[s.n.id,s.b,2]);(M.vis=M.vis||{})[s.n.id]=1;MAPA.nuevo[s.n.id]=Date.now();P.stats.ocultos=(P.stats.ocultos||0)+1;r.push(s)}else s.pista=1});
 return r}
function ocAlLlegar(n){const r=buscaOcultos(n);if(turbo)return;if(r.length){exDice('secreto',{luego:1});son(sVuelta)}else if(ocPista())exDice('pista',{luego:1})}
const SEC_FN={
 alijo(n){if(T.rarExp){const de=n&&n.sec?'alijo':'callejon',armas=RAR_OK.filter(k=>CARTAS[k]&&CARTAS[k].t==='arma'),tr=TRAMPAS.filter(k=>CARTAS[k]),ops=[conRar(elige(armas),de),conRar(elige(tr),de),evFuerte()];
   if(T.legend&&n&&n.sec){const L=legLibre();if(L)ops[0]=L}P.stats.alijos=(P.stats.alijos||0)+1;
   modal={t:n&&n.sec?D('ALIJO ESCONDIDO','HIDDEN CACHE'):D('ALIJO','CACHE'),img:NODO.alijo[2],x:n&&n.sec?D('Bajo unas tablas, un cajón que nadie volvió a reclamar. Aquí hay cosas que no salen en ninguna pelea. Llévate una carta.','Under some boards, a crate nobody came back for. There are things here no fight will give you. Take one card.'):D('Al fondo del callejón, un cajón con candado viejo. Aquí hay cosas que no salen en ninguna pelea. Llévate una carta.','At the end of the dead end, a crate with an old padlock. There are things here no fight will give you. Take one card.'),cartas:ops};return}
  const ops=baraja(['molotov','granada','humo','alambre','relevo','bayoneta','bengala','trazadora','botiquin','garand','mun20','sacos'].concat(CARTAS_T1,CARTAS_T2,T.legend?CARTAS_T3:[]).filter(k=>CARTAS[k])).slice(0,3);if(T.legend){const L=legLibre();if(L)ops[0]=L}for(let i=0;i<ops.length;i++)if(!ARMA_LEG.includes(ops[i]))ops[i]=conRar(ops[i],'alijo');
  modal={t:D('ALIJO ESCONDIDO','HIDDEN CACHE'),img:NODO.alijo[2],x:D('Bajo unas tablas, un cajón que nadie volvió a reclamar. Llévate una carta.','Under some boards, a crate nobody came back for. Take one card.'),cartas:ops}},
 reliquia(){const antes=(P.legado||[]).length;soltarAmu();const hay=(P.legado||[]).length>antes;if(!hay)P.rac+=4;
  modal={t:D('RELIQUIA','RELIC'),img:NODO.reliquia[2],x:hay?D('Alguien la dejó aquí con cuidado, envuelta en un pañuelo. Es un amuleto.','Someone left it here with care, wrapped in a handkerchief. It is an amulet.'):D('Ya cargas todos los amuletos que hay. Te llevas 4 raciones.','You already carry every amulet there is. You take 4 rations.')}},
 refugio(){if(!hayCama()){P.rac+=4;modal={t:D('REFUGIO','SHELTER'),img:NODO.refugio[2],x:D('Un sótano con huellas frescas, pero en tu pelotón ya no cabe nadie. Te llevas 4 raciones.','A cellar with fresh tracks, but your platoon is full. You take 4 rations.')};return}
  const q=recluta(T.pesoRefugio),s=sold(q.nom,q.cl,q.rg);P.plantel.push(s);let va=['',''];if(P.van.filter(id=>vivosP().some(x=>x.id===id)).length<T.salidaMax){P.van.push(s.id);va=[' Se suma a esta salida.',' He joins this outing.']}
  P.stats.refugio=(P.stats.refugio||0)+1;sfxS('medalla');
  modal={t:D('REFUGIO','SHELTER'),img:NODO.refugio[2],x:D(`En un sótano tapiado aguantaba <b>${esc(s.nom)}</b>, ${CL[s.cl].n[0].toLowerCase()}. Se nota que lleva tiempo peleando: no es ningún novato.${va[0]}`,`Holding out in a boarded-up cellar was <b>${esc(s.nom)}</b>, ${CL[s.cl].n[1].toLowerCase()}. You can tell he has been fighting a while: no rookie.${va[1]}`)}}};
// frases del Explorador al dar con un ramal (o al presentirlo). Solo texto: no tienen voz grabada, así que no tocan EX_DICE ni EX_T.
const EX_MAS={h:{nomira:[['Hoy ya no me dan los ojos para más.','My eyes are done for today.'],['Ya miré lo que pude. Lo demás, a ciegas.','I looked as much as I could. The rest, blind.']],
 secreto:[['Esperen. Aquí hay una vereda que no está en ningún mapa.','Hold up. There\'s a trail here that\'s on no map.'],['Miren esto: alguien tapó el paso con ramas. Hay camino detrás.','Look at this: someone blocked the way with branches. There\'s a path behind.'],['Por aquí pasó gente y no quería que se supiera.','People came through here and didn\'t want it known.'],['Un desvío. No sé a dónde lleva, pero alguien lo escondió por algo.','A side path. Don\'t know where it leads, but someone hid it for a reason.']],
 pista:[['Algo no cuadra aquí. Hay paso, pero no doy con él.','Something\'s off here. There\'s a way through, but I can\'t find it.'],['Huele a humo viejo. Hay algo cerca que no veo.','Smells like old smoke. Something\'s close that I can\'t see.'],['Denme un rato con los binoculares y lo encuentro.','Give me a while with the binoculars and I\'ll find it.']]},m:{nomira:[['Hoy ya no veo más. Decide tú.','No more looks today. Your call.'],['Se me acabó la luz para mirar. A ciegas o esperamos.','I am out of light to look. We go blind or we wait.']],
 secreto:[['Alto. Ramas cortadas a mano. Hay un paso escondido.','Halt. Branches cut by hand. There\'s a hidden way.'],['Tres huellas viejas y ninguna de regreso. Por aquí hay camino.','Three old tracks and none coming back. There\'s a path here.'],['Lo taparon mal. Vereda a la izquierda.','They covered it badly. Trail on the left.'],['Este paso no lo usa cualquiera. Alguien lo cuida.','Not just anyone uses this path. Someone keeps it.']],
 pista:[['Aquí falta algo. El monte no crece así solo.','Something\'s missing here. Brush doesn\'t grow like this on its own.'],['Hay rastro, pero se me corta. Necesito mirar con calma.','There\'s a trail, but I lose it. I need a slow look.'],['Algo escondieron cerca. Todavía no sé dónde.','They hid something near. I don\'t know where yet.']]}};
function musMapa(){if(turbo||!P||!P.fuera)return;const n=P.hoy>=diaMax()+P.marcha?'mapa-noche':T.musMapa&&multi()?'mapa-'+Math.min(5,mapaN()):'mapa',t=Date.now();if(MAPA.mus===n&&t-(MAPA.musT||0)<4000)return;MAPA.mus=n;MAPA.musT=t;son(()=>sonarMus(n))}
function zom(n,noche){const c0=typeof n==='string'?(ZOMBIS.find(z=>z.n===n)||Z_EXTRA[n]):n,c=ZMOD[c0.n]?Object.assign({},c0,ZMOD[c0.n]):c0,m=Math.round(c.vida*(noche&&!c.jefe?1+T.nocheHp:1)*(c.jefe?(T.libre?T.jefeLibre:1):mK(T.mapaHp)));
 return {id:'z'+(++zid),n:c.n,nom:c.en?D(c.n,c.en):null,img:c.img||ARTE[c.n],hp:m,max:m,atq:c.atq+(noche&&c.atq?T.nocheAtq:0)+(c.atq&&!c.jefe?mK(T.mapaAtq):0),prov:0,quema:0,supr:0,anom:c.anom||0,jefe:c.jefe||0,elite:c.elite||0,x:kz(c).x||(Array.isArray(c.x)?c.x:null)}}
const grupos=(a,noche)=>{const g=[];a=a.slice();while(a.length)g.push(a.splice(0,a.length===4?2:T.grupo).map(n=>zom(n,noche)));
 g.forEach(gr=>{for(let i=0;i<gr.length;i++){const z=gr[i];if(kz(z).cad&&!z.cad){const t=zom(z.n,noche);z.cad=t;t.cad=z;gr.splice(i+1,0,t);i++}else if(kz(z).cami&&!z.par){const t=zom(z.n,noche);z.par=t;t.par=z;gr.splice(i+1,0,t);i++}}});return g};
// qué zombis trae una pelea normal, por nombre: se tira al ver la casilla con los binoculares (queda guardado en ella) o, si nunca se vio, al llegar
function nombresOlas(tipo,col){const tier=col<=2?0:col<=4?1:2,toma=k=>Array.from({length:k},()=>elige(Math.random()<.3&&tier?pozo(tier-1):pozo(tier))),tot=(tipo==='emb'?T.zBase-1:T.zBase)+(T.libre?T.zLibre:0)+(P&&P.prox&&P.prox.z||0)+col+(ecl(1)?1:0)+mK(T.mapaZ),k1=Math.ceil(tot*.6);return [toma(k1),toma(tot-k1)]}
function genOlas(tipo,col,noche,nd){const tier=col<=2?0:col<=4?1:2,toma=k=>Array.from({length:k},()=>elige(Math.random()<.3&&tier?pozo(tier-1):pozo(tier)));
 if(tipo==='jefe'&&multi()&&mapaN()>1)return [[[jefeZ(noche)],...grupos(toma(2),noche)],grupos(toma(2),noche)];
 if(tipo==='jefe')return [[[jefeZ(noche)],...grupos(['Caminante','Perro infectado','Artillero blindado'],noche)],grupos(['Soldado infectado','Portador','Rezagado'],noche)];
 if(tipo==='oculto')return joOlas(nd,noche);
 if(tipo==='elite')return [[[elElite(tier,noche)],...grupos(toma(2),noche)],grupos(toma(2),noche)];
 const z=nd&&nd.z&&tipo!=='emb'?nd.z:nombresOlas(tipo,col);return [grupos(z[0],noche),grupos(z[1],noche)]}
function prepararPelea(n,tipo,noche){gxLimpia();const resEntra=resCubre();const van=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0);van.forEach(q=>cta('cf',q.cl));cta('pt',tipo);
 hePre();
 C={nodo:n.id,tipo,noche,col:n.c,olas:genOlas(tipo,n.c,noche,n),ola:1,grupos:[],orden:van.map(s=>s.id),ronda:0,mando:0,muni:0,mazo:baraja(P.mazo.slice()),mano:[],desc:[],mesa:[],cola:[],heroCob:0,sel:null,msg:'',dice:null,caidos:[],rac:0,suero:0,swap:null,swapO:null,form:armarForm(van),movio:false,mov:false};azarPon(C);C.resEntra=resEntra;C.olas.flat(2).forEach(z=>cta('zv',z.n));
 {const X=P.prox||{};C.evMuni=(X.muni||0)+((X.munN||0)>0?10:0);C.evMando=X.mando||0;if(X.d3)C.olas[0].forEach(g=>g.forEach(z=>{z.hp=Math.max(1,z.hp-3)}));P.prox=(X.munN||0)>1?{munN:X.munN-1}:{};
  P.plantel.forEach(q=>{q.evAhora=0});van.forEach(q=>{if(q.evNext){q.evAhora=q.evNext;delete q.evNext}})}
 C.grupos=C.olas[0];const todos=C.grupos.flat(),k=tipo==='emb'?0:Math.max(0,P.binos-(noche?1:0))+(van.some(s=>prTiene(s,'halcon'))?1:0);
 C.inf=baraja(todos.slice()).slice(0,k).map(z=>z.id);if(amu('perro'))todos.forEach(z=>{const q=kz(z);if((q.infil||q.cava||q.entierra||q.embos||z.ocu||z.tierra)&&!C.inf.includes(z.id))C.inf.push(z.id)});if(T.expPaga&&tipo!=='emb')todos.forEach(z=>{if(P.ident&&P.ident[z.n]&&!C.inf.includes(z.id))C.inf.push(z.id)});
 C.infTx=exLinea(todos.some(z=>C.inf.includes(z.id))?'informe':'informe_nada');if(MAPA.ciego&&tipo!=='emb'&&tipo!=='jefe')C.ciegoTx=exLinea('ciegas');MAPA.ciego=false;exSuena(C.ciegoTx||(C.infTx&&C.infTx.k==='informe_nada'?C.infTx:null));
 if(tipo==='rescate'&&hayCama())C.resc=recluta(PESO_RESCATE);
 if(tipo==='jefe')son(()=>sonarMus(multi()&&mapaN()>1?(demDef().anom==='entidad'?'entidad':'dem-'+demDef().anom):'jefe'));else if(T.musMapa&&multi()&&tipo!=='oculto'){MAPA.mus=null;son(()=>sonarMus('pelea-'+Math.min(5,mapaN())))}if(tipo==='oculto')joIni(n);C.presenta=tipo==='jefe';
 C.todos=todos.concat(C.olas.slice(1).flat(2)).map(z=>z.n);
 if(tipo==='emb'){fase='pelea';return empezar()}
 fase='informe';pintar()}
const vivos=()=>C.grupos.flat().filter(z=>z.hp>0),grupoDe=z=>C.grupos.find(g=>g.includes(z)),zPorId=id=>C.grupos.flat().find(z=>z.id===id);
const enPie=()=>C.mesa.filter(u=>u.s.hp>0);
// tendido = herido de gravedad (en 0, con reloj); enMesa = los que ocupan puesto: los de pie y los tendidos
const tendido=u=>!!u&&u.grave>0&&u.s.hp<=0,enMesa=()=>C.mesa.filter(u=>u.s.hp>0||u.grave>0);
// --- formación ---
const alcanza=u=>u.pancho?u.pos<3:SOLO_ATRAS[u.cl]?u.pos>=3:(u.pos<3||!CORTO[u.cl]||(u.s.pas==='boquilla'&&!fatBl(u.s,'pas:boquilla')));
function armarForm(van){const f={},lib=[0,1,2,3,4],toma=p=>{const i=lib.indexOf(p);if(i<0)return false;lib.splice(i,1);return true};
 for(const s of van)if(s.pto!=null&&toma(s.pto))f[s.id]=s.pto;
 for(const s of van){if(f[s.id]!=null)continue;const q=(ATRAS[s.cl]?[3,4,0,1,2]:[0,1,2,3,4]).find(x=>lib.includes(x));toma(q);f[s.id]=q}
 return f}
// puesto donde cae el que entra: el suyo si está libre; si alguien se lo ganó, el libre más cercano de su fila
function destino(q,tom){const lib=[0,1,2,3,4].filter(p=>!enMesa().some(u=>u.pos===p)&&!(tom&&tom.includes(p)));if(lib.includes(q.dest))return q.dest;
 const f=q.dest<3,peso=p=>((p<3)===f?0:5)+Math.abs(PCOL[p]-PCOL[q.dest]);return lib.sort((a,b)=>peso(a)-peso(b))[0]}
// a quién puede pegarle este zombi. Lista de candidatos: uno = fijo; varios = al azar entre ellos; vacía = te pega a ti
function blancos0(z,gi){const k=kz(z),pie=enPie(),vis=pie.filter(u=>!u.oculto),sec=Math.min(gi,2),sen=pie.find(u=>u.cl==='senalero'&&!u.pancho);
 if(z.prov>0&&sen)return [sen];if(!vis.length)return [];
 const fr=vis.filter(u=>u.pos<3),re=vis.filter(u=>u.pos>=3),cerca=c=>{const m=Math.min(...c.map(u=>Math.abs(PCOL[u.pos]-sec)));return c.filter(u=>Math.abs(PCOL[u.pos]-sec)===m)};
 if(k.dist)return vis;
 if(k.infil&&re.length)return cerca(re);
 if(k.brecha&&re.length&&!pie.some(u=>u.pos===sec))return cerca(re);
 return cerca(fr.length?fr:re)}
// lo que va a recibir cada quien si la ronda acabara ahora (sin contar lo que se decide al azar)
// TE REBASAN: de cada agrupación, tus soldados frenan a T.frena zombis por ronda; del siguiente en adelante se cuelan y te pegan a ti.
// Los que jaló la bengala no cuentan: esos van todos por el señalero. fr = cuántos de esta agrupación ya quedaron frenados en este turno.
const seCuela=(z,cs,fr)=>T.frena>0&&cs.length>0&&!cs.some(u=>u.pos<3&&tieneP(u,'tapon'))&&!(z.prov>0)&&!(C.ronda===1&&amu('eslabon'))&&!C.humoR&&fr>=T.frena+(C.aguanta?1:0)-(C&&C.susR===C.ronda?1:0)+(cs.length===1&&tiene(cs[0],'muro')?1:0)+(T.puesto&&cs.length===1&&cs[0].pos===1?1:0);
function amenazas(){const m={},cu={},gs=C.grupos.filter(g=>g.some(z=>z.hp>0));let heroe=0,hn=0;
 gs.forEach((g,gi)=>{let fr=0;g.forEach(z=>{if(z.hp<=0||noPega(z))return;const cs=blancos(z,gi),k=kz(z),d0=atqZ(z),cl=seCuela(z,cs,fr);
  if(!cs.length||cl){heroe+=d0;hn++;if(cl)cu[z.id]=1;return}
  if(!(z.prov>0))fr++;
  if(cs.length>1){cs.forEach(u=>(m[u.s.id]=m[u.s.id]||{d:0,n:0,q:0}).q=1);return}
  const u=cs[0],a=m[u.s.id]=m[u.s.id]||{d:0,n:0,q:0};a.n++;a.d+=pegaria(u,a,k.dinam&&tieneP(u,'desactivador')?0:d0,k.perf,parap(u,z));if(k.dinam&&!tieneP(u,'desactivador'))enPie().filter(x=>x!==u&&ADY[u.pos].includes(x.pos)).forEach(x=>{const b=m[x.s.id]=m[x.s.id]||{d:0,n:0,q:0},e=Math.max(0,T.dinamV-blindDe(x));if(e){b.n++;b.d+=e}});
  if(esMam(z)&&T.jefeDos){const vis=enPie().filter(x=>!x.oculto&&x!==u),f2=vis.filter(x=>x.pos<3),o2=f2.length?f2:vis;if(!o2.length){heroe+=d0;hn++}else if(o2.length===1){const b=m[o2[0].s.id]=m[o2[0].s.id]||{d:0,n:0,q:0};b.n++;b.d+=pegaria(o2[0],b,d0,0,0)}else o2.forEach(x=>(m[x.s.id]=m[x.s.id]||{d:0,n:0,q:0}).q=1)}})});
 b3Amen(m);
 if(C.anun&&C.anun.r===C.ronda&&vivos().some(esHer)){const v=enPie().find(u=>u.pos===C.anun.pos);if(v){const a=m[v.s.id]=m[v.s.id]||{d:0,n:0,q:0};a.n++;a.d+=v.casco?2:T.herDano}}
 return {m,heroe:Math.max(0,heroe-C.heroCob),hn,cu}}
function mover(u,p){if(!u||u.s.hp<=0||C.turnoZ||p==null||p===u.pos||p<0||p>4)return false;
 if(C.movio&&!(C.relevo>0)&&!(C.guia>0)&&!prTunel(u,p)){aviso(D('Ya moviste a alguien esta ronda.','You already moved someone this round.'));return false}
 if(C.mando<1&&!(C.relevo>0)&&!(C.guia>0)&&!prTunel(u,p)){aviso(D('No te queda Mando.','No Command left.'));return false}
 const v=enMesa().find(x=>x.pos===p&&x!==u),a=u.pos;if(prTunel(u,p))u.tunR=C.ronda;else if(C.guia>0){C.guia--;u.guiaR=C.ronda;if(v)v.guiaR=C.ronda}else if(C.relevo>0)C.relevo--;else{C.mando--;C.movio=true}C.mov=false;u.pos=p;if(v)v.pos=a;u.movR=C.ronda;if(v)v.movR=C.ronda;gustoPos(u,v);u.seMovio=1;u.sost=0;u.ultAt=-9;if(v){v.seMovio=1;v.sost=0;v.ultAt=-9}C.sel=null;son(sDesliz);sacosZap();ppTodos();
 aviso(v?D(`${corto(u.s.nom)} y ${corto(v.s.nom)} cambian de puesto.`,`${corto(u.s.nom)} and ${corto(v.s.nom)} swap posts.`):D(`${corto(u.s.nom)} pasa al ${PNOM[p][0]}.`,`${corto(u.s.nom)} moves to the ${PNOM[p][1]}.`));return true}
function aviso(t,dice){if(!C)return;if(dice)C.dice=t;else{const k=C.carAv;C.msg=k&&k.t!==t&&performance.now()-k.ms<1500?k.t+' · '+t:t}}
// sin munición: el contador se pone rojo y tiembla, tus cartas de munición brillan, suena el percutor en seco y sale el letrero
function faltaMun(n,donde){if(!C)return;aviso(D(`Falta munición: pide ${n}. Juega una carta de munición.`,`Not enough ammo: needs ${n}. Play an ammo card.`));if(turbo)return;C.sinMun=performance.now();sfxS('descolgar',1.25);if(donde)splat(donde,D('SIN MUNICIÓN','NO AMMO'),'txt no');
 setTimeout(()=>{if(C&&performance.now()-C.sinMun<1500)return;raiz.querySelectorAll('.cRec .plc.falta,.cMano.pide').forEach(e=>e.classList.remove('falta','pide'))},1560)}
async function accion(fn){if(ocupado)return;ocupado=true;pvPinta();try{await fn()}catch(e){console.error(e)}finally{ocupado=false;pintar()}}
async function empezar(){const ord=C.orden.map(id=>P.plantel.find(s=>s.id===id));
 ord.forEach(s=>s.pto=C.form[s.id]);
 C.cola=ord.map(s=>({s,cl:s.cl,pos:-1,dest:C.form[s.id],blind:0,fijo:(CL[s.cl].fijo||0)+(T.caracter&&(s.car==='curtido'&&!fatBl(s,'car:curtido'))?1:0),oculto:false,usado:false,gran:(CL[s.cl].gran||0)+((s.pas==='bolsa'&&!fatBl(s,'pas:bolsa'))||(s.pas==='caja'&&!fatBl(s,'pas:caja'))?1:0),traz:0,cd:0,pancho:false}));
 fase='pelea';if(T.pactos)pacEmpieza();if(amu('cartuchos'))C.muni+=10;if(T.trampas&&amu('brujula')){const L=C.mazo.filter(k=>CARTAS[k]&&CARTAS[k].t==='trampa');if(L.length){const k=elige(L);C.mazo.splice(C.mazo.indexOf(k),1);(C.tr=C.tr||[]).push({k,r:0});aviso(D(`La brújula rota: empiezas con ${CARTAS[k].n[0]} ya puesta.`,`The broken compass: you start with ${CARTAS[k].n[1]} already set.`))}}C.muni+=C.evMuni||0;prInicio(ord);if(C.tipo==='emb')aviso(D(`¡Emboscada! No hubo tiempo de mandar a ${esc((P.expl||{nom:'Hollis'}).nom)}.`,`Ambush! There was no time to send ${esc((P.expl||{nom:'Hollis'}).nom)} ahead.`));
 await nuevaRonda()}
async function nuevaRonda(){if(T.pactos)pacRonda();C.ronda++;C.mando=Math.max(1,T.mando-jamea()-(C.corte===C.ronda-1?1:0));C.mando0=C.mando;C.heroCob=0;C.sel=null;C.movio=false;C.mov=false;
 if((C.mort||[]).length){await morCae();if(await reviso())return}
 if(T.doctrinas&&await docInicio())return;
 if(C.ola<C.olas.length&&(!vivos().length||C.ronda>=(T.ola2-(T.libre?T.olaLibre:0))*C.ola+(amu('reloj')?1:0))){C.ola++;C.grupos=C.grupos.filter(g=>g.some(z=>z.hp>0)).concat(C.olas[C.ola-1]);aviso(D('¡Llega la segunda oleada!','The second wave is here!'));pintar();await banner(D('SEGUNDA OLEADA','SECOND WAVE'),'rojo')}
 C.mano=C.mano.filter(k=>!(CARTAS[k]&&CARTAS[k].menor));
 if(T.parque){const kk=(C.keepK||guardaAuto().map(i=>C.mano[i])).slice(0,T.guarda),q=[];for(const k of kk){const j=C.mano.indexOf(k);if(j>=0){q.push(k);C.mano.splice(j,1)}}C.desc.push(...C.mano);C.mano=q;C.keepK=null;fusLimpia();if(C.ronda>1&&C.muni>T.munTope)C.muni=T.munTope}
 else{C.desc.push(...C.mano);C.mano=[];fusLimpia()}   // sin la base nueva: mano nueva cada ronda
 const tope=Math.max(1,T.mano-(C.menos||0)-desmN()+(C.ronda===1&&prLinea()?1:0));C.menos=0;while(C.mano.length<tope){if(!C.mazo.length){if(!C.desc.length)break;C.mazo=baraja(C.desc);C.desc=[]}C.mano.push(C.mazo.pop())}
 if(T.menor&&CARTAS['menor_'+(P.heroe||'fusilero')])C.mano.push('menor_'+(P.heroe||'fusilero'));
 if(esH('medico')&&C.ronda>1){const q=enPie().filter(u=>u.s.hp<u.s.hpMax).sort((a,b)=>a.s.hp/a.s.hpMax-b.s.hp/b.s.hpMax)[0];if(q){q.s.hp++;const qi='u'+q.s.id;if(!turbo)setTimeout(()=>splat(qi,'+1','cura'),500)}}
 if(window.CAMP&&window.CAMP.alRonda)window.CAMP.alRonda();llegan(C.grupos);furReparte();if(T.trampas&&await trNuevos())return;if(T.doctrinas&&await docNuevos())return;if(C.ronda===1&&FXK())sfxS(C.tipo==='jefe'?'z-'+(demDef().anom||'hurtador')+'-aparece':C.jo?JO[C.jo].sfx:'grunido');if(C.ronda===1&&amu('baraja'))robar(2);if(C.ronda===1&&C.evMando){C.mando+=C.evMando;C.mando0=C.mando}
 for(let i=0,k=C.ronda===1?T.entra1:1;i<k&&C.cola.length;i++)await entra(C.cola.shift());
 alumbra();
 if(C.tipo==='jefe'&&C.ronda>=(ecl(5)?1:2)&&vivos().some(esMam)){const c=enPie().filter(u=>!u.pancho&&!u.s.noPancho);if(c.length){const u=elige(c),[dk,di]=elige(BELIAL_DICE),jz=vivos().find(z=>z.jefe);u.pancho=true;u.oculto=false;aviso(demLinea(dk,di),1);demVoz(jz,dk,di);pintar();onda('u'+u.s.id,'#ff6a4a');splat('u'+u.s.id,'PANCHO','txt');await espera(900);
  if(P.placas&&!C.placasU&&u.pancho){C.placasU=1;u.pancho=false;aviso(D(`Las placas de la cerca: ${corto(u.s.nom)} recuerda su nombre.`,`The tags on the fence: ${corto(u.s.nom)} remembers their name.`));if(!turbo)splat('u'+u.s.id,esc(corto(u.s.nom)),'txt');pintar()}}}
 {const jz=vivos().find(esMam);if(jz&&jz.hp<=jz.max/2&&C.mano.length){if(!C.fase2){C.fase2=1;aviso(D('Mammon abre su jaula: ahora también te quita una carta cada ronda.','Mammon opens his cage: now he also takes a card from you each round.'),1);pintar();await espera(turbo?0:1100)}const tq=T.trampas&&C.tr&&C.tr.length&&Math.random()<.5?C.tr.shift():null,k=tq?tq.k:C.mano.splice(rnd(C.mano.length),1)[0];(C.jaula=C.jaula||[]).push(k);if(C.fase2>1)aviso(D(`Mammon se guarda tu ${CARTAS[k].n[0]}.`,`Mammon pockets your ${CARTAS[k].n[1]}.`));C.fase2=2;pintar()}}
 if(C.jo){await joRonda();if(!C||P.fin)return}
 await dmRonda();if(!C||P.fin)return;
 vivos().forEach(z=>P.visto[z.n]=1);
 if(C.presenta){C.presenta=false;const jz=vivos().find(z=>z.jefe);if(jz&&!esMam(jz)&&!demHabl(jz))dmPresenta(jz);else if(jz&&!turbo){aviso(demLinea('pres',0,jz.anom)+' '+demLinea('pres',1,jz.anom),1);demVoz(jz,'pres',0);heLuego('ve',1,1200,10000)}}
 if(T.bestia3){await b3Ronda();if(!C||P.fin)return;if(await reviso())return}
 if(T.demMenor){await dmRondaM();if(!C||P.fin)return;if(await reviso())return}
 fondoPon();await rondaTipos();usuraPon();C.turnoZ=false;pintar();if(C.ronda>1)banner(D('TU TURNO','YOUR TURN'),'',1)}
async function entra(u){const d=destino(u);u.pos=d==null?u.dest:d;C.mesa.push(u);u.entro=C.ronda;gustoDa(u);quimRev();if(tieneC(u,'curtido'))carVe(u.s,u);son(sDesliz);if(u.s.ras==='camarada')robar(1);if(u.s.ras==='parque')C.muni+=10;if(u.s.evSang&&!u.pancho){u.sangra=T.sangraR;delete u.s.evSang}pintar();await espera(350);
 if(u.cl==='tirador')u.oculto=true;
 if(u.cl==='zapador'){masB(u,1,'sacos',1);u.sacos=1}if((u.s.pas==='mina'&&!fatBl(u.s,'pas:mina')))u.mina=1;
 if(tieneP(u,'terreno'))masB(u,1,'sacos',1);if(tieneP(u,'alambre2'))(C.alam=C.alam||{})[u.pos]=1;
 sacosZap();ppTodos();
 if(u.cl==='senalero')await bengala(u);
 if(tieneP(u,'corre')&&C.cola.length){aviso(D(`${corto(u.s.nom)} corre y avisa: entra uno más.`,`${corto(u.s.nom)} runs ahead: one more comes in.`));await entra(C.cola.shift())}}
const bengC=()=>vivos().filter(z=>!kz(z).err&&!kz(z).mula&&!z.jefe&&!z.elite).sort((a,b)=>b.atq-a.atq).slice(0,T.beng+(amu('armonica')?1:0)),SIN_BENG=()=>D('No hay a quién atraer: a estos la bengala no los jala.','Nobody to lure: the flare does not pull these.');
async function bengala(u){b3Bengala();const c=bengC();onda('u'+u.s.id,'#ff4a2e');fxBengala('u'+u.s.id);if(!c.length)return;u.cd=T.bengCd-(tieneP(u,'bengala2')?1:0);
 C.grupos.forEach((g,i)=>C.grupos[i]=g.filter(z=>!c.includes(z)));const nuevo=c.slice();c.forEach(z=>{z.prov=1;z.fueProv=1;z.fondo=0;z.alto=0;z.humo=tiene(u,'humo')?1:0});if(vivos().some(z=>kz(z).err))vivos().filter(z=>kz(z).err).forEach(z=>P.reac[z.n]=1);
 for(const z of c)if(kz(z).chill&&C.silencio!==C.ronda&&!trSen()){nuevo.push(zom('Caminante',C.noche));P.reac[z.n]=1;if(FXK())sfxS('z-corneta');aviso(D('¡La Corneta llamó a un refuerzo!','The Bugler called a reinforcement!'))}
 C.grupos.push(nuevo);C.grupos=C.grupos.filter(g=>g.length);for(let q=0;q<c.length;q++)xpDa(u,T.xpApoyo,'apoyo');aviso(D(`${corto(u.s.nom)} prende la bengala roja: ${c.length} van por él.`,`${corto(u.s.nom)} lights the red flare: ${c.length} go for him.`));son(sVuelta);pintar();await espera(500)}
// los sacos del zapador son para él y para el de al lado: si entra solo, se los pone al primero que quede junto a él
function sacosZap(){for(const u of enPie())if(u.sacos&&!u.pancho){const v=ADY[u.pos].map(p=>enPie().find(x=>x.pos===p&&x!==u)).find(x=>x);const r=v?masB(v,1,'sacos',1):false;if(r!==false){u.sacos=0;if(r)xpDa(u,T.xpApoyo,'apoyo');const id='u'+v.s.id;if(r&&!turbo)setTimeout(()=>splat(id,'+'+r,'bloq'),260)}}}
function limpia(){C.grupos=C.grupos.map(g=>g.filter(z=>z.hp>0)).filter(g=>g.length)}
// PAR = los zombis a los que les pega el MISMO ataque cuando no es un arma de agrupación (la escopeta repartida, el arma de tu héroe que alcanza a un segundo)
let PAR=null;
function danoNuevo(z,d,tipo,perf,area,ver){const k=kz(z),R=nm=>{if(!ver)P.reac[nm]=1};
 if(z.alto&&T.alto&&tipo==='bala'&&!perf&&d>0&&!(ver?FUSV&&FUSV.mira:C&&C.fusOn&&C.fusOn.mira&&C.quien==='heroe'))d=Math.max(0,d-T.altoB);
 d=danoB3(z,kz0(z),d,tipo,area);d=danoDM(z,kz0(z),d,tipo,perf,ver);
 if(k.enj&&!area&&tipo!=='fuego'&&tipo!=='expl'&&d>1){d=1;R(z.n)}
 if(tipo==='bala'&&!perf&&!k.puerta&&d>0){const pt=(grupoDe(z)||[]).reduce((m,x)=>x!==z&&x.hp>0&&kz(x).puerta?Math.max(m,kz(x).puerta):m,0);if(pt){d=Math.max(0,d-pt);R('El Portero')}}
 if(z.cad&&z.cad.hp>0&&d>1&&!((area&&(grupoDe(z)||[]).includes(z.cad))||(PAR&&PAR.includes(z.cad)))){d=Math.ceil(d/2);R(z.n)}
 if(k.telon&&d>1&&vivos().some(x=>x.n==='Payasito')){d=Math.ceil(d/2);R(z.n)}
 if(k.blin&&!perf&&d>0){d=Math.max(0,d-k.blin);R(z.n)}
 if(!perf&&d>0&&!k.escudo&&(grupoDe(z)||[]).some(x=>x!==z&&x.hp>0&&kz(x).escudo)){d=Math.max(0,d-1);R('Portaescudos infectado')}
 {const cs=cascoZ(z);if(cs&&!perf&&d>0){d=Math.max(0,d-cs);R('Furriel infectado')}}
 if(k.tope&&!perf&&d>k.tope){d=k.tope;R(z.n)}
 return d}
const hayLuz=()=>!!C&&vivos().some(z=>kz(z).luz),luzAtras=(u,tipo)=>tipo==='bala'&&u.pos>=3&&hayLuz()?1:0;
// El Reflector: nadie se queda oculto mientras alumbre
function alumbra(){if(!C||!hayLuz())return;const q=C.mesa.filter(u=>u.oculto);if(!q.length)return;q.forEach(u=>{u.oculto=false;if(!turbo)splat('u'+u.s.id,D('ALUMBRADO','LIT UP'),'txt')});P.reac['El Reflector']=1;
 aviso(D(`El Reflector alumbra a ${q.map(u=>corto(u.s.nom)).join(', ')}: nadie puede ocultarse mientras siga prendido.`,`The Searchlight lights up ${q.map(u=>corto(u.s.nom)).join(', ')}: nobody can hide while it is on.`))}
// Capellán infectado: en su agrupación no se queda ningún estado
function bendice(){if(!C)return;for(const g of C.grupos){if(!g.some(z=>z.hp>0&&kz(z).bend))continue;for(const z of g)if(z.hp>0&&(z.quema>0||z.supr>0||z.marca||z.sang>0)){z.quema=0;z.supr=0;z.marca=0;z.sang=0;z.crem=0;P.reac['Capellán infectado']=1;if(!turbo)splat(z.id,D('BENDITO','BLESSED'),'txt')}}}
// La Interferencia: 1 de Mando menos mientras viva (no se suma si hay dos)
function jamea(){C.jam=vivos().some(z=>kz(z).jam)&&!hayTel()?1:0;if(C.jam){P.reac['La Interferencia']=1;if(!C.jamVisto){C.jamVisto=1;aviso(D('Interferencia: mientras viva el radiotelegrafista tienes 1 de Mando menos.','Jamming: while the radio operator lives you have 1 less Command.'))}}return C.jam}
// Dinamitero: si lo matan, revienta entre los suyos; si le toca su turno, revienta sobre tu línea
async function revienta(z,g,c0){z.detono=1;P.reac[z.n]=1;const vs=(g||[]).filter(x=>x!==z&&x.hp>0);aviso(vs.length?D(`¡El Dinamitero revienta entre los suyos! ${T.dinamZ} a su agrupación.`,`The Dynamiter bursts among its own! ${T.dinamZ} to its cluster.`):D('El Dinamitero revienta solo.','The Dynamiter bursts alone.'));
 if(c0&&FXK()){estrella(c0[0],c0[1],8*medir(),{n:11,ms:420});pantalla('#ffb060',.28,220)}if(!turbo)tiembla(1.4);
 const a0=C.area;C.area=1;for(const x of vs)await golpe(x,T.dinamZ,'expl');C.area=a0}
async function detona(z,obj){z.detono=1;P.reac[z.n]=1;const e=!turbo&&elId(z.id),c0=e?centro(e):null;
 if(obj)for(const v of enPie().filter(x=>x!==obj&&(ADY[obj.pos]||[]).includes(x.pos))){const d=Math.max(0,T.dinamV-blindDe(v));if(!d)continue;cta('zd',z.n,d);v.s.hp-=d;herSuma(v.s,d);const id='u'+v.s.id;
  if(v.s.hp<=0){if(puedeGrave(v))tumba(v);else{cta('zk',z.n);cta('cc',v.pancho?'pancho':v.cl);caer(v)}}if(!turbo)splat(id,'−'+d,'txt')}
 z.hp=0;limpia();if(c0&&FXK()){estrella(c0[0],c0[1],8*medir(),{n:11,ms:420});pantalla('#ffb060',.3,240)}if(!turbo)tiembla(1.6);
 aviso(D('¡El Dinamitero explotó en tu línea! Suprímelo o mátalo antes de que le toque.','The Dynamiter blew up on your line! Suppress it or kill it before its turn.'));pintar();if(!turbo)await espera(420)}
const tagZ=z=>{const k=kz(z),j=joTag(z);if(j)return j;if(cascoZ(z))return `<i class="cin t">${D('CASCO','HELMET')}</i>`;{const b=dmTag(z)||b3Tag(z);if(b)return b}if(z.tierra)return `<i class="cin g">${D('BAJO TIERRA','UNDERGROUND')}</i>`;if(k.ciego)return `<i class="cin ${z.oyo===C.ronda?'t':'g'}">${z.oyo===C.ronda?D('TE OYÓ','HEARD YOU'):D('NO TE OYE','CANNOT HEAR')}</i>`;return z.cad&&z.cad.hp>0?`<i class="cin g">${D('CADENA','CHAIN')}</i>`:k.dinam?`<i class="cin ${z.supr>0?'g':'t'}">${z.supr>0?D('APAGADO','SNUFFED'):D('EXPLOTA','BLOWS UP')}</i>`:''};
// ---------- CRÍTICO, ROZA Y RANGO DE DAÑO (etapa 90, v0.99.12, 19-dic-2026). Perilla T.azar ----------
// Idea de Raúl (estilo XCOM), con sus decisiones: el crítico solo suma; la falla es «roza» (mitad de daño, nunca cero) y solo existe cuando tú te arriesgas.
//  · CRÍTICO: 10 % (20 % la familia de los Tiradores). Pega +50 %, mínimo +2. Número rojo grande, «¡CRÍTICO!» y sacudida.
//  · ROZA (mitad, hacia arriba): 35 % al tirarle con bala a uno del fondo o de arriba sin punto alto (soldado) o sin mira (héroe); 25 % con fatiga roja.
//  · RANGO: las armas de 4 o más de daño base pegan −1, igual o +1; las de 2 y 3 siguen exactas.
// Cada ATAQUE tira sus dados una sola vez (C.tiro): un arma de agrupación critica o no a toda la agrupación. Los dados se tiran de nuevo cada vez que cambia C.quien.
// No entra: el fuego y el sangrado que siguen ardiendo, las trampas, ni nada que no sea un soldado atacando o una carta de arma del héroe.
function azarPon(c){let q=null;Object.defineProperty(c,'quien',{get(){return q},set(v){q=v;c.tiro=null},enumerable:true,configurable:true})}
const azarTir=u=>!!u&&!!u.s&&!u.pancho&&famDe(u.cl)==='tirador';
const azarCrit=q=>q==='heroe'?T.critBase:azarTir(q)?T.critTir:T.critBase;
// ¿este ataque lleva rango ±1? soldado: su arma base es de 4 o más (no la pistola de reserva); héroe: la carta que está jugando
const azarVar=q=>q==='heroe'?!!C&&(C.heD||0)>=4:!!q&&!!q.s&&!q.pancho&&(CL[q.cl].d||0)>=4&&!(esCarga(q)&&!(q.gran>0));
// probabilidad de rozar contra ESTE zombi
function azarRoza(q,z,tipo){let p=0;if(q!=='heroe'&&q&&q.s&&fatT(q.s)===2)p=T.rozaFat;
 if(tipo==='bala'&&z&&!C.area&&(z.alto||alFondo(z))){const seguro=q==='heroe'?!!(C.heMira):tbRasgo(q.pos)==='alto';if(!seguro)p=Math.max(p,T.rozaLejos)}return p}
// lo que el azar le hace al daño de este golpe; deja en C.tiroUlt qué pasó para pintarlo
function azarGolpe(z,d,tipo){C.tiroUlt=null;if(!T.azar||!C||!C.quien||d<=0)return d;const q=C.quien;if(q==='heroe'&&C.heD==null)return d;if(q!=='heroe'&&!(q&&q.s))return d;
 const t=C.tiro=C.tiro||{rc:Math.random(),rr:Math.random(),v:Math.floor(Math.random()*3)-1};
 if(azarVar(q))d=Math.max(1,d+t.v);
 if(t.rr<azarRoza(q,z,tipo)){C.tiroUlt='roza';cta('az','roza');return Math.ceil(d/2)}
 if(t.rc<azarCrit(q)){C.tiroUlt='crit';cta('az','crit');return Math.max(d+2,Math.ceil(d*T.critX))}return d}
function azarFx(z,c0){const k=C&&C.tiroUlt;if(!k||turbo)return;if(k==='crit'){splat(c0||z.id,D('¡CRÍTICO!','CRITICAL!'),'crit');tiembla(1.4)}else splat(c0||z.id,D('ROZA','GRAZE'),'roza')}
function azarFila(u,L){if(!T.azar||!u||u.pancho)return;L.push([Math.round(azarCrit(u)*100)+' %',D('de crítico (+50 %)','to crit (+50 %)')]);if(azarVar(u))L.push(['±1',D('rango del arma','weapon spread')]);if(fatT(u.s)===2)L.push([Math.round(T.rozaFat*100)+' %',D('de rozar por fatiga (mitad)','to graze from fatigue (half)')])}
async function golpe(z,d,tipo,perf){if(z.hp<=0||z.tierra)return;if(z.ocu||trasBarr(z)){if(!turbo)splat(z.id,z.ocu===2?D('SIN CUERPO','NO BODY'):z.ocu?D('OCULTO','HIDDEN'):D('CUBIERTO','COVERED'),'txt');return}if(C.alc===0&&alFondo(z)){if(!turbo)splat(z.id,D('NO LLEGA','OUT OF REACH'),'txt');return}const k=kz(z),gL=grupoDe(z);if(C.fusOn&&C.quien==='heroe'){if(C.fusOn.pend){d+=C.fusOn.d;C.fusOn.pend=0}perf=perf||C.fusOn.perf}d=azarGolpe(z,d,tipo);const az9=C.tiroUlt;if(tipo==='bala'||tipo==='expl')(gL||[]).forEach(x=>{x.oyo=C.ronda});if(z.marca&&C.quien){d+=z.marca===2?2:3;z.marca=0}if(tipo==='expl'&&amu('anilla'))d+=1;if(tipo==='expl'&&C.quien&&esH('demoliciones'))d+=1;if(T.expPaga&&C.quien&&P.ident&&P.ident[z.n])d+=1;
 if(C.quien&&!vigia()){if(tipo==='expl'&&z.quema>0){d+=2;z.quema++;sinergia('avivar',z.id)}if(tipo==='bala'&&!C.area&&z.supr){d+=2;sinergia('fijo',z.id)}if(C.area&&z.prov>0){d+=1;sinergia('juntos',z.id)}}
 if(z.doble&&C.quien)d*=2;if(k.acor&&tipo==='bala'&&!perf){d=Math.max(0,d-k.acor);P.reac[z.n]=1}if(C.pacAct&&C.quien)d+=2;if(T.doctrinas)[d,perf]=docPre(z,d,tipo,perf);d=danoNuevo(z,d,tipo,perf,!!C.area);
 if(z.jefe&&robados()){d=Math.max(0,d-robados());if(!C.nomVisto){C.nomVisto=1;aviso(D(`Mammon se cubre con los nombres que te robó: cada golpe le hace ${robados()} menos. Di sus nombres.`,`Mammon shields himself with the names he stole: every hit deals ${robados()} less. Say their names.`))}}
 if(esLeg(z)&&legN()){d=Math.ceil(d/2);if(!C.legVisto){C.legVisto=1;aviso(D('Legión se cubre con sus Reflejos: tus golpes le hacen la mitad. Rómpelos primero.','Legion hides behind his Reflections: your hits deal half. Break them first.'))}}
 if(z.jefe&&T.jefeTope){const tope=Math.ceil(z.max/T.jefeTope);if(d>tope){d=tope;if(!C.topeVisto){C.topeVisto=1;aviso(D(`${demCorto()} aguanta: ningún golpe le quita más de ${tope}.`,`${demCorto()} holds: no single hit takes more than ${tope} from him.`))}}}
 const e0=!turbo&&elId(z.id),c0=e0?centro(e0):null;if(quienK())cta('dn',quienK(),Math.max(0,Math.min(d,z.hp)));z.hp-=d;if(d>0)z.golR=C.ronda;if(T.doctrinas)docPost(z);const mata=z.hp<=0;if(mata&&T.doctrinas){if(C.quien&&C.quien.s&&C.quien.ocuAt===C.ronda)C.ocuMato=C.ronda;docMata()}if(d>0&&C.quien&&C.quien.s)z.xpU=C.quien.s.id;if(mata)cta('zm',z.n);if(mata&&C.quien&&C.quien.s)C.quien.mato=(C.quien.mato||0)+1;if(mata)xpBaja(z);if(!FXK())son(sGolpe);
 if(!mata){pintar();destello(z.id,tipo==='fuego'?'#ffb060':'#fff')}
 const F=impacto(z,d,tipo,c0,mata);if(az9){C.tiroUlt=az9;azarFx(z,c0);C.tiroUlt=null}await espera(FXK()?F.stop+(mata?80:C.area?120:190):(mata?110:240));
 if(k.puas&&tipo==='filo'&&d>0&&C.quien&&!C.turnoZ)await puasDa(z,k.puas);if(P.fin)return;
 if(mata){await muere(z,tipo,F.ang,c0);await prLimpia(z,tipo,gL)}}
async function muere(z,tipo,ang,c0){const k=kz(z),g=grupoDe(z),lim=!!C.limpio&&!z.jefe&&!z.capo&&!z.anom&&C.dmG!==z.n;if(ang==null)ang=-1.5708;fuegoSalta(z,g);if(T.doctrinas)docMuere(z,g);if(T.trampas&&z.quema>0&&g&&trHay('tr_bidon')){trUsa('tr_bidon');C.area=1;for(const x of g.filter(x=>x!==z&&x.hp>0)){x.quema=Math.max(x.quema||0,T.quemaR);await golpe(x,3,'fuego');if(!C||fase!=='pelea')return}if(C)C.area=0}
 if(k.pagador){C.muni+=T.pagaSuelta;P.reac[z.n]=1;aviso(D(`El Pagador suelta la caja: +${T.pagaSuelta} de munición.`,`The Paymaster drops the cash box: +${T.pagaSuelta} ammo.`));if(!turbo)splat('muni','+'+T.pagaSuelta,'bloq')}
 if(k.fenix&&tipo==='fuego'&&!z.renacio&&!hayCeniza()){z.renacio=1;z.max=Math.round(z.max*1.5);z.hp=z.max;z.atq++;z.quema=0;P.reac[z.n]=1;aviso(D('¡El Tanquista se levanta de las llamas, más fuerte!','The Tanker rises from the flames, stronger!'));if(FXK())sfxS('z-tanquista');pintar();splat(z.id,D('RENACE','RISES'),'txt');onda(z.id,'#ff8a2a');destello(z.id,'#ffb060');await espera(650);return}
 if(!lim&&await muereDM(z,k,tipo,g))return;
 if(!lim)muereB3(z,k,tipo,g);expMuere(z,tipo);if(k.dinam&&!z.detono&&!lim)await revienta(z,g,c0);if(amu('casquillo')&&Math.random()<.25){C.muni+=10;if(!turbo)setTimeout(()=>splat('muni','+10','bloq'),200)}
 if(k.vol&&tipo==='expl'&&g&&!(C.quien&&tieneP(C.quien,'cuidado'))){const a=zom('Caminante',C.noche),b=zom('Caminante',C.noche);a.hp=a.max=b.hp=b.max=5;g.push(a,b);P.reac[z.n]=1;aviso(D('¡El Portador revienta y salen 2 Caminantes!','The Carrier bursts and 2 Walkers crawl out!'))}
 if(z.botin){C.muni+=z.botin;P.reac[z.n]=1;aviso(D(`Recuperas ${z.botin} de munición del Saqueador.`,`You get ${z.botin} ammo back from the Looter.`));if(!turbo)splat('muni','+'+z.botin,'bloq');z.botin=0}
 if(k.adi)vivos().forEach(x=>{if(x.adiB===z.id){x.adiB=0;x.max=Math.max(1,x.max-2);x.hp=Math.min(x.hp,x.max)}});
 if(!lim&&k.cami&&z.par&&z.par.hp>0)(C.camiM=C.camiM||[]).push(z);
 if(k.escudo&&g)escSuelta(z,g);
 if(k.zapa&&!z.detono&&!lim){z.detono=1;P.reac[z.n]=1;const vs=(g||[]).filter(x=>x!==z&&x.hp>0);aviso(D(`¡El Zapador explota! ${k.zapa} a ti${vs.length?' y a su agrupación':''}.`,`The Sapper explodes! ${k.zapa} to you${vs.length?' and to its cluster':''}.`));
  if(c0&&FXK()){estrella(c0[0],c0[1],8*medir(),{n:11,ms:420});pantalla('#ffb060',.28,220)}if(!turbo)tiembla(1.4);
  const a0=C.area;C.area=1;for(const x of vs)await golpe(x,k.zapa,'expl');C.area=a0;if(heroDa(k.zapa))return}
 if(k.suero&&Math.random()<k.suero){C.suero++;P.reac[z.n]=1;expId(z.n);P.inf=Math.max(0,P.inf-1);aviso(D('La Enfermera traía suero: tu infección baja 1.','The Nurse carried serum: your infection drops 1.'))}
 C.rac+=(z.jefe?4:z.elite?2:0)+(kz(z).mula?3:0);
 if(z.jefe){if(FXK()){vozZ('muere',z);fantasma(z,tipo,ang,1);pantalla('#fff',.5,280);if(c0)estrella(c0[0],c0[1],9*medir(),{n:12,ms:440})}C.grupos=[];C.ola=C.olas.length;aviso(D(`${demCorto()} cae. Los demás huyen.`,`${demCorto()} falls. The rest flee.`));C.anun=null;tiembla(2.2);pintar();heLuego('gana',1,900,7000);await banner(D(`${demCorto().toUpperCase()} CAE`,`${demCorto().toUpperCase()} FALLS`));return}
 if(z.capo){if(vivos().some(x=>x.capo&&x!==z)){if(z.capo==='gemelos'&&!((tipo==='fuego'||z.quema>0)&&hayCeniza())){z.cayoR=C.ronda;(C.gemM=C.gemM||[]).push(z)}}
  else{const nm=joNom(z.capo),pl=z.capo==='gemelos';C.rac+=2;if(FXK()){vozZ('muere',z);fantasma(z,tipo,ang,1);pantalla('#fff',.5,280);if(c0)estrella(c0[0],c0[1],9*medir(),{n:12,ms:440})}C.grupos=[];C.lado=null;C.gemM=[];
   aviso(D(`${nm} ${pl?'caen':'cae'}. Los demás huyen.`,`${nm} ${pl?'fall':'falls'}. The rest flee.`));tiembla(2.2);pintar();heLuego('gana',1,900,7000);await banner(D(`${nm.toUpperCase()} ${pl?'CAEN':'CAE'}`,`${nm.toUpperCase()} ${pl?'FALL':'FALLS'}`));return}}
 if(!lim)vivos().filter(r=>r.n==='El Remendado'&&r!==z).forEach(r=>{r.hp=Math.min(r.max,r.hp+3);P.reac[r.n]=1});
 if(!lim)(g||[]).filter(r=>r!==z&&r.hp>0&&kz(r).entierra).forEach(r=>{const v=Math.min(r.max,r.hp+kz(r).entierra)-r.hp;if(v>0){r.hp+=v;P.reac[r.n]=1;if(!turbo)splat(r.id,'+'+v,'cura')}});
 if(FXK()){const ult=!vivos().length&&C.ola>=C.olas.length&&!joPend();vozZ('muere',z);if(c0){if(tipo==='fuego')llamas(c0[0],c0[1],8,1,60);else if(tipo!=='expl')tinta(c0[0],c0[1],ang,1)}fantasma(z,tipo,ang,ult);
  if(ult){pantalla('radial-gradient(ellipse at center,transparent 42%,rgba(0,0,0,.7))',1,850);limpia();pintar();return void await espera(430)}}
 limpia();pintar();await espera(200)}
function cobra(u){if(T.libre)return;if(C.ronda<=nvP(u,'madrugador'))return;if(!u.pancho&&u.s.ras==='suertudo'&&Math.random()<.25){const id='u'+u.s.id;if(!turbo)setTimeout(()=>splat(id,D('SUERTE','LUCKY'),'txt'),60);return}C.mando--}
function bonoU(u,z,tp,ver){if(u.pancho)return 0;const s=u.s;let b=0;
 if(T.puesto&&!vigia()){const gj=C.grupos.filter(g=>g.some(x=>x.hp>0)).findIndex(g=>g.includes(z));if((u.pos===0||u.pos===2)&&gj>=0&&Math.min(gj,2)===PCOL[u.pos]){b+=1;if(!ver)sinergia('flanco')}if(u.pos>=3&&tp==='bala'&&enPie().some(x=>x.pos===(u.pos===3?0:2))){b+=1;if(!ver)sinergia('apoyo')}}
 if(C.bono3){b+=2;if(!ver){C.bono3=0;C.bonoUso=1}}
 if(tp==='bala'&&esH('francotirador')&&!C.balaR){b+=2;if(!ver)C.balaR=1}
 if(s.ras==='sangre'&&(grupoDe(z)||[]).filter(x=>x.hp>0).length>=3)b+=2;
 if(s.ras==='rematador'&&z.hp<z.max)b+=3;
 if((s.pas==='respira'&&!fatBl(s,'pas:respira'))&&u.quieto)b+=3;
 if((s.pas==='quemarropa'&&!fatBl(s,'pas:quemarropa'))){const gi=C.grupos.filter(g=>g.some(x=>x.hp>0)).findIndex(g=>g.includes(z));if(gi>=0&&Math.min(gi,2)===PCOL[u.pos])b+=2}
 return b}
// ver=1: solo para enseñar el número mientras apuntas; no gasta bonos ni descubre sinergias
const danoA=(u,z,base,tp,ver)=>Math.max(0,dano(u,base,tp)+bonoU(u,z,tp,ver)+carZ(u,z)+prZ(u,z,0)+(C.dmod||0)+(T.libre&&z&&z.disc===C.ronda?2:0))*(tiene(u,'cazalideres')&&(z.elite||z.jefe)?2:1);
// lo que de verdad le va a quitar un golpe tuyo: las mismas cuentas de golpe(), en el mismo orden y sin tocar nada (area = arma de agrupación)
function prevGolpe(z,d,tipo,perf,area){const k=kz(z);if(z.marca)d+=z.marca===2?2:3;if(tipo==='expl'&&amu('anilla'))d+=1;if(tipo==='expl'&&esH('demoliciones'))d+=1;if(T.expPaga&&P.ident&&P.ident[z.n])d+=1;
 if(!vigia()){if(tipo==='expl'&&z.quema>0)d+=2;if(tipo==='bala'&&!area&&z.supr)d+=2;if(area&&z.prov>0)d+=1}
 if(z.doble)d*=2;if(k.acor&&tipo==='bala'&&!perf)d=Math.max(0,d-k.acor);d=danoNuevo(z,d,tipo,perf,!!area,1);if(z.jefe&&robados())d=Math.max(0,d-robados());if(esLeg(z)&&legN())d=Math.ceil(d/2);if(z.jefe&&T.jefeTope)d=Math.min(d,Math.ceil(z.max/T.jefeTope));return d}
// lo que la ficha del soldado dice que pega ahora mismo. d = con lo que trae encima sin importar a quién le tire (trazadoras,
// el +2 de Sánchez, la primera bala de Becker, «respira», el apoyo del de enfrente); b = su arma y su rango, a secas
function danoVer(u){if(u.pancho){const d=dano(u,PANCHO.d,'filo');return {d,b:d}}const cl=CL[u.cl],pist=esCarga(u)&&!(u.gran>0);
 if(cl.area&&!pist)return {d:dArea(u)+(cl.tipo==='expl'?(amu('anilla')?1:0)+(esH('demoliciones')?1:0):0),b:cl.d};
 const tp=pist?'bala':cl.tipo,base=pist?2:cl.d,b=Math.max(1,base+bonoD(u.s));let d=dano(u,base,tp);
 if(!u.usado){if(T.puesto&&u.pos>=3&&tp==='bala'&&enPie().some(x=>x.pos===(u.pos===3?0:2)))d+=1;if(C.bono3)d+=2;if(tp==='bala'&&esH('francotirador')&&!C.balaR)d+=2;if((u.s.pas==='respira'&&!fatBl(u.s,'pas:respira'))&&u.quieto)d+=3}
 return {d,b}}
// lo que esta fuente (un soldado de la mesa o una carta tuya de arma) le quitaría a este zombi: d = lo real, ver = lo que dice su ficha o su carta
function prevAtq(src,z){if(!C||!z||z.hp<=0)return null;let d,ver;
 if(src.t==='c'){const k0=C.mano[src.i],c=CARTAS[k0];if(!c)return null;const key=c.base||k0;
  if(key==='garand'){const F=c.fusI;ver=c.d+(F?F.d:0);FUSV=F||null;try{d=prevGolpe(z,c.d+(F?F.d:0)+(amu('mira')?2:0)+(esH('francotirador')&&!C.balaR?2:0),'bala',c.perf||(F&&F.perf))}finally{FUSV=null}if(F&&F.x2)d*=2}
  else if(key==='granada'){ver=4;d=prevGolpe(z,4,'expl',0,1)}else if(key==='molotov'){ver=2;d=prevGolpe(z,2,'fuego',0,1)}else return null}
 else{const u=C.mesa[src.i];if(!u||u.s.hp<=0)return null;ver=danoVer(u).d;const cl=u.pancho?PANCHO:CL[u.cl],pist=esCarga(u)&&!(u.gran>0);
  if(noAtaca(u,z)||tipoNo(u))d=0;else if(!u.pancho&&cl.area&&!pist)d=prevGolpe(z,Math.max(0,dArea(u)+carZ(u,z,1)+prZ(u,z,1)),cl.tipo,0,1);else{const tp=pist?'bala':cl.tipo;d=prevGolpe(z,danoA(u,z,pist?2:cl.d,tp,1),tp,!u.pancho&&!pist&&cl.perf);if(!u.pancho&&!pist&&cl.dos)d*=2}}
 if(alFondo(z)){if(src.t==='c'){const k2=C.mano[src.i],c2=CARTAS[k2];if(!CARTA_LARGA[c2.base||k2]&&!(c2.fusI&&c2.fusI.mira))d=0}else if(!llega(C.mesa[src.i],z))d=0}
 return {d,ver,cae:(T.azar?d-1:d)>=z.hp}}
function dano(u,base,tipo){return (u.paciX?2:1)*Math.max(1,-fatD(u)+Math.ceil(Math.max(1,base+bonoD(u.s)+(tipo==='filo'?0:u.traz)-luzAtras(u,tipo)+carD(u))*carX(u))+prD(u,0,tipo)+eqD(u)+gustoD(u)+quimD(u)+tipD(u)+evD(u)+docD(u))}
function eqD(u){return u&&u.mira&&!u.pancho&&u.pos>=3?2:0}
// un soldado ataca: z = el zombi apuntado; repartir = escopetero mitad y mitad
// con la base nueva: «¡Todos a una!» deja disparar gratis a una agrupación esta ronda, y el Suertudo ahorra la munición 1 de cada 4 veces
function munLibre(u,z,m){if(!T.libre||!m)return m;if(C.todosR===C.ronda&&C.todosG&&grupoDe(z)===C.todosG)return 0;if(!u.pancho&&u.s.ras==='suertudo'&&Math.random()<.25){const id='u'+u.s.id;if(!turbo)setTimeout(()=>splat(id,D('SUERTE','LUCKY'),'txt'),60);return 0}return m}
async function atacar(u,z,repartir,gratis){const cl=u.pancho?PANCHO:CL[u.cl];if(!z||z.hp<=0||u.usado||u.s.hp<=0)return false;
 if(z.tierra&&(u.pancho||!cl.area||(grupoDe(z)||[z]).every(x=>x.tierra||x.hp<=0))){aviso(D('Está bajo tierra: todavía no se le puede pegar.','It is underground: it cannot be hit yet.'));return false}
 if(z.ocu||trasBarr(z)){aviso(D('No se le puede apuntar: está oculto o tapado.','It cannot be targeted: it is hidden or covered.'));return false}
 dmAtaca(u,z);
 if(!alcanza(u)){aviso(noAlcTx(u));return false}
 if(alFondo(z)&&!llega(u,z)&&(u.pancho||!cl.area||(esCarga(u)&&!(u.gran>0)))){aviso(FONDO_TX());if(!turbo)splat(z.id,D('AL FONDO','IN THE REAR'),'txt');return false}
 {const nt=tipoNo(u);if(nt){aviso(nt[0]);if(!turbo)splat('u'+u.s.id,nt[1],'txt no');return false}}
 u.ocuAt=u.oculto?C.ronda:0;if(u.sombra){u.sombra=0;if(u.cl!=='tirador')u.oculto=false}
 const carga=esCarga(u)&&u.gran>0,gran=carga&&cl.tipo==='expl',pist=esCarga(u)&&!carga,mun=munLibre(u,z,prMun(u,pist?10:tiene(u,'rafaga')?Math.ceil(cl.mun/2):cl.mun)),deG=gratis||u.gratis;
 {const ar=!u.pancho&&cl.area&&!pist,g1=ar&&!(u.cl==='lanzallamas'&&u.pos>=3)?(grupoDe(z)||[z]).filter(x=>x.hp>0):[z],na=noAtaca(u)||(g1.every(x=>noAtaca(u,x))?noAtaca(u,z):null);
  if(na){carVe(u.s,u);C.carAv=null;const c=CARACTER[u.s.car];aviso(D(`${corto(u.s.nom)} · ${c.n[0]}: ${c.x[0]}`,`${corto(u.s.nom)} · ${c.n[1]}: ${c.x[1]}`));if(!turbo)splat('u'+u.s.id,D(na[0],na[1]),'txt no');return false}
  if(carD(u,ar)||carX(u)!==1||g1.some(x=>carZ(u,x)))carVe(u.s,u)}
 if(!deG&&!T.libre&&C.mando<1&&!(C.ronda<=nvP(u,'madrugador'))){aviso(D('No te queda Mando.','No Command left.'));return false}
 if(C.muni<mun){faltaMun(mun,'u'+u.s.id);return false}
 C.alc=!u.pancho&&cl.largo?1:0;C.muni-=mun;if(u.cartVa){u.cart=1;u.cartVa=0}if(!deG)cobra(u);u.gratis=0;u.usado=true;C.quien=u;cta('ac',quienK());cta('mu',quienK(),mun);u.gsAt=C.grupos.slice();u.giAt=u.gsAt.indexOf(grupoDe(z));const g0=(grupoDe(z)||[]).filter(x=>x.hp>0),g=(!u.pancho&&u.cl==='lanzallamas'&&u.pos>=3)?[z]:g0.filter(x=>llega(u,x)),yo='u'+u.s.id;
 if(!u.pancho&&cl.difer)await morPone(u,z,g0);
 else if(!u.pancho&&cl.area&&!pist){C.area=1;if(carga){if(gran&&vecino(u,'lanzallamas')&&!u.torm&&g.some(x=>x.quema>0)){u.torm=1;sinergia('tormenta',yo)}else u.gran--}await fxArea(yo,g,FX_AREA[u.cl]||u.cl,SON_CL[u.cl]||SON_CL[famDe(u.cl)]);{const dA=dArea(u);for(const x of g){if(noAtaca(u,x)){if(!turbo)splat(x.id,D('NO SE ATREVE','WON\'T DARE'),'txt');continue}if(cl.supr)x.supr=tiene(u,'cinta')?2:1;if(cl.tipo==='fuego'){x.quema=T.quemaR+(tiene(u,'tierra')?1:0);if(tieneP(u,'mechalenta'))x.qmas=1}await golpe(x,Math.max(0,dA+carZ(u,x,1)+prZ(u,x,1)+(C.dmod||0)),cl.tipo)}}
  if(gran&&tiene(u,'metralla')&&g.some(x=>x.hp<=0))for(const x of g)if(x.hp>0)await golpe(x,2,'expl')}
 else if(!u.pancho&&cl.dos)await dosRaf(u,z,repartir,g0,yo);
 else if(repartir&&u.cl==='escopetero'&&!u.pancho&&g.length>1){const d=danoA(u,z,cl.d,'bala'),ot=repartir.otro&&repartir.otro.hp>0&&g.includes(repartir.otro)&&repartir.otro!==z?repartir.otro:null;
  if(ot){PAR=[z,ot];await fxTiro(yo,[z,ot],'escopeta',SON_CL.escopetero);await golpe(z,Math.ceil(d/2),'bala');if(ot.hp>0)await golpe(ot,Math.floor(d/2),'bala');PAR=null}
  else{const o=g.slice().sort((a,b)=>a.hp-b.hp);PAR=[o[0],o[1]];await fxTiro(yo,[o[0],o[1]],'escopeta',SON_CL.escopetero);await golpe(o[0],Math.floor(d/2),'bala');await golpe(o[1],Math.ceil(d/2),'bala');PAR=null}}
 else{const prov=z.prov>0||!!(z.supr>0&&u.cl==='tirador'&&u.oculto&&vecino(u,'ametrallador')&&(sinergia('cruzado',yo),1)),tp=pist?'bala':cl.tipo;const ct=u.pancho||pist?{}:cl;if(ct.salp)await fxArea(yo,g0,'carga');else if(ct.arde)await fxArea(yo,[z],'lanzallamas');else await fxTiro(yo,[z],u.pancho?'filo':pist?'pistola':(PERFIL_CL[u.cl]||PERFIL_CL[famDe(u.cl)]||(tp==='filo'?'filo':'pistola')),u.pancho?'arma-bayoneta':pist?'arma-colt':(SON_CL[u.cl]||SON_CL[famDe(u.cl)]));tipoAntes(u,z,ct);await golpe(z,danoA(u,z,pist?2:cl.d,tp),tp,ct.perf);await tipoTras(u,z,ct,g0);if(!C||fase!=='pelea')return true;prUnTiro(u,z);if(tiene(u,'marcar')&&z.hp>0){z.marca=1;pintar()}if(u.cl==='tirador'&&!u.pancho){if(T.limpio&&z.hp<=0&&!z.jefe&&!hayLuz()){const ya=u.oculto;u.oculto=true;sinergia('limpio',yo);if(!ya)aviso(D(`Tiro limpio: ${corto(u.s.nom)} se vuelve a ocultar.`,`Clean shot: ${corto(u.s.nom)} slips back into hiding.`))}
  else if(u.oculto&&!prov){u.oculto=false;aviso(D(`${corto(u.s.nom)} disparó y quedó a la vista.`,`${corto(u.s.nom)} fired and gave away his position.`))}}}
 if(tiene(u,'corredera')&&!u.corr&&g0.some(x=>x.hp<=0)&&vivos().length){u.corr=1;u.usado=false;u.gratis=1;aviso(D(`${corto(u.s.nom)} corre la corredera: dispara otra vez gratis.`,`${corto(u.s.nom)} racks the pump: he fires again for free.`))}
 if(famDe(u.cl)==='escopetero'&&!u.pancho&&g0.some(x=>x.hp<=0)){const zp=ADY[u.pos].map(q=>enPie().find(x=>x.pos===q&&famDe(x.cl)==='zapador'&&!x.pancho)).find(x=>x);if(zp){masB(u,1,'trinchera');masB(zp,1,'trinchera');sinergia('trinchera',yo)}}
 if(T.racha>0&&!u.pancho&&u.s.ras==='racha'&&g0.some(x=>x.hp<=0)){const sg=g0.find(x=>x.hp>0);if(sg){C.area=0;if(!turbo)splat(yo,D('EN RACHA','ON A ROLL'),'txt');await golpe(sg,T.racha,'filo')}}
 await prTrasAtq(u,z,gran||(!u.pancho&&!pist&&!!cl.salp),g,!u.pancho&&cl.area&&!pist);C.alc=null;C.area=0;C.quien=null;C.sel=null;await reviso();return true}
function resguardar(u){if(u&&C&&C.carg===C.ronda&&u.pos<3)return aviso(D('¡Carguen!: esta ronda el frente no se resguarda.','Charge!: the front cannot take cover this round.'));if(!u||(u.usado&&!prRap(u))||u.s.hp<=0||(!T.libre&&C.mando<1&&!(C.ronda<=nvP(u,'madrugador'))))return;if(u.acido>0)return aviso(D('El ácido le come la cobertura: primero cúralo.','The acid eats his cover: heal him first.'));if(u.usado)u.mrap=1;cobra(u);u.usado=true;{const r=masB(u,T.cub,'cubre')||0;C.sel=null;son(sVuelta);setTimeout(()=>splat('u'+u.s.id,'+'+r,'bloq'),40)}aviso(D(`${corto(u.s.nom)} se pone a cubierto.`,`${corto(u.s.nom)} takes cover.`))}
function curar(u,v){if(!u||u.usado||u.pancho||!CL[u.cl].cura||u.s.hp<=0||!v||v===u)return;if(v.s.hp>=v.s.hpMax&&!conEstado(v)&&!capUtil(u,v))return aviso(D(`${corto(v.s.nom)} está entero.`,`${corto(v.s.nom)} is at full health.`));if(!T.libre&&C.mando<1&&!(tieneP(u,'bolsallena')&&!u.bolsaU)&&!(C.ronda<=nvP(u,'madrugador')))return aviso(D('No te queda Mando.','No Command left.'));dmCura(u,v);const td=alzar(v),lim=limpiaEst(v)||['',''];if(!td&&u.pos>=3&&v.pos<3&&PCOL[u.pos]===PCOL[v.pos]){masB(v,1,'hombro');sinergia('hombro','u'+v.s.id)}if(tieneP(u,'bolsallena')&&!u.bolsaU)u.bolsaU=1;else cobra(u);u.usado=true;if(tieneP(u,'vendaje'))masB(v,1,'venda');v.s.hp=Math.min(v.s.hpMax,v.s.hp+curaDe(u)+(td&&tieneP(u,'triage')?2:0));tipoCura(u,v,td);xpDa(u,T.xpCura,'cura');C.sel=null;son(sVuelta);setTimeout(()=>splat('u'+v.s.id,'+'+curaDe(u),'cura'),40);aviso(td?D(`${corto(u.s.nom)} levanta a ${corto(v.s.nom)}: vuelve a la pelea con ${v.s.hp}.`,`${corto(u.s.nom)} gets ${corto(v.s.nom)} back up: he rejoins the fight with ${v.s.hp}.`):D(`${corto(u.s.nom)} cura a ${corto(v.s.nom)}.${lim[0]}`,`${corto(u.s.nom)} patches up ${corto(v.s.nom)}.${lim[1]}`))}
function curarH(u){if(!u||u.usado||u.pancho||!CL[u.cl].cura||C.turnoZ)return;if(P.salud>=P.saludMax)return aviso(D('Estás entero.','You are at full health.'));if(!T.libre&&C.mando<1)return aviso(D('No te queda Mando.','No Command left.'));
 cobra(u);u.usado=true;P.salud=Math.min(P.saludMax,P.salud+curaDe(u));xpDa(u,T.xpCura,'cura');C.sel=null;son(sVuelta);setTimeout(()=>splat('heroe','+'+curaDe(u),'cura'),40);aviso(D(`${corto(u.s.nom)} te cura.`,`${corto(u.s.nom)} patches you up.`))}
const TXT_HEROE=()=>D(`Eres el líder: no ocupas puesto, pero estás en la mesa. <b>De cada agrupación, tus soldados frenan a ${T.frena} zombis</b>; del tercero en adelante se cuelan y te pegan a ti. Los que jaló la bengala no cuentan. El número rojo sobre tu ficha es lo que vas a recibir. <b>Sacos de arena</b> te cubre, y el Botiquín y el Camillero te curan. Si caes, se acaba la campaña.`,`You are the leader: you take no post, but you are on the table. <b>Your soldiers hold ${T.frena} zombies of each cluster</b>; from the third on they slip past and hit you. Those lured by the flare do not count. The red number on your token is what you are about to take. <b>Sandbags</b> cover you; the Medkit and the Stretcher bearer heal you. If you fall, the campaign ends.`);
function nombrar(u){if(!u||!u.pancho||C.mando<1)return;C.mando--;u.pancho=false;heLuego('nombre',.65,900);if(u.cl==='tirador')u.oculto=false;son(sVuelta);setTimeout(()=>{onda('u'+u.s.id,'#8cff6e');splat('u'+u.s.id,corto(u.s.nom).toUpperCase()+'!','txt')},40);aviso(D(`«¡${u.s.nom}!» Levanta la cabeza. Se acuerda de quién es.`,`“${u.s.nom}!” He lifts his head. He remembers who he is.`))}
function robar(n){fusLimpia();for(let i=0;i<n;i++){if(!C.mazo.length){if(!C.desc.length)break;C.mazo=baraja(C.desc);C.desc=[]}C.mano.push(C.mazo.pop())}}
function quemarCarta(i){if(!T.parque||!C||C.turnoZ)return;const k0=C.mano[i],c=CARTAS[k0];if(!c)return;if(c.menor)return aviso(D('La orden de tu héroe no se quema.','Your hero order cannot be burned.'));const v=pagaM(parqueDe(k0));vuela(i,'muni');C.mano.splice(i,1);C.desc.push(k0);fusLimpia();C.sel=null;C.muni+=v;C.quemadas=(C.quemadas||0)+1;cta('cq',c.base||k0);docQuema(c.base||k0);son(sVuelta);
 if(!turbo)setTimeout(()=>{splat('muni','+'+v,'cura');anim(elId('muni'),[{transform:'scale(1.25)',filter:'brightness(1.7) drop-shadow(0 0 .5em #7CC36A)'},{transform:'scale(1)',filter:'none'}],{duration:380})},260);pintar()}
// qué se guarda si no eliges: las de menor parque (las más fuertes)
function guardaAuto(){const L=C.mano.map((k,i)=>[i,k]).filter(x=>!CARTAS[x[1]].menor);if(L.length<=T.guarda)return L.map(x=>x[0]);return L.sort((a,b)=>parqueDe(a[1])-parqueDe(b[1])).slice(0,T.guarda).map(x=>x[0]).sort((a,b)=>a-b)}
function guardaPinta(){const I=C.keepI||[];modal={t:D('¿QUÉ GUARDAS?','WHAT DO YOU KEEP?'),sinOk:1,guarda:1,x:D(`Guardas hasta ${T.guarda} cartas para la próxima ronda. Las demás van al descarte.`,`You keep up to ${T.guarda} cards for next round. The rest go to the discard.`)+
  `</p><div class="bot3 gq">${C.mano.map((k,i)=>{const c=CARTAS[k],on=I.includes(i);if(c.menor)return '';return `<button class="opB ${on?'gon':''}" data-a="gsel" data-i="${i}"><b style="padding-top:.55em">${on?'✔ ':''}${D(...c.n)}</b><span>${D(...c.x)}</span></button>`}).join('')}</div><div class="ops"><button class="rojo" data-a="gok">${D('LISTO','DONE')} · ${I.length}/${T.guarda}</button></div><p>`}}
function guardaAbre(){C.keepI=guardaAuto();guardaPinta();son(sVuelta);pintar()}
function guardaToca(i){const I=C.keepI=C.keepI||[],j=I.indexOf(i);if(j>=0)I.splice(j,1);else{I.push(i);while(I.length>T.guarda)I.shift()}guardaPinta();son(sVuelta);pintar()}
function guardaOk(){C.keepK=(C.keepI||[]).map(i=>C.mano[i]).filter(Boolean);C.keepI=null;modal=null;accion(finRonda)}
async function botQuema(){const usa=k=>{const c=CARTAS[k],b=c.base||k;return !!c.nv||!!c.menor||b==='garand'||BOT_USA.includes(b)||(c.t==='acc'&&fusHay(k))};
 const nec=()=>{let n=0;enPie().filter(u=>!u.usado&&!u.pancho).map(u=>CL[u.cl].mun||0).sort((a,b)=>b-a).slice(0,T.libre?9:C.mando).forEach(m=>n+=m);C.mano.forEach(k=>{const c=CARTAS[k];if(c.t==='arma')n+=c.mun||0});return n};
 for(let g=0;g<8&&C&&C.muni<nec();g++){let L=C.mano.map((k,i)=>[i,k]).filter(x=>!usa(x[1]));if(!L.length)L=C.mano.map((k,i)=>[i,k]).filter(x=>CARTAS[x[1]].t!=='arma'&&!CARTAS[x[1]].menor);if(!L.length)break;L.sort((a,b)=>parqueDe(b[1])-parqueDe(a[1]));quemarCarta(L[0][0])}}
// ---------- FUSIÓN DE ACCESORIOS EN LAS ARMAS DEL HÉROE (etapa 85, v0.99.7, 19-dic-2026). Perilla T.fusion ----------
// Idea de Raúl (estilo Yu-Gi-Oh): cada arma tiene 3 casilleros grises a la derecha — arriba MIRA, en medio MUNICIÓN ESPECIAL, abajo CARGADOR.
// Un accesorio de tu mano se arrastra (o se toca y luego se toca el arma) a un arma de tu mano que lo admita y se FUSIONA con ella:
// el arma queda armada mientras siga en tu mano (también si la guardas para la otra ronda); al dispararla o descartarla, arma y accesorios van al descarte por separado.
// El arma fusionada vive en CARTAS como variante 'arma+fus_acc&acc' (igual que las mejoras y los pactos); solo existe dentro de la pelea.
const ACC_S=['mira','espe','carg'];
const ACC_OK={mira:['garand','carabina','bar18','boys'],
 espe:['garand','thompson','springfield','colt','coltm','revolver','kar98k','carabina','bar18','browning','escopeta','ithaca','m3','luger','mg42','boys','mosin','viuda'],
 carg:['garand','carabina','colt','coltm','luger','thompson','m3','bar18']};
const ACC_NAT={mira:['springfield','kar98k','mosin']};   // ya traen mira de fábrica
const ACC_I={mira:{d:1,mira:1},espe:{d:3,perf:1},carg:{x2:1}};
const ACC_TX={mira:[['Mira','Scope'],['+1 de daño; llega al fondo y a los de arriba.','+1 damage; reaches the rear and the high ones.']],
 espe:[['Munición especial','Special rounds'],['+3 de daño al que apuntas e ignora el blindaje.','+3 damage to your target and ignores armor.']],
 carg:[['Cargador extra','Extra magazine'],['dispara dos veces; el segundo tiro no gasta munición.','fires twice; the second shot uses no ammo.']]};
const ACC_CT={mira:['+1, llega al fondo y arriba.','+1, reaches rear and high.'],espe:['+3 al blanco, perfora.','+3 to target, pierces.'],carg:['dispara 2 veces.','fires twice.']};
const ACC_ICO={mira:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="12" cy="12" r="7"/><path d="M12 2v6M12 16v6M2 12h6M16 12h6"/></svg>',
 espe:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2c2.6 2.4 3.6 5.2 3.6 8v7H8.4v-7c0-2.8 1-5.6 3.6-8z"/><rect x="7.6" y="18.4" width="8.8" height="3.4" rx=".8"/></svg>',
 carg:'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 2h8v3H8zM7.4 6.4h9.2l1.6 13.2a2 2 0 0 1-2 2.2H7.8a2 2 0 0 1-2-2.2z"/></svg>'};
Object.assign(CARTAS,{
 ac_mira:{n:['Mira de rifle','Rifle scope'],t:'acc',obj:'w',acc:'mira',img:'c-kar98k.jpg',x:['<b>Accesorio · arriba.</b> Fusiónala con un rifle de tu mano: +1 de daño, y llega al fondo y a los de arriba.','<b>Attachment · top.</b> Fuse it with a rifle in your hand: +1 damage, and it reaches the rear and the high ones.']},
 ac_espe:{n:['Munición especial','Special rounds'],t:'acc',obj:'w',acc:'espe',img:'c-caja-municion.jpg',x:['<b>Accesorio · en medio.</b> Fusiónala con un arma de bala de tu mano: +3 de daño al que apuntas e ignora el blindaje.','<b>Attachment · middle.</b> Fuse it with a bullet weapon in your hand: +3 damage to your target and it ignores armor.']},
 ac_carg:{n:['Cargador extra','Extra magazine'],t:'acc',obj:'w',acc:'carg',img:'c-caja-municion.jpg',x:['<b>Accesorio · abajo.</b> Fusiónalo con un arma de tu mano: dispara dos veces. El segundo tiro no gasta munición.','<b>Attachment · bottom.</b> Fuse it with a weapon in your hand: it fires twice. The second shot uses no ammo.']}});
const FUS_INI=['ac_mira','ac_espe','ac_carg'];
function fusIniPon(){if(!P||P.fuIni||!T.fusion||!Array.isArray(P.mazo))return;FUS_INI.forEach(k=>{if(CARTAS[k])P.mazo.push(k)});P.fuIni=1}
let FUSV=null;   // la fusión de la carta cuya vista previa se está calculando
const fusNom=k=>D(...CARTAS[k].n);
// ¿este accesorio le queda a esta carta de la mano? true, o el letrero que explica por qué no
function fusVale(ka,kw){const a=CARTAS[ka],w=CARTAS[kw];if(!T.fusion||!a||a.t!=='acc'||!w)return D('Eso no se puede fusionar.','That cannot be fused.');
 if(w.t!=='arma')return D('Los accesorios solo van en un arma de tu mano.','Attachments only go on a weapon in your hand.');
 const b=w.base||kw,s=a.acc,nm=ACC_TX[s][0];
 if((w.fus||[]).some(q=>CARTAS[q].acc===s))return D(`${fusNom(kw)} ya tiene ese accesorio puesto.`,`${fusNom(kw)} already has that attachment.`);
 if(ACC_NAT[s]&&ACC_NAT[s].includes(b))return D(`${fusNom(kw)} ya trae mira de fábrica.`,`${fusNom(kw)} already comes with a scope.`);
 if(w.gasta||!ACC_OK[s].includes(b))return D(`${nm[0]} no le queda a ${fusNom(kw)}.`,`${nm[1]} does not fit ${fusNom(kw)}.`);
 return true}
const fusHay=ka=>!!C&&C.mano.some(kw=>fusVale(ka,kw)===true);
function fusGen(kw,ka){const c0=CARTAS[kw],de=c0.fusDe||kw,A=(c0.fus||[]).concat([ka]),K=de+'+fus_'+A.slice().sort().join('&');
 if(!CARTAS[K]){const c=CARTAS[de],I={d:0,perf:0,mira:0,x2:0};A.forEach(a=>{const q=ACC_I[CARTAS[a].acc];for(const p in q)I[p]+=q[p]});
  const ss=A.map(a=>CARTAS[a].acc).sort((x,y)=>ACC_S.indexOf(x)-ACC_S.indexOf(y)),tx=l=>ss.map(s=>`<b>+${ACC_TX[s][0][l]}:</b> ${ACC_CT[s][l]}`).join(' '),ch=n=>`<span style="display:block;font-size:${n>=3?.8:n===2?.86:.92}em;line-height:1.16">`;
  CARTAS[K]=Object.assign({},c,{base:c.base||de,fusDe:de,fus:A,fusI:I,fusS:ss,x:[ch(A.length)+c.x[0]+'<br>'+tx(0)+'</span>',ch(A.length)+c.x[1]+'<br>'+tx(1)+'</span>']})}
 return K}
// lo fusionado que ya no está en la mano (se disparó, se quemó o se descartó) se separa: el arma vuelve a ser la de siempre y sus accesorios van al descarte
function fusLimpia(){if(!C)return;['desc','mazo'].forEach(p=>{const L=C[p];if(!Array.isArray(L))return;for(let j=L.length-1;j>=0;j--){const c=CARTAS[L[j]];if(c&&c.fusDe){L[j]=c.fusDe;C.desc.push(...c.fus)}}})}
// los 3 casilleros de la derecha de cada arma: gris = le queda · apagado = no le queda · claro = ya lo trae · dorado = puesto
function fusSlots(k,i){if(!T.fusion)return '';const c=CARTAS[k];if(!c||c.t!=='arma')return '';const b=c.base||k,on=c.fusS||[],nv=C&&C.fusNew&&C.fusNew.k===k&&C.fusNew.i===i&&Date.now()-C.fusNew.t<520?C.fusNew.s:null,sel=C&&C.sel&&C.sel.t==='c'&&CARTAS[C.mano[C.sel.i]]&&CARTAS[C.mano[C.sel.i]].t==='acc'&&fusVale(C.mano[C.sel.i],k)===true?CARTAS[C.mano[C.sel.i]].acc:null;
 return `<i class="fsl">${ACC_S.map(s=>`<b class="${on.includes(s)?'on':ACC_NAT[s]&&ACC_NAT[s].includes(b)?'nat':!c.gasta&&ACC_OK[s].includes(b)?'ok':'no'}${nv===s?' pop':''}${sel===s?' cual':''}" data-s="${s}">${ACC_ICO[s]}</b>`).join('')}</i>${c.fusI?`<i class="fsm">${on.map(s=>`<b>${ACC_ICO[s]}</b>`).join('')}<u class="fdm">${(c.d||0)+c.fusI.d}${c.fusI.x2?' ×2':''}</u></i>`:''}`}
const fusZoomTx=k=>{const c=CARTAS[k];if(!T.fusion||!c||c.t!=='arma')return '';const b=c.base||k;return `<p class="chi"><b>${D('Accesorios','Attachments')}:</b> ${ACC_S.map(s=>`${D(...ACC_TX[s][0])} ${(c.fusS||[]).includes(s)?D('(puesto: ','(on: ')+D(...ACC_TX[s][1])+')':ACC_NAT[s]&&ACC_NAT[s].includes(b)?D('(ya la trae)','(built in)'):!c.gasta&&ACC_OK[s].includes(b)?'✓':'✗'}`).join(' · ')}</p>`};
// la animación: el accesorio vuela a su casillero, el arma destella y el casillero se enciende
function fusFx(i,w,w2,s,K){if(turbo)return;const a=raiz.querySelector(`.cMano .ct[data-i="${i}"]`),b=raiz.querySelector(`.cMano .ct[data-i="${w}"]`);if(!a||!b)return;
 const ra=a.getBoundingClientRect(),sl=b.querySelector(`.fsl b[data-s="${s}"]`)||b,rs=sl.getBoundingClientRect(),dx=rs.left+rs.width/2-ra.left-ra.width/2,dy=rs.top+rs.height/2-ra.top-ra.height/2,g=a.cloneNode(true);
 g.className='ct';g.removeAttribute('data-id');g.style.cssText=`position:absolute;left:${ra.left}px;top:${ra.top}px;width:${ra.width}px;height:${ra.height}px;margin:0;transform:none;--k:${ra.width/500};transition:none;z-index:90;pointer-events:none`;fx.appendChild(g);
 g.animate([{transform:'translate(0,0) scale(1) rotate(0deg)',opacity:1,filter:'none'},{transform:`translate(${dx*.45}px,${dy*.45-ra.height*.3}px) scale(1.12) rotate(-9deg)`,opacity:1,filter:'brightness(1.5)',offset:.42},{transform:`translate(${dx}px,${dy}px) scale(.1) rotate(20deg)`,opacity:.25,filter:'brightness(3)'}],{duration:440,easing:'cubic-bezier(.4,0,.6,1)'}).finished.then(()=>g.remove(),()=>g.remove());
 setTimeout(()=>{if(!C)return;const e=raiz.querySelector(`.cMano .ct[data-i="${w2}"]`);if(!e)return;const r=e.getBoundingClientRect(),q=e.querySelector(`.fsl b[data-s="${s}"]`),c=q?centro(q):[r.right,r.top+r.height/2],I=CARTAS[K].fusI,n=(CARTAS[K].fus||[]).length;
  const aro=pon('fusAro',`left:${c[0]}px;top:${c[1]}px`),luz=pon('fusLuz',`left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px`),tx=pon('fusTx'+(n>=3?' tres':''),`left:${r.left+r.width/2}px;top:${r.top-4}px`);
  tx.textContent=n>=3?D('¡FUSIÓN COMPLETA!','FULL FUSION!'):D('¡FUSIÓN!','FUSED!')+' '+((CARTAS[K].d||0)+I.d)+(I.x2?' ×2':'');son(sGolpe);
  setTimeout(()=>{aro.remove();luz.remove()},720);setTimeout(()=>tx.remove(),1400)},420)}
// jugar un accesorio = ponérselo a un arma de tu mano (obj.w = su lugar en la mano)
function fusPone(i,obj){const k=C.mano[i],c=CARTAS[k];if(!c)return;if(obj&&obj.quema)return quemarCarta(i);if(C.turnoZ)return;
 const w=obj?obj.w:null;if(w==null||w===i||!C.mano[w])return aviso(fusHay(k)?D('Es un accesorio: arrástralo a un arma de tu mano, o tócalo y luego toca el arma.','It is an attachment: drag it onto a weapon in your hand, or tap it and then tap the weapon.'):D('No tienes en la mano un arma a la que le quede. Puedes quemarlo por munición.','No weapon in your hand fits it. You can burn it for ammo.'));
 const kw=C.mano[w],v=fusVale(k,kw);if(v!==true)return aviso(v);
 const K=fusGen(kw,k),w2=w>i?w-1:w;fusFx(i,w,w2,c.acc,K);C.mano[w]=K;C.mano.splice(i,1);C.sel=null;C.fusNew={k:K,i:w2,s:c.acc,t:Date.now()};cta('fu',c.acc);C.fusN=(C.fusN||0)+1;son(sVuelta);pintar();
 const I=CARTAS[K].fusI;return aviso(D(`${fusNom(kw)} + ${fusNom(k)}: ahora pega ${(CARTAS[K].d||0)+I.d}${I.x2?', dos veces':''}.`,`${fusNom(kw)} + ${fusNom(k)}: it now hits for ${(CARTAS[K].d||0)+I.d}${I.x2?', twice':''}.`))}
// el segundo tiro del cargador extra: al mismo zombi si sigue en pie; si no, al más débil que tengas a tiro
async function fusOtra(k,c,obj,g0){const j=C.desc.lastIndexOf(k);if(j<0)return;const z0=obj&&obj.z,ok=x=>x&&x.hp>0&&!x.tierra&&!x.ocu&&!trasBarr(x)&&(C.alc||!alFondo(x));
 let z=ok(z0)?z0:null;if(!z&&z0)z=((g0||grupoDe(z0)||[]).filter(ok).sort((a,b)=>a.hp-b.hp)[0])||vivos().filter(ok).sort((a,b)=>a.hp-b.hp)[0];if(!z)return;
 C.desc.splice(j,1);C.mano.push(k);C.muni+=c.mun||0;if(C.fusOn)C.fusOn.pend=1;C.fus2=(C.fus2||0)+1;
 if(!turbo){pintar();splat('heroe',D('¡OTRA VEZ!','AGAIN!'),'txt');await espera(280)}
 if(!C||fase!=='pelea')return;await jugarCarta0(C.mano.length-1,{z})}
// el bot: pone cada accesorio en el arma más armada (o más fuerte) que pueda disparar
function fusBot(){if(!T.fusion||!C||fase!=='pelea')return;for(let q=0;q<4;q++){let hecho=false;for(let i=0;i<C.mano.length&&!hecho;i++){const c=CARTAS[C.mano[i]];if(!c||c.t!=='acc')continue;
  const ws=C.mano.map((k,j)=>j).filter(j=>fusVale(C.mano[i],C.mano[j])===true&&C.muni>=(CARTAS[C.mano[j]].mun||0));if(!ws.length)continue;
  ws.sort((a,b)=>(CARTAS[C.mano[b]].fus||[]).length-(CARTAS[C.mano[a]].fus||[]).length||(CARTAS[C.mano[b]].d||0)-(CARTAS[C.mano[a]].d||0));fusPone(i,{w:ws[0]});hecho=true}if(!hecho)break}}
async function jugarCarta(i,obj){const k9=C.mano[i],c9=CARTAS[k9],key9=c9&&(c9.base||k9),a9=C.alc;if(c9&&c9.t==='acc')return fusPone(i,obj);if(!turbo&&c9&&obj&&obj.z&&CARTA_CORTA[key9]&&alFondo(obj.z)){aviso(FONDO_TX());return}
 const F=c9&&c9.fusI&&!(obj&&obj.quema)?c9.fusI:null,n9=F?C.mano.filter(x=>x===k9).length:0,g9=F&&obj&&obj.z?(grupoDe(obj.z)||[]).slice():null;C.alc=CARTA_LARGA[key9]||(F&&F.mira)?1:0;if(F)C.fusOn={d:F.d,perf:F.perf,mira:F.mira,pend:1};const hd9=C.heD,hm9=C.heMira;C.heD=c9&&c9.t==='arma'?(c9.d||0):null;C.heMira=!!(c9&&((F&&F.mira)||(ACC_NAT.mira||[]).includes(key9)));
 try{const r=T.pactos&&c9&&c9.pac?await pacJuega(i,obj,k9,c9):await jugarCarta0(i,obj);
  if(F&&F.x2&&C&&fase==='pelea'&&!P.fin&&C.mano.filter(x=>x===k9).length<n9)await fusOtra(k9,c9,obj,g9);return r}
 finally{if(C){C.alc=a9;C.fusOn=null;C.heD=hd9;C.heMira=hm9;if(c9&&c9.fusDe)fusLimpia()}}}
async function jugarCarta0(i,obj){const k0=C.mano[i],c=CARTAS[k0];if(!c)return;const key=c.base||k0;if(obj&&obj.quema)return quemarCarta(i);
 if(obj&&obj.z&&obj.z.tierra&&!c.area)return aviso(D('Está bajo tierra: todavía no se le puede pegar.','It is underground: it cannot be hit yet.'));
 if(obj&&obj.z&&(obj.z.ocu||trasBarr(obj.z))&&!c.area&&!turbo)return aviso(D('No se le puede apuntar: está oculto o tapado.','It cannot be targeted: it is hidden or covered.'));
 if(obj&&obj.u&&tendido(obj.u)&&key!=='botiquin')return aviso(D('Está herido de gravedad: primero hay que levantarlo.','He is gravely wounded: get him back up first.'));
 const gasta=dest=>{vuela(i,dest);C.mano.splice(i,1);if(c.gasta){const j=P.mazo.indexOf(k0);if(j>=0)P.mazo.splice(j,1)}else C.desc.push(k0);C.sel=null;
  cta('cj',key);if(c.menor)heLuego('menor',.75,200,900);if(c.masMun)C.muni+=pagaM(c.masMun);if(c.cob)C.heroCob+=c.cob;if(c.rob)robar(c.rob);
  if(esH('fusilero')&&!c.menor){C.cj=(C.cj||0)+1;if(C.cj%3===0){C.bono3=1;if(!turbo)setTimeout(()=>splat('heroe','+2','txt'),300)}}};
 if(c.m&&C.mando<prCostoVer(c))return aviso(D(`Pide ${c.m} de Mando.`,`Needs ${c.m} Command.`));
 if(obj&&obj.u&&obj.u.acido>0&&(key==='trazadora'||key==='bayoneta'||key==='alambre'||key==='mira'||key==='casco'||key==='placas'))return aviso(D('Está cubierto de ácido: nada le dura. Primero cúralo.','He is covered in acid: nothing sticks. Heal him first.'));
 if(c.t==='trampa'){if(C.turnoZ)return;const tu=c.obj==='u'?(obj&&obj.u):null;
  if(c.obj==='u'){if(!tu)return aviso(D('Esa trampa se le pone a un soldado: tócalo.','That trap goes on a soldier: tap him.'));if(tendido(tu))return aviso(D('Está herido de gravedad: no puede llevar una trampa.','He is gravely wounded: he cannot carry a trap.'));
   if(trDe(tu).length)return aviso(D(`${tu.pancho?'Pancho':corto(tu.s.nom)} ya lleva una trampa.`,`${tu.pancho?'Pancho':corto(tu.s.nom)} already carries a trap.`))}
  C.mando-=prCosto(c);vuela(i,tu?'u'+tu.s.id:'trampas');C.mano.splice(i,1);C.sel=null;C.tr=C.tr||[];C.tr.push(tu?{k:k0,r:C.ronda,u:tu.s.id}:{k:k0,r:C.ronda});cta('tq',key);cta('cj',key);
  if(c.rob)robar(c.rob);if(c.masMun)C.muni+=pagaM(c.masMun);if(c.cob)C.heroCob+=c.cob;
  while(C.tr.length>trMax()){const o=C.tr.shift();C.desc.push(o.k);aviso(D(`No caben más de ${trMax()} trampas: ${CARTAS[o.k].n[0]} se quita.`,`No room for more than ${trMax()} traps: ${CARTAS[o.k].n[1]} is removed.`))}
  son(sVuelta);pintar();return aviso(tu?D(`${CARTAS[k0].n[0]} puesta en ${tu.pancho?'Pancho':corto(tu.s.nom)}: se dispara cuando lo ataquen.`,`${CARTAS[k0].n[1]} set on ${tu.pancho?'Pancho':corto(tu.s.nom)}: it fires when he is attacked.`):D(`Trampa puesta, boca abajo: ${CARTAS[k0].n[0]}.`,`Trap set, face down: ${CARTAS[k0].n[1]}.`))}
 if(T.doctrinas&&DOCS_NUEVAS.includes(key))return void await docJuega(c,k0,key,obj,gasta);
 if(c.menor){const u=obj&&obj.u,z=obj&&obj.z,h=obj&&obj.h;
  if(key==='menor_fusilero'){if(!u)return;C.mando-=prCosto(c);gasta();masB(u,2,'cubrete');son(sVuelta);pintar();return aviso(D(`¡Cúbrete! ${corto(u.s.nom)} gana Blindaje 2 esta ronda.`,`Head down! ${corto(u.s.nom)} gains Armor 2 this round.`))}
  if(key==='menor_medico'){if(h){if(P.salud>=P.saludMax)return aviso(D('Estás entero.','You are at full health.'));C.mando-=prCosto(c);gasta('heroe');P.salud=Math.min(P.saludMax,P.salud+2);if(!turbo)setTimeout(()=>splat('heroe','+2','cura'),40)}
   else{if(!u)return;if(u.s.hp>=u.s.hpMax)return aviso(D(`${corto(u.s.nom)} está entero.`,`${corto(u.s.nom)} is at full health.`));C.mando-=prCosto(c);gasta();u.s.hp=Math.min(u.s.hpMax,u.s.hp+2);const id='u'+u.s.id;if(!turbo)setTimeout(()=>splat(id,'+2','cura'),40)}son(sVuelta);pintar();return}
  if(key==='menor_demoliciones'){if(!z)return;C.mando-=prCosto(c);gasta('heroe');await fxArea('heroe',[z],'granadero');C.quien='heroe';await golpe(z,2,'expl');if(!C||fase!=='pelea')return;C.quien=null;return void await reviso()}
  if(key==='menor_francotirador'){if(!z)return;C.mando-=prCosto(c);gasta('heroe');if(!z.marca)z.marca=2;if(!turbo)fxMarca(z.id);son(sVuelta);pintar();return aviso(D('Señalado: el siguiente ataque le hace 2 más.','Called: the next attack deals 2 more.'))}
  return}
 if(c.t==='mun'){C.muni+=pagaM(c.v);gasta('muni');son(sVuelta);setTimeout(()=>anim(elId('muni'),[{transform:'scale(1.22)',filter:'brightness(1.6)'},{transform:'scale(1)',filter:'none'}],{duration:320}),260);return}
 if(key==='garand'){const z=obj&&obj.z;if(!z)return;if(C.muni<c.mun)return faltaMun(c.mun,'heroe');C.muni-=c.mun;gasta('heroe');const otroZ=c.otro?(grupoDe(z)||[]).filter(x=>x.hp>0&&x!==z).sort((a,b)=>a.hp-b.hp)[0]:null;await fxTiro('heroe',otroZ?[z,otroZ]:[z],PERFIL_HE[P.heroe||'fusilero'],SON_HE[P.heroe||'fusilero']);C.quien='heroe';PAR=otroZ?[z,otroZ]:null;await golpe(z,c.d+(amu('mira')?2:0)+(esH('francotirador')&&!C.balaR?(C.balaR=1,2):0),'bala',c.perf);if(c.quema&&z.hp>0){z.quema=T.quemaR;pintar()}if(otroZ&&otroZ.hp>0)await golpe(otroZ,c.otro,'bala',c.perf);PAR=null;if(!C||fase!=='pelea')return;C.quien=null;if(z.hp<=0&&!z.jefe)heDice('mata',.4);return void await reviso()}
 if(key==='molotov'||key==='granada'){const z=obj&&obj.z;if(!z)return;C.mando-=prCosto(c);const g=(grupoDe(z)||[]).filter(x=>x.hp>0),tp=key==='granada'?'expl':'fuego';gasta('heroe');await fxArea('heroe',g,key==='granada'?'granadero':'molotov');C.quien='heroe';C.area=1;for(const x of g){if(tp==='fuego')x.quema=T.quemaR;await golpe(x,key==='granada'?4:2,tp)}C.area=0;C.quien=null;return void await reviso()}
 if(key==='silencio'){C.mando-=prCosto(c);C.silencio=C.ronda;gasta('heroe');son(sVuelta);return aviso(D('Silencio: hasta tu próximo turno nadie llama a nadie.','Silence: nobody calls anybody until your next turn.'))}
 if(key==='cobertura'){const z=obj&&obj.z;if(!z)return;C.mando-=prCosto(c);(grupoDe(z)||[z]).forEach(x=>{if(x.hp>0)x.supr=Math.max(x.supr||0,1)});gasta('heroe');son(sVuelta);pintar();return aviso(D('Fuego de cobertura: esa agrupación pega 1 menos esta ronda.','Covering fire: that cluster hits 1 less this round.'))}
 if(key==='firmes'){C.mando-=prCosto(c);enPie().filter(u=>u.pos<3).forEach(u=>{const r=masB(u,2,'firmes');if(r)setTimeout(()=>splat('u'+u.s.id,'+'+r,'bloq'),300)});gasta();son(sVuelta);return aviso(D('¡Firmes! El frente aguanta.','Stand fast! The front holds.'))}
 if(key==='marcado'){const z=obj&&obj.z;if(!z)return;C.mando-=prCosto(c);z.marca=1;gasta('heroe');son(sVuelta);pintar();return aviso(D('Blanco marcado: el siguiente ataque le hace 3 más.','Marked target: the next attack deals 3 more.'))}
 if(key==='cafe'){gasta('heroe');son(sVuelta);return aviso(D('Café: robas 2 cartas.','Coffee: you draw 2 cards.'))}
 if(key==='discrecion'){const z=obj&&obj.z;if(!z)return;C.mando-=prCosto(c);gasta();if(T.libre){z.disc=C.ronda;if(!turbo)fxMarca(z.id);aviso(D(`Fuego a discreción: cada ataque de tus soldados contra ${nomZ(z)} hace +2 esta ronda.`,`Fire at will: every soldier attack on ${nomZ(z)} deals +2 this round.`));pintar();return}C.dmod=-1;try{for(const u of enPie()){if(z.hp<=0)break;if(u.usado||(esCur(u))||!alcanza(u))continue;await atacar(u,z,false,true);if(!C||fase!=='pelea')return}}finally{if(C)C.dmod=0}return}
 if(key==='repliegue'){const u=obj&&obj.u;if(!u)return;const p={0:3,3:0,2:4,4:2}[u.pos];if(p==null)return aviso(D('El del centro no tiene a nadie detrás: elige a uno de un costado.','The center man has nobody behind him: pick one on a flank.'));
  C.mando-=prCosto(c);const v=enMesa().find(x=>x.pos===p&&x!==u),a=u.pos;u.pos=p;if(v)v.pos=a;gustoPos(u,v);[u,v].forEach(x=>{if(x){x.seMovio=1;x.sost=0;x.ultAt=-9}});sacosZap();gasta('u'+u.s.id);son(sDesliz);return aviso(v?D(`${corto(u.s.nom)} y ${corto(v.s.nom)} cambian de fila.`,`${corto(u.s.nom)} and ${corto(v.s.nom)} swap rows.`):D(`${corto(u.s.nom)} cambia de fila.`,`${corto(u.s.nom)} changes rows.`))}
 if(key==='mira'||key==='casco'||key==='placas'){const u=obj&&obj.u;if(!u)return;if(u[key])return aviso(D(`${corto(u.s.nom)} ya lo lleva.`,`${corto(u.s.nom)} already has one.`));
  u[key]=1;if(key==='placas')masB(u,1,'placas',1);gasta('u'+u.s.id);son(sVuelta);setTimeout(()=>splat('u'+u.s.id,key==='mira'?'+2':key==='placas'?'+1':D('CASCO','HELMET'),key==='mira'?'expl':'bloq'),300);return}
 if(key==='sulfamida'){const cv=c.v||1;enPie().forEach(u=>{limpiaEst(u);if(u.s.hp<u.s.hpMax){u.s.hp=Math.min(u.s.hpMax,u.s.hp+cv);setTimeout(()=>splat('u'+u.s.id,'+'+cv,'cura'),300)}});if(c.inf)P.inf=Math.max(0,P.inf-1);gasta();son(sVuelta);return aviso(D('Sulfamida: nadie sangra ni carga ácido.','Sulfa powder: nobody bleeds or carries acid.'))}
 if(key==='torniquete'){const u=obj&&obj.u;if(!u)return;const cv=c.v||2;u.sangra=0;u.torni=1;u.s.hp=Math.min(u.s.hpMax,u.s.hp+cv);if(c.inf)P.inf=Math.max(0,P.inf-1);gasta('u'+u.s.id);son(sVuelta);setTimeout(()=>splat('u'+u.s.id,'+'+cv,'cura'),300);return aviso(D(`Torniquete: ${corto(u.s.nom)} ya no sangra en esta pelea.`,`Tourniquet: ${corto(u.s.nom)} cannot bleed again this fight.`))}
 if(c.nv&&T.legend!==undefined)return void await armaNv(c,k0,obj&&obj.z,gasta);
 if(key==='thompson'||key==='bazuca'||key==='cuchillo'||key==='petardos'||key==='springfield'){const z=obj&&obj.z;if(key!=='petardos'&&!z)return;if(C.muni<c.mun)return faltaMun(c.mun,'heroe');
  const g=key==='petardos'?vivos():(grupoDe(z)||[z]).filter(x=>x.hp>0),bl=key==='thompson'?[z].concat(g.filter(x=>x!==z).sort((a,b)=>a.hp-b.hp).slice(0,2)):key==='cuchillo'||key==='springfield'?[z]:g,tp=key==='thompson'||key==='springfield'?'bala':key==='cuchillo'?'filo':'expl';
  C.muni-=c.mun;gasta('heroe');if(key==='thompson'||key==='cuchillo'||key==='springfield')await fxTiro('heroe',bl,key==='cuchillo'?'filo':key==='springfield'?'franco':'fusil',key==='cuchillo'?'arma-bayoneta':SON_HE[P.heroe||'fusilero']);else await fxArea('heroe',bl,'granadero');
  C.quien='heroe';C.area=key==='cuchillo'||key==='springfield'?0:1;for(const x of bl){if(x.hp<=0)continue;await golpe(x,key==='bazuca'&&x!==z?3:c.d,tp,c.perf);if(c.quema&&x.hp>0)x.quema=T.quemaR}C.area=0;C.quien=null;pintar();return void await reviso()}
 if(key==='humo'){C.humoR=1;gasta('heroe');son(sVuelta);fxHumo();return aviso(D('Humo: esta ronda nadie se te cuela.','Smoke: nobody slips through to you this round.'))}
 if(key==='relevo'){C.relevo=2;gasta('heroe');son(sVuelta);return aviso(D('Relevo: mueve a dos soldados gratis esta ronda.','Relief: move two soldiers for free this round.'))}
 if(key==='alambre'){const u=obj&&obj.u;if(!u)return;C.mando-=prCosto(c);(C.alam=C.alam||{})[u.pos]=1;gasta('u'+u.s.id);son(sVuelta);return aviso(D(`Alambre de púas en el puesto de ${corto(u.s.nom)}.`,`Barbed wire at ${corto(u.s.nom)}'s post.`))}
 if(key==='bayoneta'){const u=obj&&obj.u;if(!u)return;if(u.pos>=3)return aviso(D('La bayoneta es para un soldado del frente.','The bayonet is for a front soldier.'));C.mando-=prCosto(c);u.bayo=1;gasta('u'+u.s.id);son(sVuelta);return aviso(D(`${corto(u.s.nom)} cala la bayoneta.`,`${corto(u.s.nom)} fixes his bayonet.`))}
 if(key==='todos'){const z=obj&&obj.z;if(!z)return;const g=grupoDe(z);C.mando-=prCosto(c);gasta();
  if(T.libre){C.todosG=g;C.todosR=C.ronda;aviso(D('¡Todos a una! Esta ronda, dispararle a esa agrupación no gasta munición.','All together! This round, firing at that cluster costs no ammo.'));if(!turbo)(g||[]).filter(x=>x.hp>0).forEach(x=>fxMarca(x.id));pintar();return}
  for(const u of enPie())if(!u.usado&&!(esCur(u))&&alcanza(u)){const v=(g||[]).filter(x=>x.hp>0).sort((a,b)=>a.hp-b.hp)[0]||vivos()[0];if(!v)break;await atacar(u,v,false,true);if(!C||fase!=='pelea')return}
  return}
 if(key==='cubierto'){C.mando-=prCosto(c);enPie().forEach(u=>{const r=masB(u,T.cub,'cubierto');if(r)setTimeout(()=>splat('u'+u.s.id,'+'+r,'bloq'),300)});gasta();son(sVuelta);return aviso(D('¡Todos a cubierto!','Everyone takes cover!'))}
 if(key==='aliento'){const u=obj&&obj.u;if(!u||!u.usado)return aviso(D('Elige a un soldado que ya actuó.','Pick a soldier who already acted.'));C.mando-=prCosto(c);u.usado=false;gasta('u'+u.s.id);return}
 if(key==='sacos'){C.heroCob+=3;gasta('heroe');son(sVuelta);setTimeout(()=>splat('heroe','+3','bloq'),300);return}
 if(key==='botiquin'){let id;const cv=c.v||5;if(obj&&obj.h){if(P.salud>=P.saludMax)return aviso(D('Estás entero: guárdalo.','You are at full health: save it.'));P.salud=Math.min(P.saludMax,P.salud+cv);id='heroe'}
   else if(obj&&obj.u){if(obj.u.s.hp>=obj.u.s.hpMax&&!conEstado(obj.u))return aviso(D(`${corto(obj.u.s.nom)} está entero: guárdalo.`,`${corto(obj.u.s.nom)} is at full health: save it.`));const td=alzar(obj.u);limpiaEst(obj.u);obj.u.s.hp=Math.min(obj.u.s.hpMax,obj.u.s.hp+cv);id='u'+obj.u.s.id;if(td)aviso(D(`El botiquín levanta a ${corto(obj.u.s.nom)}: vuelve a la pelea con ${obj.u.s.hp}.`,`The medkit gets ${corto(obj.u.s.nom)} back up: he rejoins the fight with ${obj.u.s.hp}.`))}else return;if(c.inf)P.inf=Math.max(0,P.inf-1);gasta(id);son(sVuelta);setTimeout(()=>splat(id,'+'+cv,'cura'),300);return}
 if(key==='trazadora'){const u=obj&&obj.u;if(!u)return;
   if(u.pancho||!TRAZ[famDe(u.cl)])return aviso(D('Las trazadoras son para el Tirador, el Escopetero o el Señalero.','Tracers are for the Marksman, the Shotgunner or the Signalman.'));
   if(u.traz)return aviso(D(`${corto(u.s.nom)} ya lleva trazadoras.`,`${corto(u.s.nom)} already carries tracers.`));
   u.traz+=2;gasta('u'+u.s.id);son(sVuelta);setTimeout(()=>splat('u'+u.s.id,'+2','expl'),300);return}
 if(key==='bengala'){const u=enPie().find(u=>u.cl==='senalero'&&!u.pancho);if(!u)return aviso(D('No tienes señalero en la mesa.','You have no signalman on the table.'));if(!bengC().length)return aviso(SIN_BENG());gasta();return void await bengala(u)}}
// ---------- HERIDO DE GRAVEDAD (idea de Raúl, 14-dic) ----------
// El soldado que llega a 0 no cae: queda tendido T.graveR rondas. No actúa, no frena a nadie y los zombis no lo rematan.
// Cualquier cura lo levanta (Camillero, Botiquín, Triaje); 1 de Mando lo estabiliza: sale de la pelea y vuelve con 1 de vida.
// Si ganas o te retiras, sale con 1. Cada soldado lo aguanta T.graveMax veces por campaña (s.graves); a la siguiente cae de una vez.
// Con T.graveNom, al que Mammon le tiene el nombre («Pancho») no hay quién lo levante: cae directo. La Morfina y el rosario van antes.
const puedeGrave=u=>!!T.grave&&(u.s.graves||0)<T.graveMax&&!(T.graveNom&&u.pancho);
// ---------- ESTADOS DEL SOLDADO (15-dic) ----------
// SANGRADO (lo dejan el Perro y el Corredor si le hacen daño): pierde T.sangra al empezar cada turno enemigo, T.sangraR rondas.
// ÁCIDO (el Gaseado): le deshace lo que le pusiste (sacos, trazadoras, bayoneta, mina, alambre de su puesto) y, mientras dura
// (T.acidoR rondas), no tiene blindaje ni se le puede poner nada. El blindaje propio de su clase vuelve cuando se le quita.
// Curarlo (Camillero, Botiquín o el Triaje de Russo) quita los dos. Un soldado tendido no trae estados.
// masB: toda suma de blindaje pasa por aquí y anota de dónde vino (u.pq), para explicarlo al tocar al soldado.
// devuelve cuánto le entró de verdad (Agradecido: el doble; Mal ajustado: la mitad, que puede ser 0) o false si no se le puede poner (ácido)
function masB(u,n,k,fijo){if(!u||!n||u.acido>0)return false;if(tieneC(u,'agradecido')){n*=2;carVe(u.s,u)}else if(tieneC(u,'malajustado')){n=Math.floor(n/2);carVe(u.s,u);if(!n)return 0}
 u[fijo?'fijo':'blind']+=n;const m=u.pq=u.pq||{b:{},f:{}},o=fijo?m.f:m.b;o[k]=(o[k]||0)+n;return n}
const conEstado=u=>!!u&&(u.sangra>0||u.acido>0||u.sus>0||(!!C&&!!C.hues&&!!u.s&&C.hues.id===u.s.id));
function limpiaEst(u){if(!conEstado(u))return null;if(!(u.sangra>0)&&!(u.acido>0)&&!(u.sus>0))return null;if(u.sus>0&&!(u.sangra>0)&&!(u.acido>0)){u.sus=0;return [' Deja de oír al Susurrador.',' He stops hearing the Whisperer.']}u.sus=0;const sg=u.sangra>0,ac=u.acido>0;u.sangra=0;u.acido=0;
 return sg&&ac?[' Le corta la hemorragia y le lava el ácido.',' The bleeding stops and the acid is washed off.']:sg?[' Le corta la hemorragia.',' The bleeding stops.']:[' Le lava el ácido.',' The acid is washed off.']}
function sangrar(u,z){if(!u||u.s.hp<=0||tendido(u))return;if(tieneP(u,'pato')||u.torni)return;u.sangra=T.sangraR;P.stats.sangrados=(P.stats.sangrados||0)+1;if(z)P.reac[z.n]=1;const id='u'+u.s.id;
 if(!turbo)setTimeout(()=>{splat(id,D('SANGRA','BLEEDING'),'txt');onda(id,'#ff3a2a')},420);
 aviso(D(`${corto(u.s.nom)} quedó sangrando: pierde ${T.sangra} al empezar cada turno enemigo, ${T.sangraR} rondas. Cúralo y se corta.`,`${corto(u.s.nom)} is bleeding: he loses ${T.sangra} at the start of each enemy turn, for ${T.sangraR} rounds. Heal him to stop it.`))}
function acidar(u,z){if(!u||u.s.hp<=0||tendido(u))return;if(nvP(u,'estomago')===2)return;const pq=u.pq||{b:{},f:{}},pf=Object.values(pq.f||{}).reduce((a,b)=>a+b,0),q=[],qe=[];
 if(blindDe(u)>0){q.push('el blindaje');qe.push('his armor')}if(u.traz){q.push('las trazadoras');qe.push('his tracers')}if(u.bayo){q.push('la bayoneta');qe.push('his bayonet')}if(u.mina){q.push('la mina');qe.push('his mine')}if(C.alam&&C.alam[u.pos]){q.push('el alambre');qe.push('the wire')}
 u.fijo=Math.max(0,u.fijo-pf);u.blind=0;u.pq={b:{},f:{}};u.traz=0;u.bayo=0;u.mina=0;if(C.alam)delete C.alam[u.pos];
 u.acido=Math.max(1,T.acidoR-(tieneP(u,'estomago')?1:0));u.acidoDe=C.ronda;P.stats.acidos=(P.stats.acidos||0)+1;if(z)P.reac[z.n]=1;const id='u'+u.s.id,y=a=>a.length>1?a.slice(0,-1).join(', ')+' y '+a[a.length-1]:a[0],and=a=>a.length>1?a.slice(0,-1).join(', ')+' and '+a[a.length-1]:a[0];
 if(!turbo)setTimeout(()=>{splat(id,D('ÁCIDO','ACID'),'txt');onda(id,'#a8ff3a')},420);
 aviso(D(`¡Ácido! ${corto(u.s.nom)}${q.length?' pierde '+y(q)+' y':''} no aguanta blindaje ni mejoras ${T.acidoR} rondas. Cúralo y se limpia.`,`Acid! ${corto(u.s.nom)}${qe.length?' loses '+and(qe)+' and':''} can hold no armor or upgrades for ${T.acidoR} rounds. Heal him to wash it off.`))}
const estados=u=>u.sangra>0||u.acido>0?`<i class="ests">${u.sangra>0?`<i class="est sg"><u>${u.sangra}</u></i>`:''}${u.acido>0?`<i class="est ac"><u>${u.acido}</u></i>`:''}</i>`:'';
function tumba(u){(C.cayoG=C.cayoG||{})[u.s.id]=1;u.sangra=0;u.acido=0;if(u.pq)u.pq.b={};u.s.hp=0;u.grave=T.graveR;u.graveDe=C.ronda;u.s.graves=(u.s.graves||0)+1;u.usado=true;u.oculto=false;u.blind=0;P.stats.graves=(P.stats.graves||0)+1;cta('gv',u.cl);heLuego('cae',1,450);
 const q=T.graveMax-u.s.graves;aviso(D(`${u.s.nom} cayó herido de gravedad. Tienes ${T.graveR} rondas: cúralo y se levanta, o estabilízalo con 1 de Mando.${q<=0?' Ya no aguanta otra.':''}`,`${u.s.nom} is gravely wounded. You have ${T.graveR} rounds: heal him and he gets up, or stabilize him for 1 Command.${q<=0?' He cannot take another.':''}`))}
function caer(u,tarde){heLuego('pierde',1,650,5000);u.s.hp=0;u.grave=0;u.s.caido=P.mapa.n;u.s.cayoDia=P.dia;if(C&&C.zAhora)u.s.cayoPor=C.zAhora;C.caidos.push(u.s.nom);legar(u.s);(P.cayeronHoy=P.cayeronHoy||[]).push(u.s.nom);P.stats.bajas++;if(tarde)P.stats.bajasTarde=(P.stats.bajasTarde||0)+1;if(u.pos>=3)P.stats.bajasAtras=(P.stats.bajasAtras||0)+1;
 aviso(tarde?D(`Nadie llegó a tiempo: ${u.s.nom} murió de sus heridas. El demonio de este mapa se lleva su nombre.`,`No one reached him in time: ${u.s.nom} died of his wounds. The demon of this map takes his name.`):D(`${u.s.nom} cayó. El demonio de este mapa se lleva su nombre.`,`${u.s.nom} fell. The demon of this map takes his name.`))}
// antes de curarlo: si estaba tendido deja de estarlo y esta ronda ya no actúa
function alzar(v){if(!tendido(v))return false;v.grave=0;v.usado=true;P.stats.alzados=(P.stats.alzados||0)+1;heLuego('alza',.6,600);if(!turbo){const id='u'+v.s.id;setTimeout(()=>{onda(id,'#8cff6e');splat(id,D('¡ARRIBA!','UP!'),'txt')},420)}return true}
function estabilizar(u){if(!C||!tendido(u)||C.turnoZ)return false;if(C.mando<1){aviso(D('No te queda Mando.','No Command left.'));return false}
 C.mando--;u.grave=0;u.s.hp=1;C.mesa.splice(C.mesa.indexOf(u),1);(C.estables=C.estables||[]).push(u.s.nom);P.stats.estables=(P.stats.estables||0)+1;C.sel=null;son(sVuelta);
 aviso(D(`Sacan a ${u.s.nom} en camilla: queda fuera de esta pelea y vuelve con 1 de vida.`,`${u.s.nom} is carried off on a stretcher: he is out of this fight and comes back with 1 health.`));return true}
// al acabar la pelea (ganes o te retires) los tendidos salen con 1
function salvaTendidos(){const l=[];if(C)C.mesa.forEach(u=>{if(tendido(u)){u.s.hp=1;u.grave=0;l.push(u.s.nom)}});return l.concat((C&&C.estables)||[])}
const heridas=s=>T.grave&&s.graves?`<i class="gv">${'<u></u>'.repeat(Math.min(s.graves,T.graveMax))}${'<s></s>'.repeat(Math.max(0,T.graveMax-s.graves))}</i>`:'';
// ---------- EL HÉROE HABLA EN LA CAMPAÑA (15-dic) ----------
// Voz siempre en inglés; el globo sale en el idioma del jugador. Momentos nuevos (voz/camp-{héroe}.mp3, tramos en HE_T):
// orden = su orden especial · cae = un soldado queda herido de gravedad · alza = lo levantan · pierde = un soldado cae
// nombre = le dices su nombre a un «Pancho» · mal = quedas con un tercio de vida o menos · gana = cae Mammon.
// «mata», «retira» y «ve» usan lo que el juego principal ya tenía grabado. Las nuevas de Sánchez salen escritas (sin HE_T) hasta grabarlas.
// Lore: el héroe nunca dice que está muerto ni dónde está; solo habla de la pelea y de sus hombres.
const HE_DICE={
 fusilero:{orden:[['¡Aguanten la línea! ¡Nadie da un paso atrás!','Hold the line! Nobody takes one step back!'],['¡Hombro con hombro! ¡Pasan por nosotros o no pasan!','Shoulder to shoulder! They go through us or they don\'t go!']],cae:[['¡Hombre caído! ¡Cúbranlo! ¡No es un número!','Man down! Cover him! He is not a number!'],['¡Levántenlo! ¡Hoy no escribo su nombre!','Get him up! I am not writing his name tonight!'],['¡De pie, soldado! ¡Es una orden!','On your feet, soldier! That\'s an order!']],alza:[['Eso. De vuelta a la fila.','That\'s it. Back in line.'],['El acero no se dobla. Tú tampoco.','Steel doesn\'t bend. Neither do you.']],pierde:[['…Lo voy a anotar. Lo voy a anotar.','…I\'ll write it down. I\'ll write it down.'],['Tenía nombre. Díganlo. ¡Que alguien lo diga!','He had a name. Say it. Somebody say it!']],nombre:[['¡Ese es su nombre! ¡Aquí nadie es Pancho!','That is his name! Nobody here is Pancho!'],['Conozco a mis hombres. A cada uno.','I know my men. Every one of them.']],mal:[['No me miren a mí. ¡Mírenlos a ellos!','Don\'t look at me. Look at them!'],['Sigo de pie. ¡Numérense!','Still standing. Count off!']],gana:[['Devuélvelos. Cada nombre. …Numérense, muchachos.','Give them back. Every name. …Count off, boys.']]},
 medico:{orden:[['¡Triaje! ¿Quién está sangrando? ¡Enséñenme las manos!','Triage! Who\'s bleeding? Show me your hands!'],['Nadie se mueve hasta que lo revise. ¡Nadie!','Nobody moves till I\'ve looked at you. Nobody!']],cae:[['¡Hombre caído! No cierres los ojos. ¡Mírame!','Man down! Don\'t you close your eyes. Look at me!'],['No, no, no… quédate conmigo. ¡Ya voy!','No, no, no… stay with me. I\'m coming!'],['¡Aprieta la herida! Dos minutos, es todo lo que necesito.','Keep pressure on it! Two minutes, that\'s all I need!']],alza:[['Eso es. De pie. Despacio.','There you go. On your feet. Slow.'],['Te lo dije. Ya te tengo. Siempre te tengo.','Told you. I\'ve got you. I always got you.']],pierde:[['Lo tenía. Tenía las manos encima de él…','I had him. I had my hands on him…'],['Perdón. Perdóname. Yo estaba aquí mismo.','I\'m sorry. I\'m so sorry. I was right here.']],nombre:[['Ese es tu nombre. Lo tengo anotado. Nadie te lo quita.','That\'s your name. I wrote it down. Nobody takes it.'],['Ey. Ey. Tú sabes quién eres. Repítemelo.','Hey. Hey. You know who you are. Say it back to me.']],mal:[['Estoy bien. ¡Estoy bien! …Que alguien me detenga esto.','I\'m fine. I\'m fine! …Somebody hold this.'],['Le dieron al médico. Así… no funciona esto.','The medic\'s hit. That\'s… not how this works.']],gana:[['¿Todos respiran? …Cuéntenlos otra vez. Por favor.','Everybody breathing? …Count them again. Please.']]},
 demoliciones:{orden:[['¡Fuego en el hoyo! ¡Abracen la tierra, muchachos!','Fire in the hole! Hug the dirt, boys!'],['¡Háganse para atrás! ¡Esta trae mi nombre!','Stand back! This one\'s got my name on it!']],cae:[['¡Hombre caído! ¡Sáquenlo! ¡Sáquenlo!','Man down! Dig him out! Dig him out!'],['¡Ey! ¡En mi turno nadie se duerme! ¡Que alguien vaya por él!','Hey! Nobody naps on my shift! Somebody get him!'],['Bajo la tierra no. Este no. ¡Muévanse!','Not under the dirt. Not this one. Move!']],alza:[['¡Ja! ¡Miren quién volvió a checar tarjeta!','Ha! Look who clocked back in!'],['Arriba. He sacado a más pesados de peores hoyos.','Up you come. I\'ve pulled heavier out of worse.']],pierde:[['…Con este ya son treinta y cuatro.','…That makes thirty-four.'],['Le tenía un chiste bueno. Se lo estaba guardando.','I had a good one for him. I was saving it.']],nombre:[['¡Ese es su nombre! ¡Díganlo fuerte, que es de los buenos!','That\'s his name! Say it loud, it\'s a good one!'],['Me sé todos los nombres de mi cuadrilla. Todos. Pruébame.','I know every name on my crew. Every one. Try me.']],mal:[['Au. Bueno. Esa no tuvo gracia.','Ow. Okay. That one wasn\'t funny.'],['Sigo de pie. Casi. No le digan a Lucy.','Still standing. Mostly. Don\'t tell Lucy.']],gana:[['Apúntalo en mi cuenta, ladrón. …¿Todos siguen con su nombre?','Put that on my bill, you thief. …Everybody still got their names?']]},
 francotirador:{orden:[['Ese. Márquenlo. Es mío.','That one. Mark him. He\'s mine.'],['Primero el más grande. Regla de papá.','Biggest one first. Papa\'s rule.']],cae:[['¡Hombre caído! Lleguen a él. ¡Ya!','Man down! Get to him. Now!'],['No lo dejen allá. Nadie se queda allá.','Don\'t leave him out there. Nobody stays out there.'],['Respira. Lo estoy viendo. Muévanse.','He\'s breathing. I can see it. Move.']],alza:[['Bien. Esta vez quédate agachado.','Good. Stay low this time.'],['De pie otra vez. …Bien hecho.','Back on your feet. …Good man.']],pierde:[['…Dijo que ahorita volvía.','…He said he\'d be right back.'],['Tenía el tiro. Estaba viendo al que no era.','I had the shot. I was watching the wrong one.']],nombre:[['Ese es tu nombre. Agárralo fuerte.','That\'s your name. Hold on to it.'],['No se me olvida un hombre con el que he caminado.','I don\'t forget a man I\'ve walked with.']],mal:[['Tch. Debí verlo venir.','Tch. Should\'ve seen that coming.'],['Todavía puedo tirar. Con eso basta.','I can still shoot. That\'s enough.']],gana:[['Limpio. …Pasen lista. A todos.','Clean. …Call the names. All of them.']]}};
const HE_T={"fusilero":{"orden1":[0.03,3.72],"orden2":[4.08,7.86],"cae1":[8.22,11.63],"cae2":[11.99,14.94],"cae3":[15.3,17.95],"alza1":[18.31,20.41],"alza2":[20.77,23.6],"pierde1":[23.96,26.77],"pierde2":[27.13,30.65],"nombre1":[31.01,35.67],"nombre2":[36.03,38.71],"mal1":[39.07,42.11],"mal2":[42.47,46.09],"gana1":[46.45,50.46]},"medico":{"orden1":[0.03,2.83],"orden2":[3.19,5.88],"cae1":[6.24,9.63],"cae2":[9.99,13.25],"cae3":[13.61,16.88],"alza1":[17.24,20.6],"alza2":[20.96,25.47],"pierde1":[25.83,29.08],"pierde2":[29.44,33.85],"nombre1":[34.21,38.03],"nombre2":[38.39,42.39],"mal1":[42.75,46.74],"mal2":[47.1,52.22],"gana1":[52.58,56.65]},"demoliciones":{"orden1":[0.03,3.07],"orden2":[3.43,7.46],"cae1":[7.82,11.18],"cae2":[11.54,14.78],"cae3":[15.14,18.63],"alza1":[18.99,21.73],"alza2":[22.09,25.25],"pierde1":[25.61,28.95],"pierde2":[29.31,33.08],"nombre1":[33.44,36.93],"nombre2":[37.29,41.41],"mal1":[41.77,46.66],"mal2":[47.02,52.76],"gana1":[53.12,58.88]},"francotirador":{"orden1":[0.03,3.31],"orden2":[3.67,6.26],"cae1":[6.62,8.94],"cae2":[9.3,12.81],"cae3":[13.17,16.41],"alza1":[16.77,19.74],"alza2":[20.1,22.56],"pierde1":[22.92,24.84],"pierde2":[25.2,28.63],"nombre1":[28.99,31.65],"nombre2":[32.01,34.24],"mal1":[34.6,38.25],"mal2":[38.61,41.3],"gana1":[41.66,46.24]}};
// 18-dic · voces de la orden menor (voz/menor-<héroe>.mp3, 2 frases) y de la oferta de pacto (voz/pacto.mp3, 5 demonios con su filtro)
{const HD={"fusilero": {"menor": [["¡La cabeza abajo, muchacho!", "Head down, kid! Head down!"], ["Tú no. Hoy no.", "Not you. Not today."]]}, "medico": {"menor": [["Mírame. Quédate conmigo.", "Look at me. Stay with me."], ["No es nada. He visto peores… de veras.", "It's nothing. I've seen worse... I have."]]}, "demoliciones": {"menor": [["¡Fuego en el hoyo!", "Fire in the hole!"], ["Nadie se queda allá abajo. Nadie.", "Nobody stays down there. Nobody."]]}, "francotirador": {"menor": [["Ese. El alto.", "That one. The tall one."], ["Respira… ahí.", "Breathe... there."]]}},HT={"fusilero": {"menor1": [0.03, 1.84], "menor2": [2.24, 4.46]}, "medico": {"menor1": [0.03, 2.06], "menor2": [2.46, 6.34]}, "demoliciones": {"menor1": [0.03, 1.27], "menor2": [1.67, 4.61]}, "francotirador": {"menor1": [0.03, 1.82], "menor2": [2.22, 4.33]}};Object.keys(HD).forEach(h=>{HE_DICE[h]=HE_DICE[h]||{};Object.assign(HE_DICE[h],HD[h]);HE_T[h]=HE_T[h]||{};Object.assign(HE_T[h],HT[h])})}
const PAC_T={"mammon": [0.03, 4.71], "notario": [5.11, 9.81], "legion": [10.21, 15.65], "abaddon": [16.05, 21.02], "azazel": [21.42, 27.12]};
function pacVoz(d){if(turbo||!T.voces||!H.vozTramo)return;const tm=PAC_T[d];if(!tm)return;try{H.vozTramo('voz/pacto.mp3',tm[0],tm[1])}catch(e){}}
const HE_PRI={menor:2,orden:2,cae:2,pierde:2,gana:2,retira:2,alza:1,nombre:1,mal:1,mata:1,ve:1},DICHO=[];
let heUlt={},heT=0,heA=null,heP=0,heGT=0,heEsp=0;
function heLineas(k){const id=(P&&P.heroe)||'fusilero';
 if(k==='mata'||k==='retira'){let L=[];try{L=((DLG.heroe[id]||{})[k]||[]).filter(l=>!l.txt).slice(0,k==='mata'?4:3)}catch(e){}return L.map((l,i)=>({es:l.es,en:l.en,src:`voz/${id}-${k}-${i+1}.mp3`}))}
 if(k==='ve'){const v=(H.VE_ANOM||{})[id],q=v&&v.hurtador;return q?[{es:q[0],en:q[1],src:`voz/${id}-ve-hurtador.mp3`}]:[]}
 const t=HE_T[id]||{};return ((HE_DICE[id]||{})[k]||[]).map((l,i)=>({es:l[0],en:l[1],tm:t[k+(i+1)],src:t[k+(i+1)]?`voz/${k==='menor'?'menor':'camp'}-${id}.mp3`:null}))}
// prob = qué tan seguido; tras = milisegundos que puede esperar a que acabe la voz que esté sonando (la de Mammon, por ejemplo)
function heDice(k,prob,tras){if(turbo||!T.voces||!P||(prob!=null&&Math.random()>prob))return false;const L=heLineas(k);if(!L.length)return false;
 const pri=HE_PRI[k]||1,ahora=performance.now(),mia=!!heA&&!heA.paused&&!heA.ended,libre=!H.vozLibre||H.vozLibre();
 if(!libre&&!(mia&&pri>heP)){if(tras>0){clearTimeout(heEsp);heEsp=setTimeout(()=>heDice(k,null,tras-300),300)}return false}
 if(pri<2&&ahora-heT<4500)return false;
 let i=rnd(L.length);if(L.length>1&&i===heUlt[k])i=(i+1+rnd(L.length-1))%L.length;heUlt[k]=i;heT=ahora;heP=pri;const l=L[i],txt=D(l.es,l.en);heA=null;
 if(l.src&&H.voz){try{heA=l.tm?H.vozTramo(l.src,l.tm[0],l.tm[1]):H.voz(l.src)}catch(e){heA=null}}
 heGlobo(txt,l.tm?(l.tm[1]-l.tm[0])*1000+700:Math.max(2400,1300+txt.length*55));DICHO.push({k,i,txt,src:l.src||'',voz:!!heA});if(DICHO.length>60)DICHO.shift();return true}
// el globo sale encima de tu ficha; fuera de la pelea, abajo a la izquierda
function heGlobo(txt,ms){let g=vz.querySelector('#cGlobo');if(!g){g=document.createElement('div');g.id='cGlobo';vz.appendChild(g)}
 const e=elId('heroe'),r=e?e.getBoundingClientRect():null;g.innerHTML=`<b>${esc(corto(HE().nom)).toUpperCase()}</b><span>“${esc(txt)}”</span>`;
 g.style.maxWidth='';
 const H0=r&&r.width?huecoIzq():null;
 if(H0){g.classList.remove('lib');const pq=vz.querySelector('#cPq.on'),base=pq?Math.min(H0.base,pq.getBoundingClientRect().top-H0.u*.2):H0.base;
  // sale encima de la barra de avisos (para no taparla), se angosta hasta donde empieza tu primer soldado y, si está abierto el porqué, encima de él
  g.style.left=H0.izq+'px';g.style.bottom=(innerHeight-base+H0.u*.5)+'px';g.style.maxWidth=H0.ancho+'px'}
 else{g.classList.add('lib');g.style.left='';g.style.bottom=''}
 void g.offsetWidth;g.classList.add('on');clearTimeout(heGT);heGT=setTimeout(()=>g.classList.remove('on'),ms)}
// baja de una vez el audio de las frases del héroe, para que la primera no llegue tarde (sobre todo en celular)
const HE_PRE={};function hePre(){const id=P&&P.heroe,src=id&&HE_T[id]?`voz/camp-${id}.mp3`:null;if(src&&!HE_PRE[src]&&H.precargaVoz&&!turbo){HE_PRE[src]=1;try{H.precargaVoz(src)}catch(e){}}}
const heLuego=(k,prob,ms,tras)=>{if(!turbo)setTimeout(()=>heDice(k,prob,tras),ms)};
async function reviso(){if(P.fin||!C)return true;if(T.doctrinas)docRev();dmSolo();limpia();alumbra();bendice();if(!vivos().length&&C.ola>=C.olas.length&&!joPend()&&!b3Pend()){await ganar();return true}return false}
async function finRonda(){C.sel=null;C.msg='';C.dice=null;C.turnoZ=true;pintar();if(vivos().length)await banner(D('TURNO ENEMIGO','ENEMY TURN'),'rojo',1);
 C.alc=null;C.fz=(C.fz||0)+1;if((C.mort||[]).some(m=>tiene(m.u,'espoleta'))){await morCae(1);if(await reviso())return}
 for(const z of vivos().filter(z=>z.quema>0)){z.quema--;C.tick=1;await golpe(z,T.quema+(amu('mechero')?1:0)+(z.qmas||0),'fuego');if(!C||fase!=='pelea')return;C.tick=0;if(z.quema<=0)z.crem=0}
 for(const z of vivos().filter(z=>z.sang>0)){z.sang--;C.tick=1;await golpe(z,T.sangZ,'filo');if(!C||fase!=='pelea')return;C.tick=0}
 if(await reviso())return;
 for(const u of enPie().filter(u=>u.sangra>0)){u.sangra--;u.s.hp-=T.sangra;herSuma(u.s,T.sangra);P.stats.sangre=(P.stats.sangre||0)+T.sangra;const id='u'+u.s.id,e=!turbo&&elId(id),c0=e?centro(e):null;
  if(u.s.hp<=0){const gr=puedeGrave(u);if(gr)tumba(u);else{cta('cc',u.pancho?'pancho':u.cl);caer(u)}pintar();if(c0){splat(c0,gr?D('HERIDO','DOWN'):D('MURIÓ','DIED'),'txt');await espera(gr?500:900)}}
  else{pintar();if(c0){splat(c0,'−'+T.sangra,'txt');onda(id,'#ff3a2a');await espera(320)}}}
 if(T.trampas&&C.tr&&await trNido())return;if(!C||fase!=='pelea')return;
 await dmGolpeOjo();if(!C||P.fin)return;await b3Caen();if(!C||P.fin)return;await dmTurno();if(!C||P.fin)return;
 const gs=C.grupos.filter(g=>g.some(z=>z.hp>0));let colo=0;
 const conDoble=g=>{const l=g.slice(),j=T.jefeDos&&l.find(z=>esMam(z)&&z.hp>0);return j?l.concat([j]):l},otros=z=>{const vis=enPie().filter(u=>!u.oculto&&u!==z.ultObj),fr=vis.filter(u=>u.pos<3);return fr.length?fr:vis};
 for(let gi=0,fr=0;gi<gs.length;gi++,fr=0)for(const z of conDoble(gs[gi])){if(z.hp<=0)continue;const k=kz(z),seg=!!(z.jefe&&z.dioR===C.ronda);
  if(k.mula){z.rondas=(z.rondas||0)+1;if(z.rondas>=3){z.hp=0;P.reac[z.n]=1;aviso(D('La mula de carga se escapa.','The pack mule gets away.'));limpia();pintar()}continue}
  if(kz0(z).nopega)continue;
  if(k.carga&&z.descansa){z.descansa=0;continue}
  if(k.ciego&&z.oyo!==C.ronda){P.reac[z.n]=1;continue}
  if(z.tierra&&trHay('tr_beng')){trUsa('tr_beng');z.tierra=0;z.marca=1;P.reac[z.n]=1;if(!turbo)fxMarca(z.id);continue}
  if(z.tierra){z.tierra=0;P.reac[z.n]=1;aviso(D('¡El Cavador sale de la tierra detrás de tu línea!','The Burrower bursts out of the ground behind your line!'));pintar()}
  if(k.dinam&&z.supr>0){P.reac[z.n]=1;if(!turbo){splat(z.id,D('APAGADO','SNUFFED'),'txt');await espera(260)}continue}
  if(alFondo(z)&&!k.dist)continue;
  if(k.olf){const o=enPie().find(u=>u.oculto);if(o){P.reac[z.n]=1;if(T.perc+1+rnd(6)>=T.sigilo){o.oculto=false;if(FXK())sfxS('z-perro-ladra');aviso(D(`¡El Perro olfateó a ${corto(o.s.nom)}!`,`The Dog sniffed out ${corto(o.s.nom)}!`));pintar();onda('u'+o.s.id,'#ff5a4a');splat('u'+o.s.id,D('DESCUBIERTO','SPOTTED'),'txt');await espera(600)}}}
  const cs=seg?otros(z):(azaEsc(z)?azaBlanco():blancos(z,gi)),obj=ppDesvia(cs.length&&!(seCuela(z,cs,fr)&&z.noCuela!==C.ronda)&&!pacCuela()?elige(cs):null,z);if(z.jefe){z.dioR=C.ronda;if(!seg)z.ultObj=obj}
  if(obj&&!(z.prov>0)){fr++;if(T.puesto&&obj.pos===1&&fr>T.frena)sinergia('ancla','u'+obj.s.id)}
  if(!obj&&cs.length){colo++;P.stats.cuelan=(P.stats.cuelan||0)+1;if(amu('foto')&&!C.foto){C.foto=1;C.fotoZ=z.id}aviso(D(`¡Te rebasan! De cada agrupación solo frenan a ${T.frena}: ${colo>1?'se te colaron '+colo:'uno se te coló'}.`,`They break through! Only ${T.frena} of each cluster are held: ${colo>1?colo+' slipped past':'one slipped past'}.`))}
  if(obj&&k.dist)P.reac[z.n]=1;
  if(obj&&obj.pos>=3&&(k.infil||k.brecha)&&!(z.prov>0)&&enPie().some(u=>u.pos<3&&!u.oculto)){P.reac[z.n]=1;aviso(k.infil?D('¡El Paracaidista cae en tu retaguardia!','The Paratrooper drops behind your line!'):D('¡El Corredor se cuela por el hueco del frente!','The Runner slips through the gap in your front!'))}
  if(T.trampas&&C.tr){if(await trampaZ(z,obj,cs)){if(!C||fase!=='pelea')return;continue}}
  let d=atqZ(z)+entMas(z);if(obj)d=prNoc(obj,d);if(obj&&k.dinam&&tieneP(obj,'desactivador')){z.desact=1;d=0}
  const id=obj?'u'+obj.s.id:'heroe';if(obj){{const c1=carCrudo(obj,d);if(c1){d+=c1;carVe(obj.s,obj)}}if(k.perf)P.reac[z.n]=1;else d=Math.max(0,d-blindDe(obj)-parap(obj,z));{const d2=carFinal(obj,d);if(d2!==d){d=d2;carVe(obj.s,obj)}}if(obj.casco&&d>=4){d=2;obj.casco=0;obj.cascoU=1;aviso(D(`El casco de ${corto(obj.s.nom)} para el golpe.`,`${corto(obj.s.nom)}'s helmet stops the blow.`))}if(parap(obj,z))sinergia('parapeto','u'+obj.s.id)}else{const a=Math.min(C.heroCob,d);C.heroCob-=a;d-=a}
  if(obj&&obj.mina&&!obj.pancho){obj.mina=0;aviso(D(`¡La mina de ${corto(obj.s.nom)}!`,`${corto(obj.s.nom)}'s mine!`));await fxMina(z);await golpe(z,5,'expl');if(z.hp<=0)continue}
  if(obj&&C.alam&&C.alam[obj.pos]&&!(C.alamT||{})[obj.pos]){(C.alamT=C.alamT||{})[obj.pos]=1;await golpe(z,3,'filo');if(z.hp<=0)continue}
  z.actuo=1;C.zAhora=z.n;if(azaEsc(z))azaSale(z);const ga=dirDe(z.id,id);vozZ('ataca',z);await embiste(z.id,id);if(k.carga){z.descansa=1;P.reac[z.n]=1}if(k.embos&&!hayTel()){C.menos=(C.menos||0)+1;P.reac[z.n]=1}if(k.saq){const q=Math.min(C.muni,k.saq);if(q>0){C.muni-=q;z.botin=(z.botin||0)+q;P.reac[z.n]=1;aviso(D(`El Saqueador te roba ${q} de munición.`,`The Looter steals ${q} ammo.`));if(!turbo)splat('muni','−'+q,'bloq')}}if(obj&&obj.bayo&&!obj.pancho)await golpe(z,1,'filo');const e0=!turbo&&elId(id),c0=e0?centro(e0):null;if(!FXK())son(sGolpe);
  if(obj&&obj.s.hp-d<=0&&tieneC(obj,'terco')&&!obj.terco){obj.terco=1;d=obj.s.hp-1;carVe(obj.s,obj);aviso(D(`${corto(obj.s.nom)} es terco: aguanta con 1.`,`${corto(obj.s.nom)} is stubborn: he holds at 1.`))}
  if(obj){if(obj.s.hp-d<=0){const m=enPie().find(x=>tiene(x,'morfina')&&!x.morf);if(m){m.morf=1;d=obj.s.hp-1;aviso(D(`${corto(m.s.nom)} le pone morfina a ${corto(obj.s.nom)}: aguanta con 1.`,`${corto(m.s.nom)} gives ${corto(obj.s.nom)} morphine: he holds at 1.`))}else if(amu('rosario')&&!C.rosario){C.rosario=1;d=obj.s.hp-1;aviso(D(`El rosario aguanta a ${corto(obj.s.nom)} con 1.`,`The rosary holds ${corto(obj.s.nom)} at 1.`))}}
   let tf=false;if(obj.s.hp-d<=0&&T.trampas&&puedeGrave(obj)&&trUsa('tr_falsa',obj)){d=obj.s.hp-1;tf=true}cta('zd',z.n,d);obj.s.hp-=d;herSuma(obj.s,d);if(d>0){obj.pegoZ=z.id;obj.pegoR=C.ronda}m2Golpe(z,k,obj,d);heridaB3(z,k,obj,d);const gr=obj.s.hp<=0&&puedeGrave(obj),cae=obj.s.hp<=0&&!gr;if(cae){cta('zk',z.n);cta('cc',obj.pancho?'pancho':obj.cl)}
   if(gr)tumba(obj);if(cae)caer(obj);if(!gr&&!cae){if(k.sangra&&T.sangraR>0&&d>0)sangrar(obj,z);if(k.acido&&T.acidoR>0)acidar(obj,z)}
   const gf=cae?clonar(id):null;pintar();await fxHerida(id,c0,ga,d,cae,false,gf);if(gr&&!turbo){onda(id,'#ff5a3a');splat(id,D('HERIDO','DOWN'),'txt');await espera(500)}if(tf)trFalsa(obj)}
  else{if(C.fotoZ===z.id){d=0;C.fotoZ=null;aviso(D('La foto doblada te cubre de ese golpe.','The folded photo shields you from that hit.'))}cta('zh',z.n,d);P.salud-=d;if(d>0&&P.salud>0&&P.salud<=Math.ceil(P.saludMax/3)&&!C.malDicho){C.malDicho=1;heLuego('mal',1,500)}P.stats.heridas=(P.stats.heridas||0)+d;pintar();await fxHerida(id,c0,ga,d,false,true);if(P.salud<=0){P.salud=0;return acabar('caiste')}if(T.trampas&&P.salud<=4){await trUltima(z);if(!C||fase!=='pelea')return}}
  if(obj&&k.dist&&z.hp>0&&obj.s.hp>0&&!tendido(obj)&&!obj.ctiro&&tieneP(obj,'contratiro')){obj.ctiro=1;aviso(D(`${corto(obj.s.nom)} le devuelve el tiro.`,`${corto(obj.s.nom)} shoots back.`));await golpe(z,danoA(obj,z,CL[obj.cl].d,CL[obj.cl].tipo),CL[obj.cl].tipo);if(z.hp<=0)continue}
  if(k.dinam&&z.hp>0){if(z.desact){z.detono=1;z.hp=0;expMuere(z,'filo');limpia();aviso(D(`${corto(obj.s.nom)} desactiva al Dinamitero.`,`${corto(obj.s.nom)} defuses the Dynamiter.`));pintar()}else await detona(z,obj)}}
 for(const z of vivos())if(kz(z).regen&&z.hp<z.max&&z.golR!==C.ronda){z.hp=z.max;P.reac[z.n]=1;pintar();if(!turbo)splat(z.id,D('REGENERA','REGENERATES'),'txt');aviso(D('El Experimento se regenera: nadie le pegó esta ronda.','The Experiment regenerates: nobody hit it this round.'))}
 for(const z of (C.camiM||[]))if(z.hp<=0&&z.par&&z.par.hp>0){const g=grupoDe(z.par);if(!g)continue;z.hp=Math.min(z.max,kz(z).cami);z.quema=0;z.supr=0;z.sang=0;z.marca=0;g.push(z);P.reac[z.n]=1;pintar();if(!turbo)splat(z.id,D('LEVANTADO','LIFTED'),'txt');aviso(D('El Camillero levanta a su pareja con 4 de salud.','The Stretcher-bearer lifts its partner back up with 4 health.'))}
 C.camiM=[];
 for(const z of vivos())if(kz(z).medico){const h=(grupoDe(z)||[]).filter(x=>x.hp>0&&x.hp<x.max).sort((a,b)=>a.hp/a.max-b.hp/b.max)[0];if(h){h.hp=Math.min(h.max,h.hp+kz(z).medico);P.reac[z.n]=1;if(!turbo)splat(h.id,'+'+kz(z).medico,'cura')}}
 if(await reviso())return;
 for(const u of C.mesa.filter(tendido)){if(u.graveDe===C.ronda)continue;u.grave--;if(u.grave<=0){const e=!turbo&&elId('u'+u.s.id),c0=e?centro(e):null;caer(u,true);pintar();if(c0){splat(c0,D('MURIÓ','DIED'),'txt');await espera(900)}}}
 C.zAhora=null;C.humoR=0;C.relevo=0;C.guia=0;C.guiaB=0;C.alamT={};C.aguanta=0;C.balaR=0;vivos().forEach(z=>{if(z.prov>0)z.prov--;z.supr=0;z.doble=0});C.mesa=enMesa();C.mesa.forEach(u=>{if(T.doctrinas)docFin(u);u.quieto=!u.usado;if(C.atrin!==C.ronda){u.blind=0;if(u.pq)u.pq.b={}}if(u.acido>0&&u.acidoDe!==C.ronda)u.acido--;u.usado=tendido(u);u.corr=0;u.gratis=0;if(u.cd>0)u.cd--});
 await nuevaRonda()}
async function ganar(){if(C&&C.ecoUso&&T.pactos){P.inf+=1;aviso(D('El Eco cobra: +1 de infección.','The Echo takes its due: +1 infection.'))}fatPelea();gxLimpia();if(T.musMapa&&multi()&&C&&C.tipo!=='jefe'){MAPA.mus=null;setTimeout(musMapa,1200)}const n=nodo(C.nodo),salv=salvaTendidos();P.stats.peleas++;C.todos.forEach(n=>P.visto[n]=1);
 const nuevos=[],Rx={};xpFin(Rx);P.van.map(id=>P.plantel.find(s=>s.id===id)).forEach(s=>{if(s&&!s.caido){s.pel++;veterania(s,nuevos);carFin(s,nuevos);ascenso(s,nuevos,(C.tipo==='jefe'||C.tipo==='oculto')&&C.mesa.some(u=>u.s===s&&s.hp>0))}});herFin(nuevos);
 C.rac+=(C.tipo==='emb'?1:T.racGana)+(amu('oro')?1:0);P.rac+=C.rac;llegar(n);if(amu('brazalete'))vivosP().forEach(s=>s.hp=Math.min(s.hpMax,s.hp+1));const amu0=(P.legado||[]).length;if(C.tipo==='elite'||C.tipo==='oculto')soltarAmu();
 const R={rac:C.rac,caidos:C.caidos,suero:C.suero,tipo:C.tipo,nuevos,salv,xp:Rx.xp};
 if(C.dmG){{const k=colLee();k.dmN=(k.dmN||0)+1;colSync()}(P.dmG=P.dmG||{})[C.dmG]=1;R.dmG=C.dmG;if(T.pactos)P.pacPend={p:PAC_GUA[C.dmG]||elige(PAC_K)};MAPA.mus=null;musMapa()}
 if(C.jo){{const k=colLee();k.jo=(k.jo||0)+1;colSync()}P.stats.joRondas=(P.stats.joRondas||0)+C.ronda;P.stats.joBajas=(P.stats.joBajas||0)+(C.caidos||[]).length;R.jo=C.jo;R.joAmu=(P.legado||[]).length>amu0;if(T.legend){const L=legLibre();if(L){P.mazo.push(L);R.leg=L}}(P.jo=P.jo||{})[C.jo]=1;P.stats.jefesOc=(P.stats.jefesOc||0)+1;MAPA.mus=null;musMapa()}
 if(C.tipo!=='jefe')R.botin=armarBotin(C.tipo==='oculto'?'elite':C.tipo);if(C.evCartas)R.cartas=baraja(PREMIOS.slice()).slice(0,3);if(C.evFuerte)R.cartas=[evFuerte()];if(C.evAmu)soltarAmu();
 if(C.tipo==='rescate'&&P.encargo){P.encargo=0;const cand=[];P.mazo.forEach((k,i)=>{if(!CARTAS[k].mej)Object.keys(MEJ).filter(m=>MEJ[m].c===CAT(CARTAS[k])).forEach(m=>cand.push([i,m]))});if(cand.length){const [i,m]=elige(cand);R.encargo=[P.mazo[i],m];P.mazo[i]=P.mazo[i]+'+'+m}}
 if(C.tipo==='rescate'&&hayCama()&&T.botin3){const r=C.resc||recluta(PESO_RESCATE),L=[sold(r.nom,r.cl,r.rg)];for(let q=0;q<14&&L.length<3;q++){const r2=recluta(PESO_RESCATE);if(L.some(x=>x.nom===r2.nom||x.cl===r2.cl))continue;L.push(sold(r2.nom,r2.cl,r2.rg))}R.rec3=L;sfxS('medalla')}
 else if(C.tipo==='rescate'&&hayCama()){const r=C.resc||recluta(PESO_RESCATE),s=sold(r.nom,r.cl,r.rg);P.plantel.push(s);R.recluta=s;
  if(P.van.filter(id=>vivosP().some(q=>q.id===id)).length<T.salidaMax){P.van.push(s.id);R.recVa=1}sfxS('medalla')}
 if(C.tipo==='rescate'&&T.niebla&&Math.random()<T.explResc){const m=llegaExpl(PESO_RESCATE);if(m)R.expl=m}
 if(C.tipo==='jefe'){R.vuelven=P.plantel.filter(s=>s.caido===P.mapa.n);R.vuelven.forEach(s=>{s.caido=0;s.hp=1});C=null;P.premio=R;if(multi()&&P.mapa.n<T.mapas)return entreMapas();return acabar('mapa1')}
 C=null;P.premio=R;fase='premio';guardar()}
// BOTÍN: tras cada pelea eliges 1 de 3: una carta nueva, una mejora para una carta de tu baraja, o provisiones (raciones o vendas)
function armarBotin(tipo){const b=[],mejs=k=>Object.keys(MEJ).filter(m=>MEJ[m].c===CAT(CARTAS[k]));
 const k=elige(PREMIOS);if(T.botin3){const L=NV?docL(k):[k];for(let q=0;q<30&&L.length<3;q++){const o=elige(PREMIOS);if(!L.includes(o))L.push(o)}b.push({t:'cartas',ks:L.map((q,j)=>{const kr=conRar(q,tipo==='elite'?'elite':'botin');return tipo==='elite'&&j===0?kr+'+'+elige(mejs(q)):kr})});if(T.rarExp&&T.rarRem&&tipo==='elite'&&C&&P.mapa&&(C.tipo==='oculto'||(nodo(C.nodo)||{}).rem)){const ar=RAR_OK.filter(q=>CARTAS[q]&&CARTAS[q].t==='arma'),tr=TRAMPAS.filter(q=>CARTAS[q]),o=b[b.length-1];o.ks[1]=conRar(elige(ar),'remate');o.ks[2]=conRar(elige(tr),'remate');o.exp=1}}
 else{const kr=conRar(k,tipo==='elite'?'elite':'botin');b.push({t:'carta',k:tipo==='elite'?kr+'+'+elige(mejs(k)):kr})}
 const cand=[];P.mazo.forEach((k,i)=>{if(!CARTAS[k].mej)mejs(k).forEach(m=>cand.push([i,m]))});
 if(cand.length){const [i,m]=elige(cand);b.push({t:'mejora',i,m})}else b.push({t:'carta',k:conRar(elige(PREMIOS.filter(x=>x!==k)),'botin')});
 b.push(Math.random()<.5?{t:'rac',v:3}:{t:'vendas'});return b}
const rarEt=c=>!T.rareza||!c?'':c.leg?`<em class="rzE" style="background:${RZ_C.leg}">${D('LEGENDARIA','LEGENDARY')}</em>`:c.rar?`<em class="rzE" style="background:${RZ_C[c.rar]}">${D(...(c.t==='trampa'?TR_RAR:RAR_W)[c.rar].n).toUpperCase()}</em>`:'';
function opCarta(k,attr){const c=CARTAS[k],col=T.rareza?(c.leg?RZ_C.leg:c.rar?RZ_C[c.rar]:null):null;return `<button class="opB${col?' rz':''}" ${attr}${col?` style="border-color:${col};box-shadow:inset 0 0 0 .12em ${col}"`:''}><i style="background-image:url(${c.img})"></i><small>${D(...(TIPO_TXT[c.t]||['','']))}${c.m?' · '+D('MANDO','COMMAND')+' '+c.m:''}${c.mun?' · '+D('MUNICIÓN','AMMO')+' '+c.mun:''}${T.parque&&!c.menor?' · '+D('PARQUE','BURN')+' +'+parqueDe(k):''}</small><b>${D(...c.n)}</b>${rarEt(c)}<span>${D(...c.x)}</span></button>`}
function tomar3(i){const R=P.premio;if(!R||!R.elige3)return;const k=i>=0?R.elige3[i]:null;if(k){P.mazo.push(k);cta('el',baseDe(k))}R.elige3=null;son(sVuelta);guardar();pintar()}
function tomarRec(id){const R=P.premio;if(!R||!R.rec3)return;const q=R.rec3.find(x=>x.id===id);if(!q)return;P.plantel.push(q);R.recluta=q;R.rec3=null;if(P.van.filter(i=>vivosP().some(x=>x.id===i)).length<T.salidaMax){P.van.push(q.id);R.recVa=1}son(sVuelta);guardar();pintar()}
function tomarBotin(j){const R=P.premio,o=R&&R.botin&&R.botin[j];if(!o)return;if(o.t==='cartas'){R.elige3=o.ks;o.ks.forEach(k=>cta('of',baseDe(k)));R.botin=null;R.tomo='carta';son(sVuelta);guardar();pintar();return}
 if(o.t==='carta')P.mazo.push(o.k);else if(o.t==='mejora'){const k9=P.mazo[o.i];if(k9&&CARTAS[k9]&&!CARTAS[k9].mej&&CARTAS[k9+'+'+o.m])P.mazo[o.i]=k9+'+'+o.m;else{P.rac+=3;o.t='rac'}}else if(o.t==='rac')P.rac+=o.v;
 else{P.salud=Math.min(P.saludMax,P.salud+3);vivosP().forEach(s=>s.hp=Math.min(s.hpMax,s.hp+2))}
 R.botin=null;R.tomo=o.t;son(sVuelta);guardar();pintar()}
function opBotin(o,j){let t,n,x,img;
 if(o.t==='cartas'){t=D('CARTA NUEVA','NEW CARD');n=D('Elige 1 de 3','Pick 1 of 3');x=o.ks.map(k=>D(...CARTAS[k].n)).join(' · ');img=CARTAS[o.ks[0]].img}
 else if(o.t==='carta'){const c=CARTAS[o.k];t=D('CARTA NUEVA','NEW CARD');n=D(...c.n);x=D(...c.x);img=c.img}
 else if(o.t==='mejora'){const c=CARTAS[P.mazo[o.i]],M=MEJ[o.m];t=D('MEJORA','UPGRADE');n=D(...c.n)+' → '+D(...M.n);x=D(...M.x);img=c.img}
 else if(o.t==='rac'){t=D('PROVISIONES','SUPPLIES');n=D(`+${o.v} raciones`,`+${o.v} rations`);x=D('Latas para el camino.','Tins for the road.');img='e-lanzamiento.jpg'}
 else{t=D('VENDAS','BANDAGES');n=D('Curar al pelotón','Patch up the platoon');x=D('Tú recuperas 3 de salud y cada soldado 2.','You recover 3 health and each soldier 2.');img='e-socorro.jpg'}
 return `<button class="opB" data-a="botin" data-i="${j}"><i style="background-image:url(${img})"></i><small>${t}</small><b>${n}</b><span>${x}</span></button>`}
// lo que toca decidir en la pantalla de victoria, de una cosa en una; vacío = ya puedes seguir
function pasoPremio(R){
 if(R.rec3)return `<p>${D('<b>Rescatados.</b> Solo uno puede seguirte. Toca al que te llevas:','<b>Rescued.</b> Only one can follow you. Tap the one you take:')}</p><div class="cRescV r3">${R.rec3.map(q=>`<div class="r3c">${fichaSold(q,'',{a:'rec3'})}<p class="chi"><b>${D(...CL[q.cl].n)}</b> · ${D(...CL[q.cl].x)}</p></div>`).join('')}</div>`;
 if(R.recluta&&!R.recOk){const s=P.plantel.find(q=>q.id===R.recluta.id)||R.recluta,cl=CL[s.cl],van=P.van.map(id=>P.plantel.find(q=>q.id===id)).filter(q=>q&&!q.caido&&q.hp>0&&q.id!==s.id);
  // con la salida completa tú decides: alguien regresa a la puerta y el rescatado toma su lugar, o el rescatado espera allá
  return `<div class="cRescP">${fichaSold(s,'va',{a:'nada'})}<div><p><b>${D('RESCATADO.','RESCUED.')}</b> ${D('Lo sacaste vivo:','You got him out alive:')} <b>${esc(s.nom)}</b>, ${D(...cl.n)}.</p><p class="chi">${D(...cl.x)}</p><p>${R.recVa?D('Toma un arma de los caídos y <b>marcha contigo desde ahora</b>.','He picks up a weapon and <b>marches with you from now on</b>.'):D(`Tu salida va completa. <b>Toca a quien regresa a la puerta</b> y ${esc(corto(s.nom))} toma su lugar, o déjalo esperando allá.`,`Your sortie is full. <b>Tap who goes back to the door</b> and ${esc(corto(s.nom))} takes his place, or let him wait there.`)}</p></div></div>`+
   (R.recVa?`<div class="ops"><button class="rojo" data-a="recok">${D('BIENVENIDO','WELCOME')}</button></div>`:`<div class="cRescV">${van.map(q=>fichaSold(q,'',{a:'reccambia'})).join('')}</div><div class="ops"><button class="chico" data-a="recok">${D('QUE ESPERE EN LA PUERTA','LET HIM WAIT AT THE DOOR')}</button></div>`)}
 if(R.elige3)return `<p>${D('<b>Carta nueva.</b> Llévate una, o ninguna:','<b>New card.</b> Take one, or none:')}</p><div class="bot3">${R.elige3.map((k,j)=>opCarta(k,`data-a="b3" data-i="${j}"`)).join('')}</div><div class="ops"><button class="chico" data-a="b3" data-i="-1">${D('NINGUNA','NONE')}</button></div>`;
 if(R.botin)return `<p>${D('<b>Botín.</b> Elige una cosa:','<b>Loot.</b> Pick one:')}</p><div class="bot3">${R.botin.map(opBotin).join('')}</div>`;
 if(P.asc&&P.asc.length){const s=P.plantel.find(x=>x.id===P.asc[0]);if(!s||s.caido||s.pas){P.asc.shift();return pasoPremio(R)}
  return `<p><b>${D('Ascenso.','Promotion.')}</b> ${esc(s.nom)}, ${D(...CL[s.cl].n)}, ${D('ya es veterano. Elige su pasiva:','is a veteran now. Pick his passive:')}</p><div class="bot3">${PASIVAS_C[s.cl].map((o,j)=>`<button class="opB" data-a="asc" data-i="${j}"><i style="background-image:url(${fotoS(s)})"></i><small>${D('PASIVA','PASSIVE')}</small><b>${D(...o[1])}</b><span>${D(...o[2])}</span></button>`).join('')}</div>`}
 return ''}
function tomarCarta(k){if(k)P.mazo.push(k);if(modal&&modal.cartas){modal=null}else if(P.premio)P.premio.cartas=null;son(sVuelta);guardar();pintar()}

// ---------- pantalla ----------
const css=document.createElement('style');
css.textContent=`
.cIniC.fijo{cursor:default;box-shadow:0 0 0 2px #d8b25a inset}.cIniMil{color:#d8b25a}
#mBeta{position:relative;border-color:#5bd43f;color:#d9f5cf}
#mBeta small{position:absolute;right:8px;top:-8px;font:400 9px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.18em;background:#5bd43f;color:#0b1408;padding:2px 6px 1px;border-radius:2px}
#camp{position:fixed;inset:0;z-index:5000;display:none;flex-direction:column;background:#0c0f09 url(fondo.jpg) center/cover;color:#EDE3CF;font-family:'Source Sans 3',sans-serif;font-size:calc(var(--u,10)*1px);user-select:none;-webkit-user-select:none;overflow:hidden;overflow:clip;touch-action:none}
#camp::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,10,6,.8),rgba(6,8,5,.58) 45%,rgba(6,8,5,.84));pointer-events:none}
#camp.pelea::before{background:radial-gradient(ellipse 70% 62% at 50% 44%,rgba(255,226,160,.10),rgba(8,8,5,.5) 62%,rgba(4,4,3,.9))}
#camp.on{display:flex}.cTop,.cCuerpo,.cPie,.cInf,.cTab{position:relative}
@keyframes cLeg{0%,100%{filter:drop-shadow(0 0 .25em rgba(230,188,63,.55))}50%{filter:drop-shadow(0 0 .7em rgba(255,214,90,.95))}}
#camp .cMapW.tinta .nd:not(.caido){width:7.6em;height:6em;margin:-3.2em 0 0 -3.8em;background-color:transparent;background-size:contain;background-repeat:no-repeat;background-position:center;border:0;border-radius:0;box-shadow:none;filter:none}
#camp .cMapW.tinta .nd.nv,#camp .cMapW.tinta .nd.nv.arte{background-color:transparent;background-image:none;background-size:contain}
#camp .cMapW.tinta .nd.nv.arte{background-color:transparent}
#camp .cMapW.tinta .nd b,#camp .cMapW.tinta .nd.nv b{left:50%;right:auto;bottom:-1.15em;transform:translateX(-50%) rotate(-1.5deg);width:max-content;background:none;padding:0;overflow:visible;font:italic 700 .92em Georgia,'Times New Roman',serif;letter-spacing:.02em;text-transform:lowercase;color:rgba(40,26,10,.96);text-shadow:0 0 .25em #f1e7cb,0 0 .25em #f1e7cb,0 0 .5em #f1e7cb}
#camp .cMapW.tinta .nd b::first-letter{text-transform:uppercase}
#camp .cMapW.tinta .nd em{margin-top:1.35em}
#camp .cMapW.tinta .nd.limpio:not(.caido){filter:grayscale(.9) opacity(.55)}
#camp .cMapW.tinta .nd.alc:not(.jf){animation:none;box-shadow:none;filter:drop-shadow(0 0 .14em rgba(110,255,80,.95)) drop-shadow(0 0 .45em rgba(110,255,80,.75))}
#camp .cMapW.tinta .nd.alc.atajo:not(.jf){filter:drop-shadow(0 0 .14em rgba(255,106,74,.95)) drop-shadow(0 0 .45em rgba(255,106,74,.7))}
#camp .cMapW.tinta .nd.aqui:not(.jf),#camp .cMapW.tinta .nd.ote,#camp .cMapW.tinta .nd.sel,#camp .cMapW.tinta .nd.sec{box-shadow:none;filter:drop-shadow(0 0 .14em rgba(240,200,100,.95)) drop-shadow(0 0 .45em rgba(240,200,100,.7))}
#camp .cMapW.tinta .nd.ote{animation:none}
#camp .cMapW.tinta .nd.jf:not(.caido){width:6.4em;height:6.4em;margin:-3.4em 0 0 -3.2em;background-size:cover;border-radius:50%;border:.24em solid #2b1d0c;box-shadow:0 0 0 .2em rgba(241,231,203,.92),0 .3em .7em rgba(0,0,0,.45);filter:sepia(.35) contrast(1.05)}
#camp .cMapW.tinta .nd.jf.alc{animation:none;box-shadow:0 0 0 .2em rgba(140,255,110,.95),0 0 1em rgba(140,255,110,.6)}
#camp .cMapW.tinta .nd.jf b{bottom:-1.35em}

#camp .cTinte{position:absolute;inset:0;pointer-events:none;z-index:1;mix-blend-mode:multiply;background:radial-gradient(ellipse 34% 120% at 100% 24%,rgba(214,84,36,var(--b)),transparent 72%),rgba(226,128,70,var(--a))}
#camp .cTinte.e1{--a:0;--b:.10}#camp .cTinte.e2{--a:.06;--b:.20}#camp .cTinte.e3{--a:.12;--b:.32}#camp .cTinte.e4{--a:.2;--b:.44}#camp .cTinte.e5{--a:.3;--b:.58}
#camp .cEcl{position:absolute;right:0;top:var(--y);height:var(--h);aspect-ratio:1;transform:translate(var(--tx),-50%);pointer-events:none;z-index:3;border-radius:50%;
 background:radial-gradient(circle,#070504 0 34%,var(--r) 36.5%,var(--r2) 41%,rgba(0,0,0,0) 68%);filter:drop-shadow(0 0 .6em var(--r2))}
#camp .cEcl.img{border-radius:0;background:center/contain no-repeat;filter:drop-shadow(0 0 1.2em var(--r2))}
#camp .cEcl.e1{--tx:-40%;--h:22%;--y:20%;--r:#efe2b4;--r2:rgba(236,222,170,.32)}#camp .cEcl.e2{--tx:-25%;--h:32%;--y:24%;--r:#f2c66c;--r2:rgba(240,190,96,.4)}#camp .cEcl.e3{--tx:0%;--h:46%;--y:29%;--r:#f29a3c;--r2:rgba(240,140,52,.48)}
#camp .cEcl.e4{--tx:12%;--h:64%;--y:35%;--r:#ea642a;--r2:rgba(232,92,38,.56)}#camp .cEcl.e5{--tx:28%;--h:88%;--y:44%;--r:#dc361c;--r2:rgba(220,52,28,.66)}
#camp .cMapW:has(.cEcl) .nd[data-n="jefe"]{z-index:4}
#camp.lig .cEcl{filter:none}

#camp.lig.tz .ft,#camp.lig.tz.tbOn .cZ .ft.z,#camp.lig.tz.tbOn .cS .pto .ft{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #5c553a!important}
#camp.lig.tz .ft.u::before{animation:none;opacity:0}
#camp.lig.tz .cZ .ft.z.fon{filter:none}
#camp.lig.tz .ft b,#camp.lig.tz .ft em{text-shadow:none}
.ft.u.puede,.ft.u.grv{animation:none}
.ft.u.puede::before,.ft.u.grv::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:0;will-change:opacity;animation:cGlow 1.5s ease-in-out infinite}
.ft.u.puede::before{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #b9ff8f,0 0 0 .44em #0d0a07,0 0 1.9em rgba(150,255,110,.95)}
.ft.u.grv::before{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #ff5a3a,0 0 0 .44em #0d0a07,0 0 1.3em rgba(255,70,40,.9)}
@keyframes cGlow{50%{opacity:1}}
.apZ .ft.z,.apU .ft.u:not(.sel),.arrU .cS .ft.u,.arrH .ft.h,.cTab.mv .pto .hue,.cTab.mv .pto .ft:not(.sel),.apH .ft.h{animation:cApO 1.1s ease-in-out infinite!important;will-change:opacity}
@keyframes cApO{50%{opacity:.72}}
#camp.tbOn .cZ .ft.z,#camp.tbOn .cS .pto{will-change:transform}

.cModal .img.sil{height:10.5em;filter:grayscale(1) contrast(2.1) brightness(.34) sepia(.35);box-shadow:inset 0 0 3.2em 1.2em #000}
.cLuz{position:absolute;inset:0;pointer-events:none;z-index:4;transition:opacity 1.2s}
.cLuz.man{background:linear-gradient(180deg,rgba(196,216,232,.30),rgba(255,238,200,.10) 55%,rgba(0,0,0,0));mix-blend-mode:soft-light}
.cLuz.tar{background:linear-gradient(200deg,rgba(255,150,60,.34),rgba(196,84,30,.20) 55%,rgba(70,24,10,.26));mix-blend-mode:multiply}
.cLuz.noc{background:radial-gradient(ellipse at 50% 46%,rgba(20,30,72,.52),rgba(4,8,26,.76));mix-blend-mode:multiply}
#camp.lig .cLuz{mix-blend-mode:normal}
#camp.lig .cLuz.man{background:rgba(200,220,235,.05)}
#camp.lig .cLuz.tar{background:rgba(255,140,50,.13)}
#camp.lig .cLuz.noc{background:rgba(6,10,34,.42)}

#camp.tbOn{background:#0a0b09 var(--tbimg) center/100% 100% no-repeat}
#camp.tbOn.pelea::before{background:linear-gradient(180deg,rgba(6,6,4,0) 70%,rgba(6,6,4,.6) 100%)}
#camp.tbOn .cZ{filter:none}
#camp.tbOn .grp{border-color:transparent;background:none}
#camp.tbOn .grp .gl{position:fixed;top:0;left:0;transform:translate(-50%,-50%);z-index:50;font-size:max(.62em,9px)}
#camp.tbOn .grp .gl.tbAng{white-space:normal;text-align:center;line-height:1.05;font-size:max(.52em,8px);padding:.15em .35em}
#camp.tbOn .cZ .ft.z{box-shadow:0 .5em .7em rgba(0,0,0,.6)}
#camp.tbOn .cZ .ft.z.fon{filter:brightness(.86) saturate(.85)}
#camp.tbOn .cS .pto .ft{box-shadow:0 .5em .7em rgba(0,0,0,.6)}
#camp.tbOn .cS .pto::before{display:none}
#camp.tbOn .cMid{position:fixed;left:0;right:0;top:1.5%;height:auto;margin:0;pointer-events:none;z-index:35;align-items:flex-start}
#camp.tbOn .cMid>*{pointer-events:auto}
#camp.tbOn .cMid .bFin{position:fixed;right:1%;top:49.5%}
#camp.tbOn .cTab>.ret{position:fixed;right:1%;left:auto;top:62.5%;bottom:auto;margin:0;transform:none;z-index:36}
#camp.tbOn .cBar{position:fixed;left:0;right:0;top:75.5%;margin:0;z-index:60}
.tbInf{margin:.2em 0 .5em;padding:.35em .6em;border-left:.2em solid #8a6a2a;background:rgba(0,0,0,.25);font-size:.92em}
#camp.tbOn .cMid::before,#camp.tbOn .cMid::after{display:none}

#cFx{position:fixed;inset:0;z-index:5150;pointer-events:none;overflow:hidden;font-size:calc(var(--u,10)*1px);color:#EDE3CF}
#cVoz{position:fixed;inset:0;z-index:5160;pointer-events:none;overflow:hidden;font-size:calc(var(--u,10)*1px);color:#EDE3CF}
#camp .st,#camp button,#camp h3,#camp .cch,#camp .ft b,#camp .gl,#camp .plc,#camp .bd,#cFx .bd,#cFx .ft b{font-family:'Allerta Stencil',Oswald,sans-serif;letter-spacing:.12em}
#camp button{font-size:1.15em;min-height:3.6em;padding:0 1.1em;background:rgba(20,22,14,.92);color:#EDE3CF;border:1px solid #6b5a40;cursor:pointer}
#camp button.rojo{background:#5a1a12;border-color:#d23a26;color:#fff}#camp button.verde{background:#1d3a14;border-color:#5bd43f}#camp button:disabled{opacity:.4}
#camp button.chico{min-height:3em;font-size:1em;padding:0 .8em}#camp .cTop button{white-space:nowrap}
.cTop{display:flex;align-items:center;gap:.45em .5em;padding:.5em .8em;flex:none;flex-wrap:wrap}.cTop>*{flex-shrink:0}.cTop .sp{display:none}.cTop .cDer{display:flex;align-items:center;gap:.5em;margin-left:auto}
.cTop .tit{font:400 1.15em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;white-space:nowrap}.cTop .tit b{color:#8CFF6E;font-weight:400}
.cTop .sp{flex:1}
#camp .cch{font-size:1em;background:rgba(10,12,8,.9);border:1px solid #4a4433;padding:.4em .6em .28em;white-space:nowrap;letter-spacing:.06em}
#camp .cch.ok{border-color:#5bd43f;color:#c9f5b8}#camp .cch.mal{border-color:#d23a26;color:#ffb6a8}#camp .cch.noche{border-color:#6f7ad6;color:#c9d0ff}
#camp .cch b{color:#ffd58a;font-weight:400;font-size:1.15em}
.cCuerpo{flex:1;display:flex;gap:1em;padding:0 1em;min-height:0}
.cHeroe{flex:none;width:15em;display:flex;flex-direction:column;gap:.5em}
.cHeroe .ret{height:13em;background:#111 center 20%/cover;border:1px solid #6b5a40;position:relative}
.cHeroe .ret b{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.72);font:400 1.1em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;padding:.35em .5em}
.cHeroe p{margin:0;font-size:1.2em;line-height:1.35}.cHeroe p b{color:#ffd58a}
.cPuerta{flex:1;min-width:0;display:flex;flex-direction:column;gap:.5em}
#camp h3{margin:0;font-weight:400;font-size:1.2em;color:#d9c9a3}
.cFila{display:flex;gap:1.3em 1.1em;flex-wrap:wrap;overflow:auto;touch-action:pan-y;align-content:flex-start;padding:.7em .7em .9em}
#camp .cResc{display:flex;gap:.9em;align-items:center;padding:.6em .8em;border:1px solid #5bd43f;border-radius:.4em;background:rgba(36,66,26,.42);box-shadow:0 0 1.2em rgba(91,212,63,.18)}
#camp .cResc>i{flex:none;width:6.2em;height:4.6em;border-radius:.3em;background:#111 center/cover;box-shadow:0 0 0 1px #0d0a07,0 0 0 2px #5bd43f}
#camp .cResc h3{margin:0 0 .15em;color:#b9ff8f}#camp .cResc p{font-size:1.15em;line-height:1.3}#camp .cResc p b{color:#ffd58a}
#camp .cRescP{display:flex;gap:1.3em;align-items:center;padding:.4em .6em .7em}#camp .cRescP .ft{flex:none;font-size:1.15em;cursor:default}#camp .cRescP>div{display:flex;flex-direction:column;gap:.5em}#camp .cRescP p.chi{font-size:1.1em;color:#cdbf9c}
#camp .cRescV{display:flex;gap:1.2em;justify-content:center;padding:.9em 0 .7em}#camp .cRescV .ft{font-size:.92em}#camp .cRescV .ft:hover{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em #ffd23a,0 0 0 .5em #0d0a07,0 0 1.4em rgba(255,210,58,.8)}
.cNota{font-size:1.25em;line-height:1.35;font-style:italic;color:#d9c9a3;background:rgba(0,0,0,.45);border-left:3px solid #8a6a2a;padding:.5em .8em}
.cPie{display:flex;gap:.7em;padding:.7em 1em;flex:none;align-items:center}
/* ---- fichas: retrato con aro, daño abajo a la izquierda y salud abajo a la derecha ---- */
.ft{position:relative;width:6.4em;height:8.5em;flex:none;border-radius:.9em;background:#15130f center 16%/cover;cursor:pointer;box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #7c7442,0 0 0 .44em #0d0a07,0 .7em .9em rgba(0,0,0,.65)}
.ft::after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 1.3em rgba(0,0,0,.7),inset 0 -2.4em 1.5em -1em rgba(0,0,0,.85);pointer-events:none}
.ft.z{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #8a2d20,0 0 0 .44em #0d0a07,0 .7em .9em rgba(0,0,0,.65)}
.ft.z.jefe{width:7em;height:9.2em;box-shadow:0 0 0 .12em #0d0a07,0 0 0 .4em #e2b53a,0 0 0 .54em #0d0a07,0 0 1.6em rgba(226,181,58,.5),0 .7em .9em rgba(0,0,0,.65)}
.ft.z.eli{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em #d9dce0,0 0 0 .5em #0d0a07,0 .7em .9em rgba(0,0,0,.65)}
.ft.h{width:7.6em;height:9.2em;box-shadow:0 0 0 .12em #0d0a07,0 0 0 .4em #e2b53a,0 0 0 .54em #0d0a07,0 .7em .9em rgba(0,0,0,.65)}
.ft b{position:absolute;left:-.25em;right:-.25em;top:.4em;z-index:2;text-align:center;font-weight:400;font-size:.8em;letter-spacing:.05em!important;line-height:1.05;padding:.26em .2em .1em;background:linear-gradient(#2c2618,#13100a);border-top:1px solid #8a6a2a;border-bottom:1px solid #8a6a2a;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;box-shadow:0 .15em .3em rgba(0,0,0,.6)}
.ft.z b{background:linear-gradient(#3a1611,#160705);border-color:#a84a34;white-space:normal;max-height:2.5em}
.ft em{position:absolute;left:0;right:0;top:2.05em;z-index:2;text-align:center;font-style:normal;font-size:.78em;color:#e6d9b6;text-shadow:0 0 .3em #000,0 0 .2em #000;white-space:nowrap;overflow:hidden}
.bd{position:absolute;bottom:-.42em;z-index:3;isolation:isolate;width:1.85em;height:1.85em;display:flex;align-items:center;justify-content:center;font-size:1.22em;letter-spacing:0!important;color:#fff;text-shadow:0 .08em .1em #000,0 0 .2em #000}
.bd::before{content:"";position:absolute;inset:0;z-index:-1;border-radius:50%;box-shadow:0 0 0 .09em #130c05,0 .18em .28em rgba(0,0,0,.65)}
.bd.atq{left:-.42em}.bd.atq::before{background:radial-gradient(circle at 35% 30%,#ffe2a0,#c08a25 55%,#5a3a0a)}
.ft.z .bd.atq::before{background:radial-gradient(circle at 35% 30%,#ffa58a,#b3261a 58%,#480a06)}.bd.atq.cur::before{background:radial-gradient(circle at 35% 30%,#c8ffb0,#3f9a2a 58%,#12400a)}.bd.atq.baja{color:#9fe0ff}
.bd.vid{right:-.42em}.bd.vid::before{border-radius:0 50% 50% 50%;transform:rotate(45deg) scale(.86);background:radial-gradient(circle at 60% 60%,#ff8a78,#a8160f 58%,#3c0503)}.bd.vid.her{color:#ffb9ad}.camF{margin:.5em 0;padding:.5em .7em;border:1px solid rgba(255,255,255,.16);border-radius:.4em;background:rgba(0,0,0,.28)}.camF p{margin:.15em 0 .35em}.camR{display:block;opacity:.5;margin:.12em 0}.camR.on{opacity:1;color:#bfe3a8}
.bd.esc{right:-.42em;top:-.5em;bottom:auto;font-size:1.05em}.bd.esc::before{border-radius:0;box-shadow:none;clip-path:polygon(50% 0,100% 16%,100% 58%,50% 100%,0 58%,0 16%);background:linear-gradient(#bfe3ff,#3f7fb8 55%,#143a60)}
.bd.rg{left:-.42em}.bd.rg::before{border-radius:.25em;background:linear-gradient(#f0d27a,#a8781c)}.bd.rg{color:#1a1206;text-shadow:none}
.bd.num{right:-.42em;top:-.5em;bottom:auto}.bd.num::before{background:radial-gradient(circle at 35% 30%,#fff7c0,#e0b02a 60%,#7a560a)}.bd.num{color:#1a1206;text-shadow:none}
.ft .cin{position:absolute;left:0;right:0;top:46%;z-index:2;text-align:center;font:normal 400 .74em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;padding:.16em 0 .02em;background:rgba(12,22,34,.86);color:#bfe3ff;border-top:1px solid #4f86b8;border-bottom:1px solid #4f86b8}
.ft .cin.r{background:rgba(70,10,6,.88);color:#ffd0c4;border-color:#ff5a3a}.ft .cin.f{top:63%;background:rgba(90,40,6,.9);color:#ffe0a8;border-color:#ff9a3a}
.ft .csello{position:absolute;left:-.2em;right:-.2em;top:40%;z-index:2;text-align:center;font:normal 400 1.05em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#ff6a4a;border:.14em solid #ff6a4a;border-radius:.2em;padding:.12em 0 0;transform:rotate(-13deg);background:rgba(20,6,4,.55);text-shadow:0 0 .3em #000}
.ft .gra{position:absolute;left:.3em;top:1.9em;z-index:2;font:normal .7em sans-serif;color:#ffd23a;letter-spacing:.1em;text-shadow:0 0 .2em #000}
.ft.u.ocu{filter:brightness(.72) saturate(.6)}.ft.u.ocu::after{box-shadow:inset 0 0 2.2em rgba(6,16,30,.95),inset 0 0 .6em rgba(80,140,200,.6)}
.ft.gris{filter:saturate(.35) brightness(.78)}
.ft.puede{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #7ee05a,0 0 0 .44em #0d0a07,0 0 1.1em rgba(126,224,90,.75),0 .7em .9em rgba(0,0,0,.65);animation:cPuede 1.5s ease-in-out infinite}
@keyframes cPuede{50%{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #b9ff8f,0 0 0 .44em #0d0a07,0 0 1.9em rgba(150,255,110,.95),0 .7em .9em rgba(0,0,0,.65)}}
.ft.sel{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em #ffd23a,0 0 0 .5em #0d0a07,0 0 1.6em rgba(255,210,58,.9),0 1em 1.2em rgba(0,0,0,.7);transform:translateY(-.5em) scale(1.06);animation:none;z-index:5}
.ft.z.prov{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #ff4a2e,0 0 0 .44em #0d0a07,0 0 1.2em rgba(255,74,46,.8),0 .7em .9em rgba(0,0,0,.65)}
.ft.z.arde::before{content:"";position:absolute;left:0;right:0;bottom:0;height:55%;z-index:1;border-radius:0 0 .9em .9em;background:linear-gradient(0deg,rgba(255,120,20,.85),rgba(255,190,60,.35) 55%,transparent);mix-blend-mode:screen;animation:cArde .5s ease-in-out infinite alternate;pointer-events:none}
@keyframes cArde{to{height:68%;opacity:.75}}
.ft.cblanco{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em #8cff6e,0 0 0 .5em #0d0a07,0 0 1.6em rgba(140,255,110,.9)!important;transform:scale(1.07)}
.ft.afectado{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em var(--ac,#ff7650),0 0 0 .5em #0d0a07,0 0 1.7em var(--ac,#ff452a)!important;transform:scale(1.05)}
.ft.sombra{filter:brightness(.6) contrast(1.15) saturate(.45)}.ft.fuera{filter:grayscale(1) brightness(.35)}.ft.va{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #5bd43f,0 0 0 .44em #0d0a07,0 .7em .9em rgba(0,0,0,.65)}
.ft.sil{background:#0a0a0a;display:flex;align-items:center;justify-content:center;cursor:default}.ft.sil span{font:400 2em 'Allerta Stencil',Oswald,sans-serif;color:#5a5a5a}
.apZ .ft.z{animation:cApZ 1.1s ease-in-out infinite}@keyframes cApZ{50%{filter:brightness(1.22)}}
.apU .ft.u:not(.sel),.arrU .cS .ft.u,.arrH .ft.h{animation:cApZ 1.1s ease-in-out infinite}
/* ---- mapa, informe y ventanas ---- */
.cMapa{flex:1;position:relative;margin:0 1em;background:#cdb98a url(papel.webp) center/cover;border:1px solid #6b5a40;box-shadow:inset 0 0 4em rgba(60,40,10,.75);min-height:0}
.cMapa svg{position:absolute;inset:0;width:100%;height:100%}
.cMapa line{stroke:#4a3a1e;stroke-width:2.2;stroke-dasharray:7 6;vector-effect:non-scaling-stroke;opacity:.75}.cMapa line.hecho{stroke:#2f6a22;stroke-dasharray:none;opacity:.9}.cMapa line.atajo{stroke:#a8261a}
.nd{position:absolute;width:6.2em;height:5em;margin:-2.5em 0 0 -3.1em;background:#222 center/cover;border:2px solid #3a2a12;box-shadow:0 .3em .6em rgba(0,0,0,.55);filter:sepia(.55) saturate(.8)}
.nd b{position:absolute;left:0;right:0;bottom:0;font:400 .8em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.03em;white-space:nowrap;overflow:hidden;text-align:center;background:rgba(20,14,4,.84);padding:.2em 0 .05em;color:#EDE3CF}
.nd.limpio{filter:grayscale(1) brightness(.55)}.nd.aqui{border-color:#ffd23a;box-shadow:0 0 0 3px #ffd23a;filter:none}
.nd.alc{cursor:pointer;filter:none;border-color:#8cff6e;animation:cLate 1.3s ease-in-out infinite}.nd.alc.atajo{border-color:#ff6a4a}
.nd i{position:absolute;left:0;right:0;top:-1.5em;text-align:center;font:normal 400 .9em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;color:#7a1408}
@keyframes cLate{50%{box-shadow:0 0 0 4px rgba(140,255,110,.75),0 0 1.4em rgba(140,255,110,.6)}}
.cInf{flex:1;display:flex;gap:1.4em;padding:0 1em;min-height:0}.cInf>div{flex:1;min-width:0;display:flex;flex-direction:column;gap:.6em}
.cInf p{margin:0;font-size:1.25em;line-height:1.35}
.cModal{position:absolute;inset:0;z-index:60;background:rgba(0,0,0,.8);display:flex;align-items:center;justify-content:center}
.cModal .caja{width:min(44em,92%);max-height:92%;overflow:auto;touch-action:pan-y;background:#1a1810;border:1px solid #8a6a2a;padding:1.2em;display:flex;flex-direction:column;gap:.8em}
.cModal h2{margin:0;font:400 1.6em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#ffd58a}
.cModal p{margin:0;font-size:1.3em;line-height:1.4}.cModal p b{color:#ffd58a}
.cModal .img{height:9em;background:#111 center/cover;border:1px solid #4a4433}
.cModal .ops{display:flex;gap:.6em;flex-wrap:wrap;justify-content:center}
#camp .cBar,#camp .cBar .msg{pointer-events:none}#camp .cBar .msg b,#camp .cBar .msg [data-a],#camp .cBar>:not(.msg){pointer-events:auto}#camp .ct.pac::after{content:'';position:absolute;inset:0;border-radius:6%;box-shadow:inset 0 0 .7em .25em rgba(150,30,0,.95),0 0 .5em rgba(255,80,20,.5);pointer-events:none;z-index:3}#camp .ct .pacSello{position:absolute;right:8%;top:17%;width:15%;aspect-ratio:1;height:auto;opacity:1!important;display:flex;align-items:center;justify-content:center;border-radius:50%;background:radial-gradient(circle at 40% 35%,#d0402a,#6a0c06);border:.12em solid #f0c070;color:#ffe2a8;font:700 .95em/1 Georgia,serif;font-style:normal;box-shadow:0 0 .35em #000;z-index:4}#camp .ct .pq.qf{border-color:#ff8a2a;box-shadow:0 0 .45em rgba(255,138,42,.85);color:#ffb070}#camp .cH{position:relative}#camp .cTr{position:absolute;left:50%;transform:translateX(-50%);top:-3.35em;display:flex;flex-direction:row;gap:.3em;z-index:6;cursor:pointer}#camp .cTr i b{position:absolute;right:-.35em;bottom:-.35em;min-width:1.15em;height:1.15em;line-height:1.15em;text-align:center;border-radius:50%;background:#e0458c;color:#fff;font:700 .78em Oswald,sans-serif;font-style:normal}#camp .cTr i{position:relative;display:block;width:2.1em;height:2.9em;border-radius:.25em;border:.12em dashed rgba(230,200,140,.45);background:rgba(0,0,0,.45)}#camp .ft .trS{position:absolute;left:-.35em;top:2.1em;width:1.25em;height:1.65em;border-radius:.2em;border:.1em solid #e0458c;background:#2a1020 var(--trDorso,url(dorso.jpg)) center/cover;box-shadow:0 0 .55em rgba(224,69,140,.85);z-index:5;pointer-events:none}
.cTr i.on{border:.12em solid #e0458c;background:#2a1020 var(--trDorso,url(dorso.jpg)) center/cover;box-shadow:0 0 .7em rgba(224,69,140,.75)}#camp .cTr.luz i.on{filter:grayscale(1) brightness(.6);box-shadow:none}
#camp .cRescV.r3{display:flex;gap:.8em;justify-content:center;align-items:flex-start}#camp .r3c{flex:1 1 0;max-width:17em;display:flex;flex-direction:column;align-items:center;gap:.3em;text-align:center}
.ct .fsl{position:absolute;right:1.2%;top:16.5%;width:11.5%;display:flex;flex-direction:column;gap:.2em;z-index:4;pointer-events:none;font-style:normal}
.ct .fsl b{display:block;width:100%;aspect-ratio:1;border-radius:18%;background:rgba(34,37,42,.92);border:.08em solid #8a9199;color:#9aa1a9;box-shadow:0 .1em .25em rgba(0,0,0,.65);position:relative;box-sizing:border-box}
.ct .fsl b svg{position:absolute;left:15%;top:15%;width:70%;height:70%}
.ct .fsl b.no{opacity:.2;border-style:dashed}
.ct .fsl b.nat{background:#4a525b;color:#e3e8ed;border-color:#e3e8ed}
.ct .fsl b.on{background:linear-gradient(#ffe69a,#e0a21c);color:#231703;border-color:#fff6d0;box-shadow:0 0 .6em rgba(255,205,80,.95)}
.ct .fsl b.cual{border-color:#8cff6e;color:#8cff6e;box-shadow:0 0 .6em rgba(140,255,110,.9);animation:pqLate .9s ease-in-out infinite}
.ct .fsl b.pop{animation:fusPop .66s .4s both}
@keyframes fusPop{0%{background:rgba(34,37,42,.92);color:#9aa1a9;border-color:#8a9199;box-shadow:none;transform:scale(1)}1%{transform:scale(1)}38%{transform:scale(2);filter:brightness(2.2)}100%{transform:scale(1);filter:none}}
.ct .fsm{position:absolute;left:3%;top:17%;width:10%;display:flex;flex-direction:column;align-items:flex-start;gap:.16em;z-index:4;pointer-events:none;font-style:normal}
.ct .fsm b{display:block;width:100%;aspect-ratio:1;border-radius:18%;background:linear-gradient(#ffe69a,#e0a21c);color:#231703;border:.07em solid #fff6d0;box-shadow:0 0 .5em rgba(255,205,80,.9);position:relative;box-sizing:border-box}
.ct .fsm b svg{position:absolute;left:15%;top:15%;width:70%;height:70%}
.ct.alza .fsm b,.ct.sel .fsm b{visibility:hidden}
.ct .fdm{margin-top:.15em;text-decoration:none;white-space:nowrap;padding:0 .4em;height:1.45em;border-radius:.28em;display:flex;align-items:center;font:normal 400 .98em 'Allerta Stencil',Oswald,sans-serif;color:#231703;background:linear-gradient(#ffe69a,#e0a21c);box-shadow:0 0 0 .1em #130c05,0 0 .55em rgba(255,205,80,.85);pointer-events:none}
.ct.fusOk{outline:.18em solid #8cff6e;outline-offset:-.05em;box-shadow:0 0 1.2em rgba(140,255,110,.9);animation:fusOk .9s ease-in-out infinite}
@keyframes fusOk{50%{box-shadow:0 0 2em rgba(140,255,110,1);outline-color:#d6ffc8}}
.ct.fus3 .fdm{animation:pqLate 1s ease-in-out infinite;transform-origin:0 50%}
.fusAro{position:absolute;width:12px;height:12px;margin:-6px;border-radius:50%;border:3px solid #ffe69a;box-shadow:0 0 18px #ffcd50;animation:fusAro .62s ease-out forwards;pointer-events:none;z-index:95}
@keyframes fusAro{to{transform:scale(15);opacity:0}}
.fusLuz{position:absolute;border-radius:8%;background:radial-gradient(circle,rgba(255,240,170,.9),rgba(255,205,80,0) 70%);mix-blend-mode:screen;animation:fusLuz .66s ease-out forwards;pointer-events:none;z-index:94}
@keyframes fusLuz{0%{opacity:0;transform:scale(.8)}25%{opacity:1}100%{opacity:0;transform:scale(1.4)}}
.fusTx{position:absolute;transform:translate(-50%,-100%);font:400 20px 'Allerta Stencil',Oswald,sans-serif;color:#ffe69a;text-shadow:0 0 6px #000,0 2px 0 #000;white-space:nowrap;letter-spacing:.06em;animation:fusTx 1.35s ease-out forwards;pointer-events:none;z-index:96}
.fusTx.tres{font-size:26px;color:#fff3c4;text-shadow:0 0 12px #ffb300,0 2px 0 #000}
@keyframes fusTx{0%{opacity:0;margin-top:12px}14%{opacity:1;margin-top:0}80%{opacity:1}100%{opacity:0;margin-top:-28px}}
.ct .pq.qsel{cursor:pointer;pointer-events:auto;z-index:6;color:#0d1a08;background:linear-gradient(#b9f29a,#4f9a34);box-shadow:0 0 0 .1em #0c1a08,0 0 .7em rgba(140,255,110,.9);animation:pqLate 1.1s ease-in-out infinite}
@keyframes pqLate{50%{transform:scale(1.08)}}
.ct .pq{position:absolute;left:4%;bottom:2.5%;z-index:3;padding:0 .4em;height:1.45em;border-radius:.28em;display:flex;align-items:center;font:normal 400 .92em 'Allerta Stencil',Oswald,sans-serif;color:#1a1206;background:linear-gradient(#f6de93,#b48427);box-shadow:0 0 0 .1em #130c05,0 .15em .3em rgba(0,0,0,.6)}
#camp .plc.qm{box-shadow:0 0 0 .14em #7CC36A,0 0 1em rgba(124,195,106,.6);cursor:pointer}#camp .plc.cdrop{box-shadow:0 0 0 .2em #a8f08f,0 0 1.3em rgba(124,195,106,.9)}
#camp button.chico.bqm{border-color:#7CC36A;color:#bfeeb0}
#camp .cModal .gq .opB.gon{outline:.18em solid #7CC36A;outline-offset:-.18em}
.zFila{display:flex;gap:2em;align-items:center;max-width:94%}.zTxt{max-width:26em;display:flex;flex-direction:column;gap:.7em}
.zc{position:relative;flex:none;width:21em;height:29.4em;--k:calc(var(--u,10)*.042);border-radius:8%/5.714%;overflow:hidden;box-shadow:0 1.2em 3em rgba(0,0,0,.9)}
/* ---- la mesa de pelea: enemigo arriba, tu línea abajo, tu mano al pie ---- */
.cTab{flex:1;display:flex;flex-direction:column;min-height:0}
.cTab .ret{position:absolute;left:auto;right:16em;top:15.25em;z-index:6;min-height:2.6em!important;font-size:.85em!important;opacity:.85}
.cZ{display:flex;gap:1.2em;justify-content:center;align-items:flex-end;height:12.7em;padding-bottom:.5em;flex:none}
.grp{position:relative;display:flex;gap:.9em;justify-content:center;min-width:9.6em;padding:1.35em .75em .75em;border:.12em dashed rgba(240,180,106,.5);border-radius:1em;background:rgba(0,0,0,.24);transition:background .15s,border-color .15s}
.grp .gl{position:absolute;left:.7em;top:-.62em;font-size:.76em;letter-spacing:.06em!important;color:#f0c98a;background:#1a1610;border:1px solid #8a6a2a;padding:.18em .5em 0;white-space:nowrap;cursor:pointer}
.grp.area{border-color:var(--ac,#ff4a2e);background:rgba(255,74,46,.14)}
.cMid{position:relative;height:2.8em;flex:none;display:flex;align-items:center;justify-content:space-between;padding:0 .8em}
.cMid::before{content:"";position:absolute;left:19em;right:24.5em;top:50%;height:.12em;background:linear-gradient(90deg,transparent,rgba(226,191,106,.55) 20%,rgba(226,191,106,.55) 80%,transparent)}
.plc{position:relative;font-size:.95em;letter-spacing:.1em;padding:.5em .9em .3em;background:linear-gradient(#221d12,#100d08);border:1px solid #8a6a2a;border-radius:.3em;white-space:nowrap;box-shadow:0 .2em .5em rgba(0,0,0,.6)}.plc b{color:#ffd58a;font-weight:400}.plc.noche{border-color:#6f7ad6;color:#c9d0ff}
#camp .bFin{position:relative;min-height:3.3em;min-width:11.5em;font-size:1.05em;color:#1a1206;border:.12em solid #130c05;border-radius:.5em;background:linear-gradient(#f3d98f,#c9982e 55%,#8a5f1e);box-shadow:0 0 0 .1em #e2bf6a inset,0 .35em .6em rgba(0,0,0,.6);text-shadow:0 1px 0 rgba(255,255,255,.35)}
#camp .bFin.listo{background:linear-gradient(#c9ff9a,#58b82e 55%,#22640f);box-shadow:0 0 0 .1em #b9ff8f inset,0 0 1.4em rgba(140,255,110,.8),0 .35em .6em rgba(0,0,0,.6);animation:cListo 1.2s ease-in-out infinite}
@keyframes cListo{50%{filter:brightness(1.18)}}
.cS{display:flex;gap:1.1em;justify-content:center;align-items:flex-start;height:9em;flex:none;margin-top:auto}
.cS .cola{display:flex;gap:.5em;align-items:center;margin-left:.6em;opacity:.85;align-self:center}.cS .cola .ft{width:3.3em;height:4.4em;border-radius:.5em}.cS .cola .ft b{display:none}
.pto{position:relative;width:6.4em;height:8.5em;flex:none}
.pto.ptR{font-size:.86em;margin-top:1.75em}
.pto.ptR::before{content:attr(data-l);position:absolute;left:0;right:0;top:-1.5em;text-align:center;font:400 .86em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.2em;color:#e2cf9a;text-shadow:0 0 .3em #000,0 0 .2em #000}
.pto .hue{position:absolute;inset:0;border:.14em dashed rgba(226,191,106,.34);border-radius:.9em;background:rgba(0,0,0,.24) center 16%/cover;display:flex;align-items:flex-end;justify-content:center;cursor:pointer;overflow:hidden}
.pto .hue span{position:relative;z-index:1;font:400 .72em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:rgba(226,191,106,.62);padding-bottom:.7em;text-shadow:0 0 .3em #000}
.pto .hue.fan{border:.12em solid rgba(124,116,66,.55)}.pto .hue.fan::before{content:"";position:absolute;inset:0;background:rgba(10,9,7,.66)}.pto .hue.fan span{color:#e6d9b6;background:rgba(12,10,6,.8);padding:.2em .5em .05em;margin-bottom:.6em;border:1px solid #6a5a2a}
.cTab.mv .pto .hue,.cTab.mv .pto .ft:not(.sel){animation:cApZ 1.1s ease-in-out infinite}.cTab.mv .pto .hue{border-color:#7fd0ff;background-color:rgba(60,120,170,.18)}
.pto.cmv .hue,.pto.cmv .ft{box-shadow:0 0 0 .2em #7fd0ff,0 0 1.3em rgba(127,208,255,.85)!important}
.ame{position:absolute;left:-.55em;top:-.6em;z-index:4;min-width:2em;padding:.16em .28em 0;border-radius:.3em;background:#170605;border:.1em solid #ff4a2e;color:#ff9a86;font:400 .95em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:0;line-height:1.2;text-align:center;box-shadow:0 .2em .4em rgba(0,0,0,.7)}
.ame.blo{border-color:#5aa0d8;color:#bfe3ff;background:#07121c}
.ft .cin.g{background:rgba(24,20,14,.9);color:#d9c9a3;border-color:#7c7442}
.ft.z.fon{filter:brightness(.7) saturate(.75)}
.ft .cin.s{top:29%;font-size:.6em;letter-spacing:.04em;background:rgba(44,10,34,.9);color:#f6cfe9;border-color:#b85a9c}

.ft .vet{position:absolute;left:.35em;top:1.75em;z-index:2;font:normal 400 .62em sans-serif;color:#f2c94c;letter-spacing:.06em;text-shadow:0 0 .25em #000,0 0 .1em #000}
.ft .mk{position:absolute;right:.3em;top:1.9em;z-index:3;font:normal 400 .72em 'Allerta Stencil',Oswald,sans-serif;color:#1a1206;background:#f2c94c;border-radius:.25em;padding:.08em .32em 0}
#camp .ft.u.grv{background-color:#5a1610;background-blend-mode:luminosity;transform:rotate(-6deg) translateY(.5em);box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #c2281a,0 0 0 .44em #0d0a07,0 .5em .8em rgba(0,0,0,.7);animation:cGrv 1.5s ease-in-out infinite}
#camp .ft.u.grv.sel{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em #ffd23a,0 0 0 .5em #0d0a07,0 0 1.4em rgba(255,210,58,.8);animation:none}
@keyframes cGrv{50%{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #ff5a3a,0 0 0 .44em #0d0a07,0 0 1.3em rgba(255,70,40,.9)}}
#camp .bd.rel{left:-.42em;color:#9c1309;text-shadow:none}#camp .bd.rel::before{background:radial-gradient(circle at 35% 30%,#fff,#e4dcc6 55%,#857a5e);box-shadow:0 0 0 .09em #130c05,0 0 0 .2em #ff5a3a,0 .18em .28em rgba(0,0,0,.65)}
#camp .ft .crc,#cFx .ft .crc{position:absolute;right:-.66em;top:4.2em;z-index:4;width:1.6em;height:1.6em;font:700 .74em/1 Oswald,sans-serif;font-style:normal;border-radius:50%;display:grid;place-items:center;color:#14100a;background:radial-gradient(circle at 35% 30%,#f1ead6,#9a927c 60%,#4a4433);box-shadow:0 0 0 .12em #0d0a07,0 .14em .32em rgba(0,0,0,.65);text-shadow:none;letter-spacing:0}
#camp .crc.crB,#cPq .crc.crB,.pqz .crc.crB{background:radial-gradient(circle at 35% 30%,#dcffcc,#58c63c 60%,#1d5a10)}#camp .crc.crD,#cPq .crc.crD,.pqz .crc.crD{background:radial-gradient(circle at 35% 30%,#fff0c0,#e9a52a 60%,#6a4406)}#camp .crc.crM,#cPq .crc.crM,.pqz .crc.crM{background:radial-gradient(circle at 35% 30%,#ffd0c4,#d9412e 60%,#5a0f08);color:#fff}
#camp .cS .cola .ft .crc{display:none}#camp .crt.crB{color:#8cff6e}#camp .crt.crD{color:#f2c14c}#camp .crt.crM{color:#ff8f7d}
#camp .ft.u .bd.atq.deb{color:#ffd2c8;text-shadow:0 .08em .1em #000,0 0 .3em #c4281a,0 0 .2em #000}#camp .ft.u .bd.atq.deb::after{content:'▼';position:absolute;right:-.34em;top:-.42em;font-size:.6em;line-height:1;color:#ff7a66;text-shadow:0 0 .25em #000,0 .1em .1em #000,0 0 .15em #000}
#camp .ft .gv{position:absolute;right:.3em;top:1.9em;z-index:3;display:flex;gap:.14em}
.anv{display:inline-flex;gap:.12em;vertical-align:middle}.anv u{display:block;width:.5em;height:.72em;border-radius:.08em;background:rgba(255,255,255,.16);box-shadow:inset 0 0 0 .05em rgba(0,0,0,.6)}.anv u.on{background:linear-gradient(#ffe69a,#e0a21c)}.anv u.x{background:rgba(0,0,0,.45);opacity:.5}
.arl{display:inline-block;margin-top:.2em}.arB{font-size:.8em!important;min-height:2em!important;padding:.2em .7em!important;margin-left:.3em;border-color:#e0a21c!important;color:#ffe69a!important}
.arHay b{color:#8cff6e;margin-left:.3em}
.ft .anvF{position:absolute;left:1.5em;bottom:.12em;z-index:3;font:normal 400 .5em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.04em;padding:.1em .35em;border-radius:.2em;background:rgba(10,9,6,.85);color:#ffe69a;border:1px solid #6a5a2a;pointer-events:none}.ft .anvF.ok{border-color:#8cff6e;color:#8cff6e;box-shadow:0 0 .5em rgba(140,255,110,.8)}
.ft .xpb{position:absolute;left:16%;right:16%;top:.64em;height:.3em;z-index:4;border-radius:.1em;background:rgba(0,0,0,.6);box-shadow:0 0 0 .05em rgba(0,0,0,.7);overflow:hidden}.ft .xpb u{display:block;height:100%;background:linear-gradient(90deg,#3aa0ff,#8fe3ff);transition:width .5s}
.sp.crit{width:auto;height:auto;margin-top:-3.1em;z-index:6}.sp.crit::before{display:none}.sp.crit span{font-size:1.9em;letter-spacing:.06em;color:#ff3b2a;text-shadow:0 .08em 0 #000,0 0 .25em #000,0 0 .7em rgba(255,40,20,.9)}
.sp.roza{width:auto;height:auto;margin-top:-2.6em}.sp.roza::before{display:none}.sp.roza span{font-size:1.2em;letter-spacing:.12em;color:#e2695c;text-shadow:0 .08em 0 #000,0 0 .25em #000;opacity:.95}
.bd.atq .rgo{font-size:.62em;letter-spacing:-.02em;white-space:nowrap}
.sp.xp{width:auto;height:auto;margin-top:-2.6em}.sp.xp::before{display:none}.sp.xp span{font-size:1.15em;letter-spacing:.06em;color:#8fe3ff;text-shadow:0 .08em 0 #000,0 0 .3em #0b3a66}
.xpR{margin:.5em 0;padding:.5em .7em;border:1px solid #2c5f8a;border-radius:.4em;background:rgba(10,24,38,.55)}.xpR>b{display:block;margin-bottom:.25em;color:#8fe3ff;letter-spacing:.05em}.xpR p{margin:.15em 0!important;display:flex;gap:.45em;align-items:baseline;flex-wrap:wrap}.xpR p i{width:.9em;color:#ffd23a;font-style:normal}.xpR p u{text-decoration:none;color:#8fe3ff;font-weight:700}.xpR p small{opacity:.8}.xpR p em{margin-left:auto;font-style:normal;opacity:.85}.xpR p.mvp b{color:#ffd23a}
.herP{color:#ffb4a8}
.ft .fat{position:absolute;left:16%;right:16%;top:.1em;z-index:4;display:flex;gap:.12em;height:.44em;font-style:normal}.ft .fat u{flex:1;border-radius:.1em;background:rgba(0,0,0,.55);box-shadow:0 0 0 .06em rgba(0,0,0,.7)}.ft .fat u.on:nth-child(1){background:#4fc23a}.ft .fat u.on:nth-child(2){background:#f2c230}.ft .fat u.on:nth-child(3){background:#e2412a}.ft .fat.t0{opacity:.75}
#camp .ft .gv u,#camp .ft .gv s{display:block;width:.66em;height:.66em;text-decoration:none;filter:drop-shadow(0 0 .07em #000) drop-shadow(0 .05em .06em #000)}
#camp .ft .gv u{background:linear-gradient(#ff4a36,#ff4a36) center/100% 38% no-repeat,linear-gradient(#ff4a36,#ff4a36) center/38% 100% no-repeat}
#camp .ft .gv s{background:linear-gradient(rgba(255,244,220,.38),rgba(255,244,220,.38)) center/100% 38% no-repeat,linear-gradient(rgba(255,244,220,.38),rgba(255,244,220,.38)) center/38% 100% no-repeat}
#camp .ft .ests{position:absolute;left:-.45em;top:2.75em;z-index:4;display:flex;flex-direction:column;gap:.34em;font-style:normal}
#camp .ft .est{width:1.16em;height:1.16em;border-radius:0 50% 50% 50%;transform:rotate(45deg);display:grid;place-items:center;box-shadow:0 0 0 .09em #0d0a07,0 .12em .32em rgba(0,0,0,.65);font-style:normal}
#camp .ft .est u{transform:rotate(-45deg);text-decoration:none;font:700 .7em Oswald,sans-serif;color:#fff;text-shadow:0 0 .16em #000,0 .05em .1em #000}
#camp .ft .est.sg{background:radial-gradient(circle at 62% 62%,#ff7a62,#a3150d)}#camp .ft .est.ac{background:radial-gradient(circle at 62% 62%,#d2ff6a,#4f8a12)}
#cVoz #cPq{position:fixed;z-index:5;box-sizing:border-box;padding:.5em .7em .55em;border-radius:.5em;background:rgba(14,11,9,.95);border:.08em solid #6b5a36;box-shadow:0 .4em 1.1em rgba(0,0,0,.72);color:#EDE3CF;opacity:0;pointer-events:none;transition:opacity .16s;font-size:.84em;line-height:1.24;text-align:left}
#cVoz #cPq.on{opacity:1}
#cPq b.pqt,.pqz b.pqt{display:block;font:400 .8em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.12em;color:#e2bf6a;margin-bottom:.1em}
#cPq p,.pqz p{display:flex;gap:.5em;align-items:flex-start;margin:.3em 0 0;padding:0;position:static}#cPq p span,.pqz p span{flex:1;min-width:0;padding-top:.08em}
#cPq i.pqm,.pqz i.pqm{flex:none;min-width:1.55em;height:1.55em;padding:0 .2em;box-sizing:border-box;border-radius:50%;display:grid;place-items:center;font:700 .88em Oswald,sans-serif;font-style:normal;color:#1a1206;background:radial-gradient(circle at 35% 30%,#ffe9a0,#c9982e);box-shadow:0 0 0 .07em #0d0a07}
#cPq i.pqe,.pqz i.pqe{background:linear-gradient(#b4d6ff,#3d73b8);border-radius:.28em .28em 50% 50%;color:#06121f}#cPq i.pqc,.pqz i.pqc{background:radial-gradient(circle at 35% 30%,#c8ffb0,#3f9a34)}
#cPq i.pqg,.pqz i.pqg{flex:none;width:.8em;height:.8em;margin:.22em .38em 0 .38em;border-radius:0 50% 50% 50%;transform:rotate(45deg);background:#8a7a56;box-shadow:0 0 0 .07em #0d0a07}
#cPq i.pqsg,.pqz i.pqsg{background:#d8301f}#cPq i.pqac,.pqz i.pqac{background:#9be03a}#cPq i.pqoc,.pqz i.pqoc{background:#6aa7dc;border-radius:50%}
#cPq p.pqk,.pqz p.pqk{border-top:.06em solid rgba(226,191,106,.25);padding-top:.32em;color:#e9dfc6}#cPq i.crc,.pqz i.crc{flex:none;width:1.45em;height:1.45em;border-radius:50%;display:grid;place-items:center;font:700 .8em/1 Oswald,sans-serif;font-style:normal;color:#14100a;background:radial-gradient(circle at 35% 30%,#f1ead6,#9a927c 60%,#4a4433);box-shadow:0 0 0 .07em #0d0a07}
#cPq em,.pqz em{font-style:normal;font-weight:700;color:#8cff6e}#cPq em.pqn,.pqz em.pqn{color:#ff8f7d}#cPq p.pqx,.pqz p.pqx{color:#cdbf9a;font-size:.93em;border-top:.06em solid rgba(226,191,106,.25);padding-top:.3em}
.pqz{margin-top:.7em;padding:.5em .7em;border-radius:.4em;background:rgba(0,0,0,.35);border:.06em solid #6b5a36;font-size:.92em}
#camp .plc .jm{display:block;font:400 .5em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;color:#ff8a6a;margin-top:.15em;font-style:normal}
#camp .xpT .xm.xs{background-size:cover;background-position:center}
#camp .cMapa{overflow:hidden;background:#14120c;box-shadow:none}
#camp .cMapa .cZm{position:absolute;right:.7em;top:.6em;z-index:9;box-shadow:0 .2em .6em rgba(0,0,0,.6)}
#camp .cMapa .cZmT{position:absolute;left:50%;bottom:.8em;transform:translateX(-50%);z-index:9;font:400 1em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;color:#f3e6c4;background:rgba(12,10,8,.82);padding:.3em .8em;border-radius:.3em;pointer-events:none;white-space:nowrap}
#camp .cMapa.lejos .cMapS{overflow:hidden;cursor:zoom-in;touch-action:none}
#camp .cMapa.lejos .cMapW{will-change:transform}
#camp .cMapa.lejos .nd{pointer-events:none}
#camp .cMapW.gordo .nd{font-size:.86em}
#camp .nd i.atr{background:#2a3a1c;color:#d8f0c0;border-color:#6f9a4a}
#camp .cMapS{position:absolute;inset:0;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;cursor:grab;touch-action:pan-x;overscroll-behavior:contain}#camp .cMapa.ab .cMapS{overflow-y:auto;touch-action:pan-x pan-y}#camp .cMapa.ab.lejos .cMapS{overflow:hidden;touch-action:none}#camp .cMapa.ab .cMapW{width:150em;height:72em;min-width:100%;min-height:100%}#camp .cMapa.ab .cEcl{right:auto;left:87%;top:11%;height:calc(var(--h)*.62);transform:translate(-50%,-50%)}#camp .cMapa.ab .cTinte{background:radial-gradient(ellipse 44% 64% at 87% 6%,rgba(214,84,36,var(--b)),transparent 72%),rgba(226,128,70,var(--a))}#camp .nd.rem:not(.nv)::after{content:'';position:absolute;right:-.5em;top:-.5em;width:1.05em;height:1.05em;background:#c9a03c;border:.12em solid #2b1d0c;transform:rotate(45deg);box-shadow:0 .1em .3em rgba(0,0,0,.6);z-index:3}#camp .nd.rem.limpio::after{background:#8a8676}#camp .nd.jf.cerr{filter:grayscale(.85) brightness(.72)}#camp .nd.jf.cerr em{display:block;background:rgba(20,10,6,.9);color:#f0d9a8}#camp .nd i.atr.pu{white-space:nowrap;left:-3em;right:-3em;background:none;color:#2f4a16;font-size:.8em}#camp .cRemD{position:absolute;left:50%;top:1em;transform:translateX(-50%);z-index:9;padding:.5em 1.2em .55em;background:rgba(22,16,8,.93);border:1px solid #c9a03c;color:#efe3c4;text-align:center;pointer-events:none;animation:cRemD 6s ease both;max-width:86%}#camp .cRemD b{display:block;font:400 1.15em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;color:#e6c56a}#camp .cRemD.ab{border-color:#d2452a}#camp .cRemD.ab b{color:#ff8a66}#camp .cPu{border-color:#6f9a4a;color:#d8f0c0;white-space:nowrap}#camp .cMapa.ab~.cPie .cch{white-space:nowrap}@keyframes cRemD{0%{opacity:0;transform:translate(-50%,-.6em)}6%{opacity:1;transform:translate(-50%,0)}88%{opacity:1}100%{opacity:0}}#camp .cch.oroC{color:#ff9a78;border-color:#d2452a}#camp .cMapS::-webkit-scrollbar{display:none}
#camp .cMapW{position:relative;height:100%;width:240%;overflow:hidden;background:linear-gradient(90deg,#14120c 0 .35%,transparent 1.3%),linear-gradient(270deg,#14120c 0 .35%,transparent 1.3%),radial-gradient(ellipse 16% 55% at 31% 28%,rgba(150,118,66,.2),transparent 70%),radial-gradient(ellipse 14% 60% at 52% 78%,rgba(140,108,58,.17),transparent 70%),radial-gradient(ellipse 12% 50% at 69% 30%,rgba(150,114,62,.18),transparent 70%),linear-gradient(180deg,rgba(120,92,48,.22),transparent 16%,transparent 84%,rgba(120,92,48,.24)),#efe5d3}
#camp .cMapW::before,#camp .cMapW::after{content:'';position:absolute;top:-9%;bottom:-9%;aspect-ratio:1700/1262;background:url(papel.webp) center/100% 100% no-repeat;-webkit-mask-image:linear-gradient(90deg,#000 48%,transparent 90%);mask-image:linear-gradient(90deg,#000 48%,transparent 90%);pointer-events:none}
#camp .cMapW::before{left:0}#camp .cMapW::after{right:0;transform:scaleX(-1)}
#camp .cMapa svg{z-index:1}#camp .cMapa path{fill:none;stroke:#4a3a1e;stroke-width:2.4;stroke-dasharray:7 6;vector-effect:non-scaling-stroke;opacity:.78}
#camp .prX{opacity:.55}#camp.lig .nd.alc,#camp.lig .nd.ote{animation:none!important;box-shadow:0 0 0 3px rgba(140,255,110,.8),0 0 1em rgba(140,255,110,.55)}#camp.lig .nd .sen{animation:none!important;box-shadow:0 0 1.2em rgba(255,210,58,.95),inset 0 0 .8em rgba(255,210,58,.55)}#camp.lig .ft.u .bd.atq.buf::before{animation-timing-function:steps(3,end)!important}#camp .ft.z.tierra{filter:brightness(.42) saturate(.5)}#camp .cMapa path.secreto{stroke:#c9a227;stroke-dasharray:3 5;opacity:.95}#camp .nd.sec{border-color:#c9a227;box-shadow:0 0 0 .14em rgba(201,162,39,.45),0 .3em .9em rgba(0,0,0,.7)}#camp .nd.sec b{color:#f2d27a}#camp button.chico.oro{border-color:#c9a227;color:#f2d27a}
#camp .grp.lado .gl{color:#f2d27a}#camp .ft.jlado{filter:grayscale(.45) brightness(.8);outline:.14em dashed #c9a227;outline-offset:.14em;cursor:help;transform:translateY(-.3em) scale(.94)}
#camp .cMapa path.hecho{stroke:#3d2c14;stroke-dasharray:2 8;opacity:.4}#camp .cMapa path.atajo{stroke:#a8261a}
#camp .cMapa.carta .cNiebla{display:none}#camp .cMapa.carta .nd{pointer-events:none} #camp .pto.ojo{box-shadow:0 0 0 .16em #ffd27a,0 0 1.4em rgba(255,210,122,.75);border-radius:.5em}#camp .pto.ojo::after{content:attr(data-ojo);position:absolute;left:50%;top:-1.3em;transform:translateX(-50%);font:400 .72em 'Allerta Stencil',Oswald,sans-serif;color:#1a1206;background:#ffd27a;padding:.05em .5em;white-space:nowrap;z-index:6;pointer-events:none} #camp .cRelieve{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:1;mix-blend-mode:multiply} #camp .cHuella,#camp .cNiebla{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none}#camp .cHuella{z-index:1}#camp .cNiebla{z-index:3}
#camp .cVin{position:absolute;inset:0;pointer-events:none;z-index:5;box-shadow:inset 0 0 3.2em rgba(40,26,6,.8)}
#camp .nd{z-index:2}#camp .nd.alc:not(.nv),#camp .nd.aqui,#camp .nd.ote{z-index:4}
#camp .nd.aqui{border-color:#e2bf6a;box-shadow:0 0 0 .18em rgba(226,191,106,.55),0 .3em .7em rgba(0,0,0,.6);filter:none}
#camp .nd.nv{background:#33342f linear-gradient(160deg,#4a4b44,#25261f);filter:none;border-color:#5b594f}#camp .nd.nv b{letter-spacing:.22em;color:#d8d2bf;background:rgba(14,14,10,.7)}
#camp .nd.nv.arte{background-size:cover;background-position:center;border-color:#2a2a24}#camp .nd.nv.alc{border-color:#8cff6e}#camp .nd.ote{cursor:pointer;border-color:#e2bf6a;animation:cLate 1.3s ease-in-out infinite}
#camp .quim{font:600 .62em Oswald,sans-serif;letter-spacing:.06em;margin-left:.6em;padding:.1em .5em;border:1px solid rgba(255,233,160,.35);color:#cbbf95;vertical-align:middle}#camp .quim.on{color:#ffe9a0;border-color:#ffd24a;background:rgba(255,210,74,.12)}
#camp .nd em{position:absolute;left:50%;top:100%;transform:translateX(-50%);margin-top:.35em;width:max-content;max-width:15em;font:400 .68em Oswald,sans-serif;font-style:normal;letter-spacing:.03em;background:rgba(20,14,4,.88);color:#ffe9a0;text-align:center;padding:.16em .55em .1em;border-radius:.25em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#camp .nd.sel{z-index:6;animation:none;border-color:#e2bf6a}
#camp .nd .pop{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);display:flex;flex-direction:column;gap:.35em;width:max-content;z-index:2}
#camp .nd .pop button{font:400 .92em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.07em;min-width:8.6em;padding:.85em 1em .7em;border-radius:.3em;border:1px solid #1a1206;background:#e2bf6a;color:#1a1206;cursor:pointer;white-space:nowrap;box-shadow:0 .2em .7em rgba(0,0,0,.7)}
#camp .nd .pop button+button{background:#1c1a12;color:#EDE3CF;border-color:#6b5a40}
#camp .nd.nuevo{animation:cRevela 1.2s ease-out}@keyframes cRevela{0%{filter:brightness(2.4) sepia(0);transform:scale(1.14)}100%{transform:scale(1)}}
#camp .cExD{position:absolute;left:.8em;bottom:.7em;max-width:62%;z-index:7;background:rgba(12,12,8,.93);border:1px solid #6b5a40;border-left:.3em solid #e2bf6a;padding:.42em .85em .32em;font:400 1.04em 'Source Sans 3',sans-serif;color:#EDE3CF;pointer-events:none;animation:cExD 5.6s both}
#camp .cExD b{font:400 .76em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;color:#e2bf6a;margin-right:.7em}
@keyframes cExD{0%{opacity:0;transform:translateY(.4em)}6%{opacity:1;transform:none}88%{opacity:1}100%{opacity:0}}
#camp .cExB{position:relative;z-index:1;flex:none;display:flex;gap:.5em;align-items:center;margin:0 1em .4em;font:400 .86em Oswald,sans-serif;letter-spacing:.04em;color:#cdbf9a;white-space:nowrap}
#camp .cExB>span{background:rgba(10,12,8,.9);border:1px solid #4a4433;padding:.3em .6em .2em}#camp .cExB>span:first-child{border-color:#e2bf6a;color:#EDE3CF}#camp .cExB b{color:#ffe9a0;font-weight:400}
#camp .cExB>span:first-child b{font-family:'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;margin-right:.3em}#camp .cExB .mr{border-color:#e2bf6a;color:#ffe9a0}#camp .cExB>span[style]{background:none;border:0;padding:0}
#camp .cExB button.chico{font-size:.95em;padding:.3em .8em .2em}#camp .cExB button.on{background:#e2bf6a;color:#1a1206}
#cVoz #cGlobo{position:fixed;z-index:6;max-width:22em;box-sizing:border-box;padding:.45em .85em .5em;border-radius:.55em .55em .55em .12em;background:rgba(14,11,9,.95);border:.1em solid #c9a24a;box-shadow:0 .4em 1.2em rgba(0,0,0,.78);color:#EDE3CF;opacity:0;transform:translateY(.5em);transition:opacity .22s,transform .22s;pointer-events:none;text-align:left}
#cVoz #cGlobo.on{opacity:1;transform:none}#cVoz #cGlobo.lib{left:1.2em;bottom:1.4em}
#cVoz #cGlobo b{display:block;font:400 .72em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#e2bf6a;margin-bottom:.12em}
#cVoz #cGlobo span{display:block;font-size:1.05em;line-height:1.25}
#cVoz #cGlobo::after{content:'';position:absolute;left:1.5em;bottom:-.62em;border:.32em solid transparent;border-top-color:#c9a24a;border-left-color:#c9a24a}
#cVoz #cGlobo.lib::after{display:none}
#camp .ft.u .bd.atq.buf{color:#e2ffd2;text-shadow:0 .08em .1em #000,0 0 .3em #28c416,0 0 .2em #000}
#camp .ft.u .bd.atq.buf::before{box-shadow:0 0 0 .09em #130c05,0 0 0 .19em #9dff7c,0 0 .75em rgba(140,255,110,.95);animation:cBuf 1.4s ease-in-out infinite}
#camp .ft.u .bd.atq.buf::after{content:'▲';position:absolute;right:-.34em;top:-.42em;font-size:.6em;line-height:1;color:#9dff7c;text-shadow:0 0 .25em #000,0 .1em .1em #000,0 0 .15em #000,0 0 .1em #000}
#camp .ft.u.gris .bd.atq.buf::before{animation:none}
@keyframes cBuf{50%{box-shadow:0 0 0 .09em #130c05,0 0 0 .19em #dcffcc,0 0 1.2em rgba(140,255,110,1)}}
#camp .pv{position:absolute;left:50%;bottom:-.62em;z-index:5;transform:translateX(-50%);transform-origin:50% 100%;min-width:1.9em;padding:.14em .3em 0;border-radius:.3em;background:#161006;border:.1em solid #e2bf6a;color:#ffe9a8;font:normal 400 .98em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:0;line-height:1.2;text-align:center;white-space:nowrap;box-shadow:0 .2em .45em rgba(0,0,0,.75);pointer-events:none;transition:transform .12s}
#camp .pv s{text-decoration:none;font-size:.55em;margin-left:.14em;vertical-align:.32em}
#camp .pv u{display:block;text-decoration:none;font-size:.5em;letter-spacing:.1em;line-height:1.05;padding-bottom:.18em}
#camp .pv.mas{background:#0c1a08;border-color:#8cff6e;color:#c9ffb4}#camp .pv.menos{background:#08141c;border-color:#7fc4ee;color:#bfe3ff}#camp .pv.cae{background:#a31d13;border-color:#fff1d0;color:#fff}
#camp .ft.cblanco .pv,#camp .ft.afectado .pv{transform:translateX(-50%) scale(1.3)}
#camp.conaban .ft.cblanco .pv,#camp.conaban .ft.afectado .pv,#camp.conpv .ft.cblanco .pv,#camp .ft.cmira .pv{display:none}
#cDano{display:none}#cDano rect{fill:#161006;stroke:#e2bf6a;stroke-width:1.8}#cDano text{fill:#ffe9a8;font:400 20px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:0;text-anchor:middle}#cDano tspan.m{font-size:.52em}
#cDano.mas rect{fill:#0c1a08;stroke:#8cff6e}#cDano.mas text{fill:#c9ffb4}#cDano.menos rect{fill:#08141c;stroke:#7fc4ee}#cDano.menos text{fill:#bfe3ff}#cDano.cae rect{fill:#a31d13;stroke:#fff1d0}#cDano.cae text{fill:#fff}
#camp .amuB{min-height:0;font-family:inherit;letter-spacing:inherit;color:inherit;cursor:pointer;border-radius:0}#camp .cTop .amuB{font-size:1.1em;padding:.45em .7em .3em}
#camp .cMid .amuB{font-size:.8em;padding:.45em .8em .3em;margin:0 auto 0 .7em;align-self:center;border-radius:.3em}.amuB b{color:#f2c94c}
.amuL{border-left:.25em solid #d9a93a;padding:.3em 0 .3em .8em;background:rgba(217,169,58,.08)}.amuL b{color:#f2c94c;font-size:1.1em}
.tq{max-height:11em;overflow:auto;flex-wrap:wrap}#camp .opB:disabled{opacity:.45;cursor:default}
#camp .cHeroe .ret{cursor:pointer}#camp .cHeroe .ret .cmb{position:absolute;right:.4em;top:.4em;font:normal 400 .8em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;color:#1a1206;background:#f2c94c;border-radius:.25em;padding:.25em .5em .15em}
#camp .caja:has(.hLista){width:min(62em,96%);gap:.5em;padding:.9em 1.1em}#camp .hNota{margin:0;font-size:.95em;opacity:.8}
#camp .hLista{display:grid;grid-template-columns:1fr 1fr;gap:.6em}
#camp .hFila{display:flex;gap:.8em;align-items:flex-start;padding:.55em;border:1px solid #4a4030;background:#14120c;text-align:left}#camp .hFila[data-a]{cursor:pointer}
#camp .hFila.on{border-color:#f2c94c;box-shadow:0 0 0 1px #f2c94c inset;background:#1d190e}
#camp .hRet{flex:none;width:5.6em;height:7em;background:#111 center 15%/cover;border:1px solid #6b5a40;pointer-events:none}
#camp .hTxt{flex:1;min-width:0;pointer-events:none}#camp .hTxt>b{display:block;font:400 1.15em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.06em;color:#f2c94c}
#camp .hTxt>small{display:block;font-size:.85em;opacity:.8;letter-spacing:.04em}#camp .hTxt p{margin:.22em 0 0;font-size:.9em;line-height:1.25}#camp .hTxt p b{color:#ffd58a}
.ft.h .esp{position:absolute;left:.3em;bottom:.35em;z-index:3;font:normal 400 .78em 'Allerta Stencil',Oswald,sans-serif;color:#1a1206;background:#f2c94c;border-radius:.25em;padding:.1em .4em 0;box-shadow:0 0 .5em rgba(242,201,76,.8)}
.bot3{display:flex;gap:.7em;align-items:stretch}.opB .rzE{align-self:flex-start;margin:0 .6em;padding:.05em .5em;border-radius:.2em;color:#fff;font:normal 700 .72em Oswald,sans-serif;letter-spacing:.08em}
#camp .opB{font:400 1em/1.2 'Source Sans 3',sans-serif;min-height:0;flex:1 1 0;min-width:0;display:flex;flex-direction:column;gap:.28em;padding:0 0 .65em;letter-spacing:0;text-transform:none;background:#221d12;border:1px solid #8a6a2a;color:#e8dcc0;text-align:left;cursor:pointer;border-radius:.3em;overflow:hidden}
.opB i{display:block;height:3.4em;background:#111 center 30%/cover;border-bottom:1px solid #8a6a2a}
.opB small{padding:.45em .7em 0;font:400 .7em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#d9a93a}
.opB b{padding:0 .7em;font-size:1.08em;font-weight:700;line-height:1.15;color:#fff}
.opB span{padding:0 .7em;font-size:.92em;line-height:1.25;color:#cbbf9f}
.opB span b{padding:0;font-size:1em;color:#e8dcc0}
.opB:active{filter:brightness(1.3)}
.ft .cin.t{background:rgba(96,8,4,.92);color:#fff;border-color:#ff4a2e;letter-spacing:.06em}
.ft.z.cuela{box-shadow:0 0 0 .12em #ff4a2e,0 .3em .7em rgba(0,0,0,.6)}
.apH .ft.h{animation:cApZ 1.1s ease-in-out infinite}
.grp .gl i{font-style:normal;color:#ff9a86}
.cForm{display:flex;gap:1.1em;justify-content:center;align-items:flex-start;padding:.3em 0 1em;font-size:.9em}
.cEnt{display:flex;gap:.6em;flex-wrap:wrap}.cEnt .cent{min-height:2.5em!important;font-size:.9em!important;letter-spacing:.04em!important}.cEnt .cent b{color:#ffd23a;margin-right:.3em}.cEnt .cent.sel{box-shadow:0 0 0 .16em #ffd23a}
.cInf .iz{flex:.78}.cInf .de{flex:1.22}.cInf h3 small{font:400 .72em 'Barlow Condensed',Oswald,sans-serif;letter-spacing:.02em;color:#bfae86;margin-left:.5em;text-transform:none}
#cFlecha.mueve polygon:not(.filo){fill:#7fd0ff!important;stroke:#0b2a40!important}#cFlecha.mueve .anillo circle{stroke:#7fd0ff!important}
.cS .clbl{font:400 .8em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;color:#d9c9a3;writing-mode:vertical-rl;transform:rotate(180deg)}
#camp.tbOn.manoBaja .cBar{top:.9%;padding:0 1em 0 15em}.manoBaja .cBar .msg{max-height:3.5em}
.manoBaja .cBajo,.manoBaja .cMano,.manoBaja .cBar{pointer-events:none}.manoBaja .cBajo .cH,.manoBaja .cBajo .cRec,.manoBaja .cMano .ct,.manoBaja .cBar button{pointer-events:auto}
.cBar{position:relative;display:flex;align-items:center;justify-content:center;gap:.6em;height:3em;padding:0 9.5em;flex:none;z-index:40}
.cBar .msg{font-size:1.15em;line-height:1.15;text-align:center;text-shadow:0 0 .4em #000,0 0 .3em #000;max-height:2.4em;overflow:hidden}.cBar .msg.dice{color:#ffb38a;font-style:italic}.cBar .msg.rojo{color:#ffb09a}.cBar .msg b{color:#ffd58a}
.cBar button{white-space:nowrap;flex:none}
.cBajo{position:relative;flex:none;height:calc(10em + min(var(--sob,0)*1em,2.5em));margin-top:auto;display:flex;align-items:flex-start;justify-content:space-between;padding:0 1em}
.cH{flex:none;width:9em;display:flex;justify-content:center;align-self:flex-end;padding-bottom:.6em}
.cMano{flex:1;display:flex;justify-content:center;align-items:flex-end;align-self:stretch;padding-top:0;min-width:0;font-size:.85em}
#camp .cMano .ct{--k:calc(var(--u,10)*.0168*.85)}
.ct{position:relative;flex:none;width:8.4em;height:11.76em;margin:0 -.25em;--k:calc(var(--u,10)*.0168);border-radius:8%/5.714%;overflow:hidden;cursor:pointer;box-shadow:0 .5em 1em rgba(0,0,0,.75);transform:translateY(var(--y,0)) rotate(var(--r,0deg));transform-origin:50% 120%;transition:transform .26s cubic-bezier(.2,.9,.25,1),filter .14s}
.ct.muchas{margin:0 -.9em}
.ct.sel{transform:translateY(-2.9em) scale(1.2);box-shadow:0 0 0 .2em #ffd23a,0 0 1.6em rgba(255,210,58,.85),0 1em 1.4em rgba(0,0,0,.8)}
.ct.no{filter:grayscale(.75) brightness(.62)}
.ct.arma{transform:translateY(-2.9em) scale(1.2);box-shadow:0 0 0 .2em #ffd23a,0 0 1.6em rgba(255,210,58,.85),0 1em 1.4em rgba(0,0,0,.8)}
.ct.alza{box-shadow:0 0 0 .12em rgba(255,243,207,.55),0 1.2em 2em rgba(0,0,0,.85)}
.ct.vuelo{box-shadow:0 1.6em 2.4em rgba(0,0,0,.8);cursor:grabbing}.ct.vuelo.lista{box-shadow:0 0 0 .2em #7ee05a,0 0 1.8em rgba(126,224,90,.9),0 1.6em 2.4em rgba(0,0,0,.8)}
.ft.cdrop{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .4em #7ee05a,0 0 0 .54em #0d0a07,0 0 1.8em rgba(126,224,90,.95)!important;transform:scale(1.08)}
.cForm .ft,.cEnt .cent{cursor:grab}.ft.carga,.cent.carga{cursor:grabbing;box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em #ffd23a,0 0 0 .5em #0d0a07,0 1.4em 2em rgba(0,0,0,.85)!important}
.cEnt .cent.cmv{box-shadow:0 0 0 .16em #7fd0ff}
.pto.orig{outline:.14em dashed rgba(226,191,106,.4);outline-offset:-.14em;border-radius:.9em;background:rgba(0,0,0,.28)}
#camp .ft .gp{position:absolute;left:50%;bottom:.1em;transform:translateX(-50%);z-index:3;display:flex;gap:.1em;align-items:flex-start;padding:.14em .18em .12em;background:rgba(10,9,6,.82);border:1px solid #6a5a2a;border-radius:.22em;pointer-events:none}
#camp .ft .gp u{display:block;width:.5em;height:.5em;background:rgba(255,244,220,.3);text-decoration:none}
#camp .ft .gp u.r{margin-top:.36em}#camp .ft .gp u.y{background:#ffd23a}
#camp .ft .gp.on{border-color:#ffd23a;box-shadow:0 0 .55em rgba(255,210,58,.9)}
#camp .ft .gp u.m{background:#e0362b}#camp .ft .gp.mal{border-color:#e0362b;box-shadow:0 0 .55em rgba(224,54,43,.9)}
#camp .ft.res{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #e2a53a,0 0 0 .44em #0d0a07,0 .7em .9em rgba(0,0,0,.65)}
.cRes{display:flex;gap:.6em;flex-wrap:wrap;align-items:center}
.cRes .cres{min-height:2.5em!important;font-size:.9em!important;letter-spacing:.04em!important}
.cRes .cres b{color:#ffd23a;margin-right:.3em}.cRes .cres.sel{box-shadow:0 0 0 .16em #ffd23a}
.cRes span{font-size:1.1em;color:#bfae86}
#camp .beng{border-color:#3f9a2a!important}#camp .beng b{color:#8dff7a!important;margin:0 0 0 .35em!important}
.cConv{display:flex;gap:.45em;flex-wrap:wrap;align-items:center}
.cConv h4{margin:0 .3em 0 0;font:400 .95em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#e2cf9a}.cConv h4.mal{color:#ff8a70}
.cConv .cconv{min-height:2.2em!important;font-size:.82em!important;letter-spacing:.03em!important;display:inline-flex;align-items:center;gap:.4em;padding:0 .6em 0 .25em!important;opacity:.6}
.cConv .cconv i{width:1.7em;height:1.7em;border-radius:50%;background:#111 center 20%/cover;border:1px solid #6a5a2a;flex:none}
.cConv .cconv.va{opacity:1;border-color:#5bd43f}.cConv .cconv.rs,.cConv .cconv.bk{opacity:1;border-color:#e2a53a}.cConv .cconv.mal{opacity:1;border-color:#b3261a;color:#ffb9ad}.cConv .cconv.malo{opacity:.75;border-color:#7a2a1e;color:#e0a89c}
.cConv .cconv b{color:#ffd23a}
.cModal p.chi{font-size:1.08em;color:#cdbf9c}
.cInf .iz{overflow-y:auto;touch-action:pan-y}.cInf .iz>.cFila{flex:none;overflow:visible}
.cRelF{display:flex;gap:1.5em 1.1em;flex-wrap:wrap;justify-content:center;padding:.9em .3em 1em;font-size:.86em}
/* 18-dic · «¿Con quién sales?» como la referencia de Gemini: expedientes de papel en marco de madera con esquinas de latón,
   cartas verticales con el retrato a todo lo alto, etiqueta de nombre arriba y la familia en letra gruesa abajo */
#camp .cIni2{position:relative;flex:1;min-height:0;display:flex;flex-direction:column;align-items:center;padding:.5em 1.4em .7em;overflow:auto;touch-action:pan-y;background:radial-gradient(ellipse 55% 38% at 50% 0,rgba(255,196,96,.28),transparent 72%)}
#camp .cIni2 h2{margin:0;font:700 2.7em Oswald,'Barlow Condensed',sans-serif;letter-spacing:.02em;color:#efe4c8;text-shadow:0 .05em .2em #000,0 0 .6em rgba(0,0,0,.6)}
#camp .cIni2 .sub{margin:0;font:400 1.15em 'Source Sans 3',sans-serif;color:#e4dac0;text-align:center;text-shadow:0 0 .4em #000}
#camp .cIni2 .mil{margin:.05em 0 0;font:600 1.1em 'Source Sans 3',sans-serif;color:#e2b85a;text-align:center;text-shadow:0 0 .4em #000}
#camp .cIni2 .pans{display:flex;gap:2em;width:100%;flex:1;min-height:17em;margin-top:.7em}
#camp .cPan{flex:1;min-width:0;position:relative;display:flex;flex-direction:column;align-items:center;padding:1em 1.4em 1.1em;color:#2a241a;background:radial-gradient(ellipse at 50% 35%,#f1e6c9 0%,#e6d7b0 55%,#cfbb8b 100%);border:.65em solid #5a3d24;border-radius:.2em;box-shadow:0 0 0 .18em #2b1c10,0 .4em 1.4em rgba(0,0,0,.7),inset 0 0 3.2em rgba(110,70,20,.35)}
#camp .cPan .esq{position:absolute;width:2.4em;height:2.4em;background:linear-gradient(135deg,#e8c983,#a07a34 50%,#6e521f);clip-path:polygon(0 0,100% 0,100% 30%,30% 30%,30% 100%,0 100%);filter:drop-shadow(0 .06em .06em rgba(0,0,0,.7))}
#camp .cPan .esq::after{content:'';position:absolute;left:.3em;top:.3em;width:.42em;height:.42em;border-radius:50%;background:radial-gradient(circle at 35% 35%,#f6e2a8,#4e3a14)}
#camp .cPan .esq.a{left:-.75em;top:-.75em}#camp .cPan .esq.b{right:-.75em;top:-.75em;transform:scaleX(-1)}#camp .cPan .esq.c{left:-.75em;bottom:-.75em;transform:scaleY(-1)}#camp .cPan .esq.d{right:-.75em;bottom:-.75em;transform:scale(-1,-1)}
#camp .cIni2 .cPan h3{margin:0;font:700 1.7em Oswald,'Barlow Condensed',sans-serif;letter-spacing:.01em;color:#2b241a!important;line-height:1.1}
#camp .cIni2 .cPan .s{margin:0;font:400 1em 'Source Sans 3',sans-serif;color:#3f3526;text-align:center}
#camp .cIC{position:relative;display:block;background:#efe5c8;border:.16em solid #a8946a;border-radius:.35em;box-shadow:0 .3em .7em rgba(0,0,0,.5);color:#2a241a;overflow:visible}
#camp .cIC .fo{position:absolute;left:.3em;right:.3em;top:.3em;bottom:1.9em;background-size:cover;background-position:50% 30%;border-radius:.15em;box-shadow:inset 0 0 .5em rgba(0,0,0,.45)}
#camp .cIC .no{position:absolute;left:50%;top:.55em;transform:translateX(-50%);padding:.08em .6em .02em;background:#f4ead0;border:1px solid #a8946a;font:600 .95em 'Source Sans 3',sans-serif;white-space:nowrap;box-shadow:0 .1em .25em rgba(0,0,0,.35);z-index:1}
#camp .cIC .ro{position:absolute;left:0;right:0;bottom:.25em;text-align:center;font:700 1em Oswald,'Barlow Condensed',sans-serif;text-transform:uppercase;letter-spacing:.02em;white-space:nowrap}
#camp .abanico{flex:1;min-height:0;display:flex;justify-content:center;align-items:stretch;padding:1.6em 1.4em .5em;width:100%;max-height:16em;box-sizing:border-box}
#camp .abanico .cIC{height:100%;max-height:10.8em;aspect-ratio:.7;align-self:center;margin:0 -.28em;transform:rotate(var(--r)) translateY(var(--y));transition:transform .15s}
#camp .abanico .cIC:hover{transform:rotate(var(--r)) translateY(calc(var(--y) - .6em));z-index:3}
#camp .abanico .cIC.oro{border-color:#c99a3a;box-shadow:0 0 0 .2em #d6aa48,0 .3em .8em rgba(0,0,0,.55);z-index:2}
#camp .abanico .cIC .ya{position:absolute;left:50%;top:-1.45em;transform:translateX(-50%) rotate(-3deg);padding:.12em .6em;background:#f3e3b0;border:1px solid #b08a3a;font:700 .8em Oswald,sans-serif;white-space:nowrap;color:#3a2c14;z-index:2}
#camp .cPan .rej{flex:1;min-height:0;max-height:19em;width:100%;display:grid;grid-template-columns:repeat(4,auto);grid-template-rows:repeat(2,minmax(0,1fr));gap:.7em;justify-content:center;padding:.7em 0 .3em}
#camp .rej .cIC{height:100%;aspect-ratio:.9;cursor:pointer;transition:transform .12s}
#camp .rej .cIC .fo{bottom:1.75em}
#camp .rej .cIC:hover{transform:translateY(-.2em)}
#camp .rej .cIC .ro{font-size:.74em;bottom:.3em;letter-spacing:0;overflow:hidden;padding:0 .15em}
#camp .rej .cIC.sel{border-color:#c99a3a;box-shadow:0 0 0 .2em #d6aa48,0 .3em .7em rgba(0,0,0,.45)}
#camp .rej .cIC.fijo{cursor:default}
#camp .rej .cIC.ver:not(.sel){box-shadow:0 0 0 .14em #7a6a44,0 .3em .7em rgba(0,0,0,.45)}
#camp .rej .cIC .ok{position:absolute;right:-.5em;top:-.5em;width:1.55em;height:1.55em;border-radius:50%;background:#3f7a2a;color:#fff;font-size:.95em;display:flex;align-items:center;justify-content:center;box-shadow:0 .1em .2em rgba(0,0,0,.5);z-index:2}
#camp .cIni2 .pie .desc{flex:1;margin:0 0 0 1em;font:400 1.05em 'Source Sans 3',sans-serif;line-height:1.25;color:#e2b85a;text-align:right;align-self:center;text-shadow:0 0 .4em #000}
#camp .cIni2 .pie .desc b{color:#f3d58e}
#camp .bPl{position:relative;margin-top:.45em;padding:.28em 1.4em .22em;font:700 1.3em Oswald,'Barlow Condensed',sans-serif;letter-spacing:.02em;border-radius:.18em;cursor:pointer;border:.12em solid #1d140b;box-shadow:0 0 0 .16em #8a6a2e,inset 0 .1em 0 rgba(255,255,255,.18),0 .3em .55em rgba(0,0,0,.6);white-space:nowrap;text-shadow:0 .06em .08em rgba(0,0,0,.6)}
#camp .bPl::before,#camp .bPl::after{content:'';position:absolute;top:50%;width:.32em;height:.32em;margin-top:-.16em;border-radius:50%;background:radial-gradient(circle at 35% 35%,#e9d39a,#5a4316)}
#camp .bPl::before{left:.35em}#camp .bPl::after{right:.35em}
#camp .bPl.rojo{background:linear-gradient(#b63a2f,#7a2019);color:#f6e8d0}
#camp .bPl.osc{background:linear-gradient(#55534c,#2a2925);color:#eae0c6}
#camp .bPl:disabled{opacity:.55;cursor:default}
#camp .bPl.chi{font-size:1em;padding:.3em 1em .22em;margin-top:0}
#camp .cIni2 .pie{align-self:stretch;display:flex;justify-content:flex-start;margin-top:.6em}
/* 18-dic · las salas del cuartel como lugares del búnker (con flechas, como la fogata y la mesa) */
#camp .cSala{position:absolute;inset:0;background:#0c0f09 center/cover no-repeat;display:flex;flex-direction:column;align-items:center}
#camp .cSala::before{content:'';position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.55),transparent 22%,transparent 50%,rgba(0,0,0,.6));pointer-events:none}
#camp .cSalaT{position:relative;margin-top:.8em;display:flex;flex-direction:column;align-items:center;gap:.5em;z-index:1}
#camp .cSalaT h2{margin:0;font:700 2.1em Oswald,'Barlow Condensed',sans-serif;letter-spacing:.04em;color:#efe4c8;text-shadow:0 .06em .25em #000,0 0 .7em rgba(0,0,0,.8)}
#camp .cSalaP{position:absolute;left:50%;bottom:3.5%;transform:translateX(-50%);width:min(60em,80%);max-height:58%;overflow:auto;padding:.9em 1.3em;background:rgba(12,10,7,.84);border:1px solid #6a5a2a;box-shadow:0 .4em 1.2em rgba(0,0,0,.6);z-index:1}
#camp .cSalaP.hom{background:none;border:0;box-shadow:none;top:12%;bottom:20%;left:10%;right:10%;width:auto;max-height:none;transform:none;display:flex;flex-direction:column;align-items:center;justify-content:center}
#camp .cSalaP.hom .cHom{background:none!important;box-shadow:none;border:0;max-height:none;width:100%}
#camp .cSalaP.hom>.chi{text-align:center;text-shadow:0 0 .4em #000}
#camp .cFl{position:absolute;top:50%;transform:translateY(-50%);z-index:3;display:flex;flex-direction:column;align-items:center;gap:7px;min-width:58px;min-height:92px;justify-content:center;padding:10px 8px;background:rgba(12,10,7,.72);border:1px solid rgba(230,90,70,.55);color:#efe4c8;cursor:pointer}
#camp .cFl.izq{left:8px}#camp .cFl.der{right:8px}
#camp .cFl svg{width:20px;height:32px;filter:drop-shadow(0 2px 2px rgba(0,0,0,.7))}
#camp .cFl span{font:400 10px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.16em;white-space:nowrap}
#camp .cFl:hover{background:rgba(40,20,14,.85)}
/* 18-dic · acabados de Gemini para «¿Con quién sales?» */
#camp .cPan{background:url(ui/expediente.webp) center/100% 100% no-repeat;border:0;box-shadow:none;border-radius:0;padding:2.1em 2.6em 2em;filter:drop-shadow(0 .4em .9em rgba(0,0,0,.75))}
#camp .cPan .esq{display:none}
#camp .cIC{background:none;border:solid 0 transparent;border-radius:0;box-shadow:none;border-image:url(ui/carta-marco.png) 46 46 212 46 / 4% 6% 19.4% 6% / 0 stretch;filter:drop-shadow(0 .25em .35em rgba(0,0,0,.55))}
#camp .cIC .fo{left:5.6%;right:5.6%;top:3.6%;bottom:19%;border-radius:.25em;box-shadow:inset 0 0 .7em rgba(0,0,0,.55)}
#camp .cIC .no{top:6.3%;left:16%;width:68%;height:14.5%;transform:none;padding:0;border:0;box-shadow:none;background:url(ui/carta-etiqueta.png) center/100% 100% no-repeat;display:flex;align-items:center;justify-content:center;font:600 .95em 'Source Sans 3',sans-serif;color:#2a241a}
#camp .cIC .ro{bottom:5.5%;height:9%;display:flex;align-items:center;justify-content:center;color:#2b241a}
#camp .abanico .cIC{aspect-ratio:.64;max-height:11.6em}
#camp .abanico .cIC.oro,#camp .rej .cIC.sel{border-color:transparent;box-shadow:none;filter:drop-shadow(0 0 .14em #ffd77a) drop-shadow(0 0 .35em #d39b2c) drop-shadow(0 .25em .35em rgba(0,0,0,.5))}
#camp .rej .cIC.ver:not(.sel){box-shadow:none;filter:drop-shadow(0 0 .14em #8a7a52) drop-shadow(0 .25em .35em rgba(0,0,0,.5))}
#camp .rej .cIC{aspect-ratio:.74;border-image-width:3.6% 6% 24% 6%}
#camp .rej .cIC .fo{bottom:24%;top:3.4%}
#camp .rej .cIC .ro{bottom:6.5%;height:14%;font-size:.64em}
#camp .cPan .rej{gap:.5em}
#camp .abanico .cIC .ya{top:-1.9em;padding:.55em 1.4em .5em;background:url(ui/etiqueta.png) center/100% 100% no-repeat;border:0;transform:translateX(-50%);font:700 .85em Oswald,sans-serif;color:#3a2c14}
#camp .bPl{border:solid 0 transparent;border-radius:0;box-shadow:none;background:none;border-image:url(ui/boton-rojo.png) 40 100 fill / .32em .8em / 0 stretch;padding:.42em 1.9em .36em;filter:drop-shadow(0 .25em .35em rgba(0,0,0,.6))}
#camp .bPl::before,#camp .bPl::after{display:none}
#camp .bPl.rojo{background:none;color:#f8ead2}
#camp .bPl.osc{background:none;border-image-source:url(ui/boton-gris.png);color:#efe5cc}
#camp .bPl:hover:not(:disabled){filter:brightness(1.12) drop-shadow(0 .25em .35em rgba(0,0,0,.6))}
.cIni{position:relative;flex:1;min-height:0;display:flex;flex-direction:column;gap:.6em;padding:0 1em .6em;overflow:auto;touch-action:pan-y}
.cIni h2{margin:0;font:400 1.7em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#ffd58a}.cIni h2 small{font:400 .6em 'Barlow Condensed',Oswald,sans-serif;letter-spacing:.03em;color:#bfae86;margin-left:.6em}
.cIni p{margin:0;font-size:1.2em;line-height:1.3}.cIni p.chi{font-size:1.05em;color:#cdbf9c}
.cIniOps{display:flex;gap:1.2em;flex:1;min-height:0}
.cIniOp{flex:1;min-width:0;display:flex;flex-direction:column;gap:.5em;align-items:flex-start;padding:.8em 1em;background:rgba(10,9,6,.55);border:1px solid #6a5a2a}
.cIniOp h3{margin:0;font:400 1.25em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.12em;color:#e2cf9a}
.cIniF{display:flex;gap:1.3em 1em;flex-wrap:wrap;padding:.7em .5em .9em;font-size:.56em}.cIniF .ft{cursor:default}.cIniF.ocho{font-size:.47em;flex-wrap:nowrap}
.cIniG{display:grid;grid-template-columns:repeat(4,1fr);gap:.7em;padding:.5em .3em .7em}
.cIniC{display:flex;gap:1em;align-items:center;padding:.6em .7em;background:rgba(10,9,6,.55);border:1px solid #4a4433;cursor:pointer;min-width:0}
.cIniC .ft{font-size:.52em;pointer-events:none}.cIniC p{font-size:1.02em;line-height:1.22;color:#d9ccaa}.cIniC p b{color:#ffd58a}
.cIniC.sel{border-color:#5bd43f;box-shadow:inset 0 0 0 .12em #5bd43f;background:rgba(40,70,25,.42)}
.cCuar{display:flex;gap:.5em;flex-wrap:wrap;align-items:center}.cCuar .chico{min-height:2.2em!important;font-size:.8em!important}
.cPagaL{display:flex;flex-direction:column;gap:.45em;max-height:15em;overflow:auto;touch-action:pan-y}
.cPagaL .cpg{display:flex;align-items:center;gap:.7em;min-height:2.9em!important;padding:.15em .7em .15em .25em!important;text-align:left;letter-spacing:.03em!important}
.cPagaL .cpg i{width:2.3em;height:2.3em;border-radius:50%;background:#111 center 18%/cover;border:1px solid #6a5a2a;flex:none}
.cPagaL .cpg span{flex:1;min-width:0;font-size:.95em}.cPagaL .cpg em{font-style:normal;font-size:.9em;color:#8dff7a}
.cPagaL .cpg.si{border-color:#5bd43f}.cPagaL .cpg.no{border-color:#b3261a;opacity:.85}.cPagaL .cpg.no em{color:#ff8a70}
.cReloj{display:inline-flex;align-items:center;gap:.35em;flex:none;margin-left:.2em;cursor:default}
.cReloj svg{width:2.5em;height:2.75em;filter:drop-shadow(0 .12em .2em rgba(0,0,0,.7))}
.cReloj b{font:400 .78em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#ffe2a0}.cReloj em{font-style:normal;font-size:.78em;color:#bfae86}
.cReloj.tar b{color:#ffb86a}.cReloj.noc b{color:#9fb6ff}
#camp .nd.marca{z-index:4}
#camp .cPie .obst{border-color:#d9b25a}
#camp .nd.caido,#camp .nd.caido.limpio,#camp .nd.caido.aqui,#camp .nd.caido.sec{width:11.2em;height:8.4em;margin:-4.2em 0 0 -5.6em;background-color:transparent;background-size:100% 100%;background-repeat:no-repeat;border:0;box-shadow:none;filter:none;transform:rotate(-1.5deg)}
#camp .cOf{display:flex;gap:.65em;align-items:center;margin:.15em 0 .55em;padding:.4em .75em .34em .5em;background:rgba(10,10,7,.84);border:1px solid #6b5a40;border-left:.3em solid #e2bf6a}
#camp .cOf>i{flex:none;width:2.7em;height:2.7em;border-radius:50%;background:#26221a center 16%/cover;border:1px solid #8a744c}
#camp .cOf span{font:400 1.2em 'Source Sans 3',sans-serif;color:#EDE3CF;line-height:1.25}
#camp .cOf b{display:block;font:400 .6em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;color:#e2bf6a;margin-bottom:.1em}
#camp .cDijo{font-style:italic;color:#ecdcae}#camp .cOfM{display:block;margin-bottom:.5em}
#camp .nd .obi{position:absolute;left:50%;top:-5.05em;transform:translateX(-50%) rotate(-2deg);z-index:2;width:8.8em;height:5.3em;background:center/100% 100% no-repeat,radial-gradient(ellipse 50% 50% at 50% 52%,rgba(241,231,203,.98) 74%,rgba(241,231,203,0) 100%);pointer-events:none;text-decoration:none}
#camp .nd .obi.bajo{top:auto;bottom:-5.25em;transform:translateX(-50%) rotate(1.5deg)}
#camp .nd .ob{position:absolute;left:50%;top:-1.15em;transform:translateX(-50%) rotate(-2deg);z-index:3;font:italic 700 .82em Georgia,'Times New Roman',serif;white-space:nowrap;color:rgba(52,36,18,.95);text-shadow:0 0 .25em #f1e7cb,0 0 .25em #f1e7cb,0 0 .4em #f1e7cb}
#camp .nd .ob.bajo{top:auto;bottom:-5.8em;transform:translateX(-50%) rotate(1.5deg)}
#camp .nd .ob.ok{color:rgba(52,36,18,.7)}
.cReloj.arte svg{width:2.7em;height:3.2em}
#camp .nd .sen{position:absolute;inset:-.38em;border:.2em solid #ffd23a;box-shadow:0 0 1em rgba(255,210,58,.9),inset 0 0 .8em rgba(255,210,58,.5);pointer-events:none;animation:cSen 1.3s ease-in-out infinite;text-decoration:none}
@keyframes cSen{50%{box-shadow:0 0 1.7em rgba(255,210,58,1),inset 0 0 1.1em rgba(255,210,58,.7)}}
#camp .nd .ob.sen{inset:auto;left:50%;top:auto;bottom:-1.1em;border:1px solid #5a3a0a;background:#ffd23a;animation:none;box-shadow:0 .15em .3em rgba(0,0,0,.6)}
.cModal .caja.cCu{width:min(52em,94%)}
.cHom{display:flex;flex-wrap:wrap;justify-content:center;gap:.5em 1.2em;max-height:54vh;overflow:auto;padding:.9em .6em 1em;margin:.3em 0;background:#1b1914 center/cover no-repeat;border-top:.2em solid #0e0d0a;border-radius:.3em;box-shadow:inset 0 .6em 1.2em rgba(0,0,0,.55)}
.cHomN{text-align:center;padding:2.4em 0}
#camp button.cPl{position:relative;font-size:1em;min-height:0;width:3.9em;height:7.92em;padding:0;border:0;background:var(--pl) center/100% 100% no-repeat;transform-origin:42% 4%;animation:cPlMece 4s ease-in-out infinite alternate;cursor:pointer;filter:drop-shadow(0 .3em .35em rgba(0,0,0,.7))}
#camp .cPl b{position:absolute;left:8%;right:8%;top:60%;transform:translateY(-50%);color:#6d6b63;font:normal 400 .6em 'Share Tech Mono','Courier New',monospace;letter-spacing:.02em;text-transform:uppercase;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:clip;text-shadow:-.06em -.06em 0 rgba(255,255,255,.7),.07em .08em 0 rgba(0,0,0,.6)}
@keyframes cPlMece{from{transform:rotate(-2.6deg)}to{transform:rotate(2.6deg)}}
.cHomV{position:absolute;inset:0;z-index:30;display:flex;align-items:center;justify-content:center;background:rgba(6,5,3,.88);perspective:70em;animation:cHomF .35s ease-out both}
@keyframes cHomF{from{background:rgba(6,5,3,0)}}
.cPlW{animation:cPlEntra .8s cubic-bezier(.2,.75,.25,1) both}
@keyframes cPlEntra{from{transform:translate(var(--dx),var(--dy)) scale(.2) rotate(84deg);opacity:.6}}
.cPlG{position:relative;width:27em;height:13.6em;transform-style:preserve-3d;transition:transform .8s cubic-bezier(.3,.1,.2,1);cursor:pointer}
.cPlG.vta{transform:rotateY(180deg)}
.cPlF,.cPlB{position:absolute;inset:0;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;padding:1.6em 2.2em 1.4em 8.6em;backface-visibility:hidden;-webkit-backface-visibility:hidden;background:var(--pf) center/100% 100% no-repeat;color:#26251f;filter:drop-shadow(0 .8em 1.1em rgba(0,0,0,.75))}
.cPlB{transform:rotateY(180deg);background-image:var(--pb)}
.cPlF .cad,.cPlB .cad{display:none}
#camp .cPlF b{order:1;color:#77756c;font:normal 400 2.15em 'Share Tech Mono','Courier New',monospace;letter-spacing:.1em;text-transform:uppercase;line-height:1.15;text-shadow:-.045em -.045em 0 rgba(255,255,255,.75),.055em .065em 0 rgba(0,0,0,.65)}
.cPlF small{order:2;margin-top:.25em;color:#77756c;font:normal 400 1.25em 'Share Tech Mono','Courier New',monospace;letter-spacing:.1em;text-shadow:-.045em -.045em 0 rgba(255,255,255,.7),.055em .065em 0 rgba(0,0,0,.6)}
.cPlF em{position:absolute;bottom:2.7em;left:9.6em;right:2.2em;text-align:left;font:italic .78em Georgia,serif;opacity:.55}
.cPlB p{display:flex;gap:.7em;margin:.1em 0;color:#8f8d84;font:normal 400 .95em 'Share Tech Mono','Courier New',monospace;letter-spacing:.07em;text-transform:uppercase;white-space:nowrap;text-shadow:-.05em -.05em 0 rgba(255,255,255,.4),.06em .07em 0 rgba(0,0,0,.95)}
.cPlB p span{min-width:5em}
#camp .cPlG{height:84vh;width:calc(84vh*.4922);font-size:calc(84vh/16)}#camp .cPlF,#camp .cPlB{display:block;padding:0;background-size:100% 100%;filter:drop-shadow(0 .7em 1em rgba(0,0,0,.78))}#camp .cPlB{background-size:contain;background-position:center}
#camp .cPlF b,#camp .cPlF small,#camp .cPlB p span,#camp .cPlB p b,#camp .cPl b{font-family:'Share Tech Mono','Courier New',monospace;font-weight:400;font-style:normal;text-transform:uppercase;color:rgba(12,11,9,.74);text-shadow:.04em .045em 0 rgba(232,224,204,.55),-.03em -.03em .03em rgba(0,0,0,.45)}
#camp .cPlF b{position:absolute;left:11%;right:11%;top:42%;display:block;font-size:1.02em;line-height:1.22;letter-spacing:.08em;text-align:center;order:0}#camp .cPlF b i{display:block;font-style:normal}#camp .cPlF small{position:absolute;left:11%;right:11%;top:70%;margin:0;font-size:.56em;letter-spacing:.1em;text-align:center;opacity:.8}#camp .cPlF em{position:absolute;left:106%;right:auto;top:47%;bottom:auto;width:7em;text-align:left;font:italic .8em Georgia,serif;color:#d8cfb6;opacity:.6;text-shadow:none}
#camp .cPlB p{position:static;display:block;margin:0 12% .5em 15%;white-space:nowrap;text-shadow:none;letter-spacing:0;font-size:1em}#camp .cPlB p:first-child{margin-top:4.3em}#camp .cPlB p span{display:block;min-width:0;font-size:.46em;letter-spacing:.14em;opacity:.74}#camp .cPlG .cPlB p b{display:block;font-size:.8em;line-height:1.15;letter-spacing:.04em;color:rgba(12,11,9,.74)}#camp .cPlG .cPlB p b[style]{line-height:1.6}#camp .cPlB p b{font-weight:400;color:#8f8d84}
.cCuT{display:flex;gap:.5em;flex-wrap:wrap}.cCuT .chico{min-height:2.3em!important;font-size:.85em!important}.cCuT .chico.sel{border-color:#ffd23a;color:#ffe2a0}
.cCuL{display:flex;flex-direction:column;gap:.4em;max-height:13em;overflow:auto;touch-action:pan-y}
.cCuL>.chico{min-height:2.3em!important;font-size:.88em!important;text-align:left;letter-spacing:.03em!important}.cCuL>.chico.sel{box-shadow:0 0 0 .16em #ffd23a}.cCuL>.chico b{color:#ffd58a}
.cCuR{display:flex;gap:.5em;align-items:center;flex-wrap:wrap;padding:.3em .5em;background:rgba(10,9,6,.5);border:1px solid #4a4433}
.cCuR span{flex:1;min-width:9em;font-size:1.12em}.cCuR span b{color:#ffd58a}.cCuR .chico{min-height:2.1em!important;font-size:.78em!important}
.ct .cm{position:absolute;left:5%;top:3%;width:19%;aspect-ratio:1;z-index:3;border-radius:50%;display:flex;align-items:center;justify-content:center;font:normal 400 1.15em 'Allerta Stencil',Oswald,sans-serif;color:#1a1206;background:radial-gradient(circle at 35% 30%,#fff7c0,#e0b02a 60%,#7a560a);box-shadow:0 0 0 .1em #130c05}
.cRec{flex:none;width:9em;display:flex;flex-direction:column;gap:.5em;align-items:flex-end;align-self:flex-end;padding-bottom:1.55em}
.cRec .plc{width:100%;text-align:center;font-size:.85em}
#camp .cRec .plc b.cero{color:#ff8a5a;text-shadow:0 0 .4em rgba(255,110,60,.6)}
#camp .cRec .plc.falta{border-color:#ff5a3a;animation:cFalta 1.3s ease-out both}#camp .cRec .plc.falta b{color:#ff6a4a;text-shadow:0 0 .5em rgba(255,80,50,.95)}
@keyframes cFalta{0%,100%{transform:none;box-shadow:0 .2em .5em rgba(0,0,0,.6)}8%{transform:translateX(-.4em) scale(1.14);box-shadow:0 0 0 .2em #ff5a3a,0 0 2.2em rgba(255,70,40,.95)}20%{transform:translateX(.34em) scale(1.14)}32%{transform:translateX(-.24em) scale(1.12)}44%{transform:translateX(.16em) scale(1.1)}62%{transform:scale(1.08);box-shadow:0 0 0 .2em #ff5a3a,0 0 2.2em rgba(255,70,40,.95)}}
#camp .cMano.pide .ct.t-mun{animation:cPide 1.4s ease-in-out both}
@keyframes cPide{0%,100%{filter:none;box-shadow:0 .5em 1em rgba(0,0,0,.75)}22%,66%{filter:brightness(1.4);box-shadow:0 0 0 .24em #8cff6e,0 0 2.4em rgba(140,255,110,.95),0 .5em 1em rgba(0,0,0,.75)}44%{filter:brightness(1.12);box-shadow:0 0 0 .12em #8cff6e,0 0 1em rgba(140,255,110,.6),0 .5em 1em rgba(0,0,0,.75)}}
#cFx .sp.txt.no span{color:#ff9a7a;font-size:1.05em}.cRec .plc b{display:block;font-size:1.9em;line-height:1.1;color:#8cff6e;text-shadow:0 0 .4em rgba(120,255,90,.6)}
.pip{display:inline-block;width:1.25em;height:1.25em;border-radius:50%;margin:.2em .12em 0;background:radial-gradient(circle at 35% 30%,#fff7c0,#e0b02a 60%,#7a560a);box-shadow:0 0 0 .08em #130c05,0 0 .5em rgba(255,210,58,.6)}.pip.g{background:#2a2518;box-shadow:0 0 0 .08em #130c05,inset 0 .1em .2em #000}
/* ---- efectos ---- */
.sp{position:absolute;width:3.6em;height:3.6em;display:flex;align-items:center;justify-content:center;transform:translate(-50%,-50%)}
.sp::before{content:"";position:absolute;inset:0;clip-path:polygon(50% 0,61% 20%,84% 9%,79% 34%,100% 50%,79% 66%,84% 91%,61% 80%,50% 100%,39% 80%,16% 91%,21% 66%,0 50%,21% 34%,16% 9%,39% 20%);background:radial-gradient(#ff6a45,#8c0f08)}
.sp.fuego::before{background:radial-gradient(#ffd060,#c2500a)}.sp.expl::before{background:radial-gradient(#fff3a0,#d08a0a)}.sp.cura::before{background:radial-gradient(#c8ffb0,#2f8a1c)}.sp.bloq::before{background:radial-gradient(#d6efff,#2f6ea8)}
.sp span{position:relative;font:400 1.75em 'Allerta Stencil',Oswald,sans-serif;color:#fff;text-shadow:0 .08em 0 #000,0 0 .2em #000}.sp.txt{width:auto;height:auto}.sp.txt::before{display:none}.sp.txt span{font-size:1.25em;letter-spacing:.1em;color:#ffe9b0}
.trz{position:absolute;height:.26em;margin-top:-.13em;transform-origin:0 50%;border-radius:.2em;background:linear-gradient(90deg,transparent,#fff7c8 35%,#ffd23a);box-shadow:0 0 .7em #ffb53a}
.onda{position:absolute;border-radius:50%;transform:translate(-50%,-50%)}
#cFx .pt{position:absolute;border-radius:50%;opacity:0;will-change:transform,opacity}#cFx .pt.cq{border-radius:.06em}#cFx .pt.fl{mix-blend-mode:screen;box-shadow:0 0 .5em rgba(255,150,40,.8)}
#cFx .est{position:absolute}#cFx .pan{position:absolute;inset:0}
#cFx .fog{position:absolute;transform-origin:0 50%;clip-path:polygon(0 36%,30% 12%,24% 38%,64% 20%,52% 43%,100% 50%,52% 57%,64% 80%,24% 62%,30% 88%,0 64%)}
#cFx .mir{position:absolute;height:.1em;margin-top:-.05em;transform-origin:0 50%;background:linear-gradient(90deg,transparent,rgba(255,80,60,.9))}
#cFx .gra{position:absolute;width:1.25em;height:1.6em;margin:-.8em 0 0 -.62em;border-radius:45% 45% 50% 50%;background:radial-gradient(circle at 35% 30%,#7d8a4a,#3a4420 60%,#141a08);box-shadow:0 0 0 .1em #0b0806}
#cFx .gra.car{width:1.6em;height:1.3em;margin:-.65em 0 0 -.8em;border-radius:.15em;background:linear-gradient(#6b4a22,#3a2610);box-shadow:0 0 0 .1em #0b0806,0 -.35em .5em rgba(255,200,80,.8)}
#cFx .mol{position:absolute;width:.85em;height:1.8em;margin:-.9em 0 0 -.42em;border-radius:.2em .2em .3em .3em;background:linear-gradient(#ffd23a 0 22%,#6b3a12 22% 100%);box-shadow:0 0 0 .1em #0b0806,0 -.5em .9em .1em rgba(255,150,40,.9)}
#cFx .taj{position:absolute;border-radius:50%;border-top:.6em solid #fff}#cFx .taj.tin{border-top:1em solid #0b0806;margin-top:-.2em}
#cFx .zar{position:absolute;height:.32em;border-radius:.3em;background:linear-gradient(90deg,transparent,#ff3a2a 35%,#7a0a06);box-shadow:0 0 0 .07em #0b0806}
.bala{position:absolute;width:1em;height:1em;margin:-.5em 0 0 -.5em;border-radius:50%;background:radial-gradient(#fff,#ffd23a 40%,#7a4d0a);box-shadow:0 0 .8em #ffb53a}
.ban{position:absolute;left:0;right:0;top:34%;text-align:center;font:400 2.5em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.32em;color:#ffe9b0;text-shadow:0 .08em .3em #000;padding:.38em 0 .2em;background:linear-gradient(90deg,transparent,rgba(10,8,5,.93) 22%,rgba(10,8,5,.93) 78%,transparent);border-top:1px solid rgba(226,191,106,.65);border-bottom:1px solid rgba(226,191,106,.65)}
.ban.rojo{color:#ffb6a8;border-color:rgba(255,90,58,.7)}
#cFlecha{position:fixed;inset:0;width:100%;height:100%;z-index:5200;pointer-events:none;opacity:0;transition:opacity .15s;overflow:visible;filter:drop-shadow(0 3px 3px rgba(0,0,0,.85))}
#cFlecha.on{opacity:1}#cFlecha polygon{fill:url(#cLaton);stroke:#2a1a08;stroke-width:2;stroke-linejoin:round;transition:fill .15s}
#cFlecha .cabeza .filo{fill:rgba(255,255,255,.28);stroke:none}#cFlecha.fijo polygon{fill:url(#cRojo);stroke:#3a0603}#cFlecha.fijo .cabeza{filter:url(#cBrillo)}
#cFlecha .anillo{opacity:0;transition:opacity .15s}#cFlecha .anillo circle{fill:none;stroke:#ff6a4a;stroke-width:3.5;stroke-dasharray:14 9}#cFlecha .anillo circle+circle{stroke-width:2;stroke-dasharray:4 6;opacity:.8}
#cFlecha.fijo .anillo{opacity:1}#cFlecha.modo-area .anillo,#cFlecha.modo-area .cabeza{opacity:0}
@font-face{font-family:cMano;font-weight:400 700;src:url(f-caveat.woff2) format('woff2')}
.xpF{position:absolute;inset:0;z-index:60;display:flex;flex-direction:column;background:radial-gradient(ellipse at 50% 40%,#342414,#0e0a06 75%);padding:.6em 1em}
.xpTop{display:flex;align-items:center;justify-content:space-between;gap:1em;flex:none;height:3em}.xpTop h2{margin:0;font:400 1.5em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#f0d9a0}.xpTop h2 small{font-size:.6em;color:#bfae86;margin-left:.6em}
.xpG{flex:1;min-height:0;display:grid;grid-template-columns:repeat(7,1fr);gap:.8em 1em;align-content:center;padding:.4em 1.2em}
.xpT{position:relative;aspect-ratio:3/4;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;filter:drop-shadow(0 .3em .4em rgba(0,0,0,.6));transition:transform .15s}
.xpT:hover{transform:translateY(-.3em) rotate(-1deg)}.xpT .xm{position:absolute;inset:0;background:url(exp-minis.png) 0 0/700% 200% no-repeat}
.xpT.e1 .xm{filter:grayscale(1) brightness(.45) blur(2px)}.xpT.e0{background:#2a2219;border:.12em dashed rgba(226,191,106,.3);border-radius:.4em;cursor:default}
.xpT .xq{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:700 3em cMano,cursive;color:rgba(226,191,106,.35)}
.xpT b,.xpT em{position:relative;z-index:1;text-align:center;white-space:nowrap;text-shadow:0 0 .3em #000,0 0 .2em #000}.xpT b{font:400 .72em 'Special Elite',cMaq,monospace;color:#e6d9b6}
.xpT em{font:700 1.05em cMano,cursive;font-style:normal;color:#fff3d8;max-width:100%;overflow:hidden;text-overflow:ellipsis}.xpT i{position:relative;z-index:1;display:flex;gap:.25em;margin:.25em 0 .3em}
.xpT i u{width:.55em;height:.55em;border-radius:50%;background:rgba(0,0,0,.6);box-shadow:0 0 0 .08em #c9a24a}.xpT i u.on{background:#e0b030}.xpT.e4 i u.on{background:#d8402a}
.xpPie{flex:none;margin:0;text-align:center;font:400 .95em 'Special Elite',cMaq,monospace;color:#bfae86}
.xpV .xpC{font:400 1em 'Special Elite',cMaq,monospace;color:#d9c9a3}
.xpZona{position:relative;flex:1;min-height:0;overflow:hidden;touch-action:none;cursor:zoom-in}
.xpHoja{position:absolute;left:0;top:0;width:1752px;height:2336px;background-repeat:no-repeat;background-size:100% 200%;transform-origin:0 0;filter:drop-shadow(0 18px 30px rgba(0,0,0,.7))}
.xpHoja.vela{filter:grayscale(.8) brightness(.55) drop-shadow(0 18px 30px rgba(0,0,0,.7))}
.xpHoja>div{position:absolute;mix-blend-mode:multiply}
.xNum{left:140px;top:150px;font:400 40px 'Special Elite',cMaq,monospace;color:#3a2a18;letter-spacing:.12em;opacity:.8}
.xNom{left:135px;top:185px;font:700 112px/1 cMano,cursive;color:#22160b;transform:rotate(-1.5deg);white-space:nowrap}.xNom u{text-decoration:none;border-bottom:5px solid #22160b;padding-bottom:2px}
.xSel{right:170px;top:175px;font:400 46px 'Special Elite',cMaq,monospace;letter-spacing:.14em;color:#a3241a;border:6px double #a3241a;padding:14px 26px 8px;transform:rotate(-8deg);opacity:.72;animation:xSel .5s cubic-bezier(.2,1.6,.4,1) both}
@keyframes xSel{from{transform:rotate(-8deg) scale(2.2);opacity:0}}
.xT{font:400 64px/1.02 cMano,cursive;color:#2a1c10;opacity:.9;transform-origin:left top}.xT.gris{color:#4a3c2e;opacity:.75}.xT.rojo{color:#8e1d12;font-weight:700;opacity:.88}
.xAl{font:700 60px cMano,cursive;color:#8e1d12;opacity:.85;white-space:nowrap;text-align:right}.xLn{border-top:4px solid #8e1d12;opacity:.75}
.xpAy{flex:none;margin:.2em 0 0;text-align:center;font:400 .8em 'Special Elite',cMaq,monospace;color:#8a7d66}
.xpFl{position:absolute;top:50%;z-index:3;width:2.6em;height:4em;margin-top:-2em;font:700 2em cMano,cursive;color:#f0d9a0;background:rgba(0,0,0,.45);border:1px solid rgba(226,191,106,.35);border-radius:.3em;cursor:pointer}
.xpFl.l{left:.6em}.xpFl.r{right:.6em}.xpFl:disabled{opacity:.2}
#cArea{display:none}#cFlecha.modo-area #cArea{display:block}
#cArea circle{fill:var(--area-fill);stroke:var(--area-color);stroke-width:2.5;transition:fill .15s}#cArea .borde{fill:none;stroke-dasharray:9 6}
#camp #cMira{position:absolute;left:0;top:0;z-index:58;width:7.4em;height:7.4em;margin:-3.7em 0 0 -3.7em;pointer-events:none;filter:drop-shadow(0 .35em .5em rgba(0,0,0,.75));will-change:transform}
#camp #cMira .lente{position:absolute;inset:5.714%;border-radius:50%;overflow:hidden;background:#18231e}
#camp #cMira .esc{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform}
#camp #cMira svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
#camp #cMira .lec{position:absolute;left:50%;top:100%;transform:translateX(-50%);margin-top:.4em;white-space:nowrap;font:400 .8em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;color:#f4ebd4;background:rgba(20,13,8,.9);border:1px solid #6d6a55;border-radius:.3em;padding:.32em .7em .18em}
#camp #cMira.fijo .lec{border-color:#f4bb68;color:#ffe2ad}#camp #cMira .lec.arriba{top:auto;bottom:100%;margin:0 0 .4em}
#camp.mirando .cTab>.cZ{filter:brightness(.8)}
.cmira{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em #f4bb68,0 0 0 .5em #0d0a07,0 0 1.6em rgba(244,187,104,.9)!important;transform:scale(1.04)}
#cFlecha.modo-mira .segs,#cFlecha.modo-mira .cabeza,#cFlecha.modo-mira .anillo{display:none}
#cAban{display:none}#cFlecha.modo-esc #cAban{display:block}
#cAban path{fill:rgba(255,226,122,.17);stroke:#ffe27a;stroke-width:2.4;stroke-dasharray:9 6;stroke-linejoin:round}#cFlecha.on #cAban path{animation:cDash .8s linear infinite}#cAban path.w2{fill:rgba(255,226,122,.11)}
@keyframes cDash{to{stroke-dashoffset:-30}}
#cAban .placa{fill:rgba(20,13,8,.9);stroke:#ffe27a;stroke-width:1.3}#cAban text{fill:#fff4d8;font:400 14px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;text-anchor:middle}#cAban .tg text{font-size:20px;fill:#ffe9a8}
#cArea .placa{fill:rgba(20,13,8,.88);stroke:#c9a24a;stroke-width:1.2}#cArea text{fill:#fff4d8;font:400 14px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;text-anchor:middle;}
`;
document.head.appendChild(css);
const raiz=document.createElement('div');raiz.id='camp';document.body.appendChild(raiz);
// MODO LIGERO (16-dic): celulares y tabletas. Nada se anima sin parar: la niebla se queda quieta cuando no pasa nada y los brillos laten a saltos.
const LIG=(()=>{try{return location.search.includes('pesado')?false:location.search.includes('movil')||Math.min(screen.width,screen.height)<600||!!(window.matchMedia&&matchMedia('(pointer:coarse)').matches)}catch(e){return false}})();if(LIG)raiz.classList.add('lig');
const fx=document.createElement('div');fx.id='cFx';document.body.appendChild(fx);
const vz=document.createElement('div');vz.id='cVoz';document.body.appendChild(vz);   // el globo del héroe va en su propia capa: #cFx es solo para efectos
const fl=document.createElementNS('http://www.w3.org/2000/svg','svg');fl.id='cFlecha';
// la flecha original del juego: 16 chevrones sobre una curva, latón libre y rojo con anillos al fijar; más el círculo de daño en área
fl.innerHTML=`<defs><linearGradient id="cLaton" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3cf"/><stop offset=".45" stop-color="#e2bf6a"/><stop offset="1" stop-color="#8a5f1e"/></linearGradient><linearGradient id="cRojo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb199"/><stop offset=".45" stop-color="#f0402a"/><stop offset="1" stop-color="#7d1209"/></linearGradient><filter id="cBrillo" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><g id="cArea"><circle class="relleno"/><circle class="borde"/><path d="M-8 0H8M0 -8V8" stroke="#fff" opacity=".7"/><rect class="placa" rx="5"/><text></text></g><g id="cAban"><path class="w1"/><path class="w2"/><g class="tg"><rect class="placa" rx="5"/><text></text></g><g class="tg"><rect class="placa" rx="5"/><text></text></g><g class="tt"><rect class="placa" rx="5"/><text></text></g></g><g class="segs">${'<polygon points="-11,-12 3,0 -11,12 -5,0"/>'.repeat(16)}</g><g class="anillo"><circle r="52"/><circle r="40"/></g><g class="cabeza"><polygon points="30,0 -16,-22 -7,0 -16,22"/><polygon class="filo" points="30,0 -7,0 -16,-22"/></g><g id="cDano"><rect/><text><tspan></tspan><tspan class="m"></tspan></text></g>`;
document.body.appendChild(fl);
function medir(){const u=Math.min(innerWidth/66.7,innerHeight/37.5);raiz.style.setProperty('--u',u);raiz.style.setProperty('--sob',Math.max(0,innerHeight/u-37.5).toFixed(2));fx.style.setProperty('--u',u);vz.style.setProperty('--u',u);return u}
medir();

// ---------- efectos: todo vive en una capa aparte (#cFx) para que no se borre al repintar la mesa ----------
const elId=id=>raiz.querySelector(`[data-id="${id}"]`),centro=e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]};
const anim=(e,kf,o)=>(!e||turbo)?Promise.resolve():e.animate(kf,o).finished.catch(()=>{});
const pon=(cls,css2)=>{const d=document.createElement('div');d.className=cls;d.style.cssText=css2||'';fx.appendChild(d);return d};
function splat(donde,txt,cls,o){if(turbo||!donde)return;const p=typeof donde==='string'?(elId(donde)?centro(elId(donde)):null):donde;if(!p)return;const s=pon('sp '+(cls||''),`left:${p[0]}px;top:${p[1]}px${o&&o.tam?`;font-size:${o.tam}em`:''}`);s.innerHTML=`<span>${txt}</span>`;
 if(cls==='cura'&&FXK())parts(p[0],p[1],{n:9,ang:-1.5708,ab:.8,v:[4,9],g:-6,ms:[450,800],tam:[.2,.4],col:['#c8ffb0','#7fe36a','#fff'],rx:44,ry:44,dl:200,cls:'fl',fin:.5});
 const T0='translate(-50%,-50%) ';s.animate([{transform:T0+'scale(.2)',opacity:0},{transform:T0+'scale(1.3)',opacity:1,offset:.18},{transform:T0+'scale(1)',opacity:1,offset:.3},{transform:T0+'scale(1)',opacity:1,offset:.78},{transform:'translate(-50%,-95%) scale(.9)',opacity:0}],{duration:cls==='txt'?1100:850,easing:'ease-out'}).finished.then(()=>s.remove(),()=>s.remove())}
function sacude(id,fuerte){const k=fuerte?1.7:1;return anim(elId(id),[{transform:'translate(0,0)'},{transform:`translate(${-.35*k}em,.1em) rotate(${-2*k}deg)`},{transform:`translate(${.3*k}em,-.08em) rotate(${2*k}deg)`},{transform:`translate(${-.15*k}em,0)`},{transform:'translate(0,0)'}],{duration:260,composite:'add'})}
function destello(id,color){const e=elId(id);if(!e||turbo)return;const d=document.createElement('div');d.style.cssText=`position:absolute;inset:0;z-index:6;border-radius:inherit;background:${color||'#fff'};pointer-events:none`;e.appendChild(d);d.animate([{opacity:.8},{opacity:0}],{duration:300}).finished.then(()=>d.remove(),()=>d.remove())}
function tiembla(k,ang){if(QUIETO)return;const a=ang==null?Math.random()*6.283:ang,x=Math.cos(a)*.42*k,y=Math.sin(a)*.42*k;anim(raiz,[{transform:'translate(0,0)'},{transform:`translate(${x}em,${y}em)`},{transform:`translate(${-x*.7}em,${-y*.7}em)`},{transform:`translate(${x*.4}em,${y*.4}em)`},{transform:`translate(${-x*.2}em,${-y*.2}em)`},{transform:'translate(0,0)'}],{duration:200+80*Math.min(k,2.5),easing:'ease-out'})}
// cuerpo a cuerpo y zombis: la ficha embiste y se queda en el punto del golpe; al repintar regresa sola a su lugar
var FXM=null; // quién embistió y cuánto: al repintar regresa a su lugar con un movimiento
function regresa(){const m=FXM;FXM=null;if(!m||turbo||performance.now()-m.t>1600)return;const e=elId(m.id);if(!e)return;e.style.zIndex=50;e.animate([{transform:`translate(${m.dx}px,${m.dy}px) scale(1.12)`},{transform:'translate(0,0) scale(1)'}],{duration:240,delay:70,fill:'backwards',easing:'cubic-bezier(.2,.8,.3,1)'}).finished.then(()=>{e.style.zIndex=''},()=>{})}
async function embiste(de,a){const A=elId(de),B=elId(a);if(!A||!B||turbo)return;const [ax,ay]=centro(A),[bx,by]=centro(B),dx=(bx-ax)*.62,dy=(by-ay)*.62;A.style.zIndex=50;FXM={id:de,dx,dy,t:performance.now()};
 await anim(A,[{transform:'translate(0,0) scale(1)'},{transform:`translate(${-dx*.1}px,${-dy*.1}px) scale(1.06)`,offset:.38},{transform:`translate(${dx}px,${dy}px) scale(1.12)`}],{duration:240,easing:'cubic-bezier(.55,0,.9,.45)',fill:'forwards'})}
// armas de fuego: retroceso, fogonazo y trazadora
async function disparo(de,a,veces){const A=elId(de),B=elId(a);if(!A||!B||turbo)return;const [ax,ay]=centro(A),[bx,by]=centro(B),L=Math.hypot(bx-ax,by-ay),g=Math.atan2(by-ay,bx-ax);
 anim(A,[{transform:'translate(0,0)'},{transform:`translate(${-Math.cos(g)*.55}em,${-Math.sin(g)*.55}em)`,offset:.25},{transform:'translate(0,0)'}],{duration:200,composite:'add'});
 const f=pon('onda',`left:${ax+Math.cos(g)*20}px;top:${ay+Math.sin(g)*20}px;width:2.4em;height:2.4em;background:radial-gradient(#fff,#ffd23a 45%,transparent 70%)`);f.animate([{opacity:1,transform:'translate(-50%,-50%) scale(.4)'},{opacity:0,transform:'translate(-50%,-50%) scale(1.3)'}],{duration:150}).finished.then(()=>f.remove(),()=>f.remove());
 const t=pon('trz',`left:${ax}px;top:${ay}px;width:${L}px;transform:rotate(${g}rad)`);
 await t.animate([{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0 0 0)',offset:.55},{clipPath:'inset(0 0 0 88%)',opacity:0}],{duration:150}).finished.catch(()=>{});t.remove()}
// armas de área: algo vuela hasta la agrupación y estalla una onda del color del daño
const COLOR={expl:['#ffd23a','rgba(255,170,40,.55)'],fuego:['#ff8a2a','rgba(255,110,20,.6)'],bala:['#fff3b0','rgba(255,230,150,.35)']};
async function estalla(de,zs,tipo){const A=elId(de),E=zs.map(z=>elId(z.id)).filter(Boolean);if(!A||!E.length||turbo)return;const [ax,ay]=centro(A),cs=E.map(centro),bx=cs.reduce((s,c)=>s+c[0],0)/cs.length,by=cs.reduce((s,c)=>s+c[1],0)/cs.length,u=medir(),col=COLOR[tipo]||COLOR.bala;
 if(tipo==='bala'){for(const z of zs){disparo(de,z.id);await espera(70)}return void await espera(90)}
 const b=pon('bala',`left:0;top:0;${tipo==='fuego'?'background:radial-gradient(#fff,#ff9a2a 45%,#a8320a);width:1.5em;height:1.5em':''}`),alto=tipo==='expl'?-6*u:-1.5*u;
 await b.animate([{transform:`translate(${ax}px,${ay}px)`},{transform:`translate(${(ax+bx)/2}px,${(ay+by)/2+alto}px) scale(1.25)`},{transform:`translate(${bx}px,${by}px)`}],{duration:tipo==='expl'?360:240,easing:'linear'}).finished.catch(()=>{});b.remove();
 const R=Math.max(7*u,...cs.map(c=>Math.hypot(c[0]-bx,c[1]-by)+5*u))*2,o=pon('onda',`left:${bx}px;top:${by}px;width:${R}px;height:${R}px;background:radial-gradient(circle,${col[1]},transparent 68%);border:.35em solid ${col[0]}`);
 o.animate([{transform:'translate(-50%,-50%) scale(.15)',opacity:1},{transform:'translate(-50%,-50%) scale(1)',opacity:.9,offset:.55},{transform:'translate(-50%,-50%) scale(1.12)',opacity:0}],{duration:tipo==='fuego'?620:440,easing:'ease-out'}).finished.then(()=>o.remove(),()=>o.remove());
 if(tipo==='expl')tiembla(1.4);await espera(140)}
function onda(id,color){const e=elId(id);if(!e||turbo)return;const [x,y]=centro(e),o=pon('onda',`left:${x}px;top:${y}px;width:16em;height:16em;border:.3em solid ${color};background:radial-gradient(circle,${color}55,transparent 65%)`);o.animate([{transform:'translate(-50%,-50%) scale(.1)',opacity:1},{transform:'translate(-50%,-50%) scale(1)',opacity:0}],{duration:520,easing:'ease-out'}).finished.then(()=>o.remove(),()=>o.remove())}
async function banner(t,cls,corto){if(turbo)return;const b=pon('ban '+(cls||''));b.textContent=t;const d=corto?780:1150;
 b.animate([{transform:'scaleX(.2)',opacity:0},{transform:'scaleX(1)',opacity:1,offset:.16},{transform:'scaleX(1)',opacity:1,offset:.8},{transform:'scaleX(1.06)',opacity:0}],{duration:d,easing:'ease-out'}).finished.then(()=>b.remove(),()=>b.remove());await espera(d*.62)}
// una carta sale de la mano y vuela a donde hace efecto
function vuela(i,destino){if(turbo)return;const e=raiz.querySelector(`.ct[data-i="${i}"]`);if(!e)return;const r=e.getBoundingClientRect(),g=e.cloneNode(true),d=destino&&elId(destino)?centro(elId(destino)):[innerWidth/2,innerHeight*.42];
 g.className='ct';g.removeAttribute('data-id');g.style.cssText=`position:absolute;left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px;margin:0;transform:none;--k:${r.width/500};transition:none`;fx.appendChild(g);
 g.animate([{transform:'translate(0,0) scale(1)',opacity:1},{transform:`translate(${(d[0]-r.left-r.width/2)*.55}px,${(d[1]-r.top-r.height/2)*.55-20}px) scale(1.25)`,opacity:1,offset:.45},{transform:`translate(${d[0]-r.left-r.width/2}px,${d[1]-r.top-r.height/2}px) scale(.25)`,opacity:0}],{duration:420,easing:'cubic-bezier(.3,.7,.3,1)'}).finished.then(()=>g.remove(),()=>g.remove())}

// ============================================================================
// v0.10 · PESO DE COMBATE (14-dic-2026). Cada arma suena y pega distinto, y la fuerza del efecto sale
// del daño: un golpe chico es rápido y ligero; uno grande detiene la mesa un instante, empuja y sacude.
// Todo es adorno: ninguna regla cambia y en turbo no corre nada. Perilla T.fx (0 = efectos de antes).
// Los sonidos ya existían en sfx/ (los grabó Raúl para el juego principal): aquí solo se usan.
// ============================================================================
const QUIETO=(()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){return false}})();
const FXK=()=>turbo?0:(T.fx==null?1:T.fx);
const sfxS=(n,rate)=>{if(turbo||!n)return null;try{return H.sfx(n,null,rate)}catch(e){return null}};
const SON_CL={antitanque:'arma-antitanque',rastreador:'arma-kar98k',subfusilero:'arma-thompson',bar:'arma-bar',pesada:'arma-mg42',telefonista:'arma-luger',guia:'arma-carabina',practicante:'arma-colt',capellan:'arma-revolver',senalero:'arma-colt',tirador:'arma-springfield',escopetero:'arma-escopeta',ametrallador:'arma-browning',granadero:'arma-granada',lanzallamas:'arma-lanzallamas',zapador:'arma-hacha',camillero:'arma-colt'};
const SON_HE={fusilero:'arma-garand',medico:'arma-colt',demoliciones:'arma-escopeta',francotirador:'arma-springfield'},PERFIL_HE={fusilero:'fusil',medico:'pistola',demoliciones:'escopeta',francotirador:'franco'},PERFIL_CL={senalero:'pistola',tirador:'franco',escopetero:'escopeta',zapador:'pala',camillero:'pistola'};
// ---------- FAMILIAS Y TIPOS (16-dic, punto 1 de «Familias al máximo») ----------
// Cada clase de antes es una FAMILIA con 3 tipos: el de siempre y dos nuevos. Las sinergias, las cartas, las pasivas de rango, los obstáculos y el tope
// por familia van por FAMILIA; el arma y el truco son de cada TIPO. Con T.tipos apagado los reclutas siguen saliendo solo del tipo base.
const TIPOS_DE={tirador:['antitanque','rastreador'],granadero:['bazuquero','mortero'],lanzallamas:['incendiario','cremador'],escopetero:['subfusilero','trinchero'],ametrallador:['bar','pesada'],zapador:['minador','parapetero'],camillero:['practicante','capellan'],senalero:['telefonista','guia']};
const FUERA={practicante:1,incendiario:1,subfusilero:1,telefonista:1,guia:1};
const FAM={};Object.keys(TIPOS_DE).forEach(f=>{FAM[f]=f;TIPOS_DE[f].forEach(c=>{FAM[c]=f})});
const famDe=cl=>FAM[cl]||cl;
const FAM_N={tirador:['Tiradores','Marksmen'],granadero:['Granaderos','Grenadiers'],lanzallamas:['Lanzallamas','Flamethrowers'],escopetero:['Escopeteros','Shotgunners'],ametrallador:['Ametralladores','Machine gunners'],zapador:['Zapadores','Sappers'],camillero:['Sanitarios','Medics'],senalero:['Señaleros','Signalmen']};
Object.assign(CL,{
 antitanque:{n:['Antitanque','Anti-tank rifleman'],img:'s-tirador.jpg',d:5,tipo:'bala',mun:15,perf:1,x:['<b>Rifle pesado:</b> 5 de bala a uno (15), <b>perforante</b>: ignora el blindaje, la puerta del Portero y la escafandra del Buzo.','<b>Heavy rifle:</b> 5 bullet to one (15), <b>piercing</b>: it ignores armor, the Doorman\'s door and the Diver\'s suit.']},
 rastreador:{n:['Rastreador','Tracker'],img:'s-tirador.jpg',d:3,tipo:'bala',mun:10,sinR:1,x:['<b>Carabina:</b> 3 de bala a uno (10). El zombi al que le dispara <b>pierde su reacción</b> hasta que pase su turno: el Perro no olfatea, el Portador no suelta nada, el Tanquista no renace, el Reflector no alumbra.','<b>Carbine:</b> 3 bullet to one (10). The zombie he shoots <b>loses its reaction</b> until its turn is over: the Dog cannot sniff, the Carrier spawns nothing, the Tanker does not rise, the Searchlight goes dark.']},
 bazuquero:{n:['Bazuquero','Bazooka man'],img:'s-granadero.jpg',d:8,tipo:'expl',mun:20,salp:2,rec:1,x:['<b>Bazuca:</b> 8 de explosión a uno y 2 al resto de su agrupación (20). Después de disparar <b>recarga una ronda</b>.','<b>Bazooka:</b> 8 blast to one and 2 to the rest of its cluster (20). After firing he <b>reloads for a round</b>.']},
 mortero:{n:['Mortero','Mortarman'],img:'s-granadero.jpg',d:3,tipo:'expl',mun:10,area:1,difer:1,x:['<b>Solo desde atrás.</b> 3 de explosión a toda una agrupación (10). La granada <b>cae al empezar tu siguiente turno</b>, sobre la agrupación donde esté el zombi que marcaste.','<b>Rear only.</b> 3 blast to a whole cluster (10). The round <b>lands at the start of your next turn</b>, on the cluster of the zombie you marked.']},
 incendiario:{n:['Incendiario','Firebomber'],img:'s-lanzallamas.jpg',d:1,tipo:'fuego',mun:0,area:1,gran:3,x:['<b>Botellas:</b> 1 de fuego a toda una agrupación y la deja <b>ardiendo</b> 2 rondas. <b>También desde atrás.</b> Lleva 3 por pelea; después, pistola: 2 de bala (10).','<b>Firebombs:</b> 1 fire to a whole cluster and leaves it <b>burning</b> for 2 rounds. <b>From the rear too.</b> Carries 3 per fight; then pistol: 2 bullet (10).']},
 cremador:{n:['Cremador','Cremator'],img:'s-lanzallamas.jpg',d:4,tipo:'fuego',mun:20,arde:3,salta:1,x:['4 de fuego a uno y lo deja <b>ardiendo 3 rondas</b> (20). Si muere ardiendo, <b>el fuego salta al siguiente</b> de su agrupación. Con él en pie, lo que muere ardiendo no se vuelve a levantar. <b>Solo ataca desde el frente.</b>','4 fire to one and leaves it <b>burning for 3 rounds</b> (20). If it dies burning, <b>the fire jumps to the next</b> in its cluster. While he stands, what dies burning does not rise again. <b>Front row only.</b>']},
 subfusilero:{n:['Subfusilero','Submachine gunner'],img:'s-escopetero.jpg',d:3,tipo:'bala',mun:10,dos:1,x:['<b>Dos ráfagas</b> de 3 de bala (10): las dos al mismo zombi, o <b>apunta entre dos</b> de la misma agrupación y le toca una a cada uno. <b>Solo ataca desde el frente.</b>','<b>Two bursts</b> of 3 bullet (10): both on the same zombie, or <b>aim between two</b> of the same cluster for one each. <b>Front row only.</b>']},
 trinchero:{n:['Trinchero','Trench raider'],img:'s-escopetero.jpg',d:4,tipo:'filo',mun:0,sang:1,x:['<b>Cuchillo de trinchera:</b> 4 de filo, sin munición y sin ruido. El zombi que sobrevive queda <b>sangrando</b>: pierde 2 por ronda, 2 rondas. <b>Solo ataca desde el frente.</b>','<b>Trench knife:</b> 4 blade, no ammo, no noise. A zombie that survives is left <b>bleeding</b>: it loses 2 per round for 2 rounds. <b>Front row only.</b>']},
 bar:{n:['BAR','BAR gunner'],img:'s-ametrallador.jpg',d:3,tipo:'bala',mun:10,calla:1,x:['3 de bala a uno (10) y lo <b>suprime fuerte</b>: pega 2 menos y <b>no usa su ataque especial</b> hasta que pase su turno. A los jefes y élites solo les baja el golpe.','3 bullet to one (10) and <b>pins it hard</b>: it hits 2 less and <b>cannot use its special attack</b> until its turn is over. Bosses and elites only hit softer.']},
 pesada:{n:['Ametralladora pesada','Heavy machine gunner'],img:'s-ametrallador.jpg',d:4,tipo:'bala',mun:20,area:1,supr:1,monta:1,x:['<b>Solo desde atrás.</b> La ronda que entra o se mueve <b>no dispara</b>: la está emplazando. Después, 4 de bala a toda una agrupación (20) y los que hiere pegan 1 menos.','<b>Rear only.</b> The round he enters or moves he <b>does not fire</b>: he is setting it up. After that, 4 bullet to a whole cluster (20) and those he hits deal 1 less.']},
 minador:{n:['Minador','Miner'],img:'s-zapador.jpg',d:3,tipo:'filo',mun:0,minas:1,x:['Cada ronda <b>pone una mina</b> delante de un soldado del frente: el primer zombi que lo ataque recibe 5. Pala: 3 de filo, sin munición. <b>Solo ataca desde el frente.</b>','Every round he <b>lays a mine</b> in front of a front-row soldier: the first zombie to attack him takes 5. Shovel: 3 blade, no ammo. <b>Front row only.</b>']},
 parapetero:{n:['Parapetero','Shield bearer'],img:'s-zapador.jpg',d:2,tipo:'filo',mun:0,fijo:2,cubre:1,x:['<b>Escudo de trinchera: Blindaje 2.</b> Cubre a un vecino: los golpes que iban para él <b>le pegan al Parapetero</b>. Toca CUBRIR para cambiar de vecino. Golpe de escudo: 2 de filo. <b>Solo ataca desde el frente.</b>','<b>Trench shield: Armor 2.</b> He covers a neighbor: hits meant for him <b>land on the Shield bearer</b>. Tap COVER to switch neighbor. Shield bash: 2 blade. <b>Front row only.</b>']},
 practicante:{n:['Practicante','Field medic'],img:'s-camillero.jpg',d:2,tipo:'bala',cura:2,mun:10,sinCruz:1,x:['Su orden <b>cura 2</b> a un compañero o a ti, o dispara su pistola: 2 de bala (10). Al levantar a un <b>herido de gravedad no le cuenta la cruz</b>.','His order <b>heals 2</b> on a comrade or on you, or he fires his pistol: 2 bullet (10). When he gets a <b>gravely wounded man up, the cross does not count</b>.']},
 capellan:{n:['Capellán','Chaplain'],img:'s-camillero.jpg',d:2,tipo:'bala',cura:2,mun:10,nombra:1,x:['Su orden <b>cura 2</b>, le <b>devuelve el nombre a un «Pancho»</b> y le quita el sangrado y el ácido <b>a toda su fila</b>. O dispara su pistola: 2 de bala (10).','His order <b>heals 2</b>, <b>gives a "Pancho" his name back</b> and clears bleeding and acid <b>from his whole row</b>. Or he fires his pistol: 2 bullet (10).']},
 telefonista:{n:['Telefonista','Field telephonist'],img:'s-radio.jpg',d:2,tipo:'bala',mun:10,linea:2,x:['Su orden: <b>robas 2 cartas</b>. Con él en la mesa <b>nadie te encarece ni te roba órdenes</b>: ni La Interferencia, ni el Usurero, ni el Emboscador, ni El Trapero. Pistola: 2 de bala (10).','His order: <b>you draw 2 cards</b>. With him on the table <b>nobody taxes or steals your orders</b>: not the Interference, the Usurer, the Ambusher or the Rag Man. Pistol: 2 bullet (10).']},
 guia:{n:['Guía','Guide'],img:'s-radio.jpg',d:2,tipo:'bala',mun:10,guia:2,x:['Su orden: <b>mueves a dos soldados gratis</b> y los que se mueven hacen <b>1 más de daño</b> esa ronda. Pistola: 2 de bala (10).','His order: <b>you move two soldiers for free</b> and those who move deal <b>1 more damage</b> that round. Pistol: 2 bullet (10).']}});
const SOLO_ATRAS={mortero:1,pesada:1},FX_AREA={mortero:'granadero',incendiario:'molotov',pesada:'ametrallador'};
// reacciones que anula el Rastreador y ataques especiales que calla el BAR
const REAC_K=['olf','vol','fenix','luz','bend'],ESP_K=['carga','madre','usura','jam','roba','corta','botas','embos','medico','aulla','oficial','sangra','acido','perf','brecha','infil'];
Object.assign(CORTO,{cremador:1,subfusilero:1,trinchero:1,minador:1,parapetero:1});
Object.assign(ATRAS,{antitanque:1,rastreador:1,bazuquero:1,mortero:1,incendiario:1,pesada:1,practicante:1,capellan:1,telefonista:1,guia:1});
Object.assign(UN_GOLPE,{antitanque:1,rastreador:1,bazuquero:1,cremador:1,trinchero:1,bar:1,minador:1,parapetero:1,telefonista:1,guia:1});
Object.keys(FAM).forEach(c=>{if(!PRF[c])PRF[c]=PRF[FAM[c]]});
Object.assign(SON_CL,{antitanque:'arma-springfield',rastreador:'arma-garand',subfusilero:'arma-browning',trinchero:'arma-bayoneta',bar:'arma-browning',minador:'arma-hacha',parapetero:'arma-hacha',practicante:'arma-colt',capellan:'arma-colt',telefonista:'arma-colt',guia:'arma-colt'});
Object.assign(PERFIL_CL,{antitanque:'franco',rastreador:'fusil',subfusilero:'fusil',trinchero:'filo',bar:'fusil',minador:'pala',parapetero:'pala',practicante:'pistola',capellan:'pistola',telefonista:'pistola',guia:'pistola'});
const ARMT={antitanque:['rifle antitanque','anti-tank rifle'],rastreador:['carabina','carbine'],bazuquero:['bazuca','bazooka'],mortero:['mortero','mortar'],incendiario:['botella','firebomb'],cremador:['lanzallamas','flamethrower'],subfusilero:['ráfaga','burst'],trinchero:['cuchillo de trinchera','trench knife'],bar:['BAR','BAR'],pesada:['ametralladora pesada','heavy machine gun'],minador:['pala','shovel'],parapetero:['escudo','shield'],practicante:['pistola','pistol'],capellan:['pistola','pistol'],telefonista:['pistola','pistol'],guia:['pistola','pistol']};
// pasivas de rango de la familia que a ese tipo no le sirven: no le salen en el sorteo ni con el Cirujano
const PR_NO={incendiario:['tanque'],trinchero:['cartucho'],bar:['barrido','caliente'],telefonista:['bengala2'],guia:['bengala2']};
const prVale=(cl,k)=>!(PR_NO[cl]||[]).includes(k);
{const M=['metralla',['Metralla','Shrapnel']],MF=['morfina',['Morfina','Morphine'],['Una vez por pelea, un soldado que iba a caer se queda en 1.','Once per fight, a soldier about to fall stays at 1.']],MN=['manos',['Manos firmes','Steady hands'],['Cura 4 en vez de 2.','Heals 4 instead of 2.']],
  MK=['marcar',['Marcar','Mark'],['Su disparo marca al zombi: el siguiente ataque que reciba hace +3.','His shot marks the zombie: the next attack on it deals +3.']],MU=['muro',['Muro','Wall'],['Frena a 3 zombis de su agrupación en vez de 2.','He holds 3 zombies of his cluster instead of 2.']],
  QR=['quemarropa',['A quemarropa','Point blank'],['+2 de daño contra la agrupación de su sector.','+2 damage against the cluster of his sector.']];
 Object.assign(PASIVAS_C,{antitanque:PASIVAS_C.tirador,rastreador:PASIVAS_C.tirador,
  bazuquero:[M.concat([['Si su cohete mata a uno, los demás de la agrupación reciben 2 más.','If his rocket kills one, the rest of the cluster take 2 more.']]),['segundo',['Segundo cohete','Second rocket'],['Una vez por pelea no necesita recargar.','Once per fight he does not need to reload.']]],
  mortero:[M.concat([['Si su granada mata a uno, los demás de la agrupación reciben 2 más.','If his round kills one, the rest of the cluster take 2 more.']]),['espoleta',['Espoleta corta','Short fuze'],['Su granada cae al terminar tu turno, antes de que ataquen.','His round lands when your turn ends, before they attack.']]],
  incendiario:[['tierra',['Tierra quemada','Scorched earth'],['Lo que quema arde 3 rondas.','What he burns keeps burning for 3 rounds.']],['caja',['Caja de botellas','Crate of bottles'],['Lleva 4 botellas por pelea.','Carries 4 firebombs per fight.']]],
  cremador:[['tierra',['Tierra quemada','Scorched earth'],['Lo que quema arde 4 rondas.','What he burns keeps burning for 4 rounds.']],['boquilla',['Boquilla larga','Long nozzle'],['También ataca desde atrás.','He can also attack from the rear.']]],
  subfusilero:[QR,['corredera',['Cargador largo','Long magazine'],['Si mata, dispara otra vez gratis. Una vez por ronda.','If he kills, he fires again for free. Once per round.']]],
  trinchero:[QR,['corredera',['Mano rápida','Quick hand'],['Si mata, ataca otra vez gratis. Una vez por ronda.','If he kills, he strikes again for free. Once per round.']]],
  bar:[['cinta',['Fuego de apoyo','Support fire'],['Al que hiere le baja 3 de ataque en vez de 2.','The one he hits deals 3 less instead of 2.']],['rafaga',['Tiro a tiro','Single shots'],['Gasta 5 de munición en vez de 10.','Uses 5 ammo instead of 10.']]],
  pesada:PASIVAS_C.ametrallador,
  minador:[['dosminas',['Dos minas','Two mines'],['Pone 2 minas por ronda.','Lays 2 mines per round.']],MU],
  parapetero:[['mina',['Mina','Mine'],['Al entrar deja una mina: el primer zombi que lo ataque recibe 5.','On entry he lays a mine: the first zombie to attack him takes 5.']],MU],
  practicante:[MF,MN],capellan:[MF,MN],
  telefonista:[MK,['centralita',['Centralita','Switchboard'],['Su orden roba 3 cartas en vez de 2.','His order draws 3 cards instead of 2.']]],
  guia:[MK,['silbato',['Silbato largo','Long whistle'],['Los que mueve hacen 2 más en vez de 1.','Those he moves deal 2 more instead of 1.']]]})}
// lo que cada tipo nuevo le agrega a «conviene llevar» (solo con T.tipos)
const CONV_MAS={acor:['antitanque','bazuquero','mortero','trinchero'],puerta:['antitanque','mortero','trinchero'],enj:['mortero','incendiario','pesada'],cad:['subfusilero','mortero','pesada'],dinam:['bar','pesada'],tope:['antitanque','subfusilero','cremador','trinchero'],luz:['rastreador'],bend:['rastreador','antitanque'],jam:['telefonista','bar'],oficial:['bar','antitanque'],entierra:['cremador','bazuquero'],ciego:['trinchero','minador']};if(T.recorte)Object.keys(CONV_MAS).forEach(k=>{CONV_MAS[k]=CONV_MAS[k].filter(c=>!FUERA[c])});

// ---------- FRENTE Y FONDO · EN ALTO (16-dic, paso 2 de «Familias al máximo») ----------
// La horda se forma como tu pelotón: al FONDO van los que pegan de lejos o mandan. Mientras quede vivo alguien del frente de su agrupación,
// al fondo solo llegan los tres Tiradores, el Mortero, el Bazuquero, la Ametralladora pesada y tus rifles (Garand, Springfield, Bazuca).
// Si cae todo el frente, el fondo queda expuesto y cualquiera le pega. La bengala jala al frente. EN ALTO: 2 menos de cada bala que no perfore;
// la explosión entra completa y el Bazuquero lo tumba al frente. Perillas T.fondo y T.alto (0 con ?prueba).
// Medido con el bot (16-dic): a lo más 1 al fondo por agrupación (2 si son 5 o más), y el del fondo que MANDA no pega mientras tenga frente;
// el que dispara de lejos (dist) sí. Sin esos dos frenos el bot bajaba de ~58% a 30%.
const FONDO_K=['dist','oficial','chill','bend','jam','medico','aulla','luz','madre','usura'],ALTO_K=['luz','dist'],CARTA_LARGA={garand:1,springfield:1,bazuca:1},CARTA_CORTA={cuchillo:1};
['tirador','antitanque','rastreador','mortero','bazuquero','pesada'].forEach(c=>{CL[c].largo=1});
const JO_Z={};Object.values(JO).forEach(o=>{JO_Z[o.z]=1});
const alFondo=z=>trasBarr(z)||dmLejos(z)||!!T.fondo&&!!z&&!!z.fondo&&z.hp>0&&!(z.prov>0)&&(grupoDe(z)||[]).some(x=>x!==z&&x.hp>0&&!x.fondo);
const llega=(u,z)=>(!z||(!z.ocu&&!trasBarr(z)))&&(!alFondo(z)||(!!u&&!u.pancho&&!!CL[u.cl].largo));
const FONDO_TX=()=>D('Está al fondo: no le llegas. Tumba primero a los de enfrente, o usa un Tirador, el Mortero, el Bazuquero, la Ametralladora pesada o tu rifle.','It is in the rear: you cannot reach it. Take down the front first, or use a Marksman, the Mortar, the Bazooka, the Heavy machine gun or your rifle.');
// ---------- ENEMIGOS NUEVOS (paso 3, 16-dic): 10 que piden a los tipos que nadie pedía ----------
// Doc «Familias al máximo», sección «Enemigos nuevos». Sin arte todavía: pictograma, como los del bestiario. Perilla T.bestia3 (0 con ?prueba).
// Francotirador infectado (oculto al fondo), El Obús (marca un puesto), La Barricada (tapa a su agrupación), El Devuelto (se levanta),
// La Marea (una sola ficha de 8 cuerpos), La Procesión (Penitentes, uno por ronda por la misma columna), El Carnicero (élite: Herida),
// El Susurrador (el soldado golpea a su vecino), La Sirena (saca a un soldado de su puesto) y El Pánico (élite: revuelve la formación).
Object.assign(T,{bestia3:location.search.includes('prueba')?0:1,francoR:4,obusD:6,obusCada:2,obusTiros:3,devVeces:2,devRondas:2,mareaN:8,mareaMas:2,mareaHasta:5,mareaAtq:4,procN:6,heridaHp:2,b3Elite:.4});
Object.assign(PIC_D,{
 franco:'<circle cx="150" cy="210" r="74"/><path d="M150 112v60M150 248v60M52 210h60M188 210h60"/><circle cx="150" cy="210" r="10"/>',
 obus:'<path d="M82 300l44-150 48 0 44 150z"/><path d="M126 150q24-52 48 0"/><path d="M60 300h180M150 96v-22M118 104l-10-18M182 104l10-18"/>',
 barricada:'<path d="M54 300h192v-46H54zM78 254h144v-44H78zM104 210h92v-42h-92z"/><path d="M118 254v46M182 254v46M150 210v44M150 168v-24"/>',
 devuelto:'<path d="M70 304h160"/><path d="M108 304v-96q0-52 42-52t42 52v96"/><path d="M150 186v52M130 206h40"/><path d="M96 150l-20-22M204 150l20-22M150 132v-30"/>',
 marea:'<path d="M40 250q28-34 56 0t56 0 56 0 52 0M40 292q28-34 56 0t56 0 56 0 52 0"/><circle cx="96" cy="188" r="14"/><circle cx="150" cy="172" r="14"/><circle cx="204" cy="188" r="14"/>',
 penitente:'<path d="M150 96l-44 92v116h88V188z"/><path d="M134 176h10M158 176h10"/><path d="M226 120v184M206 150h40"/>',
 carnicero:'<path d="M96 108h92q26 0 26 30v74H96z"/><path d="M118 212v96h28v-96"/><circle cx="172" cy="134" r="8"/>',
 susurrador:'<circle cx="112" cy="170" r="34"/><path d="M112 204v100M78 240h68"/><path d="M176 150q20 20 0 40M200 132q36 38 0 76M224 114q52 56 0 112" opacity=".8"/>',
 sirena:'<path d="M96 300h108M118 300l14-122h36l14 122"/><path d="M120 178h60v-30q-30-26-60 0z"/><path d="M82 128q-22 26 0 52M218 128q22 26 0 52M60 108q-38 46 0 92M240 108q38 46 0 92"/>',
 panico:'<circle cx="150" cy="160" r="52"/><circle cx="130" cy="150" r="9"/><circle cx="170" cy="150" r="9"/><ellipse cx="150" cy="186" rx="12" ry="16"/><path d="M82 248l-34 50M218 248l34 50M150 228v82M110 300l-22-26M190 300l22-26"/>'});
Object.assign(Z_EXTRA,{
 'Francotirador infectado':{n:'Francotirador infectado',en:'Infected sniper',vida:6,atq:3,img:artArch('z-francotirador')},
 'El Obús':{n:'El Obús',en:'The Howitzer',vida:10,atq:0,img:artArch('z-obus')},
 'La Barricada':{n:'La Barricada',en:'The Barricade',vida:14,atq:0,img:artArch('z-barricada')},
 'El Devuelto':{n:'El Devuelto',en:'The Returned',vida:8,atq:2,img:artArch('z-devuelto')},
 'La Marea':{n:'La Marea',en:'The Tide',vida:16,atq:4,img:artArch('z-marea')},
 'Penitente':{n:'Penitente',en:'Penitent',vida:5,atq:2,img:artArch('z-penitente')},
 'El Carnicero':{n:'El Carnicero',en:'The Butcher',vida:20,atq:4,elite:1,img:artArch('z-carnicero')},
 'El Susurrador':{n:'El Susurrador',en:'The Whisperer',vida:9,atq:0,img:artArch('z-susurrador')},
 'La Sirena':{n:'La Sirena',en:'The Siren',vida:8,atq:0,img:artArch('z-sirena')},
 'El Pánico':{n:'El Pánico',en:'The Panic',vida:25,atq:6,elite:1,img:artArch('z-panico')}});
Z_EXTRA['La Procesión']=Z_EXTRA['Penitente'];   // en el pozo sale como «La Procesión»; en la mesa son Penitentes
Object.assign(ZC,{
 'Francotirador infectado':{franco:1,dist:1,x:['<b>Oculto, al fondo:</b> cada ronda le dispara a un soldado de atrás y <b>no se le puede apuntar</b> hasta que alguien lo ubique: un Rastreador en la mesa, una bengala, o él solo a su 4.ª ronda.','<b>Hidden, in the rear:</b> each round it shoots a rear soldier and <b>cannot be targeted</b> until someone spots it: a Tracker on the table, a flare, or by itself on its 4th round.']},
 'El Obús':{obus:1,nopega:1,x:['<b>Una cuadrilla muerta con su mortero.</b> Cada 2 rondas <b>marca un puesto</b>: al final de esa ronda caen <b>6</b> ahí. Mueve al soldado o túmbalo antes. Trae 3 tiros.','<b>A dead crew and its mortar.</b> Every 2 rounds it <b>marks a post</b>: at the end of that round <b>6</b> falls there. Move the soldier or bring it down first. It carries 3 shells.']},
 'La Barricada':{barr:1,nopega:1,x:['<b>Un muro de cuerpos.</b> Mientras esté en pie <b>no se le puede pegar a los de su agrupación</b>. La bala le hace 1; el fuego y el filo, la mitad; la explosión, completa.','<b>A wall of bodies.</b> While it stands <b>the rest of its cluster cannot be hit</b>. Bullets deal 1 to it; fire and blades, half; blasts, full.']},
 'El Devuelto':{devuelto:1,x:['<b>Se levanta:</b> 2 rondas después de morir vuelve con media vida, hasta 2 veces. <b>Lo que muere por fuego no se levanta.</b>','<b>It rises:</b> 2 rounds after dying it returns at half health, up to twice. <b>What dies by fire stays dead.</b>']},
 'La Marea':{marea:1,x:['<b>8 Ahogados en una sola ficha</b> (2 de vida cada uno). Un golpe a uno solo se lleva 1; <b>el fuego, las explosiones y las ráfagas se los llevan a todos</b>. Cada ronda llegan 2 más.','<b>8 Drowned in one card</b> (2 health each). A hit on one takes 1; <b>fire, blasts and bursts take them all</b>. 2 more arrive each round.']},
 'Penitente':{proc:1,x:['<b>La Procesión:</b> entra uno por ronda durante 6 rondas, <b>siempre por la misma columna</b>. Si ahí no hay nadie, te pegan a ti. Mina, suelo ardiendo o un buen escudo en ese puesto.','<b>The Procession:</b> one enters per round for 6 rounds, <b>always down the same column</b>. If nobody stands there, they hit you. A mine, burning ground or a good shield on that post.']},
 'El Carnicero':{herida:1,x:['<b>Élite.</b> Si su golpe hace daño deja una <b>Herida</b>: 2 menos de vida máxima. Se cierra al cambiar de mapa o con el Cirujano en el búnker. Con un Practicante en la mesa no deja secuela.','<b>Elite.</b> If its blow deals damage it leaves a <b>Wound</b>: 2 less max health. It closes when the map changes or with the Surgeon in the bunker. With an Aidman on the table it leaves no mark.']},
 'El Susurrador':{susurra:1,nopega:1,x:['<b>No pega.</b> Cada ronda le habla al oído a un soldado; a la segunda vez, <b>ese soldado golpea a su vecino</b>. Con un Capellán en la mesa nadie lo escucha. Curar al soldado le quita el susurro.','<b>It does not hit.</b> Each round it whispers to a soldier; the second time, <b>that soldier strikes his neighbor</b>. With a Chaplain on the table nobody listens. Healing the soldier clears the whisper.']},
 'La Sirena':{sirena:1,nopega:1,x:['<b>No pega.</b> Marca a un soldado y a la ronda siguiente <b>lo saca de su puesto</b>. No mueve al Zapador ni a quien tenga «Nervios de acero».','<b>It does not hit.</b> It marks a soldier and next round <b>drives him off his post</b>. It cannot move the Sapper or anyone with "Nerves of steel".']},
 'El Pánico':{panico:1,x:['<b>Élite.</b> En cuanto sale <b>revuelve tu formación</b>, sin avisar; después solo pega. No mueve al Zapador ni a quien tenga «Nervios de acero».','<b>Elite.</b> The moment it appears it <b>scrambles your formation</b>, without warning; after that it just hits. It cannot move the Sapper or anyone with "Nerves of steel".']}});
ESP_K.push('obus','susurra','sirena');
Object.assign(CONV_N,{
 'Francotirador infectado':{si:['rastreador','tirador'],x:['oculto al fondo: el Rastreador lo ubica y el Tirador lo alcanza','hidden in the rear: the Tracker spots it and the Rifleman reaches it']},
 'El Obús':{si:['mortero','guia','parapetero'],x:['marca un puesto y le caen 6: cállalo de lejos, mueve al soldado o aguántalo','it marks a post and 6 falls there: silence it from afar, move the soldier or take it']},
 'La Barricada':{si:['bazuquero','granadero'],x:['la bala le hace 1; la explosión, completa','bullets deal 1 to it; blasts, full']},
 'El Devuelto':{si:['cremador','lanzallamas'],x:['lo que muere por fuego no se levanta','what dies by fire stays dead']},
 'La Marea':{si:['pesada','lanzallamas','granadero'],x:['8 cuerpos en una ficha: lo que pega a toda la agrupación se los lleva','8 bodies in one card: whatever hits the whole cluster takes them']},
 'Penitente':{si:['incendiario','minador','mortero'],x:['entran uno por ronda por la misma columna','they enter one per round down the same column']},
 'El Carnicero':{si:['parapetero','practicante'],x:['su golpe deja una Herida: páralo entero o lleva Practicante','its blow leaves a Wound: stop it whole or bring an Aidman']},
 'El Susurrador':{si:['capellan'],x:['con un Capellán en la mesa nadie lo escucha','with a Chaplain on the table nobody listens']},
 'La Sirena':{si:['zapador','tirador'],x:['saca a un soldado de su puesto cada ronda: al Zapador no lo mueve','it drives a soldier off his post each round: it cannot move the Sapper']},
 'El Pánico':{si:['zapador'],x:['revuelve la formación al salir: al Zapador no lo mueve','it scrambles the formation on arrival: it cannot move the Sapper']}});
// dónde salen: por mapa y tramo del camino (inicio, medio, final). Los dos élites entran al sorteo de élites.
const POZO_B3={1:[['El Devuelto'],['El Devuelto','La Procesión','El Susurrador','La Sirena'],['La Procesión','El Susurrador','La Sirena','La Barricada']],
 2:[['El Devuelto','La Marea'],['Francotirador infectado','El Obús','La Barricada','La Marea','La Sirena'],['Francotirador infectado','El Obús','La Barricada','La Marea','El Susurrador']]};
const ELITES_B3=['El Carnicero','El Pánico'];
PR.pies.n=['Nervios de acero','Nerves of steel'];PR.pies.x=['No lo asustan ni lo sacan de su puesto.','He cannot be scared or driven off his post.'];PR.pies.off=T.bestia3?0:1;
const b3Firme=u=>!!u&&(!!(u.pq&&u.pq.f&&u.pq.f.sacos>0&&!u.pancho)||(u.cl==='zapador'&&!C.mesa.includes(u))||tieneP(u,'pies')||tendido(u));          // a este no lo mueven
const trasBarr=z=>!!z&&z.hp>0&&!kz0(z).barr&&(grupoDe(z)||[]).some(x=>x.hp>0&&kz0(x).barr);   // tapado por La Barricada
const mareaN=z=>Math.max(0,Math.ceil(z.hp/2)),mareaAtq=z=>Math.min(T.mareaAtq+(z.atq-4),Math.max(1,Math.ceil(mareaN(z)/2))+(z.atq-4));
const b3Pend=()=>!!C&&(((C.proc||{}).left>0)||((C.devs||[]).length>0));     // todavía falta que llegue o se levante alguien: no se gana aún
// al llegar (lo llama llegan(), una vez por zombi y ronda)
function llegaB3(z,g){if(z.hp<=0||z.b3R===C.ronda)return;const k=kz0(z);if(z.b3V==null){z.b3V=C.ronda;
  if(k.franco){z.ocu=1;z.fondo=1;z.fp=1}if(k.obus){z.fondo=1;z.fp=1;z.tiros=0}if(k.barr)z.fp=1;
  if(k.marea){z.hp=z.max=T.mareaN*2}
  if(k.proc&&!C.proc)C.proc={left:T.procN-1,pos:rnd(3),r:C.ronda};
  if(k.panico)C.panico=z.id}
 z.b3R=C.ronda}
// daño a un soldado que no viene de un golpe cuerpo a cuerpo (obús, susurro)
async function b3Hiere(v,d,zn){if(!v||v.s.hp<=0)return;if(v.casco&&d>=4){d=2;v.casco=0;v.cascoU=1}cta('zd',zn,d);C.zAhora=zn;v.s.hp-=d;herSuma(v.s,d);if(d>0)v.pegoR=C.ronda;
 if(v.s.hp<=0){if(puedeGrave(v))tumba(v);else{cta('zk',zn);cta('cc',v.pancho?'pancho':v.cl);caer(v)}}
 if(!turbo)splat('u'+v.s.id,'−'+d,'txt');pintar();if(!turbo)await espera(420)}
function b3Cambia(u,p){const v=enMesa().find(x=>x.pos===p&&x!==u),a=u.pos;u.pos=p;if(v)v.pos=a;u.movR=C.ronda;u.sost=0;u.ultAt=-9;if(v){v.movR=C.ronda;v.sost=0;v.ultAt=-9}gustoPos(u,v);sacosZap();ppTodos()}
function b3Ubica(z,por){if(!z.ocu)return;z.ocu=0;P.reac[z.n]=1;aviso(por==='ras'?D('Tu Rastreador ubica al Francotirador.','Your Tracker spots the Sniper.'):por==='beng'?D('La bengala delata al Francotirador.','The flare gives the Sniper away.'):D('El Francotirador se deja ver.','The Sniper shows itself.'));if(!turbo)splat(z.id,D('UBICADO','SPOTTED'),'txt')}
function b3Bengala(){if(C)vivos().forEach(z=>{if(z.ocu===1)b3Ubica(z,'beng')})}
// al empezar cada ronda, ya con los soldados en la mesa
async function b3Ronda(){if(!C||!T.bestia3)return;const R=C.ronda;
 // El Devuelto se levanta
 if((C.devs||[]).length){const solo=!vivos().length,L=C.devs.filter(d=>d.r<=R||solo);C.devs=C.devs.filter(d=>!L.includes(d));
  for(const d of L){const z=d.z;z.hp=Math.max(1,Math.ceil(z.max/2));z.lev=(z.lev||0)+1;z.quema=0;z.supr=0;z.prov=0;z.marca=0;z.sang=0;z.crem=0;z.actuo=0;const g=C.grupos.find(x=>x.some(y=>d.g.includes(y)&&y.hp>0));if(g)g.push(z);else C.grupos.push([z]);
   P.reac[z.n]=1;aviso(D('El Devuelto se levanta otra vez.','The Returned rises again.'));pintar();if(!turbo){splat(z.id,D('SE LEVANTA','RISES'),'txt');onda(z.id,'#9fd0c0');await espera(600)}}}
 // La Procesión: uno más por ronda
 if(C.proc&&C.proc.left>0&&R>C.proc.r){C.proc.left--;C.proc.r=R;const z=zom('Penitente',C.noche);z.b3V=R;z.b3R=R;{let g=C.grupos.find(x=>x.some(y=>y.hp>0&&kz0(y).proc));if(!g){g=[];C.grupos.push(g)}g.push(z)}P.reac['Penitente']=1;
  aviso(D(`Llega otro Penitente por la misma columna${C.proc.left?` (faltan ${C.proc.left})`:': es el último'}.`,`Another Penitent comes down the same column${C.proc.left?` (${C.proc.left} to go)`:': the last one'}.`))}
 for(const z of vivos()){const k=kz(z),k0=kz0(z),ed=R-(z.b3V==null?R:z.b3V);
  if(z.ocu===1&&(enPie().some(u=>u.cl==='rastreador'&&!u.pancho)))b3Ubica(z,'ras');
  if(z.ocu===1&&(ed>=T.francoR-1||vivos().every(x=>x===z||x.ocu)))b3Ubica(z,'');
  if(k0.marea&&ed>0&&ed<T.mareaHasta-1){z.hp+=T.mareaMas*2;z.max=Math.max(z.max,z.hp);P.reac[z.n]=1;aviso(D(`La Marea crece: llegan ${T.mareaMas} Ahogados más.`,`The Tide swells: ${T.mareaMas} more Drowned arrive.`))}
  if(k0.obus){if(z.tiros>=T.obusTiros&&!(C.marcasP||[]).some(m=>m.por===z.id)){z.hp=0;z.huyo=1;P.reac[z.n]=1;aviso(D('El Obús se queda sin munición y se retira.','The Howitzer runs out of shells and pulls back.'));limpia();continue}
   if(k.obus&&ed>0&&ed%T.obusCada===1&&z.tiros<T.obusTiros){const c=enPie();if(c.length){const u=elige(c);z.tiros++;(C.marcasP=C.marcasP||[]).push({pos:u.pos,r:R,d:T.obusD,por:z.id,zn:z.n,k:'obus'});P.reac[z.n]=1;
     aviso(D(`El Obús apunta al puesto de ${corto(u.s.nom)}: al final de esta ronda caen ${T.obusD} ahí. Mueve al soldado o tumba al Obús.`,`The Howitzer ranges ${corto(u.s.nom)}'s post: at the end of this round ${T.obusD} falls there. Move the soldier or bring the Howitzer down.`));pintar();if(!turbo){onda('u'+u.s.id,'#ffd27a');splat('u'+u.s.id,D('MARCADO','MARKED'),'txt');await espera(700)}}}}
  if(k.susurra&&ed>0&&C.silencio!==R-1&&!enPie().some(u=>u.cl==='capellan'&&!u.pancho)){const c=enPie().filter(u=>!u.pancho);if(c.length){const ya=c.find(u=>u.sus>0),u=ya&&Math.random()<.6?ya:elige(c);u.sus=(u.sus||0)+1;P.reac[z.n]=1;
    if(u.sus>=2){u.sus=0;const v=elige(enPie().filter(x=>x!==u&&ADY[u.pos].includes(x.pos)));
     if(v){const d=Math.max(1,Math.min(4,(CL[u.cl].d||1))-blindDe(v));aviso(D(`${corto(u.s.nom)} oye al Susurrador y golpea a ${corto(v.s.nom)}: ${d}.`,`${corto(u.s.nom)} hears the Whisperer and strikes ${corto(v.s.nom)}: ${d}.`));if(!turbo){await embiste('u'+u.s.id,'u'+v.s.id)}await b3Hiere(v,d,z.n)}
     else aviso(D(`${corto(u.s.nom)} oye al Susurrador, pero no tiene a nadie al lado.`,`${corto(u.s.nom)} hears the Whisperer, but nobody stands beside him.`))}
    else{aviso(D(`El Susurrador le habla al oído a ${corto(u.s.nom)}. A la segunda, golpea a su vecino: cúralo o calla al Susurrador.`,`The Whisperer speaks in ${corto(u.s.nom)}'s ear. The second time he strikes his neighbor: heal him or silence the Whisperer.`));pintar();if(!turbo){splat('u'+u.s.id,D('SUSURRO','WHISPER'),'txt');await espera(500)}}}}
  if(k.sirena&&ed>0){const u0=C.sirM!=null&&enPie().find(u=>u.s.id===C.sirM);C.sirM=null;
   if(u0&&!b3Firme(u0)){const p=elige(ADY[u0.pos]);b3Cambia(u0,p);P.reac[z.n]=1;aviso(D(`La Sirena saca a ${corto(u0.s.nom)} de su puesto.`,`The Siren drives ${corto(u0.s.nom)} off his post.`));pintar();if(!turbo){splat('u'+u0.s.id,D('ASUSTADO','SCARED'),'txt');await espera(600)}}
   else if(u0)aviso(D(`${corto(u0.s.nom)} no se mueve de su puesto.`,`${corto(u0.s.nom)} holds his post.`))}
  if(k.sirena){const c=enPie().filter(u=>!u.pancho&&!tendido(u));if(c.length){const u=elige(c);C.sirM=u.s.id;P.reac[z.n]=1;aviso(D(`La Sirena llama a ${corto(u.s.nom)}: la próxima ronda lo saca de su puesto.`,`The Siren calls ${corto(u.s.nom)}: next round she drives him off his post.`))}}
  if(k0.panico&&C.panico===z.id){C.panico=null;const mv=enPie().concat(C.cola||[]).filter(u=>!b3Firme(u)),en=u=>C.mesa.includes(u);
   if(mv.length>1){const ps=mv.map(u=>en(u)?u.pos:u.dest);let q=baraja(ps.slice()),n=0;while(n++<8&&q.every((p,i)=>p===ps[i]))q=baraja(ps.slice());
    mv.forEach((u,i)=>{if(en(u)){u.pos=q[i];u.movR=R;u.sost=0;u.ultAt=-9}else u.dest=q[i]});enPie().forEach(u=>gustoPos(u));sacosZap();ppTodos();P.reac[z.n]=1;
    aviso(D('¡El Pánico revuelve tu formación!','The Panic scrambles your formation!'));pintar();if(!turbo){tiembla(2);await banner(D('PÁNICO','PANIC'),'rojo',1)}}}}
 if(C.sirM!=null&&!vivos().some(z=>kz(z).sirena))C.sirM=null}
// lo que marcó El Obús cae al final de la ronda (junto al ojo de Abaddon)
async function b3Caen(){if(!C||!(C.marcasP||[]).length)return;const L=C.marcasP.filter(m=>m.r===C.ronda);C.marcasP=C.marcasP.filter(m=>m.r!==C.ronda);
 for(const m of L){const z=zPorId(m.por);const tb=m.k==='tambor';if(!z||z.hp<=0||!(tb?kz(z).tambor:kz(z).obus)){aviso(tb?D('El tambor calla: el puesto marcado se salva.','The drum falls silent: the marked post is spared.'):D('El Obús ya no dispara: el puesto marcado se salva.','The Howitzer no longer fires: the marked post is spared.'));continue}
  const v0=enPie().find(u=>u.pos===m.pos),v=v0?ppDesvia(v0,z):null;if(!v){aviso(tb?D('El fuego cae en un puesto vacío.','The fire lands on an empty post.'):D('El obús cae en un puesto vacío.','The shell lands on an empty post.'));pintar();if(!turbo){tiembla(1);await espera(480)}continue}
  const d=Math.max(0,m.d-blindDe(v));aviso(tb?D(`¡Cae fuego sobre ${corto(v.s.nom)}! ${d}.`,`Fire falls on ${corto(v.s.nom)}! ${d}.`):D(`¡El obús cae sobre ${corto(v.s.nom)}! ${d}.`,`The shell lands on ${corto(v.s.nom)}! ${d}.`));if(!turbo){tiembla(2);await espera(240)}await b3Hiere(v,d,m.zn);if(!C||P.fin)return}}
function b3Amen(m){if(!C||!(C.marcasP||[]).length)return;C.marcasP.filter(x=>x.r===C.ronda).forEach(x=>{const z=zPorId(x.por),v=enPie().find(u=>u.pos===x.pos);if(z&&z.hp>0&&v){const a=m[v.s.id]=m[v.s.id]||{d:0,n:0,q:0};a.n++;a.d+=Math.max(0,x.d-blindDe(v))}})}
// marcas sobre los puestos: el ojo de Abaddon, el obús y la columna de La Procesión
const ojoTx=p=>{if(!C)return '';if(C.anun&&C.anun.r===C.ronda&&C.anun.pos===p)return D('EL OJO','THE EYE')+' −'+T.herDano;const m=(C.marcasP||[]).find(x=>x.r===C.ronda&&x.pos===p&&(zPorId(x.por)||{}).hp>0);if(m)return (m.k==='tambor'?D('TAMBOR','DRUM'):D('OBÚS','SHELL'))+' −'+m.d;
 if(C.proc&&(C.proc.left>0||vivos().some(z=>kz0(z).proc))&&(p===C.proc.pos||p===({0:3,2:4})[C.proc.pos]))return D('PROCESIÓN','PROCESSION');return ''};
// a quién le pegan los nuevos
function blancosB3(z,k){if(k.franco){const r=enPie().filter(u=>!u.oculto&&u.pos>=3);if(r.length)return r}
 if(k.proc&&C.proc){const v=enPie().filter(u=>!u.oculto),a=v.find(u=>u.pos===C.proc.pos)||v.find(u=>u.pos===({0:3,2:4})[C.proc.pos]);return a?[a]:[]}return null}
// lo que cambia del daño que reciben
function danoB3(z,k,d,tipo,area){if(k.barr){if(tipo==='bala')d=Math.min(d,1);else if(tipo==='fuego'||tipo==='filo')d=Math.ceil(d/2)}
 if(k.marea&&d>0)d=(area||tipo==='fuego'||tipo==='expl')?(d>=2?z.hp:Math.min(z.hp,mareaN(z))):Math.min(d,2);return d}
// al morir: El Devuelto queda pendiente de levantarse (si no murió por fuego)
function muereB3(z,k,tipo,g){if(!k.devuelto||!T.bestia3||(z.lev||0)>=T.devVeces)return;const q=C.quien&&C.quien.cl&&!C.quien.pancho?CL[C.quien.cl]:null;
 if(tipo==='fuego'||z.quema>0||z.crem||(q&&(q.arde||q.tipo==='fuego'))){aviso(D('El Devuelto arde: este ya no se levanta.','The Returned burns: this one stays down.'));return}
 (C.devs=C.devs||[]).push({z,r:C.ronda+T.devRondas,g:(g||[]).filter(x=>x!==z)});aviso(D(`El Devuelto cae… en ${T.devRondas} rondas se levanta. Lo que muere por fuego no vuelve.`,`The Returned falls… it rises in ${T.devRondas} rounds. What dies by fire does not come back.`))}
// El Carnicero: la Herida
function heridaB3(z,k,obj,d){if(!k.herida||!(d>0)||!obj||obj.pancho||obj.s.hp<=0)return;if(enPie().some(u=>u.cl==='practicante'&&!u.pancho)){aviso(D(`El Practicante atiende a ${corto(obj.s.nom)}: el golpe no deja secuela.`,`The Aidman tends ${corto(obj.s.nom)}: the blow leaves no mark.`));return}
 const s=obj.s,q=Math.min(T.heridaHp,Math.max(0,s.hpMax-3));if(!q)return;s.hpMax-=q;s.her=(s.her||0)+q;s.hp=Math.min(s.hp,s.hpMax);z.hirio=1;P.reac[z.n]=1;P.stats.heridasC=(P.stats.heridasC||0)+1;
 aviso(D(`El Carnicero le deja una Herida a ${corto(s.nom)}: ${q} menos de vida máxima.`,`The Butcher leaves ${corto(s.nom)} a Wound: ${q} less max health.`));if(!turbo)splat('u'+s.id,D('HERIDA','WOUND'),'txt')}
function herCierra(s){if(!s||!s.her)return 0;const q=s.her;s.hpMax+=q;s.her=0;return q}
function herDia(){if(!P||!T.cuartel)return;const c=staffDe('cirujano');if(!c||P.cir)return;const s=vivosP().find(x=>x.her>0&&!P.van.includes(x.id));if(!s)return;herCierra(s);
 if(P.nota)P.nota.push(D(`El Cirujano le cerró la Herida a <b>${esc(corto(s.nom))}</b>.`,`The Surgeon closed <b>${esc(corto(s.nom))}</b>'s Wound.`))}
function herMapa(){if(P)P.plantel.forEach(s=>herCierra(s))}
// etiquetas en la ficha
function b3Tag(z){const k=kz0(z);if(z.ocu)return `<i class="cin g">${D('OCULTO','HIDDEN')}</i>`;if(trasBarr(z))return `<i class="cin g">${D('TRAS LA BARRICADA','BEHIND THE WALL')}</i>`;
 if(k.marea)return `<i class="cin t">×${mareaN(z)} ${D('AHOGADOS','DROWNED')}</i>`;if(k.obus)return `<i class="cin ${z.tiros>=T.obusTiros?'g':'t'}">${D('TIROS','SHELLS')} ${Math.max(0,T.obusTiros-(z.tiros||0))}</i>`;
 if(k.devuelto&&z.lev)return `<i class="cin g">${D('SE LEVANTÓ','ROSE')} ${z.lev}/${T.devVeces}</i>`;return ''}
const b3MarcaU=u=>(u.sus>0?'…':'')+(C&&C.sirM===u.s.id?'‼':'')+(u.s.her>0?'✚':'');
const EXP_B3=[['franco','Francotirador infectado','Infected sniper',['Se amarró a su puesto antes de morir. Sigue ahí, apuntando.','It tied itself to its post before dying. Still there, aiming.'],['OCULTO: no se le puede apuntar hasta que alguien lo ubique. Tira a los de atrás.','HIDDEN: it cannot be targeted until someone spots it. It shoots the rear.'],['Rastreador o bengala para ubicarlo; un rifle largo para alcanzarlo.','Tracker or flare to spot it; a long rifle to reach it.']],
 ['obus','El Obús','The Howitzer',['Una cuadrilla muerta que sigue sirviendo su pieza.','A dead crew still serving its gun.'],['MARCA UN PUESTO: al final de la ronda caen 6 ahí. Trae 3 tiros.','MARKS A POST: at the end of the round 6 falls there. It carries 3 shells.'],['Mortero para callarlo, Guía para mover al marcado, escudo para aguantar.','Mortar to silence it, Guide to move the marked man, a shield to take it.']],
 ['barricada','La Barricada','The Barricade',['Un muro de cuerpos apilados. Algunos todavía se mueven.','A wall of stacked bodies. Some still move.'],['TAPA: a los de su agrupación no les llega nada mientras esté en pie.','COVER: nothing reaches the rest of its cluster while it stands.'],['La bala le hace 1. Bazuca y granadas la tumban.','Bullets deal 1. Bazooka and grenades bring it down.']],
 ['devuelto','El Devuelto','The Returned',['Lo enterraron tres veces. Las tres salió.','They buried it three times. It came out all three.'],['SE LEVANTA: 2 rondas después de morir, con media vida, hasta 2 veces.','IT RISES: 2 rounds after dying, at half health, up to twice.'],['Lo que muere por fuego no se levanta.','What dies by fire stays dead.']],
 ['marea','La Marea','The Tide',['Ahogados. Llegan juntos, como sube el agua.','The drowned. They come together, the way water rises.'],['8 CUERPOS en una ficha; cada ronda llegan 2 más. Un tiro se lleva solo a uno.','8 BODIES in one card; 2 more each round. A shot takes only one.'],['Ráfagas, fuego y explosiones se los llevan a todos.','Bursts, fire and blasts take them all.']],
 ['penitente','Penitente','Penitent',['Caminan en fila, sin mirar a los lados.','They walk in single file, never looking sideways.'],['LA PROCESIÓN: uno por ronda, 6 rondas, siempre por la misma columna.','THE PROCESSION: one per round, 6 rounds, always down the same column.'],['Mina, suelo ardiendo o mortero sobre esa columna.','A mine, burning ground or mortar on that column.']],
 ['carnicero','El Carnicero','The Butcher',['Delantal de hule. La hachuela es de cocina de campaña.','Oilcloth apron. The cleaver comes from a field kitchen.'],['HERIDA: si su golpe hace daño, 2 menos de vida máxima.','WOUND: if its blow deals damage, 2 less max health.'],['Que el golpe no pase: escudo o blindaje. O un Practicante en la mesa.','Do not let the blow through: shield or armor. Or an Aidman on the table.']],
 ['susurrador','El Susurrador','The Whisperer',['No se le ve mover la boca. Igual se le oye.','You never see its mouth move. You hear it anyway.'],['SUSURRA: a la segunda vez, el soldado golpea a su vecino.','WHISPERS: the second time, the soldier strikes his neighbor.'],['Con un Capellán nadie lo escucha. Curar al soldado quita el susurro.','With a Chaplain nobody listens. Healing the soldier clears the whisper.']],
 ['sirena','La Sirena','The Siren',['Una sirena de mano, de las de alarma aérea. No deja de girar.','A hand-cranked air-raid siren. It never stops turning.'],['ASUSTA: marca a un soldado y a la ronda siguiente lo saca de su puesto.','SCARES: it marks a soldier and next round drives him off his post.'],['Al Zapador con sus sacos no lo mueve. Mátala de lejos.','It cannot move the Sapper behind his sandbags. Kill it from afar.']],
 ['panico','El Pánico','The Panic',['Nadie lo vio llegar. Todos corrieron.','Nobody saw it arrive. Everybody ran.'],['REVUELVE tu formación en cuanto sale, sin avisar. Después solo pega: 6.','SCRAMBLES your formation the moment it appears. After that it just hits: 6.'],['Zapador con sacos o «Nervios de acero»: a esos no los mueve.','Sapper with sandbags or "Nerves of steel": those it cannot move.']]];
// ---------- DEMONIOS MENORES (paso 3b, 16-dic): 7 jefes de camino, cada uno un acertijo que pide un pelotón distinto ----------
// Doc «Familias al máximo», sección «Demonios menores». Salen en el sorteo de élites (las guaridas quedan para después). Nombres provisionales.
// Sin arte: pictograma. Perilla T.demMenor (0 con ?prueba).
Object.assign(T,{demMenor:location.search.includes('prueba')?0:1,demVoz:location.search.includes('prueba')?0:1,tablero:location.search.includes('prueba')?0:1,rasgo:location.search.includes('prueba')?0:1,dmGuarida:location.search.includes('prueba')?0:1,guaAvisa:location.search.includes('prueba')?0:1,luzMapa:location.search.includes('prueba')?0:1,volver:location.search.includes('prueba')?0:1,volverDias:2,volverVuelta:1,dmElite:.3,impVeces:3,impBend:2,comaTope:2,sastreB:3,sastreCada:2,tamborD:4,tamborR:8,tamborHp:3,huesR:4});
Object.assign(PIC_D,{
 impenitente:'<path d="M150 92q-52 40-52 108v106h104V200q0-68-52-108z"/><path d="M122 176l56 0M132 166l0 20M150 166l0 20M168 166l0 20"/><path d="M110 306l-22 0M190 306l22 0"/>',
 notario:'<circle cx="150" cy="118" r="30"/><path d="M92 196h116v112H92zM150 196v112M108 226h28M108 250h28M164 226h28M164 250h28"/>',
 comadrona:'<circle cx="150" cy="110" r="26"/><path d="M150 136v170M118 306h64"/><path d="M150 170l-66-26M150 170l66-26M150 200l-74 2M150 200l74 2M150 230l-62 34M150 230l62 34"/>',
 coro:'<circle cx="92" cy="140" r="20"/><circle cx="150" cy="118" r="20"/><circle cx="208" cy="140" r="20"/><circle cx="118" cy="190" r="20"/><circle cx="182" cy="190" r="20"/><circle cx="150" cy="238" r="20"/><path d="M150 258v50M118 306h64"/>',
 sastre:'<circle cx="112" cy="268" r="24"/><circle cx="188" cy="268" r="24"/><path d="M126 248L206 110M174 248L94 110"/><path d="M60 180h22M100 180h22M178 180h22M218 180h22" opacity=".7"/>',
 tamborilero:'<ellipse cx="150" cy="190" rx="70" ry="24"/><path d="M80 190v70q70 40 140 0v-70"/><path d="M96 142l48 38M204 142l-48 38"/>',
 huesped:'<path d="M70 200q80-76 160 0q-80 76-160 0z"/><circle cx="150" cy="200" r="30"/><circle cx="150" cy="200" r="9"/>'});
Object.assign(Z_EXTRA,{
 'El Impenitente':{n:'El Impenitente',en:'The Impenitent',vida:8,atq:3,elite:1,img:artArch('z-impenitente')},
 'El Notario':{n:'El Notario',en:'The Notary',vida:20,atq:2,elite:1,img:artArch('z-notario')},
 'La Comadrona':{n:'La Comadrona',en:'The Midwife',vida:18,atq:2,elite:1,img:artArch('z-comadrona')},
 'El Coro':{n:'El Coro',en:'The Choir',vida:18,atq:2,elite:1,img:artArch('z-coro')},
 'El Sastre':{n:'El Sastre',en:'The Tailor',vida:20,atq:3,elite:1,img:artArch('z-sastre')},
 'El Tamborilero':{n:'El Tamborilero',en:'The Drummer',vida:3,atq:0,elite:1,img:artArch('z-tamborilero')},
 'El Huésped':{n:'El Huésped',en:'The Guest',vida:1,atq:0,elite:1,img:artArch('z-huesped')},
 'Remendado chico':{n:'Remendado chico',en:'Small Patchwork',vida:8,atq:2,img:'z-remendado.jpg'}});
Object.assign(ZC,{
 'El Impenitente':{impen:1,x:['<b>Demonio menor.</b> Sin bendecir, <b>todo golpe le hace la mitad</b> y al caer <b>se levanta entero</b>, hasta 3 veces. Si tu <b>Capellán le dispara lo bendice 2 rondas</b>: recibe el daño completo y, si cae así, no se levanta.','<b>Minor demon.</b> Unblessed, <b>every hit deals half</b> and when it falls <b>it rises at full health</b>, up to 3 times. If your <b>Chaplain shoots it, it is blessed for 2 rounds</b>: it takes full damage and, if it falls then, it stays down.']},
 'El Notario':{notario:1,x:['<b>Demonio menor.</b> Cada ronda <b>apunta una familia</b> en su libro: esa familia <b>no puede actuar la ronda siguiente</b>. Apunta a la que más soldados tenga en la mesa.','<b>Minor demon.</b> Each round it <b>writes a family down</b> in its book: that family <b>cannot act next round</b>. It picks the one with the most soldiers on the table.']},
 'La Comadrona':{comadrona:1,x:['<b>Demonio menor.</b> De cada cuerpo que queda en la mesa <b>saca un zombi nuevo</b> al empezar la ronda (hasta 2). <b>Lo que muere ardiendo no le sirve.</b>','<b>Minor demon.</b> From every body left on the table she <b>pulls a new zombie</b> at the start of the round (up to 2). <b>What dies burning is no use to her.</b>']},
 'El Coro':{coro:1,x:['<b>Demonio menor.</b> Mientras canta, <b>tus cartas de orden cuestan 1 de Mando más</b> y cada ronda <b>un soldado se queda escuchando</b> y no actúa. El BAR le corta el canto una ronda; con Capellán nadie se queda escuchando; con Telefonista no te encarece.','<b>Minor demon.</b> While it sings, <b>your order cards cost 1 more Command</b> and each round <b>one soldier stays listening</b> and does not act. The BAR cuts the song for a round; with a Chaplain nobody listens; with a Telephonist orders cost the same.']},
 'El Sastre':{sastre:1,x:['<b>Demonio menor.</b> <b>Blindaje 3</b> contra todo lo que no perfora. <b>Cada golpe de filo le corta una costura</b> (1 menos de blindaje). Cada 2 zombis que mueren cose un Remendado chico.','<b>Minor demon.</b> <b>Armor 3</b> against anything that does not pierce. <b>Every blade hit cuts a seam</b> (1 less armor). Every 2 zombies that die, it sews a small Patchwork.']},
 'El Tamborilero':{tambor:1,nopega:1,lejos:1,x:['<b>Demonio menor.</b> Está <b>muy lejos</b>: solo lo alcanzan los que pegan de lejos, y cada golpe le quita 1. <b>Cada ronda marca un puesto</b> y al final de la ronda cae fuego ahí. Se va a las 8 rondas.','<b>Minor demon.</b> It is <b>far away</b>: only long-range attackers reach it, and each hit takes 1. <b>Each round it marks a post</b> and at the end of the round fire falls there. It leaves after 8 rounds.']},
 'El Huésped':{huesped:1,nopega:1,x:['<b>Demonio menor. No tiene cuerpo:</b> no se le puede pegar. Se mete en un soldado, que <b>no obedece y golpea a su vecino</b>. Lo saca <b>el Capellán al curarlo</b>; con un BAR en la mesa no llega a golpear. Se va solo a las 4 rondas.','<b>Minor demon. It has no body:</b> it cannot be hit. It gets into a soldier, who <b>will not obey and strikes his neighbor</b>. <b>The Chaplain drives it out by healing him</b>; with a BAR on the table he never lands the blow. It leaves by itself after 4 rounds.']}});
ESP_K.push('coro','notario');
const DEMONIOS=['El Impenitente','El Notario','La Comadrona','El Coro','El Sastre','El Tamborilero','El Huésped'];
Object.assign(CONV_N,{
 'El Impenitente':{si:['capellan','bazuquero','tirador'],x:['sin bendecir se levanta 3 veces: que el Capellán le dispare y luego un golpe fuerte','unblessed it rises 3 times: have the Chaplain shoot it, then one strong hit']},
 'El Notario':{si:[],x:['apunta a la familia con más soldados: lleva familias distintas','it writes down the family with most soldiers: bring different families']},
 'La Comadrona':{si:['cremador','incendiario','lanzallamas'],x:['saca un zombi de cada cuerpo: lo que muere ardiendo no le sirve','she pulls a zombie from each body: what dies burning is no use to her']},
 'El Coro':{si:['bar','capellan','telefonista'],x:['encarece tus órdenes y deja a un soldado escuchando','it makes orders dearer and leaves a soldier listening']},
 'El Sastre':{si:['antitanque','trinchero'],x:['blindaje 3: lo que perfora pasa y el filo le corta las costuras','armor 3: piercing goes through and blades cut its seams']},
 'El Tamborilero':{si:['mortero','tirador','guia','parapetero'],x:['está lejos y marca un puesto cada ronda','it is far away and marks a post each round']},
 'El Huésped':{si:['capellan','bar'],x:['se mete en un soldado: el Capellán lo saca, el BAR lo frena','it gets into a soldier: the Chaplain drives it out, the BAR holds him']}});
const Z_BP={'El Tamborilero':'27% 45%','El Huésped':'40% 40%','El Notario':'64% 40%','La Comadrona':'60% 38%','El Susurrador':'42% 40%','El Devuelto':'42% 45%','La Sirena':'44% 40%'},zBp=z=>Z_BP[z&&z.n]?';background-position:'+Z_BP[z.n]:'';
const dmLejos=z=>!!z&&z.hp>0&&!!kz0(z).lejos;
const dmBend=z=>!!z&&(z.bend||0)>=C.ronda;
const dmPose=()=>C&&C.hues?enPie().find(u=>u.s.id===C.hues.id):null;
function dmFuera(tx){const z=C.hues&&zPorId(C.hues.z);C.hues=null;if(z&&z.hp>0){dmHabla(z.n,'fuera',1);z.hp=0;z.huyo=1;P.reac[z.n]=1}if(tx)aviso(tx);limpia()}
// el Huésped no puede quedar solo en la mesa: sin nadie más, se va (lo llama reviso)
function dmSolo(){if(!C||!T.demMenor)return;const v=vivos();if(v.length&&v.every(z=>kz0(z).huesped)){v.forEach(z=>{z.hp=0;z.huyo=1});C.hues=null;aviso(D('El Huésped se queda solo y se va.','The Guest is left alone and leaves.'))}}
// el Capellán: al dispararle al Impenitente lo bendice; al curar al poseído saca al Huésped
function dmAtaca(u,z){if(!T.demMenor||!u||u.pancho||!CL[u.cl].nombra||!kz0(z).impen)return;z.bend=C.ronda+T.impBend-1;P.reac[z.n]=1;dmHabla(z.n,'bend',1);aviso(D(`${corto(u.s.nom)} bendice al Impenitente: ${T.impBend} rondas recibe el daño entero y, si cae, no se levanta.`,`${corto(u.s.nom)} blesses the Impenitent: for ${T.impBend} rounds it takes full damage and, if it falls, it stays down.`));if(!turbo)splat(z.id,D('BENDECIDO','BLESSED'),'txt')}
function dmCura(u,v){if(!C||!C.hues||!u||!v||C.hues.id!==v.s.id||!CL[u.cl].nombra||u.pancho)return;dmFuera(D(`${corto(u.s.nom)} saca al Huésped de ${corto(v.s.nom)}.`,`${corto(u.s.nom)} drives the Guest out of ${corto(v.s.nom)}.`))}
// el daño que reciben
function danoDM(z,k,d,tipo,perf,ver){if(!(d>0))return d;if(k.tambor)return 1;
 if(k.sastre&&!perf){const b=Math.max(0,T.sastreB-(z.cost||0));d=Math.max(0,d-b);if(!ver&&tipo==='filo'&&(z.cost||0)<T.sastreB){z.cost=(z.cost||0)+1;P.reac[z.n]=1;dmHabla(z.n,'rasga')}}
 if(k.impen&&!dmBend(z))d=Math.ceil(d/2);return d}
// al morir: el Impenitente se levanta (devuelve true y la muerte no cuenta); los cuerpos de los demás le sirven a la Comadrona y al Sastre
async function muereDM(z,k,tipo,g){if(!T.demMenor)return false;
 if(k.impen&&!dmBend(z)&&(z.lev||0)<T.impVeces){z.lev=(z.lev||0)+1;z.hp=z.max;dmHabla(z.n,'alza',1);z.quema=0;z.supr=0;z.sang=0;z.marca=0;P.reac[z.n]=1;aviso(D(`El Impenitente se levanta entero (${z.lev} de ${T.impVeces}). Sin bendecir no se queda muerto.`,`The Impenitent rises at full health (${z.lev} of ${T.impVeces}). Unblessed, it will not stay dead.`));pintar();if(!turbo){splat(z.id,D('SE LEVANTA','RISES'),'txt');onda(z.id,'#c9b27a');await espera(600)}return true}
 if(DM_K[z.n]&&!z.huyo)dmHabla(z.n,'muere',1);
 if(!k.comadrona&&!k.sastre&&!z.huyo){const arde=tipo==='fuego'||z.quema>0||z.crem;if(!arde&&vivos().some(x=>x!==z&&kz(x).comadrona))C.cadR=(C.cadR||0)+1;
  const sa=vivos().find(x=>x!==z&&kz(x).sastre);if(sa&&z.n!=='Remendado chico'){sa.cose=(sa.cose||0)+1;if(sa.cose>=T.sastreCada){sa.cose=0;const r=zom('Remendado chico',C.noche);(grupoDe(sa)||[]).push(r);P.reac[sa.n]=1;dmHabla(sa.n,'cose');aviso(D('El Sastre cose un Remendado chico con lo que quedó.','The Tailor sews a small Patchwork out of what was left.'))}}}
 return false}
// al empezar cada ronda
async function dmRondaM(){if(!C||!T.demMenor)return;const R=C.ronda;
 for(const z of vivos()){const k=kz(z),k0=kz0(z);if(z.dmV==null){z.dmV=R;if(k0.tambor)z.hp=z.max=T.tamborHp;if(DM_K[z.n]){dmPre(z.n);dmHabla(z.n,'pres',1)}}const ed=R-z.dmV;
  if(k0.notario){const f0=C.notF&&C.notF.r===R-1?C.notF.f:null;C.notF=null;
   if(f0){const L=enPie().filter(u=>!u.pancho&&famDe(u.cl)===f0);L.forEach(u=>{u.usado=true;u.notR=R});if(L.length){P.reac[z.n]=1;aviso(D(`El Notario los tiene apuntados: ${FAM_N[f0][0]} no actúan esta ronda.`,`The Notary has them written down: ${FAM_N[f0][1]} do not act this round.`))}}
   if(k.notario){const n={};enPie().filter(u=>!u.pancho).forEach(u=>{const f=famDe(u.cl);n[f]=(n[f]||0)+1});const ks=Object.keys(n).filter(f=>f!==f0),mx=Math.max(0,...ks.map(f=>n[f])),fs=ks.filter(f=>n[f]===mx);
    if(fs.length){const f=elige(fs);C.notF={f,r:R};dmHabla(z.n,'anota');aviso(D(`El Notario apunta a los ${FAM_N[f][0]}: la próxima ronda no actúan.`,`The Notary writes down the ${FAM_N[f][1]}: next round they do not act.`))}}}
  if(k0.comadrona){const n=Math.min(T.comaTope,C.cadR||0);if(n>0){const g=grupoDe(z)||[];for(let i=0;i<n;i++){const c=zom('Caminante',C.noche);c.hp=c.max=5;g.push(c)}P.reac[z.n]=1;dmHabla(z.n,'alza');aviso(D(`La Comadrona saca ${n===1?'un zombi nuevo':n+' zombis nuevos'} de los cuerpos.`,`The Midwife pulls ${n===1?'a new zombie':n+' new zombies'} from the bodies.`))}}
  if(k.coro&&ed===0&&!hayTel())aviso(D('El Coro canta: mientras viva, tus cartas con costo de Mando cuestan 1 más.','The Choir sings: while it lives, your cards with a Command cost cost 1 more.'));
  if(k.coro&&ed>0&&!enPie().some(u=>u.cl==='capellan'&&!u.pancho)){const c=enPie().filter(u=>!u.pancho&&!u.usado);if(c.length){const u=elige(c);u.usado=true;u.oyeR=R;P.reac[z.n]=1;dmHabla(z.n,'canta');aviso(D(`${corto(u.s.nom)} se queda escuchando al Coro: esta ronda no actúa.`,`${corto(u.s.nom)} stays listening to the Choir: he does not act this round.`));if(!turbo)splat('u'+u.s.id,D('ESCUCHA','LISTENS'),'txt')}}
  if(k0.tambor){if(ed>=T.tamborR){dmHabla(z.n,'sefue',1);z.hp=0;z.huyo=1;aviso(D('El tambor se aleja.','The drum fades away.'));limpia();continue}
   if(k.tambor){const c=enPie();if(c.length){const u=elige(c);(C.marcasP=C.marcasP||[]).push({pos:u.pos,r:R,d:T.tamborD,por:z.id,zn:z.n,k:'tambor'});P.reac[z.n]=1;dmHabla(z.n,'marca');aviso(D(`Suena el tambor sobre el puesto de ${corto(u.s.nom)}: al final de esta ronda cae fuego ahí (${T.tamborD}).`,`The drum sounds over ${corto(u.s.nom)}'s post: at the end of this round fire falls there (${T.tamborD}).`));if(!turbo)splat('u'+u.s.id,D('TAMBOR','DRUM'),'txt')}}}
  if(k0.huesped){z.ocu=2;if(!C.hues){const c=enPie().filter(u=>!u.pancho),c2=c.filter(u=>!CL[u.cl].nombra);if(c.length){const u=elige(c2.length?c2:c);C.hues={id:u.s.id,z:z.id,r0:R};u.usado=true;P.reac[z.n]=1;dmHabla(z.n,'posee');aviso(D(`El Huésped se mete en ${corto(u.s.nom)}: no obedece y va a golpear a su vecino. Que el Capellán lo cure.`,`The Guest gets into ${corto(u.s.nom)}: he will not obey and will strike his neighbor. Have the Chaplain heal him.`));pintar();if(!turbo){splat('u'+u.s.id,D('POSEÍDO','POSSESSED'),'txt');onda('u'+u.s.id,'#b98cff');await espera(700)}}}
   else if(C.hues.z===z.id){const u=dmPose();if(!u)dmFuera(D('El Huésped se queda sin cuerpo y se va.','The Guest is left without a body and leaves.'));else if(R-C.hues.r0>=T.huesR)dmFuera(D(`El Huésped suelta a ${corto(u.s.nom)} y se va.`,`The Guest lets go of ${corto(u.s.nom)} and leaves.`));else u.usado=true}}}
 C.cadR=0}
// en el turno enemigo: el poseído golpea a su vecino
async function dmTurno(){if(!C||!T.demMenor||!C.hues)return;const z=zPorId(C.hues.z),u=dmPose();if(!z||z.hp<=0||!u)return;
 if(enPie().some(x=>x!==u&&x.cl==='bar'&&!x.pancho)){aviso(D(`El BAR tiene a raya a ${corto(u.s.nom)}: no llega a golpear.`,`The BAR keeps ${corto(u.s.nom)} pinned: he never lands the blow.`));return}
 const v=elige(enPie().filter(x=>x!==u&&ADY[u.pos].includes(x.pos)));if(!v)return;const d=Math.max(1,Math.min(4,(CL[u.cl].d||1))-blindDe(v));
 dmHabla(z.n,'golpea');aviso(D(`${corto(u.s.nom)}, con el Huésped adentro, golpea a ${corto(v.s.nom)}: ${d}.`,`${corto(u.s.nom)}, with the Guest inside, strikes ${corto(v.s.nom)}: ${d}.`));if(!turbo)await embiste('u'+u.s.id,'u'+v.s.id);await b3Hiere(v,d,z.n)}
const coroDe=c=>C&&T.demMenor&&c&&c.m>0&&!hayTel()&&vivos().some(z=>kz(z).coro)?1:0;
function dmTag(z){const k=kz0(z);if(k.huesped)return `<i class="cin g">${D('SIN CUERPO','NO BODY')}</i>`;if(k.impen)return `<i class="cin ${dmBend(z)?'t':'g'}">${dmBend(z)?D('BENDECIDO','BLESSED'):D('SIN BENDECIR','UNBLESSED')} · ${z.lev||0}/${T.impVeces}</i>`;
 if(k.tambor)return `<i class="cin g">${D('LEJOS','FAR')} · ${Math.max(0,T.tamborR-(C.ronda-(z.dmV==null?C.ronda:z.dmV)))}</i>`;if(k.sastre)return `<i class="cin t">${D('BLINDAJE','ARMOR')} ${Math.max(0,T.sastreB-(z.cost||0))}</i>`;return ''}
const dmMarcaU=u=>(C&&C.hues&&C.hues.id===u.s.id?'◉':'')+(u.notR===(C&&C.ronda)?'✎':'')+(u.oyeR===(C&&C.ronda)?'♪':'');
const EXP_DM=[['impenitente','El Impenitente','The Impenitent',['Un fraile enorme con la capucha cosida a la cara. Camina de rodillas.','A huge friar with his hood sewn to his face. He walks on his knees.'],['SIN BENDECIR: todo le hace la mitad y se levanta entero, hasta 3 veces.','UNBLESSED: everything deals half and it rises at full health, up to 3 times.'],['Que el Capellán le dispare: 2 rondas bendecido. Entonces, un golpe fuerte.','Have the Chaplain shoot it: blessed for 2 rounds. Then one strong hit.']],
 ['notario','El Notario','The Notary',['Sin cara, de traje y manguitos. Su libro es más grande que él.','Faceless, in a suit and sleeve guards. His book is bigger than he is.'],['APUNTA una familia cada ronda: a la siguiente, esa familia no actúa.','WRITES DOWN a family each round: the next one, that family does not act.'],['Cinco familias distintas. El pelotón repetido se queda sin actuar.','Five different families. A repeated squad is left unable to act.']],
 ['comadrona','La Comadrona','The Midwife',['Altísima, de delantal, con demasiados brazos y las manos ocupadas.','Very tall, in an apron, with too many arms and her hands always busy.'],['De cada cuerpo en la mesa saca un zombi nuevo.','From each body on the table she pulls a new zombie.'],['Lo que muere ardiendo no le sirve: Cremador, Incendiario, Lanzallamas.','What dies burning is no use to her: Cremator, Incendiary, Flamethrower.']],
 ['coro','El Coro','The Choir',['Seis cabezas en un solo cuerpo, cantando a destiempo.','Six heads on a single body, singing out of time.'],['CANTA: tus órdenes cuestan 1 más y un soldado se queda escuchando.','SINGS: your orders cost 1 more and one soldier stays listening.'],['El BAR le corta el canto. Capellán y Telefonista le quitan el efecto.','The BAR cuts the song. Chaplain and Telephonist cancel its effect.']],
 ['sastre','El Sastre','The Tailor',['Flaco, forrado en piel cosida, con tijeras por dedos. Hizo al Remendado.','Thin, lined in stitched skin, scissors for fingers. He made the Patchwork.'],['BLINDAJE 3. Cada 2 muertos cose un Remendado chico.','ARMOR 3. Every 2 dead, he sews a small Patchwork.'],['Antitanque lo atraviesa; el filo le corta las costuras.','The Anti-tank pierces it; blades cut its seams.']],
 ['tamborilero','El Tamborilero','The Drummer',['No se ve. Solo se oye un tambor, muy lejos.','You never see it. You only hear a drum, far away.'],['Cada golpe de tambor marca un puesto: ahí cae fuego al final de la ronda.','Each drumbeat marks a post: fire falls there at the end of the round.'],['Solo le llegan los de lejos: Tiradores, Mortero. 3 golpes y calla.','Only long range reaches it: Marksmen, Mortar. 3 hits and it goes quiet.']],
 ['huesped','El Huésped','The Guest',['No tiene cuerpo. Se nota en los ojos del soldado donde se mete.','It has no body. You notice it in the eyes of the soldier it enters.'],['POSEE a un soldado: no obedece y golpea a su vecino.','POSSESSES a soldier: he will not obey and strikes his neighbor.'],['El Capellán lo saca al curar al poseído. Con un BAR no llega a golpear.','The Chaplain drives it out by healing him. With a BAR he never lands the blow.']]];
// --- voces de los demonios menores (etapa 19, 16-dic): archivo voz/dm-<demonio>.mp3 con 5 frases; filtro sin glitch ---
const DM_K={'El Impenitente':'impen','El Notario':'notario','La Comadrona':'comadrona','El Coro':'coro','El Sastre':'sastre','El Tamborilero':'tambor','El Huésped':'huesped'};
const DM_VT={"impen":{"pres":[0.5,7.84],"alza1":[8.34,15.45],"alza2":[15.95,22.75],"bend":[23.25,28.41],"muere":[28.91,35.84]},"notario":{"pres":[0.5,7.07],"anota1":[7.57,11.98],"anota2":[12.48,18.14],"anota3":[18.64,25.36],"muere":[25.86,32.09]},"comadrona":{"pres":[0.5,8.14],"alza1":[8.64,14.35],"alza2":[14.85,20.51],"alza3":[21.01,27.51],"muere":[28.01,33.93]},"coro":{"pres":[0.5,7.34],"canta1":[7.84,12.74],"canta2":[13.24,19.18],"canta3":[19.68,24.73],"muere":[25.23,30.01]},"sastre":{"pres":[0.5,6.41],"cose1":[6.91,12.28],"cose2":[12.78,17.63],"rasga":[18.13,23.5],"muere":[24.0,32.53]},"tambor":{"pres":[0.5,6.89],"marca1":[7.39,13.19],"marca2":[13.69,17.4],"sefue":[17.9,24.07],"muere":[24.57,31.13]},"huesped":{"pres":[0.5,4.95],"posee":[5.45,11.32],"golpea":[11.82,16.82],"fuera":[17.32,23.0],"muere":[23.5,27.39]}};
const DM_TX={"impen":{"pres":["Anda. Túmbame. Ya me tumbaron hombres mejores que tú.","Go on. Put me down. I've been put down by better men than you."],"alza1":["…Otra vez. Nunca aprendí a quedarme quieto.","…Again. I never did learn to stay."],"alza2":["¿Alguien rezó por mí? ¿No? Entonces no he terminado.","Did anyone pray over me? No? Then I'm not finished."],"bend":["No digas esas palabras. ¡No sobre mí!","Don't you say those words. Not over me!"],"muere":["…Así que esto se siente… que por fin te suelten.","…So that's what it feels like… to finally be let go."]},"notario":{"pres":["Nombres, por favor. Olvídenlo. Ya los tengo todos.","Names, please. Never mind. I already have them all."],"anota1":["Anotado. Esperarán su turno.","Noted. You will wait your turn."],"anota2":["Está escrito. Y lo escrito… no se mueve.","It is written. And what is written… does not move."],"anota3":["Firme aquí. Ah… ya firmó. Hace mucho.","Sign here. Oh… you already did. Long ago."],"muere":["Esto… no está en el libro. Esto no está… en el…","This… is not in the ledger. This is not… in the…"]},"comadrona":{"pres":["Shh… shh. Ya llegó la partera. A todos los traje yo.","Shh… shh. The midwife is here. I delivered every one of them."],"alza1":["Arriba, pequeño. Respira… eso es.","Up you get, little one. Breathe… that's it."],"alza2":["Ya, ya. Nadie se queda tirado mientras yo esté aquí.","There, there. Nobody stays down while I'm here."],"alza3":["¡Otro más! Qué familia tan grande tengo.","Another one! Such a big family I have."],"muere":["¡No! ¿Quién los va a cargar ahora? ¿Quién los va a cargar…?","No! Who will hold them now? Who will hold them…"]},"coro":{"pres":["Escucha… ¿Nos oyes? Llevamos rato cantando para ti.","Listen… Can you hear us? We have been singing for you."],"canta1":["Baja el rifle. Solo un verso.","Put the rifle down. Just for one verse."],"canta2":["Tú conoces este himno. Tu madre lo cantaba.","You know this hymn. Your mother sang it."],"canta3":["¡Más fuerte! ¡Que no se oigan las órdenes!","Louder! So the orders can't be heard!"],"muere":["La última nota… nunca fue nuestra…","The last note… it was never ours…"]},"sastre":{"pres":["No se mueva. Déjeme tomarle las medidas.","Hold still. Let me take your measurements."],"cose1":["Una puntada aquí… otra allá. Como nuevo.","A stitch here… a stitch there. Good as new."],"cose2":["Qué buen material dejan tirado por ahí.","Such fine material you leave lying around."],"rasga":["¡Mis costuras! ¿Sabes cuánto me tardé en eso?","My seams! Do you know how long that took?!"],"muere":["Me estoy… deshilando. Siempre odié… los hilos sueltos.","I'm coming… apart. I always hated… loose threads."]},"tambor":{"pres":["¡Ra-ta-ta-tán! Yo llevo el compás. Ustedes marchen.","Rat-a-tat-tat! I keep the time. You keep marching."],"marca1":["Uno… dos… ahí. Justo ahí.","One… two… there. Right there."],"marca2":["¡Fuego a mi compás!","Fire on my beat!"],"sefue":["Se acabó la canción. La tocaré otra vez para los que siguen.","The song is over. I'll play it again for the next ones."],"muere":["Mi tambor… está callado. No me gusta el silencio.","My drum… it's quiet. I don't like it quiet."]},"huesped":{"pres":["No voltees. No estoy allá afuera.","Don't look around. I'm not out there."],"posee":["Ahh… qué calor. Solo tomo prestadas estas manos.","Ahh… warm. I'll just borrow these hands."],"golpea":["Es tu amigo, ¿no? Pégale de todos modos.","He's your friend, isn't he? Hit him anyway."],"fuera":["¡No, no! ¡Aquí afuera hace frío! ¡Déjame entrar!","No, no! It's cold out here! Let me back in!"],"muere":["…Ya no queda… nadie… que ponerme.","…Nobody… left… to wear."]}};
const DM_ALT={impen:{alza:['alza1','alza2']},notario:{anota:['anota1','anota2','anota3']},comadrona:{alza:['alza1','alza2','alza3']},coro:{canta:['canta1','canta2','canta3']},sastre:{cose:['cose1','cose2']},tambor:{marca:['marca1','marca2']}};
const dmUlt={};let dmVozT=0,dmSubT=0;
// el subtítulo va en un letrero propio (no en la barra) para no tapar el aviso de lo que hizo el demonio
function dmSub(n,t,ms){try{let e=document.getElementById('cDmSub');if(!e){e=document.createElement('div');e.id='cDmSub';e.style.cssText='position:fixed;left:50%;top:37.5vh;transform:translate(-50%,-50%);max-width:min(52vw,500px);padding:.3em .8em;background:rgba(10,8,7,.84);border:1px solid rgba(190,60,40,.55);border-radius:.35em;color:#ffb38a;font:italic 600 clamp(12px,2.6vh,19px)/1.2 Georgia,serif;text-align:center;z-index:9000;pointer-events:none;text-shadow:0 0 .5em #000;transition:opacity .35s';document.body.appendChild(e)}
 e.innerHTML='<b style="font-style:normal;color:#e9dcc0;letter-spacing:.06em">'+esc(TR(n)).toUpperCase()+'</b> · «'+esc(t)+'»';e.style.opacity='1';clearTimeout(dmSubT);dmSubT=setTimeout(()=>{e.style.opacity='0'},ms)}catch(e){}}
function dmHabla(n,k,fuerza){if(!T.demVoz||turbo||!C)return null;const d=DM_K[n];if(!d)return null;const t=performance.now();if(!fuerza&&t<dmVozT)return null;const alt=(DM_ALT[d]||{})[k];let kk=k;if(alt){const i=dmUlt[d+k]=((dmUlt[d+k]==null?-1:dmUlt[d+k])+1)%alt.length;kk=alt[i]}
 const x=(DM_TX[d]||{})[kk],tm=(DM_VT[d]||{})[kk];if(!x||!tm)return null;const dur=(tm[1]-tm[0])*1000;dmVozT=t+dur-700;
 dmSub(n,D(x[0],x[1]),dur+600);C.dmDijo={n,k:kk};if(T.voces&&H.vozTramo){try{H.vozTramo('voz/dm-'+d+'.mp3',tm[0],tm[1])}catch(e){}}return kk}
function dmPre(n){const d=DM_K[n];if(d&&!turbo&&T.demVoz&&T.voces&&H.precargaVoz){try{H.precargaVoz('voz/dm-'+d+'.mp3')}catch(e){}}}
// --- PASO 4 (etapa 24, 16-dic): las guaridas avisan · la luz del mapa cambia con la hora · volver a un mapa terminado ---
// 1) LAS GUARIDAS AVISAN: antes de entrar se ve la sombra de lo que hay dentro y una frase del Explorador; decides si entras hoy o vuelves con otro pelotón.
const GUA_TX={
 'La Comadrona':['Hay faroles prendidos y nadie que los cuide. Lo que cae ahí dentro no se queda en el suelo: trae fuego.','Lanterns lit and nobody tending them. What falls in there does not stay down: bring fire.'],
 'El Notario':['Se oye una pluma rascando papel, sin parar. Yo no metería a toda una familia junta.','I hear a pen scratching paper, on and on. I would not send a whole family in together.'],
 'El Sastre':['Huele a hilo quemado. Vi una bala rebotarle. Lleva filo.','It smells of burnt thread. I saw a bullet glance off him. Bring blades.'],
 sacristan:['Una campana. Cada vez que suena, llega otro. Y al que la toca no lo alcanzo a ver.','A bell. Each time it rings, another one comes. And I cannot see who rings it.'],
 trapero:['Arrastra un costal lleno de cosas que no son suyas. Ahí dentro no conviene tardarse.','He drags a sack full of things that are not his. It does not pay to linger in there.'],
 gemelos:['Son dos sombras que se mueven igual. Si tumbas a una, no le quites el ojo a la otra.','Two shadows that move as one. Drop one and do not take your eyes off the other.'],
 zancudo:['Camina muy por encima de los demás y el parapeto no le estorba. Lleva fuego.','It walks far above the rest and the parapet does not slow it. Bring fire.'],
 payaso:['Hay música de feria ahí dentro. Y risas chiquitas, muchas.','There is fairground music in there. And small laughs, many of them.']};
function guaAviso(n){const k=n.dm||n.jo,tx=GUA_TX[k]||['Algo vive ahí dentro. No lo alcanzo a ver.','Something lives in there. I cannot make it out.'],im=(Z_EXTRA[n.dm||(JO[n.jo]||{}).z]||{}).img;
 MAPA.guaVer=n.id;modal={no:1,sil:1,img:im,t:D('UNA GUARIDA','A LAIR'),x:`<i>«${D(tx[0],tx[1])}»</i><br><small>${D('— '+esc((P.expl||{}).nom||'el Explorador')+', tu explorador','— '+esc((P.expl||{}).nom||'the Scout')+', your scout')}</small><br><br>${D('Puedes entrar ahora o dejarla para otro día y volver con otro pelotón. Asomarte no gasta nada.','You can go in now or leave it for another day and come back with another squad. Looking costs nothing.')} <button class="chico rojo" data-a="guaEntra">${D('ENTRAR','GO IN')}</button>`};pintar()}
// 3) VOLVER A UN MAPA TERMINADO: al pasar de mapa se guarda el anterior; desde el búnker puedes regresar a recorrer lo que dejaste. Ir cuesta días.
const frenteN=()=>(P&&(P.frente||(P.mapa&&P.mapa.n)))||1;
function hechosGuarda(){if(P&&P.mapa)(P.hechos=P.hechos||{})[P.mapa.n]={mapa:P.mapa,limpios:P.limpios,pos:P.pos}}
function volverLista(){if(!T.volver||!P||!P.mapa||!multi()||P.fin||P.fuera||!P.hechos)return [];return Object.keys(P.hechos).map(Number).filter(k=>k!==P.mapa.n).sort((a,b)=>a-b)}
const volverCuesta=n=>n===frenteN()?T.volverVuelta:T.volverDias;
function volverFalta(n){const h=P.hechos&&P.hechos[n];if(!h)return [0,0,0];const M=h.mapa;return [M.N.filter(x=>x.t!=='ini'&&x.t!=='jefe'&&!h.limpios.includes(x.id)).length,(M.S||[]).filter(s=>!s.v).length,(P.sen||[]).filter(s=>s.mapa===n).length]}
function volverPide(n){if(!volverLista().includes(n))return;const c=volverCuesta(n),f=volverFalta(n),fr=n===frenteN();
 modal={no:1,t:fr?D(`¿REGRESAR AL FRENTE (MAPA ${n})?`,`BACK TO THE FRONT (MAP ${n})?`):D(`¿VOLVER AL MAPA ${n}?`,`GO BACK TO MAP ${n}?`),
  x:(fr?D(`Vuelves a donde dejaste la campaña. Cuesta <b>${c} día${c===1?'':'s'}</b> de marcha.`,`You return to where you left the campaign. It costs <b>${c} day${c===1?'':'s'}</b> of marching.`)
   :D(`Ese mapa ya lo terminaste. Puedes recorrer lo que dejaste: <b>${f[0]}</b> casilla${f[0]===1?'':'s'} sin pisar${f[1]?`, <b>${f[1]}</b> camino${f[1]===1?'':'s'} oculto${f[1]===1?'':'s'} sin encontrar`:''}${f[2]?` y <b>${f[2]}</b> señal${f[2]===1?'':'es'} por cobrar`:''}. Empiezas desde la salida y las casillas ya limpias se cruzan sin pelear. Ir cuesta <b>${c} días</b> de los ${T.dias}; regresar al frente, ${T.volverVuelta}.`,
      `You already finished that map. You can walk what you left: <b>${f[0]}</b> square${f[0]===1?'':'s'} untouched${f[1]?`, <b>${f[1]}</b> hidden path${f[1]===1?'':'s'} unfound`:''}${f[2]?` and <b>${f[2]}</b> signal${f[2]===1?'':'s'} to collect`:''}. You start from the way out and cleared squares are crossed without a fight. Going costs <b>${c} days</b> of the ${T.dias}; returning to the front, ${T.volverVuelta}.`))
   +` <button class="chico rojo" data-a="volverSi" data-id="${n}">${D('SÍ, IR','YES, GO')}</button>`};pintar()}
function volverA(n){n=+n;if(!volverLista().includes(n))return false;const h=P.hechos[n],fr=n===frenteN(),de=P.mapa.n;P.frente=frenteN();hechosGuarda();
 P.dia+=volverCuesta(n);modal=null;if(P.dia>T.dias){acabar('tiempo');return false}
 P.mapa=h.mapa;P.limpios=h.limpios;P.pos=fr?h.pos:'ini';P.hoy=0;P.marcha=0;P.otear=1;MAPA.sx=0;MAPA.sel=null;MAPA.otea=false;MAPA.carta=false;nieblaIni();
 P.nota=[fr?D(`Regresaste al frente: <b>mapa ${n}</b>.`,`You are back at the front: <b>map ${n}</b>.`):D(`Volviste al <b>mapa ${n}</b>. Lo que dejaste sigue ahí.`,`You went back to <b>map ${n}</b>. What you left is still there.`)];
 fase='bunker';guardar();pintar();return true}
function volverBtns(){const L=volverLista();if(!L.length)return '';const f=frenteN();return L.map(n=>`<button data-a="volver" data-id="${n}">${n===f?D(`AL FRENTE · MAPA ${n}`,`TO THE FRONT · MAP ${n}`):D(`VOLVER AL MAPA ${n}`,`BACK TO MAP ${n}`)} <small>−${volverCuesta(n)} ${D('D','D')}</small></button>`).join('')}
// --- DEMONIOS MENORES EN LAS GUARIDAS (etapa 22, 16-dic): cada mapa esconde los suyos en un ramal secreto aparte del jefe oculto ---
// Reparto de Raúl: uno en el mapa 1 y dos en el mapa 2. El Impenitente, El Coro, El Tamborilero y El Huésped se guardan para los mapas 3 a 5.
const DM_GUARIDA={1:['La Comadrona'],2:['El Notario','El Sastre']};
const dmGuaridas=nm=>T.dmGuarida&&T.demMenor?(DM_GUARIDA[nm]||[]):[];
function dmInforme(){const z=C&&C.dmG&&(C.olas||[]).flat(2).find(q=>q.n===C.dmG);if(!z)return '';return `<p><b>${esc(TR(z.n))}</b> · ${D('vida','health')} ${z.max} · ${D('pega','hits')} ${z.atq}. ${D(...((ZC[z.n]||{}).x||['','']))}</p>`}
// --- RASGOS DEL TERRENO (etapa 21, 16-dic): cada puesto tuyo es frente, pozo o alto según el tablero de la casilla ---
// El Tirador rinde en alto; el Mortero y la Ametralladora pesada, en un pozo. Los demás siguen con su puesto preferido de siempre (s.gp).
const RASGO_CL={tirador:'alto',mortero:'pozo',pesada:'pozo'};
const RASGO_N={frente:['el frente','the front'],pozo:['un pozo de retaguardia (cualquiera)','a rear dugout (any)'],alto:['un punto alto: torre, techo o loma','high ground: a tower, a roof or a ridge']};
function tbRasgo(p){return ((tbDe().rasgo||{})[p])||(p>2?'pozo':'frente')}
function rasgoDe(s){return (T.tablero&&T.rasgo&&s&&RASGO_CL[s.cl])||null}
function gpVale(s,pos){if(!s||s.gp==null)return false;const r=rasgoDe(s);return r?tbRasgo(pos)===r:pos===s.gp}
function gpMeta(s){const r=rasgoDe(s);if(!r)return s.gp;const ps=[0,1,2,3,4].filter(p=>tbRasgo(p)===r);return ps.length?(ps.includes(s.gp)?s.gp:ps[0]):null}
// --- TABLERO DE PELEA (etapa 20, 16-dic): el fondo es un terreno pintado con tarimas y cada carta va parada en su tarima ---
// Cada tablero trae sus puestos en píxeles de su imagen: ene = agrupaciones (f frente, a al fondo, t torre) · mio = tus 5 puestos.
const TABLEROS={trinchera:{img:'tab-trinchera',W:2720,H:1530,n:['Trinchera','Trench'],
 x:['Trinchera. Tres puestos al frente tras el parapeto y dos pozos atrás. <b>Sin punto alto:</b> aquí el Tirador no encuentra su puesto preferido (la única torre es del enemigo). <b>Dos pozos:</b> buen sitio para el Mortero y la Ametralladora pesada.','Trench. Three posts up front behind the parapet and two dugouts in the rear. <b>No high ground:</b> the Marksman finds no favorite post here (the only tower is the enemy\'s). <b>Two dugouts:</b> a good spot for the Mortar and the Heavy machine gun.'],
 ene:[{f:[[367,655],[569,655],[765,655]],a:[[554,420],[794,420]],t:[]},{f:[[1160,655],[1360,655],[1560,655]],a:[[1233,420],[1487,420]],t:[]},{f:[[1954,655],[2152,655],[2339,655]],a:[[1924,420]],t:[[2196,185]]}],
 mio:{0:[1108,1070],1:[1360,1070],2:[1611,1070],3:[546,1297],4:[2191,1298]},rasgo:{0:'frente',1:'frente',2:'frente',3:'pozo',4:'pozo'}}};
// ancho de cada carta en % del ancho de la pantalla, y dónde queda su base respecto al centro de la tarima (en «em» de la carta)
// 17-dic 10:44: los 6 tableros nuevos de Raúl (4 terrenos y 3 guaridas, el de Notario incluido). Pelea normal: uno al azar de los 4 terrenos; guarida: el de su demonio.
Object.assign(TABLEROS,{campanarios:{img:'tab-campanarios',W:2720,H:1530,n:["Dos campanarios", "Two bell towers"],x:["Plaza con dos campanarios: <b>el enemigo tiene dos puntos altos</b>. Tu frente va en diagonal; atrás, uno en el sótano (pozo) y otro <b>en alto</b> en el balcón.","A square with two bell towers: <b>the enemy has two high posts</b>. Your front runs in a diagonal; in the rear, one in the cellar (dugout) and one <b>high</b> on the balcony."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[792, 420]], "t": [[549, 227]]}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1232, 420], [1487, 420]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 420]], "t": [[2159, 227]]}],mio:[[797, 1012], [1168, 1067], [1558, 1131], [760, 1368], [2047, 1230]],rasgo:["frente", "frente", "frente", "pozo", "alto"]},
 muralla:{img:'tab-muralla',W:2720,H:1530,n:["Fortín en ruinas", "Ruined fort"],x:["Fortín en ruinas: el enemigo <b>no tiene punto alto</b>. Tú, tres al frente en arco y <b>dos en alto</b> sobre la muralla. Buen sitio para los Tiradores.","A ruined fort: the enemy <b>has no high ground</b>. You get three up front in an arc and <b>two high</b> on the wall. A good spot for Marksmen."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[554, 412], [789, 414]], "t": []}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1228, 414], [1485, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 412], [2164, 412]], "t": []}],mio:[[1107, 1067], [1359, 1025], [1612, 1067], [635, 1256], [2090, 1260]],rasgo:["frente", "frente", "frente", "alto", "alto"]},
 granja:{img:'tab-granja',W:2720,H:1530,n:["Granja", "Farm"],x:["Granja quemada: el enemigo tiene <b>el pajar y el silo</b> en alto. Tú, tres al frente; atrás, uno junto al pozo de agua (pozo) y otro <b>en alto</b> en el carro de heno.","A burned farm: the enemy holds <b>the hayloft and the silo</b>. You get three up front; in the rear, one by the well (dugout) and one <b>high</b> on the hay wagon."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[793, 414]], "t": [[538, 287]]}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1234, 414], [1485, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2212, 277]]}],mio:[[1107, 1067], [1359, 1025], [1612, 1067], [853, 1249], [1952, 1175]],rasgo:["frente", "frente", "frente", "pozo", "alto"]},
 estacion:{img:'tab-estacion',W:2720,H:1530,n:["Estación de tren", "Railway station"],x:["Estación bombardeada: el enemigo tiene el tanque de agua en alto. Tú, tres en el andén y <b>dos en alto</b> sobre los vagones.","A bombed station: the enemy holds the water tower. You get three on the platform and <b>two high</b> on the wagons."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[551, 420], [792, 420]], "t": []}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1487, 420]], "t": [[1246, 216]]}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 420], [2165, 420]], "t": []}],mio:[[1107, 1072], [1360, 1072], [1613, 1072], [784, 1180], [1941, 1180]],rasgo:["frente", "frente", "frente", "alto", "alto"]},
 cementerio:{img:'tab-cementerio',W:2720,H:1530,n:["Cementerio", "Cemetery"],x:["Cementerio de noche: <b>el enemigo tiene dos criptas altas</b>. Tú, tres entre las tumbas; atrás, uno <b>en alto</b> sobre una cripta y otro en una fosa abierta (pozo).","A cemetery at night: <b>the enemy has two high crypts</b>. You get three among the graves; in the rear, one <b>high</b> on a crypt and one in an open grave (dugout)."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[793, 414]], "t": [[567, 251]]}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1224, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1927, 413]], "t": [[2175, 240]]}],mio:[[862, 1076], [1107, 1067], [1612, 1067], [626, 1234], [1985, 1304]],rasgo:["frente", "frente", "frente", "alto", "pozo"]},
 canal:{img:'tab-canal',W:2720,H:1530,n:["El canal", "The canal"],x:["Llano junto al canal: <b>nadie tiene punto alto</b>. Tú, tres tras los sacos y dos pozos atrás. Buen sitio para el Mortero y la Ametralladora pesada.","A flat canal bank: <b>nobody has high ground</b>. You get three behind sandbags and two dugouts in the rear. A good spot for the Mortar and the Heavy machine gun."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[554, 412], [791, 411]], "t": []}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1229, 413], [1495, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413], [2166, 412]], "t": []}],mio:[[1107, 1068], [1360, 1068], [1613, 1066], [760, 1293], [1941, 1285]],rasgo:["frente", "frente", "frente", "pozo", "pozo"]},
 entidad:{img:'tab-entidad',W:2720,H:1530,cap:1,n:["La puerta", "The door"],x:["La Entidad espera en medio, en el umbral de la puerta. El enemigo tiene la columna rota en alto. Tú, tres tras los bloques caídos y dos atrás en islas de piedra (pozos).","The Entity waits in the middle, on the threshold of the door. The enemy holds the high broken column. You get three behind fallen blocks and two in the rear on stone islands (dugouts)."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1357, 760]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[2180, 420]], "t": [[1890, 196]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [833, 1297], [1887, 1297]],rasgo:["frente", "frente", "frente", "pozo", "pozo"]},
 legion:{img:'tab-legion',W:2720,H:1530,cap:1,n:["El periódico", "The newspaper"],x:["Legión espera en medio, frente a los espejos. El enemigo tiene un puesto alto arriba de la rotativa. Tú, tres tras las pacas de periódico y dos atrás entre rollos de papel (pozos).","Legion waits in the middle, before the mirrors. The enemy has a high post on top of the press. You get three behind newspaper bales and two in the rear among paper rolls (dugouts)."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1377, 668]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[2212, 417]], "t": [[1964, 206]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [905, 1370], [1800, 1370]],rasgo:["frente", "frente", "frente", "pozo", "pozo"]},
 azazel:{img:'tab-azazel',W:2720,H:1530,cap:1,n:["El salón de baile", "The ballroom"],x:["Azazel espera en medio de la pista, entre sombras. El enemigo tiene el palco en alto. Atrás tienes un puesto <b>en alto</b> en la tarima de la orquesta y otro tras las columnas caídas (pozo).","Azazel waits in the middle of the dance floor, among shadows. The enemy holds the high box. In the rear you get one <b>high</b> post on the band stand and one behind fallen columns (dugout)."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1357, 681]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2429, 283]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [512, 1304], [2190, 1297]],rasgo:["frente", "frente", "frente", "pozo", "alto"]},
 mammon:{img:'tab-mammon',W:2720,H:1530,cap:1,n:["La playa de las placas", "The beach of tags"],x:["Mammon espera en medio, sobre su montón de placas. El enemigo tiene un puesto alto en el búnker. Tú, tres al frente tras los sacos y dos hoyos en la arena (pozos).","Mammon waits in the middle, on his heap of dog tags. The enemy has a high post on the bunker. You get three up front behind sandbags and two holes in the sand (dugouts)."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1360, 624]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2170, 277]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [728, 1315], [1959, 1315]],rasgo:["frente", "frente", "frente", "pozo", "pozo"]},
 abaddon:{img:'tab-abaddon',W:2720,H:1530,cap:1,n:["La acería", "The steel mill"],x:["Abaddon espera en medio, al borde del abismo. El enemigo tiene la grúa en alto. Tú, tres tras las placas de acero y dos atrás tras los vagones volcados (pozos).","Abaddon waits in the middle, at the edge of the abyss. The enemy holds the high gantry. You get three behind steel plates and two in the rear behind overturned wagons (dugouts)."],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1359, 645]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2201, 190]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [1075, 1318], [1645, 1318]],rasgo:["frente", "frente", "frente", "pozo", "pozo"]},
 crateres:{img:'tab-crateres',W:2720,H:1530,n:["Cráteres","Craters"],x:['Campo de embudos. Tres al frente tras los sacos y dos atrás metidos en cráteres (pozos). <b>Sin punto alto para ti</b>; el enemigo tiene un puesto arriba del tanque destrozado. Buen sitio para el Mortero y la Ametralladora pesada.','A field of shell craters. Three up front behind sandbags and two in the rear down in craters (dugouts). <b>No high ground for you</b>; the enemy has a post on top of the wrecked tank. A good spot for the Mortar and the Heavy machine gun.'],ene:[{"f":[[386,655],[569,655],[766,655]],"a":[[552,413],[792,414]],"t":[]},{"f":[[1159,655],[1360,655],[1561,655]],"a":[[1234,414],[1486,414]],"t":[]},{"f":[[1955,655],[2153,655],[2339,655]],"a":[[1924,413]],"t":[[2180,206]]}],mio:[[1107,1070],[1360,1071],[1613,1070],[845,1321],[1881,1321]],rasgo:["frente","frente","frente","pozo","pozo"]},
 sastre:{img:'tab-sastre',W:2720,H:1530,cap:1,n:["Sótano del Sastre", "The Tailor’s cellar"],x:['Guarida del Sastre: un sótano de ladrillo. Él espera en la mesa de corte, en medio. Tú, tres al frente y dos pozos de ladrillo atrás. <b>Sin punto alto para ti</b>.','The Tailor’s lair: a brick cellar. He waits on the cutting table in the middle. You get three up front and two brick pits in the rear. <b>No high ground for you</b>.'],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1359, 634]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2212, 277]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [548, 1297], [2187, 1297]],rasgo:["frente", "frente", "frente", "pozo", "pozo"]},
 notario:{img:'tab-notario',W:2720,H:1530,cap:1,n:["Archivo del Notario", "The Notary’s archive"],x:['Guarida del Notario: el archivo quemado del ayuntamiento. Él espera en el atril, en medio. Atrás, uno tras el escritorio (pozo) y otro <b>en alto</b>, en el descanso de la escalera.','The Notary’s lair: the burned town-hall archive. He waits at the lectern in the middle. In the rear, one behind the desk (dugout) and one <b>on high ground</b>, on the stair landing.'],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1398, 660]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2170, 250]]}],mio:[[1107, 1067], [1360, 1067], [1612, 1066], [750, 1297], [2046, 1324]],rasgo:["frente", "frente", "frente", "pozo", "alto"]},
 comadrona:{img:'tab-comadrona',W:2720,H:1530,cap:1,n:["Hospital de la Comadrona", "The Midwife’s hospital"],x:['Guarida de la Comadrona: un hospital de campaña de noche. Ella espera en la tarima del centro. Tú, tres al frente y dos trincheras atrás. <b>Sin punto alto para ti</b>.','The Midwife’s lair: a field hospital at night. She waits on the middle platform. You get three up front and two trenches in the rear. <b>No high ground for you</b>.'],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1359, 630]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2191, 206]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [550, 1298], [2198, 1300]],rasgo:["frente", "frente", "frente", "pozo", "pozo"]},
 ruinas:{img:'tab-ruinas',W:2720,H:1530,n:["Ruinas", "Ruins"],x:['Ruinas de un pueblo. Tres al frente en la calle y dos atrás: uno en un sótano (pozo) y otro <b>en alto</b>, sobre la escalera de piedra. Buen sitio para el Tirador; el enemigo también tiene un segundo piso.','Village ruins. Three up front on the street and two in the rear: one in a cellar (dugout) and one <b>on high ground</b>, on the stone stairs. A good spot for the Marksman; the enemy has a second floor too.'],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2239, 225]]}],mio:[[1107, 1077], [1362, 1077], [1610, 1077], [718, 1362], [2186, 1210]],rasgo:["frente", "frente", "frente", "pozo", "alto"]},
 loma:{img:'tab-loma',W:2720,H:1530,n:["Loma", "Ridge"],x:['Loma pelada: el enemigo tiene la cresta y una torre. Tú, tres tras los sacos y dos pozos atrás. <b>Sin punto alto para ti</b>: buen sitio para el Mortero y la Ametralladora pesada.','A bare ridge: the enemy holds the crest and a tower. You get three behind sandbags and two dugouts in the rear. <b>No high ground for you</b>: a good spot for the Mortar and the Heavy machine gun.'],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2181, 190]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [547, 1298], [2194, 1300]],rasgo:["frente", "frente", "frente", "pozo", "pozo"]},
 pinar:{img:'tab-pinar',W:2720,H:1530,n:["Pinar", "Pine wood"],x:['Pinar con niebla. Tres al frente tras los troncos; atrás, un pozo junto a un tocón y un <b>puesto de caza en alto</b>. El enemigo también tiene uno en un árbol.','A foggy pine wood. Three up front behind the logs; in the rear, a dugout by a stump and a <b>hunter’s stand on high ground</b>. The enemy has one up a tree too.'],ene:[{"f": [[386, 655], [569, 655], [766, 655]], "a": [[552, 413], [792, 414]], "t": []}, {"f": [[1159, 655], [1360, 655], [1561, 655]], "a": [[1234, 414], [1486, 414]], "t": []}, {"f": [[1955, 655], [2153, 655], [2339, 655]], "a": [[1924, 413]], "t": [[2159, 174]]}],mio:[[1107, 1068], [1360, 1070], [1613, 1070], [840, 1365], [1982, 1065]],rasgo:["frente", "frente", "frente", "pozo", "alto"]}});
const TB_JEFE={hurtador:'mammon',heraldo:'abaddon',acechador:'azazel',espejo:'legion',entidad:'entidad'},TB_AZAR=['trinchera','ruinas','loma','pinar','crateres','campanarios','muralla','granja','estacion','cementerio','canal'],TB_DM={'La Comadrona':'comadrona','El Notario':'notario','El Sastre':'sastre'};
const TB_PELEA={combate:1,elite:1,rescate:1};
function tbNodo(nd){if(!T.exTer||!T.tablero||!T.tbVaria||!nd||!TB_PELEA[nd.t])return null;if(!nd.tb||!TABLEROS[nd.tb])nd.tb=elige(TB_AZAR);return nd.tb}
const tbCuenta=k=>{const r=(TABLEROS[k]||{}).rasgo||{},c={frente:0,pozo:0,alto:0};[0,1,2,3,4].forEach(p=>c[r[p]||(p>2?'pozo':'frente')]++);return c};
function tbCorto(k){const c=tbCuenta(k),t=TABLEROS[k];return D(t.n[0],t.n[1])+' · '+(c.alto?D(c.alto===1?'1 alto':c.alto+' altos',c.alto===1?'1 high':c.alto+' high'):D('sin alto','no high'))+(c.pozo?', '+D(c.pozo===1?'1 pozo':c.pozo+' pozos',c.pozo===1?'1 dugout':c.pozo+' dugouts'):'')}
const terNodo=nd=>{if(!P||P.limpios.includes(nd.id)||!conoce(nd))return '';const k=tbNodo(nd);return k?tbCorto(k):''};
// lo que el Explorador dice del terreno, según a quién llevas (solo texto; hombre y mujer con frases distintas)
const EX_TER={h:{sinAlto:[['No hay dónde subir, sargento. El Tirador va a pelear a ras de suelo.','Nowhere to climb, Sarge. The Marksman fights at ground level.'],['Ni una torre, ni un techo. Al francotirador no le va a gustar.','Not a tower, not a roof. The sniper won\'t like it.']],
  alto:[['Hay un punto alto de nuestro lado. Sube al Tirador ahí.','There\'s high ground on our side. Put the Marksman up there.'],['Desde ese alto se ve todo. Es del Tirador.','You can see everything from up there. That spot\'s the Marksman\'s.']],
  pozo:[['Hay pozos atrás. Buen sitio para la pieza pesada.','There are dugouts in the rear. Good spot for the heavy piece.'],['Atrás hay hoyos hondos. Ahí el mortero no se mueve.','Deep holes in the rear. The mortar won\'t budge from there.']],
  sinPozo:[['Atrás no hay dónde meter la pieza pesada, sargento.','Nowhere in the rear to dig in the heavy piece, Sarge.'],['Todo es terreno alto atrás. El mortero va a quedar al descubierto.','It\'s all high ground in the rear. The mortar will be out in the open.']]},
 m:{sinAlto:[['Busqué una altura para el Tirador. No hay ninguna.','I looked for high ground for the Marksman. There isn\'t any.'],['Todo plano, sargento. Nuestro tirador va a quedar a la vista.','Flat as a table, Sarge. Our sniper will be in plain sight.']],
  alto:[['Te encontré un buen alto para el Tirador. Úsalo.','I found you good high ground for the Marksman. Use it.'],['Hay altura de nuestro lado. El Tirador la va a agradecer.','We\'ve got height on our side. The Marksman will thank us.']],
  pozo:[['Atrás hay un hoyo hondo. Ahí cabe la pieza pesada.','There\'s a deep hole in the rear. The heavy piece fits there.'],['Los pozos de atrás aguantan. Mete ahí al de la pesada.','The rear dugouts will hold. Put the heavy gunner there.']],
  sinPozo:[['Ni un pozo atrás. El mortero va a quedar expuesto.','Not one dugout in the rear. The mortar will be exposed.'],['No hay dónde enterrar la pesada. Tendrá que pelear arriba.','Nowhere to bury the heavy gun. It\'ll have to fight up top.']]}};
function terDice(){if(!C||!T.exTer||!T.tablero||!T.rasgo||C.dmG||C.tipo==='jefe')return '';if(C.terTx===undefined){const c=tbCuenta(tbCual()),van=C.orden.map(id=>P.plantel.find(s=>s.id===id)).filter(Boolean),L=EX_TER[exM()?'m':'h'],k=[];
  if(van.some(s=>RASGO_CL[s.cl]==='alto'))k.push(c.alto?'alto':'sinAlto');if(van.some(s=>RASGO_CL[s.cl]==='pozo'))k.push(c.pozo?'pozo':'sinPozo');
  C.terTx=k.length?elige(L[elige(k)]):null}
 return C.terTx?`<p class="exTer">${D('«'+C.terTx[0]+'»','“'+C.terTx[1]+'”')}</p>`:''}
function tbCual(){if(!C)return 'trinchera';if(!C.tbK||!TABLEROS[C.tbK])C.tbK=C.dmG?(TB_DM[C.dmG]||'trinchera'):C.tipo==='jefe'&&T.tbJefe&&TB_JEFE[demDef().anom]?TB_JEFE[demDef().anom]:(tbNodo(P&&P.mapa?nodo(C.nodo):null)||(T.tbVaria?elige(TB_AZAR):'trinchera'));return C.tbK}
const TB={aJ:8.2,aF:6.4,aA:5.8,aT:5.4,aM:7.4,aR:7.0,bF:.75,bA:-1.6,bT:2.1,bM:1};
const tbDe=()=>TABLEROS[tbCual()]||TABLEROS.trinchera;
const TB_MAXG=9;
// Más agrupaciones que zonas del tablero: cada una toma un carril de tarimas del frente (en orden, de izquierda a derecha);
// sus «al fondo» van a las tarimas de la terraza más cercanas y la torre es para el «en alto» más cercano a ella.
function tbReparte(B,PS){const F=[].concat(...B.ene.map(e=>e.f)).sort((a,b)=>a[0]-b[0]),A=[].concat(...B.ene.map(e=>e.a)),TT=[].concat(...B.ene.map(e=>e.t)),n=PS.length;let u=0;
 const dem=PS.map(q=>Math.max(1,q.fr.length)),sob=F.length-dem.reduce((x,y)=>x+y,0);
 // si sobran tarimas, los carriles se reparten a lo ancho con huecos entre ellos; si faltan, se aprietan y los que no caben se escalonan
 const L=PS.map((q,i)=>{let ini,take;if(sob>=0){ini=dem.slice(0,i).reduce((x,y)=>x+y,0)+(n>1?Math.floor(sob*i/(n-1)):Math.floor(sob/2));take=dem[i]}else{ini=u;take=Math.max(1,Math.min(dem[i],F.length-u-(n-i-1)))}u=ini+take;const f=F.slice(ini,ini+take);return {f:f.length?f:[F[F.length-1]],a:[],t:[]}});
 const cx=l=>l.f.reduce((s,p)=>s+p[0],0)/l.f.length,libre=A.slice(),cerca=(x,k)=>{const o=[];for(let j=0;j<k&&libre.length;j++){libre.sort((p,q)=>Math.abs(p[0]-x)-Math.abs(q[0]-x));o.push(libre.shift())}return o};
 TT.forEach(tp=>{const c=L.map((l,i)=>[i,Math.abs(cx(l)-tp[0])]).filter(([i,d])=>PS[i].al.length&&!L[i].t.length&&d<B.W*.16).sort((a,b)=>a[1]-b[1])[0];if(c)L[c[0]].t=[tp]})   // la torre solo si queda cerca de su carril
 L.forEach((l,i)=>{const k=PS[i].fo.length+(l.t.length?0:PS[i].al.length);if(k){l.a=cerca(cx(l),k);if(!l.a.length)l.a=[A.slice().sort((p,q)=>Math.abs(p[0]-cx(l))-Math.abs(q[0]-cx(l)))[0]]}});return L}
// la caja de una agrupación cuando sus cartas andan sueltas sobre el tablero
function grpRect(g){if(!raiz.classList.contains('tbOn'))return g.getBoundingClientRect();const R=[...g.querySelectorAll('.ft.z')].map(e=>e.getBoundingClientRect());if(!R.length)return g.getBoundingClientRect();
 const l=Math.min(...R.map(r=>r.left)),t=Math.min(...R.map(r=>r.top)),r=Math.max(...R.map(r=>r.right)),b=Math.max(...R.map(r=>r.bottom));return {left:l,top:t,right:r,bottom:b,width:r-l,height:b-t,x:l,y:t}}
const tbVa=()=>!!(T.tablero&&C&&fase==='pelea'&&!turbo&&C.grupos.filter(g=>g.some(z=>z.hp>0)).length<=TB_MAXG&&!joPend()&&(!!(T.tbJefe&&C.tipo==='jefe'&&TB_JEFE[demDef().anom])||!C.grupos.some(g=>g.some(z=>z.jefe&&z.hp>0))));   // los jefes tendrán su propio tablero: mientras, su pelea se ve como antes

// 17-dic: en los tableros con tarima grande (B.cap), la agrupación del jefe o del demonio de la guarida va ahí; las demás se reparten en el resto
function tbLanes(B,GS,PS){const cap=B.cap!=null&&C?GS.findIndex(g=>[...g.querySelectorAll('.ft.z')].some(e=>{const z=zPorId(e.dataset.id);return !!z&&(z.jefe||(!!C.dmG&&z.n===C.dmG))})):-1;
 if(cap<0)return GS.length<=B.ene.length?GS.map((g,i)=>B.ene[i]):tbReparte(B,PS);
 const B2=Object.assign({},B,{ene:B.ene.filter((e,i)=>i!==B.cap)}),ix=GS.map((g,i)=>i).filter(i=>i!==cap),P2=ix.map(i=>PS[i]),L2=ix.length<=B2.ene.length?ix.map((i,j)=>B2.ene[j]):tbReparte(B2,P2),L=[];
 ix.forEach((i,j)=>{L[i]=L2[j]});L[cap]=Object.assign({},B.ene[B.cap],{big:1});return L}
function tbMonta(){const on=tbVa();raiz.classList.toggle('tbOn',on);if(!on)return 0;const B=tbDe(),W=innerWidth,H=innerHeight;raiz.style.setProperty('--tbimg','url('+artArch(B.img)+')');
 const zs0=raiz.querySelector('.cTab>.cZ .ft.z'),p0=raiz.querySelector('.cTab>.cS>.pto');if(!p0)return 0;
 // cuánto mide una carta por cada px de letra (se mide una vez por pintada)
 const mide=(e,k)=>{const c=TB.med||(TB.med={});if(c[k]&&c[k].w===W)return c[k].r;if(!e)return [6.4,8.5];e.style.fontSize='10px';const r=[e.offsetWidth/10,e.offsetHeight/10];if(r[0]>1)c[k]={w:W,r};return r[0]>1?r:[6.4,8.5]},kz=mide(zs0,'z'),kp=mide(p0,'p');let n=0;
 const pon=(e,p,pct,z,base,k,dx,dy)=>{const w=pct/100*W,fs=w/k[0];e.style.position='fixed';e.style.margin='0';e.style.fontSize=fs+'px';e.style.left=(p[0]/B.W*W-w/2+(dx||0)*w)+'px';e.style.top=(p[1]/B.H*H+base*fs-k[1]*fs+(dy||0)*fs)+'px';e.style.zIndex=z;n++};
 // si llegan más de los que caben, la segunda tanda se escalona medio paso adelante de las tarimas
 const fila=(els,ps,pct,z,base)=>{const m=ps.length;if(m)els.forEach((e,i)=>{const t=Math.floor(i/m);pon(e,ps[i%m],pct,z+i,base,kz,t*.5,t*1.7)})};
 const GS=[...raiz.querySelectorAll('.cTab>.cZ .grp')],PS=GS.map(g=>{const zs=[...g.querySelectorAll('.ft.z')],al=zs.filter(e=>e.classList.contains('tbAlto')),fo=zs.filter(e=>e.classList.contains('fon')&&!al.includes(e));return {al,fo,fr:zs.filter(e=>!fo.includes(e)&&!al.includes(e))}}),LS=tbLanes(B,GS,PS),muchos=GS.length>B.ene.length;
 GS.forEach((g,i)=>{const L=LS[i];if(!L)return;const {al,fo,fr}=PS[i];
  fila(fr,L.f,L.big?TB.aJ:TB.aF,30,TB.bF);
  if(L.t.length){fila(fo,L.a,TB.aA,20,TB.bA);fila(al,L.t,TB.aT,10,TB.bT)}else fila(fo.concat(al),L.a,TB.aA,20,TB.bA);
  const gl=g.querySelector('.gl');if(gl){gl.style.left=(L.f.reduce((a,p)=>a+p[0],0)/L.f.length/B.W*W)+'px';gl.style.top=(.478*H)+'px';gl.classList.toggle('tbAng',muchos);gl.style.maxWidth=muchos?Math.max(L.f.length*TB.aF*1.15,TB.aF*1.25)/100*W+'px':''}});
 raiz.querySelectorAll('.cTab>.cS>.pto').forEach(e=>{const q=+e.dataset.p,p=B.mio[q];if(p)pon(e,p,q>2?TB.aR:TB.aM,q>2?45:40,TB.bM,kp)});return n}
addEventListener('resize',()=>{try{if(P&&fase==='pelea'&&T.tablero)tbMonta()}catch(e){}});
function fondoPon(){if(!C||!T.fondo)return;let n=0;
 for(const g of C.grupos){const nu=g.filter(z=>z.hp>0&&!z.fp);if(!nu.length)continue;nu.forEach(z=>{z.fp=1});
  for(const z of nu){if(z.jefe||JO_Z[z.n]||z.prov>0||z.tierra)continue;const k=kz0(z);if(!FONDO_K.some(q=>k[q]))continue;if(!g.some(x=>x!==z&&x.hp>0&&!x.fondo))continue;if(g.filter(x=>x.hp>0&&x.fondo).length>=(g.filter(x=>x.hp>0).length>=5?2:1))continue;z.fondo=1;n++;if(T.alto&&ALTO_K.some(q=>k[q])&&Math.random()<T.altoP)z.alto=1}}
 if(n){P.stats.fondo=(P.stats.fondo||0)+n;if(!C.fondoVisto){C.fondoVisto=1;if(!T.tablero)aviso(D('Hay enemigos al fondo: mientras viva su frente solo les llegan Tiradores, Mortero, Bazuquero, Ametralladora pesada y tu rifle. Los que mandan no pegan desde ahí; los que disparan de lejos, sí.','Enemies in the rear: while their front stands only Marksmen, the Mortar, the Bazooka, the Heavy machine gun and your rifle can reach them. Those who command do not strike from there; those who shoot from afar do.'))}}}
function zSinR(z){return z.sinR!=null&&(C.fz||0)<=z.sinR+1}
function zCalla(z){return z.calla!=null&&(C.fz||0)<=z.calla+1}
const esCur=u=>!!u&&!u.pancho&&!!(CL[u.cl]||{}).cura,esCarga=u=>!!u&&!u.pancho&&!!(CL[u.cl]||{}).gran;
const hayTel=()=>!!C&&enPie().some(u=>!u.pancho&&CL[u.cl].linea);
const noAlcTx=u=>!u.pancho&&SOLO_ATRAS[u.cl]?D('Desde el frente no puede emplazar su arma. Muévelo atrás.','He cannot set up his weapon at the front. Move him to the rear.'):D('Desde atrás su arma no alcanza. Muévelo al frente.','His weapon cannot reach from the rear. Move him to the front.');
// por qué este tipo no puede disparar ahora: [aviso, letrero corto]
function tipoNo(u){if(!u||u.pancho||!C)return null;const cl=CL[u.cl];
 if(cl.rec&&u.rec===C.ronda)return [D(`${corto(u.s.nom)} está recargando la bazuca: dispara la siguiente ronda.`,`${corto(u.s.nom)} is reloading the bazooka: he fires next round.`),D('RECARGA','RELOADING')];
 if(cl.monta&&(u.entro===C.ronda||u.movR===C.ronda))return [D(`${corto(u.s.nom)} está emplazando la ametralladora: dispara la siguiente ronda.`,`${corto(u.s.nom)} is setting up the machine gun: he fires next round.`),D('EMPLAZA','SETTING UP')];
 return null}
// el +1 del Guía a los que mueve
const tipD=(u,area)=>{if(!u||u.pancho||!C||u.guiaR!==C.ronda)return 0;const b=C.guiaB||1;return area?carMit(b):b};
const tipFila=(u,L,area)=>{const g=tipD(u,area);if(g)L.push(['+'+g,D('lo movió el Guía','moved by the Guide')])};
function tipoAntes(u,z,ct){if(ct.sinR)z.sinR=C.fz||0;if(ct.arde){z.quema=Math.max(z.quema||0,ct.arde+(tiene(u,'tierra')?1:0));z.crem=1;if(tieneP(u,'mechalenta'))z.qmas=1}}
async function tipoTras(u,z,ct,g0){
 if(ct.salp){for(const x of g0)if(x!==z&&x.hp>0)await golpe(x,ct.salp,'expl');if(tiene(u,'metralla')&&g0.some(x=>x.hp<=0))for(const x of g0)if(x.hp>0)await golpe(x,2,'expl')}
 if(ct.salp&&z.alto&&z.hp>0){z.alto=0;z.fondo=0;P.stats.tumbados=(P.stats.tumbados||0)+1;if(!turbo)splat(z.id,D('CAE AL FRENTE','KNOCKED DOWN'),'txt')}
 if(ct.rec){if(tiene(u,'segundo')&&!u.seg2)u.seg2=1;else u.rec=C.ronda+1}
 if(ct.sang&&z.hp>0)z.sang=T.sangZR;
 if(ct.calla&&z.hp>0){z.supr=Math.max(z.supr||0,tiene(u,'cinta')?3:2);if(!z.jefe&&!z.elite){z.calla=C.fz||0;if(!turbo&&ESP_K.some(k=>kz0(z)[k]))splat(z.id,D('CALLADO','SILENCED'),'txt')}}}
// Mortero: la granada queda en el aire y cae al empezar tu siguiente turno (con Espoleta corta, al terminar el tuyo)
async function morPone(u,z,g0){(C.mort=C.mort||[]).push({u,z,g:g0.slice()});g0.forEach(x=>{x.mor=(x.mor||0)+1});P.stats.morteros=(P.stats.morteros||0)+1;son(sVuelta);if(!turbo){splat('u'+u.s.id,D('¡FUEGO!','FIRE!'),'txt');await espera(260)}
 aviso(tiene(u,'espoleta')?D(`${corto(u.s.nom)} suelta la granada de mortero: cae al terminar tu turno.`,`${corto(u.s.nom)} drops the mortar round: it lands when your turn ends.`):D(`${corto(u.s.nom)} suelta la granada de mortero: cae al empezar tu siguiente turno.`,`${corto(u.s.nom)} drops the mortar round: it lands at the start of your next turn.`))}
async function morCae(solo){const L=C.mort||[],va=L.filter(m=>!solo||tiene(m.u,'espoleta'));C.mort=L.filter(m=>!va.includes(m));
 for(const m of va){if(!C||P.fin)return;const u=m.u,ref=[m.z].concat(m.g).find(x=>x.hp>0&&vivos().includes(x));m.g.forEach(x=>{x.mor=Math.max(0,(x.mor||0)-1)});if(!ref)continue;const g=(grupoDe(ref)||[ref]).filter(x=>x.hp>0&&!x.tierra);if(!g.length)continue;
  C.quien=u;C.area=1;aviso(D(`Cae la granada de mortero de ${corto(u.s.nom)}.`,`${corto(u.s.nom)}'s mortar round lands.`));pintar();await fxArea('u'+u.s.id,g,'granadero');const dA=dArea(u)+(C.morMas||0);
  for(const x of g)await golpe(x,Math.max(0,dA+carZ(u,x,1)+prZ(u,x,1)),'expl');
  if(tiene(u,'metralla')&&g.some(x=>x.hp<=0))for(const x of g)if(x.hp>0)await golpe(x,2,'expl');
  if(tieneP(u,'onda'))g.forEach(x=>{if(x.hp>0)x.supr=(x.supr||0)+1});
  C.area=0;C.quien=null}}
// Subfusilero: dos ráfagas, las dos al mismo o una a cada uno de los dos entre los que apuntó
async function dosRaf(u,z,rep,g0,yo){const ot=rep&&rep.otro&&rep.otro.hp>0&&g0.includes(rep.otro)&&rep.otro!==z?rep.otro:null,bl=[z,ot||z];
 if(ot)PAR=[z,ot];await fxTiro(yo,ot?[z,ot]:[z],'fusil',SON_CL[u.cl]||SON_CL[famDe(u.cl)]);
 for(let i=0;i<2;i++){let x=bl[i];if(x.hp<=0)x=g0.find(q=>q.hp>0);if(!x)break;await golpe(x,danoA(u,x,CL[u.cl].d,'bala'),'bala');prUnTiro(u,x)}PAR=null}
// Practicante y Capellán: lo que su cura trae de más
function capUtil(u,v){return !!CL[u.cl].nombra&&(v.pancho||enPie().some(x=>(x.pos<3)===(u.pos<3)&&conEstado(x)))}
function tipoCura(u,v,td){const cl=CL[u.cl];if(td&&cl.sinCruz&&v.s.graves>0){v.s.graves--;P.stats.sinCruz=(P.stats.sinCruz||0)+1}
 if(!cl.nombra)return;if(v.pancho&&!tendido(v)){v.pancho=false;P.stats.nombrados=(P.stats.nombrados||0)+1;if(!turbo){const id='u'+v.s.id;setTimeout(()=>{onda(id,'#8cff6e');splat(id,corto(v.s.nom).toUpperCase()+'!','txt')},260)}}
 enPie().filter(x=>x!==v&&(x.pos<3)===(u.pos<3)).forEach(x=>{if(limpiaEst(x)&&!turbo)splat('u'+x.s.id,D('LIMPIO','CLEAN'),'cura')})}
// Parapetero: cubre a un vecino (u.cub = el puesto cubierto). Solo: al más herido de los que tiene al lado; con CUBRIR cambias de vecino.
function ppTodos(){if(!C)return;for(const u of enPie()){if(u.pancho||!CL[u.cl].cubre)continue;const c=ADY[u.pos].map(p=>enPie().find(x=>x.pos===p&&x!==u)).filter(x=>x);if(!c.length){u.cub=null;continue}if(c.some(x=>x.pos===u.cub))continue;u.cub=c.sort((a,b)=>a.s.hp/a.s.hpMax-b.s.hp/b.s.hpMax)[0].pos}}
function ppCicla(u){if(!u||u.pancho||!CL[u.cl].cubre||C.turnoZ)return;const c=ADY[u.pos].filter(p=>enPie().some(x=>x.pos===p&&x!==u));if(!c.length){aviso(D('No tiene a nadie al lado a quien cubrir.','He has nobody beside him to cover.'));return}
 u.cub=c[(c.indexOf(u.cub)+1)%c.length];const v=enPie().find(x=>x.pos===u.cub);son(sVuelta);aviso(D(`${corto(u.s.nom)} cubre a ${v.pancho?'Pancho':corto(v.s.nom)}: los golpes que iban para él los recibe el escudo.`,`${corto(u.s.nom)} covers ${v.pancho?'Pancho':corto(v.s.nom)}: hits meant for him land on the shield.`))}
const cubDe=u=>C&&enPie().find(x=>x!==u&&!x.pancho&&CL[x.cl].cubre&&x.cub===u.pos&&ADY[x.pos].includes(u.pos));
function ppDesvia(obj,z){if(!obj)return obj;const p=cubDe(obj);if(!p)return obj;P.stats.cubre=(P.stats.cubre||0)+1;xpDa(p,T.xpApoyo,'apoyo');if(!turbo)splat('u'+p.s.id,D('CUBRE','COVERS'),'txt');return p}
// al empezar cada turno tuyo: el Parapetero revisa a quién cubre y el Minador pone su mina
async function rondaTipos(){if(!C)return;ppTodos();
 for(const u of enPie()){if(u.pancho||!CL[u.cl].minas)continue;for(let i=0,n=CL[u.cl].minas+(tiene(u,'dosminas')?1:0);i<n;i++){const v=enPie().filter(x=>x.pos<3&&!x.mina&&!x.pancho).sort((a,b)=>a.s.hp/a.s.hpMax-b.s.hp/b.s.hpMax)[0];if(!v)break;v.mina=1;P.stats.minas=(P.stats.minas||0)+1;if(!turbo)splat('u'+v.s.id,D('MINA','MINE'),'txt')}}}
// Telefonista (robas cartas) y Guía (mueves gratis y con premio): su orden cuesta 1 de Mando como cualquier otra
function tipoOrden(u){if(!u||u.pancho||u.usado||u.s.hp<=0||!C||C.turnoZ)return false;const cl=CL[u.cl];if(!cl.linea&&!cl.guia)return false;
 if(!T.libre&&C.mando<1&&!(C.ronda<=nvP(u,'madrugador'))){aviso(D('No te queda Mando.','No Command left.'));return false}
 cobra(u);u.usado=true;C.sel=null;son(sVuelta);const id='u'+u.s.id;
 if(cl.linea){const n=cl.linea+(tiene(u,'centralita')?1:0);robar(n);P.stats.lineas=(P.stats.lineas||0)+1;if(!turbo)setTimeout(()=>splat(id,'+'+n,'bloq'),40);aviso(D(`${corto(u.s.nom)} levanta el teléfono: robas ${n} cartas.`,`${corto(u.s.nom)} picks up the phone: you draw ${n} cards.`))}
 else{C.guia=(C.guia||0)+cl.guia;C.guiaB=Math.max(C.guiaB||1,1+(tiene(u,'silbato')?1:0));P.stats.guias=(P.stats.guias||0)+1;aviso(D(`${corto(u.s.nom)} toca el silbato: mueve a ${cl.guia} soldados gratis. Los que se muevan hacen ${C.guiaB} más esta ronda.`,`${corto(u.s.nom)} blows the whistle: move ${cl.guia} soldiers for free. Those who move deal ${C.guiaB} more this round.`))}
 return true}
function tipoBot(u){if(u.pancho)return '';const cl=CL[u.cl];return (cl.linea&&!u.usado?`<button class="chico" data-a="tOrden">${D('LÍNEA','LINE')} ●</button>`:'')+(cl.guia&&!u.usado?`<button class="chico" data-a="tOrden">${D('GUIAR','GUIDE')} ●</button>`:'')+(cl.cubre?`<button class="chico" data-a="tCubre">${D('CUBRIR','COVER')}</button>`:'')}
const marcasU=u=>{const tr=trDe(u).length?'<i class="trS"></i>':'';if(u.pancho)return tr;const t=(u.mina?'▲':'')+(cubDe(u)?'◈':'')+(esCarga(u)&&u.gran?'●'.repeat(u.gran):'')+b3MarcaU(u)+dmMarcaU(u);return tr+(t?`<i class="gra">${t}</i>`:'')};
const tipoNoC=u=>{const n=tipoNo(u);return n?n[1]:''};
function tipoPorque(u,e){if(C)trDe(u).forEach(o=>e.push(['ot',D(`Lleva una trampa: ${CARTAS[o.k].n[0]}. ${CARTAS[o.k].x[0].replace(/<[^>]+>/g,'').replace(/^Trampa de soldado\. /,'')}`,`Carries a trap: ${CARTAS[o.k].n[1]}. ${CARTAS[o.k].x[1].replace(/<[^>]+>/g,'').replace(/^Soldier trap\. /,'')}`)]));if(u.pancho||!C)return;const p=cubDe(u),cl=CL[u.cl];if(p)e.push(['ot',D(`Lo cubre ${corto(p.s.nom)}: los golpes que iban para él le pegan al escudo.`,`Covered by ${corto(p.s.nom)}: hits meant for him land on the shield.`)]);
 if(cl.cubre){const v=enPie().find(x=>x.pos===u.cub&&x!==u);e.push(['ot',v?D(`Cubre a ${v.pancho?'Pancho':corto(v.s.nom)}.`,`Covering ${v.pancho?'Pancho':corto(v.s.nom)}.`):D('No cubre a nadie: no tiene a nadie al lado.','Covering no one: nobody beside him.')])}
 const n=tipoNo(u);if(n)e.push(['ot',n[0]]);if(!alcanza(u)&&SOLO_ATRAS[u.cl])e.push(['ot',noAlcTx(u)])}
function fuegoSalta(z,g){if(!z.crem)return;z.crem=0;const nx=(g||[]).find(x=>x!==z&&x.hp>0);if(!nx)return;nx.quema=Math.max(nx.quema||0,T.quemaR);nx.crem=1;P.stats.saltos=(P.stats.saltos||0)+1;if(!turbo)splat(nx.id,D('SALTA EL FUEGO','FIRE JUMPS'),'txt')}
const tagTipoZ=z=>{if(!C)return '';const t=[],k=kz0(z);if(T.fondo&&z.fondo&&!(z.prov>0)){const q=alFondo(z)?(tbVa()?'':D('AL FONDO','REAR')):D('EXPUESTO','EXPOSED');if(q)t.push(q)}if(z.alto&&!tbVa())t.push(D('EN ALTO','UP HIGH'));if(z.mor>0)t.push(D('MORTERO','MORTAR'));if(z.sang>0)t.push(D('SANGRA','BLEEDS')+' '+z.sang);if(zCalla(z)&&ESP_K.some(q=>k[q]))t.push(D('CALLADO','SILENCED'));if(zSinR(z)&&REAC_K.some(q=>k[q]))t.push(D('SIN REACCIÓN','NO REACTION'));return t.length?`<i class="cin s">${t.join(' · ')}</i>`:''};
const famTxt=s=>T.tipos&&s&&FAM[s.cl]?`<p><b>${D('Familia','Family')}:</b> ${D(...FAM_N[FAM[s.cl]])}${FAM[s.cl]!==s.cl?D(` · tipo ${CL[s.cl].n[0]}`,` · ${CL[s.cl].n[1]} type`):D(' · tipo base',' · base type')}.</p>`:'';
function formaAtras(id){const s=P.plantel.find(x=>x.id===id);if(!C||!s||!SOLO_ATRAS[s.cl]||!(C.form[id]<3))return;const lib=[3,4].find(p=>!Object.values(C.form).includes(p));if(lib!=null){C.form[id]=lib;return}
 const o=C.orden.map(i=>P.plantel.find(x=>x.id===i)).filter(x=>x&&x.id!==id&&C.form[x.id]>=3&&!SOLO_ATRAS[x.cl]).sort((a,b)=>(ATRAS[a.cl]?1:0)-(ATRAS[b.cl]?1:0))[0];if(o){const q=C.form[o.id];C.form[o.id]=C.form[id];C.form[id]=q}}
// voces de zombi: nunca dos encimadas (una ráfaga a tres zombis no suena a coro)
let vozUlt=0;
function vozZ(mom,z){if(turbo||!FXK())return;const t=performance.now();if(t-vozUlt<150)return;vozUlt=t;
 try{if(mom==='herido')return void H.sfx('z-herido-'+(1+rnd(4)),null,(z&&(z.jefe||z.elite)?.78:.92)+Math.random()*.16);
  if(z&&z.jefe)return void H.sfx('z-'+(z.anom||'hurtador')+'-'+mom,null,1);
  if(z&&z.n==='El Remendado')return void H.sfx('z-remendado-'+mom,null,1);
  H.sonZ(mom,z?{n:z.n}:null)}catch(e){}}
// --- piezas ---
// partículas: salen de un punto con velocidad (en «u» por segundo), gravedad y vida propias
function parts(x,y,o){if(!FXK())return;const u=medir(),N=Math.max(1,Math.round(o.n*(innerWidth<760?.75:1)));
 for(let i=0;i<N;i++){const a=(o.ang||0)+(Math.random()-.5)*(o.ab==null?6.283:o.ab),v=(o.v[0]+Math.random()*(o.v[1]-o.v[0]))*u,ms=o.ms[0]+Math.random()*(o.ms[1]-o.ms[0]),t=ms/1000,dx=Math.cos(a)*v*t,dy=Math.sin(a)*v*t,g=(o.g||0)*u*t*t,tam=o.tam[0]+Math.random()*(o.tam[1]-o.tam[0]),gi=(o.giro||0)*(Math.random()-.5)*2,s1=o.fin==null?.3:o.fin,op=o.op==null?1:o.op;
  const p=pon('pt '+(o.cls||''),`left:${x+(o.rx?(Math.random()-.5)*o.rx:0)}px;top:${y+(o.ry?(Math.random()-.5)*o.ry:0)}px;width:${tam}em;height:${tam*(o.alto||1)}em;background:${elige(o.col)}`),
   K=f=>({transform:`translate(-50%,-50%) translate(${dx*f}px,${dy*f+g*f*f}px) rotate(${gi*f}deg) scale(${1+(s1-1)*f})`,opacity:f<.55?op:op*(1-(f-.55)/.45),offset:f});
  p.animate([K(0),K(.3),K(.55),K(.8),K(1)],{duration:ms,delay:(o.d0||0)+(o.dl?Math.random()*o.dl:0),easing:'linear'}).finished.then(()=>p.remove(),()=>p.remove())}}
// estallido de cómic: una estrella dentada de color sobre otra de tinta negra
function estrella(x,y,r,o){if(!FXK())return;o=o||{};const n=o.n||9,pts=[];for(let i=0;i<n*2;i++){const a=i/(n*2)*6.283,rr=i%2?.36+Math.random()*.2:.78+Math.random()*.22;pts.push(`${(50+Math.cos(a)*rr*50).toFixed(1)}% ${(50+Math.sin(a)*rr*50).toFixed(1)}%`)}
 const g0=o.giro==null?Math.random()*360:o.giro,mk=(k,bg)=>{const d=pon('est',`left:${x}px;top:${y}px;width:${r*2*k}px;height:${r*2*k}px;background:${bg};clip-path:polygon(${pts.join(',')})`),T0=`translate(-50%,-50%) rotate(`;
  d.animate([{transform:`${T0}${g0}deg) scale(.2)`,opacity:1},{transform:`${T0}${g0}deg) scale(1)`,opacity:1,offset:.3},{transform:`${T0}${g0+9}deg) scale(1.1)`,opacity:1,offset:.62},{transform:`${T0}${g0+14}deg) scale(1.17)`,opacity:0}],{duration:o.ms||220,easing:'ease-out'}).finished.then(()=>d.remove(),()=>d.remove())};
 if(o.tinta!==false)mk(1.18,'#0b0806');mk(1,o.bg||'radial-gradient(circle,#fff 16%,#ffe27a 38%,#ff9a2a 70%,#b93a08)')}
// fogonazo: lengua de fuego dentada que sale del arma hacia el blanco
function fogonazo(x,y,g,k){if(!FXK())return;const u=medir(),L=3.3*k*u,W=2.3*k*u;
 for(const [kk,bg] of [[1.22,'#0b0806'],[1,'linear-gradient(90deg,#fff 12%,#ffe27a 46%,#ff8a1e 88%)']]){const d=pon('fog',`left:${x-Math.cos(g)*(kk-1)*L*.5}px;top:${y-Math.sin(g)*(kk-1)*L*.5}px;width:${L*kk}px;height:${W*kk}px;margin-top:${-W*kk/2}px`);
  d.animate([{transform:`rotate(${g}rad) scale(.3,.6)`,opacity:1},{transform:`rotate(${g}rad) scale(1,1)`,opacity:1,offset:.42},{transform:`rotate(${g}rad) scale(1.14,.65)`,opacity:0}],{duration:75+55*k}).finished.then(()=>d.remove(),()=>d.remove())}}
function traza(ax,ay,bx,by,o){if(!FXK())return;o=o||{};const L=Math.hypot(bx-ax,by-ay),g=Math.atan2(by-ay,bx-ax),al=o.alto||.26,t=pon('trz',`left:${ax}px;top:${ay}px;width:${L}px;transform:rotate(${g}rad);height:${al}em;margin-top:${-al/2}em;${o.css||''}`);
 return t.animate([{clipPath:'inset(0 100% 0 0)',opacity:1},{clipPath:'inset(0 0 0 0)',opacity:1,offset:.5},{clipPath:`inset(0 0 0 ${o.cola==null?88:o.cola}%)`,opacity:0}],{duration:o.ms||150}).finished.then(()=>t.remove(),()=>t.remove())}
function pantalla(bg,op,ms){if(!FXK()||QUIETO)return;const d=pon('pan',`background:${bg}`);d.animate([{opacity:op},{opacity:0}],{duration:ms,easing:'ease-out'}).finished.then(()=>d.remove(),()=>d.remove())}
// el golpe se queda «pegado» un instante (parada) y luego la ficha regresa con rebote
function empuja(id,ang,kb,stop){const e=elId(id);if(!e||!FXK())return;const dx=Math.cos(ang)*kb,dy=Math.sin(ang)*kb,rot=(Math.cos(ang)>=0?1:-1)*Math.min(9,kb*6),tot=stop+280,h=Math.min(.6,Math.max(.04,stop/tot)),T1=`translate(${dx}em,${dy}em) rotate(${rot}deg) scale(${1-.04*kb})`;
 anim(e,[{transform:'translate(0,0) rotate(0deg) scale(1)'},{transform:T1,offset:.02},{transform:T1,offset:h},{transform:`translate(${-dx*.2}em,${-dy*.2}em) rotate(${-rot*.3}deg) scale(1)`,offset:h+(1-h)*.5},{transform:'translate(0,0) rotate(0deg) scale(1)'}],{duration:tot,easing:'ease-out',composite:'add'})}
function retro(A,g,k,ms){anim(A,[{transform:'translate(0,0) rotate(0deg)'},{transform:`translate(${-Math.cos(g)*k}em,${-Math.sin(g)*k}em) rotate(${(Math.cos(g)>=0?-1:1)*k*3}deg)`,offset:.18},{transform:'translate(0,0) rotate(0deg)'}],{duration:ms||220,easing:'ease-out',composite:'add'})}
const tinta=(x,y,ang,k)=>parts(x,y,{n:4+Math.round(k*8),ang,ab:1.1,v:[9,26],g:34,ms:[260,460],tam:[.22,.55],col:['#3a0705','#5a0c08','#120403','#7a120c'],fin:.7});
const chispas=(x,y,ang,k,col)=>parts(x,y,{n:3+Math.round(k*7),ang:ang+3.1416,ab:2.2,v:[14,34],g:26,ms:[160,300],tam:[.12,.24],col:col||['#fff','#ffe27a','#ffb53a'],fin:.2});
const humoP=(x,y,n,k,ang,d0,rr)=>parts(x,y,{n,ang:ang==null?-1.5708:ang,ab:1.4,v:[1.5,5],g:-3,ms:[560,980],tam:[.9*k,1.9*k],col:['rgba(190,185,170,.42)','rgba(120,115,105,.42)','rgba(60,56,50,.5)'],fin:2.3,op:.62,rx:rr||18,ry:(rr||18)*.7,d0:d0==null?90:d0,dl:120});
const llamas=(x,y,n,k,dl)=>parts(x,y,{n,ang:-1.5708,ab:.9,v:[5,13],g:-10,ms:[340,660],tam:[.7*k,1.6*k],col:['#fff3a0','#ffd23a','#ff9a2a','#ff5a1e','#c2300a'],fin:.25,rx:36*k,ry:26*k,dl:dl==null?260:dl,cls:'fl'});
const casquillo=(x,y,ang)=>parts(x,y,{n:1,ang:ang-1.9,ab:.5,v:[12,18],g:70,ms:[380,520],tam:[.16,.2],alto:2.2,col:['#d9b45a','#b88a2e'],giro:900,fin:1,cls:'cq'});
function tajo(x,y,ang,k){if(!FXK())return;const T0='translate(-50%,-50%) rotate(';
 for(const [cls,kk] of [['taj tin',1.04],['taj',1]]){const d=pon(cls,`left:${x}px;top:${y}px;width:${6.4*k*kk}em;height:${6.4*k*kk}em`);
  d.animate([{transform:`${T0}${ang-1.1}rad) scale(.6)`,opacity:0},{transform:`${T0}${ang-.2}rad) scale(1)`,opacity:1,offset:.35},{transform:`${T0}${ang+.9}rad) scale(1.08)`,opacity:0}],{duration:240,easing:'ease-out'}).finished.then(()=>d.remove(),()=>d.remove())}
 estrella(x,y,1.5*k*medir(),{n:6,ms:150,bg:'radial-gradient(circle,#fff 40%,#e8e2d0)'})}
function zarpa(x,y,k){if(!FXK())return;const u=medir(),ang=.95+(Math.random()-.5)*.35;
 for(let i=-1;i<=1;i++){const d=pon('zar',`left:${x+Math.cos(ang+1.5708)*i*.85*u}px;top:${y+Math.sin(ang+1.5708)*i*.85*u}px;width:${3.2+k*1.6}em`),T0=`translate(-50%,-50%) rotate(${ang}rad) `;
  d.animate([{transform:T0+'scaleX(0)',opacity:1},{transform:T0+'scaleX(1)',opacity:1,offset:.35},{transform:T0+'scaleX(1.05)',opacity:0}],{duration:270,delay:(i+1)*30,fill:'backwards',easing:'ease-out'}).finished.then(()=>d.remove(),()=>d.remove())}}
// algo que vuela en parábola y gira (granada, botella, carga)
function arco(el,ax,ay,bx,by,alto,ms,giro){const kf=[];for(let i=0;i<=8;i++){const f=i/8;kf.push({transform:`translate(${ax+(bx-ax)*f}px,${ay+(by-ay)*f+alto*4*f*(1-f)}px) rotate(${giro*f}deg)`,offset:f})}el.style.transform=`translate(${bx}px,${by}px)`;return el.animate(kf,{duration:ms,easing:'linear'}).finished.catch(()=>{})}
const dirDe=(a,b)=>{const A=!turbo&&elId(a),B=!turbo&&elId(b);if(!A||!B)return 1.5708;const [ax,ay]=centro(A),[bx,by]=centro(B);return Math.atan2(by-ay,bx-ax)};
function boca(de,a){const A=elId(de),B=elId(a);if(!A||!B)return null;const [ax,ay]=centro(A),[bx,by]=centro(B),g=Math.atan2(by-ay,bx-ax),u=medir(),r=3.5*u;return {A,B,ax,ay,bx,by,g,u,mx:ax+Math.cos(g)*r,my:ay+Math.sin(g)*r}}
// --- la fuerza del golpe: todo lo demás (parada, empujón, sacudida, tamaño del número) sale de aquí ---
const fuerza=(d,z,mata)=>{const k=Math.min(1,d/8)*(mata?1.2:1);return {k,kb:d?.22+k*1.05:.06,stop:FXK()&&d?Math.round(16+k*90+(mata?30:0)):0,shake:(d>=6||(z&&z.jefe&&d>=4))?1+k*.6:(mata&&d>=3?.55:0),tam:Math.min(1.75,.92+d*.08)}};
let FXC=null; // centro del último estallido: de ahí salen despedidos los zombis
function angA(c0,tipo){if(!c0)return -1.5708;if(tipo==='expl'&&FXC&&performance.now()-FXC[2]<2600)return Math.atan2(c0[1]-FXC[1],(c0[0]-FXC[0])||.01);
 const q=C&&C.quien,id=q==='heroe'?'heroe':q&&q.s?'u'+q.s.id:null,e=id&&elId(id);if(e){const [x,y]=centro(e);return Math.atan2(c0[1]-y,c0[0]-x)}return -1.5708}
// el instante del impacto sobre un zombi: número, chispas o tinta según el arma, empujón y sacudida
function impacto(z,d,tipo,c0,mata){const F=fuerza(d,z,mata);F.ang=angA(c0,tipo);if(turbo||!c0)return F;
 if(!FXK()){splat(c0,'−'+d,tipo==='fuego'?'fuego':tipo==='expl'?'expl':'');if(!mata)sacude(z.id,d>=5);if(d>=6||(z.jefe&&d>=4))tiembla(1);return F}
 splat(c0,'−'+d,d?(tipo==='fuego'?'fuego':tipo==='expl'?'expl':''):'bloq',{tam:d?F.tam:1});
 if(!d){son(sGolpe);chispas(c0[0],c0[1],F.ang,.5,['#fff','#cfe6ff','#8fb8e0']);return F}
 if(tipo==='fuego')llamas(c0[0],c0[1],4+Math.round(F.k*5),.8,90);
 else if(tipo==='expl')chispas(c0[0],c0[1],F.ang+3.1416,F.k,['#fff','#ffd23a','#ff8a1e']);
 else{chispas(c0[0],c0[1],F.ang,F.k*.7);tinta(c0[0],c0[1],F.ang,F.k)}
 if(!mata){empuja(z.id,F.ang,F.kb,F.stop);if(d>=2)vozZ('herido',z)}
 if(F.shake)tiembla(F.shake,F.ang);return F}
// la ficha que cae se copia a la capa de efectos y ahí hace su caída: bala, estallido o fuego no se mueren igual
function clonar(id){const e=!turbo&&elId(id);if(!e||!FXK())return null;const r=e.getBoundingClientRect(),g=e.cloneNode(true);g.removeAttribute('data-id');g.removeAttribute('data-a');
 g.style.cssText+=`;position:absolute;left:${r.left}px;top:${r.top}px;width:${r.width}px;height:${r.height}px;margin:0;font-size:${getComputedStyle(e).fontSize};pointer-events:none`;fx.appendChild(g);e.style.visibility='hidden';return g}
function fantasma(z,tipo,ang,lento){const g=clonar(z.id);if(!g)return;const u=medir(),dx=Math.cos(ang),dy=Math.sin(ang),s=dx>=0?1:-1;let kf,ms;
 if(z.jefe){kf=[{transform:'scale(1)',opacity:1,filter:'brightness(1)'},{transform:'scale(1.08) rotate(-2deg)',opacity:1,filter:'brightness(3)',offset:.15},{transform:'scale(1.04) rotate(2deg)',opacity:1,filter:'brightness(1.4) grayscale(.5)',offset:.5},{transform:`translate(0,${3*u}px) scale(.9)`,opacity:0,filter:'brightness(.2) grayscale(1)'}];ms=1250}
 else if(tipo==='expl'){kf=[{transform:'translate(0,0) rotate(0deg) scale(1)',opacity:1,filter:'brightness(2)'},{transform:`translate(${dx*3.2*u}px,${dy*3.2*u-2.4*u}px) rotate(${s*70}deg) scale(.95)`,opacity:1,filter:'brightness(.7)',offset:.45},{transform:`translate(${dx*5.6*u}px,${dy*5.6*u+1.2*u}px) rotate(${s*150}deg) scale(.7)`,opacity:0,filter:'brightness(.3)'}];ms=560}
 else if(tipo==='fuego'){g.style.transformOrigin='50% 100%';kf=[{transform:'scale(1,1)',opacity:1,filter:'brightness(1.5) sepia(.6)'},{transform:'scale(1,1)',opacity:1,filter:'brightness(.25) sepia(1)',offset:.4},{transform:'scale(1.06,.2)',opacity:0,filter:'brightness(.1)'}];ms=660}
 else{kf=[{transform:'translate(0,0) rotate(0deg)',opacity:1,filter:'brightness(1.8)'},{transform:`translate(${dx*1.1*u}px,${dy*1.1*u}px) rotate(${s*16}deg)`,opacity:1,filter:'brightness(.8)',offset:.28},{transform:`translate(${dx*1.5*u}px,${dy*.6*u+2.8*u}px) rotate(${s*34}deg) scale(.92)`,opacity:0,filter:'brightness(.35) grayscale(.6)'}];ms=tipo==='filo'?500:450}
 g.animate(kf,{duration:ms*(lento?1.9:1),easing:'cubic-bezier(.3,.6,.6,1)',fill:'forwards'}).finished.then(()=>g.remove(),()=>g.remove())}
// --- cada arma ---
// armas de un blanco. perfil: pistola · fusil · franco · escopeta (uno o dos blancos) · pala · filo
async function fxTiro(de,zs,perfil,son){if(turbo)return;zs=zs.filter(Boolean);if(!zs.length)return;
 if(!FXK()){if(perfil==='pala'||perfil==='filo')return void await embiste(de,zs[0].id);for(const z of zs.slice(0,-1))disparo(de,z.id);return void await disparo(de,zs[zs.length-1].id)}
 const m=boca(de,zs[0].id);if(!m)return;
 if(perfil==='pala'||perfil==='filo'){sfxS(son||(perfil==='pala'?'arma-hacha':'arma-bayoneta'),.95+Math.random()*.1);await embiste(de,zs[0].id);tajo(m.bx,m.by,m.g,perfil==='pala'?1.15:.9);return}
 if(perfil==='franco'){ // apunta un instante y suelta un solo tiro seco, con estela
  const l=pon('mir',`left:${m.ax}px;top:${m.ay}px;width:${Math.hypot(m.bx-m.ax,m.by-m.ay)}px`);l.animate([{opacity:0,transform:`rotate(${m.g}rad) scaleY(6)`},{opacity:.95,transform:`rotate(${m.g}rad) scaleY(1)`}],{duration:150,easing:'ease-in'}).finished.then(()=>l.remove(),()=>l.remove());await espera(150);
  sfxS(son||'arma-springfield');retro(m.A,m.g,1.05,300);tiembla(.6,m.g+3.1416);fogonazo(m.mx,m.my,m.g,1.25);humoP(m.mx,m.my,3,.8,m.g);casquillo(m.ax,m.ay,m.g);
  traza(m.mx,m.my,m.bx,m.by,{alto:.42,ms:110,css:'background:linear-gradient(90deg,transparent,#fff 30%,#fff7c8);box-shadow:0 0 1em #fff3b0'});traza(m.mx,m.my,m.bx,m.by,{alto:.12,ms:430,cola:0,css:'background:rgba(255,255,255,.5);box-shadow:none'});return void await espera(70)}
 if(perfil==='escopeta'){sfxS(son||'arma-escopeta');await espera(60); // el estampido de ese audio llega a los 70 ms
  retro(m.A,m.g,1.35,340);tiembla(1.15,m.g+3.1416);
  for(const z of zs){const q=boca(de,z.id);if(!q)continue;fogonazo(q.mx,q.my,q.g,zs.length>1?1.6:2.1);
   for(let i=0;i<(zs.length>1?6:10);i++){const a=q.g+(Math.random()-.5)*.5,L=(Math.hypot(q.bx-q.ax,q.by-q.ay)-3.5*q.u)*(.9+Math.random()*.32);traza(q.mx,q.my,q.mx+Math.cos(a)*L,q.my+Math.sin(a)*L,{alto:.2,ms:130+Math.random()*70,cola:70,css:'background:linear-gradient(90deg,transparent,#fff 35%,#ffe27a);box-shadow:0 0 .6em #ffb53a'})}
   chispas(q.bx,q.by,q.g,.5)}
  estrella(m.mx,m.my,3*m.u,{n:8,ms:190});humoP(m.mx,m.my,6,1.2,m.g,120);pantalla('#fff3c8',.17,130);return void await espera(90)}
 const k=perfil==='fusil'?1:.65;sfxS(son||(perfil==='fusil'?'arma-garand':'arma-colt'),perfil==='fusil'?1:.97+Math.random()*.08);retro(m.A,m.g,.6*k+.1,200);fogonazo(m.mx,m.my,m.g,.8*k+.25);if(perfil==='fusil'){casquillo(m.ax,m.ay,m.g);humoP(m.mx,m.my,2,.6,m.g)}
 traza(m.mx,m.my,m.bx,m.by,{alto:perfil==='fusil'?.3:.2,ms:130});await espera(85)}
// ametralladora: nueve tiros en medio segundo repartidos por la agrupación, con casquillos
async function fxRafaga(de,zs,son){if(turbo)return;if(!FXK())return void await estalla(de,zs,'bala');if(!elId(de))return;sfxS(son||'arma-browning');let ult=null;
 for(let i=0;i<9;i++){const z=zs[i%zs.length],m=boca(de,z.id);if(!m)continue;ult=m;const a=m.g+(Math.random()-.5)*.07,L=Math.hypot(m.bx-m.ax,m.by-m.ay)-5.6*m.u,ex=m.mx+Math.cos(a)*L,ey=m.my+Math.sin(a)*L,zid=z.id;
  retro(m.A,m.g,.28,70);fogonazo(m.mx,m.my,a,.7+Math.random()*.3);if(i%2===0)casquillo(m.ax,m.ay,m.g);if(i%3===0)tiembla(.4,m.g+3.1416);traza(m.mx,m.my,ex,ey,{alto:.2,ms:90});
  setTimeout(()=>{chispas(ex,ey,a,.25);empuja(zid,a,.14,0)},60);await espera(50)}
 if(ult)humoP(ult.mx,ult.my,4,.8,ult.g);await espera(60)}
// el estallido en sí (granada, carga de Muro, mina)
function boom(bx,by,R,k){FXC=[bx,by,performance.now()];if(!FXK())return;const u=medir();
 pantalla('#fff',.34*Math.min(1.3,k),130);estrella(bx,by,R*1.05,{n:11,ms:300});estrella(bx,by,R*.6,{n:8,ms:230,tinta:false,bg:'radial-gradient(circle,#fff 30%,#fff3a0 62%,#ffd23a)'});
 const o=pon('onda',`left:${bx}px;top:${by}px;width:${R*2.4}px;height:${R*2.4}px;border:.4em solid #ffd23a;background:radial-gradient(circle,rgba(255,170,40,.5),transparent 66%)`);
 o.animate([{transform:'translate(-50%,-50%) scale(.12)',opacity:1},{transform:'translate(-50%,-50%) scale(1)',opacity:.85,offset:.55},{transform:'translate(-50%,-50%) scale(1.14)',opacity:0}],{duration:430,easing:'ease-out'}).finished.then(()=>o.remove(),()=>o.remove());
 parts(bx,by,{n:22*k,v:[16,42],g:60,ms:[420,780],tam:[.3,.75],col:['#1a120a','#3a2a18','#0b0806','#6b4a22'],giro:720,fin:.8,cls:'cq'});parts(bx,by,{n:12*k,v:[10,30],g:30,ms:[380,700],tam:[.14,.3],col:['#fff3a0','#ffd23a','#ff8a1e'],fin:.2,cls:'fl'});
 humoP(bx,by,9,1.7*k,null,170,R*.9);tiembla(1.8*k)}
async function fxGranada(de,zs,o){if(turbo)return;o=o||{};if(!FXK()){await estalla(de,zs,'expl');const E0=zs.map(z=>elId(z.id)).filter(Boolean).map(centro);if(E0.length)FXC=[E0.reduce((s,c)=>s+c[0],0)/E0.length,E0.reduce((s,c)=>s+c[1],0)/E0.length,performance.now()];return}
 const A=elId(de),E=zs.map(z=>elId(z.id)).filter(Boolean);if(!A||!E.length)return;const [ax,ay]=centro(A),cs=E.map(centro),bx=cs.reduce((s,c)=>s+c[0],0)/cs.length,by=cs.reduce((s,c)=>s+c[1],0)/cs.length,u=medir(),k=o.k||1,vuelo=o.vuelo||430;
 anim(A,[{transform:'translate(0,0) rotate(0deg)'},{transform:'translate(-.3em,.35em) rotate(-7deg)',offset:.3},{transform:'translate(.35em,-.5em) rotate(6deg)',offset:.6},{transform:'translate(0,0) rotate(0deg)'}],{duration:300,composite:'add'});
 setTimeout(()=>sfxS('arma-granada',k>1?.85:1),Math.max(0,vuelo+70-230)); // el estallido de ese audio cae a los ~230 ms
 const b=pon('gra '+(o.cls||''),'left:0;top:0');await arco(b,ax,ay,bx,by,-(7+2*k)*u,vuelo,760);
 b.animate([{filter:'brightness(1)'},{filter:'brightness(6)'}],{duration:70,fill:'forwards'});await espera(70);b.remove(); // el instante antes de reventar
 boom(bx,by,Math.max(6.5*u,...cs.map(c=>Math.hypot(c[0]-bx,c[1]-by)+4.5*u))*k,k);await espera(110)}
async function fxMolotov(de,zs){if(turbo)return;if(!FXK())return void await estalla(de,zs,'fuego');const A=elId(de),E=zs.map(z=>elId(z.id)).filter(Boolean);if(!A||!E.length)return;
 const [ax,ay]=centro(A),cs=E.map(centro),bx=cs.reduce((s,c)=>s+c[0],0)/cs.length,by=cs.reduce((s,c)=>s+c[1],0)/cs.length,u=medir(),R=Math.max(6*u,...cs.map(c=>Math.hypot(c[0]-bx,c[1]-by)+4*u));
 sfxS('arma-molotov');anim(A,[{transform:'translate(0,0) rotate(0deg)'},{transform:'translate(-.3em,.35em) rotate(-7deg)',offset:.3},{transform:'translate(.35em,-.5em) rotate(6deg)',offset:.6},{transform:'translate(0,0) rotate(0deg)'}],{duration:300,composite:'add'});
 const b=pon('mol','left:0;top:0');await arco(b,ax,ay,bx,by,-8*u,500,900);b.remove(); // la botella revienta justo cuando el audio rompe el vidrio (~0.5 s)
 parts(bx,by,{n:12,v:[12,30],g:50,ms:[220,420],tam:[.1,.2],col:['#fff','#ffe9b0','#c98a2a'],fin:.4,cls:'cq',giro:500});
 estrella(bx,by,R*.75,{n:10,ms:280,bg:'radial-gradient(circle,#fff3a0 14%,#ffb53a 42%,#ff5a1e 74%,#8a1c06)'});pantalla('#ff7a1e',.16,240);
 const o=pon('onda',`left:${bx}px;top:${by}px;width:${R*2.2}px;height:${R*2.2}px;border:.3em solid #ff8a2a;background:radial-gradient(circle,rgba(255,110,20,.6),transparent 68%)`);
 o.animate([{transform:'translate(-50%,-50%) scale(.15)',opacity:1},{transform:'translate(-50%,-50%) scale(1)',opacity:.9,offset:.5},{transform:'translate(-50%,-50%) scale(1.1)',opacity:0}],{duration:640,easing:'ease-out'}).finished.then(()=>o.remove(),()=>o.remove());
 for(const c of cs)llamas(c[0],c[1]+1.5*u,8,1);tiembla(.6);await espera(150)}
// lanzallamas: un chorro de fuego que barre la agrupación de lado a lado
async function fxLlamas(de,zs){if(turbo)return;if(!FXK())return void await estalla(de,zs,'fuego');const A=elId(de),E=zs.map(z=>elId(z.id)).filter(Boolean);if(!A||!E.length)return;
 const cs=E.map(centro).sort((a,b)=>a[0]-b[0]),[ax,ay]=centro(A),u=medir(),N=34,a0=cs[0],a1=cs[cs.length-1];sfxS('arma-lanzallamas');
 anim(A,[{transform:'translate(0,0)'},{transform:'translate(-.12em,.2em)'},{transform:'translate(.1em,.14em)'},{transform:'translate(-.08em,.2em)'},{transform:'translate(0,0)'}],{duration:620,composite:'add'});
 for(let i=0;i<N;i++){const f=cs.length>1?i/(N-1):.5,tx=a0[0]+(a1[0]-a0[0])*f+(Math.random()-.5)*2.4*u,ty=a0[1]+(a1[1]-a0[1])*f+(Math.random()-.5)*3*u,g=Math.atan2(ty-ay,tx-ax),mx=ax+Math.cos(g)*3.3*u,my=ay+Math.sin(g)*3.3*u;
  const p=pon('pt fl',`left:${mx}px;top:${my}px;width:1.15em;height:1.15em;background:radial-gradient(#fff,#ffd23a 36%,#ff6a1e 70%,rgba(160,30,6,.7))`);
  p.animate([{transform:'translate(-50%,-50%) scale(.5)',opacity:.95},{transform:`translate(-50%,-50%) translate(${(tx-mx)*.6}px,${(ty-my)*.6}px) scale(2.3)`,opacity:.95,offset:.55},{transform:`translate(-50%,-50%) translate(${tx-mx}px,${ty-my-1.2*u}px) scale(4.4)`,opacity:0}],{duration:260+Math.random()*90,easing:'ease-out'}).finished.then(()=>p.remove(),()=>p.remove());
  await espera(18)}
 for(const c of cs){llamas(c[0],c[1]+1.5*u,7,1,120);humoP(c[0],c[1]-1.5*u,2,1.1,null,200)}pantalla('#ff7a1e',.12,280);await espera(110)}
function fxBengala(id){if(!FXK())return;const e=elId(id);if(!e)return;const [x,y]=centro(e),u=medir();sfxS('arma-bengala');
 const b=pon('pt fl',`left:${x}px;top:${y}px;width:.9em;height:.9em;background:radial-gradient(#fff,#ff4a2e 60%)`);
 b.animate([{transform:'translate(-50%,-50%)',opacity:1},{transform:`translate(-50%,-50%) translate(${3*u}px,${-14*u}px)`,opacity:1,offset:.8},{transform:`translate(-50%,-50%) translate(${3.4*u}px,${-15*u}px) scale(2.6)`,opacity:0}],{duration:420,easing:'ease-out'}).finished.then(()=>b.remove(),()=>b.remove());
 parts(x,y,{n:8,ang:-1.4,ab:.5,v:[10,22],g:20,ms:[300,520],tam:[.14,.26],col:['#ff4a2e','#ffb0a0','#fff']});setTimeout(()=>pantalla('radial-gradient(ellipse at 55% 0%,rgba(255,60,30,.5),transparent 70%)',1,900),330)}
function fxHumo(){if(!FXK())return;sfxS('arma-humo');const u=medir(),e=elId('heroe'),y=e?centro(e)[1]-6*u:innerHeight*.6;for(let i=0;i<7;i++)humoP(innerWidth*(.12+i*.12),y,2,1.8)}
function fxMarca(id){if(!FXK())return;const e=elId(id);if(!e)return;const [x,y]=centro(e),o=pon('onda',`left:${x}px;top:${y}px;width:9em;height:9em;border:.22em solid #ff3a2a`);
 o.animate([{transform:'translate(-50%,-50%) scale(2.6)',opacity:0},{transform:'translate(-50%,-50%) scale(1)',opacity:1,offset:.7},{transform:'translate(-50%,-50%) scale(.9)',opacity:0}],{duration:420,easing:'ease-in'}).finished.then(()=>o.remove(),()=>o.remove())}
// el golpe de un zombi a los tuyos: zarpazo, tinta, empujón; si es a ti, además el borde de la pantalla en rojo
async function fxHerida(id,c0,ga,d,cae,esHeroe,g){if(turbo)return;
 if(!FXK()||!c0){splat(c0,d?'−'+d:'0',d?'':'bloq');if(esHeroe){sacude(id,true);if(d){destello(id,'#ff5a4a');tiembla(1)}return void await espera(360)}if(!cae){sacude(id,d>=4);if(d)destello(id,'#ff5a4a')}else tiembla(1.2);return void await espera(cae?750:330)}
 const F=fuerza(d,null,cae);splat(c0,d?'−'+d:'0',d?'':'bloq',{tam:d?F.tam:1});
 if(!d){son(sGolpe);chispas(c0[0],c0[1],ga,.5,['#fff','#cfe6ff','#8fb8e0']);return void await espera(300)}
 sfxS('golpe',.88+Math.random()*.16);zarpa(c0[0],c0[1],F.k);tinta(c0[0],c0[1],ga,F.k*.6);
 if(cae&&g){ // un soldado cae: despacio y sin color, con la mesa oscurecida un momento
  pantalla('radial-gradient(ellipse at center,transparent 30%,rgba(0,0,0,.8))',1,1300);tiembla(1.3,ga);const u=medir();
  g.animate([{transform:'translate(0,0) rotate(0deg)',opacity:1,filter:'brightness(1.6) grayscale(0)'},{transform:`translate(${Math.cos(ga)*.8*u}px,${.6*u}px) rotate(${Math.cos(ga)>=0?7:-7}deg)`,opacity:1,filter:'brightness(.8) grayscale(.8)',offset:.35},{transform:`translate(${Math.cos(ga)*1.2*u}px,${3.2*u}px) rotate(${Math.cos(ga)>=0?16:-16}deg) scale(.94)`,opacity:0,filter:'brightness(.3) grayscale(1)'}],{duration:1050,easing:'cubic-bezier(.4,.1,.7,1)',fill:'forwards'}).finished.then(()=>g.remove(),()=>g.remove());return void await espera(950)}
 if(g)g.remove();destello(id,'#ff5a4a');empuja(id,ga,F.kb*(esHeroe?.8:1),F.stop);
 if(esHeroe){tiembla(.9+F.k*.9,ga);pantalla('radial-gradient(ellipse at center,transparent 40%,rgba(190,20,10,.5))',1,520)}else if(d>=4)tiembla(.7,ga);
 await espera(F.stop+(esHeroe?340:300))}
const fxArea=(de,zs,q,son)=>q==='granadero'?fxGranada(de,zs):q==='lanzallamas'?fxLlamas(de,zs):q==='ametrallador'?fxRafaga(de,zs,son):q==='molotov'?fxMolotov(de,zs):q==='carga'?fxGranada(de,zs,{k:1.35,cls:'car',vuelo:480}):estalla(de,zs,'bala');
async function fxMina(z){const e=!turbo&&elId(z.id);if(!e)return;const c=centro(e),u=medir();if(!FXK()){FXC=[c[0],c[1]+2*u,performance.now()];return}sfxS('arma-granada');await espera(200);boom(c[0],c[1]+2*u,5.5*u,.8);await espera(90)}

const nomZ=z=>z.nom||TR(z.n),pips=(n,max)=>Array.from({length:max},(_,i)=>`<i class="pip ${i<n?'':'g'}"></i>`).join('');
const BINOS={2:['deteriorados','worn'],3:['militares','military'],4:['de precisión','precision'],5:['de élite','elite']};
const RAREZA={E:'bas',D:'bas',C:'com',B:'poc',A:'rar',S:'leg'};
// Las cartas usan el diseño del juego base (frente / frenteEne). El arte de una carta nueva se presta un instante a ARTE y se retira: el juego base queda igual.
function cartaBase(o,img){const tenia=Object.prototype.hasOwnProperty.call(ARTE,o.n),v=ARTE[o.n];if(img)ARTE[o.n]=img;
 try{const h=frente(o);if(o.rzc&&h.indexOf('url(marco.jpg)')<0)return h.replace(/(<div style="position:absolute;inset:0;background:[^"]*"><\/div>)/,'$1<div style="position:absolute;inset:0;border-radius:40px;background:'+o.rzc+';mix-blend-mode:color;opacity:.6"></div>');return o.tinte?h.replace(/(url\(marco\.jpg\)[^"]*?filter:)[^"]*"/,'$1'+o.tinte+'"'):h}catch(e){return ''}finally{if(img){if(tenia)ARTE[o.n]=v;else delete ARTE[o.n]}}}
function objCarta(k){const c=CARTAS[k],b=c.base||k,rz=c.t==='arma'?(c.leg?'leg':c.rar||'com'):c.t==='trampa'&&c.rar?c.rar:null,ra=c.t==='arma'||(c.t==='trampa'&&c.rar)?(c.leg?'rlg':c.rar==='poc'?'rpc':c.rar==='rar'?'rra':c.rar==='epi'?'rep':c.mej?'rar':'com'):null;return {n:D(...c.n),t:c.t==='acc'?'acc':c.t==='mun'?'mun':c.t==='arma'?'arma':c.t==='escudo'?'fort':c.t==='trampa'?'trampa':'orden',cura:c.t==='cura',r:ra||(c.mej?'rar':c.t==='mun'?'bas':b==='todos'||b==='trazadora'?'poc':'com'),v:c.t==='mun'?'+'+c.v:String(c.mun||''),x:D(...c.x)+(T.doctrinas&&T.parque&&QUEMA_X[b]?`<i style="display:block;margin-top:4px;font-style:normal;color:#2e7d32"><b>${D('Al quemarla:','When burned:')}</b> ${D(...QUEMA_X[b])}</i>`:''),a:'',doc:T.doctrinas&&docDe(k)?{n:docTx(k),c:DOC_N[docDe(k)][2]}:null,d:(c.d||0)+(c.fusI?c.fusI.d:0),ag:b==='sacos'?3:0,holo:!!c.mej&&!c.pac,tinte:rz&&T.rareza?RZ_F[rz]:null,rzc:rz&&T.rareza?RZ_C[rz]||null:null}}
function cartaZ(z){const b=ZOMBIS.find(c=>c.n===z.n)||{},sabe=z.jefe||z.elite||P.reac[z.n];
 try{return frenteEne({n:z.nom||z.n,a:b.a||'',id:b.id||'',r:b.r,img:z.img,vida:z.max,atq:z.atq,med:b.med||0,jefe:z.jefe?'x':0,elite:!!z.elite,x:sabe&&z.x?D(...z.x):D('Todavía no sabes cómo reacciona. Lo anotarás cuando lo veas.','You don\'t know how it reacts yet. You\'ll note it down when you see it.')})}catch(e){return ''}}
function cartaS(s){const cl=CL[s.cl];return cartaBase({n:s.nom,t:'orden',sub:D(...cl.n),r:s.pel>=T.verRango?RAREZA[s.rg]:'bas',x:D(...cl.x),a:'',d:cl.d||0},fotoS(s))}
function fichaSold(s,cls,extra){const cl=CL[s.cl],ve=s.pel>=T.verRango;
 return `<div class="ft u ${cls||''}" data-a="${extra&&extra.a||'sold'}" data-i="${s.id}" style="background-image:url(${fotoS(s)})"><b>${esc(corto(s.nom))}</b>${estrellas(s)}${heridas(s)}${fatTag(s)}${xpBar(s)}${carTag(s)}${gpTag(s,extra&&extra.pos)}${extra&&extra.tag?`<i class="cin f">${extra.tag}</i>`:''}<em>${D(...cl.n)}</em>${extra&&extra.num?`<span class="bd num">${extra.num}</span>`:''}<span class="bd rg">${ve?s.rg:'?'}</span>${armaVale(s)?`<i class="anvF ${armaPuede(s)==='ok'?'ok':''}">${D('ARMA','WPN')} ${nvArma(s)}</i>`:''}<span class="bd vid ${s.hp<s.hpMax?'her':''}">${s.hp}</span></div>`}
function fichaU(u,i,am){const s=u.s,cl=CL[s.cl],sel=C.sel&&C.sel.t==='u'&&C.sel.i===i,b=blindDe(u),cam=esCur(u),puede=!u.usado&&C.mando>=1&&!C.turnoZ;
 if(tendido(u))return `<div class="ft u grv ${sel?'sel':''}" data-a="u" data-i="${i}" data-id="u${s.id}" style="background-image:url(${fotoS(s)})"><b>${u.pancho?'Pancho':esc(corto(s.nom))}</b>${heridas(s)}<i class="cin r">${D('HERIDO','DOWN')} · ${u.grave}</i><span class="bd rel">${u.grave}</span><span class="bd vid her">0</span></div>`;
 const v=danoVer(u),rgo=!cam&&T.azar&&azarVar(u)&&v.d>1,d=cam?'+'+curaDe(u):rgo?`<small class="rgo">${v.d-1}–${v.d+1}</small>`:v.d,buf=!cam&&v.d>v.b,deb=!cam&&v.d<v.b;
 return `<div class="ft u ${sel?'sel':''} ${puede?'puede':''} ${u.usado?'gris':''} ${u.oculto?'ocu':''}" data-a="u" data-i="${i}" data-id="u${s.id}" style="background-image:url(${fotoS(s)})"><b>${u.pancho?'Pancho':esc(corto(s.nom))}</b>${u.pancho?'':estrellas(s)}${heridas(s)}${u.pancho?'':fatTag(s)}${u.pancho?'':xpBar(s)}${u.pancho?'':carTag(s)}${u.pancho?'':gpTag(s,u.pos)}${estados(u)}${marcasU(u)}${u.pancho?'<i class="csello">PANCHO</i>':u.oculto?`<i class="cin">${D('OCULTO','HIDDEN')}</i>`:''}${!u.pancho&&!alcanza(u)?`<i class="cin g">${D('SIN ALCANCE','NO REACH')}</i>`:!cam&&noAtaca(u)?`<i class="cin g">${D('NO ATACA','WON\'T ATTACK')}</i>`:!cam&&tipoNoC(u)?`<i class="cin g">${tipoNoC(u)}</i>`:''}${ame(am)}${b?`<span class="bd esc">${b}</span>`:''}<span class="bd atq ${cam?'cur':''} ${buf?'buf':''} ${deb?'deb':''}">${d}</span><span class="bd vid ${s.hp<s.hpMax?'her':''}">${s.hp}</span></div>`}
// ---------- EL PORQUÉ (15-dic): tocas a un soldado y a la izquierda sale de dónde viene su daño, su blindaje y sus estados ----------
// Las cuentas del daño son las mismas de danoVer(): la suma de los renglones da el número de su moneda.
function porqueD(u){const L=[],s=u.s,sg=n=>(n>0?'+':'−')+Math.abs(n),rg=()=>T.armaNv?D('arma nivel ','weapon level ')+nvArma(s):s.pel>=T.verRango?D('rango ','rank ')+s.rg:D('su rango','his rank');
 if(u.pancho){L.push([PANCHO.d,D('culatazo','rifle butt')]);if(bonoD(s))L.push([sg(bonoD(s)),rg()]);return L}
 const cl=CL[u.cl],pist=esCarga(u)&&!(u.gran>0);
 if(cl.area&&!pist){L.push([cl.d,D(...({granadero:['granada','grenade'],lanzallamas:['lanzallamas','flamethrower'],ametrallador:['ráfaga','burst']}[u.cl]||ARMT[u.cl]||['su arma','his weapon']))]);if(luzAtras(u,cl.tipo))L.push(['−1',D('el Reflector lo deslumbra','the Searchlight dazzles him')]);carFilas(u,L,1,cl.d-luzAtras(u,cl.tipo));prFilas(u,L,1,cl.tipo);gustoFila(u,L,1);quimFila(u,L);fatFila(u,L);tipFila(u,L,1);if(eqD(u))L.push(['+'+carMit(eqD(u)),D('mira telescópica (a toda la agrupación: la mitad)','telescopic sight (on a whole cluster: half)')]);if(cl.tipo==='expl'){if(amu('anilla'))L.push(['+1',D('la anilla','the pin')]);if(esH('demoliciones'))L.push(['+1',esc(corto(HE().nom))])}return L}
 const tp=pist?'bala':cl.tipo,base=pist?2:cl.d,ARM={senalero:['pistola','pistol'],camillero:['pistola','pistol'],zapador:['pala','shovel'],tirador:['rifle','rifle'],escopetero:['escopeta','shotgun']};L.push([base,pist?D('pistola','pistol'):D(...(ARM[u.cl]||ARMT[u.cl]||['su arma','his weapon']))]);if(bonoD(s))L.push([sg(bonoD(s)),rg()]);if(tp!=='filo'&&u.traz)L.push(['+'+u.traz,D('trazadoras','tracers')]);if(luzAtras(u,tp))L.push(['−1',D('el Reflector lo deslumbra','the Searchlight dazzles him')]);
 const sub=base+bonoD(s)+(tp==='filo'?0:u.traz)-luzAtras(u,tp);carFilas(u,L,0,sub);prFilas(u,L,0,tp);gustoFila(u,L,0);quimFila(u,L);fatFila(u,L);tipFila(u,L,0);azarFila(u,L);if(eqD(u))L.push(['+2',D('mira telescópica','telescopic sight')]);
 if(!u.usado){if(T.puesto&&u.pos>=3&&tp==='bala'&&enPie().some(x=>x.pos===(u.pos===3?0:2)))L.push(['+1',D('por encima del hombro','over the shoulder')]);if(C.bono3)L.push(['+2',esc(corto(HE().nom))+D(': 3 cartas',': 3 cards')]);
  if(tp==='bala'&&esH('francotirador')&&!C.balaR)L.push(['+2',esc(corto(HE().nom))+D(': 1.ª bala de la ronda',': first bullet of the round')]);if((s.pas==='respira'&&!fatBl(s,'pas:respira'))&&u.quieto)L.push(['+3',D('Respira y dispara','Breathe and fire')])}
 return L}
function porqueB(u){const L=[],pq=u.pq||{b:{},f:{}},N={sacos:['sacos de arena','sandbags'],cubre:['resguardado','in cover'],cubierto:['¡A cubierto!','Take cover!'],aguanten:['¡Aguanten!','Hold the line!'],cubrete:['¡Cúbrete!','Head down!'],hombro:['mano en el hombro','hand on the shoulder'],trinchera:['trinchera','trench'],firmes:['¡Firmes!','Stand fast!'],placas:['placas','plates'],venda:['vendaje preventivo','field dressing']};
 const pf=Object.values(pq.f||{}).reduce((a,b)=>a+b,0),cu=tieneC(u,'curtido')?1:0,prop=u.fijo-pf-cu;if(prop>0)L.push(['+'+prop,D('de su clase','from his class')]);if(cu)L.push(['+1',carNom(u.s)]);
 for(const k in (pq.f||{}))L.push(['+'+pq.f[k],D(...(N[k]||[k,k]))]);for(const k in (pq.b||{}))L.push(['+'+pq.b[k],D(...(N[k]||[k,k]))+D(' (esta ronda)',' (this round)')]);
 if(u.pos===1&&amu('pala'))L.push(['+1',D('la pala (frente centro)','the shovel (front center)')]);if(tieneP(u,'emplazado')&&!u.seMovio)L.push(['+1',D(...PR.emplazado.n)]);if(tieneP(u,'ultimo')&&enPie().length===1&&enPie()[0]===u)L.push(['+1',D(...PR.ultimo.n)]);return L}
function porque(u,todo){if(!u||!C||tendido(u))return '';const s=u.s,cam=esCur(u),d=porqueD(u),b=porqueB(u),e=[],c=[],area=!u.pancho&&CL[u.cl].area&&!(esCarga(u)&&!(u.gran>0));
 const junta=L=>L.map((x,i)=>i?`<em${String(x[0])[0]==='−'?' class="pqn"':''}>${x[0]}</em> ${x[1]}`:`${x[0]} ${x[1]}`).join(' · ');
 if(u.oculto)e.push(['oc',D('Oculto: los zombis no lo ven.','Hidden: zombies cannot see him.')]);if(!u.pancho&&fatT(s))e.push(['ot',D(`Fatiga ${FAT_N[fatT(s)][0]}: −1 de daño${fatT(s)===2&&s.fatB?`; <b>${fatNom(s)}</b> bloqueada`:''}. Déjalo un día en el búnker para que descanse.`,`${FAT_N[fatT(s)][1][0].toUpperCase()+FAT_N[fatT(s)][1].slice(1)} fatigue: −1 damage${fatT(s)===2&&s.fatB?`; <b>${fatNom(s)}</b> blocked`:''}. Leave him one day at the bunker to rest.`)]);if(!u.pancho&&u.cl==='tirador'&&hayLuz())e.push(['ot',D('El Reflector lo alumbra: no puede ocultarse.','The Searchlight is on him: he cannot hide.')]);
 if(u.sangra>0)e.push(['sg',D(`Sangra: −${T.sangra} al empezar el turno enemigo, ${u.sangra===1?'1 ronda':u.sangra+' rondas'}. Cúralo.`,`Bleeding: −${T.sangra} at the start of the enemy turn, ${u.sangra} round${u.sangra===1?'':'s'}. Heal him.`)]);
 if(u.acido>0)e.push(['ac',D(`Ácido: sin blindaje ni mejoras, ${u.acido===1?'1 ronda':u.acido+' rondas'}. Cúralo.`,`Acid: no armor or upgrades, ${u.acido} round${u.acido===1?'':'s'}. Heal him.`)]);
 if(u.mina&&!u.pancho)e.push(['ot',D('Mina: el primero que lo ataque recibe 5.','Mine: the first to attack him takes 5.')]);tipoPorque(u,e);if(u.bayo&&!u.pancho)e.push(['ot',D('Bayoneta: devuelve 1 a quien le pegue.','Bayonet: deals 1 back to whoever hits him.')]);
 if(C.alam&&C.alam[u.pos])e.push(['ot',D('Alambre: el primero que le pegue a su puesto recibe 3.','Wire: the first to hit his post takes 3.')]);
 if(!u.pancho&&!area&&!cam){if(T.puesto&&(u.pos===0||u.pos===2))c.push(['+1',D('contra la agrupación de su sector (Flanco)','vs the cluster of his sector (Flank)')]);
  if(s.ras==='sangre')c.push(['+2',D('contra agrupaciones de 3 o más (Sangre fría)','vs clusters of 3 or more (Cold blood)')]);if(s.ras==='rematador')c.push(['+3',D('contra zombis heridos (Rematador)','vs wounded zombies (Finisher)')]);
  if((s.pas==='quemarropa'&&!fatBl(s,'pas:quemarropa')))c.push(['+2',D('contra la agrupación de su sector (A quemarropa)','vs the cluster of his sector (Point blank)')]);if(tiene(u,'cazalideres'))c.push(['×2',D('contra élites y jefes (Cazalíderes)','vs elites and bosses (Leader hunter)')])}
 if(!u.pancho&&s.ras==='racha'&&T.racha>0)c.push(['+'+T.racha,D('al siguiente de la agrupación, si mata (En racha)','to the next in the cluster, if he kills (On a roll)')]);
 if(!u.pancho&&u.cl==='tirador'&&T.limpio&&!hayLuz())c.push(['',D('Si su disparo mata, sigue oculto (Tiro limpio).','If his shot kills, he stays hidden (Clean shot).')]);
 const cr=T.caracter&&!u.pancho&&s.car?CARACTER[s.car]:null,na=cr&&!cam?noAtaca(u):null;if(na)e.push(['ot',D(na[2],na[3])]);
 if(cr&&s.carV&&!cam){if((s.car==='cazador'&&!fatBl(s,'car:cazador')))c.push([area?'+1':'+2',D('contra élites y jefes (Cazador)','vs elites and bosses (Hunter)')]);
  if((s.car==='supersticioso'&&!fatBl(s,'car:supersticioso'))){c.push([area?'+1':'+2',D('contra zombis comunes (Supersticioso)','vs common zombies (Superstitious)')]);c.push([area?'−1':'−2',D('contra élites y jefes (Supersticioso)','vs elites and bosses (Superstitious)')])}
  if((s.car==='miedogrande'&&!fatBl(s,'car:miedogrande')))c.push(['',D('No ataca a élites ni a jefes (Miedo a los grandes).','He does not attack elites or bosses (Fear of the big ones).')])}
 const tot=danoVer(u).d,bt=blindDe(u),hayB=b.length||u.acido>0;
 if(!todo&&d.length<2&&!hayB&&!e.length&&!c.length&&!cr)return '';
 return `<b class="pqt">${u.pancho?'PANCHO':esc(corto(s.nom)).toUpperCase()}${T.tipos&&!u.pancho?' · '+D(...CL[u.cl].n).toUpperCase():''} · ${D('POR QUÉ','WHY')}</b>`+
  (cam?`<p><i class="pqm pqc">+${curaDe(u)}</i><span>${CL[u.cl].cura} ${D('cura','heals')}${tiene(u,'manos')?' · <em>+2</em> '+D('Manos firmes','Steady hands'):''}</span></p>`:'')+
  `<p><i class="pqm">${tot}</i><span>${junta(d)}</span></p>`+
  (hayB?`<p><i class="pqm pqe">${bt}</i><span>${u.acido>0?D('el ácido se lo come','the acid eats it'):b.map(x=>`<em>${x[0]}</em> ${x[1]}`).join(' · ')}</span></p>`:'')+
  e.map(x=>`<p><i class="pqg pq${x[0]}"></i><span>${x[1]}</span></p>`).join('')+
  (c.length?`<p class="pqx"><span>${c.map(x=>x[0]?`<em>${x[0]}</em> ${x[1]}`:x[1]).join('<br>')}</span></p>`:'')+carPq(u)}
// a la izquierda de la formación, encima de la barra de avisos: el mismo hueco que usa el globo del héroe
function huecoIzq(){const e=elId('heroe'),r=e?e.getBoundingClientRect():null;if(!r||!r.width)return null;const u=UU(),izq=Math.max(6,r.left),bq=raiz.querySelector('.cBar'),q=bq?bq.getBoundingClientRect():null,base=q&&q.height?Math.min(r.top,q.top):r.top;
 let tope=innerWidth-6;raiz.querySelectorAll('.pto').forEach(p=>{const z=p.getBoundingClientRect();if(z.width&&z.right>izq+u*4&&z.bottom>base-u*8&&z.top<base)tope=Math.min(tope,z.left)});
 return {u,izq,base,ancho:Math.max(u*9,Math.min(u*22,tope-izq-u*.5))}}
function pqPon(){let g=vz.querySelector('#cPq');const s=C&&fase==='pelea'&&!turbo&&T.porque&&!zoom&&!modal&&!expV&&!C.turnoZ&&C.sel&&C.sel.t==='u'?C.mesa[C.sel.i]:null,h=s?porque(s):'',H0=h?huecoIzq():null;
 if(!h||!H0){if(g)g.classList.remove('on');return}
 if(!g){g=document.createElement('div');g.id='cPq';vz.insertBefore(g,vz.firstChild)}
 g.innerHTML=h;g.style.left=H0.izq+'px';g.style.bottom=(innerHeight-H0.base+H0.u*.5)+'px';g.style.maxWidth=H0.ancho+'px';g.classList.add('on')}
const ame=a=>a&&(a.n||a.q)?`<span class="ame ${a.n&&!a.d&&!a.q?'blo':''}">−${a.n?a.d+(a.q?'+':''):'?'}</span>`:'';
function fichaZ(z,va){va=va===true;return `<div class="ft z ${z.jefe?'jefe':''} ${z.elite?'eli':''} ${z.prov>0?'prov':''} ${z.quema>0?'arde':''} ${va?'cuela':''} ${z.tierra||z.ocu?'tierra':''} ${alFondo(z)?'fon':''} ${z.alto?'tbAlto':''}" data-a="z" data-id="${z.id}" style="background-image:url(${z.img})${zBp(z)}"><b>${esc(nomZ(z))}</b>${z.doble?'<i class="mk">×2</i>':z.marca?`<i class="mk">+${z.marca===2?2:3}</i>`:''}${z.jefe&&robados()?`<i class="cin r">${D('NOMBRES','NAMES')} ${robados()}</i>`:''}${z.prov>0?`<i class="cin r">${D('BENGALA','FLARE')}</i>`:va?`<i class="cin t">${D('VA POR TI','ON YOU')}</i>`:tagZ(z)}${z.quema>0?`<i class="cin f">${D('ARDE','BURNS')} ${z.quema}</i>`:''}${tagTipoZ(z)}<span class="bd atq ${z.supr||(z.prov>0&&z.humo)?'baja':''}">${atqZ(z)}</span><span class="bd vid ${z.hp<z.max?'her':''}">${Math.max(0,z.hp)}</span></div>`}
function cartaHTML(k,i,n){const c=CARTAS[k],sel=C.sel&&C.sel.t==='c'&&C.sel.i===i,no=(c.m&&C.mando<prCostoVer(c))||(c.mun&&C.muni<c.mun),nth=C.mano.slice(0,i).filter(x=>x===k).length,off=i-(n-1)/2;
 return `<div class="ct t-${c.t} ${c.leg?'leg':c.rar?'r-'+c.rar:''} ${sel?'sel':''} ${no?'no':''} ${n>5?'muchas':''} ${c.pac?'pac':''} ${c.fusI?'fus fus'+c.fus.length:''} ${c.t==='arma'&&C.sel&&C.sel.t==='c'&&C.sel.i!==i&&CARTAS[C.mano[C.sel.i]]&&CARTAS[C.mano[C.sel.i]].t==='acc'&&fusVale(C.mano[C.sel.i],k)===true?'fusOk':''}" data-a="c" data-i="${i}" data-id="k-${k}-${nth}" style="--r:${(off*3.2).toFixed(1)}deg;--y:${(off*off*.2).toFixed(2)}em;z-index:${sel?30:10+i}">${cartaBase(objCarta(k),c.img)}${fusSlots(k,i)}${c.pac?`<i class="pacSello">${(PAC_DEM[PAC[c.pac].dem]||{}).i||''}</i>`:''}${c.t==='orden'||c.t==='trampa'?`<i class="cm">${c.m}</i>`:''}${T.parque&&c.t!=='mun'&&!c.menor?(sel&&!C.turnoZ?`<i class="pq qsel ${T.doctrinas&&QUEMA_X[c.base||k]?'qf':''}" data-a="quema">${D('QUEMAR','BURN')} +${parqueDe(k)}</i>`:`<i class="pq ${T.doctrinas&&QUEMA_X[c.base||k]?'qf':''}">+${parqueDe(k)}</i>`):''}</div>`}
function barraTop(extra){const atr=P.dia-T.meta*mapaN();
 return `<div class="cTop"><span class="tit"><b>${P&&P.union?D('LA PUERTA','THE DOOR'):'BETA'}</b></span>${multi()?`<span class="cch">${D('MAPA','MAP')} <b>${mapaN()}</b>/5${mapaN()<frenteN()?D(' · de regreso',' · revisiting'):''}</span>`:''}<span class="cch">${D('DÍA','DAY')} <b>${Math.min(P.dia,T.dias)}</b>/${T.dias} · ${fecha(Math.min(P.dia,T.dias))}</span><span class="cch ${atr>0?'mal':'ok'}">${atr>0?D(`ATRASADO ${atr} D`,`${atr} D BEHIND`):D('A TIEMPO','ON TIME')}</span><span class="cch">${D('RACIONES','RATIONS')} <b>${P.rac}</b></span><span class="cch">${D('SALUD','HEALTH')} <b>${P.salud}</b>/${P.saludMax}</span><span class="cch">${D('INFEC.','INFEC.')} <b>${P.inf}</b>/${T.infMax}</span><button class="cch amuB" data-a="amus">${D('AMULETOS','AMULETS')} <b>${(P.amu||[]).length}</b>/${T.amuMax}</button><span class="sp"></span><span class="cDer">${relojHtml()}${extra||''}</span></div>`}
function pBunker(){vanLimpia();const h=HE(),espera2=P.plantel.filter(s=>!s.caido),caidos=P.plantel.filter(s=>s.caido);
 const fila=espera2.map(s=>{const rs=!!T.resv&&P.res===s.id&&!P.van.includes(s.id);return fichaSold(s,'sombra '+(P.van.includes(s.id)?'va':rs?'res':''),rs?{tag:D('RESERVA','RESERVE')}:cuTag(s)?{tag:cuTag(s)}:T.contrato&&s.seVa!=null?{tag:D('SIN PAGA','UNPAID')}:T.fatiga&&s.fat>0&&!P.van.includes(s.id)?{tag:D('DESCANSA','RESTING')}:null)}).join('')+caidos.map(s=>fichaSold(s,'fuera',{a:'nada'})).join('');
 const toca=P.toca?`<div class="cNota">${D('<b>Alguien toca la puerta.</b> No puede entrar. Por la rendija se ve una sombra con equipo de','<b>Someone knocks at the door.</b> He cannot come in. Through the slot you see a shadow with the gear of a')} <b>${D(...CL[P.toca.cl].n)}</b>. <button class="chico verde" data-a="abre" ${P.rac<T.racRecluta?'disabled':''}>${D(`PASARLE ${T.racRecluta} RACIONES`,`PASS HIM ${T.racRecluta} RATIONS`)}</button> <button class="chico" data-a="noabre">${D('NO ABRIR','LEAVE HIM')}</button></div>`:'';
 return barraTop(`<button class="chico" data-a="cerrar">${P.union?D('AL BÚNKER','TO THE BUNKER'):D('MENÚ','MENU')}</button>`)+`<div class="cCuerpo"><div class="cHeroe"><div class="ret" data-a="heroeMas" style="background-image:url(${h.img})">${eclLibre()?`<i class="cmb">${D('CAMBIAR','CHANGE')}</i>`:''}<b>${esc(h.nom)}</b></div>
  <p><b>${D(...MANDO_H[P.heroe||'fusilero'].on)}</b> · ${ARMA_H[P.heroe||'fusilero'].n}</p>${(nieblaIni(),T.niebla)?`<p>${exTit()}: <b>${esc(P.expl.nom)}</b> · ${D('rango','rank')} ${P.expl.rg} · ${D('ve','sees')} ${vistaTx(P.expl.rg)} ${D(VISTA[P.expl.rg]===1?'casilla':'casillas',VISTA[P.expl.rg]===1?'node':'nodes')} ${D('por parada','per stop')}</p>`:''}<p>${D('Binoculares','Binoculars')}: <b>${D(...BINOS[P.binos])}</b> (${esc(P.expl.nom)} ${D('detecta','spots')} ${P.binos})${T.niebla?` · ${D('Lentes','Lenses')}: <b>${P.lentes||0}</b>${P.binos<5&&P.lentes>0?` <button class="chico" data-a="lente" style="font-size:.8em;margin-top:.3em" ${P.rac>=T.lenteRac?'':'disabled'}>${D(`MONTAR LENTE (−${T.lenteRac} raciones)`,`FIT LENS (−${T.lenteRac} rations)`)}</button>`:''}`:''}</p><p>${D('Baraja','Deck')}: <b>${P.mazo.length}</b> ${D('cartas','cards')} · ${D('Mapa','Map')} ${mapaN()}: ${D(...MAPAS[mapaN()]).toLowerCase()}</p>${(colLee().eclMax||0)?`<p><button class="chico" data-a="eclMas" ${eclLibre()?'':'disabled'}>ECLIPSE ${P.ecl||0}/${colLee().eclMax}</button> ${P.ecl?ECL.slice(0,P.ecl).map(e=>D(e[0],e[1])).join(' · '):D('Sin eclipse. Tócalo antes de salir para subirlo.','No eclipse. Tap it before going out to raise it.')}</p>`:''}</div>
  <div class="cPuerta"><h3>${D('LOS QUE ESPERAN EN LA PUERTA','THE ONES WHO WAIT AT THE DOOR')} · ${D('salen','going')} ${P.van.length}/${T.salidaMax}${T.resv?' · '+D('reserva','reserve')+' '+(resS()?1:0)+'/1':''}${caidos.length?' · '+D(`Mammon tiene ${caidos.length}`,`Mammon holds ${caidos.length}`):''} <button class="chico ${armaN()?'arHay':''}" data-a="pelo" style="font-size:.62em;margin-left:.8em;vertical-align:middle">${T.armaNv?D('PELOTÓN Y ARMAS','PLATOON & WEAPONS'):D('VER PELOTÓN','VIEW PLATOON')}${armaN()?` <b>▲${armaN()}</b>`:''}</button></h3>${cuartelFila()}<div class="cFila">${fila}</div>
  ${T.resv&&P.van.length>=T.salidaMax&&!resS()&&espera2.some(s=>!P.van.includes(s.id)&&s.hp>0)?`<div class="cNota">${D('Puedes llevar a uno más de <b>reserva</b>: tócalo. No pelea, pero lo puedes meter antes de cualquier pelea.','You may bring one more as a <b>reserve</b>: tap him. He does not fight, but you can put him in before any fight.')}</div>`:''}${(P.nota||[]).map(n=>`<div class="cNota">${n}</div>`).join('')}${toca}</div></div>
  <div class="cPie"><button class="rojo" data-a="salir" ${vivosP().length?'':'disabled'}>${D('SALIR (−1 DÍA)','GO OUT (−1 DAY)')}</button>${volverBtns()}<button data-a="xpo">${D('EXPEDIENTES','FIELD FILES')} <small>${EXP.filter(e=>etapa(e.n)>=2).length}/${EXP.length}</small></button><button data-a="ayuda">${D('CÓMO SE JUEGA','HOW TO PLAY')}</button><button data-a="tienda">${D('INTENDENTE','QUARTERMASTER')}</button>${T.cuartel?`<button data-a="cuartel">${D('CUARTEL','QUARTERS')}${senVivas().length+(P.mis||[]).length?` <small>${senVivas().length+(P.mis||[]).length}</small>`:''}</button>`:''}<span class="sp" style="flex:1"></span><button class="chico" data-a="reinicia">${D('EMPEZAR DE NUEVO','START OVER')}</button></div>`}
// ---------- el mapa: un mundo más ancho que la pantalla (se arrastra o se desliza), con el camino en curvas ----------
const mHash=id=>{let h=7;for(const c of String(id))h=(h*31+c.charCodeAt(0))%9973;return h};
const mxy=nd=>{if(P.mapa.ab){if(nd.t==='ini')return [AB_G.cx,AB_G.cy];if(nd.t==='jefe')return [AB_G.cx,9.5];const h2=mHash(nd.id+(P.mapa.sem||0));return abPol(nd.an+((h2%89)/89-.5)*2.6,abRho(nd.c)+((h2%100)/100-.5)*.016)}
 const h=mHash(nd.id+(P.mapa.sem||0)),fijo=nd.t==='ini'||nd.t==='jefe',g=!!P.mapa.g&&!fijo&&!nd.sec&&nd.k>=4;return [4.5+nd.c*13+(fijo?0:((h%89)/89-.5)*(g?1.6:3.4))+(g?(nd.r%2?2.3:-2.3):0),fijo?50:(nd.r+1)/(nd.k+1)*100+((h%100)/100-.5)*(g?2.4:5)]};
// la curva entre dos casillas, en % del mundo: la usan igual el trazo del camino, las huellas y las nubes que se abren
const mCurva=(a,b,id)=>{if(P&&P.mapa&&P.mapa.ab){const dx=b[0]-a[0],dy=b[1]-a[1],K=2.083;if(String(id).endsWith('jefe')){const an=abAng(a);if(Math.abs(an-90)>35)return [a,abPol(an*.75+22.5,1.03),abPol(an*.3+63,1.05),b]}
  const w=((mHash(id)%100)/100-.5)*.2,px=-dy/K*w,py=dx*K*w;return [a,[a[0]+dx*.36+px,a[1]+dy*.36+py],[a[0]+dx*.64-px,a[1]+dy*.64-py],b]}
 const w=((mHash(id)%100)/100-.5)*18,dx=b[0]-a[0];return [a,[a[0]+dx*.36,a[1]+w],[a[0]+dx*.64,b[1]-w],b]};
function exRotulo(){const d=MAPA.dice;if(!d||!T.niebla||modal)return '';if(!d.t0){d.t0=Date.now();exVoz()}const tr=Date.now()-d.t0;if(tr>5600){MAPA.dice=null;return ''}
 return `<div class="cExD" style="animation-delay:-${tr}ms"><b>${esc(d.q||P.expl.nom).toUpperCase()}</b>${D('«'+esc(d.es)+'»','“'+esc(d.en)+'”')}</div>`}

// 17-dic · el eclipse al fondo del camino: lejos en el mapa 1, encima en el 5; el papel se tiñe de naranja rojo. Usa ecl-N.png si ya existe; si no, lo dibuja el CSS
const EKL={},eklArch=n=>(RET_MOVIL?'movil/':'')+'ecl-'+n+'.png';
function eclHtml(){if(!T.eclMapa||!multi()||!P||!P.mapa)return '';const n=Math.max(1,Math.min(5,mapaN()));
 if(EKL[n]==null&&!turbo){EKL[n]=0;try{const im=new Image();im.onload=()=>{EKL[n]=1;if(fase==='mapa'&&!ocupado)pintar()};im.src=eklArch(n)}catch(e){}}
 return `<div class="cTinte e${n}"></div><div class="cEcl e${n}${EKL[n]?' img':''}"${EKL[n]?` style="background-image:url(${eklArch(n)})"`:''}></div>`}

// 17-dic · casillas del mapa dibujadas a tinta (hojas cas-1 y cas-2 de Raúl). Mientras no cargan todas, el mapa se ve como antes. Perilla T.casTinta
const CAS={ok:0,n:0,ini:0},CAS_K=['combate','elite','sumin','socorro','rescate','evento','guarida','ini','alijo','refugio','reliquia','oc1','oc2','oc3','oc4','oc5','oc6'],CAS_DE={combate:'combate',elite:'elite',sumin:'sumin',socorro:'socorro',rescate:'rescate',evento:'evento',guarida:'guarida',ini:'ini',alijo:'alijo',refugio:'refugio',reliquia:'reliquia'};
const casArch=k=>(RET_MOVIL?'movil/':'')+'cas-'+k+'.png',casOn=()=>!!T.casTinta&&!!CAS.ok;
function casCarga(){if(CAS.ini||!T.casTinta||turbo)return;CAS.ini=1;CAS_K.forEach(k=>{const im=new Image();im.onload=()=>{if(++CAS.n===CAS_K.length){CAS.ok=1;if(fase==='mapa'&&!ocupado)pintar()}};im.src=casArch(k)})}
const casImg=(nd,t)=>casOn()&&CAS_DE[nd.t]?casArch(CAS_DE[nd.t]):t[2];
function pMapa(){casCarga();if(!MAPA.carta)musMapa();{const d=demDef();NODO.jefe=[d.n.split(',')[0].toUpperCase(),d.en.split(',')[0].toUpperCase(),d.img]}const M=P.mapa,al=alcanzables(),noche=P.hoy>=diaMax()+P.marcha,ahora=Date.now();nieblaIni();if(MAPA.S&&MAPA.S.isConnected&&!MAPA.anim&&!MAPA.lejos){MAPA.sx=MAPA.S.scrollLeft;MAPA.sy=MAPA.S.scrollTop}   // hasta dónde lo dejó recorrido el jugador
 const lin=M.E.map(e=>{const A=nodo(e[0]),B=nodo(e[1]),c=mCurva(mxy(A),mxy(B),e[0]+e[1]),h=P.limpios.includes(e[1])&&(e[0]==='ini'||P.limpios.includes(e[0]));return `<path class="${h?'hecho':''} ${e[2]===1?'atajo':e[2]===2?'secreto':''}" d="M${c[0]} C${c[1]} ${c[2]} ${c[3]}"/>`}).join('');
 const nds=M.N.map(nd=>{const p=mxy(nd),a=al.find(x=>x.n===nd),t=NODO[nd.t],ot=MAPA.otea&&alOtear(nd),at=a&&a.atajo?`<i>${D('ATAJO','SHORTCUT')}</i>`:a&&a.puerta?`<i class="atr pu">${D('SALIR DESDE LA PUERTA','START FROM THE DOOR')}</i>`:a&&a.atras?`<i class="atr">${D('REGRESAR','GO BACK')}</i>`:'',pos=`data-n="${nd.id}" style="left:${p[0]}%;top:${p[1]}%`;
  if(!conoce(nd)){const elg=a&&P.miradas>0&&!MAPA.otea,sel=elg&&MAPA.sel===nd.id;   // con miradas disponibles, tocar una «???» a tu alcance abre el globo MIRAR / IR A CIEGAS
   const oc=casOn()?casArch('oc'+(1+mHash('o'+nd.id+(M.sem||0))%6)):ARTE_N.oc.length?ARTE_N.oc[mHash('o'+nd.id+(M.sem||0))%ARTE_N.oc.length]:'';
   return `<div class="nd nv ${marcaCl(nd)} ${oc?'arte':''} ${a?'alc':''} ${a&&a.atajo?'atajo':''} ${ot?'ote':''} ${sel?'sel':''}" ${ot?`data-a="mirar" data-id="${nd.id}"`:elg?`data-a="elige" data-id="${nd.id}"`:a?`data-a="ir" data-id="${nd.id}"`:''} ${pos}${oc?`;background-image:url(${oc})`:''}">${at}${marcas(nd)}<b>???</b>${sel?`<span class="pop"><button data-a="mirar" data-id="${nd.id}" ${P.miradas>0?'':'disabled'}>${P.miradas>0?D('MIRAR','LOOK')+` <small>· ${P.miradas}</small>`:D('YA NO VE MÁS HOY','NO MORE LOOKS TODAY')}</button><button data-a="ir" data-id="${nd.id}">${D('IR A CIEGAS','GO IN BLIND')}</button></span>`:''}</div>`}
  const det=[detNodo(nd),terNodo(nd),nd.t==='jefe'&&jefeCerrado()?D(`limpia ${T.sellos} caminos · ${remN()}/${T.sellos}`,`clear ${T.sellos} paths · ${remN()}/${T.sellos}`):''].filter(x=>x).join('<br>'),cai=jefeDib(nd);return `<div class="nd ${nd.t==='jefe'?'jf':''} ${nd.rem?'rem':''} ${nd.t==='jefe'&&jefeCerrado()?'cerr':''} ${cai?'caido':''} ${marcaCl(nd)} ${nd.sec?'sec':''} ${nd.id===P.pos?'aqui':''} ${a?'alc':''} ${a&&a.atajo?'atajo':''} ${P.limpios.includes(nd.id)&&nd.id!==P.pos?'limpio':''} ${ahora-(MAPA.nuevo[nd.id]||0)<1600?'nuevo':''}" ${a?`data-a="ir" data-id="${nd.id}"`:''} ${pos};background-image:${cai?`url(${cai}),radial-gradient(ellipse 50% 50% at 50% 52%,rgba(241,231,203,.98) 74%,rgba(241,231,203,0) 100%)`:`url(${casImg(nd,t)})`}">${at}${marcas(nd)}${det&&!cai?`<em>${det}</em>`:''}${cai?'':`<b>${D(t[0],t[1])}</b>`}</div>`}).join('');
 const sol=(ecl(5)&&!noche?`<span class="cch noche">${D('ECLIPSE: toda pelea es de noche','ECLIPSE: every fight is at night')}</span>`:'')+(noche?`<span class="cch noche">${D('NOCHE: +1 infección por parada','NIGHT: +1 infection per stop')}</span>`:`<span class="cch">${D('PARADAS DE DÍA','DAYLIGHT STOPS')} <b>${Math.max(0,diaMax()+P.marcha-P.hoy)}</b></span>`);
 const v=VISTA[P.expl.rg]||1,ex=T.niebla?`<div class="cExB"><span><b>${exTit().toUpperCase()}</b> ${esc(P.expl.nom)} · ${D('rango','rank')} ${P.expl.rg}</span><span>${D('ve','sees')} <b>${vistaTx(P.expl.rg)}</b> ${D(v===1?'casilla':'casillas',v===1?'node':'nodes')}</span><span>${D('binoculares','binoculars')} <b>${D(...BINOS[P.binos])}</b></span>${P.miradas>0?`<span class="mr">${D('MIRADAS','LOOKS')} <b>${P.miradas}</b> · ${D('toca una casilla «???»','tap a “???” node')}</span>`:''}<span style="flex:1"></span>${ocPista()?`<button class="chico oro" data-a="busca" ${P.otear>0?'':'disabled'}>${D('BUSCAR EL PASO','SEARCH FOR THE WAY')} · 1</button>`:''}<button class="chico ${MAPA.otea?'on':''}" data-a="otear" ${P.otear>0?'':'disabled'}>${MAPA.otea?D('ELIGE UNA CASILLA «???»','PICK A “???” NODE'):D('OTEAR LEJOS','LONG LOOK')+' · '+(P.otear||0)}</button></div>`:'';
 if(MAPA.carta)return `<div class="cMapa carta${P.mapa.ab?' ab':''}"><div class="cMapS"><div class="cMapW${casOn()?' tinta':''}${P.mapa.g?' gordo':''}"><canvas class="cRelieve"></canvas><svg viewBox="0 0 100 100" preserveAspectRatio="none">${lin}</svg><canvas class="cHuella"></canvas>${nds}<canvas class="cNiebla"></canvas>${eclHtml()}</div></div><div class="cVin"></div></div><div class="cPie"><span class="cch">${D(`La carta del mapa ${mapaN()}, completa`,`Map ${mapaN()}, fully charted`)}</span><span style="flex:1"></span><button class="rojo" data-a="cartaFin">${D('VOLVER','BACK')}</button></div>`;
 return barraTop()+ex+`<div class="cMapa${MAPA.lejos?' lejos':''}${P.mapa.ab?' ab':''}"><div class="cMapS"><div class="cMapW${casOn()?' tinta':''}${P.mapa.g?' gordo':''}"><canvas class="cRelieve"></canvas><svg viewBox="0 0 100 100" preserveAspectRatio="none">${lin}</svg><canvas class="cHuella"></canvas>${nds}<canvas class="cNiebla"></canvas>${eclHtml()}</div></div><button class="chico cZm" data-a="mapaLejos">${MAPA.lejos?D('ACERCAR','ZOOM IN'):D('VER TODO','SEE ALL')}</button>${MAPA.lejos?`<span class="cZmT">${D('Toca el lugar al que quieras acercarte','Tap the spot you want to zoom into')}</span>`:''}${T.luzMapa?`<div class="cLuz ${momento()}"></div>`:''}<div class="cVin" style="background:rgba(14,8,10,${T.niebla?nubeDe().velo:0})"></div>${exRotulo()}${remRotulo()}</div>
  <div class="cPie">${sol}${remChip()}${al.some(a=>a.puerta)?`<button class="chico cPu" data-a="ir" data-id="ini">${D('DESDE LA PUERTA','FROM THE DOOR')}</button>`:''}<span class="cch">${P.rac>0?D('Parada: 1 ración','Stop: 1 ration'):D(`Sin raciones: −${T.hambre} de salud`,`No rations: −${T.hambre} health`)}</span><span style="flex:1"></span>${!P.marcha&&P.hoy>=diaMax()?`<button class="chico" data-a="marcha" ${P.salud<=T.marcha?'disabled':''}>${D(`MARCHA FORZADA (−${T.marcha})`,`FORCED MARCH (−${T.marcha})`)}</button>`:''}${obstBoton()}${relBoton()}<button class="rojo" data-a="regresa">${D('REGRESAR','GO BACK')}</button></div>`}
// ---------- nubes y huellas: dos lienzos del tamaño del mundo ----------
// .cHuella (debajo de las casillas): las huellas del pelotón sobre el camino recorrido; las del último tramo aparecen paso a paso al llegar.
// .cNiebla (encima de todo menos de las casillas a tu alcance): nubes con volumen que derivan con el viento, se apartan del puntero o del dedo,
// y se ABREN en claros (MAPA.cl) por donde ya pasaste o donde tu Explorador ya vio. Cada claro nace con retraso para que se abra al ritmo de la caminata.
// CÓMO ES LA NIEBLA DE CADA MAPA (15-dic, Raúl): c = tono claro, medio y sombra; dens = cuánta hay; claro = qué tanto se abre a tu alrededor;
// asoma = qué tanto se dejan ver las «???»; hierve = cuánto se revuelve; viento; velo = oscurece el mapa entero; ojos = cuántos se abren adentro.
const NUBE={1:{c:['#b7baa9','#848a7b','#272b24'],tinte:null,dens:1,claro:1,asoma:1,hierve:1,viento:.22,velo:0,ojos:0},
 2:{c:['#b3b184','#787a52','#2a2c1d'],tinte:'#e6e2a2',dens:1.15,claro:.93,asoma:.94,hierve:1.25,viento:.3,velo:.08,ojos:0},
 3:{c:['#a08377','#63433f','#1e1110'],tinte:'#d39f8f',dens:1.3,claro:.86,asoma:.88,hierve:1.6,viento:.15,velo:.16,ojos:2},
 4:{c:['#6f6984','#342f42','#0b0910'],tinte:'#8d86b0',dens:1.45,claro:.78,asoma:.82,hierve:2.1,viento:.08,velo:.26,ojos:4}};
const nubeN=()=>{const k=T.nieblaMapa||(P&&P.mapa&&P.mapa.n)||1;return NUBE[k]?k:4},nubeDe=()=>NUBE[nubeN()];
const NB_SPR={};
// ARTE DEL MAPA (15-dic): se busca una vez; lo que cargue se usa, lo que no, cae a lo dibujado por código
const ARTE_N={ya:0,oc:[],nb:null};
function arteNubes(){if(ARTE_N.ya)return;ARTE_N.ya=1;const otra=()=>{if(fase==='mapa'&&!turbo&&!ocupado)pintar()};
 [1,2,3].forEach(i=>{const im=new Image();im.onload=()=>{ARTE_N.oc.push('e-oculta-'+i+'.jpg');ARTE_N.oc.sort();otra()};im.src='e-oculta-'+i+'.jpg'});
 const im=new Image();im.onload=()=>{ARTE_N.nb=im;for(const k in NB_SPR)delete NB_SPR[k];MAPA.puffs=null;otra()};im.src='n-niebla-1.png'}
// nubes dibujadas por código, al estilo del arte: tres tonos planos (como tinta y aguada), borde roído por ruido y contorno oscuro por abajo
function nbSprite(){const n=nubeN();if(NB_SPR[n])return NB_SPR[n];
 if(ARTE_N.nb){const im=ARTE_N.nb,cw=im.naturalWidth/3,ch=im.naturalHeight/2,W2=320,H2=Math.round(W2*ch/cw),tn=NUBE[n].tinte,L=[];   // hoja de 6 nubes (3×2), reducida y teñida para este mapa
  for(let i=0;i<6;i++){const c=document.createElement('canvas');c.width=W2;c.height=H2;const x=c.getContext('2d'),pon=()=>x.drawImage(im,(i%3)*cw,(i/3|0)*ch,cw,ch,0,0,W2,H2);x.imageSmoothingQuality='high';pon();
   if(tn){x.globalCompositeOperation='multiply';x.fillStyle=tn;x.fillRect(0,0,W2,H2);x.globalCompositeOperation='destination-in';pon();x.globalCompositeOperation='source-over'}L.push(c)}
  return NB_SPR[n]={arte:L,rel:H2/W2}}
 const K=NUBE[n],S=176,hx=h=>[parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)],L=hx(K.c[0]),M=hx(K.c[1]),D=hx(K.c[2]),
  mz=(a,b,f)=>[a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,a[2]+(b[2]-a[2])*f],pa=(v,a,b)=>Math.max(0,Math.min(1,(v-a)/(b-a)));
 const mk=(sem,base)=>{const c=document.createElement('canvas');c.width=c.height=S;const x=c.getContext('2d'),im=x.createImageData(S,S),d=im.data,G=10,g=[];let q=sem*7919+13;
  const az=()=>(q=(q*9301+49297)%233280)/233280;for(let i=0;i<G*G*2;i++)g.push(az());
  const ns=(u,v,o)=>{const x0=Math.floor(u),y0=Math.floor(v),fx=u-x0,fy=v-y0,sx=fx*fx*(3-2*fx),sy=fy*fy*(3-2*fy),e=(a,b)=>g[o+(b%G)*G+(a%G)];return (e(x0,y0)*(1-sx)+e(x0+1,y0)*sx)*(1-sy)+(e(x0,y0+1)*(1-sx)+e(x0+1,y0+1)*sx)*sy};
  for(let j=0;j<S;j++)for(let i=0;i<S;i++){const u=i/S,v=j/S,dx=u-.5,dy=v-.5,r=Math.hypot(dx,dy)*2,nz=ns(u*3.5,v*3.5,0)*.62+ns(u*8,v*8,G*G)*.38,
    al=pa(1-r*1.36-(nz-.5)*.5,0,base?.26:.12),luz=.56-dy*2.1-dx*.6+(nz-.5)*.7,k=(j*S+i)*4;
   let col=base?mz(M,L,pa(luz,.35,.95)*.6):mz(mz(D,M,pa(luz,.1,.17)),L,pa(luz,.44,.52));       // base: casi plana; bulto: tres tonos con corte seco
   if(!base&&al>.03&&al<.7&&dy>-.05)col=mz(col,D,.85*pa(dy,-.05,.12)*(1-Math.abs(al-.36)/.34));   // contorno de tinta en el borde de abajo
   d[k]=col[0];d[k+1]=col[1];d[k+2]=col[2];d[k+3]=al*255}
  x.putImageData(im,0,0);return c};
 return NB_SPR[n]={b:[mk(n*10+1,1),mk(n*10+2,1)],n:[mk(n*10+3,0),mk(n*10+4,0),mk(n*10+5,0),mk(n*10+6,0)]}}
const bez=(c,t)=>{const m=1-t;return [m*m*m*c[0][0]+3*m*m*t*c[1][0]+3*m*t*t*c[2][0]+t*t*t*c[3][0],m*m*m*c[0][1]+3*m*m*t*c[1][1]+3*m*t*t*c[2][1]+t*t*t*c[3][1]]};
function mapaGeo(ww,wh,u,llego){const NK=nubeDe();u*=NK.claro;const px=nd=>{const p=mxy(nd);return [p[0]/100*ww,p[1]/100*wh]},cl=[],hue=[],ruta=['ini'].concat(P.limpios.filter(x=>x!=='ini')),al=alcanzables();
 const curva=(a,b)=>{if(!P.mapa.E.some(q=>q[0]===a&&q[1]===b))return null;return mCurva(mxy(nodo(a)),mxy(nodo(b)),a+b).map(p=>[p[0]/100*ww,p[1]/100*wh])};
 for(let i=1;i<ruta.length;i++){const c=curva(rAnt(ruta,i),ruta[i]);if(!c)continue;const key=rAnt(ruta,i)+'>'+ruta[i],ult=llego&&i===ruta.length-1&&ruta[i]===P.pos,pts=[];for(let k=0;k<=48;k++)pts.push(bez(c,k/48));
  let L=0;const ac=[0];for(let k=1;k<pts.length;k++){L+=Math.hypot(pts[k][0]-pts[k-1][0],pts[k][1]-pts[k-1][1]);ac.push(L)}
  for(let k=6;k<pts.length;k+=6)cl.push({key:'e'+key+'#'+k,x:pts[k][0],y:pts[k][1],r:u*2.3,k:1,d:ult?k/48*1500:0});
  const pasos=[],u0=u/NK.claro;for(let tr=0;tr<2;tr++){const off=(tr?-.7:.7)*u0;for(let d=u0*(3.5+tr*.75),j=1,lado=1,n=0;d<L-u0*3.4;d+=u0*1.3,lado=-lado,n++){while(j<ac.length-1&&ac[j]<d)j++;
    const f=(d-ac[j-1])/Math.max(1e-6,ac[j]-ac[j-1]),x=pts[j-1][0]+(pts[j][0]-pts[j-1][0])*f,y=pts[j-1][1]+(pts[j][1]-pts[j-1][1])*f,an=Math.atan2(pts[j][1]-pts[j-1][1],pts[j][0]-pts[j-1][0]),la=off+u0*.3*lado+((mHash(key+tr+n)%100)/100-.5)*u0*.3;
    pasos.push({x:x-Math.sin(an)*la,y:y+Math.cos(an)*la,an:an+((mHash(n+key+tr)%100)/100-.5)*.3,f:d/L})}}
  pasos.sort((p,q)=>p.f-q.f);hue.push({k:key,pasos})}
 P.mapa.N.forEach(nd=>{const p=px(nd),aq=nd.id===P.pos;
  if(aq||P.limpios.includes(nd.id)||nd.t==='ini')cl.push({key:'n'+nd.id,x:p[0],y:p[1],r:u*(aq?6.6:4.8),k:1,d:llego&&aq?1250:0});
  else if(conoce(nd))cl.push({key:'s'+nd.id,x:p[0],y:p[1]+u*.6,r:u*4.5,k:nd.t==='jefe'?.86:.95,d:llego?2300:0});
  else if(MAPA.sel===nd.id)cl.push({key:'x'+nd.id,x:p[0],y:p[1],r:u*4.6,k:1,d:0});   // la que tocaste: las nubes se abren sobre ella
  else if(al.some(a=>a.n===nd))cl.push({key:'a'+nd.id,x:p[0],y:p[1],r:u*3.1,k:T.asoma*NK.asoma,d:llego?2100:0})});   // a tu alcance: apenas asoma entre las nubes
 al.forEach(a=>{const c=curva(P.pos,a.n.id);if(c)for(let k=1;k<=5;k++){const p=bez(c,k/6);cl.push({key:'p'+P.pos+'>'+a.n.id+'#'+k,x:p[0],y:p[1],r:u*1.7,k:.6,d:llego?1850+k*90:0})}});
 return {cl,hue}}

// ---------- RELIEVE DEL MAPA (15-dic, Raúl: «que no se vea plano, con montañas y estructura, tipo 2D/3D») ----------
// Solo estético. Se genera con la semilla del mapa: montañas con crestas, lomas, valles por donde pasan los caminos,
// luz rasante desde arriba a la izquierda con sombra proyectada, curvas de nivel como carta militar y bosquecillos de pinos.
// El lienzo se multiplica sobre el papel: el blanco no cambia nada, así que la textura y las manchas del papel siguen ahí.
// Cada mapa podrá traer su propio tono (REL[n]); los caminos ocultos NO abren valle, para no delatarlos.
const REL={1:{osc:[.4,.31,.2],bajo:[.95,.96,.89],alto:[.96,.92,.85],tinta:'rgba(52,38,20,.82)',lit:'#f1e6c6',som:'#8f7752',raya:'rgba(70,52,28,.55)',pino:'#4f4b2e',pinoL:'#8f8a5c',lomas:'#e6d8b2',montes:1,bosque:1,craters:1,campos:1,casas:1}};
// ---------- LA CARTA CON EL ARTE DE RAÚL (16-dic): sierras, lomas, pinos, ruinas y marcas de guerra salen de sus hojas ----------
// Las 10 hojas (6 piezas cada una, fondo magenta) se recortaron por código en un atlas con transparencia por tipo: mapa-<tipo>.png
// (a tamaño original; en celular, movil/mapa-<tipo>.png a la mitad). MAPA_ATL trae el rectángulo de cada pieza. La rosa: mapa-rosa.png.
// Mientras cargan (o si fallan) la carta se dibuja por código, como antes. Perilla T.mapaArte (0 con ?prueba).
const MAPA_ATL={"montes":{"w":2700,"h":2343,"r":[[6,6,724,330],[736,6,747,358],[1489,6,728,372],[6,384,643,740],[655,384,747,714],[1408,384,659,690],[6,1130,694,630],[706,1130,749,513],[1461,1130,637,649],[6,1785,705,462],[717,1785,731,549],[1454,1785,683,552]]},"lomas":{"w":2700,"h":1764,"r":[[6,6,673,372],[685,6,673,290],[1364,6,676,265],[6,384,659,399],[671,384,683,279],[1360,384,687,373],[6,789,695,360],[707,789,693,362],[1406,789,697,418],[6,1213,698,364],[710,1213,694,367],[1410,1213,692,545]]},"pinos":{"w":2700,"h":2745,"r":[[6,6,410,632],[422,6,448,647],[876,6,551,695],[1433,6,551,708],[1990,6,624,723],[6,735,673,735],[685,735,701,619],[1392,735,632,600],[6,1476,730,614],[742,1476,685,531],[1433,1476,739,591],[6,2096,603,643]]},"ruinas":{"w":2700,"h":2738,"r":[[6,6,691,640],[703,6,770,693],[1479,6,703,616],[6,705,582,732],[594,705,787,544],[1387,705,737,658],[6,1443,679,513],[691,1443,654,553],[1351,1443,702,515],[6,2002,714,589],[726,2002,562,730],[1294,2002,747,705]]},"guerra":{"w":2700,"h":2151,"r":[[6,6,697,447],[709,6,657,463],[1372,6,679,491],[6,503,812,535],[824,503,488,648],[1318,503,783,565],[6,1157,703,467],[715,1157,652,471],[1373,1157,651,462],[6,1634,700,511],[712,1634,633,440],[1351,1634,688,443]]},"rosa":{"w":1572,"h":1610}};
// 17-dic · piezas propias de cada mapa (hojas de Raúl): mapa-mN.png; 0-5 lugares (en vez de ruinas), 6-11 detalles (en vez de marcas de guerra)
const MAPA_ATLM={"m1":{"w":2700,"h":680,"r":[[6,6,355,286],[367,6,376,229],[749,6,311,263],[1066,6,318,326],[1390,6,391,340],[1787,6,270,373],[2063,6,329,280],[6,385,329,289],[341,385,331,251],[678,385,333,261],[1017,385,335,263],[1358,385,336,242]],"n1":6},"m2":{"w":2700,"h":762,"r":[[6,6,235,374],[247,6,313,398],[566,6,342,268],[914,6,330,299],[1250,6,333,319],[1589,6,402,308],[1997,6,378,257],[2381,6,306,268],[6,410,347,261],[359,410,286,257],[651,410,393,258],[1050,410,221,346]],"n1":6},"m3":{"w":2700,"h":727,"r":[[6,6,351,295],[363,6,287,347],[656,6,325,314],[987,6,372,322],[1365,6,330,321],[1701,6,333,288],[2040,6,341,346],[6,359,309,340],[321,359,347,297],[674,359,248,352],[928,359,411,316],[1345,359,229,362]],"n1":6},"m4":{"w":2700,"h":2752,"r":[[6,6,696,632],[708,6,648,653],[1362,6,683,662],[6,674,776,540],[788,674,625,498],[1419,674,387,711],[1812,674,664,517],[6,1391,648,577],[660,1391,679,507],[1345,1391,670,537],[2021,1391,611,559],[6,1974,347,772]],"n1":6},"m5":{"w":2700,"h":2497,"r":[[6,6,381,660],[393,6,625,603],[1024,6,516,736],[1546,6,579,552],[6,748,709,632],[721,748,691,456],[1418,748,649,577],[6,1386,622,441],[634,1386,688,509],[1328,1386,637,525],[1971,1386,649,616],[6,2008,651,483]],"n1":6}},MAPA_M={};
function mapaMCarga(n){const k='m'+n;if(!T.mapaPropio||turbo||!MAPA_ATLM[k]||MAPA_M[k]!==undefined)return;MAPA_M[k]=null;const im=new Image();im.onload=()=>{MAPA_M[k]=im;if(fase==='mapa'&&!ocupado)pintar()};im.src=(RET_MOVIL?'movil/':'')+'mapa-'+k+'.png'}
const mmK=()=>'m'+Math.max(1,Math.min(5,mapaN())),mmOk=()=>!!T.mapaPropio&&!!MAPA_M[mmK()];
const MAPA_ART={img:{},n:0,ok:false,ini:false};
function mapaArteCarga(){if(MAPA_ART.ini||!T.mapaArte||turbo)return;MAPA_ART.ini=true;const ks=Object.keys(MAPA_ATL);
 ks.forEach(k=>{const im=new Image();im.onload=()=>{MAPA_ART.img[k]=im;if(++MAPA_ART.n===ks.length){MAPA_ART.ok=true;if(fase==='mapa'&&!turbo&&!ocupado)pintar()}};im.src=(RET_MOVIL?'movil/':'')+'mapa-'+k+'.png'})}
const mapaArte=()=>!!T.mapaArte&&MAPA_ART.ok;
function relieve(ww,wh){const M=P.mapa,K=REL[nubeN()]||REL[1],dpr=Math.min(window.devicePixelRatio||1,2),R=Math.min(dpr,2800/ww),W=Math.max(2,Math.round(ww*R)),H=Math.max(2,Math.round(wh*R)),
  g=2,GW=Math.ceil(W/g),GH=Math.ceil(H/g),N=GW*GH;
 let q=((M.sem||1)*7+11)%2147483647||7;const az=()=>(q=q*16807%2147483647)/2147483647,pv=new Float32Array(65536);for(let i=0;i<65536;i++)pv[i]=az();
 const vn=(x,y)=>{const x0=Math.floor(x),y0=Math.floor(y),fx=x-x0,fy=y-y0,sx=fx*fx*(3-2*fx),sy=fy*fy*(3-2*fy),i=x0&255,j=y0&255,i1=(i+1)&255,j1=(j+1)&255;
  const a=pv[j*256+i],b=pv[j*256+i1],c=pv[j1*256+i],d=pv[j1*256+i1];return (a+(b-a)*sx)*(1-sy)+(c+(d-c)*sx)*sy};
 const f0=1/(GH*.42);
 // 1) valles: los caminos visibles y las casillas, pintados en capas suaves (sin ctx.filter: Safari no lo tiene)
 const vm=document.createElement('canvas');vm.width=GW;vm.height=GH;const vx=vm.getContext('2d');vx.lineCap=vx.lineJoin='round';vx.strokeStyle=vx.fillStyle='#000';
 const P2=p=>[p[0]/100*GW,p[1]/100*GH],base=GH*.085;
 for(let k=0;k<12;k++){vx.globalAlpha=.13;vx.lineWidth=base*(.8+k*.22);
  M.E.forEach(e=>{const A=nodo(e[0]),B=nodo(e[1]);if(!A||!B)return;const c=mCurva(mxy(A),mxy(B),e[0]+e[1]).map(P2);vx.beginPath();vx.moveTo(c[0][0],c[0][1]);vx.bezierCurveTo(c[1][0],c[1][1],c[2][0],c[2][1],c[3][0],c[3][1]);vx.stroke()});
  M.N.forEach(nd=>{const p=P2(mxy(nd));vx.beginPath();vx.arc(p[0],p[1],GH*.055*(1+k*.16),0,6.283);vx.fill()})}
 const vd=vx.getImageData(0,0,GW,GH).data;let V=new Float32Array(N);for(let i=0;i<N;i++)V[i]=Math.min(1,vd[i*4+3]/255*1.25);
 {const r=3,T2=new Float32Array(N);for(let pas=0;pas<3;pas++){for(let y=0;y<GH;y++){let a=0;for(let x=-r;x<=r;x++)a+=V[y*GW+Math.min(GW-1,Math.max(0,x))];for(let x=0;x<GW;x++){T2[y*GW+x]=a/(2*r+1);a+=V[y*GW+Math.min(GW-1,x+r+1)]-V[y*GW+Math.max(0,x-r)]}}
  for(let x=0;x<GW;x++){let a=0;for(let y=-r;y<=r;y++)a+=T2[Math.min(GH-1,Math.max(0,y))*GW+x];for(let y=0;y<GH;y++){V[y*GW+x]=a/(2*r+1);a+=T2[Math.min(GH-1,y+r+1)*GW+x]-T2[Math.max(0,y-r)*GW+x]}}}}   // desenfoque de caja: el valle baja en rampa, sin escalones
 const vAt=(px,py)=>{const x=Math.floor(px/g),y=Math.floor(py/g);return x<0||y<0||x>=GW||y>=GH?0:V[y*GW+x]};
 const cv=document.createElement('canvas');cv.width=W;cv.height=H;const x=cv.getContext('2d');
 x.lineJoin='round';x.lineCap='round';
 // 3) piezas dibujadas a mano: sierras, lomas, pinos y cráteres; libres de los caminos; se pintan de atrás para adelante
 const libre=(cx,by,w,h,lim)=>{for(let j=0;j<=3;j++)for(let i=0;i<=4;i++)if(vAt(cx-w/2+w*i/4,by-h*j/3)>lim)return false;return cx>-w*.2&&cx<W+w*.2},PZ=[],u=H/100;
 const AR=mapaArte()?MAPA_ART.img:null,MM=AR&&mmOk()?mmK():null,AK=RET_MOVIL?.25:1,pz=(tipo,cx,by,w,i)=>{const L=(MAPA_ATL[tipo]||MAPA_ATLM[tipo]).r,q=L[i%L.length],h=w*q[3]/q[2],im=AR[tipo]||MAPA_M[tipo];PZ.push({y:by,f:()=>{x.drawImage(im,q[0]*AK,q[1]*AK,q[2]*AK,q[3]*AK,cx-w/2,by-h,w,h)}})};
 const mpd=(A,B,amp,n,arr)=>{if(n===0)return;const m=[(A[0]+B[0])/2+(az()-.5)*amp*.5,(A[1]+B[1])/2+(az()-.5)*amp];mpd(A,m,amp*.55,n-1,arr);arr.push(m);mpd(m,B,amp*.55,n-1,arr)};   // borde roto
 const monte=(cx,by,w,h)=>{if(AR)return pz('montes',cx,by+h*.1,Math.min(w*1.25,u*34),Math.floor(az()*12));const pk=[cx+(az()-.5)*w*.22,by-h],L=[cx-w/2,by],Rb=[cx+w/2,by],sl=[L],sr=[pk],rid=[pk],rb=[cx+w*(.02+az()*.14),by];
  const shL=[cx-w*(.18+az()*.1),by-h*(.45+az()*.2)],shR=[cx+w*(.16+az()*.12),by-h*(.4+az()*.25)];   // hombros: la sierra no es una pirámide
  mpd(L,shL,h*.16,2,sl);sl.push(shL);mpd(shL,pk,h*.14,2,sl);sl.push(pk);mpd(pk,shR,h*.14,2,sr);sr.push(shR);mpd(shR,Rb,h*.16,2,sr);sr.push(Rb);
  mpd(pk,rb,w*.07,3,rid);rid.push(rb);const out=sl.concat(sr.slice(1));
  PZ.push({y:by,f:()=>{x.fillStyle='rgba(70,50,25,.24)';x.beginPath();x.ellipse(cx+w*.2,by,w*.56,h*.08,0,0,6.283);x.fill();
   const gl=x.createLinearGradient(0,by-h,0,by);gl.addColorStop(0,K.lit);gl.addColorStop(1,K.lomas);
   x.beginPath();out.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.closePath();x.fillStyle=gl;x.fill();
   x.beginPath();rid.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));for(let i=sr.length-1;i>=0;i--)x.lineTo(sr[i][0],sr[i][1]);x.closePath();x.fillStyle=K.som;x.fill();
   x.strokeStyle=K.raya;x.lineWidth=Math.max(1,u*.22);for(let k=2;k<rid.length-1;k+=2){const a=rid[k];x.beginPath();x.moveTo(a[0]+w*.015,a[1]);x.lineTo(a[0]+w*(.1+az()*.08),a[1]+h*(.06+az()*.05));x.stroke()}
   for(let k=1;k<3;k++){const t=.35+k*.2,a=[L[0]+(pk[0]-L[0])*t,L[1]+(pk[1]-L[1])*t];x.beginPath();x.moveTo(a[0]+w*.04,a[1]+h*.05);x.lineTo(a[0]+w*.13,a[1]+h*.13);x.stroke()}   // vetas de roca en la cara con luz
   x.strokeStyle=K.tinta;x.lineWidth=Math.max(1,u*.42);x.beginPath();out.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke();
   x.lineWidth=Math.max(1,u*.26);x.beginPath();rid.slice(0,Math.ceil(rid.length*.6)).forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke()}})};
 const loma=(cx,by,w,h)=>AR?pz('lomas',cx,by+h*.3,w*1.25,Math.floor(az()*12)):PZ.push({y:by,f:()=>{x.fillStyle='rgba(70,50,25,.16)';x.beginPath();x.ellipse(cx+w*.12,by,w*.5,h*.14,0,0,6.283);x.fill();
   const gr=x.createLinearGradient(cx-w/2,by-h,cx+w/2,by);gr.addColorStop(0,K.lit);gr.addColorStop(.55,K.lomas);gr.addColorStop(1,K.som);x.fillStyle=gr;
   x.beginPath();x.moveTo(cx-w/2,by);x.bezierCurveTo(cx-w*.3,by-h*1.25,cx+w*.25,by-h*1.25,cx+w/2,by);x.closePath();x.fill();
   x.strokeStyle=K.tinta;x.lineWidth=Math.max(1,u*.35);x.beginPath();x.moveTo(cx-w/2,by);x.bezierCurveTo(cx-w*.3,by-h*1.25,cx+w*.25,by-h*1.25,cx+w/2,by);x.stroke()}});
 const pino=(px,py,s)=>PZ.push({y:py,f:()=>{x.fillStyle='rgba(60,45,25,.28)';x.beginPath();x.ellipse(px+s*.35,py+s*.1,s*.42,s*.15,0,0,6.283);x.fill();
   x.fillStyle=K.pino;x.beginPath();x.moveTo(px,py-s*1.2);x.lineTo(px+s*.42,py);x.lineTo(px-s*.42,py);x.closePath();x.fill();
   x.fillStyle=K.pinoL;x.beginPath();x.moveTo(px,py-s*1.2);x.lineTo(px-s*.42,py);x.lineTo(px-s*.04,py);x.closePath();x.fill()}});
 const crater=(px,py,r)=>AR?(MM&&az()<T.mapaPropioP?pz(MM,px,py+r*.7,r*4.4,6+Math.floor(az()*6)):pz('guerra',px,py+r*.7,r*4.4,Math.floor(az()*12))):PZ.push({y:py-r,f:()=>{x.fillStyle='rgba(60,42,20,.35)';x.beginPath();x.ellipse(px,py,r,r*.45,0,0,6.283);x.fill();
   x.fillStyle=K.lit;x.beginPath();x.ellipse(px+r*.12,py+r*.06,r*.72,r*.3,0,0,6.283);x.fill();x.strokeStyle=K.tinta;x.lineWidth=Math.max(1,u*.25);x.beginPath();x.ellipse(px,py,r,r*.45,0,3.4,6.0);x.stroke()}});
 const Y=py=>Math.abs(py/H-.5)*2;   // 0 en medio, 1 en los bordes de arriba y abajo
 if(K.montes){const tries=Math.round(W/H*9);for(let t=0;t<tries;t++){let cx=az()*W,by=H*(.12+az()*.95);const s=.42+Y(by)*.7+az()*.3,dir=az()<.5?-1:1,n=2+Math.floor(az()*4);
   for(let k=0;k<n;k++){const w=u*(24+az()*16)*s,h=w*(.48+az()*.2);if(libre(cx,by,w,h,.2))monte(cx,by,w,h);cx+=dir*w*(.38+az()*.22);by+=(az()-.4)*h*.4}}}
 {const tries=Math.round(W/H*22);for(let t=0;t<tries;t++){const cx=az()*W,by=H*(.05+az()*1.0),h=u*(4+az()*4),w=h*(3+az()*1.5);if(libre(cx,by,w,h,.22))loma(cx,by,w,h)}}
 if(K.bosque){const tries=Math.round(W/H*14);for(let t=0;t<tries;t++){const cx=az()*W,cy=H*(.05+az()*1.0),rr=u*(5+az()*7),n=6+Math.floor(az()*14);
   if(AR){if(libre(cx,cy+rr*.7,rr*2.4,rr*1.5,.25))pz('pinos',cx,cy+rr*.8,rr*2.2,az()<.7?Math.floor(az()*6):6+Math.floor(az()*6));continue}
   for(let k=0;k<n;k++){const a=az()*6.283,r=Math.sqrt(az())*rr,px=cx+Math.cos(a)*r*1.6,py=cy+Math.sin(a)*r*.7,sz=u*(2.6+az()*1.6);if(vAt(px,py)<.25)pino(px,py,sz)}}}
 if(K.craters){const tries=Math.round(W/H*8);for(let t=0;t<tries;t++){const px=az()*W,py=H*(.08+az()*.9),r=u*(1.6+az()*1.8),v=vAt(px,py);if(v>.15&&v<.55)crater(px,py,r)}}
 // campos de Normandía: parcelas aradas con su seto de arbustos alrededor (el «bocage»)
 const campo=(cx,cy,w,h,an)=>PZ.push({y:cy-h,f:()=>{x.save();x.translate(cx,cy);x.rotate(an);x.strokeStyle=K.raya;x.lineWidth=Math.max(1,u*.2);
   for(let i=1;i<7;i++){const yy=-h/2+h*i/7;x.beginPath();x.moveTo(-w/2+u*.6,yy);x.lineTo(w/2-u*.6,yy);x.stroke()}
   x.fillStyle=K.pino;for(let t=0;t<1;t+=.045){const per=t*2*(w+h),p=per<w?[-w/2+per,-h/2]:per<w+h?[w/2,-h/2+per-w]:per<2*w+h?[w/2-(per-w-h),h/2]:[-w/2,h/2-(per-2*w-h)];x.beginPath();x.arc(p[0],p[1],u*(.55+az()*.35),0,6.283);x.fill()}
   x.restore()}});
 const casa=(px,py,s,rota)=>AR?(MM&&az()<T.mapaPropioP?pz(MM,px,py+s*.3,s*3.9,Math.floor(az()*6)):pz('ruinas',px,py+s*.3,s*3.5,Math.floor(az()*12))):PZ.push({y:py,f:()=>{x.fillStyle='rgba(60,45,25,.25)';x.fillRect(px-s*.3,py-s*.05,s*1.2,s*.22);x.fillStyle=K.lit;x.strokeStyle=K.tinta;x.lineWidth=Math.max(1,u*.3);
   x.beginPath();x.rect(px-s*.5,py-s*.7,s,s*.7);x.fill();x.stroke();x.fillStyle=K.som;x.beginPath();
   if(rota){x.moveTo(px-s*.62,py-s*.7);x.lineTo(px-s*.1,py-s*1.15);x.lineTo(px+s*.05,py-s*.95);x.lineTo(px+s*.25,py-s*1.05);x.lineTo(px+s*.62,py-s*.7)}
   else{x.moveTo(px-s*.62,py-s*.7);x.lineTo(px,py-s*1.2);x.lineTo(px+s*.62,py-s*.7)}x.closePath();x.fill();x.stroke();
   x.fillStyle=K.tinta;x.fillRect(px-s*.12,py-s*.35,s*.24,s*.35)}});
 const mata=(px,py,s)=>PZ.push({y:py,f:()=>{x.strokeStyle=K.raya;x.lineWidth=Math.max(1,u*.22);x.beginPath();x.moveTo(px-s*.5,py-s*.6);x.lineTo(px-s*.15,py);x.moveTo(px,py-s);x.lineTo(px,py);x.moveTo(px+s*.5,py-s*.6);x.lineTo(px+s*.15,py);x.stroke()}});
 if(K.campos&&!AR){const tries=Math.round(W/H*16);for(let t=0;t<tries;t++){const cx=az()*W,cy=H*(.08+az()*.88),w=u*(8+az()*7),h=u*(5+az()*4),an=(az()-.5)*.7;if(libre(cx,cy+h/2,w*1.1,h*1.1,.32))campo(cx,cy,w,h,an)}}
 if(K.casas)M.N.forEach(nd=>{if(nd.t==='ini'||nd.t==='jefe')return;const p=mxy(nd),cx=p[0]/100*W,cy=p[1]/100*H;if(az()<.45)return;const n=1+Math.floor(az()*3),a0=az()*6.283;
  for(let k=0;k<n;k++){const a=a0+k*.7,px=cx+Math.cos(a)*u*(19+az()*6),py=cy+Math.sin(a)*u*(13+az()*5);if(vAt(px,py)<.55)casa(px,py,u*(3+az()*1.2),az()<.5)}});
 {const n=Math.round(W/H*70);for(let t=0;t<n;t++){const px=az()*W,py=H*(.04+az()*.94),v=vAt(px,py);if(v<.5)mata(px,py,u*(1.2+az()*.8))}}
 PZ.sort((a,b)=>a.y-b.y).forEach(p=>p.f());
 return {cv,W,H,R,vAt}}
// LA CARTA SE VA DIBUJANDO (15-dic, Raúl: «como mapa antiguo: conforme caminas y matas jefes se dibuja y ahí se queda; al final el mapa queda bien chido»).
// El papel empieza en blanco. Cada casilla que limpias entinta su alrededor y el tramo que caminaste (la mancha de tinta crece al llegar);
// las élites y los jefes dejan su marca con nombre; al caer el jefe del mapa se entinta la carta completa y aparece la rosa de los vientos.
const MARCA={elite:['Élite','Elite'],guarida:null,jefe:['Aquí cayó Mammon','Here fell Mammon']};
function relMarcas(r){const c=document.createElement('canvas');c.width=r.W;c.height=r.H;const x=c.getContext('2d'),u=r.H/100,tin='rgba(52,36,18,.9)';x.lineCap='round';
 const px=nd=>{const p=mxy(nd);return [p[0]/100*r.W,p[1]/100*r.H]};
 P.mapa.N.forEach(nd=>{if(!P.limpios.includes(nd.id)||!(nd.t in MARCA))return;const [cx,cy]=px(nd),jefe=nd.t==='jefe',abajo=cy+u*(jefe?36:30)<r.H*.97,y0=abajo?cy+u*15:cy-u*(jefe?30:26);   // debajo de la casilla, o encima si no cabe
  x.strokeStyle=tin;x.lineWidth=u*(jefe?.9:.6);const s=u*(jefe?4.2:2.6);   // la X del cartógrafo
  x.beginPath();x.moveTo(cx-s,y0-s);x.lineTo(cx+s,y0+s);x.moveTo(cx+s,y0-s);x.lineTo(cx-s,y0+s);x.stroke();
  const t=nd.t==='guarida'?(nd.dm?TR(nd.dm):((JO[nd.jo]||{}).z||D('Guarida','Lair'))):nd.t==='jefe'?D('Aquí cayó ','Here fell ')+demCorto():D(...MARCA[nd.t]);x.fillStyle=tin;x.font=`italic ${Math.round(u*(jefe?7:5.2))}px Georgia,'Times New Roman',serif`;x.textAlign='center';
  const tw=x.measureText(t).width/2+u*3,tx=Math.max(tw,Math.min(r.W-tw-r.H*.05,cx)),ty=y0+s+u*(jefe?8:6);
  x.strokeStyle='rgba(243,234,210,.92)';x.lineWidth=u*2.2;x.lineJoin='round';x.strokeText(t,tx,ty);x.fillText(t,tx,ty)});   // con halo de papel para que se lea sobre el dibujo   // el nombre no se sale del papel
 if(relFin()){const R0=r.H*.15,box=(cx,cy)=>{for(let j=-2;j<=2;j++)for(let i=-2;i<=2;i++)if(r.vAt(cx+i*R0*.6,cy+j*R0*.6)>.12)return false;return true};let cx=r.W*.06+R0,cy=r.H*.78;   // rosa de los vientos, en un hueco libre del papel
  busca:for(let fx=.97;fx>.05;fx-=.025)for(const fy of [.78,.24,.5]){const px=r.W*fx-R0*1.4,py=r.H*fy;if(px>R0*1.3&&box(px,py)){cx=px;cy=py;break busca}}
  if(mapaArte()){const im=MAPA_ART.img.rosa,d=R0*2.1,dh=d*im.height/im.width;x.fillStyle='rgba(243,234,210,.88)';x.beginPath();x.arc(cx,cy,d*.5,0,6.283);x.fill();x.drawImage(im,cx-d/2,cy-dh/2,d,dh);return c}
  x.fillStyle='#f3ead2';x.beginPath();x.arc(cx,cy,R0*1.08,0,6.283);x.fill();x.strokeStyle=tin;x.fillStyle=tin;x.lineWidth=u*.4;
  x.beginPath();x.arc(cx,cy,R0*.72,0,6.283);x.stroke();x.beginPath();x.arc(cx,cy,R0*.62,0,6.283);x.stroke();
  for(let k=0;k<8;k++){const a=k*Math.PI/4-Math.PI/2,l=k%2?R0*.55:R0,w=R0*(k%2?.09:.14),p=[cx+Math.cos(a)*l,cy+Math.sin(a)*l],q1=[cx+Math.cos(a+1.57)*w,cy+Math.sin(a+1.57)*w],q2=[cx+Math.cos(a-1.57)*w,cy+Math.sin(a-1.57)*w];
   x.beginPath();x.moveTo(p[0],p[1]);x.lineTo(q1[0],q1[1]);x.lineTo(cx,cy);x.closePath();x.fill();x.beginPath();x.moveTo(p[0],p[1]);x.lineTo(q2[0],q2[1]);x.lineTo(cx,cy);x.closePath();x.stroke()}
  x.font=`${Math.round(u*6)}px Georgia,serif`;x.textAlign='center';x.fillText('N',cx,cy-R0-u*2)}
 return c}
const relFin=()=>{const j=P.mapa.N.find(n=>n.t==='jefe');return !!j&&P.limpios.includes(j.id)};
function relPon(ww,wh){const cr=raiz.querySelector('.cRelieve');if(!cr||!P||!P.mapa)return;mapaArteCarga();mapaMCarga(mapaN());const key=(P.mapa.sem||0)+'|'+ww+'x'+wh+'|'+nubeN()+'|'+P.mapa.E.length+'|'+(mapaArte()?1:0)+(mmOk()?mmK():'');
 if(MAPA.relK!==key){try{MAPA.rel=relieve(ww,wh)}catch(e){MAPA.rel=null}const nueva=(MAPA.relSem!==P.mapa.sem);MAPA.relK=key;if(nueva){MAPA.relSem=P.mapa.sem;MAPA.relT={}}MAPA.relMk=null;MAPA.relPrimera=nueva}
 const r=MAPA.rel;if(!r)return;if(cr.width!==r.W||cr.height!==r.H){cr.width=r.W;cr.height=r.H}
 const mk=P.limpios.join(',')+'|'+relFin()+'|'+(mapaArte()?1:0)+(mmOk()?mmK():'');if(MAPA.relMk!==mk){MAPA.relMk=mk;MAPA.relMarcas=relMarcas(r)}
 // qué parte de la carta ya está entintada: alrededor de cada casilla limpia y a lo largo de lo caminado; cada mancha guarda cuándo empezó a crecer
 const ahora=performance.now(),T0=MAPA.relT,quieto=QUIETO||!T.fx,ruta=['ini'].concat(P.limpios.filter(x=>x!=='ini')),fin=relFin();
 const nace=k=>{if(T0[k]==null)T0[k]=MAPA.relPrimera||quieto?-1e9:ahora+900;return T0[k]};
 ruta.forEach((id,i)=>{nace('n'+id);if(i)nace('c'+rAnt(ruta,i)+'>'+id)});if(fin)nace('fin');MAPA.relPrimera=false;
 const dib=()=>{if(!cr.isConnected)return;const t=performance.now(),x=cr.getContext('2d'),RR=r.H*.36,ease=v=>v<=0?0:v>=1?1:1-Math.pow(1-v,3);let vivo=false;
  x.globalCompositeOperation='source-over';x.clearRect(0,0,r.W,r.H);
  const mancha=(cx,cy,rad,k)=>{if(rad<=1)return;for(let j=0;j<5;j++){const h=mHash(k+j),a=h%628/100,dd=j?rad*.32:0,bx=cx+Math.cos(a)*dd,by=cy+Math.sin(a)*dd*.6,rr=rad*(j?.7:1);
    const g=x.createRadialGradient(bx,by,rr*.35,bx,by,rr);g.addColorStop(0,'rgba(0,0,0,1)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.beginPath();x.arc(bx,by,rr,0,6.283);x.fill()}};
  const f=k=>{const v=(t-T0[k])/1700;if(v<1&&v>-.6)vivo=true;return ease(v)};
  if(fin&&f('fin')>=1){x.fillStyle='#000';x.fillRect(0,0,r.W,r.H)}
  else{ruta.forEach((id,i)=>{const nd=nodo(id);if(!nd)return;const p=mxy(nd);mancha(p[0]/100*r.W,p[1]/100*r.H,RR*f('n'+id),'n'+id);
    if(i){const A=nodo(rAnt(ruta,i));if(!A||!P.mapa.E.some(e=>e[0]===rAnt(ruta,i)&&e[1]===id))return;const c=mCurva(mxy(A),p,rAnt(ruta,i)+id).map(q=>[q[0]/100*r.W,q[1]/100*r.H]),v=f('c'+rAnt(ruta,i)+'>'+id);
     for(let k=1;k<8;k++){if(k/8>v*1.15)break;const q=bez(c,k/8);mancha(q[0],q[1],RR*.62,'c'+id+k)}}});
   if(fin){const v=f('fin');x.globalAlpha=v;x.fillStyle='#000';x.fillRect(0,0,r.W,r.H);x.globalAlpha=1}}
  x.globalCompositeOperation='source-in';x.drawImage(r.cv,0,0);
  x.globalCompositeOperation='source-over';if(MAPA.relMarcas){const m=MAPA.relMarcas;x.globalAlpha=1;x.drawImage(m,0,0)}
  if(vivo)requestAnimationFrame(dib)};
 dib()}
function mapaPon(){if(fase!=='mapa'||turbo||!P||!P.mapa){if(fase!=='mapa'){MAPA.otea=false;MAPA.sel=null;MAPA.visto=false;MAPA.lejos=false}return}
 const S=raiz.querySelector('.cMapS'),W=raiz.querySelector('.cMapW'),cv=raiz.querySelector('.cNiebla'),ch=raiz.querySelector('.cHuella');if(!S||!W||!cv||!ch)return;
 const u=UU(),ww=W.clientWidth,wh=W.clientHeight,vw=S.clientWidth,vh=S.clientHeight,AB=!!P.mapa.ab;if(!ww||!wh)return;const aq=nodo(P.pos)||P.mapa.N[0],meta=Math.max(0,Math.min(ww-vw,mxy(aq)[0]/100*ww-vw*(AB?.5:.34))),metaY=AB?Math.max(0,Math.min(wh-vh,mxy(aq)[1]/100*wh-vh*.6)):0,ahora=performance.now();
 const otro=MAPA.sem!==P.mapa.sem,quieto=QUIETO||!T.fx,llego=!otro&&!quieto&&MAPA.pos!==P.pos;
 if(otro){MAPA.sem=P.mapa.sem;MAPA.sx=meta;MAPA.sy=metaY;MAPA.puffs=null;MAPA.paso=null;MAPA.anim=null;MAPA.clT={}}
 else if(llego){MAPA.paso={k:MAPA.pos+'>'+P.pos,t0:ahora};MAPA.anim={de:MAPA.sx,a:meta,dey:MAPA.sy||0,ay:metaY,t0:ahora}}
 else if(!MAPA.visto&&!MAPA.anim){MAPA.sx=meta;MAPA.sy=metaY}
 MAPA.pos=P.pos;MAPA.visto=true;S.scrollLeft=MAPA.sx;S.scrollTop=AB?(MAPA.sy||0):0;
 // VER TODO (v0.99.4): el mapa entero encogido a lo ancho de la pantalla; tocar un lugar acerca ahí
 const acerca=(cx,cy)=>{if(AB){const r=S.getBoundingClientRect(),k=Math.min(vw/ww,vh/wh),fx=(cx-r.left-(vw-ww*k)/2)/(ww*k),fy=(cy-r.top-(vh-wh*k)/2)/(wh*k);MAPA.lejos=false;MAPA.anim=null;MAPA.sx=Math.max(0,Math.min(ww-vw,fx*ww-vw/2));MAPA.sy=Math.max(0,Math.min(wh-vh,fy*wh-vh/2));MAPA.S=null;return pintar()}
  const r=S.getBoundingClientRect(),f=Math.max(0,Math.min(1,(cx-r.left)/Math.max(1,r.width)));MAPA.lejos=false;MAPA.anim=null;MAPA.sx=Math.max(0,Math.min(ww-vw,f*ww-vw/2));MAPA.S=null;pintar()};
 if(MAPA.lejos){MAPA.anim=null;S.scrollLeft=0;S.scrollTop=0;if(AB){const k=Math.min(vw/ww,vh/wh);W.style.transformOrigin='0 0';W.style.transform='translate('+((vw-ww*k)/2)+'px,'+((vh-wh*k)/2)+'px) scale('+k+')'}else{W.style.transformOrigin='0 50%';W.style.transform='scale('+(vw/ww)+')'}
  S.addEventListener('click',e=>{if(!MAPA.lejos)return;e.stopPropagation();e.preventDefault();acerca(e.clientX,e.clientY)},true)}
 S.addEventListener('scroll',()=>{if(MAPA.lejos){if(S.scrollLeft)S.scrollLeft=0;if(S.scrollTop)S.scrollTop=0;return}if(!MAPA.anim){MAPA.sx=S.scrollLeft;MAPA.sy=S.scrollTop}if(LIG)mapaVive(500)},{passive:true});
 S.addEventListener('wheel',e=>{if(MAPA.lejos){e.preventDefault();if(e.deltaY<0)acerca(e.clientX,e.clientY);return}if(AB){MAPA.anim=null;return}if(Math.abs(e.deltaY)>Math.abs(e.deltaX)){MAPA.anim=null;S.scrollLeft+=e.deltaY;e.preventDefault()}},{passive:false});
 S.addEventListener('pointerdown',e=>{MAPA.mx=e.clientX;MAPA.my=e.clientY;MAPA.anim=null;if(MAPA.lejos||e.pointerType==='touch'||e.button)return;MAPA.dr={x:e.clientX,y:e.clientY,s:S.scrollLeft,sy:AB?S.scrollTop:null,m:0}});
 const NK=nubeDe(),q=Math.min(1,3600/ww)*.7,q2=Math.min(Math.min(window.devicePixelRatio||1,2),7600/ww),tam=ww+'x'+wh+'m'+nubeN()+(ARTE_N.nb?'a':'');arteNubes();
 if(cv.width!==Math.round(ww*q)||cv.height!==Math.round(wh*q)){cv.width=Math.round(ww*q);cv.height=Math.round(wh*q)}
 if(ch.width!==Math.round(ww*q2)||ch.height!==Math.round(wh*q2)){ch.width=Math.round(ww*q2);ch.height=Math.round(wh*q2)}
 relPon(ww,wh);
 if(!MAPA.puffs||MAPA.tam!==tam){MAPA.tam=tam;MAPA.ojos=[];const sp=u*4.1/Math.sqrt(NK.dens),L=[],SP=nbSprite();
  if(SP.arte){const ex=u*5.3/Math.sqrt(NK.dens),ey=u*3.05/Math.sqrt(NK.dens);for(let y=-ey;y<wh+ey*1.5;y+=ey)for(let x=-ex*1.5;x<ww+ex*1.5;x+=ex){const w=u*(10.4+Math.random()*4),rx=w/2;
    L.push({s:1,i:rnd(6),x:x+(Math.random()-.5)*ex*.9,y:y+(Math.random()-.5)*ey*.7,r:w*.36,rx,ry:rx*SP.rel,a:1,f:Math.random()*6.283,v:.1+Math.random()*.12,w:.5+Math.random()*.7,ox:0,oy:0})}
   L.sort((a,b)=>a.y-b.y);MAPA.puffs=L}
  else{for(let y=-sp*.5;y<wh+sp*.7;y+=sp*.78)for(let x=-sp;x<ww+sp;x+=sp*.86){const s=Math.random()<.5?1:0;L.push({s,i:rnd(4),x:x+(Math.random()-.5)*sp*.8,y:y+(Math.random()-.5)*sp*.6,r:u*3.5*(s?.78+Math.random()*.62:1.15+Math.random()*.5),ax:1.1+Math.random()*.5,ay:s?.74+Math.random()*.24:.92,a:1,f:Math.random()*6.283,v:.12+Math.random()*.16,w:s?.6+Math.random()*.9:.35+Math.random()*.4,ox:0,oy:0})}
  L.forEach(p=>{p.rx=p.r*p.ax*1.32;p.ry=p.r*p.ay*1.32});L.sort((a,b)=>a.s-b.s||a.y-b.y);MAPA.puffs=L}}
 const G=mapaGeo(ww,wh,u,llego);G.cl.forEach(o=>{if(MAPA.clT[o.key]==null)MAPA.clT[o.key]=otro||quieto?-1e9:ahora+o.d;o.t0=MAPA.clT[o.key]});MAPA.cl=G.cl;MAPA.hue=G.hue;
 Object.assign(MAPA,{cv,ch,S,q,q2,u,ww,wh,vw});
 if(quieto){MAPA.anim=null;if(!MAPA.lejos){MAPA.sx=meta;S.scrollLeft=meta;MAPA.sy=metaY;S.scrollTop=metaY}MAPA.paso=null;huellaDib(ahora);mapaDib(ahora,true);return}
 huellaDib(ahora);MAPA.hasta=Math.max(ahora+2200,...G.cl.map(o=>o.t0+1700));if(!MAPA.raf)MAPA.raf=requestAnimationFrame(mapaTick)}
function mapaVive(ms){MAPA.hasta=Math.max(MAPA.hasta||0,performance.now()+ms);if(LIG&&!MAPA.raf&&fase==='mapa'&&MAPA.cv&&MAPA.cv.isConnected&&!turbo)MAPA.raf=requestAnimationFrame(mapaTick)}
function mapaTick(ts){MAPA.raf=0;const cv=MAPA.cv;if(fase!=='mapa'||!cv||!cv.isConnected||turbo)return;
 if(LIG){MAPA.tn=(MAPA.tn||0)+Math.min(120,Math.max(0,ts-(MAPA.tsU||ts)));MAPA.tsU=ts}
 if(MAPA.anim&&MAPA.lejos)MAPA.anim=null;
 if(MAPA.anim){const k=Math.min(1,(ts-MAPA.anim.t0)/1400),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;MAPA.sx=MAPA.anim.de+(MAPA.anim.a-MAPA.anim.de)*e;MAPA.S.scrollLeft=MAPA.sx;if(MAPA.anim.ay!=null){MAPA.sy=MAPA.anim.dey+(MAPA.anim.ay-MAPA.anim.dey)*e;MAPA.S.scrollTop=MAPA.sy}if(k>=1)MAPA.anim=null}
 if(MAPA.paso)huellaDib(ts);
 if(ts-(MAPA.ult||0)>=(MAPA.cada||30)){MAPA.ult=ts;const t0=performance.now();mapaDib(ts,false);MAPA.cada=Math.max(LIG?66:30,Math.min(120,(performance.now()-t0)*2.4))}
 if(!LIG||MAPA.anim||MAPA.paso||ts<(MAPA.hasta||0))MAPA.raf=requestAnimationFrame(mapaTick);else MAPA.tsU=0}
function huellaDib(ts){const ch=MAPA.ch,x=ch.getContext('2d'),u=MAPA.u;x.setTransform(MAPA.q2,0,0,MAPA.q2,0,0);x.clearRect(0,0,MAPA.ww,MAPA.wh);x.fillStyle='rgba(58,36,14,.66)';
 for(const h of MAPA.hue){let fr=2;if(MAPA.paso&&MAPA.paso.k===h.k){fr=(ts-MAPA.paso.t0)/1500;if(fr>=1){MAPA.paso=null;fr=2}}
  for(const p of h.pasos){if(p.f>fr)break;x.save();x.translate(p.x,p.y);x.rotate(p.an);x.beginPath();x.ellipse(u*.13,0,u*.33,u*.16,0,0,6.2832);x.fill();x.beginPath();x.ellipse(-u*.32,0,u*.14,u*.13,0,0,6.2832);x.fill();x.restore()}}}
function mapaDib(ts,todo){const cv=MAPA.cv,x=cv.getContext('2d'),u=MAPA.u,q=MAPA.q,t=(LIG&&!todo&&MAPA.tn!=null?MAPA.tn:ts)/1000,sx=todo||MAPA.lejos?0:MAPA.S.scrollLeft,vw=todo||MAPA.lejos?MAPA.ww:MAPA.vw,m=u*9,W=MAPA.ww+u*10;
 x.setTransform(q,0,0,q,0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;x.clearRect(sx-m,0,vw+2*m,MAPA.wh);if(!T.niebla)return;
 const NK=nubeDe(),spr=nbSprite(),r=cv.getBoundingClientRect(),mx=todo?-1e5:MAPA.mx-r.left,my=todo?-1e5:MAPA.my-r.top,R=u*7.5,vis=[],banda=u*1.6;
 for(const o of MAPA.cl){if(o.x<sx-m-o.r-u*8||o.x>sx+vw+m+o.r+u*8)continue;const k=todo?1:Math.max(0,Math.min(1,(ts-o.t0)/1150));o.av=k*k*(3-2*k);if(o.av>0)vis.push(o)}
 x.save();x.beginPath();x.rect(sx-m,0,vw+2*m,MAPA.wh);x.clip();
 for(const p of MAPA.puffs){const bx=todo?p.x:((p.x+t*u*NK.viento*p.w)%W+W)%W-u*5;p.bx=bx;if(bx<sx-m||bx>sx+vw+m)continue;let tx=0,ty=0,c=0,cp=0;
  if(!todo){const dx=bx-mx,dy=p.y-my,d=Math.hypot(dx,dy)||1;if(d<R){const f=1-d/R;tx+=dx/d*f*u*3.3;ty+=dy/d*f*u*3.3;cp=f*.6}}
  for(const o of vis){const dx=bx-o.x,dy=p.y-o.y,d=Math.hypot(dx,dy)||1,e=d-o.r-p.r*.52;if(e<banda){const g=e<=0?1:1-e/banda,v=o.k*o.av*g*g*(3-2*g);if(v>c)c=v;const h=Math.max(0,1-d/(o.r+p.r*1.5))*o.av*o.k;tx+=dx/d*h*u*2.6;ty+=dy/d*h*u*2.6}}
  c=1-(1-c)*(1-cp);p.ox+=(tx-p.ox)*(todo?1:.09);p.oy+=(ty-p.oy)*(todo?1:.09);p.a+=(1-c-p.a)*(todo?1:.22);if(p.a<.02)continue;
  const rx=p.rx,ry=p.ry;x.globalAlpha=Math.min(1,p.a);x.drawImage(spr.arte?spr.arte[p.i%6]:p.s?spr.n[p.i]:spr.b[p.i&1],bx+p.ox+(todo?0:Math.sin(t*p.v*NK.hierve+p.f)*u*.8*NK.hierve)-rx,p.y+p.oy+(todo?0:Math.cos(t*p.v*.8*NK.hierve+p.f)*u*.5*NK.hierve)-ry,rx*2,ry*2)}
 // lo raro: del mapa 3 en adelante, ojos que se abren un momento dentro de la niebla, lejos de lo que ya despejaste
 if(NK.ojos&&!todo){const O=MAPA.ojos=(MAPA.ojos||[]).filter(o=>ts-o.t0<o.dur);if(O.length<NK.ojos&&Math.random()<.02){const ox=sx+Math.random()*vw,oy=MAPA.wh*(.1+Math.random()*.8);if(!vis.some(o=>Math.hypot(ox-o.x,oy-o.y)<o.r+u*5)&&Math.hypot(ox-mx,oy-my)>u*8)O.push({x:ox,y:oy,t0:ts,dur:1700+Math.random()*1500,s:.75+Math.random()*.6})}
  for(const o of O){const k=(ts-o.t0)/o.dur,ab=Math.sin(Math.PI*k),e=u*.42*o.s;x.globalAlpha=Math.min(1,ab*1.25)*.9;for(const sgn of [-1,1]){x.fillStyle='#e9dfae';x.beginPath();x.ellipse(o.x+sgn*e*1.25,o.y,e,e*.55*Math.min(1,ab*1.6),0,0,6.2832);x.fill();x.fillStyle='#120d08';x.beginPath();x.ellipse(o.x+sgn*e*1.25,o.y,e*.2,e*.5*Math.min(1,ab*1.6),0,0,6.2832);x.fill()}}}
 x.restore();x.globalAlpha=1;x.globalCompositeOperation='source-over'}
addEventListener('pointermove',e=>{MAPA.mx=e.clientX;MAPA.my=e.clientY;if(LIG&&fase==='mapa')mapaVive(700);const d=MAPA.dr;if(d&&MAPA.S&&MAPA.S.isConnected){const mv=e.clientX-d.x;d.m=Math.max(d.m,Math.abs(mv));MAPA.S.scrollLeft=d.s-mv;MAPA.sx=MAPA.S.scrollLeft;if(d.sy!=null){const my=e.clientY-d.y;d.m=Math.max(d.m,Math.abs(my));MAPA.S.scrollTop=d.sy-my;MAPA.sy=MAPA.S.scrollTop}if(d.m>8)arrastro=true}},{passive:true});
raiz.addEventListener('click',ev=>{if(fase==='mapa'&&MAPA.sel&&!arrastro&&!ocupado&&!ev.target.closest('[data-a]')){MAPA.sel=null;pintar()}},true);   // tocar el mapa vacío cierra el globo MIRAR / IR A CIEGAS
const mapaSuelta=e=>{const d=MAPA.dr;MAPA.dr=null;if(d&&d.m>8)setTimeout(()=>{arrastro=false},0);if(e&&e.pointerType==='touch')MAPA.mx=MAPA.my=-1e5};
addEventListener('pointerup',mapaSuelta);addEventListener('pointercancel',mapaSuelta);document.documentElement.addEventListener('pointerleave',()=>{MAPA.mx=MAPA.my=-1e5});
// la parada de RESCATE, anunciada en el informe: a quién vas a sacar y qué ganas
function cajaResc(){const r=C.resc;if(!r)return `<div class="cResc"><i style="background-image:url(e-prisionero.jpg)"></i><div><h3>${D('RESCATE','RESCUE')}</h3><p>${D('«Hay uno de los nuestros ahí, sargento.» Pero en la puerta ya no cabe nadie más.','“One of ours is in there, Sarge.” But there is no room left at the door.')}</p></div></div>`;
 const hay=P.van.filter(id=>vivosP().some(s=>s.id===id)).length<T.salidaMax;
 return `<div class="cResc"><i style="background-image:url(e-prisionero.jpg)"></i><div><h3>${D('RESCATE','RESCUE')}</h3><p>${D('«Hay uno de los nuestros ahí, sargento.»','“One of ours is in there, Sarge.”')} ${D('Gana la pelea y','Win the fight and')} <b>${esc(r.nom)}</b>, ${D(...CL[r.cl].n)}, ${hay?D('<b>marcha contigo</b> desde ese momento.','<b>marches with you</b> from that moment.'):D('se une al pelotón. Tu salida va completa: <b>tú eliges si toma el lugar de alguien</b> o te espera en la puerta.','joins the platoon. Your sortie is full: <b>you choose whether he takes someone\'s place</b> or waits at the door.')}</p></div></div>`}
function pInforme(){const z1=C.grupos.flat(),det=z1.filter(z=>C.inf.includes(z.id));
 const fz=det.map(z=>P.visto[z.n]||z.jefe||z.elite?`<div class="ft z ${z.jefe?'jefe':''}" data-a="zi" data-id2="${z.id}" style="background-image:url(${z.img})${zBp(z)}"><b>${esc(nomZ(z))}</b><span class="bd atq">${z.atq}</span><span class="bd vid">${z.hp}</span></div>`:`<div class="ft z sil"><span>???</span></div>`).join('');
 const sabe=det.filter(z=>P.visto[z.n]&&P.reac[z.n]&&z.x).map(z=>`<p><b>${esc(nomZ(z))}:</b> ${D(...z.x)}</p>`).filter((v,i,a)=>a.indexOf(v)===i).join('');
 const fila=[3,0,1,2,4].map(p=>{const id=Object.keys(C.form).find(k=>C.form[k]===p),so=id?P.plantel.find(x=>x.id===+id):null;
   return `<div class="pto ${p>2?'ptR':''} ${ojoTx(p)?'ojo':''}" data-ojo="${ojoTx(p)}" data-p="${p}" data-l="${p>2?D('ATRÁS','REAR'):''}">${so?fichaSold(so,C.swap===so.id?'sel':'',{a:'frm',num:C.orden.indexOf(so.id)+1,pos:p}):`<div class="hue" data-a="pto" data-p="${p}"><span>${p>2?D('ATRÁS','REAR'):D('FRENTE','FRONT')}</span></div>`}</div>`}).join('');
 const ent=C.orden.map((id,i)=>`<button class="chico cent ${C.swapO===i?'sel':''}" data-a="ent" data-i="${i}"><b>${i+1}</b> ${esc(corto(P.plantel.find(x=>x.id===id).nom))}</button>`).join('');
 return barraTop()+`<div class="cInf"><div class="iz"><h3>${D('INFORME DE '+esc((P.expl||{nom:'Hollis'}).nom.toUpperCase()),esc((P.expl||{nom:'Hollis'}).nom.toUpperCase())+'\'S REPORT')}${C.noche?' · '+D('DE NOCHE','AT NIGHT'):''}</h3>
  ${C.ciegoTx?`<p>${D('«'+C.ciegoTx.es+'»','“'+C.ciegoTx.en+'”')}</p>`:''}<p>${C.infTx&&(C.infTx.k==='informe')===!!det.length?D('«'+C.infTx.es+'»','“'+C.infTx.en+'”').replace('{n}',det.length):det.length?D(`«Sargento, vi <b>${det.length}</b>. Puede haber más.»`,`“Sarge, I saw <b>${det.length}</b>. There may be more.”`):D('«No se ve nada, sargento. Están ahí, pero no los distingo.»','“Can\'t see a thing, Sarge. They\'re out there, but I can\'t make them out.”')}</p>
  ${terDice()}${convLinea(det)}<div class="cFila">${fz}</div>${sabe}${C.tipo==='jefe'?`<p><b>${esc(demCorto())}:</b> ${D(...demDef().x)}</p>`:''}${C.jo?joInforme():''}${C.dmG?dmInforme():''}${C.tipo==='rescate'?cajaResc():''}</div>
  <div class="de"><h3>${D('FORMACIÓN','FORMATION')}${quimForm()}</h3><p>${D('Arrastra a cada soldado al puesto que quieras (o toca uno y luego el puesto). <b>Al frente les pegan primero.</b> Escopeta, lanzallamas y pala solo atacan desde el frente.','Drag each soldier to the post you want (or tap one, then the post). <b>The front gets hit first.</b> Shotgun, flamethrower and shovel only attack from the front.')}${T.gusto?D(' La figura de cinco cuadros marca en amarillo el <b>puesto preferido</b> de cada quien: ahí rinde más.',' The five-square figure marks each one\'s <b>favorite post</b> in yellow: he does better there.'):''}${T.quim?D(' <b>Química:</b> con 3 en su puesto, todos pegan +1; con los 5, además +1 de vida.',' <b>Chemistry:</b> with 3 at their post, everyone hits +1; with all 5, also +1 health.'):''}</p>
  ${T.tablero?`<p class="tbInf"><b>${D('Terreno','Ground')}:</b> ${D(...tbDe().x)}</p>`:''}<div class="cForm">${fila}</div>
  <h3>${D('ORDEN DE ENTRADA','ENTRY ORDER')} <small>${D('entran 2 y luego 1 por ronda · arrástralos para cambiar el orden','2 enter, then 1 per round · drag to reorder')}</small></h3><div class="cEnt">${ent}</div>${infRes()}</div></div>
  <div class="cPie"><span style="flex:1"></span><button class="rojo" data-a="pelear">${D('A COMBATIR','FIGHT')}</button></div>`}
function pPelea(){const h=HE(),u=C.sel&&C.sel.t==='u'?C.mesa[C.sel.i]:null,ck=C.sel&&C.sel.t==='c'?CARTAS[C.mano[C.sel.i]]:null;
 const gs=C.grupos.filter(g=>g.some(z=>z.hp>0)).map(g=>g.filter(z=>z.hp>0));
 // si no caben todas las agrupaciones a lo ancho, la fila enemiga se encoge pareja
 const ancho=gs.reduce((a,g)=>a+Math.max(9.6,g.length*6.4+(g.length-1)*.9+1.7+(g.some(z=>z.jefe)?.8:0)),0)+(gs.length-1)*1.2+(joPend()?10.6:0),f=Math.min(1,62/ancho);
 const am=C.turnoZ?{m:{},heroe:0,hn:0,cu:{}}:amenazas();
 // debajo del letrero de cada agrupación va a quién le pega su sector
 const vaPor=(g,i)=>{const cs=blancos(g.every(z=>z.prov>0)?g[0]:{n:'',prov:0},i);return (cs.length===1?(cs[0].pancho?'Pancho':corto(cs[0].s.nom)):cs.length?'?':D('TÚ','YOU')).toUpperCase()+(cs.length&&g.some(z=>am.cu[z.id])?' + '+D('TÚ','YOU'):'')};
 const gz=gs.map((g,i)=>{const t=`${D('AGRUPACIÓN','CLUSTER')} ${i+1}`;return `<div class="grp" data-g="${i}"><span class="gl" data-a="g" data-id2="${g[0].id}" data-t="${t}">${g.length>1||g[0].jefe?t:D('AGR.','CL.')+' '+(i+1)}<i> ▸ ${esc(vaPor(g,i))}</i></span>${g.map(z=>fichaZ(z,!!am.cu[z.id])).join('')}</div>`}).join('');
 // la formación: retaguardia a los lados y más abajo; el que todavía no entra se ve como sombra en su puesto
 const tom=[],fan={};let sk=0;C.cola.forEach((q,i)=>{const d=destino(q,tom);if(d!=null){tom.push(d);fan[d]={q,r:C.ronda+1+i-sk}}if(tieneP(q,'corre'))sk++});
 const form=[3,0,1,2,4].map(p=>{const i=C.mesa.findIndex(x=>(x.s.hp>0||x.grave>0)&&x.pos===p),g=fan[p];
  return `<div class="pto ${p>2?'ptR':''} ${ojoTx(p)?'ojo':''}" data-ojo="${ojoTx(p)}" data-p="${p}" data-l="${p>2?D('ATRÁS','REAR'):''}">${i>=0?fichaU(C.mesa[i],i,am.m[C.mesa[i].s.id]):`<div class="hue ${g?'fan':''}" data-a="pto" data-p="${p}"${g?` style="background-image:url(${g.q.s?fotoS(g.q.s):CL[g.q.cl].img})"`:''}><span>${g?D('RONDA','ROUND')+' '+g.r:p>2?D('ATRÁS','REAR'):D('FRENTE','FRONT')}</span></div>`}</div>`}).join('');
  const libres=enPie().some(x=>!x.usado),listo=!C.turnoZ&&(T.libre?!libres:(C.mando<1||!libres)),apZ=(u&&!C.mov&&!u.usado&&alcanza(u))||(ck&&ck.obj==='z'),apU=(ck&&(ck.obj==='u'||ck.obj==='a'))||(u&&esCur(u)&&!u.usado),apH=P.salud<P.saludMax&&((ck&&ck.obj==='a')||(u&&esCur(u)&&!u.usado&&!C.mov));
 const sm=!turbo&&C.sinMun&&performance.now()-C.sinMun<1500;
 let bar='';
 if(u&&C.mov)bar=`<span class="msg"><b>${u.pancho?'Pancho':esc(u.s.nom)}</b> · ${D('Toca un puesto vacío o al compañero con quien cambia de lugar.','Tap an empty post or the comrade he swaps with.')}</span><button class="chico" data-a="nomov">${D('CANCELAR','CANCEL')}</button>`;
 else if(u&&tendido(u))bar=`<span class="msg"><b>${esc(u.s.nom)}</b> · ${D(`Herido de gravedad: le ${u.grave===1?'queda 1 ronda':'quedan '+u.grave+' rondas'}. Cúralo y se levanta, o estabilízalo: sale vivo de la pelea.`,`Gravely wounded: ${u.grave} round${u.grave===1?'':'s'} left. Heal him and he gets up, or stabilize him: he leaves the fight alive.`)}</span><button class="chico verde" data-a="estab" ${C.mando<1||C.turnoZ?'disabled':''}>${D('ESTABILIZAR','STABILIZE')} ●</button><button class="chico" data-a="info">?</button>`;
 else if(u){const cl=CL[u.cl];bar=`<span class="msg ${sm?'rojo':''}">${sm?esc(C.msg||'')+'</span><span hidden>':''}<b>${u.pancho?'Pancho':esc(u.s.nom)}</b> · ${u.usado?D('Ya actuó esta ronda.','Already acted this round.'):!alcanza(u)?noAlcTx(u):u.pancho?D('Sin nombre no tiene clase: solo da culatazos.','Nameless, he has no class: he can only club.'):cl.cura?D('Toca a un herido, o a ti, para curarlo. O arrastra o toca a un zombi: dispara su pistola.','Tap a wounded comrade, or yourself, to heal. Or drag or tap a zombie: he fires his pistol.'):cl.area&&(!cl.gran||u.gran>0)?D('Arrastra o toca una agrupación: le pega a todos.','Drag or tap a cluster: it hits them all.'):((u.cl==='escopetero'||cl.dos)&&!u.pancho?D('Arrastra a un zombi: todo a uno. Apunta entre dos de la misma agrupación y reparte mitad y mitad.','Drag to a zombie: all to one. Aim between two of the same cluster to split it half and half.'):D('Arrastra o toca a un zombi para atacar.','Drag or tap a zombie to attack.'))}</span>`+
   (u.pancho?`<button class="chico verde" data-a="nombra">${D('DECIR SU NOMBRE','SAY HIS NAME')} ●</button>`:'')+
   (!u.usado||prRap(u)?`<button class="chico" data-a="cubre">${D('RESGUARDAR','TAKE COVER')}${T.libre?'':' ●'}</button>`:'')+
   (u.cl==='senalero'&&!u.pancho&&!u.usado&&u.cd<=0?`<button class="chico" data-a="beng">${D('BENGALA','FLARE')} ●</button>`:'')+tipoBot(u)+
    `<button class="chico" data-a="mueve" ${(C.movio||C.mando<1)&&!(C.guia>0)&&!(tieneP(u,'tunel')&&u.tunR!==C.ronda)?'disabled':''}>${D('MOVER','MOVE')} ●</button><button class="chico" data-a="info">?</button>`}
 else if(ck){bar=`<span class="msg ${sm?'rojo':''}">${sm?esc(C.msg||'')+'</span><span hidden>':''}<b>${D(...ck.n)}</b> · ${D(...ck.x)}${ck.obj?' '+(ck.obj==='z'?D('<b>Arrastra o toca a un zombi.</b>','<b>Drag or tap a zombie.</b>'):ck.obj==='u'?D('<b>Toca a un soldado.</b>','<b>Tap a soldier.</b>'):D('<b>Toca a quién curar.</b>','<b>Tap who to heal.</b>')):''}</span>`+(ck.obj?'':`<button class="chico verde" data-a="juega">${D('JUGAR','PLAY')}</button>`)+(T.parque&&!C.turnoZ&&C.sel&&C.sel.t==='c'&&!ck.menor?`<button class="chico bqm" data-a="quema">${D('QUEMAR','BURN')} +${parqueDe(C.mano[C.sel.i])}</button>`:'')+`<button class="chico" data-a="info">?</button>`}
 else bar=`<span class="msg ${C.dice?'dice':sm?'rojo':''}">${C.dice?esc(demCorto())+': «'+C.dice+'»':C.msg||D('Toca a un soldado para darle una orden, o una carta para jugarla.','Tap a soldier to give him an order, or a card to play it.')}</span>`;
 return `<div class="cTab ${apZ?'apZ':''} ${apU?'apU':''} ${apH?'apH':''} ${C.mov?'mv':''}"><button class="chico ret" data-a="retira">${D('RETIRADA','RETREAT')}</button>
  <div class="cZ" style="font-size:${f.toFixed(3)}em">${joLado()}${gz}</div>
  <div class="cMid"><span class="plc ${C.noche?'noche':''}">${D('RONDA','ROUND')} <b>${C.ronda}</b> · ${D('OLEADA','WAVE')} <b>${C.ola}</b>/${C.olas.length}${C.noche?' · '+D('NOCHE','NIGHT'):''}${C.tipo==='rescate'&&C.resc?' · '+D('RESCATE','RESCUE'):''}</span>${(P.amu||[]).length?`<button class="plc amuB" data-a="amus">${D('AMULETOS','AMULETS')} <b>${P.amu.length}</b></button>`:''}<button class="bFin ${listo?'listo':''}" data-a="fin">${D('FIN DE RONDA','END ROUND')}</button></div>
  <div class="cS">${form}</div>
  <div class="cBar">${bar}</div>
  <div class="cBajo"><div class="cH"><div class="ft h" data-a="h" data-id="heroe" style="background-image:url(${h.img})"><b>${D('TÚ','YOU')} · ${esc(h.nom.split(' ').pop())}</b>${C.espec?'':`<i class="esp">★</i>`}${C.heroCob?`<span class="bd esc">${C.heroCob}</span>`:''}${am.hn?`<span class="ame ${am.heroe?'':'blo'}">−${am.heroe}</span>`:''}<span class="bd vid ${P.salud<P.saludMax?'her':''}">${P.salud}</span></div>${T.trampas?trHtml():''}</div>
  <div class="cMano ${sm?'pide':''}">${C.mano.map((k,i)=>cartaHTML(k,i,C.mano.length)).join('')}</div>
  <div class="cRec"><span class="plc ${C.jam?'jam':''}" data-id="mando">${D('MANDO','COMMAND')}<br>${pips(C.mando,T.mando)}${C.jam?`<em class="jm">${D('−1 INTERFERENCIA','−1 JAMMING')}</em>`:''}</span><span class="plc ${sm?'falta':''} ${T.parque&&C.sel&&C.sel.t==='c'&&!C.turnoZ&&!(CARTAS[C.mano[C.sel.i]]||{}).menor?'qm':''}" data-id="muni" ${T.parque&&C.sel&&C.sel.t==='c'&&!C.turnoZ&&!(CARTAS[C.mano[C.sel.i]]||{}).menor?'data-a="quema"':''}>${D('MUNICIÓN','AMMO')}<b class="${C.muni>0?'':'cero'}">${C.muni}</b></span></div></div></div>`}
function pPremio(){const R=P.premio||{};let x=`<p>${D(`Ganaste. <b>+${R.rac} raciones.</b>`,`You won. <b>+${R.rac} rations.</b>`)}</p>`;const x0=x;
 if(R.dmG)x+=`<p><b>${esc(TR(R.dmG))}</b> ${D('ya no vuelve a su guarida.','will not return to the lair.')}</p>`;
 if(R.jo)x+=`<p><b>${esc(joNom(R.jo))}</b> ${D(R.jo==='gemelos'?'ya no vuelven a su guarida.':'ya no vuelve a su guarida.',R.jo==='gemelos'?'will not return to their lair.':'will not return to the lair.')}${R.joAmu?' '+D('Entre lo que quedó había un amuleto.','Among what was left behind was an amulet.'):''}</p>`;
 if(R.leg&&CARTAS[R.leg])x+=`<p>${D('Y dejó atrás un arma legendaria:','And it left a legendary weapon behind:')} <b>${esc(D(...CARTAS[R.leg].n))}</b>. ${D('Ya está en tu mazo.','It is already in your deck.')}</p>`;
 if(R.salv&&R.salv.length)x+=`<p>${D('Heridos de gravedad que salen con vida','Gravely wounded who made it out')}: <b>${R.salv.map(esc).join(', ')}</b> (${D('con 1 de vida','at 1 health')}).</p>`;
 if(R.expl)x+=`<p>${D('Con él venía alguien más.','Someone else came with him.')} ${D(...R.expl)}</p>`;
 if(R.caidos&&R.caidos.length)x+=`<p>${D('Cayeron','Fallen')}: <b>${R.caidos.map(esc).join(', ')}</b>. ${D('Mammon tiene sus nombres. Si lo vences, regresan.','Mammon holds their names. Beat him and they return.')}</p>`;
 if(R.encargo){const c=CARTAS[R.encargo[0]],M=MEJ[R.encargo[1]];x+=`<p>${D(`El rescatado reconoce el paquete del Intendente y lo abre contigo. Tu <b>${c.n[0]}</b> queda <b>${M.n[0]}</b>.`,`The rescued soldier recognizes the Quartermaster’s parcel and opens it with you. Your <b>${c.n[1]}</b> becomes <b>${M.n[1]}</b>.`)}</p>`}
 if(R.recluta)x+=`<p>${D('Lo sacaste vivo.','You got him out alive.')} <b>${esc(R.recluta.nom)}</b>, ${D(...CL[R.recluta.cl].n)}, ${R.recVa?D('marcha contigo.','marches with you.'):D('se une a los que esperan en la puerta.','joins the ones who wait at the door.')}${R.recPor&&P.plantel.find(q=>q.id===R.recPor)?' '+D(`<b>${esc(corto(P.plantel.find(q=>q.id===R.recPor).nom))}</b> regresó a la puerta.`,`<b>${esc(corto(P.plantel.find(q=>q.id===R.recPor).nom))}</b> went back to the door.`):''}</p>`;
 x+=xpResumen(R);
 for(const [id,t] of R.nuevos||[]){const s=P.plantel.find(q=>q.id===id);if(!s)continue;
  if(t==='her'){x+=`<p class="herP">${D(`<b>${esc(corto(s.nom))}</b> salió herido y regresa al búnker. ${herDias(s)>1?'No puede salir hoy ni mañana.':'Vuelve mañana.'}`,`<b>${esc(corto(s.nom))}</b> came out wounded and heads back to the bunker. ${herDias(s)>1?'He cannot go out today or tomorrow.':'He is back tomorrow.'}`)}</p>`;continue}
  if(t==='rg'){const g3=s.rg==='S'&&s.pr&&PR[s.pr[2]];x+=`<p>${D(`<b>${esc(corto(s.nom))}</b> asciende a rango <b>${s.rg}</b>.`,`<b>${esc(corto(s.nom))}</b> is promoted to rank <b>${s.rg}</b>.`)}${g3&&g3.s?' '+D(`${g3.n[0]} mejora: ${g3.s[0]}`,`${g3.n[1]} improves: ${g3.s[1]}`):''}</p>`;continue}
  if(t==='pr'){const p=s.pr&&PR[s.pr[prN(s)-1]];if(p)x+=`<p>${D(`Con el rango aprendió <b>${p.n[0]}</b>: ${p.x[0]}`,`With the rank he learned <b>${p.n[1]}</b>: ${p.x[1]}`)}</p>`;continue}
  if(t==='car'||t==='cic'){const c=CARACTER[s.car];if(c)x+=t==='cic'?`<p>${D(`<b>${esc(corto(s.nom))}</b> cicatriza solo: +2 de vida.`,`<b>${esc(corto(s.nom))}</b> heals on his own: +2 health.`)}</p>`:`<p>${D(`Ya conoces a <b>${esc(corto(s.nom))}</b>. Carácter: <b>${c.n[0]}</b> (${CAR_T[c.t][0]}). ${c.x[0]}`,`Now you know <b>${esc(corto(s.nom))}</b>. Character: <b>${c.n[1]}</b> (${CAR_T[c.t][1]}). ${c.x[1]}`)}</p>`;continue}
  x+=t==='ras'?`<p>${D(`<b>${esc(corto(s.nom))}</b> ya tiene oficio. Rasgo: <b>${RASGOS[s.ras].n[0]}</b>. ${RASGOS[s.ras].x[0]}`,`<b>${esc(corto(s.nom))}</b> knows the trade now. Trait: <b>${RASGOS[s.ras].n[1]}</b>. ${RASGOS[s.ras].x[1]}`)}</p>`:`<p>${D(`A <b>${esc(corto(s.nom))}</b> ya le dicen <b>«${s.apo[0]}»</b>. +1 de vida máxima.`,`They call <b>${esc(corto(s.nom))}</b> <b>“${s.apo[1]}”</b> now. +1 max health.`)}</p>`}
 const cs=R.cartas?`<p>${D('Elige una carta para tu baraja:','Pick a card for your deck:')}</p><div class="ops">${R.cartas.map(k=>`<button class="chico" data-a="toma" data-id="${k}">${D(...CARTAS[k].n)}</button>`).join('')}<button class="chico" data-a="toma" data-id="">${D('NINGUNA','NONE')}</button></div>`:`<div class="ops"><button class="rojo" data-a="sigue">${D('SEGUIR','CONTINUE')}</button></div>`;
 return barraTop()+`<div class="cModal" style="position:relative;flex:1;min-height:0;background:none"><div class="caja"><h2>${D('VICTORIA','VICTORY')}</h2>${pasoPremio(R)?x0+pasoPremio(R):x+cs}</div></div>`}
function pFin(){const R=P.premio||{},ok=P.fin==='mapa1',atr=P.dia-T.meta*mapaN();
 const t={mapa1:MAPAS[mapaN()+1]?D(`MAPA ${mapaN()} COMPLETADO`,`MAP ${mapaN()} COMPLETE`):D('LA ENTIDAD CAYÓ','THE ENTITY HAS FALLEN'),caiste:D('CAÍSTE','YOU FELL'),tiempo:D('SE ACABARON LOS 30 DÍAS','THE 30 DAYS ARE OVER'),hambre:D('EL HAMBRE TE ALCANZÓ','HUNGER CAUGHT YOU'),infeccion:D('OLVIDASTE QUIÉN ERES','YOU FORGOT WHO YOU ARE')}[P.fin];
 let x=ok?`<p>${D(`${esc(demCorto())} cayó el <b>día ${P.dia}</b> (meta: día ${T.meta*mapaN()}). ${atr>0?`Vas atrasado ${atr} días.`:'Vas a tiempo.'}`,`${esc(demCorto())} fell on <b>day ${P.dia}</b> (target: day ${T.meta*mapaN()}). ${atr>0?`You are ${atr} days behind.`:'You are on time.'}`)}</p>`+
  (R.vuelven&&R.vuelven.length?`<p>${D('Los nombres vuelven a la lata','The names return to the tin')}: <b>${R.vuelven.map(s=>esc(s.nom)).join(', ')}</b>.</p>`:'')+(P.eclNuevo?`<p>${D(`Se abrió el <b>Eclipse ${P.eclNuevo}: ${ECL[P.eclNuevo-1][0]}</b>. ${ECL[P.eclNuevo-1][2][0]} Lo eliges en el búnker al empezar de nuevo.`,`<b>Eclipse ${P.eclNuevo}: ${ECL[P.eclNuevo-1][1]}</b> is now open. ${ECL[P.eclNuevo-1][2][1]} Pick it in the bunker when you start over.`)}</p>`:'')+(MAPAS[mapaN()+1]?`<p>${D(`Aquí termina la prueba: el mapa ${mapaN()+1}, ${MAPAS[mapaN()+1][0].toLowerCase()}, todavía no existe.`,`The test ends here: map ${mapaN()+1}, ${MAPAS[mapaN()+1][1].toLowerCase()}, does not exist yet.`)}</p>`:`<p>${D('La Entidad se apaga. La puerta se queda abierta y nadie cruza: tu pelotón sigue contigo. Aquí termina la campaña.','The Entity goes dark. The door stays open and nobody crosses: your platoon is still with you. The campaign ends here.')}</p>`)
  :`<p>${D(`Llegaste al día ${Math.min(P.dia,T.dias)}.`,`You reached day ${Math.min(P.dia,T.dias)}.`)}</p>`;
 x+=`<p>${D('Peleas ganadas','Fights won')}: <b>${P.stats.peleas}</b> · ${D('Soldados caídos','Soldiers fallen')}: <b>${P.stats.bajas}</b></p>`;
 return `<div class="cModal" style="position:relative;flex:1;min-height:0;background:none"><div class="caja"><h2>${t}</h2>${x}<div class="ops">${ok&&P.mapa?`<button class="oro" data-a="carta">${D('VER LA CARTA','SEE THE MAP')}</button>`:''}<button class="rojo" data-a="reinicia2">${D('EMPEZAR DE NUEVO','START OVER')}</button><button data-a="cerrar">${D('MENÚ','MENU')}</button></div></div></div>`}
const AYUDA=()=>D(`<p><b>Tienes 30 días.</b> Cada salida gasta uno. Afuera avanzas por el mapa hasta que decides regresar; al volver te curas, pero el día ya se fue.</p><p><b>En la pelea</b> tienes 3 de Mando por ronda. Toca a un soldado y luego a un zombi para atacar (1 de Mando), o usa RESGUARDAR. Las cartas son tu baraja de líder: munición, órdenes y mejoras.</p><p><b>La formación:</b> 3 al frente y 2 en retaguardia. Cada agrupación le pega al soldado del frente de su sector (1 izquierda, 2 centro, 3 derecha); si falta, al del frente más cercano. A los de atrás solo les pegan si el frente queda vacío o si el zombi sabe llegar. Escopeta, lanzallamas y pala solo atacan desde el frente. MOVER cuesta 1 de Mando, una vez por ronda. El número rojo en cada soldado es lo que va a recibir.</p><p><b>Tú también estás en la mesa:</b> de cada agrupación, tus soldados frenan a ${T.frena} zombis. Del tercero en adelante se cuelan y te pegan a ti: llevan el letrero «VA POR TI». Deja menos de 3 por agrupación, usa la bengala (los que jala no cuentan) o cúbrete con Sacos de arena.</p><p>Los zombis vienen en agrupaciones; granadas, fuego y ráfagas le pegan a la agrupación entera.</p><p><b>Cuidado con las reacciones:</b> hay zombis que castigan la explosión o el fuego. Tu Explorador te dice lo que alcanza a ver antes de cada pelea.</p><p><b>Herido de gravedad:</b> el soldado que llega a 0 no cae: queda tendido ${T.graveR} rondas, sin actuar. Cúralo (Camillero o Botiquín) y se levanta, o estabilízalo con 1 de Mando y sale de la pelea con vida. Cada soldado lo aguanta ${T.graveMax} veces por campaña: las cruces rojas de su ficha. Si nadie llega, o a la siguiente, cae y Mammon se lleva su nombre. Véncelo y regresan.</p><p><b>Estados:</b> la gota roja es <b>sangrado</b> (pierde ${T.sangra} al empezar cada turno enemigo, ${T.sangraR} rondas; lo dejan el Perro y el Corredor) y la verde es <b>ácido</b> (el Gaseado: pierde lo que le pusiste y ${T.acidoR} rondas no tiene blindaje ni mejoras). Curar al soldado quita los dos.</p><p><b>El porqué:</b> toca a un soldado y a la izquierda sale de dónde viene su daño, su blindaje y sus estados.</p><p><b>El camino en niebla:</b> cada casilla es «???» hasta que tu Explorador la ve. Su <b>rango</b> dice cuántas casillas ve por parada (E 1 … S 4: primero las siguientes y, si le sobra, las de más allá); el <b>lente</b> de los binoculares, cuánto detalle (tipo, cuántos zombis, cuál es el peor). Si no le alcanza para todas, toca una casilla «???» y elige <b>MIRAR</b> (o <b>IR A CIEGAS</b>). Una vez por mapa puede <b>OTEAR LEJOS</b>. Los lentes salen en SUMINISTROS y se montan en la puerta con raciones. El mapa se recorre arrastrándolo.</p><p><b>Carácter:</b> cada soldado nace con una habilidad propia, al azar: buena (▲ verde), de doble filo (◆ ámbar) o mala (▼ roja). El rango no cambia la suerte. Sale como «?» hasta que se activa por primera vez o termina su primera pelea. Toca al soldado para leerla; si mueve su daño o su blindaje, sale en su porqué. Con armas que le pegan a toda una agrupación, los bonos de daño valen la mitad.</p><p><b>Caminos ocultos.</b> Cada mapa esconde 2 o 3 ramales que no están dibujados y cambian en cada campaña. Tu Explorador puede dar con ellos al llegar a la casilla de donde salen: mientras mejor su rango y sus binoculares, más fácil. Si solo lo presiente, BUSCAR EL PASO gasta 1 de OTEAR LEJOS y lo encuentra seguro. Llevan a un alijo (eliges 1 de 3 cartas), una reliquia (un amuleto), un refugio (un soldado con experiencia) o a la <b>guarida del jefe oculto</b> del mapa. Tomar un ramal cuesta una parada.</p><p><b>Jefes ocultos.</b> Cada uno pelea distinto: hay quien manda desde un lado y solo baja cuando acabas con su horda, quien se retira a media pelea y manda más, quien te roba cartas, quienes se levantan uno al otro y quien es uno solo, muy duro. Antes de pelear, el informe te dice cómo es. Dejan botín de élite, un amuleto y raciones.</p><p><b>Rangos y ascensos.</b> Un soldado asciende por peleas terminadas con vida: de E a D con 2, a C con 2 más, a B con 3 más y a A con 4 más. Al subir gana vida y pega más. A rango S solo llega un A que esté en la mesa cuando caiga un jefe, el del mapa o el oculto.</p><p><b>Pasivas de rango.</b> Cada soldado nace con tres: dos de su familia y una general, sorteadas. Se abren al llegar a rango C, B y A; en rango S la general mejora. Las ves al tocar al soldado y en VER PELOTÓN: ● abierta, ○ todavía cerrada.</p>`,
 `<p><b>You have 30 days.</b> Each outing spends one. Outside you advance along the map until you choose to go back; back home you heal, but the day is gone.</p><p><b>In a fight</b> you get 3 Command per round. Tap a soldier and then a zombie to attack (1 Command), or use TAKE COVER. The cards are your leader's deck: ammo, orders and upgrades.</p><p><b>The formation:</b> 3 in front and 2 in the rear. Each cluster hits the front soldier of its sector (1 left, 2 center, 3 right); if he is missing, the nearest one in front. The rear only gets hit if the front is empty or the zombie knows a way in. Shotgun, flamethrower and shovel only attack from the front. MOVE costs 1 Command, once per round. The red number on each soldier is what he is about to take.</p><p><b>You are on the table too:</b> your soldiers hold ${T.frena} zombies of each cluster. From the third on they slip past and hit you: they carry the “ON YOU” tag. Thin clusters below 3, use the flare (lured ones do not count) or cover yourself with Sandbags.</p><p>Zombies come in clusters; grenades, fire and bursts hit the whole cluster.</p><p><b>Mind the reactions:</b> some zombies punish blasts or fire. Your Scout tells you what he can see before each fight.</p><p><b>Gravely wounded:</b> a soldier who drops to 0 does not fall: he lies down for ${T.graveR} rounds and cannot act. Heal him (Stretcher bearer or Medkit) and he gets up, or stabilize him for 1 Command and he leaves the fight alive. Each soldier can take this ${T.graveMax} times per campaign: the red crosses on his token. If no one reaches him, or the next time, he falls and Mammon takes his name. Beat him and they return.</p><p><b>Statuses:</b> the red drop is <b>bleeding</b> (he loses ${T.sangra} at the start of each enemy turn, for ${T.sangraR} rounds; the Dog and the Runner cause it) and the green one is <b>acid</b> (the Gassed: he loses what you put on him and for ${T.acidoR} rounds he has no armor or upgrades). Healing the soldier removes both.</p><p><b>The why:</b> tap a soldier and, on the left, you see where his damage, armor and statuses come from.</p><p><b>The road in fog:</b> every node is “???” until your Scout sees it. His <b>rank</b> sets how many nodes he sees per stop (E 1 … S 4: the next ones first and, if any are left over, the ones beyond); the binoculars' <b>lens</b> sets how much detail (type, how many zombies, which is the worst). If he cannot cover them all, tap a “???” node and choose <b>LOOK</b> (or <b>GO IN BLIND</b>). Once per map he can take a <b>LONG LOOK</b>. Lenses turn up in SUPPLIES and are fitted at the door for rations. Drag the map to travel it.</p><p><b>Character:</b> every soldier is born with a trait of his own, at random: good (green ▲), double-edged (amber ◆) or bad (red ▼). Rank does not change the odds. It shows as “?” until it first triggers or his first fight ends. Tap the soldier to read it; if it moves his damage or armor, it shows in his why. With weapons that hit a whole cluster, damage bonuses are halved.</p><p><b>Hidden paths.</b> Every map hides 2 or 3 side paths that are not drawn and change each campaign. Your Scout may find them on reaching the node they leave from: the better the rank and binoculars, the likelier. If the Scout only senses one, SEARCH FOR THE WAY spends 1 LONG LOOK and finds it for sure. They lead to a cache (pick 1 of 3 cards), a relic (an amulet), a shelter (a seasoned soldier) or the <b>lair of the map's hidden boss</b>. Taking a side path costs a stop.</p><p><b>Hidden bosses.</b> Each fights differently: one commands from the side and only comes down when you wipe out his horde, one withdraws mid-fight and sends more, one steals your cards, two raise each other, and one is alone and very tough. The report before the fight tells you how. They leave elite loot, an amulet and rations.</p><p><b>Ranks and promotions.</b> A soldier is promoted by fights finished alive: E to D after 2, to C after 2 more, to B after 3 more and to A after 4 more. Each rank adds health and damage. Rank S is only for an A who is on the table when a boss falls, the map's or the hidden one.</p><p><b>Rank passives.</b> Each soldier is born with three: two from his family and a general one, drawn at random. They open at rank C, B and A; at rank S the general one improves. You see them by tapping the soldier and under VIEW PLATOON: ● open, ○ still locked.</p>`);
let faseAnt=null;
function pintar(){if(!raiz.classList.contains('on')||!P)return;
 // antes de repintar se anota dónde estaba cada ficha y carta: lo que se mueve se desliza, lo nuevo entra y lo que muere cae
 const vivo=!turbo&&fase==='pelea'&&faseAnt==='pelea',prev=new Map();
 if(vivo)raiz.querySelectorAll('[data-id]').forEach(e=>prev.set(e.dataset.id,{r:e.getBoundingClientRect(),h:e.classList.contains('ft')?e.outerHTML:null}));
 let h=fase==='inicio'&&P.inicio?pInicio():fase==='bunker'?(SALA&&CU?'':pBunker()):fase==='mapa'?pMapa():fase==='informe'?pInforme():fase==='pelea'?pPelea():fase==='premio'?pPremio():fase==='entre'?pEntre():pFin();
 if(modal)h+=`<div class="cModal"><div class="caja">${modal.img?`<div class="img ${modal.sil?'sil':''}" style="background-image:url(${modal.img})"></div>`:''}<h2>${modal.t}</h2><p>${modal.x}</p>${modal.cartas?(T.rarExp?`<div class="bot3">${modal.cartas.map(k=>opCarta(k,`data-a="toma" data-id2="${k}"`)).join('')}</div><div class="ops"><button class="chico" data-a="toma" data-id2="">${D('NINGUNA','NONE')}</button></div>`:`<div class="ops">${modal.cartas.map(k=>`<button class="chico" data-a="toma" data-id2="${k}">${D(...CARTAS[k].n)}</button>`).join('')}</div>`):modal.sinOk?'':`<div class="ops"><button class="${modal.no?'':'rojo'}" data-a="okm">${modal.no?D('CANCELAR','CANCEL'):D('SEGUIR','CONTINUE')}</button></div>`}</div></div>`;
 if(expV)h+=pExp();
 if(P.legado&&P.legado.length&&fase!=='pelea'&&!zoom&&!modal)h+=pLegado();
 if(tiendaV&&fase==='bunker')h+=pTienda();
 if(P.paga&&fase==='bunker'&&!zoom&&!modal)h+=pPaga();
 if(CU&&fase==='bunker'&&!zoom&&!modal&&!P.paga)h+=pCuartel();
 if(zoom)h+=`<div class="cModal" data-a="okz">${zoom.carta?`<div class="zFila"><div class="zc">${zoom.carta}</div><div class="zTxt">${zoom.x}</div></div>`:`<div class="caja">${zoom.x||zoom}</div>`}</div>`;
 raiz.classList.toggle('pelea',fase==='pelea');raiz.classList.toggle('tz',!!(LIG&&fase==='pelea'&&C&&C.turnoZ));raiz.innerHTML=h;raiz.scrollTop=0;medir();tbMonta();if(FXM)regresa();if(expV&&expV.i>=0)xpArma();if(fase==='pelea'){manoReata();manoPon();pvPinta()}else{MH.d=null;MH.q=null;MH.hov=-1}pqPon();mapaPon();
 if(!turbo&&fase==='pelea'){let n=0;
  raiz.querySelectorAll('[data-id]').forEach(e=>{const p=prev.get(e.dataset.id);
   if(p){prev.delete(e.dataset.id);const r=e.getBoundingClientRect(),dx=p.r.left+p.r.width/2-r.left-r.width/2,dy=p.r.top+p.r.height/2-r.top-r.height/2;
    if(Math.abs(dx)+Math.abs(dy)>1.5)e.animate([{transform:`translate(${dx}px,${dy}px)`},{transform:'translate(0,0)'}],{duration:300,easing:'cubic-bezier(.2,.85,.25,1)',composite:'add'})}
   else if(e.classList.contains('ct'))e.animate([{transform:'translate(16em,7em) rotate(28deg)',opacity:0},{opacity:1,offset:.5},{}],{duration:340,delay:70*n++,easing:'cubic-bezier(.2,.8,.2,1)',fill:'backwards'});
   else if(e.classList.contains('ft'))e.animate([{transform:'translateY(-1.8em) scale(1.32)',opacity:0},{opacity:1,offset:.55},{transform:'translateY(.15em) scale(.97)',offset:.82},{}],{duration:330,easing:'ease-out',fill:'backwards'})});
  if(vivo)prev.forEach(p=>{if(!p.h)return;const g=document.createElement('div');g.innerHTML=p.h;const e=g.firstElementChild;e.removeAttribute('data-id');e.removeAttribute('data-a');
   e.style.cssText+=`;position:absolute;left:${p.r.left}px;top:${p.r.top}px;width:${p.r.width}px;height:${p.r.height}px;margin:0;animation:none`;fx.appendChild(e);
   e.animate([{filter:'brightness(2.6) saturate(.4)',transform:'scale(1.06)'},{filter:'brightness(.9) grayscale(.6)',transform:'scale(.92) rotate(-5deg)',opacity:.95,offset:.35},{filter:'brightness(.4) grayscale(1)',transform:'translateY(1.6em) scale(.6) rotate(-16deg)',opacity:0}],{duration:520,easing:'ease-in'}).finished.then(()=>e.remove(),()=>e.remove())})}
 faseAnt=fase}
const zoomZ=z=>({carta:cartaZ(z),x:`<h2>${esc(nomZ(z))}</h2><p>${D('Salud','Health')} <b>${Math.max(0,z.hp)}/${z.max}</b> · ${D('Ataca por','Attacks for')} <b>${z.atq}</b></p><p>${z.jefe||z.elite||P.reac[z.n]?D(...(z.x||['',''])):D('Todavía no sabes cómo reacciona. Lo anotarás cuando lo veas.','You don\'t know how it reacts yet. You\'ll note it down when you see it.')}</p>`});
const vetTxt=s=>{const p=pasDe(s);return (s.ras?`<p><b>${D('Rasgo','Trait')}: ${D(...RASGOS[s.ras].n)}.</b> ${D(...RASGOS[s.ras].x)}</p>`:'')+(p?`<p><b>${D('Pasiva','Passive')}: ${D(...p[1])}.</b> ${D(...p[2])}</p>`:'')+
 `<p><small>${D(`Peleas: ${s.pel}. A las ${T.vetRas} gana un rasgo, a las ${T.vetPas} eliges su pasiva y a las ${T.vetApo} se gana un apodo.`,`Fights: ${s.pel}. At ${T.vetRas} he gains a trait, at ${T.vetPas} you pick his passive, at ${T.vetApo} he earns a nickname.`)}</small></p>`};
const estrellas=s=>{const k=(s.ras?1:0)+(s.pas?1:0)+(s.apo?1:0);return k?`<i class="vet">${'★'.repeat(k)}</i>`:''};
const zoomS=s=>({carta:cartaS(s),x:`<h2>${esc(s.nom)}${s.apo?` <small>«${esc(D(...s.apo))}»</small>`:''}</h2><p><b>${D(...CL[s.cl].n)}</b> · ${D('Rango','Rank')} <b>${s.pel>=T.verRango?s.rg:'?'}</b> · ${D('Salud','Health')} <b>${s.hp}/${s.hpMax}</b></p>${herTxt(s)}<p>${D(...CL[s.cl].x)}</p>${xpTxt(s)}${armaVale(s)?`<p>${armaLin(s).replace('<br>','').replace(/<button[^>]*>.*?<\/button>/,D('· puede subir en VER PELOTÓN.','· can be raised in VIEW PLATOON.'))}</p>`:''}${famTxt(s)}${carTxt(s)}${gustoTxt(s)}${prTxt(s)}${vetTxt(s)}${T.grave&&s.graves?`<p><b>${D('Heridas de gravedad','Grave wounds')}: ${s.graves} ${D('de','of')} ${T.graveMax}.</b> ${s.graves>=T.graveMax?D('Ya no aguanta otra: la próxima vez que llegue a 0, cae.','He cannot take another: next time he drops to 0, he falls.'):D('Cada cruz roja es una vez que estuvo tendido.','Each red cross is a time he was down.')}</p>`:''}`});
const zoomC=k=>({carta:cartaBase(objCarta(k),CARTAS[k].img),x:`<h2>${D(...CARTAS[k].n)}</h2><p>${D(...TIPO_TXT[CARTAS[k].t])}${CARTAS[k].m!=null&&CARTAS[k].t==='orden'?' · '+CARTAS[k].m+' '+D('de Mando','Command'):''}${CARTAS[k].mun?' · '+CARTAS[k].mun+' '+D('de munición','ammo'):''}</p><p>${D(...CARTAS[k].x)}</p>${fusZoomTx(k)}`});


// ---------- expedientes: una lámina de campo por zombi (14-dic). Se llenan por etapas:
// 0 no visto · 1 visto · 2 abatido (descripción, estatura, dibujo) · 3 reacción vista · 4 identificado (debilidad + sello)
const EXP=[{"k": "caminante", "n": "Caminante", "num": "001", "el": 0, "alto": ["1.81 m", "5 ft 11 in", 597, 2070, 1520], "nt": [[140, 330, 620, "El más común. Lento: arrastra el pie izquierdo.", "The most common. Slow: drags its left foot.", -1.5, "", 2], [140, 560, 600, "Pega poco (2) pero aguanta (8).", "Hits soft (2) but takes a beating (8).", 1, "", 2], [140, 740, 600, "Sin reacción conocida. La bengala sí lo jala.", "No known reaction. The flare does pull it in.", -1, "", 3], [140, 1000, 600, "Lleva la chamarra abotonada. Alguien le enseñó a abotonarla.", "His jacket is buttoned up. Someone taught him to button it.", 1.5, "gris", 2], [140, 1420, 600, "DEBILIDAD: ninguna. Solo son muchos.", "WEAKNESS: none. There are just a lot of them.", -1, "rojo", 4], [140, 1610, 330, "↑ la suela suelta: así se oyen venir", "↑ loose sole: you hear them coming", -3, "", 2]]}, {"k": "rezagado", "n": "Rezagado", "num": "002", "el": 0, "alto": ["0.55 m", "1 ft 10 in", 824, 1530, 1573], "nt": [[140, 330, 1250, "Sin piernas. Se arrastra con los codos, siempre atrás de los demás.", "No legs. Drags itself on its elbows, always behind the rest.", -1, "", 2], [140, 500, 1250, "No va hacia la bengala. Ni la voltea a ver.", "It does not go for the flare. Does not even look at it.", 1, "", 3], [140, 640, 1250, "Débil: 1 de ataque, 3 de salud. Uno solo no es problema.", "Weak: 1 attack, 3 health. One alone is no problem.", -0.5, "", 2], [140, 780, 900, "Nunca viene solo.", "It never comes alone.", -2, "rojo", 4], [830, 1760, 650, "↑ uñas llenas de tierra. Lleva mucho tiempo arrastrándose.", "↑ nails full of dirt. It has been crawling for a long time.", -2, "gris", 2]]}, {"k": "soldado", "n": "Soldado infectado", "num": "003", "el": 0, "alto": ["1.80 m", "5 ft 11 in", 480, 2096, 1573], "nt": [[127, 496, 591, "Firme, como si siguiera de guardia. Trae la correa del fusil, sin fusil.", "Standing straight, as if still on watch. Rifle sling, no rifle.", -1, "", 2], [127, 824, 591, "Aguanta mucho: 12 de salud. Pega 3.", "Tough: 12 health. Hits for 3.", 1, "", 2], [127, 1014, 591, "Sin reacción conocida. Solo hay que pegarle mucho.", "No known reaction. You just have to hit it a lot.", -1, "", 3], [127, 1267, 591, "Tenía cara de muchacho. La mitad que le queda.", "He had a boy's face. The half that is left.", 1.5, "gris", 2], [127, 1468, 591, "Gástale granadas aquí: no explota.", "Spend your grenades here: it does not burst.", -1.5, "rojo", 4], [591, 2154, 845, "↑ el casco con el tiro. No le sirvió.", "↑ helmet with a bullet hole. No use.", -2, "", 2]]}, {"k": "perro", "n": "Perro infectado", "num": "004", "el": 0, "alto": ["0.78 m", "2 ft 7 in", 1066, 1647, 1573], "nt": [[140, 330, 1300, "Pastor alemán. Collar del ejército, correa rota.", "German shepherd. Army collar, broken leash.", -1, "", 2], [140, 480, 1300, "OLFATEA antes de atacar: descubre al oculto la mitad de las veces.", "SNIFFS before attacking: it finds the hidden one half the time.", 0.8, "", 3], [140, 620, 1300, "MUERDE: al que hiere lo deja sangrando. Curarlo lo corta.", "BITES: whoever it wounds is left bleeding. Healing stops it.", -1, "", 3], [140, 830, 1150, "¿De quién era? Nadie lo vino a buscar.", "Whose dog was it? Nobody came looking for it.", 1.2, "gris", 2], [800, 1820, 700, "Frágil: 4 de salud. Mátalo antes de que huela.", "Fragile: 4 health. Kill it before it smells you.", -1.5, "rojo", 4], [640, 2010, 700, "↑ la nariz siempre pegada al suelo", "↑ nose always to the ground", -3, "", 2]]}, {"k": "enfermera", "n": "Enfermera infectada", "num": "005", "el": 0, "alto": ["1.64 m", "5 ft 5 in", 496, 2086, 1531], "nt": [[140, 330, 560, "Sigue cargando el maletín. No lo suelta.", "Still carrying her bag. She will not let go.", -1.5, "", 2], [140, 560, 560, "Casi no pelea: pega 1.", "She barely fights: hits for 1.", 1, "", 2], [140, 700, 540, "A veces trae SUERO en el cinturón: baja la infección.", "Sometimes she carries SERUM on her belt: it lowers infection.", -1, "", 3], [140, 1030, 540, "No le apunten a la cara. Nadie me hizo caso.", "Don't aim for her face. Nobody listened to me.", 1.5, "gris", 2], [140, 1250, 540, "Que caiga primero: puede soltar el suero.", "Drop her first: she may drop the serum.", -1, "rojo", 4], [140, 1395, 470, "↓ medio frasco. ¿Para quién lo guardaba?", "↓ half a vial. Who was she saving it for?", -2, "", 2]]}, {"k": "portador", "n": "Portador", "num": "006", "el": 0, "alto": ["1.88 m", "6 ft 2 in", 539, 2107, 1552], "nt": [[140, 330, 1300, "Hinchado. Se huele desde veinte metros.", "Bloated. You can smell it from twenty yards.", -1, "", 2], [140, 470, 420, "Pega 2, aguanta 9.", "Hits 2, takes 9.", 1, "", 2], [140, 730, 400, "Bala sí. Fuego sí.", "Bullets, yes. Fire, yes.", -1, "", 3], [140, 930, 400, "NADA DE GRANADAS: si revienta por explosión salen dos.", "NO GRENADES: if a blast bursts it, two crawl out.", -2, "rojo", 3], [140, 1300, 400, "↓ dos adentro. Dupree no quiere hablar de esto.", "↓ two inside. Dupree won't talk about it.", -1.5, "gris", 2]]}, {"k": "corredor", "n": "Corredor", "num": "007", "el": 0, "alto": ["1.75 m", "5 ft 9 in", 507, 2049, 1573], "nt": [[127, 333, 1373, "Flaco. Corre con las manos por delante: pega 4 y DESGARRA (deja sangrando).", "Skinny. Runs hands first: hits for 4 and TEARS (leaves you bleeding).", -1, "", 2], [127, 496, 718, "BRECHA: si queda un hueco al frente, se cuela y le pega a los de atrás.", "BREACH: if there is a gap up front, it slips through and hits the rear.", 0.8, "", 3], [127, 1162, 401, "Tapa el hueco y pierde el paso.", "Fill the gap and it loses its way in.", -1.5, "rojo", 4], [127, 1320, 401, "Descalzo. ¿Dónde dejó las botas?", "Barefoot. Where did he leave his boots?", 1.5, "gris", 2], [127, 1531, 444, "↓ la planta del pie, rota por el alambre", "↓ the sole of the foot, torn by the wire", -2, "", 2]]}, {"k": "gaseado", "n": "Gaseado", "num": "008", "el": 0, "alto": ["1.70 m", "5 ft 7 in", 660, 2091, 1600], "nt": [[127, 333, 1373, "La máscara rota, un vidrio estrellado. Tose sin parar.", "Broken mask, one lens shattered. Coughs nonstop.", -1, "", 2], [127, 486, 1373, "A DISTANCIA: escupe el gas a cualquiera de las dos filas.", "RANGED: spits gas at either row.", 0.8, "", 3], [127, 676, 317, "ÁCIDO: deshace el blindaje y lo que le pusiste. Cúralo.", "ACID: eats the armor and what you put on him. Heal him.", -1.5, "", 3], [127, 972, 296, "No ve a los ocultos.", "It can't see hidden ones.", 1, "", 3], [127, 1267, 296, "Se ahoga dentro de su propia máscara.", "Drowning inside its own mask.", 1.2, "gris", 2], [190, 2154, 496, "↑ gotea por dentro", "↑ the lens drips inside", -2, "", 2], [739, 2160, 739, "Precisión: el Tirador lo tumba.", "Precision: one Marksman shot.", -1.5, "rojo", 4]]}, {"k": "artillero", "n": "Artillero blindado", "num": "009", "el": 0, "alto": ["1.85 m", "6 ft 1 in", 486, 2096, 1573], "nt": [[127, 496, 634, "Artillero de bombardero. Chamarra de borrego y chaleco de placas.", "Bomber gunner. Sheepskin jacket and a plated vest.", -1, "", 2], [127, 834, 634, "ACORAZADO: las balas le hacen 2 menos.", "ARMORED: bullets do 2 less.", 1, "", 3], [127, 1014, 634, "Lento. Pega 3, aguanta 7.", "Slow. Hits 3, takes 7.", -1, "", 2], [127, 1236, 634, "¿Cómo se bajó del avión? Nadie quiere adivinar.", "How did he get off the plane? Nobody wants to guess.", 1.2, "gris", 2], [127, 1478, 634, "Explosión, fuego o pala. Balas no.", "Blast, fire or shovel. Not bullets.", -1.5, "rojo", 4], [127, 1626, 612, "↓ placa con la bala aplastada adentro", "↓ plate with the flattened bullet inside", -2, "", 2]]}, {"k": "corneta", "n": "Corneta", "num": "010", "el": 0, "alto": ["1.74 m", "5 ft 9 in", 496, 2096, 1573], "nt": [[127, 333, 1373, "Sigue tocando. La quijada rota; la boca le abre de más.", "Still playing. Broken jaw; the mouth opens too wide.", -1, "", 2], [127, 655, 591, "CHILLÓN: si la bengala lo atrae, llama a otro.", "SCREAMER: if the flare lures it, it calls another.", 1, "", 3], [127, 908, 591, "Pega poquito (1). Aguanta 6.", "Barely hits (1). Takes 6.", -1, "", 2], [127, 1162, 591, "Toca diana. Siempre diana, aunque sea de noche.", "It plays reveille. Always reveille, even at night.", 1.2, "gris", 2], [127, 1415, 591, "No le prendas la bengala cerca: mátalo primero.", "Don't light the flare near it: kill it first.", -1.5, "rojo", 4], [127, 1690, 549, "↓ la boquilla, mordida", "↓ the mouthpiece, bitten", -2, "", 2]]}, {"k": "tanquista", "n": "Tanquista infectado", "num": "011", "el": 0, "alto": ["1.72 m", "5 ft 8 in", 454, 2096, 1542], "nt": [[127, 486, 655, "Casco acolchado y overol quemados. Todavía humea.", "Padded helmet and burned coveralls. Still smoking.", -1, "", 2], [127, 760, 655, "FÉNIX: si muere quemado, se vuelve a levantar. Más fuerte.", "PHOENIX: if it dies burning, it gets back up. Stronger.", 1, "", 3], [127, 1014, 655, "Pega 2, aguanta 11.", "Hits 2, takes 11.", -1, "", 2], [127, 1214, 655, "Salió del tanque. Los otros tres no.", "He got out of the tank. The other three didn't.", 1.2, "gris", 2], [127, 1415, 655, "Nada de fuego. Bala o explosión.", "No fire. Bullets or blasts.", -1.5, "rojo", 4], [158, 2101, 591, "↑ dedos pegados, brasas por dentro", "↑ fused fingers, embers inside", -2, "", 2]]}, {"k": "comando", "n": "Comando infectado", "num": "012", "el": 0, "alto": ["1.20 m", "3 ft 11 in", 729, 2017, 1632], "nt": [[127, 333, 1014, "Gorro de lana, la cara pintada. Siempre agachado, listo para saltar.", "Knit cap, painted face. Always crouched, ready to leap.", -1, "", 2], [127, 528, 1014, "PERFORADOR: los dedos son cuchillas, ignoran el blindaje.", "PIERCER: its fingers are blades; they ignore armor.", 0.8, "", 3], [127, 781, 486, "Pega 4, aguanta 7.", "Hits 4, takes 7.", -1, "", 2], [127, 972, 486, "Respeta la formación: va por el de enfrente.", "It keeps to the formation: it goes for the one in front.", 1, "", 3], [127, 1267, 486, "Agachado mide 1.20. De pie, como uno de nosotros.", "Crouched, under four feet. Standing, as tall as one of us.", 1.2, "gris", 2], [127, 1510, 486, "Mátalo antes de que llegue: los sacos no sirven.", "Kill it before it reaches you: sandbags are useless.", -1.5, "rojo", 4], [137, 2202, 845, "↑ uñas limadas contra algo", "↑ nails filed down on something", -2, "", 2]]}, {"k": "paracaidista", "n": "Paracaidista infectado", "num": "013", "el": 0, "alto": ["1.78 m", "5 ft 10 in", 760, 2017, 1573], "nt": [[127, 333, 1373, "Cayó con el cuello roto. Sigue arrastrando las cuerdas del paracaídas.", "It landed with a broken neck. Still dragging its parachute cords.", -1, "", 2], [127, 496, 1373, "INFILTRACIÓN: cae en la retaguardia y le pega a los de atrás.", "INFILTRATION: it drops behind your line and hits the rear.", 0.8, "", 3], [127, 803, 465, "No ve a los ocultos.", "It can't see hidden ones.", -1, "", 3], [127, 993, 465, "Pega 3, aguanta 9.", "Hits 3, takes 9.", 1, "", 2], [127, 1214, 465, "¿Cuántos se quedaron colgados en los árboles?", "How many are still hanging in the trees?", 1.2, "gris", 2], [127, 1478, 465, "Deja a alguien que aguante atrás.", "Keep someone tough in the rear.", -1.5, "rojo", 4], [180, 2160, 739, "↑ la rama de donde se soltó", "↑ the branch it came loose from", -2, "", 2]]}, {"k": "remendado", "n": "El Remendado", "num": "014", "el": 1, "alto": ["2.60 m", "8 ft 6 in", 634, 2101, 1584], "nt": [[127, 333, 1373, "Cosido con pedazos de varios. Un brazo no es suyo. Las botas tampoco.", "Stitched from pieces of several men. One arm isn't his. Neither are the boots.", -1, "", 2], [127, 486, 1373, "Cada vez que cae otro zombi, se REMIENDA 3. La bengala no lo atrae. Pega 4, aguanta 24.", "Every time another zombie falls, it MENDS 3. The flare doesn't lure it. Hits 4, takes 24.", 0.8, "", 3], [127, 697, 486, "¿Alguno de esos pedazos era de los nuestros?", "Were any of those pieces ours?", 1.2, "gris", 2], [127, 1003, 486, "Mátalo PRIMERO, antes que a los demás.", "Kill it FIRST, before the others.", -1.5, "rojo", 4], [180, 2154, 634, "↑ puntada fresca, tirante", "↑ fresh stitch, pulled tight", -2, "", 2]]}];
// los 8 nuevos todavía no tienen lámina: su expediente es una hoja a máquina con su ficha provisional y tres notas (abatido, reacción, debilidad)
const EXP_SIN=[['ratas','Ratas de trinchera','Trench rats',['Decenas. Salen del barro de la trinchera, todas juntas.','Dozens. They pour out of the trench mud, all at once.'],['ENJAMBRE: el tiro a una sola quita 1. Muerden y dejan sangrando.','SWARM: a shot at one takes 1. They bite and leave you bleeding.'],['Fuego, granadas y ráfagas se las llevan a todas.','Fire, grenades and bursts take them all.']],
 ['portero','El Portero','The Doorman',['Carga una puerta arrancada de sus bisagras. No la suelta.','It carries a door torn off its hinges. It will not let go.'],['LA PUERTA: los demás de su agrupación reciben 2 menos de bala.','THE DOOR: the others in its cluster take 2 less from bullets.'],['Fuego, explosión y filo no pasan por la puerta: pasan por un lado.','Fire, blasts and blades do not go through the door: they go around.']],
 ['encadenados','Encadenados','The Chained',['Dos presos. La cadena no se rompió cuando murieron.','Two prisoners. The chain did not break when they died.'],['CADENA: si le pegas a uno solo, el otro lo jala y el golpe hace la mitad.','CHAIN: hit one alone and the other yanks him: the hit deals half.'],['Pégales a los dos a la vez: escopeta entre ambos o un arma de agrupación.','Hit both at once: shotgun between them, or a cluster weapon.']],
 ['dinamitero','Dinamitero','Dynamiter',['Trae los cartuchos amarrados al pecho. La mecha ya está prendida.','Sticks strapped to its chest. The fuse is already lit.'],['No pega: EXPLOTA. 5 al que alcanza y 2 a los de al lado.','It does not hit: it BLOWS UP. 5 to whoever it reaches, 2 to those beside.'],['Mátalo antes y revienta entre los suyos. Suprimido no explota.','Kill it first and it bursts among its own. Suppressed, it does not blow.']],
 ['buzo','El Buzo','The Diver',['Escafandra de bronce. Algo respira adentro, despacio.','A bronze diving suit. Something breathes inside, slowly.'],['ESCAFANDRA: ningún golpe le quita más de 3.','DIVING SUIT: no hit takes more than 3.'],['Muchos golpes chicos y lo que quema: ráfagas y fuego.','Many small hits and what burns: bursts and fire.']],
 ['reflector','El Reflector','The Searchlight',['Carga un reflector de antiaéreos. Sigue prendido.','It hauls an anti-aircraft searchlight. Still on.'],['ALUMBRA: nadie puede ocultarse y los tiros desde atrás hacen 1 menos.','LIGHTS YOU UP: nobody can hide and shots from the rear deal 1 less.'],['Se apaga de cerca: escopeta, pala o lanzallamas, desde el frente.','Put it out up close: shotgun, shovel or flamethrower, from the front.']],
 ['capellan','Capellán infectado','Infected chaplain',['Sigue rezando. No se entiende a quién.','Still praying. You cannot tell to whom.'],['BENDICE: los de su agrupación no arden ni quedan suprimidos o marcados.','BLESSES: its cluster does not burn and cannot be suppressed or marked.'],['Primero él, de un tiro directo. Después los demás.','Him first, with a direct shot. Then the rest.']],
 ['interferencia','La Interferencia','The Interference',['Un radiotelegrafista. De su equipo solo sale estática.','A radio operator. Only static comes out of his set.'],['INTERFERENCIA: mientras viva tienes 1 de Mando menos. La bengala no lo atrae.','JAMMING: while it lives you have 1 less Command. The flare does not lure it.'],['Primero él. En cuanto cae, vuelven tus órdenes.','Him first. The moment it falls, your orders come back.']]];
if(T.bestia3)EXP_B3.forEach(x=>EXP_SIN.push(x));if(T.demMenor)EXP_DM.forEach(x=>EXP_SIN.push(x));
EXP_SIN.forEach((x,i)=>EXP.push({k:x[0],n:x[1],en:x[2],num:String(15+i).padStart(3,'0'),el:0,sin:1,nt:[[150,1730,1450,x[3][0],x[3][1],-0.6,'',2],[150,1905,1450,x[4][0],x[4][1],0.4,'',3],[150,2090,1450,x[5][0],x[5][1],-0.3,'',4]]}));
const nomE=e=>e.en?D(e.n,e.en):TR(e.n);
const EXP_N=Object.fromEntries(EXP.map(e=>[e.n,e])),SINREAC={'Caminante':1,'Soldado infectado':1};
// cómo se identifica cada uno: la debilidad de su lámina, puesta a prueba en la pelea
const REGLA={'Caminante':(z,t)=>P.muertos[z.n]>=5,'Rezagado':(z,t)=>P.muertos[z.n]>=3,'Perro infectado':z=>!z.actuo,'Portador':(z,t)=>t==='bala'||t==='fuego',
 'Soldado infectado':(z,t)=>t==='expl','Corredor':()=>enPie().filter(u=>u.pos<3).length===3,'Gaseado':()=>C.quien&&C.quien.cl==='tirador'&&!C.quien.pancho,
 'Artillero blindado':(z,t)=>t==='expl'||t==='fuego'||t==='filo','Corneta':z=>!z.actuo&&!z.fueProv,'Tanquista infectado':(z,t)=>t==='bala'||t==='expl',
 'Comando infectado':z=>!z.actuo,'Paracaidista infectado':()=>C.quien&&C.quien.pos>=3,'El Remendado':()=>!C.bajasZ};
// los nuevos se identifican ganándoles con su contrarresto
Object.assign(REGLA,{'El Impenitente':z=>dmBend(z),'El Notario':()=>new Set(enPie().map(u=>famDe(u.cl))).size>=5,'La Comadrona':(z,t)=>t==='fuego','El Coro':()=>enPie().some(u=>u.cl==='bar'||u.cl==='capellan'),'El Sastre':(z,t,p)=>t==='filo'||(z.cost||0)>0,'El Tamborilero':()=>true,'El Huésped':()=>true});
Object.assign(REGLA,{'Francotirador infectado':()=>!!C.quien&&C.quien!=='heroe'&&!!C.quien.cl&&!!CL[C.quien.cl].largo,'El Obús':z=>!(z.tiros>0),'La Barricada':(z,t)=>t==='expl','El Devuelto':(z,t)=>t==='fuego','La Marea':(z,t)=>t==='fuego'||t==='expl'||!!C.area,'Penitente':(z,t)=>t==='expl'||t==='fuego','El Carnicero':z=>!z.hirio,'El Susurrador':()=>enPie().some(u=>u.cl==='capellan'),'La Sirena':z=>C.ronda-(z.b3V||0)<=2,'El Pánico':()=>enPie().some(u=>u.cl==='zapador')});
Object.assign(REGLA,{'Ratas de trinchera':(z,t)=>t==='fuego'||t==='expl'||!!C.area,'El Portero':(z,t)=>t!=='bala','Encadenados':()=>!!(C.area||PAR),'Dinamitero':z=>!z.actuo,
 'El Buzo':(z,t)=>t==='fuego'||!!C.area,'El Reflector':()=>!!C.quien&&C.quien!=='heroe'&&C.quien.pos<3,'Capellán infectado':(z,t)=>t==='bala'&&!C.area,'La Interferencia':z=>!z.actuo});
function expId(n){if(!EXP_N[n]||P.ident[n])return;P.ident[n]=1;if(C)aviso(D(`Expediente: <b>${esc(nomE(EXP_N[n]))}</b> identificado.`,`File: <b>${esc(nomE(EXP_N[n]))}</b> identified.`))}
function expMuere(z,t){if(!C)return;expIni();P.muertos[z.n]=(P.muertos[z.n]||0)+1;P.visto[z.n]=1;const r=REGLA[z.n];try{if(r&&r(z,t))expId(z.n)}catch(e){}C.bajasZ=(C.bajasZ||0)+1}
function etapa(n){const k=(P.muertos||{})[n]||0;if(P.ident&&P.ident[n])return 4;if(k&&(P.reac[n]||(SINREAC[n]&&k>=2)))return 3;if(k)return 2;return P.visto[n]?1:0}
let expV=null;const XZ={z:1,x:0,y:0};
function pExp(){expIni();const L=EXP.map(e=>({e,et:etapa(e.n)})),hay=L.filter(x=>x.et>=2).length;
 if(expV.i<0)return `<div class="xpF"><div class="xpTop"><h2>${D('EXPEDIENTES','FIELD FILES')} <small>${hay}/${EXP.length}</small></h2><button class="chico" data-a="xpX">✕</button></div>
  <div class="xpG">${L.map(({e,et},i)=>`<div class="xpT e${et}" data-a="xpA" data-i="${i}">${et?(e.sin?`<span class="xm xs" style="background-image:url(${Z_EXTRA[e.n].img})"></span>`:`<span class="xm" style="background-position:${(i%7)/6*100}% ${i<7?0:100}%"></span>`):'<span class="xq">?</span>'}<b>N.º ${e.num}</b><em>${et>=2?esc(nomE(e)):'???'}</em><i>${[2,3,4].map(k=>`<u class="${et>=k?'on':''}"></u>`).join('')}</i></div>`).join('')}</div>
  <p class="xpPie">${D('Se llenan peleando: al abatirlo, al ver cómo reacciona y al ganarle con su debilidad.','They fill in as you fight: when you kill it, when you see how it reacts, and when you beat it with its weakness.')}</p></div>`;
 const {e,et}=L[expV.i],en=LANG==='en',t=x=>en?x[4]:x[3];
 let n='';if(et>=2){
  n+=`<div class="xNum">${D('EXPEDIENTE','FILE')} N.º ${e.num}${e.el?' · '+D('ÉLITE','ELITE'):''}</div><div class="xNom"><u>${esc(nomE(e))}</u></div>`;
  if(et>=4)n+=`<div class="xSel">${D('IDENTIFICADO','IDENTIFIED')}</div>`;
  e.nt.forEach(x=>{if(x[7]>et)return;const ar=/^[↑↓←]/.test(t(x));n+=`<div class="xT ${x[6]}" style="left:${x[0]}px;top:${x[1]}px;width:${x[2]}px;transform:rotate(${x[5]}deg)">${ar||x[6]?'':'— '}${esc(t(x))}</div>`});
  const [ae,aen,top,base,rx]=e.alto||['','',0,0,0];if(e.alto)n+=`<div class="xLn" style="left:${rx-120}px;top:${top}px;width:110px"></div><div class="xAl" style="left:${rx-420}px;top:${top-70}px;width:300px">${en?aen:ae}</div><div class="xLn" style="left:${rx-90}px;top:${base}px;width:80px"></div><div class="xAl" style="left:${rx-260}px;top:${base-62}px;width:160px;font-size:48px">0</div>`}
 else n+=`<div class="xNum">${D('EXPEDIENTE','FILE')} N.º ${e.num}</div><div class="xNom"><u>???</u></div><div class="xT" style="left:140px;top:360px;width:900px">${D('Avistado. Todavía no lo has abatido.','Sighted. You have not killed one yet.')}</div>`;
 return `<div class="xpF xpV"><div class="xpTop"><button class="chico" data-a="xpL">‹ ${D('LISTA','LIST')}</button><span class="xpC">${expV.i+1} / ${EXP.length}</span><button class="chico" data-a="xpX">✕</button></div>
  <button class="xpFl l" data-a="xpP" ${expV.i?'':'disabled'}>‹</button><button class="xpFl r" data-a="xpN" ${expV.i<EXP.length-1?'':'disabled'}>›</button>
  <div class="xpZona"><div class="xpHoja ${et<2?'vela':''}" style="${e.sin?`background-image:url(${Z_EXTRA[e.n].img}),linear-gradient(160deg,#e4d8ba,#cbbd9b);background-size:960px auto,100% 100%;background-position:center 400px,0 0`:`background-image:url(exp-par-${(expV.i>>1)+1}.png),url(exp-minis.png);background-size:100% 200%,700% 200%;background-position:0 ${expV.i%2?100:0}%,${(expV.i%7)/6*100}% ${expV.i<7?0:100}%`}">${n}</div></div><p class="xpAy">${D('Toca la hoja para acercar · arrastra para moverla','Tap the page to zoom in · drag to move it')}</p></div>`}
// la hoja mide 1752×2336: se escala entera a la pantalla; un toque acerca al punto tocado, otro la regresa
function xpPon(anim){const z=raiz.querySelector('.xpZona'),h=raiz.querySelector('.xpHoja');if(!z||!h)return;const r=z.getBoundingClientRect(),k=Math.min(r.height/2336,r.width/1752)*XZ.z;
 h.style.transition=anim?'transform .28s cubic-bezier(.2,.8,.2,1)':'none';h.style.transform=`translate(${r.width/2-876*k+XZ.x}px,${r.height/2-1168*k+XZ.y}px) scale(${k})`}
function xpArma(){const z=raiz.querySelector('.xpZona');if(!z)return;xpPon(false);let d=null;
 z.onpointerdown=ev=>{d={x:ev.clientX,y:ev.clientY,ox:XZ.x,oy:XZ.y,m:false};z.setPointerCapture(ev.pointerId)};
 z.onpointermove=ev=>{if(!d)return;const dx=ev.clientX-d.x,dy=ev.clientY-d.y;if(Math.hypot(dx,dy)>8)d.m=true;if(d.m&&XZ.z>1){XZ.x=d.ox+dx;XZ.y=d.oy+dy;xpPon(false)}};
 z.onpointerup=ev=>{if(!d)return;const m=d.m;d=null;if(m)return;const r=z.getBoundingClientRect();
  if(XZ.z>1){XZ.z=1;XZ.x=XZ.y=0}else{const f=2.4,cx=ev.clientX-r.left-r.width/2,cy=ev.clientY-r.top-r.height/2;XZ.z=f;XZ.x=-cx*(f-1);XZ.y=-cy*(f-1)}xpPon(true)}}

// ---------- toques ----------
let arrastro=false;
async function sobreZ(z,repartir){if(!z||!C||fase!=='pelea')return;const s=C.sel;
 if(s&&s.t==='u'){const u=C.mesa[s.i];if(u&&!u.usado)return accion(()=>atacar(u,z,repartir))}
 if(s&&s.t==='c'&&CARTAS[C.mano[s.i]].obj==='z')return accion(()=>jugarCarta(s.i,{z}));
 zoom=zoomZ(z);pintar()}
const AC={pac(t,i){pacElige(+t.dataset.i)},tRompe(t,i){comprar('romper',i)},trv(){zoom=trZoom();son(sVuelta);pintar()},
 cerrar(){deMain=0;raiz.classList.remove('on');try{HORDA.alCerrar&&HORDA.alCerrar()}catch(e){}fx.innerHTML='';vz.innerHTML='';clearTimeout(heEsp);son(()=>sonarMus('menu'))},
 reinicia(){modal={no:1,t:D('¿EMPEZAR DE NUEVO?','START OVER?'),x:D('Se borra esta campaña de prueba. El juego normal no se toca.','This test campaign is erased. The main game is untouched.')+` <button class="chico rojo" data-a="reinicia2">${D('SÍ, BORRAR','YES, ERASE')}</button>`};pintar()},
 reinicia2(){modal=null;MAPA.carta=false;nueva();pintar()},
 carta(){MAPA.carta=true;fase='mapa';pintar()},mapaLejos(){if(fase!=='mapa'||ocupado)return;if(!MAPA.lejos&&MAPA.S&&MAPA.S.isConnected){MAPA.sx=MAPA.S.scrollLeft;MAPA.sy=MAPA.S.scrollTop}MAPA.lejos=!MAPA.lejos;MAPA.anim=null;MAPA.sel=null;MAPA.otea=false;MAPA.S=null;pintar()},
 cartaFin(){MAPA.carta=false;fase=P.fin?'fin':'entre';pintar()},otroMapa(){sigMapa()},
 ayuda(){zoom=`<h2>${D('CÓMO SE JUEGA','HOW TO PLAY')}</h2>${AYUDA_AB()}${AYUDA1()}${AYUDA2()}${AYUDA3()}${AYUDA()}`;pintar()},pelo(){zoom=pelLista();son(sVuelta);pintar()},armasube(t,i){if(armaSube(i)){son(sVuelta);sfxS&&sfxS('medalla');zoom=pelLista();guardar();pintar()}},
 okm(){modal=null;pintar()},guaEntra(){const id=MAPA.guaVer;modal=null;MAPA.guaOk=id;accion(()=>irA(id))},volver(t){volverPide(+t.dataset.id)},volverSi(t){volverA(+t.dataset.id)},
 xpo(){expV={i:-1};pintar()},xpX(){expV=null;pintar()},xpL(){expV={i:-1};pintar()},
 xpA(t,i){expV={i};XZ.z=1;XZ.x=XZ.y=0;son(sVuelta);pintar()},xpP(){if(expV.i>0){expV.i--;XZ.z=1;XZ.x=XZ.y=0;pintar()}},xpN(){if(expV.i<EXP.length-1){expV.i++;XZ.z=1;XZ.x=XZ.y=0;pintar()}},okz(){zoom=null;pintar()},nada(){},
 salir(){salir()},regresa(){regresar()},marcha(){marchaForzada()},abre(){abrirPuerta(true)},noabre(){abrirPuerta(false)},
 ir(t){accion(()=>irA(t.dataset.id))},mirar(t){if(!mirarNodo(t.dataset.id)&&!MAPA.otea){MAPA.sel=null;exDice('nomira');son(sVuelta);pintar()}},elige(t){MAPA.sel=MAPA.sel===t.dataset.id?null:t.dataset.id;if(MAPA.sel)delete MAPA.clT['x'+MAPA.sel];son(sDesliz);pintar()},busca(){if(!(P.otear>0)||!ocPista())return;P.otear--;buscaOcultos(nodo(P.pos),1);exDice('secreto');son(sVuelta);guardar();pintar()},jlado(){joInfo()},otear(){if(!(P.otear>0))return;MAPA.otea=!MAPA.otea;MAPA.sel=null;if(MAPA.otea)exDice('otea');son(sDesliz);pintar()},lente(){mejoraLente()},
 sold(t,i){const s=P.plantel.find(x=>x.id===i);if(!s)return;if(esStaff(s)||ocupadoS(s)){zoom=zoomS(s);return pintar()}const k=P.van.indexOf(i);if(k>=0)P.van.splice(k,1);else if(T.resv&&P.res===i)P.res=null;else if(P.van.length<T.salidaMax)P.van.push(i);else if(T.resv&&!resS()&&s.hp>0&&!s.caido)P.res=i;else{zoom=zoomS(s);return pintar()}son(sVuelta);guardar();pintar()},
 frm(t,i){if(C.resSel)return resCambia(i);if(C.swap==null)C.swap=i;else if(C.swap===i)C.swap=null;else{[C.form[C.swap],C.form[i]]=[C.form[i],C.form[C.swap]];C.swap=null}son(sVuelta);pintar()},
 ent(t,i){if(C.swapO==null)C.swapO=i;else{[C.orden[C.swapO],C.orden[i]]=[C.orden[i],C.orden[C.swapO]];C.swapO=null}son(sVuelta);pintar()},
 pto(t){const p=+t.dataset.p,s=C.sel;
  if(fase==='informe'){if(C.swap!=null){C.form[C.swap]=p;C.swap=null;son(sVuelta)}return pintar()}
  if(fase!=='pelea'||C.turnoZ)return;
  if(s&&s.t==='u'&&C.mov){mover(C.mesa[s.i],p);return pintar()}
  aviso(s&&s.t==='u'?D('Para moverlo ahí usa MOVER (1 de Mando, una vez por ronda).','To move him there use MOVE (1 Command, once per round).'):D('Puesto vacío. Toca a un soldado y usa MOVER para ocuparlo.','Empty post. Tap a soldier and use MOVE to fill it.'));pintar()},
 mueve(){const s=C.sel;if(s&&s.t==='u'&&((!C.movio&&C.mando>=1)||C.guia>0)){C.mov=true;pintar()}},nomov(){C.mov=false;pintar()},
 zi(t){const z=zPorId(t.dataset.id2);if(z){zoom=zoomZ(z);pintar()}},
 pelear(){accion(empezar)},
 cuartel(){CU={tab:'radio',mis:null,sel:[],pas:null};ofPre([staffDe('radioperador'),staffDe('mensajero'),staffDe('cirujano'),vivosP().find(s=>s.cl==='camillero')]);cuHabla();cuMus();son(sVuelta);pintar()},cuX(){CU=null;cuMus();if(deMain){deMain=0;return AC.cerrar()}pintar()},homVer(t,i){if(!CU)return;const r=t.getBoundingClientRect(),R=raiz.getBoundingClientRect(),k=(R.width/(raiz.offsetWidth||R.width))||1;CU.hom=i;CU.homV=0;CU.homO=[Math.round((r.left+r.width/2-R.left-R.width/2)/k),Math.round((r.top+r.height/2-R.top-R.height/2)/k)];son(sVuelta);pintar()},homGira(t){if(!CU)return;CU.homV=CU.homV?0:1;const e=raiz.querySelector('.cPlG');if(e)e.classList.toggle('vta',!!CU.homV);son(sDesliz)},homX(){if(!CU)return;CU.hom=null;pintar()},salaIr(t,i){if(window.HORDA&&HORDA.irLugar)HORDA.irLugar(i)},cuTab(t){if(!CU)return;CU.hom=null;CU.tab=t.dataset.id2;CU.mis=null;CU.pas=null;CU.sel=[];cuHabla();cuMus();pintar()},cuMsj(t,i){const m=staffDe('mensajero');if(msjManda(i)&&CU){CU.dice=ofHabla(m,'sale');pintar()}},
 cuMis(t,i){CU.mis=i;CU.sel=[];pintar()},cuMisX(){CU.mis=null;pintar()},cuSel(t,i){const k=CU.sel.indexOf(i);if(k>=0)CU.sel.splice(k,1);else if(CU.sel.length<3)CU.sel.push(i);pintar()},cuMisOk(){if(misManda(CU.mis,CU.sel)){CU.mis=null;CU.sel=[];CU.dice=ofHabla(staffDe('radioperador'),'manda')}pintar()},
 cuOp(t,i){if(cirOpera(i,t.dataset.id2)&&CU){CU.dice=ofHabla(staffDe('cirujano'),'opera');pintar()}},cuPas(t,i){CU.pas={id:i,slot:null,ops:[]};pintar()},cuPasS(t,i){const s=P.plantel.find(x=>x.id===CU.pas.id);CU.pas.slot=i;CU.pas.ops=pasOps(s,i,3);pintar()},cuPasX(){CU.pas=null;pintar()},
 cuPasA(){if(cirOpera(CU.pas.id,'pas',{slot:CU.pas.slot})){CU.pas=null;CU.dice=ofHabla(staffDe('cirujano'),'opera')}pintar()},cuPasE(t){if(cirOpera(CU.pas.id,'pas',{slot:CU.pas.slot,elige:1,nueva:t.dataset.id2})){CU.pas=null;CU.dice=ofHabla(staffDe('cirujano'),'opera')}pintar()},
 pagaT(t,i){if(P.paga&&P.paga.si[i]!=null){P.paga.si[i]=P.paga.si[i]?0:1;son(sVuelta);pintar()}},pagaOk(){pagaCierra()},pagaUno(t,i){pagaUno(i)},camas(){camasMas()},obst(){obstAbre()},reloj(){},
 resv(){if(!C||fase!=='informe'||!resS())return;if(C.swap!=null)return resCambia(C.swap);C.resSel=C.resSel?0:1;son(sVuelta);pintar()},relv(){relAbre()},relQ(t,i){relElige(i)},relP(t,i){relElige(i)},
 conv(t){const x=convZoom(t.dataset.id2);if(x){zoom=x;son(sVuelta);pintar()}},
 iniRec(){if(!P.inicio)return;iniciaCon(INICIAL);son(sVuelta);pintar()},iniLibre(){if(!P.inicio)return;P.inicio.libre=1;son(sVuelta);pintar()},iniAtras(){if(!P.inicio)return;P.inicio.libre=0;pintar()},
 iniCl(t){const I=P.inicio;if(!I)return;const c=t.dataset.id2;I.ver=c;if(P.union&&c==='senalero'){son(sVuelta);return pintar()}const k=I.sel.indexOf(c);if(k>=0)I.sel.splice(k,1);else if(I.sel.length<5)I.sel.push(c);son(sVuelta);pintar()},
 iniOk(){const I=P.inicio;if(!I||I.sel.length!==5)return;const ap=baraja(APELLIDOS.slice());iniciaCon(INI_FAM.filter(c=>I.sel.includes(c)).map(c=>[INI_NOM[c]||ap.pop(),c,'D']));son(sVuelta);pintar()},
 fin(){if(fase!=='pelea')return;if(T.parque&&!turbo&&C&&!C.turnoZ&&!ocupado&&C.mano.filter(k=>!CARTAS[k].menor).length>T.guarda)return guardaAbre();accion(finRonda)},gsel(t){guardaToca(+t.dataset.i)},gok(){guardaOk()},quema(){const q=C&&C.sel;if(T.parque&&q&&q.t==='c')accion(()=>quemarCarta(q.i))},
 retira(){if(fase!=='pelea'||ocupado)return;modal={no:1,t:D('¿RETIRADA?','RETREAT?'),x:D('Vuelves al búnker y el día termina. Esta parada queda sin limpiar.','You return to the bunker and the day ends. This stop stays uncleared.')+` <button class="chico rojo" data-a="retira2">${D('SÍ, RETIRADA','YES, RETREAT')}</button>`};pintar()},
 retira2(){modal=null;const r=!!C&&heDice('retira');regresar(true);if(r&&DICHO.length)setTimeout(()=>heGlobo(DICHO[DICHO.length-1].txt,3000),60)},
 u(t,i){const u=C.mesa[i],s=C.sel;if(!u)return;
  if(C.mov&&s&&s.t==='u'){if(s.i!==i)mover(C.mesa[s.i],u.pos);else C.mov=false;return pintar()}
  if(s&&s.t==='c'){const c=CARTAS[C.mano[s.i]];if(c.obj==='u'||c.obj==='a')return accion(()=>jugarCarta(s.i,{u}))}
  if(s&&s.t==='u'&&s.i!==i){const m=C.mesa[s.i];if(m&&esCur(m)&&!m.usado){curar(m,u);return pintar()}}
  if(s&&s.t==='u'&&s.i===i){C.sel=null;return pintar()}
  C.sel={t:'u',i};C.dice=null;son(sVuelta);pintar()},
 h(){const s=C.sel;if(s&&s.t==='c'&&CARTAS[C.mano[s.i]].obj==='a')return accion(()=>jugarCarta(s.i,{h:1}));
  if(s&&s.t==='u'){const m=C.mesa[s.i];if(m&&esCur(m)&&!m.usado&&!C.turnoZ){curarH(m);return pintar()}}
  zoom=heroZoom();pintar()},
 z(t){sobreZ(zPorId(t.dataset.id))},
 g(t){sobreZ(zPorId(t.dataset.id2),true)},
 c(t,i){const k=C.mano[i],c=CARTAS[k];if(!c)return;{const s=C.sel,a=s&&s.t==='c'&&s.i!==i?CARTAS[C.mano[s.i]]:null;if(a&&a.t==='acc'&&c.t==='arma')return accion(()=>jugarCarta(s.i,{w:i}))}if(c.t==='mun')return accion(()=>jugarCarta(i));
  if(C.sel&&C.sel.t==='c'&&C.sel.i===i){if(!c.obj)return accion(()=>jugarCarta(i));C.sel=null;return pintar()}
  C.sel={t:'c',i};C.dice=null;son(sVuelta);pintar();if(c.t==='acc')aviso(fusHay(k)?D('Toca un arma de tu mano para ponérselo, o arrástralo a ella.','Tap a weapon in your hand to attach it, or drag it onto it.'):D('No tienes en la mano un arma a la que le quede. Puedes quemarlo por munición.','No weapon in your hand fits it. You can burn it for ammo.'))},
 juega(){const s=C.sel;if(s&&s.t==='c')accion(()=>jugarCarta(s.i))},
 cubre(){const s=C.sel;if(s&&s.t==='u'){resguardar(C.mesa[s.i]);pintar()}},
 estab(){const s=C.sel;if(s&&s.t==='u'){estabilizar(C.mesa[s.i]);pintar()}},
 nombra(){const s=C.sel;if(s&&s.t==='u'){nombrar(C.mesa[s.i]);pintar()}},
 tOrden(){const s=C.sel;if(s&&s.t==='u'){tipoOrden(C.mesa[s.i]);pintar()}},tCubre(){const s=C.sel;if(s&&s.t==='u'){ppCicla(C.mesa[s.i]);pintar()}},
 beng(){const s=C.sel;if(s&&s.t==='u'){const u=C.mesa[s.i];if(u&&!u.usado&&(T.libre||C.mando>=1)&&u.cd<=0){if(!bengC().length){aviso(SIN_BENG());return pintar()}if(!T.libre)C.mando--;u.usado=true;C.sel=null;accion(()=>bengala(u))}}},
 info(){const s=C.sel;if(!s)return;if(s.t==='u'){const u=C.mesa[s.i],pq=porque(u,1);zoom=zoomS(u.s);if(pq)zoom.x+=`<div class="pqz">${pq}</div>`}else zoom=zoomC(C.mano[s.i]);pintar()},
 toma(t){tomarCarta(t.dataset.id2!=null?t.dataset.id2:t.dataset.id)},
 amus(){zoom=amuLista()+sinLista()+colLista();pintar()},heroeMas(){zoom=heroLista();son(sVuelta);pintar()},heroePon(t,i){if(ponHeroe(ORDEN_H[i]))son(sVuelta);zoom=null;pintar()},eclMas(){const m=colLee().eclMax||0;if(m&&ponEclipse(((P.ecl||0)+1)%(m+1)))son(sVuelta);pintar()},ev(t,i){resolverEv(i)},evc(t,i){evCiega(i)},espec(){const r=ordenEspecial();if(r&&r.then)return accion(()=>r);pintar()},
 tienda(){if(!P.tienda)surtir();tiendaV='menu';pintar()},tX(){tiendaV=null;if(deMain){deMain=0;return AC.cerrar()}pintar()},tCompra(t){const q=t.dataset.id2;if(q==='quitar'){tiendaV='quitar';return pintar()}if(q==='romper'){tiendaV='romper';return pintar()}comprar(q)},tQuita(t,i){comprar('quitar',i)},amuSi(){tomarAmu(null)},amuNo(){dejarAmu()},amuCambia(t,i){tomarAmu(i)},
 botin(t,i){tomarBotin(i)},asc(t,i){if(P.asc&&P.asc.length)elegirPasiva(P.asc[0],i)},
 b3(t,i){tomar3(i)},rec3(t,i){tomarRec(i)},
 recok(){if(P.premio){P.premio.recOk=1;son(sVuelta);guardar();pintar()}},
 reccambia(t,i){const R=P.premio,k=P.van.indexOf(i);if(!R||!R.recluta||R.recOk||R.recVa||k<0)return;P.van.splice(k,1,R.recluta.id);R.recVa=1;R.recPor=i;R.recOk=1;son(sVuelta);guardar();pintar()},
 sigue(){if(P.premio&&pasoPremio(P.premio))return;P.premio=null;fase='mapa';if(P.pacPend){const q=P.pacPend;P.pacPend=null;pacOfrece(q.p)}guardar();pintar()}};
raiz.addEventListener('click',ev=>{if(arrastro){arrastro=false;return}const t=ev.target.closest('[data-a]');if(!t)return;const a=t.dataset.a;
 if(ocupado&&a!=='okz'&&a!=='okm')return;if(AC[a])AC[a](t,+t.dataset.i)});

// ---------- flecha de ataque (la original del juego) y círculo de daño en área (paquete de Raúl, 14-dic) ----------
// La flecha fija a un zombi; con armas de área el círculo abraza a la agrupación entera y marca a todos los que va a golpear.
// Soltar fuera de un blanco válido cancela y no gasta nada: el motor valida Mando y munición al confirmar.
const FL={el:null,x:0,y:0,tx:0,ty:0,fijo:false,raf:0,t0:0},AR={x:0,y:0,r:60,tx:0,ty:0,tr:60};let arr=null;
const bz=(a,b,c,d,t)=>{const u=1-t;return u*u*u*a+3*u*u*t*b+3*u*t*t*c+t*t*t*d},dbz=(a,b,c,d,t)=>{const u=1-t;return 3*u*u*(b-a)+6*u*t*(c-b)+3*t*t*(d-c)};
function flPaso(now){if(!FL.el)return;const a=FL.fijo?.34:.45;FL.x+=(FL.tx-FL.x)*a;FL.y+=(FL.ty-FL.y)*a;
 const r=FL.el.getBoundingClientRect(),sx=r.left+r.width/2,sy=r.top+4,ex=FL.x,ey=FL.y,dy=Math.max(60,sy-ey),dx=ex-sx,c1x=sx,c1y=sy-dy*.55,c2x=ex-dx*.18,c2y=ey+dy*.22;
 const segs=fl.querySelectorAll('.segs polygon'),n=segs.length,f2=((now-FL.t0)/420)%1;
 segs.forEach((p,i)=>{const t=Math.min(.9,(i+f2)/n*.9),x=bz(sx,c1x,c2x,ex,t),y=bz(sy,c1y,c2y,ey,t),ang=Math.atan2(dbz(sy,c1y,c2y,ey,t),dbz(sx,c1x,c2x,ex,t))*57.2958;
  p.setAttribute('transform',`translate(${x} ${y}) rotate(${ang}) scale(${.55+.6*t})`);p.style.opacity=Math.min(1,t*6)});
 const ang=Math.atan2(dbz(sy,c1y,c2y,ey,1),dbz(sx,c1x,c2x,ex,1))*57.2958;
 fl.querySelector('.cabeza').setAttribute('transform',`translate(${ex} ${ey}) rotate(${ang}) scale(${FL.fijo?1.25:1.1})`);
 fl.querySelector('.anillo').setAttribute('transform',`translate(${ex} ${ey}) rotate(${(now/12)%360}) scale(${1+.08*Math.sin(now/140)})`);
 if(fl.classList.contains('modo-area')){AR.x+=(AR.tx-AR.x)*.4;AR.y+=(AR.ty-AR.y)*.4;AR.r+=(AR.tr-AR.r)*.3;const g=fl.querySelector('#cArea');
  g.setAttribute('transform',`translate(${AR.x} ${AR.y})`);g.querySelector('.relleno').setAttribute('r',AR.r);const b=g.querySelector('.borde');b.setAttribute('r',Math.max(4,AR.r-5));b.setAttribute('transform',`rotate(${(now/45)%360})`);const tx=g.querySelector('text'),ty=AR.y-AR.r-12<22?AR.r+26:-AR.r-12,pl=g.querySelector('.placa'),w=tx.getComputedTextLength()+26;tx.setAttribute('y',ty);pl.setAttribute('x',-w/2);pl.setAttribute('y',ty-17);pl.setAttribute('width',w);pl.setAttribute('height',24);const mx=Math.max(w/2+6-AR.x,Math.min(0,innerWidth-w/2-6-AR.x));tx.setAttribute('x',mx);pl.setAttribute('x',mx-w/2)}
 if(arr&&arr.escT&&fl.classList.contains('modo-esc'))dibAban(sx,sy,arr.escT);
 FL.raf=requestAnimationFrame(flPaso)}
function flLimpia(){raiz.querySelectorAll('.cblanco,.cmira,.afectado,.area,.cmv').forEach(e=>e.classList.remove('cblanco','cmira','afectado','area','cmv'))}
function flQuita(){cancelAnimationFrame(FL.raf);FL.el=null;fl.classList.remove('on','fijo','modo-area','mueve','modo-esc','modo-mira');raiz.classList.remove('conaban');miraQuita();flLimpia();danoPon(null);pvPinta()}
function apunta(src){if(src.t==='u'){const u=C.mesa[src.i];return u&&!u.usado&&u.s.hp>0&&C.mando>=1&&alcanza(u)}const c=CARTAS[C.mano[src.i]];return c&&c.obj==='z'&&!(c.m&&C.mando<c.m)&&!(c.mun&&C.muni<c.mun)}
// qué golpea el arma de área: tipo de daño, daño por zombi y color del círculo
function infoArea(src){if(src.t==='c'){const k0=C.mano[src.i],c=CARTAS[k0],key=c.base||k0;
  if(key==='granada')return {c:'#ff4935',f:'rgba(255,48,37,.17)',t:(4+(amu('anilla')?1:0)+(esH('demoliciones')?1:0))+' '+D('de explosión','blast')};
  if(key==='molotov')return {c:'#ff9b35',f:'rgba(255,131,31,.2)',t:'2 '+D('de fuego y arden','fire, and they burn')};
  return c.area?{c:'#ffd23a',f:'rgba(255,210,58,.16)',t:D('todos atacan','all attack')}:null}
 const u=C.mesa[src.i],cl=CL[u.cl];if(u.pancho||!cl.area||(cl.gran&&u.gran<1))return null;
 const dv=danoVer(u).d;return cl.tipo==='expl'?{c:'#ff4935',f:'rgba(255,48,37,.17)',t:dv+' '+D('de explosión','blast')}:cl.tipo==='fuego'?{c:'#ff9b35',f:'rgba(255,131,31,.2)',t:dv+' '+D('de fuego','fire')}:{c:'#ffe27a',f:'rgba(255,226,122,.15)',t:dv+' '+D('de bala','bullet')}}
const esArea=src=>!!infoArea(src);
// ---------- cuánto va a quitar: con un soldado o un arma tuya en la mano (seleccionado o apuntando), cada zombi enseña «−N» ----------
// verde ▲ si le quita más de lo que dice la ficha de quien dispara (marcado, flanco, rematador…), azul ▼ si menos (blindaje); rojo si cae
function pvFuente(){if(!C||fase!=='pelea'||turbo||ocupado||C.turnoZ)return null;if(arr&&arr.on&&arr.pa)return arr.src;const s=C.sel;return s&&apunta(s)?s:null}
// con la flecha fija en un zombi, su «−N» sube arriba de la ficha, dibujado encima de la flecha (abajo lo taparía) y sin tapar el nombre
function danoPon(zt){const g=fl.querySelector('#cDano'),p=zt&&arr&&!ocupado?prevAtq(arr.src,zPorId(zt.dataset.id)):null;if(!p){g.style.display='none';raiz.classList.remove('conpv');return}
 const r=zt.getBoundingClientRect(),u=UU(),t=g.querySelector('text'),pl=g.querySelector('rect'),ts=t.querySelectorAll('tspan'),h=u*2.15;
 g.setAttribute('class',p.cae?'cae':p.d>p.ver?'mas':p.d<p.ver?'menos':'');g.style.display='block';t.style.fontSize=u*1.6+'px';t.setAttribute('y',u*.58);
 ts[0].textContent='\u2212'+p.d;ts[1].textContent=p.cae?' '+D('CAE','KILL'):p.d>p.ver?' \u25B2':p.d<p.ver?' \u25BC':'';
 g.setAttribute('transform',`translate(${r.left+r.width/2} ${Math.max(h/2+2,r.top-h*.4)})`);const w=t.getComputedTextLength()+u*1.1;
 pl.setAttribute('x',-w/2);pl.setAttribute('y',-h/2);pl.setAttribute('width',w);pl.setAttribute('height',h);pl.setAttribute('rx',u*.32);raiz.classList.add('conpv')}
function pvPinta(){raiz.querySelectorAll('.cTab>.cZ .pv').forEach(e=>e.remove());const src=pvFuente();if(!src){danoPon(null);return}
 raiz.querySelectorAll('.cTab>.cZ [data-a="z"]').forEach(e=>{const p=prevAtq(src,zPorId(e.dataset.id));if(!p)return;
  e.insertAdjacentHTML('beforeend',`<i class="pv ${p.cae?'cae':p.d>p.ver?'mas':p.d<p.ver?'menos':''}">\u2212${p.d}${p.cae?`<u>${D('CAE','KILL')}</u>`:p.d>p.ver?'<s>\u25B2</s>':p.d<p.ver?'<s>\u25BC</s>':''}</i>`)})}
// ---------- mira de francotirador (paquete de Raúl «Código y diseño mira», 15-dic) ----------
// Para el Tirador y el Springfield de Becker la flecha se cambia por la mira libre: una lente que sigue al dedo y enseña a los
// zombis aumentados; el punto del centro se pone ámbar y la ficha queda enmarcada cuando hay blanco. Con el dedo, la lente va
// arriba de él para que no la tape. Soltar sin blanco cancela, como siempre.
const MIRA={el:null,z:null,zr:null,on:false},MIRA_M=1.48,miraSube=()=>UU()*5;
function infoMira(src){if(src.t==='c')return ((P&&P.heroe)||'fusilero')==='francotirador'&&baseDe(C.mano[src.i])==='garand'?{c:1}:null;const u=C.mesa[src.i];return u&&u.cl==='tirador'&&!u.pancho?{u:1}:null}
function miraEl(){if(MIRA.el)return MIRA.el;const e=document.createElement('div');e.id='cMira';e.style.display='none';
 e.innerHTML='<div class="lente"><div class="esc"></div></div><svg viewBox="-70 -70 140 140" aria-hidden="true"><defs><radialGradient id="cVidrio"><stop offset=".64" stop-color="#111c14" stop-opacity="0"/><stop offset="1" stop-color="#05110d" stop-opacity=".62"/></radialGradient></defs><circle r="64.6" fill="none" stroke="#18231e" stroke-width="5.4"/><circle r="67.6" fill="none" stroke="#090e0b" stroke-width="1.6"/><circle r="67" fill="none" stroke="#d1b986" stroke-width="2"/><circle r="62" fill="url(#cVidrio)" stroke="#090e0b" stroke-width="2"/><path d="M-62 0h54m16 0h54M0 -62v54m0 16v54" fill="none" stroke="#172019" stroke-width="3"/><path d="M-62 0h54m16 0h54M0 -62v54m0 16v54" fill="none" stroke="#f3e0ae" stroke-width="1.2"/><circle class="pto" r="2.6" fill="#fff3cf"/></svg><div class="lec"></div>';
 return MIRA.el=e}
// la lente lleva dentro una copia de la fila de zombis; se vuelve a copiar cada vez que la mesa se repinta
function miraMonta(){const e=miraEl(),z=raiz.querySelector('.cTab>.cZ');if(!z)return false;if(e.parentNode!==raiz)raiz.appendChild(e);
 const c=z.cloneNode(true),r=z.getBoundingClientRect(),h=e.querySelector('.esc');c.querySelectorAll('*').forEach(n=>{for(const k of ['data-a','data-id','data-id2','data-i','data-p'])n.removeAttribute(k)});
 c.querySelectorAll('.cblanco,.cmira,.afectado,.area').forEach(n=>n.classList.remove('cblanco','cmira','afectado','area'));c.querySelectorAll('.pv').forEach(n=>n.remove());
 c.style.cssText+=`;position:absolute;left:0;top:0;width:${r.width}px;height:${r.height}px;margin:0;flex:none;filter:none`;h.innerHTML='';h.appendChild(c);MIRA.z=z;MIRA.zr=r;return true}
function miraPon(x,y,zt,txt){const e=miraEl();if(e.parentNode!==raiz||MIRA.z!==raiz.querySelector('.cTab>.cZ')){if(!miraMonta())return}
 if(!MIRA.on){MIRA.on=true;raiz.classList.add('mirando');e.style.display='';if(!QUIETO&&e.animate)e.animate([{opacity:.35,scale:'1.1'},{opacity:1,scale:'1'}],{duration:230,easing:'ease-out'})}
 const ri=e.offsetWidth/2*62/70,zr=MIRA.zr;e.style.transform=`translate(${x}px,${y}px)`;
 e.querySelector('.esc').style.transform=`translate(${ri-MIRA_M*(x-zr.left)}px,${ri-MIRA_M*(y-zr.top)}px) scale(${MIRA_M})`;
 e.querySelector('.pto').setAttribute('fill',zt?'#ffa849':'#fff3cf');e.classList.toggle('fijo',!!zt);const l=e.querySelector('.lec');if(l.textContent!==txt)l.textContent=txt;l.classList.toggle('arriba',y+e.offsetHeight/2+UU()*2.4>innerHeight)}
function miraQuita(){if(!MIRA.on)return;MIRA.on=false;raiz.classList.remove('mirando');if(MIRA.el)MIRA.el.style.display='none'}
// lo que dice la mira: el zombi apuntado y el daño que le haría este disparo
function miraTxt(a,zt){if(!zt)return D('Sin blanco','No target');const z=zPorId(zt.dataset.id),p=z&&prevAtq(a.src,z);if(!p)return D('Sin blanco','No target');
 const b=zt.querySelector('b');return `${b?b.textContent:nomZ(z)} · ${p.d} ${D('de daño previsto','expected damage')}`}
// la escopeta apunta en abanico: el Escopetero (tú eliges uno o dos) y la M1897 de Muro (uno y, sola, el más débil de al lado)
function infoEsc(src){if(src.t==='c'){const c=CARTAS[C.mano[src.i]];return c&&c.otro?{c:1}:null}const u=C.mesa[src.i];return u&&(u.cl==='escopetero'||CL[u.cl].dos)&&!u.pancho?{u:1}:null}
// a quién le pega: zt = la ficha apuntada, x = dónde va el dedo. En el centro de la ficha, todo a uno; cargado hacia un vecino
// de la misma agrupación (o en el hueco entre los dos), mitad y mitad: la mitad hacia arriba para el apuntado.
function blancosEsc(a,zt,x){const z=zPorId(zt.dataset.id);if(!z||z.hp<=0)return null;const g=(grupoDe(z)||[]).filter(q=>q.hp>0);
 if(a.src.t==='c'){const c=CARTAS[C.mano[a.src.i]];if(!c)return null;const o=g.filter(q=>q!==z).sort((p,q)=>p.hp-q.hp)[0]||null,d=c.d+(amu('mira')?2:0);return (PAR=o?[z,o]:null,R=>(PAR=null,R))({z,o,dz:prevGolpe(z,d,'bala',c.perf),do:o?prevGolpe(o,c.otro,'bala',c.perf):0,txt:o?`${d} + ${c.otro} ${D('DE BALA','BULLET')}`:`${d} ${D('DE BALA','BULLET')}`})}
 const u=C.mesa[a.src.i],d=danoA(u,z,CL.escopetero.d,'bala',1),r=zt.getBoundingClientRect(),f=(x-r.left)/r.width,m1=Math.ceil(d/2),m2=Math.floor(d/2);let o=null;
 if(g.length>1&&(f<.3||f>.7)){const els=[...zt.closest('.grp').querySelectorAll('[data-a="z"]')],ve=els[els.indexOf(zt)+(f<.5?-1:1)];if(ve)o=zPorId(ve.dataset.id)}
 return o&&o.hp>0?(PAR=[z,o],R=>(PAR=null,R))({z,o,dz:prevGolpe(z,m1,'bala'),do:prevGolpe(o,m2,'bala'),txt:`${m1} ${D('Y','AND')} ${m2} ${D('DE BALA','BULLET')}`}):{z,o:null,dz:prevGolpe(z,d,'bala'),do:0,txt:g.length>1?`${d} ${D('A UNO','TO ONE')} · \u25C2 \u25B8 ${m1} ${D('Y','AND')} ${m2}`:`${d} ${D('DE BALA','BULLET')}`}}
// el abanico: un cono desde quien dispara que envuelve a cada zombi que va a recibir, con su número; la placa dice el modo
function dibAban(ox,oy,b){const g=fl.querySelector('#cAban'),ws=g.querySelectorAll('path'),ts=g.querySelectorAll('.tg');let x0=1e9,x1=-1e9;
 [[b.z,b.dz],[b.o,b.do]].forEach(([z,d],k)=>{const e=z&&z.hp>0&&elId(z.id);if(!e){ws[k].setAttribute('d','');ts[k].style.display='none';return}
  const r=e.getBoundingClientRect(),L=r.left-4,R=r.right+4,T=r.top+r.height*.16,B=r.bottom-r.height*.08,cx=(L+R)/2;
  ws[k].setAttribute('d',`M${ox} ${oy}L${L} ${B}L${L} ${T}Q${cx} ${r.top-r.height*.16} ${R} ${T}L${R} ${B}Z`);
  const t=ts[k],tx=t.querySelector('text'),pl=t.querySelector('rect');t.style.display='';tx.textContent='\u2212'+d;t.setAttribute('transform',`translate(${cx} ${r.bottom-r.height*.1})`);
  const w=tx.getComputedTextLength()+18;pl.setAttribute('x',-w/2);pl.setAttribute('y',-20);pl.setAttribute('width',w);pl.setAttribute('height',28);x0=Math.min(x0,L);x1=Math.max(x1,R)});
 const tt=g.querySelector('.tt'),tx=tt.querySelector('text'),pl=tt.querySelector('rect'),cm=raiz.querySelector('.cMid'),pc=raiz.querySelector('.cMid .plc'),rt=raiz.querySelector('.cTab .ret');if(!cm)return;
 tx.textContent=b.txt;const w=tx.getComputedTextLength()+26,m=cm.getBoundingClientRect(),lo=(pc?pc.getBoundingClientRect().right+10:6)+w/2,hi=(rt?rt.getBoundingClientRect().left-10:innerWidth-6)-w/2;
 const lado=ox>=(x0+x1)/2?x0-w/2-10:x1+w/2+10,otro=ox>=(x0+x1)/2?x1+w/2+10:x0-w/2-10,px=lado>=lo&&lado<=hi?lado:otro>=lo&&otro<=hi?otro:Math.max(lo,Math.min(hi,lado));
 tt.setAttribute('transform',`translate(${px} ${m.top+m.height/2+5})`);pl.setAttribute('x',-w/2);pl.setAttribute('y',-17);pl.setAttribute('width',w);pl.setAttribute('height',24)}
raiz.addEventListener('pointerdown',ev=>{if(fase!=='pelea'||!C||modal||zoom||C.turnoZ)return;const t=ev.target.closest('[data-a="u"]');if(!t)return;
 const src={t:t.dataset.a,i:+t.dataset.i},pa=apunta(src),pm=src.t==='u'&&((!C.movio&&C.mando>=1)||C.guia>0)&&C.mesa[src.i]&&C.mesa[src.i].s.hp>0;if(!pa&&!pm)return;arr={src,el:t,x0:ev.clientX,y0:ev.clientY,on:false,area:pa?infoArea(src):null,esc:pa?infoEsc(src):null,mira:pa?infoMira(src):null,tactil:ev.pointerType!=='mouse',pa,pm}});
addEventListener('pointermove',ev=>{if(!arr)return;
 if(!arr.on){if(Math.hypot(ev.clientX-arr.x0,ev.clientY-arr.y0)<14)return;arr.on=true;FL.el=arr.el;const r=arr.el.getBoundingClientRect();FL.x=FL.tx=r.left+r.width/2;FL.y=r.top-30;FL.t0=performance.now();AR.x=ev.clientX;AR.y=ev.clientY;AR.r=20;
  fl.classList.add('on');if(arr.area){fl.classList.add('modo-area');const g=fl.querySelector('#cArea');g.style.setProperty('--area-color',arr.area.c);g.style.setProperty('--area-fill',arr.area.f)}FL.raf=requestAnimationFrame(flPaso);pvPinta()}
 flLimpia();const X=ev.clientX,Y=ev.clientY-(arr.mira&&arr.tactil?miraSube():0),el=document.elementFromPoint(X,Y),pt=puestoBajo(el,arr)||(arr.mira&&arr.tactil?puestoBajo(document.elementFromPoint(ev.clientX,ev.clientY),arr):null),zt=arr.pa&&!pt&&((el&&el.closest('[data-a="z"]'))||(!arr.area&&zCerca(X,Y,false))),gt=arr.pa&&!pt&&((el&&el.closest('.grp'))||(arr.area&&zCerca(X,Y,true)));
 fl.classList.toggle('mueve',!!pt);if(arr.area)fl.classList.toggle('modo-area',!pt);
 if(pt){const r=pt.getBoundingClientRect();FL.tx=r.left+r.width/2;FL.ty=r.top+r.height/2;FL.fijo=true;fl.classList.add('fijo');pt.classList.add('cmv');arr.escT=null;fl.classList.remove('modo-esc','modo-mira');raiz.classList.remove('conaban');miraQuita();danoPon(null);return}
 if(arr.area){const txt=fl.querySelector('#cArea text');
  if(gt){const r=grpRect(gt),zs=gt.querySelectorAll('[data-a="z"]');AR.tx=r.left+r.width/2;AR.ty=r.top+r.height/2;AR.tr=Math.hypot(r.width,r.height)/2+6;gt.classList.add('area');gt.style.setProperty('--ac',arr.area.c);
   zs.forEach(z=>{z.classList.add('afectado');z.style.setProperty('--ac',arr.area.c)});txt.textContent=`${gt.querySelector('.gl').dataset.t} · ${zs.length} ${D(zs.length===1?'objetivo':'objetivos',zs.length===1?'target':'targets')} · ${arr.area.t}`}
  else{AR.tx=ev.clientX;AR.ty=ev.clientY;AR.tr=medir()*5.5;txt.textContent=D('Apunta a una agrupación','Aim at a cluster')}
  FL.tx=AR.tx;FL.ty=AR.ty;FL.fijo=!!gt;fl.classList.toggle('fijo',!!gt)}
 else if(arr.mira){fl.classList.add('modo-mira');FL.tx=X;FL.ty=Y;FL.fijo=!!zt;if(zt)zt.classList.add('cmira');miraPon(X,Y,zt,miraTxt(arr,zt))}
 else{FL.fijo=!!zt;fl.classList.toggle('fijo',!!zt);if(zt){const r=zt.getBoundingClientRect();FL.tx=r.left+r.width/2;FL.ty=r.top+r.height/2;zt.classList.add('cblanco')}else{FL.tx=ev.clientX;FL.ty=ev.clientY}
  arr.escT=arr.esc&&zt?blancosEsc(arr,zt,ev.clientX):null;fl.classList.toggle('modo-esc',!!arr.escT);raiz.classList.toggle('conaban',!!arr.escT);danoPon(zt&&!arr.escT?zt:null);
  if(arr.escT&&arr.escT.o){const e=elId(arr.escT.o.id);if(e){e.classList.add('afectado');e.style.setProperty('--ac','#ffe27a')}}}});
// el puesto de la formación que hay bajo el dedo, si este soldado puede moverse ahí
const UU=()=>Math.min(innerWidth/66.7,innerHeight/37.5);
// el zombi (o la agrupación) más cercano al dedo, con margen: no hay que atinarle justo a la ficha
function zCerca(x,y,grp){let m=null,dm=1e9;raiz.querySelectorAll(grp?'.cTab>.cZ .grp':'.cTab>.cZ [data-a="z"]').forEach(e=>{const r=grp?grpRect(e):e.getBoundingClientRect(),q=Math.hypot(Math.max(r.left-x,0,x-r.right),Math.max(r.top-y,0,y-r.bottom));if(q<dm){dm=q;m=e}});return m&&dm<UU()*(grp?1.2:1.6)?m:null}
function puestoBajo(el,a){if(!a.pm||!el)return null;const pt=el.closest('.cS .pto');return pt&&C.mesa[a.src.i]&&+pt.dataset.p!==C.mesa[a.src.i].pos?pt:null}
function sueltaFl(ev){if(!arr)return;const a=arr;arr=null;if(!a.on)return;arrastro=true;setTimeout(()=>arrastro=false,120);flQuita();
 if(!ev||!C)return;const x=ev.clientX,y=ev.clientY-(a.mira&&a.tactil?miraSube():0),el=document.elementFromPoint(x,y),pt=puestoBajo(el,a)||(a.mira&&a.tactil?puestoBajo(document.elementFromPoint(ev.clientX,ev.clientY),a):null);
 if(pt){const u=C.mesa[a.src.i],p=+pt.dataset.p;return alLibre(()=>{mover(u,p);pintar()})}
 if(T.parque&&a.src&&a.src.t==='c'&&el&&el.closest('[data-id="muni"]')){const i=a.src.i;return alLibre(()=>{if(C&&C.mano[i]===a.k)accion(()=>quemarCarta(i));else pintar()})}
 if(!a.pa)return;const g=a.area?((el&&el.closest('.grp'))||zCerca(x,y,true)):null,zt=(el&&el.closest('[data-a="z"]'))||(g?g.querySelector('[data-a="z"]'):(a.area?null:zCerca(x,y,false)));
 if(zt){const z=zPorId(zt.dataset.id),b=a.esc&&a.src.t==='u'?blancosEsc(a,zt,x):null,rep=b&&b.o?{otro:b.o}:undefined;alLibre(()=>{if(!z||z.hp<=0||(a.k&&C.mano[a.src.i]!==a.k))return pintar();C.sel=a.src;sobreZ(z,rep)})}}   // fuera de un blanco: se cancela sin gastar Mando ni munición
addEventListener('pointerup',sueltaFl);addEventListener('pointercancel',()=>sueltaFl(null));
// ---------- la mano, con la fluidez del juego base (14-dic): la carta bajo el dedo o el mouse se levanta grande y las vecinas
// se abren; deslizar de lado cambia de carta; hacia arriba la saca: flecha si apunta a un zombi, y si no la carta sigue al dedo
// y se suelta sobre un soldado, sobre ti o sobre la mesa. Un toque sigue eligiéndola, como antes. ----------
const MH={hov:-1,d:null,tactil:false,baja:0},SUAVE='transform .26s cubic-bezier(.2,.9,.25,1),filter .14s';
const manoEls=()=>[...raiz.querySelectorAll('.cMano .ct')];
function manoBaja(cs){const r0=cs[0].offsetParent.getBoundingClientRect(),top=r0.top+cs[0].offsetTop,hh=cs[0].offsetHeight,w=cs[0].offsetWidth,n=cs.length;
 const cx=cs.map(e=>r0.left+e.offsetLeft+w/2),L0=cx[0]-w/2,R0=cx[n-1]+w/2;MH.dx=null;MH.esc=1;
 const ptE=[...raiz.querySelectorAll('.cS .pto,.cS .ft')].map(e=>({r:e.getBoundingClientRect(),ft:e.classList.contains('ft')})).filter(o=>o.r.width&&o.r.bottom>top+4),pt=ptE.map(o=>o.r);
 if(!pt.some(r=>r.right>L0&&r.left<R0)){MH.baja=0;raiz.classList.remove('manoBaja');return}
 // el hueco libre más ancho en la franja de la mano, entre tu carta (izquierda), la de Mando y Munición (derecha) y los soldados de atrás
 const hz=raiz.querySelector('.cBajo .cH'),rc=raiz.querySelector('.cBajo .cRec'),lim=[hz?hz.getBoundingClientRect().right+6:0,rc?rc.getBoundingClientRect().left-6:innerWidth];
 const hueco=L=>{const ob=L.map(r=>[r.left-18,r.right+18]).sort((a,b)=>a[0]-b[0]);let g=[0,0],x=lim[0];
  for(const o of ob.concat([[lim[1],lim[1]]])){const a=x,b=Math.min(o[0],lim[1]);if(b-a>g[1]-g[0])g=[a,b];x=Math.max(x,o[1])}return g};
 const mete=hh*.16,paso=g=>n>1?(g[1]-g[0]-w)/(n-1):w;
 let g=hueco(ptE.filter(o=>o.r.bottom>top+mete).map(o=>o.r));
 if(paso(g)<w*.5){const g2=hueco(ptE.filter(o=>o.ft&&o.r.bottom>top+mete).map(o=>o.r));if(g2[1]-g2[0]>g[1]-g[0])g=g2}   // muy apretada: solo estorban los soldados que ya están en la mesa
 const G=g[1]-g[0];
 if(G>=w*1.75){const st=n>1?Math.min(w*.95,(G-w)/(n-1)):0,tot=w+st*(n-1),x0=(g[0]+g[1])/2-tot/2+w/2;MH.dx=cx.map((c,j)=>x0+j*st-c);MH.baja=0;raiz.classList.add('manoBaja');return}
 let mb=0;pt.forEach(r=>{if(r.bottom>mb)mb=r.bottom});
 MH.baja=Math.round(Math.max(0,Math.min(hh*.62,mb-top+8)));raiz.classList.toggle('manoBaja',MH.baja>0);
 const vis0=Math.max(1,innerHeight-top),vis=innerHeight-top-MH.baja;MH.esc=MH.baja?Math.max(.55,Math.min(1,vis/Math.min(vis0,hh*.62))):1}
function manoPon(){const cs=manoEls(),n=cs.length;if(!n)return;manoBaja(cs);const h=MH.hov>=0&&MH.hov<n?MH.hov:-1;let S=1,ty=0,abre=0;
 if(h>=0){const e=cs[h],hh=e.offsetHeight,top=e.offsetParent.getBoundingClientRect().top+e.offsetTop;S=MH.tactil?Math.min(2.12,innerHeight*.7/hh):1.35;
  ty=innerHeight-8-top-hh/2-S*hh/2;abre=(S-1)*e.offsetWidth*.5+e.offsetWidth*.06}
 cs.forEach((e,j)=>{if((MH.d&&MH.d.mov&&MH.d.el===e)||(MH.q&&MH.q.el===e))return;const d=j-h;e.style.transition=SUAVE;e.classList.toggle('alza',h>=0&&!d);
  const S0=MH.esc||1,dx=MH.dx?MH.dx[j]:S0<1?-(j-(n-1)/2)*e.offsetWidth*(1-S0)*.92:0;e.style.transformOrigin=MH.baja&&d?'50% 0':'';
  if(h<0){e.style.transform=MH.baja||MH.dx?`translate(${dx}px,calc(var(--y,0px) + ${MH.baja}px)) rotate(var(--r,0deg)) scale(${S0})`:'';e.style.zIndex=e.classList.contains('sel')||e.classList.contains('arma')?30:10+j}
  else if(!d){const cx=e.offsetParent.getBoundingClientRect().left+e.offsetLeft+e.offsetWidth/2+(MH.dx?MH.dx[j]:0),mw=e.offsetWidth*S/2+8,fx=Math.max(mw-cx,0)-Math.max(cx+mw-innerWidth,0);e.style.transform=`translate(${(MH.dx?MH.dx[j]:0)+fx}px,${ty}px) scale(${S})`;e.style.zIndex=60}
  else{e.style.transform=`translate(${dx+Math.sign(d)*abre/Math.abs(d)**.6}px,calc(var(--y,0px) + ${MH.baja}px)) rotate(var(--r,0deg)) scale(${S0})`;e.style.zIndex=10+j}})}
function manoHov(i,tactil){if(i===MH.hov&&!!tactil===MH.tactil)return;MH.hov=i;MH.tactil=!!tactil;manoPon()}
// la carta de la mano que queda bajo el dedo: la más cercana a lo ancho, mientras el dedo siga a la altura de la mano
function manoBajo(x,y){const cs=manoEls();if(!cs.length)return -1;const op=cs[0].offsetParent.getBoundingClientRect(),top=op.top+cs[0].offsetTop;
 if(MH.hov>=0&&cs[MH.hov]){const r=cs[MH.hov].getBoundingClientRect();if(x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom&&!(MH.tactil&&y>=top+MH.baja-4))return MH.hov}
 if(y<top+MH.baja-4||y>top+cs[0].offsetHeight+6)return -1;
 let m=-1,dm=1e9;cs.forEach((e,i)=>{const d=Math.abs(op.left+e.offsetLeft+e.offsetWidth/2+(MH.dx?MH.dx[i]||0:0)-x);if(d<dm){dm=d;m=i}});return dm<cs[0].offsetWidth*(MH.dx?.5:.75)?m:-1}
function manoLleva(d,x,y,fijo){const el=d.el,op=el.offsetParent.getBoundingClientRect(),hh=el.offsetHeight,Ox=op.left+el.offsetLeft+el.offsetWidth/2,Oy=op.top+el.offsetTop+1.2*hh;
 const a=fijo?0:Math.max(-12,Math.min(12,(x-d.x0)*.04)),s=fijo?.62:1.12,sube=fijo?.95:.3,ar=a*Math.PI/180;el.style.opacity=fijo?.9:'';   // el giro y la escala salen del pie de la carta: se compensa para que el centro siga al dedo
 el.style.transform=`translate(${x-Ox-.7*hh*s*Math.sin(ar)}px,${y-hh*s*sube-Oy+.7*hh*s*Math.cos(ar)}px) rotate(${a}deg) scale(${s})`}
// dónde cae la carta que llevas. Perdona la puntería (14-dic, noche): la que no pide blanco se juega con subirla un tercio
// de carta, sin llevar el dedo hasta la mesa; la que pide soldado se va al más cercano en cuanto sale de la mano (el aro
// verde dice a quién); encima de ti, a ti. Regresarla a la mano, o soltarla lejos de todo soldado, la cancela.
function manoBlanco(d,x,y){const k=C.mano[d.i],c=CARTAS[k];if(!c||c.obj==='z'||!d.el)return null;
 if(T.parque){const m=elId('muni'),r=m&&m.getBoundingClientRect();if(r&&x>=r.left-14&&x<=r.right+14&&y>=r.top-14&&y<=r.bottom+14)return {el:m,o:{quema:1}}}
 const hh=d.el.offsetHeight||1,b=raiz.querySelector('.cBajo'),fuera=(b&&y<b.getBoundingClientRect().top)||d.y0-y>hh*.33;
 if(c.obj==='w'){let m=null,dm=1e9;raiz.querySelectorAll('.cMano .ct').forEach(e=>{const j=+e.dataset.i;if(j===d.i||fusVale(k,C.mano[j])!==true)return;const r=e.getBoundingClientRect(),q=Math.hypot(Math.max(r.left-x,0,x-r.right),Math.max(r.top-y,0,y-r.bottom))*1000+Math.abs(x-r.left-r.width/2);if(q<dm){dm=q;m=e}});return m&&dm<hh*.22*1000?{el:m,o:{w:+m.dataset.i}}:null}
 if(!c.obj)return fuera?{el:null,o:undefined}:null;
 const lejos=e=>{const r=e.getBoundingClientRect();return Math.hypot(Math.max(r.left-x,0,x-r.right),Math.max(r.top-y,0,y-r.bottom))};
 const ht=c.obj==='a'?raiz.querySelector('.cBajo [data-a="h"]'):null,dh=ht?lejos(ht):1e9;
 if(dh<hh*.1)return {el:ht,o:{h:1}};if(!fuera)return null;
 const key=c.base||k,vale=u=>tendido(u)?key==='botiquin':key==='aliento'?u.usado:key==='botiquin'?u.s.hp<u.s.hpMax:key==='trazadora'?!u.pancho&&TRAZ[famDe(u.cl)]&&!u.traz:key==='bayoneta'?u.pos<3&&!u.bayo:true;
 let m=null,dm=1e9,mv=null,dv=1e9;raiz.querySelectorAll('.cS [data-a="u"]').forEach(e=>{const q=lejos(e),u=C.mesa[+e.dataset.i];if(q<dm){dm=q;m=e}if(u&&vale(u)&&q<dv){dv=q;mv=e}});
 if(m&&dm>0&&mv){m=mv;dm=dv}   // encima de una ficha manda esa ficha; si no, el más cercano al que sí le sirve la carta
 if(dm>hh*.8)m=null;            // lejos de todo soldado (sobre los zombis) no cae en nadie: regresa a la mano
 if(ht&&dh<dm&&(key!=='botiquin'||P.salud<P.saludMax||!m))return {el:ht,o:{h:1}};return m?{el:m,o:{u:C.mesa[+m.dataset.i]}}:null}
// lo que sueltas mientras todavía corre la animación anterior no se pierde: espera a que acabe y entonces se hace
function alLibre(fn,no){let n=0;const paso=()=>{if(!C||fase!=='pelea'||C.turnoZ||modal||P.fin){no&&no();return}if(!ocupado){fn();return}if(++n>120){no&&no();return}setTimeout(paso,30)};paso()}
// la mesa se repinta mientras llevas una carta o apuntas (acabó la animación anterior): la ficha o carta nueva hereda el gesto
function manoReata(){
 const liga=(d,x,y,fijo)=>{const e=raiz.querySelector(`.cMano .ct[data-i="${d.i}"]`);if(!e||C.mano[d.i]!==d.k)return null;d.el=e;
  if(d.mov){e.classList.add('vuelo');e.style.transition='none';e.style.zIndex=70;e.style.pointerEvents='none';manoLleva(d,x,y,!!fijo)}else if(d.flecha&&arr&&arr.src.t==='c')e.classList.add('arma');return e};
 if(MH.d&&!document.contains(MH.d.el)){const d=MH.d;if(!liga(d,d.x==null?d.x0:d.x,d.y==null?d.y0:d.y,d.fijo)){MH.d=null;if(MH.tactil)MH.hov=-1}}
 if(MH.q&&!document.contains(MH.q.el)){const q=MH.q,e=liga(q.d,q.x,q.y,q.fijo);if(e){q.el=e;e.classList.add('lista')}else MH.q=null}
 if(arr&&!document.contains(arr.el)){const e=raiz.querySelector(arr.src.t==='u'?`.cS [data-a="u"][data-i="${arr.src.i}"]`:`.cMano .ct[data-i="${arr.src.i}"]`);if(e){arr.el=e;if(FL.el)FL.el=e}else{arr=null;flQuita()}}
 if(MIRA.on&&arr&&arr.mira)miraMonta();else if(MIRA.on)miraQuita()}
function manoLimpia(){raiz.querySelectorAll('.cdrop').forEach(e=>e.classList.remove('cdrop'));const t=raiz.querySelector('.cTab');if(t)t.classList.remove('arrU','arrH')}
raiz.addEventListener('pointerdown',ev=>{if(fase!=='pelea'||!C||modal||zoom||expV)return;const t=ev.target.closest('.cMano .ct');if(!t||MH.q)return;const tactil=ev.pointerType!=='mouse';
 MH.d={i:+t.dataset.i,k:C.mano[+t.dataset.i],x0:ev.clientX,y0:ev.clientY,mov:false,el:t,tactil};manoHov(+t.dataset.i,tactil)});
addEventListener('pointermove',ev=>{if(fase!=='pelea'||!C)return;const d=MH.d;
 if(!d){if(ev.pointerType==='mouse'&&!arr&&!modal&&!zoom&&!expV)manoHov(manoBajo(ev.clientX,ev.clientY),false);return}
 if(d.flecha)return;const x=ev.clientX,y=ev.clientY;d.x=x;d.y=y;
 if(!d.mov){const dx=x-d.x0,dy=y-d.y0,sube=d.tactil?(dy<-14&&-dy>Math.abs(dx)*.5):(Math.hypot(dx,dy)>9&&dy<Math.abs(dx)*.6+5);
  if(!(sube&&!C.turnoZ&&!MH.q)){const i=manoBajo(x,y);if(i>=0){if(i!==d.i){d.x0=x;d.y0=y}manoHov(i,d.tactil);d.i=i;d.k=C.mano[i]}return}
  const cs=manoEls(),i=MH.hov>=0&&cs[MH.hov]?MH.hov:d.i,el=cs[i],c=el&&CARTAS[C.mano[i]];if(!c)return;d.i=i;d.k=C.mano[i];d.el=el;son(sDesliz);
  if(c.obj==='z'){if(!apunta({t:'c',i})){d.flecha=true;MH.hov=-1;C.sel=null;if(c.m&&C.mando<c.m)aviso(D(`Pide ${c.m} de Mando.`,`Needs ${c.m} Command.`));else faltaMun(c.mun,'heroe');pintar();
    if(T.parque&&!c.menor){const e2=manoEls()[i]||el;arr={src:{t:'c',i},k:C.mano[i],el:e2,x0:d.x0,y0:d.y0,on:false,area:null,esc:null,mira:null,tactil:d.tactil,pa:false,pm:false}}   // no alcanza para dispararla, pero sí se puede arrastrar al contador para quemarla
    return}   // no alcanza: el letrero dice qué falta
   d.flecha=true;MH.hov=-1;el.classList.add('arma');manoPon();arr={src:{t:'c',i},k:C.mano[i],el,x0:d.x0,y0:d.y0,on:false,area:infoArea({t:'c',i}),esc:infoEsc({t:'c',i}),mira:infoMira({t:'c',i}),tactil:d.tactil,pa:true,pm:false};return}
  d.mov=true;MH.hov=-1;manoPon();el.classList.remove('alza');el.classList.add('vuelo');el.style.transition='transform .1s ease-out';el.style.zIndex=70;el.style.pointerEvents='none';
  setTimeout(()=>{if(MH.d===d)el.style.transition='none'},110);if(c.obj==='u'||c.obj==='a'){const t=raiz.querySelector('.cTab');if(t){t.classList.add('arrU');t.classList.toggle('arrH',c.obj==='a')}}if(c.obj==='w')raiz.querySelectorAll('.cMano .ct').forEach(e=>{const j=+e.dataset.i;e.classList.toggle('fusOk',j!==i&&fusVale(C.mano[i],C.mano[j])===true)})}
 raiz.querySelectorAll('.cdrop').forEach(e=>e.classList.remove('cdrop'));const b=manoBlanco(d,x,y),fijo=!!(b&&b.el);if(fijo)b.el.classList.add('cdrop');d.el.classList.toggle('lista',!!b);
 if(fijo!==d.fijo){d.fijo=fijo;d.el.style.transition='transform .14s ease-out';clearTimeout(d.tt);d.tt=setTimeout(()=>{if(MH.d===d)d.el.style.transition='none'},150)}manoLleva(d,x,y,fijo)});
function manoSuelta(ev){const d=MH.d;if(!d){if(MH.tactil&&MH.hov>=0)manoHov(-1,false);return}MH.d=null;
 if(d.flecha){d.el.classList.remove('arma');return}
 if(!d.mov){if(d.tactil)manoHov(-1,false);return}
 arrastro=true;setTimeout(()=>arrastro=false,120);const b=ev&&C?manoBlanco(d,ev.clientX,ev.clientY):null;manoLimpia();raiz.querySelectorAll('.cMano .ct.fusOk').forEach(e=>e.classList.remove('fusOk'));
 const vuelve=()=>{const e=(MH.q&&MH.q.el)||d.el;MH.q=null;e.classList.remove('vuelo','lista');e.style.pointerEvents='';e.style.opacity='';MH.hov=-1;manoPon()};
 if(!b)return vuelve();
 const juega=()=>{const e=(MH.q&&MH.q.el)||d.el;MH.q=null;const i=C.mano[d.i]===d.k?d.i:-1;if(i<0)return pintar();C.sel=null;accion(async()=>{const n=C.mano.length,pr=jugarCarta(i,b.o);if(C&&C.mano.length<n)e.style.visibility='hidden';await pr})};
 if(!ocupado)return juega();
 // todavía corre la animación anterior: la carta se queda donde la soltaste, en verde, y se juega en cuanto acabe
 MH.q={d,el:d.el,x:ev.clientX,y:ev.clientY,fijo:!!b.el};alLibre(juega,vuelve)}
addEventListener('pointerup',manoSuelta);addEventListener('pointercancel',()=>manoSuelta(null));
document.addEventListener('mouseleave',()=>{if(!MH.d)manoHov(-1,false)});

// ---------- formación: la ficha se arrastra al puesto que quieras; las del orden de entrada, a su lugar en la fila ----------
let fd=null;
const fdBajo=(d,x,y)=>{const e=document.elementFromPoint(x,y);return e?(d.tipo==='frm'?e.closest('.cForm .pto'):e.closest('.cEnt [data-a="ent"]')):null};
raiz.addEventListener('pointerdown',ev=>{if(fase!=='informe'||!C||modal||zoom||expV)return;const t=ev.target.closest('.cForm [data-a="frm"],.cEnt [data-a="ent"]');if(!t)return;
 fd={t,tipo:t.dataset.a,i:+t.dataset.i,x0:ev.clientX,y0:ev.clientY,mov:false}});
addEventListener('pointermove',ev=>{const d=fd;if(!d)return;const dx=ev.clientX-d.x0,dy=ev.clientY-d.y0;
 if(!d.mov){if(Math.hypot(dx,dy)<10)return;d.mov=true;d.t.classList.add('carga');d.t.style.transition='none';d.t.style.zIndex=80;d.t.style.pointerEvents='none';d.t.parentNode.classList.add('orig');son(sDesliz)}
 d.t.style.transform=`translate(${dx}px,${dy}px) scale(1.1) rotate(${Math.max(-8,Math.min(8,dx*.05))}deg)`;
 raiz.querySelectorAll('.cmv').forEach(e=>e.classList.remove('cmv'));let b=fdBajo(d,ev.clientX,ev.clientY);if(b===d.t||b===d.t.parentNode)b=null;if(b)b.classList.add('cmv');
 // el compañero del puesto donde vas a soltar se pasa a tu hueco: así se ve el cambio antes de soltar
 if(d.prev&&d.prev.b!==b){d.prev.e.style.transform='';d.prev=null}
 if(b&&d.tipo==='frm'&&!d.prev){const e=b.querySelector('.ft');if(e){const r1=b.getBoundingClientRect(),r0=d.t.parentNode.getBoundingClientRect();e.style.transition='transform .2s cubic-bezier(.2,.9,.25,1)';
  e.style.transform=`translate(${r0.left+r0.width/2-r1.left-r1.width/2}px,${r0.top+r0.height/2-r1.top-r1.height/2}px) scale(${(r0.width/r1.width).toFixed(3)})`;d.prev={b,e}}}});
function fdSuelta(ev){const d=fd;if(!d)return;fd=null;if(!d.mov)return;arrastro=true;setTimeout(()=>arrastro=false,120);
 raiz.querySelectorAll('.cmv').forEach(e=>e.classList.remove('cmv'));const b=ev&&C&&fase==='informe'?fdBajo(d,ev.clientX,ev.clientY):null;let hecho=false;
 if(b&&d.tipo==='frm'){const p=+b.dataset.p,otro=Object.keys(C.form).find(k=>C.form[k]===p);if(p!==C.form[d.i]){if(otro!=null)C.form[otro]=C.form[d.i];C.form[d.i]=p;hecho=true}}
 else if(b&&d.tipo==='ent'){const j=+b.dataset.i;if(j!==d.i){const a=C.orden.splice(d.i,1)[0];C.orden.splice(j,0,a);hecho=true}}
 if(d.prev)d.prev.e.style.transform='';d.t.parentNode.classList.remove('orig');
 if(!hecho){d.t.classList.remove('carga');d.t.style.transition='transform .22s cubic-bezier(.2,.9,.25,1)';d.t.style.transform='';d.t.style.pointerEvents='';d.t.style.zIndex='';return}
 C.swap=C.swapO=null;son(sVuelta);pintar();
 const e=d.tipo==='frm'?raiz.querySelector(`.cForm [data-a="frm"][data-i="${d.i}"]`):null;if(e&&!turbo)e.animate([{transform:'scale(1.18)',filter:'brightness(1.5)'},{transform:'none',filter:'none'}],{duration:240,easing:'ease-out'})}
addEventListener('pointerup',fdSuelta);addEventListener('pointercancel',()=>fdSuelta(null));

addEventListener('resize',()=>{medir();pintar()});
const alIdioma=window.alCambiarIdioma;window.alCambiarIdioma=function(){if(alIdioma)alIdioma.apply(this,arguments);pintar()};
// las imágenes de la campaña se quedan cargadas y decodificadas: así las fichas no parpadean al repintar la mesa
let pre=null;function precarga(){if(pre)return;pre=document.createElement('div');pre.style.cssText='position:fixed;left:0;top:0;width:2px;height:2px;overflow:hidden;opacity:.01;pointer-events:none;z-index:-1';
 const urls=new Set([...((P&&P.plantel)||[]).map(fotoS),HEROES.find(x=>x.id==='fusilero').img,'papel.webp','marco.jpg',...Object.values(CL).map(c=>c.img),...Object.keys(ZC).map(n=>(ZOMBIS.find(z=>z.n===n)||{}).img||ARTE[n]),REMENDADO.img,BELIAL.img,...Object.values(CARTAS).map(c=>c.img),...Object.values(NODO).map(n=>n[2]),HEROES.find(x=>x.id==='fusilero').img,'e-trampa.jpg','papel.webp','marco.jpg']);
 const cola=[...urls].filter(u=>u);document.body.appendChild(pre);
 const sig=()=>{const u=cola.shift();if(!u)return;const i=new Image();let ya=0;const fin=()=>{if(ya)return;ya=1;setTimeout(sig,0)};i.onload=fin;i.onerror=fin;i.src=u;i.style.cssText='width:2px;height:2px';pre.appendChild(i)};
 for(let k=0;k<3;k++)sig()}
let deMain=0;
function abrirEscena(k){abrir();if(fase!=='bunker'||P.inicio)return false;AC.cuartel();SALA=k;CU.tab=k==='radio'?'radio':k;cuHabla();cuMus();pintar();return true}
function salaCerrar(){if(!SALA)return;SALA=null;CU=null;AC.cerrar()}
function abrirSala(k){abrir();if(fase!=='bunker')return;deMain=1;if(k==='tienda'){AC.tienda();return}AC.cuartel();if(k!=='radio'&&CU){CU.tab=k;cuHabla();cuMus();pintar()}}
function abrir(){deMain=0;SALA=null;medir();if(!P&&!cargar())nueva();precarga();gxLimpia();fase=P.inicio?'inicio':P.fin?'fin':P.loop?'entre':P.premio&&P.fuera?'premio':P.fuera?'mapa':'bunker';C=null;modal=null;zoom=null;raiz.classList.add('on');pintar()}
document.getElementById('mBeta').addEventListener('click',abrir);

// ---------- para las pruebas: un bot juega la campaña de prueba completa, sin animaciones ----------
const ORD_BOT=['senalero','zapador','escopetero','granadero','ametrallador','lanzallamas','tirador','camillero'];
const BOT_USA=['cafe','marcado','todos','discrecion','aliento','cobertura','firmes','granada','molotov','cubierto','sacos','humo','trazadora','botiquin'];
function botElige(L){const pref=['granada','molotov','cafe','marcado','aliento','cobertura','discrecion','todos','cubierto','firmes'];let j=T.rarExp&&P.mazo.filter(k=>CARTAS[k]&&CARTAS[k].t==='arma'&&baseDe(k)!=='garand').length>=2?-1:L.findIndex(k=>CARTAS[k].nv);if(j>=0)return j;if(T.rarExp){j=L.findIndex(k=>CARTAS[k].t==='trampa'&&CARTAS[k].rar);if(j>=0&&P.mazo.filter(k=>CARTAS[k]&&CARTAS[k].t==='trampa').length<5)return j}for(const p of pref){j=L.findIndex(k=>baseDe(k)===p);if(j>=0)return j}return -1}
async function botOrd(f){if(!T.libre||!C||fase!=='pelea')return;const cart=k=>C&&fase==='pelea'?C.mano.findIndex(x=>baseDe(x)===k):-1,ok=k=>{const i=cart(k);return i>=0&&C.mando>=prCostoVer(CARTAS[C.mano[i]])&&vivos().length>0},
  vis=()=>vivos().filter(z=>!z.ocu&&!z.tierra&&!trasBarr(z)),gg=()=>C.grupos.map(g=>g.filter(z=>z.hp>0)).filter(g=>g.length).sort((a,b)=>b.length-a.length)[0];
 if(T.doctrinas){await docBot(f);if(!C||fase!=='pelea')return}
 if(f===0){if(ok('cafe'))await jugarCarta(cart('cafe'));if(!C||fase!=='pelea')return;const gordo=vis().sort((a,b)=>b.hp-a.hp)[0];
  if(gordo&&gordo.hp>=10&&ok('discrecion'))await jugarCarta(cart('discrecion'),{z:gordo});else if(gordo&&gordo.hp>=6&&ok('marcado'))await jugarCarta(cart('marcado'),{z:gordo});
  if(!C||fase!=='pelea')return;const g=gg();if(g&&g.length>=2&&C.muni<30&&ok('todos'))await jugarCarta(cart('todos'),{z:g[0]});return}
 for(const kk of ['granada','molotov']){if(!C||fase!=='pelea')return;if(ok(kk)){const g2=gg();if(g2&&g2.length>=2&&!(kk==='molotov'&&g2.some(z=>kz(z).fenix))&&!(kk==='granada'&&g2.some(z=>kz(z).vol)))await jugarCarta(cart(kk),{z:g2[0]})}}
 if(!C||fase!=='pelea')return;
 if(ok('aliento')){const u=enPie().filter(u=>u.usado&&!u.pancho&&!esCur(u)&&!tendido(u)&&alcanza(u)&&C.muni>=(CL[u.cl].mun||0)).sort((a,b)=>(CL[b.cl].d||0)-(CL[a.cl].d||0))[0];
  if(u){await jugarCarta(cart('aliento'),{u});if(!C||fase!=='pelea')return;if(!u.usado){const z=vis().filter(x=>llega(u,x)&&!noAtaca(u,x)).sort((a,b)=>a.hp-b.hp)[0];if(z)await atacar(u,z);if(!C||fase!=='pelea')return}}}
 if(ok('cobertura')){const g3=gg();if(g3&&g3.length>=2)await jugarCarta(cart('cobertura'),{z:g3[0]})}
 if(!C||fase!=='pelea')return;if(ok('firmes')&&vivos().length>2)await jugarCarta(cart('firmes'));
 if(T.trampas){for(let q=0;q<2&&C&&fase==='pelea';q++){const i=C.mano.findIndex(k=>CARTAS[k]&&CARTAS[k].t==='trampa'&&C.mando>=prCostoVer(CARTAS[k]));if(i<0||(C.tr||[]).length>=trMax())break;const ct=CARTAS[C.mano[i]];
  if(ct.obj==='u'){const am=amenazas().m,L=enPie().filter(u=>!tendido(u)&&!trDe(u).length);if(!L.length)break;const u=(baseDe(C.mano[i])==='tr_falsa'?L.slice().sort((a,b)=>a.s.hp-b.s.hp):L.slice().sort((a,b)=>((am[b.s.id]||{}).d||0)-((am[a.s.id]||{}).d||0)||a.pos-b.pos))[0];await jugarCarta(i,{u})}
  else await jugarCarta(i)}}
 if(!C||fase!=='pelea')return;{const i=C.mano.findIndex(k=>CARTAS[k].menor);if(T.menor&&i>=0&&C.mando>=1&&vivos().length){const id=P.heroe||'fusilero';
  if(id==='fusilero'){const m=amenazas().m,u=enPie().filter(u=>m[u.s.id]&&m[u.s.id].d>0&&!tendido(u)&&!(u.acido>0)).sort((a,b)=>m[b.s.id].d-m[a.s.id].d)[0];if(u)await jugarCarta(i,{u})}
  else if(id==='medico'){const u=enPie().filter(u=>u.s.hp<=u.s.hpMax-2&&!tendido(u)).sort((a,b)=>a.s.hp-b.s.hp)[0];if(P.salud<=P.saludMax-2&&(!u||P.salud<=6))await jugarCarta(i,{h:1});else if(u)await jugarCarta(i,{u})}
  else{const L=vis(),z=id==='demoliciones'?L.sort((a,b)=>a.hp-b.hp)[0]:L.sort((a,b)=>b.hp-a.hp)[0];if(z)await jugarCarta(i,{z})}}}}
function botPremio(){const R=P.premio;if(!R)return;if(R.rec3)tomarRec(R.rec3[0].id);if(R.cartas)tomarCarta(R.cartas[0]);
 if(R.botin){const b=R.botin,herido=P.salud<=P.saludMax-3||vivosP().some(s=>s.hp<=s.hpMax/2);let j=herido?b.findIndex(o=>o.t==='vendas'):-1;if(j<0&&T.botin3&&P.mazo.length<18){const q=b.findIndex(o=>o.t==='cartas');if(q>=0&&botElige(b[q].ks)>=0)j=q}if(j<0)j=b.findIndex(o=>o.t==='mejora');if(j<0)j=0;tomarBotin(j)}
 if(R.elige3)tomar3(botElige(R.elige3));
 while(P.asc&&P.asc.length)elegirPasiva(P.asc[0],rnd(2))}
PREMIOS.push('molotov','granada','humo','alambre','relevo','bayoneta');PREMIOS.push(...CARTAS_T1);PREMIOS.push(...CARTAS_T2);['mosin','viuda'].forEach(k=>Object.keys(CARTAS).forEach(q=>{if(q===k||CARTAS[q].base===k||q.indexOf(k+'+')===0)CARTAS[q].img=artArch('c-'+k)}));if(T.legend)PREMIOS.push(...CARTAS_T3);Object.assign(CARTA_LARGA,{kar98k:1,mosin:1,boys:1,carabina:1});Object.assign(CARTA_CORTA,{hacha:1,motosierra:1,katana:1});
async function botRonda(){
 for(let i=C.mano.length-1;i>=0;i--)if(CARTAS[C.mano[i]].t==='mun')await jugarCarta(i);
 if(T.parque)await botQuema();
 if(T.libre){await botOrd(0);if(!C||fase!=='pelea')return}
 const cart=k=>C&&fase==='pelea'?C.mano.findIndex(x=>baseDe(x)===k):-1;

 for(const u of enPie().filter(u=>u.pancho))if(C.mando>=(T.jefeNom?1:2))nombrar(u);
 // heridos de gravedad: el Camillero levanta primero al que menos reloj le queda; si no, un Botiquín; y si ya es su última ronda, 1 de Mando lo estabiliza
 for(const g of C.mesa.filter(tendido).sort((a,b)=>a.grave-b.grave)){const cam=enPie().find(u=>esCur(u)&&!u.usado);
  if(cam&&C.mando>=1){curar(cam,g);continue}if(cart('botiquin')>=0){await jugarCarta(cart('botiquin'),{u:g});continue}
  if((P.heroe||'fusilero')==='medico'&&T.pasiva&&!C.espec){await ordenEspecial();continue}if(g.grave<=1&&C.mando>=1)estabilizar(g)}
 if(T.pasiva&&!C.espec&&vivos().length){const hid=P.heroe||'fusilero';
  if(hid==='medico'&&(enPie().filter(u=>u.s.hp<=u.s.hpMax-2).length>=2||enPie().some(u=>u.s.hp*2<=u.s.hpMax)))await ordenEspecial();
  if(hid==='demoliciones'){const gg=C.grupos.map(g=>g.filter(z=>z.hp>0)).sort((a,b)=>b.length-a.length)[0];if(gg&&gg.length>=3&&!gg.some(z=>P.reac[z.n]&&kz(z).vol))await ordenEspecial();if(!C||fase!=='pelea')return}
  if(hid==='francotirador'&&vivos().some(z=>z.hp>=9))await ordenEspecial()}
 // el bot cuida al que va a caer esta ronda: primero lo resguarda; si no basta, lo cambia por uno de atrás que sí aguante
 const riesgo=()=>{const m=amenazas().m;return enPie().filter(u=>m[u.s.id]&&m[u.s.id].d>=u.s.hp).map(u=>[u,m[u.s.id].d])};
 for(const [u] of riesgo()){if(!T.libre&&C.mando<1)break;if(!u.usado){resguardar(u);if(!riesgo().some(r=>r[0]===u))continue}
  const d=(riesgo().find(r=>r[0]===u)||[0,0])[1];if(!C.movio&&C.mando>=1&&u.pos<3){const v=enPie().filter(x=>x.pos>=3&&x.s.hp>d).sort((a,b)=>b.s.hp-a.s.hp)[0];if(v)mover(u,v.pos)}}
 // el bot adelanta al que no alcanza desde atrás si hay un hueco al frente
 if(!C.movio&&C.mando>=2){const u=enPie().find(u=>!alcanza(u)&&!SOLO_ATRAS[u.cl]),p=[0,1,2].find(p=>!enPie().some(x=>x.pos===p));if(u&&p!=null)mover(u,p)}
 if(!C||fase!=='pelea')return;
 if(cart('trazadora')>=0){const u=enPie().find(u=>['escopetero','tirador'].includes(famDe(u.cl)));if(u)await jugarCarta(cart('trazadora'),{u})}
 fusBot();
 for(let q=0;q<3&&C&&vivos().length;q++){const i=C.mano.findIndex(x=>CARTAS[x].nv&&C.muni>=CARTAS[x].mun);if(i<0)break;const t=vivos().filter(z=>!z.ocu&&!z.tierra&&!trasBarr(z)&&!alFondo(z)).sort((a,b)=>a.hp-b.hp)[0];if(!t)break;await jugarCarta(i,{z:t});if(!C||fase!=='pelea')break}
 if(cart('botiquin')>=0){const u=enPie().filter(u=>u.s.hp<=u.s.hpMax-5).sort((a,b)=>a.s.hp-b.s.hp)[0];if(P.salud<=P.saludMax-5&&(!u||P.salud<=6))await jugarCarta(cart('botiquin'),{h:1});else if(u)await jugarCarta(cart('botiquin'),{u})}
 if(!C||fase!=='pelea')return;
 for(const u of enPie()){if(!C||fase!=='pelea')return;if(u.usado||(!T.libre&&C.mando<1)||!vivos().length)continue;
  if(!alcanza(u)||(!esCur(u)&&noAtaca(u)))continue;
  if(!u.pancho&&CL[u.cl].linea&&C.mando>=2&&C.mano.length<=2){tipoOrden(u);continue}
  if(esCur(u)){const v=enPie().filter(x=>x.s.hp<=x.s.hpMax-2||(x!==u&&conEstado(x))).sort((a,b)=>a.s.hp-b.s.hp)[0];if(P.salud<=P.saludMax-3&&(!v||P.salud/P.saludMax<=v.s.hp/v.s.hpMax))curarH(u);else if(v)curar(u,v);continue}
  const cl=u.pancho?PANCHO:CL[u.cl],area=!u.pancho&&cl.area&&(!cl.gran||u.gran>0);let z;
  if(area){const g=C.grupos.slice().sort((a,b)=>b.filter(x=>x.hp>0).length-a.filter(x=>x.hp>0).length)[0].filter(x=>x.hp>0);
   // el bot ya sabe las reacciones que vio: no le tira granadas al Portador ni fuego al Tanquista
   const mal=g.some(x=>P.reac[x.n]&&((cl.tipo==='expl'&&kz(x).vol)||(cl.tipo==='fuego'&&kz(x).fenix)));if(mal)continue;z=g.find(x=>!noAtaca(u,x)&&!x.tierra&&!x.ocu&&!trasBarr(x))}
  else{const tp0=u.pancho?'filo':cl.tipo,dr=x=>prevGolpe(x,danoA(u,x,cl.d||2,tp0,1),tp0),mata=x=>x.hp<=dr(x)?1:0,cu=amenazas().cu,pri=x=>(kz(x).dinam&&!(x.supr>0)?2:0)+(kz(x).jam||kz(x).bend||kz(x).luz?1:0)-(dr(x)<=1&&x.hp>1?2:0);const col=x=>cu[x.id]&&mata(x)?1:0;z=vivos().filter(x=>!noAtaca(u,x)&&!x.tierra&&!x.ocu&&!trasBarr(x)&&llega(u,x)).sort((a,b)=>(col(b)-col(a))||(pri(b)-pri(a))||(u.cl==='tirador'?(mata(b)-mata(a))||b.hp-a.hp:(mata(b)-mata(a))||b.atq-a.atq||a.hp-b.hp))[0]}
  if(z)await atacar(u,z)}
 if(!C||fase!=='pelea')return;
 fusBot();let tiros=0;while(cart('garand')>=0&&C.muni>=CARTAS[C.mano[cart('garand')]].mun&&vivos().length&&tiros++<12){const cu=amenazas().cu,gd=CARTAS[C.mano[cart('garand')]].d;await jugarCarta(cart('garand'),{z:vivos().sort((a,b)=>((cu[b.id]&&b.hp<=gd?1:0)-(cu[a.id]&&a.hp<=gd?1:0))||(gd>=6?b.hp-a.hp:a.hp-b.hp))[0]});if(!C||fase!=='pelea')return}
 for(const kk of ['granada','molotov'])if(cart(kk)>=0&&C.mando>=2&&vivos().length){const gg=C.grupos.map(g=>g.filter(z=>z.hp>0)).sort((a,b)=>b.length-a.length)[0];if(gg&&gg.length>=2&&!(kk==='molotov'&&gg.some(z=>kz(z).fenix))&&!(kk==='granada'&&gg.some(z=>kz(z).vol)))await jugarCarta(cart(kk),{z:gg[0]});if(!C||fase!=='pelea')return}
 if(T.libre){await botOrd(1);if(!C||fase!=='pelea')return}
 if(cart('sacos')>=0&&amenazas().heroe>0)await jugarCarta(cart('sacos'));else if(cart('humo')>=0&&amenazas().heroe>0)await jugarCarta(cart('humo'));else if(!C.espec&&(P.heroe||'fusilero')==='fusilero'&&amenazas().heroe>0)ordenEspecial();
 if(T.pasiva&&!C.espec&&(P.heroe||'fusilero')==='fusilero'){const am=amenazas().m;if(Object.values(am).reduce((t,a)=>t+a.d,0)>=6||enPie().some(u=>am[u.s.id]&&am[u.s.id].d>=u.s.hp))ordenEspecial()}
 if(cart('cubierto')>=0&&C.mando>=1&&vivos().length>2)await jugarCarta(cart('cubierto'));
 for(const u of enPie()){if(!C||fase!=='pelea')return;if(!esCur(u)||u.usado||(!T.libre&&C.mando<1)||C.muni<CL[u.cl].mun||!vivos().length)continue;const d=dano(u,CL[u.cl].d,'bala');await atacar(u,vivos().sort((a,b)=>((b.hp<=d?1:0)-(a.hp<=d?1:0))||a.hp-b.hp)[0])}
 if(!C||fase!=='pelea')return;
 for(const u of enPie())if(!u.usado&&(T.libre||C.mando>=1))resguardar(u);
 await finRonda()}
async function auto(maxPasos){turbo=true;let pasos=0;const log=[];
 try{while(!P.fin&&pasos++<(maxPasos||400)){
  if(P.ev){resolverEv(EV2[P.ev]?rnd(((P.evD||{}).ops||[0]).length):P.ev==='trato'?(T.pactos&&Math.random()<.5?3:2):P.ev==='mochila'?0:1);continue}
  if(modal&&modal.evc){evCiega(rnd(3));continue}
  if(P.legado&&P.legado.length&&fase!=='pelea'){tomarAmu((P.amu||[]).length>=T.amuMax?0:null);continue}
  if(modal&&modal.pac){pacElige(Math.random()<.5?rnd(3):-1);continue}
  if(P.pacPend&&fase==='mapa'&&!modal){const q=P.pacPend;P.pacPend=null;pacOfrece(q.p);continue}
  if(modal){if(modal.cartas)tomarCarta(modal.cartas[0]);else modal=null;continue}
  if(P.paga){botPaga();continue}
  if(fase==='bunker'){if(P.toca)abrirPuerta(P.rac>=T.racRecluta+(vivosP().length<4?0:3));botCuartel();botArmas();{const val=s=>s.hp/s.hpMax-fatT(s)*.3;P.van=vivosP().filter(libreS).sort((a,b)=>val(b)-val(a)).slice(0,T.salidaMax).map(s=>s.id)}if(T.resv){const r=vivosP().filter(s=>!P.van.includes(s.id)&&libreS(s)).sort((a,b)=>b.hp/b.hpMax-a.hp/a.hpMax)[0];P.res=r?r.id:null}salir();continue}
  if(fase==='entre'){sigMapa();continue}
  if(fase==='premio'){botPremio();P.premio=null;fase='mapa';continue}
  if(fase==='mapa'){botCambios();{const o=obstEn(P.pos);if(o&&!o.ok&&obstTiene(o))obstAbre()}const al=alcanzables();if(T.niebla)al.forEach(a=>{if(P.miradas>0&&!conoce(a.n))mirarNodo(a.n.id,1)});const tv=x=>conoce(x)?x.t:'?',van=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0),sanos=van.filter(s=>s.hp>s.hpMax/2).length;
   const jefe=al.some(a=>a.n.t==='jefe'),mal=P.salud<=P.saludMax*.45||van.length<2||sanos<Math.min(3,van.length);
   if(!al.length||P.hoy>=diaMax()+P.marcha||(P.hoy>0&&(mal||jefe))||(P.hoy===0&&mal&&P.dia<T.dias-2)){regresar();continue}
   const gm=!!(T.mapaG&&P.mapa.g);let al2=gm?al.filter(a=>!a.atras&&!P.limpios.includes(a.n.id)):al;
   if(P.mapa.ab){const pu=al.find(a=>a.puerta),falta=remN()<Math.min(4,T.botRem);if(falta)al2=al2.filter(a=>a.n.t!=='jefe');const aq=nodo(P.pos);
    if(!al2.length&&aq&&aq.rem){if(pu){await irA('ini');continue}if(P.hoy>0){regresar();continue}}
    if(!al2.length&&pu&&!botMapaPaso()){await irA('ini');continue}}
   if(gm&&!al2.length){const ps=botMapaPaso();if(!ps){regresar();continue}await irA(ps);continue}
   const op0=al2.filter(a=>!a.atajo),sc=T.botOc?op0.find(a=>a.n.sec&&(T.botOc===1||a.n.t!=='guarida')):null,ns=op0.filter(a=>!a.n.sec),op=sc?[sc]:ns.length?ns:op0,pref=op.find(a=>tv(a.n)==='socorro'&&sanos<van.length)||op.find(a=>tv(a.n)==='sumin')||elige(op.length?op:al2);await irA(pref.n.id);continue}
  if(fase==='informe'){if(T.gusto&&T.botGusto)botGusto();C.orden.sort((a,b)=>ORD_BOT.indexOf(famDe(P.plantel.find(s=>s.id===a).cl))-ORD_BOT.indexOf(famDe(P.plantel.find(s=>s.id===b).cl)));await empezar();continue}
  if(fase==='pelea'){if(C.ronda>30||(C.ronda>1&&!enPie().length&&!C.cola.length&&(vivos().length>=2||P.salud<=5))){regresar(true);continue}try{await botRonda()}catch(e){if(!P.fin)throw e}continue}
  break}
 return {fin:P.fin,dia:P.dia,peleas:P.stats.peleas,bajas:P.stats.bajas,pasos}}finally{turbo=false;pintar()}}
let movPend=null,movVa=false,movRaf=0;
addEventListener('pointermove',e=>{if(movVa||!(arr||MH.d||fd))return;e.stopImmediatePropagation();movPend={clientX:e.clientX,clientY:e.clientY,pointerId:e.pointerId,pointerType:e.pointerType,buttons:e.buttons,isPrimary:e.isPrimary};
 if(!movRaf)movRaf=requestAnimationFrame(()=>{movRaf=0;const p=movPend;movPend=null;if(!p||!(arr||MH.d||fd))return;movVa=true;try{dispatchEvent(new PointerEvent('pointermove',p))}finally{movVa=false}})},true);
addEventListener('pointerup',()=>{movPend=null},true);addEventListener('pointercancel',()=>{movPend=null},true);
if(NV&&CL.telefonista){CL.telefonista.linea=1;CL.telefonista.x=CL.telefonista.x.map(t=>t.replace('robas 2 cartas','robas 1 carta').replace('you draw 2 cards','you draw 1 card'))}
Object.assign(CARTAS,{
 menor_fusilero:{n:['¡Cúbrete!','Head down!'],t:'orden',m:1,obj:'u',gasta:1,menor:1,img:'h-fusilero.jpg',x:['Orden de Sánchez, una vez por ronda: un soldado gana <b>Blindaje 2</b> esta ronda.','Sánchez’s order, once per round: a soldier gains <b>Armor 2</b> this round.']},
 menor_medico:{n:['Venda','Patch up'],t:'orden',m:1,obj:'a',gasta:1,menor:1,img:'h-medico.jpg',x:['Orden de Russo, una vez por ronda: <b>cura 2</b> a un soldado o a ti.','Russo’s order, once per round: <b>heal 2</b> on a soldier or yourself.']},
 menor_demoliciones:{n:['Mecha corta','Short fuse'],t:'orden',m:1,obj:'z',gasta:1,menor:1,img:'h-demoliciones.jpg',x:['Orden de Muro, una vez por ronda: <b>2 de explosión</b> a un zombi.','Muro’s order, once per round: <b>2 explosion</b> to one zombie.']},
 menor_francotirador:{n:['Señalar','Call it'],t:'orden',m:1,obj:'z',gasta:1,menor:1,img:'h-francotirador.jpg',x:['Orden de Becker, una vez por ronda: marca a un zombi; el siguiente ataque que reciba hace <b>+2</b>.','Becker’s order, once per round: mark a zombie; the next attack on it deals <b>+2</b>.']}});
if(T.doctrinas){PREMIOS.push(...DOCS_NUEVAS);BOT_USA.push('impetu','carguen','fosforo','pedirfuego','barrera','sincuartel','contragolpe','rematar','combustible','gasolina','doblecarga','cargahueca','zonabatida');PQ30.push('rematar','relevoguardia');PQ10.push('zanja','gasolina','fosforo','barrera','gracia','atrincherarse','sincuartel')}
if(T.fusion){PREMIOS.push(...FUS_INI);FUS_INI.forEach(k=>{try{const f='c-'+k.replace('_','-')+'.jpg',im=new Image();im.onload=()=>{Object.keys(CARTAS).forEach(q=>{if(q===k||CARTAS[q].base===k)CARTAS[q].img=f})};im.src=f}catch(e){}})}
if(T.trampas){PREMIOS.push(...TRAMPAS);BOT_USA.push(...TRAMPAS);PQ30.push('tr_beng','tr_senuelo','tr_cuerda');PQ10.push('tr_nido');
 try{const im=new Image();im.onload=()=>document.documentElement.style.setProperty('--trDorso','url(dorso-trampa.jpg)');im.src='dorso-trampa.jpg'}catch(e){}TRAMPAS.forEach(k=>{try{const f='c-'+k.replace('_','-')+'.jpg',im=new Image();im.onload=()=>{Object.keys(CARTAS).forEach(q=>{if(q===k||CARTAS[q].base===k)CARTAS[q].img=f})};im.src=f}catch(e){}})}
window.CAMP={conRar,rarVale,trN,TR_RAR,SEC_FN,armarBotin,trUsa,trHay,objCarta,genMapaAb,remN,jefeCerrado,alcanzables,irA,llegar,mxy,ofiDa,ofiNec,camCuenta,cuartelDia,camIniPon,camLleno,camFila,camStaff,staffToca,pInicio,enfDia,staffDe,esStaff,iniciaCon,recCl,cargar,guardar,herArregla,herCierra,herMapa,azarPon,azarGolpe,azarRoza,azarCrit,azarVar,nvArma,bonoD,armaPts,armaPuede,armaSube,armaCosto,armaIniPon,armaLin,botArmas,pelLista,FUERA,bengC,xpBar,xpTxt,xpDa,xpNec,xpFin,herido,herFin,herDias,ascenso,ganar,tumba,curar,malOn,gpMal,gpPon,gustoD,gpTag,gustoTxt,ACC_OK,ACC_S,FUS_INI,fusVale,fusGen,fusLimpia,fusPone,fusBot,fusIniPon,fusHay,evSin,evFat,evPinta,genMapaG,mapaAtras,botMapaPaso,MH,trDe,trSold,trLimpia,tipoPorque,TR_INI,trIniPon,VERSION,verTxt,CLAVE,PAC_T,pacVoz,heLineas,HE_T,PAC,PAC_K,PAC_DEM,PAC_GUA,EVS,pacOk,pacGen,pacN,pacOfrece,pacElige,pacJuega,pacAsegura,pacRonda,pacEmpieza,capellanVivo,resolverEv,DOC,DOC_N,DOCS_NUEVAS,QUEMA_X,FLEX_H,docDe,mazoHe,docL,docTienda,docQuema,docInicio,docNuevos,docFams,docCambiaHe,docFin,docPre,docD,docRev,dano,resguardar,morCae,blindDe,hayLuz,surtir,comprar,TRAMPAS,trMax,trHay,trUsa,trampaZ,trNido,trNuevos,trFalsa,trUltima,EV2,evento2,resolverEv2,evCiega,evVer,evJefe,evOcultos,evD,armarBotin,tomarBotin,tomar3,tomarRec,botElige,genOlas,munLibre,parqueDe,quemarCarta,guardaAuto,MAZO_PQ,TB_JEFE,tbLanes,tbCual,TB_AZAR,TB_DM,CAS,casOn,casArch,MAPA_ATLM,MAPA_M,mmOk,mmK,tbReparte,grpRect,GUA_TX,guaAviso,volverA,volverLista,volverPide,volverFalta,volverBtns,frenteN,hechosGuarda,momento,horaAhora,irA,get modal(){return modal},DM_GUARIDA,dmGuaridas,prepararPelea,gpVale,tbRasgo,rasgoDe,RASGO_CL,rsOn:gustoOn,rsTxt:gustoTxt,rsTag:gpTag,tbDe,tbMonta,tbVa,TABLEROS,TB,dmHabla,DM_K,DM_VT,DM_TX,DM_ALT,LIG,mapaVive,DEMONIOS,dmRondaM,dmTurno,dmSolo,dmBend,dmLejos,coroDe,dmCura,dmAtaca,POZO_B3,ELITES_B3,b3Ronda,b3Caen,b3Pend,trasBarr,mareaN,mareaAtq,b3Firme,herCierra,herDia,herMapa,AZAZEL,LEGION,ENTIDAD,DEMS,esAza,esLeg,esEnt,legN,ecoN,azaBlanco,dmRondaX,eclHtml,EKL,b3Bengala,ojoTx,reviso,golpe,danoNuevo,amenazas,limpia,atqZ,noPega,zom,mapaPozo,tagZ,nuevaRonda,vivos,enPie,blindDe,retPon,fotoS,MAPA_ATL,MAPA_ART,mapaArte,alFondo,llega,fondoPon,FONDO_K,CARTA_LARGA,homLista,edadDe,pHomenaje,pHomPlaca,ppDesvia,tipoBot,esCur,hayTel,tipD,FAM,famDe,TIPOS_DE,CONV_MAS,PR_NO,recCl,tipoOrden,tipoNo,ppTodos,ppCicla,cubDe,morCae,rondaTipos,zSinR,zCalla,kz,kz0,alcanza,curar,atacar,mover,finRonda,marcasU,tagTipoZ,PASIVAS_C,PRF,CL,get CU_MUS(){return CU_MUS},jefeDib,JEFE_DIB,OF_DICE_M,ofPre,ofArch,ofTramo,OF_DICE,OF_T,ofLinea,ofHabla,ofCita,ofAlLlegar,ofAbre,cuHabla,obstQuien,get CU(){return CU},get MAPA(){return MAPA},abrirPuerta,STAFF,esStaff,libreS,staffDe,vanLimpia,staffToca,SEN,senVivas,senNueva,radioDia,senBotin,senLlega,msjManda,msjDia,msjDias,cirOpera,cirDia,cirMal,pasOps,pasCosto,enfDia,misNueva,misRiesgoDe,misManda,misDia,cuartelDia,botCuartel,pCuartel,get senEn(){return senEn},cobraS,sueldo,camas,hayCama,famN,recCl,nomina,contratosDia,pagaCierra,pagaUno,botPaga,camasMas,horaAhora,momento,relojHtml,OBST,genObst,obstEn,obstTiene,obstAbre,gpPon,gustoOn,gustoD,gustoDa,gustoPos,gxFuera,gxLimpia,botGusto,resS,resCubre,resCambia,relSen,relQuedan,relBanca,relHacer,relAbre,relElige,botCambios,CONV,convDe,convLinea,convZoom,iniciaCon,INI_FAM,pInicio,infRes,GUSTO_VIDA,abrir,nueva,auto,acabar,sigMapa,entreMapas,mapaPozo,DEMS,esMam,mapaN,MAPAS,POZO_M,dmRonda,dmGolpeOjo,usuraPon,genMapa,T,CL,ZC,CARTAS,HP,EXP,etapa,get P(){return P},get C(){return C},get fase(){return fase},set fase(v){fase=v},get ocupado(){return ocupado},get dicho(){return DICHO},heDice,heLineas,HE_DICE,HE_T,CARACTER,CAR_ATQ,carOk,carPon,carD,carX,carZ,dArea,noAtaca,carVe,carFin,tieneC,carTag,carTxt,carNom,carCrudo,carFinal,danoA,pelLista,PR,PRF,prN,prTiene,tieneP,nvP,prPon,prAplica,ascenso,prD,prZ,prB,prTxt,prLin,sostB,prInicio,atqZ,hayCeniza,CARTAS_T1,CARTAS_T2,PREMIOS,eqD,POZO_M1,llegan,prRap,prTunel,prCostoVer,JO,joCual,joOlas,joRonda,joPend,joNom,joLado,joTag,genSecretos,buscaOcultos,ocPista,SEC_FN,EX_MAS,NODO,genMapa,musMapa,EX_DICE_M,exSuena,exArch,porque,porqueD,porqueB,sangrar,acidar,limpiaEst,masB,blindDe,danoVer,infoArea,Z_EXTRA,POZO,POZO_N,grupos,grupoDe,genOlas,MAPA,VISTA,vistaTx,mapaDib,NUBE,nubeDe,ARTE_N,NB_SPR,nbSprite,EX_DICE,EX_T,exLinea,exDice,conoce,suministros,get modal(){return modal},set modal(v){modal=v},explorar,mirarNodo,detNodo,mejoraLente,llegaExpl,nieblaIni,mxy,alOtear,nombresOlas,irA,llegar,alcanzables,nodo,prevGolpe,prevAtq,danoNuevo,hayLuz,amenazas,REGLA,EXP_N,zom,get PAR(){return PAR},
 irA,salir,regresar,empezar,finRonda,atacar,blancos,amenazas,mover,alcanza,entra,jugarCarta,bengala,golpe,zom,prepararPelea,nuevaRonda,pintar,alcanzables,MEJ,armarBotin,tomarBotin,robar,MANDO_H,ARMA_H,ORDEN_H,armaHeroe,ponHeroe,HE,heroLista,robados,fxTiro,fxRafaga,fxGranada,fxMolotov,fxLlamas,fxHerida,fxBengala,boom,colLee,colSync,colCarga,colGana,ECL,ecl,diaMax,ponEclipse,elElite,jefeZ,EVS,evento,resolverEv,surtir,comprar,ordenEspecial,SIN,AFIJOS,eliteAfijo,sinergia,genOlas,AMU,legar,soltarAmu,tomarAmu,dejarAmu,RASGOS,PASIVAS_C,veterania,elegirPasiva,ganar,curar,curarH,resguardar,nombrar,estabilizar,tendido,dano,sold,botRonda,faltaMun,vivos:()=>vivos(),set turbo(v){turbo=v}};
Object.assign(window.CAMP,{conRar,RAR_OK,objCarta,cartaHTML,furReparte,cascoZ,escSuelta,heroDa,armaNv,legLibre,CARTAS_T3,ARMA_LEG,PREMIOS,SEC_FN,pPremio,jugarCarta,tiene,fatT,fatD,fatBl,fatPon,fatPelea,fatDescansa,fatTag,fatNom,fatHabs,quimN,quimD,quimRev,quimForm,qxFuera,tbNodo,terNodo,terDice,tbCuenta,tbCorto,convDe,convZoom,convLinea,UNION,unionNueva,hayCamp,abrir,estado,abrirEn,guardar,abrirSala,hayHom:()=>!!T.homenaje,abrirEscena,salaCerrar,enSala:()=>!!SALA});
try{HORDA.alCerrar&&HORDA.alCerrar()}catch(e){}
})();
