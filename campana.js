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
 rac:10,racGana:2,racRecluta:3,paradasDia:3,marcha:3,marchaMas:2,hambre:2,cura:8,curaSold:3,infIni:3,infMax:10,dias:30,meta:6,reserva:20,pToca:.3,verRango:2,salidaMax:5,zBase:6,frena:2,vetRas:2,vetPas:3,vetApo:5,amuMax:3,puesto:1,pasiva:1,expPaga:1,grave:1,graveR:2,graveMax:3,graveNom:1,voces:1,limpio:1,racha:2,sangra:1,sangraR:2,acidoR:2,porque:1};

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
const AMU_GEN=Object.keys(AMU).filter(k=>!AMU[k].de),amu=k=>!!(P&&P.amu&&P.amu.includes(k)),blindDe=u=>u.acido>0?0:u.blind+u.fijo+(u.pos===1&&amu('pala')?1:0);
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
const pasDe=s=>s.pas&&(PASIVAS_C[s.cl]||[]).find(o=>o[0]===s.pas),tiene=(u,k)=>!!u&&!u.pancho&&u.s.pas===k;
const curaDe=u=>CL.camillero.cura+(tiene(u,'manos')?2:0),robados=()=>C&&T.jefeNom?C.mesa.filter(u=>u.s.hp>0&&u.pancho).length:0,atqZ=z=>Math.max(0,z.atq-(z.supr||0)-(z.prov>0&&z.humo?1:0)+((grupoDe(z)||[]).some(x=>x!==z&&x.hp>0&&kz(x).oficial)?1:0)+(z.jefe?robados():0));
function veterania(s,nuevos){
 if(s.pel>=T.vetRas&&!s.ras){s.ras=elige(Object.keys(RASGOS).filter(k=>(!RASGOS[k].dano||UN_GOLPE[s.cl])&&(k!=='racha'||T.racha>0)));nuevos.push([s.id,'ras'])}
 if(s.pel>=T.vetPas&&!s.pas&&!(P.asc||[]).includes(s.id))(P.asc=P.asc||[]).push(s.id);
 if(s.pel>=T.vetApo&&!s.apo){s.apo=elige(APODOS[s.cl]);s.hpMax++;s.hp++;nuevos.push([s.id,'apo'])}}
function elegirPasiva(id,j){const s=P.plantel.find(x=>x.id===id);if(s&&!s.pas&&PASIVAS_C[s.cl][j])s.pas=PASIVAS_C[s.cl][j][0];P.asc=(P.asc||[]).filter(x=>x!==id);son(sVuelta);guardar();pintar()}
const INICIAL=[['Thomas Miller','senalero','D'],['Kaminski','tirador','D'],['Dupree','escopetero','E'],['Luján','camillero','D'],['El Viejo','zapador','C']];
const APELLIDOS=['Baker','Rossi','Novak','Murphy','Schmidt','Hernández','Johnson','Kowal','Petrov','Dubois','Larsen','Morales','Whitaker','Okonski','Tanner','Reid'];
const CLASES_REC=['granadero','lanzallamas','ametrallador','escopetero','granadero','tirador','zapador','senalero','camillero','ametrallador','lanzallamas'];
const corto=n=>n.split(' ').pop();
// ---------- formación (anexos de Raúl, 14-dic): 3 puestos al frente (0 izq, 1 centro, 2 der) y 2 en retaguardia (3 izq, 4 der) ----------
const TRAZ={tirador:1,escopetero:1,senalero:1},CORTO={escopetero:1,lanzallamas:1,zapador:1},ATRAS={tirador:1,camillero:1,granadero:1};   // CORTO: solo atacan desde el frente
const PCOL=[0,1,2,0,2],ADY={0:[1,3],1:[0,2],2:[1,4],3:[0,4],4:[2,3]};
const PNOM=[['frente izquierdo','front left'],['frente central','front center'],['frente derecho','front right'],['retaguardia izquierda','rear left'],['retaguardia derecha','rear right']];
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
const demLinea=(k,i)=>{const d=(H.DEMONIOS||{}).hurtador;return d?D(...d[k][i]):''},demVoz=(z,k,i)=>{if(turbo||!H.lineaDem)return;try{H.lineaDem(z,k,i)}catch(e){}};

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
// ---------- mejoras de carta (los holos del juego principal, adaptados): cada carta admite UNA; la variante vive en CARTAS como 'base+mejora' ----------
const CAT=c=>c.t==='mun'?'mun':c.t==='arma'?'arma':c.t==='cura'?'cura':'orden';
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
 CARTAS[k+'+'+m]=Object.assign({},b,M.f(b),{base:k,mej:m,n:[b.n[0]+' +',b.n[1]+' +'],x:[b.x[0]+' <b>'+M.n[0]+':</b> '+M.x[0],b.x[1]+' <b>'+M.n[1]+':</b> '+M.x[1]]})}
const baseDe=k=>(CARTAS[k]&&CARTAS[k].base)||k;
const MAZO_INI=['mun10','mun10','mun10','mun10','mun10','mun20','mun20','garand','garand','todos','cubierto','cubierto','aliento','sacos','botiquin','trazadora'];
const PREMIOS=['mun20','todos','cubierto','aliento','botiquin','trazadora','garand','sacos','bengala'];
const TIPO_TXT={mun:['MUNICIÓN','AMMO'],arma:['ARMA','WEAPON'],orden:['ORDEN','ORDER'],escudo:['ESCUDO','SHIELD'],cura:['CURACIÓN','HEALING'],mejora:['MEJORA','UPGRADE']};

// ---------- partida ----------
let P=null,C=null,fase='bunker',zoom=null,modal=null,ocupado=false;
const CLAVE='nmd1944_campana';
const cta=(k,q,v)=>{if(!P||!P.stats)return;const o=P.stats[k]=P.stats[k]||{};o[q]=(o[q]||0)+(v==null?1:v)},quienK=()=>!C||!C.quien?null:C.quien==='heroe'?'heroe':C.quien.pancho?'pancho':C.quien.cl;
function sold(nom,cl,rg){const v=HP[rg]-(ecl(2)?1:0);return {id:++P.nid,nom,cl,rg,hp:v,hpMax:v,pel:0,caido:0}}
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
const ecl=k=>!!P&&(P.ecl||0)>=k,diaMax=()=>T.paradasDia-(ecl(3)?1:0),eclLibre=()=>!P.fuera&&P.dia<=1&&!P.stats.peleas;
function ponEclipse(k){if(!eclLibre())return false;k=Math.max(0,Math.min(k,colLee().eclMax||0));const antes=ecl(2);P.ecl=k;const dh=ecl(2)&&!antes?-1:!ecl(2)&&antes?1:0;if(dh){P.rac+=4*dh;P.plantel.forEach(q=>{q.hpMax+=dh;q.hp=q.hpMax})}guardar();return true}
const colLista=()=>{const k=colSync(),c=o=>Object.keys(o||{}).filter(x=>o[x]).length;return `<h2>${D('COLECCIÓN','COLLECTION')}</h2><p>${D('Expedientes identificados','Files identified')}: <b>${EXP.filter(e=>k.ident[e.n]).length}/${EXP.length}</b> · ${D('Sinergias','Synergies')}: <b>${c(k.sin)}/${Object.keys(SIN).length}</b> · ${D('Amuletos vistos','Amulets seen')}: <b>${c(k.amu)}/${Object.keys(AMU).length}</b> · ${D('Pasivas vistas','Passives seen')}: <b>${c(k.pas)}/16</b> · ${D('Mapas ganados','Maps won')}: <b>${k.ganadas||0}</b></p>`+
 `<p>${D('Un zombi identificado se queda identificado en todas tus campañas: le haces +1 de daño y Hollis siempre lo detecta.','An identified zombie stays identified in all your campaigns: you deal +1 damage to it and Hollis always spots it.')}</p>`+
 `<h2>ECLIPSE ${P.ecl||0}/${k.eclMax||0}</h2>`+((k.eclMax||0)?ECL.slice(0,k.eclMax).map((e,i)=>`<p><b>${i+1}. ${D(e[0],e[1])}.</b> ${D(...e[2])}${(P.ecl||0)>i?' ✔':''}</p>`).join(''):`<p>${D('Gana el mapa para abrir el primer nivel: más difícil, y con sello en tu colección.','Win the map to open the first level: harder, and with a seal in your collection.')}</p>`)};
function elElite(tier,noche){if(Math.random()<.5){const z=zom(REMENDADO,noche);if(ecl(4)){z.max+=8;z.hp+=8}return z}
 const z=eliteAfijo(elige(POZO[tier].filter(x=>x!=='Rezagado'&&x!=='Mula de carga')),noche);
 if(ecl(4)){const k2=elige(Object.keys(AFIJOS).filter(a=>a!==z.afk&&!(ZC[z.n]||{})[a])),A=AFIJOS[k2];z.af[k2]=A.v;z.x=[z.x[0]+' <b>'+A.n[0]+':</b> '+A.x[0],z.x[1]+' <b>'+A.n[1]+':</b> '+A.x[1]]}return z}
function jefeZ(noche){const z=zom(BELIAL,noche);if(ecl(5)){z.max+=10;z.hp+=10}return z}
function expIni(){P.muertos=P.muertos||{};P.ident=P.ident||{};P.expVisto=P.expVisto||{}}
function nueva(){const h=HEROES.find(x=>x.id===((!turbo&&colLee().heroe)||'fusilero'))||HEROES[0];
 P={v:1,nid:0,dia:1,rac:T.rac,salud:h.salud,saludMax:h.salud,inf:T.infIni,binos:2,mazo:MAZO_INI.slice(),plantel:[],van:[],visto:{},reac:{},mapa:null,pos:'ini',limpios:[],fuera:false,hoy:0,marcha:0,toca:null,nota:null,stats:{peleas:0,bajas:0},fin:null,heroe:h.id};armaHeroe();
 INICIAL.forEach(a=>P.plantel.push(sold(...a)));P.van=P.plantel.map(s=>s.id);expIni();if(!turbo)colCarga();P.mapa=genMapa();
 P.nota=[D('Afuera hay cinco hombres de espaldas a la puerta, haciendo guardia. No recuerdas haberlos visto llegar.','Outside, five men stand guard with their backs to the door. You don\'t remember seeing them arrive.')];
 C=null;fase='bunker';guardar()}
function guardar(){if(turbo)return;try{localStorage.setItem(CLAVE,JSON.stringify(P))}catch(e){}colSync()}
function cargar(){try{const p=JSON.parse(localStorage.getItem(CLAVE)||'null');if(p&&p.v===1&&p.plantel&&p.mapa){P=p;P.plantel.forEach(s=>{if(!s.caido&&!(s.hp>0))s.hp=1});expIni();armaHeroe();return true}}catch(e){}return false}
const vivosP=()=>P.plantel.filter(s=>!s.caido&&s.hp>0),fecha=d=>d<=13?`${17+d} JUN`:`${d-13} JUL`;
const pesoAzar=w=>{let r=Math.random()*w.reduce((a,b)=>a+b,0);for(let i=0;i<w.length;i++)if((r-=w[i])<0)return RG[i];return 'D'};
function recluta(pesos){const usados=P.plantel.map(s=>s.nom);return {nom:elige(APELLIDOS.filter(a=>!usados.includes(a))),cl:elige(CLASES_REC),rg:pesoAzar(pesos)}}

// ---------- mapa de caminos ----------
function genMapa(){const N=[],E=[],cols=[[{id:'ini',c:0,r:0,k:1,t:'ini'}]];let id=0;
 for(let c=1;c<=6;c++){const k=c===1?2:2+rnd(2);cols[c]=[];for(let r=0;r<k;r++){const n={id:'n'+(++id),c,r,k,t:'combate'};N.push(n);cols[c].push(n)}}
 const jefe={id:'jefe',c:7,r:0,k:1,t:'jefe'};N.push(jefe);cols[7]=[jefe];
 const libres=baraja(N.filter(n=>n.c>1&&n.c<7)),pon=(t,f)=>{const n=libres.find(n=>n.t==='combate'&&f(n)&&cols[n.c].some(m=>m!==n&&m.t==='combate'));if(n)n.t=t};
 pon('elite',n=>n.c===4||n.c===5);pon('socorro',n=>n.c>=3&&n.c<=5);pon('sumin',n=>n.c<=3);pon('sumin',n=>n.c>=4);pon('rescate',n=>n.c>=2&&n.c<=4);pon('evento',n=>true);
 for(let c=0;c<7;c++){const A=cols[c],B=cols[c+1],hay=(a,b)=>E.some(e=>e[0]===a.id&&e[1]===b.id);
  A.forEach((a,i)=>E.push([a.id,B[Math.round(i*(B.length-1)/Math.max(1,A.length-1))].id]));
  B.forEach((b,j)=>{if(!E.some(e=>e[1]===b.id))E.push([A[Math.round(j*(A.length-1)/Math.max(1,B.length-1))].id,b.id])});
  if(A.length>1&&B.length>1&&Math.random()<.6){const i=rnd(A.length),j=Math.max(0,Math.min(B.length-1,i+(Math.random()<.5?1:-1)));if(!hay(A[i],B[j]))E.push([A[i].id,B[j].id])}}
 const c0=2+rnd(2);E.push([elige(cols[c0]).id,elige(cols[c0+2]).id,1]);   // el atajo peligroso
 return {n:1,N:[cols[0][0],...N],E}}
const nodo=id=>P.mapa.N.find(n=>n.id===id),alcanzables=()=>P.mapa.E.filter(e=>e[0]===P.pos).map(e=>({n:nodo(e[1]),atajo:!!e[2]}));
const esNoche=()=>P.hoy>diaMax()+P.marcha;
const NODO={combate:['COMBATE','COMBAT','e-horda.jpg'],elite:['ÉLITE','ELITE','z-remendado.jpg'],sumin:['SUMINISTROS','SUPPLIES','e-lanzamiento.jpg'],socorro:['SOCORRO','AID POST','e-socorro.jpg'],rescate:['RESCATE','RESCUE','e-prisionero.jpg'],evento:['EVENTO','EVENT','e-patrulla.jpg'],jefe:['MAMMON','MAMMON','z-hurtador.jpg'],ini:['LA PUERTA','THE DOOR','e-puerta.jpg']};
function salir(){if(P.fin)return;P.van=P.van.filter(id=>vivosP().some(s=>s.id===id)).slice(0,T.salidaMax);
 if(!P.van.length)P.van=vivosP().slice(0,T.salidaMax).map(s=>s.id);
 P.fuera=true;P.hoy=0;P.marcha=0;P.toca=null;P.nota=null;P.cayeronHoy=[];fase='mapa';son(sDesliz);guardar();pintar()}
async function irA(id){const al=alcanzables().find(a=>a.n.id===id);if(!al||P.fin)return;const n=al.n;
 if(P.rac>0)P.rac--;else{P.salud-=T.hambre;if(P.salud<=0)return acabar('hambre')}
 P.hoy++;const noche=esNoche();if(noche){P.inf++;if(P.inf>=T.infMax)return acabar('infeccion')}
 son(sDesliz);
 if(al.atajo)return prepararPelea(n,'emb',noche||ecl(5));
 if(n.t==='combate'||n.t==='elite'||n.t==='rescate'||n.t==='jefe')return prepararPelea(n,n.t,noche||ecl(5));
 llegar(n);
 if(n.t==='socorro'){P.salud=Math.min(P.saludMax,P.salud+4);vivosP().forEach(s=>s.hp=Math.min(s.hpMax,s.hp+3));
  modal={t:D('PUESTO DE SOCORRO','AID POST'),img:'e-socorro.jpg',x:D('Una carpa con la cruz pintada chueca. Tú recuperas 4 de salud y cada soldado 3.','A tent with a crooked painted cross. You recover 4 health and each soldier 3.')}}
 else if(n.t==='sumin')suministros();
 else if(n.t==='evento')evento();
 guardar();pintar()}
function llegar(n){P.pos=n.id;if(!P.limpios.includes(n.id))P.limpios.push(n.id)}
function suministros(){const r=Math.random();let x;
 if(r<.25&&P.binos<3){P.binos=3;x=D('Unos <b>binoculares militares</b> en su estuche. Hollis ahora detecta 3 zombis.','A pair of <b>military binoculars</b> in their case. Hollis now spots 3 zombies.')}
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
function evento(k){k=k||(!P.trato&&Math.random()<.34?'trato':Math.random()<.5?'mochila':'alambre');if(k==='trato')P.trato=1;P.ev=k;const E=EVS[k];
 modal={t:D(...E.t),img:E.img,sinOk:1,x:D(...E.x)+`</p><div class="bot3">${E.o.map((o,i)=>`<button class="opB" data-a="ev" data-i="${i}"><b style="padding-top:.55em">${D(...o[0])}</b><span>${D(...o[1])}</span></button>`).join('')}</div><p>`}}
function resolverEv(i){const k=P.ev;if(!k)return;P.ev=null;let x;
 if(k==='mochila'){if(i===0){P.rac+=2;x=D('Te llevas la comida. <b>+2 raciones.</b>','You take the food. <b>+2 rations.</b>')}
  else{P.hoy++;if(Math.random()<.5&&P.plantel.filter(s=>!s.caido).length<T.reserva){const r=recluta(PESO_RESCATE),q=sold(r.nom,r.cl,r.rg);P.plantel.push(q);x=D(`Lo encuentras escondido en un cráter. <b>${esc(q.nom)}</b>, ${CL[q.cl].n[0]}, se une al pelotón.`,`You find him hiding in a crater. <b>${esc(q.nom)}</b>, ${CL[q.cl].n[1]}, joins the platoon.`)}
   else x=D('Sigues sus huellas hasta que la arena se las traga. Perdiste la parada.','You follow his tracks until the sand swallows them. The stop is lost.')}}
 else if(k==='alambre'){if(i===0){P.salud=Math.max(1,P.salud-2);x=D('Pasas rasgándote los brazos. <b>Pierdes 2 de salud.</b>','You get through, tearing your arms. <b>You lose 2 health.</b>')}else{P.hoy++;x=D('Das la vuelta larga. Perdiste una parada.','You take the long way round. One stop lost.')}}
 else{if(i===0&&P.mazo.length>6){const j=rnd(P.mazo.length),c=P.mazo.splice(j,1)[0];soltarAmu();x=D(`La voz se ríe bajito. Tu <b>${CARTAS[c].n[0]}</b> ya no está en la baraja. A tus pies hay algo que antes no estaba.`,`The voice laughs softly. Your <b>${CARTAS[c].n[1]}</b> is gone from the deck. At your feet lies something that was not there before.`)}
  else if(i===1&&vivosP().length>1){const q=elige(vivosP());q.caido=P.mapa.n;q.hp=0;soltarAmu();P.salud=P.saludMax;x=D(`Dices su nombre en voz alta. Cuando volteas, <b>${esc(q.nom)}</b> ya no está. Te sientes entero, y eso es lo peor.`,`You say his name out loud. When you turn, <b>${esc(q.nom)}</b> is gone. You feel whole, and that is the worst part.`)}
  else x=D('Apagas la radio. La estática tarda un rato en callarse.','You switch off the radio. The static takes a while to go quiet.')}
 modal={t:D(...EVS[k].t),img:EVS[k].img,x};son(sVuelta);guardar();pintar()}
// EL INTENDENTE: al volver al búnker ofrece 3 cosas por raciones: una carta, mejorar una carta, o quitar una de tu baraja
const PRECIO={carta:4,mejora:5,quitar:3};let tiendaV=null;
function surtir(){const mejs=k=>Object.keys(MEJ).filter(m=>MEJ[m].c===CAT(CARTAS[k])),cand=[];P.mazo.forEach((k,i)=>{if(!CARTAS[k].mej)mejs(k).forEach(m=>cand.push([i,m]))});P.tienda={k:elige(PREMIOS),mj:cand.length?elige(cand):null,ya:{}}}
function comprar(q,i){const Tn=P.tienda;if(!Tn||Tn.ya[q]||P.rac<PRECIO[q])return false;
 if(q==='carta')P.mazo.push(Tn.k);else if(q==='mejora'){if(!Tn.mj||CARTAS[P.mazo[Tn.mj[0]]].mej)return false;P.mazo[Tn.mj[0]]+='+'+Tn.mj[1]}else{if(i==null||!P.mazo[i]||P.mazo.length<=8)return false;P.mazo.splice(i,1);if(Tn.mj&&Tn.mj[0]>=i)Tn.mj=null}
 P.rac-=PRECIO[q];Tn.ya[q]=1;tiendaV='menu';son(sVuelta);guardar();pintar();return true}
function pTienda(){const Tn=P.tienda||{ya:{}},op=(q,t,nn,x,img,dis)=>`<button class="opB" data-a="tCompra" data-id2="${q}" ${dis||Tn.ya[q]||P.rac<PRECIO[q]?'disabled':''}><i style="background-image:url(${img})"></i><small>${t} · ${PRECIO[q]} ${D('raciones','rations')}</small><b>${Tn.ya[q]?D('Vendido','Sold'):nn}</b><span>${x}</span></button>`;
 if(tiendaV==='quitar')return `<div class="cModal"><div class="caja"><h2>${D('¿QUÉ CARTA LE DEJAS?','WHICH CARD DO YOU LEAVE HIM?')}</h2><div class="ops tq">${P.mazo.map((k,i)=>`<button class="chico" data-a="tQuita" data-i="${i}">${D(...CARTAS[k].n)}</button>`).join('')}</div><div class="ops"><button class="chico" data-a="tienda">${D('VOLVER','BACK')}</button></div></div></div>`;
 const c=CARTAS[Tn.k]||CARTAS.sacos,mc=Tn.mj&&CARTAS[P.mazo[Tn.mj[0]]];
 return `<div class="cModal"><div class="caja"><h2>${D('EL INTENDENTE','THE QUARTERMASTER')}</h2><p>${D('«Aquí nada se regala.»','“Nothing here is free.”')} ${D('Tienes','You have')} <b>${P.rac}</b> ${D('raciones.','rations.')}</p><div class="bot3">`+
  op('carta',D('CARTA','CARD'),D(...c.n),D(...c.x),c.img)+(mc?op('mejora',D('MEJORA','UPGRADE'),D(...mc.n)+' → '+D(...MEJ[Tn.mj[1]].n),D(...MEJ[Tn.mj[1]].x),mc.img,!!mc.mej):'')+
  op('quitar',D('QUITAR','REMOVE'),D('Dejarle una carta','Leave him a card'),D(`Sale de tu baraja para siempre. Tienes ${P.mazo.length} cartas.`,`It leaves your deck for good. You have ${P.mazo.length} cards.`),'cuartel.jpg',P.mazo.length<=8)+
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
 for(const m in MEJ)if(MEJ[m].c==='arma'){const M=MEJ[m];CARTAS['garand+'+m]=Object.assign({},b,M.f(b),{base:'garand',mej:m,n:[b.n[0]+' +',b.n[1]+' +'],x:[b.x[0]+' <b>'+M.n[0]+':</b> '+M.x[0],b.x[1]+' <b>'+M.n[1]+':</b> '+M.x[1]]})}}
function ponHeroe(id){if(!eclLibre()||!MANDO_H[id])return false;const h=HEROES.find(x=>x.id===id);if(!h)return false;P.heroe=id;P.saludMax=h.salud;P.salud=h.salud;colLee().heroe=id;armaHeroe();guardar();return true}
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
function regresar(retirada){if(P.fin)return;surtir();tiendaV=null;const cay=P.cayeronHoy||[],carg=salvaTendidos();P.fuera=false;P.dia++;C=null;
 const cam=vivosP().some(s=>s.cl==='camillero');P.salud=Math.min(P.saludMax,P.salud+T.cura);vivosP().forEach(s=>s.hp=Math.min(s.hpMax,s.hp+T.curaSold+(cam?1:0)));
 P.nota=[];if(retirada)P.nota.push(D('Te retiraste. La puerta se cerró detrás de ti.','You fell back. The door shut behind you.'));
 if(carg.length)P.nota.push(D(`Sacaste cargando a ${carg.map(corto).join(' y a ')}. Respira${carg.length>1?'n':''}.`,`You carried ${carg.map(corto).join(' and ')} out. Still breathing.`));
 if(cay.length){const v=vivosP().slice(0,2).map(s=>corto(s.nom));
  P.nota.push(D(`Repasas la lata antes de dormir: «${v.join('… ')}… y luego alguien. Había alguien.»`,`You go over the tin before sleep: “${v.join('… ')}… and then somebody. There was somebody.”`))}
 else P.nota.push(elige([D('No recuerdas el camino. Solo que saliste, y que te duelen las manos.','You don\'t remember the road. Only that you went out, and that your hands hurt.'),
  D('El Intendente te ve entrar: «Ya volviste. No, no me cuentes. No podrías aunque quisieras.»','The Quartermaster watches you come in: “You\'re back. No, don\'t tell me. You couldn\'t if you tried.”'),
  D('Traes arena en las botas y no sabes de qué playa.','There is sand in your boots and you can\'t say from which beach.')]));
 P.van=P.van.filter(id=>vivosP().some(s=>s.id===id));
 P.toca=null;if(P.plantel.filter(s=>!s.caido).length<T.reserva&&(vivosP().length<3||Math.random()<T.pToca))P.toca=recluta(PESO_PUERTA);
 if(P.dia>T.dias)return acabar('tiempo');
 fase='bunker';son(()=>sonarMus('menu'));guardar();pintar()}
function abrirPuerta(si){const r=P.toca;if(!r)return;P.van=P.van.filter(id=>vivosP().some(s=>s.id===id));if(si){if(P.rac<T.racRecluta)return;P.rac-=T.racRecluta;const s=sold(r.nom,r.cl,r.rg);P.plantel.push(s);if(P.van.length<T.salidaMax)P.van.push(s.id);
  P.nota=[D(`En la lata hay un nombre nuevo con tu letra: ${r.nom}. No recuerdas haberlo escrito.`,`There is a new name in the tin, in your handwriting: ${r.nom}. You don't remember writing it.`)]}
 P.toca=null;son(sVuelta);guardar();pintar()}
function acabar(r){if(r==='mapa1'){const m0=colLee().eclMax||0;if(colGana().eclMax>m0)P.eclNuevo=colLee().eclMax}P.fin=r;P.fuera=false;C=null;fase='fin';son(()=>sonarMus(r==='mapa1'?'victoria':'derrota'));guardar();pintar()}

// ---------- zombis que vienen del juego principal, con su reacción de campaña ----------
Object.assign(ZC,{'Bruto':{carga:1,x:['Pega muy fuerte, pero una ronda sí y otra no.','Hits very hard, but only every other round.']},
 'Médico infectado':{medico:3,x:['Al acabar su turno cura 3 al más herido de su agrupación.','At the end of its turn it heals 3 on the most wounded of its cluster.']},
 'Aullador':{aulla:1,x:['Al llegar llama a un Caminante a su agrupación.','On arrival it calls a Walker into its cluster.']},
 'Oficial infectado':{oficial:1,x:['Mientras viva, los demás de su agrupación pegan +1.','While it lives, the rest of its cluster deal +1.']},
 'Emboscador':{embos:1,x:['Cada vez que ataca, tu siguiente mano trae una carta menos.','Each time it attacks, your next hand has one card less.']},
 'Mula de carga':{mula:1,x:['No ataca y huye a la tercera ronda. Si la matas antes, deja 3 raciones.','Does not attack and flees on the third round. Kill it first for 3 rations.']}});
POZO[0].push('Aullador','Mula de carga');POZO[1].push('Médico infectado','Bruto','Mula de carga','Aullador');POZO[2].push('Oficial infectado','Emboscador','Bruto','Médico infectado');
const kz=z=>z.af?Object.assign({},ZC[z.n],z.af):(ZC[z.n]||{}),noPega=z=>!!(kz(z).mula||(kz(z).carga&&z.descansa));
// ---------- élites con afijo: cualquier zombi, más fuerte y con una reacción prestada ----------
const AFIJOS={acor:{v:2,n:['Acorazado','Armored'],x:['Las balas le hacen 2 menos.','Bullets deal 2 less to it.']},
 fenix:{v:1,n:['Fénix','Phoenix'],x:['Si muere por fuego, se levanta una vez, más fuerte.','If it dies by fire, it rises once, stronger.']},
 perf:{v:1,n:['Perforante','Piercing'],x:['Ignora el blindaje.','Ignores armor.']},
 olf:{v:1,n:['Rastreador','Tracker'],x:['Olfatea a los ocultos.','Sniffs out the hidden.']},
 dist:{v:1,n:['Tirador','Ranged'],x:['Le pega a cualquiera de las dos filas.','Hits either row.']}};
function eliteAfijo(nom,noche,k){const z=zom(nom,noche);k=k||elige(Object.keys(AFIJOS).filter(a=>!(ZC[nom]||{})[a]));const A=AFIJOS[k];z.elite=1;z.af={[k]:A.v};z.afk=k;z.max=z.hp=Math.round(z.max*1.6)+4;z.atq+=1;
 z.nom=D(nom+' '+A.n[0],A.n[1]+' '+tr(nom));z.x=[(z.x?z.x[0]+' ':'')+'<b>'+A.n[0]+':</b> '+A.x[0],(z.x?z.x[1]+' ':'')+'<b>'+A.n[1]+':</b> '+A.x[1]];return z}
function llegan(gs){for(const g of gs)for(const z of g.slice())if(z.hp>0&&kz(z).aulla&&!z.aullo){z.aullo=1;const c=zom('Caminante',C.noche);c.hp=c.max=5;g.push(c);P.reac[z.n]=1;if(FXK())sfxS('z-aullido');aviso(D('¡El Aullador llama a un Caminante!','The Howler calls a Walker!'))}}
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
const vecino=(u,cl)=>!!u&&!u.pancho&&ADY[u.pos].some(q=>enPie().some(x=>x.pos===q&&x.cl===cl&&!x.pancho)),parap=(u,z)=>z.prov>0&&u.cl==='senalero'&&vecino(u,'zapador')?1:0;
const sinLista=()=>{const ks=Object.keys(SIN),v=ks.filter(k=>(P.sin||{})[k]);return `<h2>${D('SINERGIAS','SYNERGIES')} ${v.length}/${ks.length}</h2>`+ks.map(k=>(P.sin||{})[k]?`<p><b>${D(...SIN[k][0])}.</b> ${D(...SIN[k][1])}</p>`:`<p><b>???</b></p>`).join('')};
// ---------- la pelea ----------
let zid=0;
const Z_EXTRA={'Mula de carga':{n:'Mula de carga',vida:12,atq:0,img:'z-mula.jpg'}};
function zom(n,noche){const c0=typeof n==='string'?(ZOMBIS.find(z=>z.n===n)||Z_EXTRA[n]):n,c=ZMOD[c0.n]?Object.assign({},c0,ZMOD[c0.n]):c0,m=Math.round(c.vida*(noche&&!c.jefe?1+T.nocheHp:1));
 return {id:'z'+(++zid),n:c.n,nom:c.en?D(c.n,c.en):null,img:c.img||ARTE[c.n],hp:m,max:m,atq:c.atq+(noche&&c.atq?T.nocheAtq:0),prov:0,quema:0,supr:0,anom:c.anom||0,jefe:c.jefe||0,elite:c.elite||0,x:kz(c).x||(Array.isArray(c.x)?c.x:null)}}
const grupos=(a,noche)=>{const g=[];a=a.slice();while(a.length)g.push(a.splice(0,a.length===4?2:T.grupo).map(n=>zom(n,noche)));return g};
function genOlas(tipo,col,noche){const tier=col<=2?0:col<=4?1:2,toma=k=>Array.from({length:k},()=>elige(Math.random()<.3&&tier?POZO[tier-1]:POZO[tier]));
 if(tipo==='jefe')return [[[jefeZ(noche)],...grupos(['Caminante','Perro infectado','Artillero blindado'],noche)],grupos(['Soldado infectado','Portador','Rezagado'],noche)];
 if(tipo==='elite')return [[[elElite(tier,noche)],...grupos(toma(2),noche)],grupos(toma(2),noche)];
 const tot=(tipo==='emb'?T.zBase-1:T.zBase)+col+(ecl(1)?1:0),k1=Math.ceil(tot*.6);return [grupos(toma(k1),noche),grupos(toma(tot-k1),noche)]}
function prepararPelea(n,tipo,noche){const van=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0);van.forEach(q=>cta('cf',q.cl));cta('pt',tipo);
 hePre();
 C={nodo:n.id,tipo,noche,col:n.c,olas:genOlas(tipo,n.c,noche),ola:1,grupos:[],orden:van.map(s=>s.id),ronda:0,mando:0,muni:0,mazo:baraja(P.mazo.slice()),mano:[],desc:[],mesa:[],cola:[],heroCob:0,sel:null,msg:'',dice:null,caidos:[],rac:0,suero:0,swap:null,swapO:null,form:armarForm(van),movio:false,mov:false};C.olas.flat(2).forEach(z=>cta('zv',z.n));
 C.grupos=C.olas[0];const todos=C.grupos.flat(),k=tipo==='emb'?0:Math.max(0,P.binos-(noche?1:0));
 C.inf=baraja(todos.slice()).slice(0,k).map(z=>z.id);if(T.expPaga&&tipo!=='emb')todos.forEach(z=>{if(P.ident&&P.ident[z.n]&&!C.inf.includes(z.id))C.inf.push(z.id)});
 if(tipo==='rescate'&&P.plantel.filter(s=>!s.caido).length<T.reserva)C.resc=recluta(PESO_RESCATE);
 if(tipo==='jefe')son(()=>sonarMus('jefe'));C.presenta=tipo==='jefe';
 C.todos=todos.concat(C.olas.slice(1).flat(2)).map(z=>z.n);
 if(tipo==='emb'){fase='pelea';return empezar()}
 fase='informe';pintar()}
const vivos=()=>C.grupos.flat().filter(z=>z.hp>0),grupoDe=z=>C.grupos.find(g=>g.includes(z)),zPorId=id=>C.grupos.flat().find(z=>z.id===id);
const enPie=()=>C.mesa.filter(u=>u.s.hp>0);
// tendido = herido de gravedad (en 0, con reloj); enMesa = los que ocupan puesto: los de pie y los tendidos
const tendido=u=>!!u&&u.grave>0&&u.s.hp<=0,enMesa=()=>C.mesa.filter(u=>u.s.hp>0||u.grave>0);
// --- formación ---
const alcanza=u=>u.pos<3||(!u.pancho&&(!CORTO[u.cl]||u.s.pas==='boquilla'));
function armarForm(van){const f={},lib=[0,1,2,3,4],toma=p=>{const i=lib.indexOf(p);if(i<0)return false;lib.splice(i,1);return true};
 for(const s of van)if(s.pto!=null&&toma(s.pto))f[s.id]=s.pto;
 for(const s of van){if(f[s.id]!=null)continue;const q=(ATRAS[s.cl]?[3,4,0,1,2]:[0,1,2,3,4]).find(x=>lib.includes(x));toma(q);f[s.id]=q}
 return f}
// puesto donde cae el que entra: el suyo si está libre; si alguien se lo ganó, el libre más cercano de su fila
function destino(q,tom){const lib=[0,1,2,3,4].filter(p=>!enMesa().some(u=>u.pos===p)&&!(tom&&tom.includes(p)));if(lib.includes(q.dest))return q.dest;
 const f=q.dest<3,peso=p=>((p<3)===f?0:5)+Math.abs(PCOL[p]-PCOL[q.dest]);return lib.sort((a,b)=>peso(a)-peso(b))[0]}
// a quién puede pegarle este zombi. Lista de candidatos: uno = fijo; varios = al azar entre ellos; vacía = te pega a ti
function blancos(z,gi){const k=kz(z),pie=enPie(),vis=pie.filter(u=>!u.oculto),sec=Math.min(gi,2),sen=pie.find(u=>u.cl==='senalero'&&!u.pancho);
 if(z.prov>0&&sen)return [sen];if(!vis.length)return [];
 const fr=vis.filter(u=>u.pos<3),re=vis.filter(u=>u.pos>=3),cerca=c=>{const m=Math.min(...c.map(u=>Math.abs(PCOL[u.pos]-sec)));return c.filter(u=>Math.abs(PCOL[u.pos]-sec)===m)};
 if(k.dist)return vis;
 if(k.infil&&re.length)return cerca(re);
 if(k.brecha&&re.length&&!pie.some(u=>u.pos===sec))return cerca(re);
 return cerca(fr.length?fr:re)}
// lo que va a recibir cada quien si la ronda acabara ahora (sin contar lo que se decide al azar)
// TE REBASAN: de cada agrupación, tus soldados frenan a T.frena zombis por ronda; del siguiente en adelante se cuelan y te pegan a ti.
// Los que jaló la bengala no cuentan: esos van todos por el señalero. fr = cuántos de esta agrupación ya quedaron frenados en este turno.
const seCuela=(z,cs,fr)=>T.frena>0&&cs.length>0&&!(z.prov>0)&&!(C.ronda===1&&amu('eslabon'))&&!C.humoR&&fr>=T.frena+(C.aguanta?1:0)+(cs.length===1&&tiene(cs[0],'muro')?1:0)+(T.puesto&&cs.length===1&&cs[0].pos===1?1:0);
function amenazas(){const m={},cu={},gs=C.grupos.filter(g=>g.some(z=>z.hp>0));let heroe=0,hn=0;
 gs.forEach((g,gi)=>{let fr=0;g.forEach(z=>{if(z.hp<=0||noPega(z))return;const cs=blancos(z,gi),k=kz(z),d0=atqZ(z),cl=seCuela(z,cs,fr);
  if(!cs.length||cl){heroe+=d0;hn++;if(cl)cu[z.id]=1;return}
  if(!(z.prov>0))fr++;
  if(cs.length>1){cs.forEach(u=>(m[u.s.id]=m[u.s.id]||{d:0,n:0,q:0}).q=1);return}
  const u=cs[0],a=m[u.s.id]=m[u.s.id]||{d:0,n:0,q:0};a.n++;a.d+=k.perf?d0:Math.max(0,d0-blindDe(u)-parap(u,z));
  if(z.jefe&&T.jefeDos){const vis=enPie().filter(x=>!x.oculto&&x!==u),f2=vis.filter(x=>x.pos<3),o2=f2.length?f2:vis;if(!o2.length){heroe+=d0;hn++}else if(o2.length===1){const b=m[o2[0].s.id]=m[o2[0].s.id]||{d:0,n:0,q:0};b.n++;b.d+=Math.max(0,d0-blindDe(o2[0]))}else o2.forEach(x=>(m[x.s.id]=m[x.s.id]||{d:0,n:0,q:0}).q=1)}})});
 return {m,heroe:Math.max(0,heroe-C.heroCob),hn,cu}}
function mover(u,p){if(!u||u.s.hp<=0||C.turnoZ||p==null||p===u.pos||p<0||p>4)return false;
 if(C.movio&&!(C.relevo>0)){aviso(D('Ya moviste a alguien esta ronda.','You already moved someone this round.'));return false}
 if(C.mando<1&&!(C.relevo>0)){aviso(D('No te queda Mando.','No Command left.'));return false}
 const v=enMesa().find(x=>x.pos===p&&x!==u),a=u.pos;if(C.relevo>0)C.relevo--;else{C.mando--;C.movio=true}C.mov=false;u.pos=p;if(v)v.pos=a;C.sel=null;son(sDesliz);sacosZap();
 aviso(v?D(`${corto(u.s.nom)} y ${corto(v.s.nom)} cambian de puesto.`,`${corto(u.s.nom)} and ${corto(v.s.nom)} swap posts.`):D(`${corto(u.s.nom)} pasa al ${PNOM[p][0]}.`,`${corto(u.s.nom)} moves to the ${PNOM[p][1]}.`));return true}
function aviso(t,dice){if(!C)return;if(dice)C.dice=t;else C.msg=t}
// sin munición: el contador se pone rojo y tiembla, tus cartas de munición brillan, suena el percutor en seco y sale el letrero
function faltaMun(n,donde){if(!C)return;aviso(D(`Falta munición: pide ${n}. Juega una carta de munición.`,`Not enough ammo: needs ${n}. Play an ammo card.`));if(turbo)return;C.sinMun=performance.now();sfxS('descolgar',1.25);if(donde)splat(donde,D('SIN MUNICIÓN','NO AMMO'),'txt no');
 setTimeout(()=>{if(C&&performance.now()-C.sinMun<1500)return;raiz.querySelectorAll('.cRec .plc.falta,.cMano.pide').forEach(e=>e.classList.remove('falta','pide'))},1560)}
async function accion(fn){if(ocupado)return;ocupado=true;pvPinta();try{await fn()}catch(e){console.error(e)}finally{ocupado=false;pintar()}}
async function empezar(){const ord=C.orden.map(id=>P.plantel.find(s=>s.id===id));
 ord.forEach(s=>s.pto=C.form[s.id]);
 C.cola=ord.map(s=>({s,cl:s.cl,pos:-1,dest:C.form[s.id],blind:0,fijo:CL[s.cl].fijo||0,oculto:false,usado:false,gran:(CL[s.cl].gran||0)+(s.pas==='bolsa'?1:0),traz:0,cd:0,pancho:false}));
 fase='pelea';if(amu('cartuchos'))C.muni+=10;if(C.tipo==='emb')aviso(D('¡Emboscada! No hubo tiempo de mandar a Hollis.','Ambush! There was no time to send Hollis ahead.'));
 await nuevaRonda()}
async function nuevaRonda(){C.ronda++;C.mando=T.mando;C.heroCob=0;C.sel=null;C.movio=false;C.mov=false;
 if(C.ola<C.olas.length&&(!vivos().length||C.ronda>=T.ola2*C.ola+(amu('reloj')?1:0))){C.ola++;C.grupos=C.grupos.filter(g=>g.some(z=>z.hp>0)).concat(C.olas[C.ola-1]);aviso(D('¡Llega la segunda oleada!','The second wave is here!'));pintar();await banner(D('SEGUNDA OLEADA','SECOND WAVE'),'rojo')}
 C.desc.push(...C.mano);C.mano=[];   // mano nueva cada ronda: así nunca se atora con cartas que no puedes jugar
 const tope=Math.max(1,T.mano-(C.menos||0));C.menos=0;while(C.mano.length<tope){if(!C.mazo.length){if(!C.desc.length)break;C.mazo=baraja(C.desc);C.desc=[]}C.mano.push(C.mazo.pop())}
 if(esH('medico')&&C.ronda>1){const q=enPie().filter(u=>u.s.hp<u.s.hpMax).sort((a,b)=>a.s.hp/a.s.hpMax-b.s.hp/b.s.hpMax)[0];if(q){q.s.hp++;const qi='u'+q.s.id;if(!turbo)setTimeout(()=>splat(qi,'+1','cura'),500)}}
 if(window.CAMP&&window.CAMP.alRonda)window.CAMP.alRonda();llegan(C.grupos);if(C.ronda===1&&FXK())sfxS(C.tipo==='jefe'?'z-hurtador-aparece':'grunido');if(C.ronda===1&&amu('baraja'))robar(2);
 for(let i=0,k=C.ronda===1?T.entra1:1;i<k&&C.cola.length;i++)await entra(C.cola.shift());
 if(C.tipo==='jefe'&&C.ronda>=(ecl(5)?1:2)&&vivos().some(z=>z.jefe)){const c=enPie().filter(u=>!u.pancho);if(c.length){const u=elige(c),[dk,di]=elige(BELIAL_DICE),jz=vivos().find(z=>z.jefe);u.pancho=true;u.oculto=false;aviso(demLinea(dk,di),1);demVoz(jz,dk,di);pintar();onda('u'+u.s.id,'#ff6a4a');splat('u'+u.s.id,'PANCHO','txt');await espera(900)}}
 {const jz=vivos().find(z=>z.jefe);if(jz&&jz.hp<=jz.max/2&&C.mano.length){if(!C.fase2){C.fase2=1;aviso(D('Mammon abre su jaula: ahora también te quita una carta cada ronda.','Mammon opens his cage: now he also takes a card from you each round.'),1);pintar();await espera(turbo?0:1100)}const k=C.mano.splice(rnd(C.mano.length),1)[0];(C.jaula=C.jaula||[]).push(k);if(C.fase2>1)aviso(D(`Mammon se guarda tu ${CARTAS[k].n[0]}.`,`Mammon pockets your ${CARTAS[k].n[1]}.`));C.fase2=2;pintar()}}
 vivos().forEach(z=>P.visto[z.n]=1);
 if(C.presenta){C.presenta=false;const jz=vivos().find(z=>z.jefe);if(jz&&!turbo){aviso(demLinea('pres',0)+' '+demLinea('pres',1),1);demVoz(jz,'pres',0);heLuego('ve',1,1200,10000)}}
 C.turnoZ=false;pintar();if(C.ronda>1)banner(D('TU TURNO','YOUR TURN'),'',1)}
async function entra(u){const d=destino(u);u.pos=d==null?u.dest:d;C.mesa.push(u);son(sDesliz);if(u.s.ras==='camarada')robar(1);if(u.s.ras==='parque')C.muni+=10;pintar();await espera(350);
 if(u.cl==='tirador')u.oculto=true;
 if(u.cl==='zapador'){masB(u,1,'sacos',1);u.sacos=1;if(u.s.pas==='mina')u.mina=1}
 sacosZap();
 if(u.cl==='senalero')await bengala(u)}
const bengC=()=>vivos().filter(z=>!kz(z).err&&!kz(z).mula&&!z.jefe&&!z.elite).sort((a,b)=>b.atq-a.atq).slice(0,T.beng+(amu('armonica')?1:0)),SIN_BENG=()=>D('No hay a quién atraer: a estos la bengala no los jala.','Nobody to lure: the flare does not pull these.');
async function bengala(u){const c=bengC();onda('u'+u.s.id,'#ff4a2e');fxBengala('u'+u.s.id);if(!c.length)return;u.cd=T.bengCd;
 C.grupos.forEach((g,i)=>C.grupos[i]=g.filter(z=>!c.includes(z)));const nuevo=c.slice();c.forEach(z=>{z.prov=1;z.fueProv=1;z.humo=tiene(u,'humo')?1:0});if(vivos().some(z=>kz(z).err))vivos().filter(z=>kz(z).err).forEach(z=>P.reac[z.n]=1);
 for(const z of c)if(kz(z).chill){nuevo.push(zom('Caminante',C.noche));P.reac[z.n]=1;if(FXK())sfxS('z-corneta');aviso(D('¡La Corneta llamó a un refuerzo!','The Bugler called a reinforcement!'))}
 C.grupos.push(nuevo);C.grupos=C.grupos.filter(g=>g.length);aviso(D(`${corto(u.s.nom)} prende la bengala roja: ${c.length} van por él.`,`${corto(u.s.nom)} lights the red flare: ${c.length} go for him.`));son(sVuelta);pintar();await espera(500)}
// los sacos del zapador son para él y para el de al lado: si entra solo, se los pone al primero que quede junto a él
function sacosZap(){for(const u of enPie())if(u.sacos&&!u.pancho){const v=ADY[u.pos].map(p=>enPie().find(x=>x.pos===p&&x!==u)).find(x=>x);if(v&&masB(v,1,'sacos',1)){u.sacos=0;const id='u'+v.s.id;if(!turbo)setTimeout(()=>splat(id,'+1','bloq'),260)}}}
function limpia(){C.grupos=C.grupos.map(g=>g.filter(z=>z.hp>0)).filter(g=>g.length)}
async function golpe(z,d,tipo,perf){if(z.hp<=0)return;const k=kz(z);if(z.marca&&C.quien){d+=3;z.marca=0}if(tipo==='expl'&&amu('anilla'))d+=1;if(tipo==='expl'&&C.quien&&esH('demoliciones'))d+=1;if(T.expPaga&&C.quien&&P.ident&&P.ident[z.n])d+=1;
 if(C.quien){if(tipo==='expl'&&z.quema>0){d+=2;z.quema++;sinergia('avivar',z.id)}if(tipo==='bala'&&!C.area&&z.supr){d+=2;sinergia('fijo',z.id)}if(C.area&&z.prov>0){d+=1;sinergia('juntos',z.id)}}
 if(z.doble&&C.quien)d*=2;if(k.acor&&tipo==='bala'&&!perf){d=Math.max(0,d-k.acor);P.reac[z.n]=1}
 if(z.jefe&&robados()){d=Math.max(0,d-robados());if(!C.nomVisto){C.nomVisto=1;aviso(D(`Mammon se cubre con los nombres que te robó: cada golpe le hace ${robados()} menos. Di sus nombres.`,`Mammon shields himself with the names he stole: every hit deals ${robados()} less. Say their names.`))}}
 if(z.jefe&&T.jefeTope){const tope=Math.ceil(z.max/T.jefeTope);if(d>tope){d=tope;if(!C.topeVisto){C.topeVisto=1;aviso(D(`Mammon aguanta: ningún golpe le quita más de ${tope}.`,`Mammon holds: no single hit takes more than ${tope} from him.`))}}}
 const e0=!turbo&&elId(z.id),c0=e0?centro(e0):null;if(quienK())cta('dn',quienK(),Math.max(0,Math.min(d,z.hp)));z.hp-=d;const mata=z.hp<=0;if(mata)cta('zm',z.n);if(!FXK())son(sGolpe);
 if(!mata){pintar();destello(z.id,tipo==='fuego'?'#ffb060':'#fff')}
 const F=impacto(z,d,tipo,c0,mata);await espera(FXK()?F.stop+(mata?80:C.area?120:190):(mata?110:240));
 if(mata)await muere(z,tipo,F.ang,c0)}
async function muere(z,tipo,ang,c0){const k=kz(z),g=grupoDe(z);if(ang==null)ang=-1.5708;
 if(k.fenix&&tipo==='fuego'&&!z.renacio){z.renacio=1;z.max=Math.round(z.max*1.5);z.hp=z.max;z.atq++;z.quema=0;P.reac[z.n]=1;aviso(D('¡El Tanquista se levanta de las llamas, más fuerte!','The Tanker rises from the flames, stronger!'));if(FXK())sfxS('z-tanquista');pintar();splat(z.id,D('RENACE','RISES'),'txt');onda(z.id,'#ff8a2a');destello(z.id,'#ffb060');await espera(650);return}
 expMuere(z,tipo);if(amu('casquillo')&&Math.random()<.25){C.muni+=10;if(!turbo)setTimeout(()=>splat('muni','+10','bloq'),200)}
 if(k.vol&&tipo==='expl'&&g){const a=zom('Caminante',C.noche),b=zom('Caminante',C.noche);a.hp=a.max=b.hp=b.max=5;g.push(a,b);P.reac[z.n]=1;aviso(D('¡El Portador revienta y salen 2 Caminantes!','The Carrier bursts and 2 Walkers crawl out!'))}
 if(k.suero&&Math.random()<k.suero){C.suero++;P.reac[z.n]=1;expId(z.n);P.inf=Math.max(0,P.inf-1);aviso(D('La Enfermera traía suero: tu infección baja 1.','The Nurse carried serum: your infection drops 1.'))}
 C.rac+=(z.jefe?4:z.elite?2:0)+(kz(z).mula?3:0);
 if(z.jefe){if(FXK()){vozZ('muere',z);fantasma(z,tipo,ang,1);pantalla('#fff',.5,280);if(c0)estrella(c0[0],c0[1],9*medir(),{n:12,ms:440})}C.grupos=[];C.ola=C.olas.length;aviso(D('Mammon cae. Los demás huyen.','Mammon falls. The rest flee.'));tiembla(2.2);pintar();heLuego('gana',1,900,7000);await banner(D('MAMMON CAE','MAMMON FALLS'));return}
 vivos().filter(r=>r.n==='El Remendado'&&r!==z).forEach(r=>{r.hp=Math.min(r.max,r.hp+3);P.reac[r.n]=1});
 if(FXK()){const ult=!vivos().length&&C.ola>=C.olas.length;vozZ('muere',z);if(c0){if(tipo==='fuego')llamas(c0[0],c0[1],8,1,60);else if(tipo!=='expl')tinta(c0[0],c0[1],ang,1)}fantasma(z,tipo,ang,ult);
  if(ult){pantalla('radial-gradient(ellipse at center,transparent 42%,rgba(0,0,0,.7))',1,850);limpia();pintar();return void await espera(430)}}
 limpia();pintar();await espera(200)}
function cobra(u){if(!u.pancho&&u.s.ras==='suertudo'&&Math.random()<.25){const id='u'+u.s.id;if(!turbo)setTimeout(()=>splat(id,D('SUERTE','LUCKY'),'txt'),60);return}C.mando--}
function bonoU(u,z,tp,ver){if(u.pancho)return 0;const s=u.s;let b=0;
 if(T.puesto){const gj=C.grupos.filter(g=>g.some(x=>x.hp>0)).findIndex(g=>g.includes(z));if((u.pos===0||u.pos===2)&&gj>=0&&Math.min(gj,2)===PCOL[u.pos]){b+=1;if(!ver)sinergia('flanco')}if(u.pos>=3&&tp==='bala'&&enPie().some(x=>x.pos===(u.pos===3?0:2))){b+=1;if(!ver)sinergia('apoyo')}}
 if(C.bono3){b+=2;if(!ver){C.bono3=0;C.bonoUso=1}}
 if(tp==='bala'&&esH('francotirador')&&!C.balaR){b+=2;if(!ver)C.balaR=1}
 if(s.ras==='sangre'&&(grupoDe(z)||[]).filter(x=>x.hp>0).length>=3)b+=2;
 if(s.ras==='rematador'&&z.hp<z.max)b+=3;
 if(s.pas==='respira'&&u.quieto)b+=3;
 if(s.pas==='quemarropa'){const gi=C.grupos.filter(g=>g.some(x=>x.hp>0)).findIndex(g=>g.includes(z));if(gi>=0&&Math.min(gi,2)===PCOL[u.pos])b+=2}
 return b}
// ver=1: solo para enseñar el número mientras apuntas; no gasta bonos ni descubre sinergias
const danoA=(u,z,base,tp,ver)=>(dano(u,base,tp)+bonoU(u,z,tp,ver))*(tiene(u,'cazalideres')&&(z.elite||z.jefe)?2:1);
// lo que de verdad le va a quitar un golpe tuyo: las mismas cuentas de golpe(), en el mismo orden y sin tocar nada (area = arma de agrupación)
function prevGolpe(z,d,tipo,perf,area){const k=kz(z);if(z.marca)d+=3;if(tipo==='expl'&&amu('anilla'))d+=1;if(tipo==='expl'&&esH('demoliciones'))d+=1;if(T.expPaga&&P.ident&&P.ident[z.n])d+=1;
 if(tipo==='expl'&&z.quema>0)d+=2;if(tipo==='bala'&&!area&&z.supr)d+=2;if(area&&z.prov>0)d+=1;
 if(z.doble)d*=2;if(k.acor&&tipo==='bala'&&!perf)d=Math.max(0,d-k.acor);if(z.jefe&&robados())d=Math.max(0,d-robados());if(z.jefe&&T.jefeTope)d=Math.min(d,Math.ceil(z.max/T.jefeTope));return d}
// lo que la ficha del soldado dice que pega ahora mismo. d = con lo que trae encima sin importar a quién le tire (trazadoras,
// el +2 de Sánchez, la primera bala de Becker, «respira», el apoyo del de enfrente); b = su arma y su rango, a secas
function danoVer(u){if(u.pancho){const d=dano(u,PANCHO.d,'filo');return {d,b:d}}const cl=CL[u.cl],pist=u.cl==='granadero'&&!(u.gran>0);
 if(cl.area&&!pist)return {d:cl.d+(cl.tipo==='expl'?(amu('anilla')?1:0)+(esH('demoliciones')?1:0):0),b:cl.d};
 const tp=pist?'bala':cl.tipo,base=pist?2:cl.d,b=Math.max(1,base+BONO[u.s.rg]);let d=dano(u,base,tp);
 if(!u.usado){if(T.puesto&&u.pos>=3&&tp==='bala'&&enPie().some(x=>x.pos===(u.pos===3?0:2)))d+=1;if(C.bono3)d+=2;if(tp==='bala'&&esH('francotirador')&&!C.balaR)d+=2;if(u.s.pas==='respira'&&u.quieto)d+=3}
 return {d,b}}
// lo que esta fuente (un soldado de la mesa o una carta tuya de arma) le quitaría a este zombi: d = lo real, ver = lo que dice su ficha o su carta
function prevAtq(src,z){if(!C||!z||z.hp<=0)return null;let d,ver;
 if(src.t==='c'){const k0=C.mano[src.i],c=CARTAS[k0];if(!c)return null;const key=c.base||k0;
  if(key==='garand'){ver=c.d;d=prevGolpe(z,c.d+(amu('mira')?2:0)+(esH('francotirador')&&!C.balaR?2:0),'bala',c.perf)}
  else if(key==='granada'){ver=4;d=prevGolpe(z,4,'expl',0,1)}else if(key==='molotov'){ver=2;d=prevGolpe(z,2,'fuego',0,1)}else return null}
 else{const u=C.mesa[src.i];if(!u||u.s.hp<=0)return null;ver=danoVer(u).d;const cl=u.pancho?PANCHO:CL[u.cl],pist=!u.pancho&&u.cl==='granadero'&&!(u.gran>0);
  if(!u.pancho&&cl.area&&!pist)d=prevGolpe(z,cl.d,cl.tipo,0,1);else{const tp=pist?'bala':cl.tipo;d=prevGolpe(z,danoA(u,z,pist?2:cl.d,tp,1),tp)}}
 return {d,ver,cae:d>=z.hp}}
function dano(u,base,tipo){return Math.max(1,base+BONO[u.s.rg]+(tipo==='filo'?0:u.traz))}
// un soldado ataca: z = el zombi apuntado; repartir = escopetero mitad y mitad
async function atacar(u,z,repartir,gratis){const cl=u.pancho?PANCHO:CL[u.cl];if(!z||z.hp<=0||u.usado||u.s.hp<=0)return false;
 if(!alcanza(u)){aviso(D('Desde atrás su arma no alcanza. Muévelo al frente.','His weapon cannot reach from the rear. Move him to the front.'));return false}
 const gran=!u.pancho&&u.cl==='granadero'&&u.gran>0,pist=!u.pancho&&u.cl==='granadero'&&!gran,mun=pist?10:tiene(u,'rafaga')?10:cl.mun,deG=gratis||u.gratis;
 if(!deG&&C.mando<1){aviso(D('No te queda Mando.','No Command left.'));return false}
 if(C.muni<mun){faltaMun(mun,'u'+u.s.id);return false}
 C.muni-=mun;if(!deG)cobra(u);u.gratis=0;u.usado=true;C.quien=u;cta('ac',quienK());cta('mu',quienK(),mun);const g0=(grupoDe(z)||[]).filter(x=>x.hp>0),g=(!u.pancho&&u.cl==='lanzallamas'&&u.pos>=3)?[z]:g0,yo='u'+u.s.id;
 if(!u.pancho&&cl.area&&!pist){C.area=1;if(gran){if(vecino(u,'lanzallamas')&&!u.torm&&g.some(x=>x.quema>0)){u.torm=1;sinergia('tormenta',yo)}else u.gran--}await fxArea(yo,g,u.cl);for(const x of g){if(cl.supr)x.supr=tiene(u,'cinta')?2:1;if(cl.tipo==='fuego')x.quema=T.quemaR+(tiene(u,'tierra')?1:0);await golpe(x,cl.d,cl.tipo)}
  if(gran&&tiene(u,'metralla')&&g.some(x=>x.hp<=0))for(const x of g)if(x.hp>0)await golpe(x,2,'expl')}
 else if(repartir&&u.cl==='escopetero'&&!u.pancho&&g.length>1){const d=danoA(u,z,cl.d,'bala'),ot=repartir.otro&&repartir.otro.hp>0&&g.includes(repartir.otro)&&repartir.otro!==z?repartir.otro:null;
  if(ot){await fxTiro(yo,[z,ot],'escopeta',SON_CL.escopetero);await golpe(z,Math.ceil(d/2),'bala');if(ot.hp>0)await golpe(ot,Math.floor(d/2),'bala')}
  else{const o=g.slice().sort((a,b)=>a.hp-b.hp);await fxTiro(yo,[o[0],o[1]],'escopeta',SON_CL.escopetero);await golpe(o[0],Math.floor(d/2),'bala');await golpe(o[1],Math.ceil(d/2),'bala')}}
 else{const prov=z.prov>0||!!(z.supr>0&&u.cl==='tirador'&&u.oculto&&vecino(u,'ametrallador')&&(sinergia('cruzado',yo),1)),tp=pist?'bala':cl.tipo;await fxTiro(yo,[z],u.pancho?'filo':pist?'pistola':(PERFIL_CL[u.cl]||(tp==='filo'?'filo':'pistola')),u.pancho?'arma-bayoneta':pist?'arma-colt':SON_CL[u.cl]);await golpe(z,danoA(u,z,pist?2:cl.d,tp),tp);if(u.cl==='senalero'&&tiene(u,'marcar')&&z.hp>0){z.marca=1;pintar()}if(u.cl==='tirador'&&!u.pancho){if(T.limpio&&z.hp<=0&&!z.jefe){const ya=u.oculto;u.oculto=true;sinergia('limpio',yo);if(!ya)aviso(D(`Tiro limpio: ${corto(u.s.nom)} se vuelve a ocultar.`,`Clean shot: ${corto(u.s.nom)} slips back into hiding.`))}
  else if(u.oculto&&!prov){u.oculto=false;aviso(D(`${corto(u.s.nom)} disparó y quedó a la vista.`,`${corto(u.s.nom)} fired and gave away his position.`))}}}
 if(tiene(u,'corredera')&&!u.corr&&g0.some(x=>x.hp<=0)&&vivos().length){u.corr=1;u.usado=false;u.gratis=1;aviso(D(`${corto(u.s.nom)} corre la corredera: dispara otra vez gratis.`,`${corto(u.s.nom)} racks the pump: he fires again for free.`))}
 if(u.cl==='escopetero'&&!u.pancho&&g0.some(x=>x.hp<=0)){const zp=ADY[u.pos].map(q=>enPie().find(x=>x.pos===q&&x.cl==='zapador'&&!x.pancho)).find(x=>x);if(zp){masB(u,1,'trinchera');masB(zp,1,'trinchera');sinergia('trinchera',yo)}}
 if(T.racha>0&&!u.pancho&&u.s.ras==='racha'&&g0.some(x=>x.hp<=0)){const sg=g0.find(x=>x.hp>0);if(sg){C.area=0;if(!turbo)splat(yo,D('EN RACHA','ON A ROLL'),'txt');await golpe(sg,T.racha,'filo')}}
 C.area=0;C.quien=null;C.sel=null;await reviso();return true}
function resguardar(u){if(!u||u.usado||u.s.hp<=0||C.mando<1)return;if(u.acido>0)return aviso(D('El ácido le come la cobertura: primero cúralo.','The acid eats his cover: heal him first.'));cobra(u);u.usado=true;masB(u,T.cub,'cubre');C.sel=null;son(sVuelta);setTimeout(()=>splat('u'+u.s.id,'+'+T.cub,'bloq'),40);aviso(D(`${corto(u.s.nom)} se pone a cubierto.`,`${corto(u.s.nom)} takes cover.`))}
function curar(u,v){if(!u||u.usado||u.pancho||u.cl!=='camillero'||u.s.hp<=0||!v||v===u)return;if(v.s.hp>=v.s.hpMax&&!conEstado(v))return aviso(D(`${corto(v.s.nom)} está entero.`,`${corto(v.s.nom)} is at full health.`));if(C.mando<1)return aviso(D('No te queda Mando.','No Command left.'));const td=alzar(v),lim=limpiaEst(v)||['',''];if(!td&&u.pos>=3&&v.pos<3&&PCOL[u.pos]===PCOL[v.pos]){masB(v,1,'hombro');sinergia('hombro','u'+v.s.id)}cobra(u);u.usado=true;v.s.hp=Math.min(v.s.hpMax,v.s.hp+curaDe(u));C.sel=null;son(sVuelta);setTimeout(()=>splat('u'+v.s.id,'+'+curaDe(u),'cura'),40);aviso(td?D(`${corto(u.s.nom)} levanta a ${corto(v.s.nom)}: vuelve a la pelea con ${v.s.hp}.`,`${corto(u.s.nom)} gets ${corto(v.s.nom)} back up: he rejoins the fight with ${v.s.hp}.`):D(`${corto(u.s.nom)} cura a ${corto(v.s.nom)}.${lim[0]}`,`${corto(u.s.nom)} patches up ${corto(v.s.nom)}.${lim[1]}`))}
function curarH(u){if(!u||u.usado||u.pancho||u.cl!=='camillero'||C.turnoZ)return;if(P.salud>=P.saludMax)return aviso(D('Estás entero.','You are at full health.'));if(C.mando<1)return aviso(D('No te queda Mando.','No Command left.'));
 cobra(u);u.usado=true;P.salud=Math.min(P.saludMax,P.salud+curaDe(u));C.sel=null;son(sVuelta);setTimeout(()=>splat('heroe','+'+curaDe(u),'cura'),40);aviso(D(`${corto(u.s.nom)} te cura.`,`${corto(u.s.nom)} patches you up.`))}
const TXT_HEROE=()=>D(`Eres el líder: no ocupas puesto, pero estás en la mesa. <b>De cada agrupación, tus soldados frenan a ${T.frena} zombis</b>; del tercero en adelante se cuelan y te pegan a ti. Los que jaló la bengala no cuentan. El número rojo sobre tu ficha es lo que vas a recibir. <b>Sacos de arena</b> te cubre, y el Botiquín y el Camillero te curan. Si caes, se acaba la campaña.`,`You are the leader: you take no post, but you are on the table. <b>Your soldiers hold ${T.frena} zombies of each cluster</b>; from the third on they slip past and hit you. Those lured by the flare do not count. The red number on your token is what you are about to take. <b>Sandbags</b> cover you; the Medkit and the Stretcher bearer heal you. If you fall, the campaign ends.`);
function nombrar(u){if(!u||!u.pancho||C.mando<1)return;C.mando--;u.pancho=false;heLuego('nombre',.65,900);if(u.cl==='tirador')u.oculto=false;son(sVuelta);setTimeout(()=>{onda('u'+u.s.id,'#8cff6e');splat('u'+u.s.id,corto(u.s.nom).toUpperCase()+'!','txt')},40);aviso(D(`«¡${u.s.nom}!» Levanta la cabeza. Se acuerda de quién es.`,`“${u.s.nom}!” He lifts his head. He remembers who he is.`))}
function robar(n){for(let i=0;i<n;i++){if(!C.mazo.length){if(!C.desc.length)break;C.mazo=baraja(C.desc);C.desc=[]}C.mano.push(C.mazo.pop())}}
async function jugarCarta(i,obj){const k0=C.mano[i],c=CARTAS[k0];if(!c)return;const key=c.base||k0;
 if(obj&&obj.u&&tendido(obj.u)&&key!=='botiquin')return aviso(D('Está herido de gravedad: primero hay que levantarlo.','He is gravely wounded: get him back up first.'));
 const gasta=dest=>{vuela(i,dest);C.mano.splice(i,1);if(c.gasta){const j=P.mazo.indexOf(k0);if(j>=0)P.mazo.splice(j,1)}else C.desc.push(k0);C.sel=null;
  cta('cj',key);if(c.masMun)C.muni+=c.masMun;if(c.cob)C.heroCob+=c.cob;if(c.rob)robar(c.rob);
  if(esH('fusilero')){C.cj=(C.cj||0)+1;if(C.cj%3===0){C.bono3=1;if(!turbo)setTimeout(()=>splat('heroe','+2','txt'),300)}}};
 if(c.m&&C.mando<c.m)return aviso(D(`Pide ${c.m} de Mando.`,`Needs ${c.m} Command.`));
 if(obj&&obj.u&&obj.u.acido>0&&(key==='trazadora'||key==='bayoneta'||key==='alambre'))return aviso(D('Está cubierto de ácido: nada le dura. Primero cúralo.','He is covered in acid: nothing sticks. Heal him first.'));
 if(c.t==='mun'){C.muni+=c.v;gasta('muni');son(sVuelta);setTimeout(()=>anim(elId('muni'),[{transform:'scale(1.22)',filter:'brightness(1.6)'},{transform:'scale(1)',filter:'none'}],{duration:320}),260);return}
 if(key==='garand'){const z=obj&&obj.z;if(!z)return;if(C.muni<c.mun)return faltaMun(c.mun,'heroe');C.muni-=c.mun;gasta('heroe');const otroZ=c.otro?(grupoDe(z)||[]).filter(x=>x.hp>0&&x!==z).sort((a,b)=>a.hp-b.hp)[0]:null;await fxTiro('heroe',otroZ?[z,otroZ]:[z],PERFIL_HE[P.heroe||'fusilero'],SON_HE[P.heroe||'fusilero']);C.quien='heroe';await golpe(z,c.d+(amu('mira')?2:0)+(esH('francotirador')&&!C.balaR?(C.balaR=1,2):0),'bala',c.perf);if(c.quema&&z.hp>0){z.quema=T.quemaR;pintar()}if(otroZ&&otroZ.hp>0)await golpe(otroZ,c.otro,'bala',c.perf);C.quien=null;if(z.hp<=0&&!z.jefe)heDice('mata',.4);return void await reviso()}
 if(key==='molotov'||key==='granada'){const z=obj&&obj.z;if(!z)return;C.mando-=c.m;const g=(grupoDe(z)||[]).filter(x=>x.hp>0),tp=key==='granada'?'expl':'fuego';gasta('heroe');await fxArea('heroe',g,key==='granada'?'granadero':'molotov');C.quien='heroe';C.area=1;for(const x of g){if(tp==='fuego')x.quema=T.quemaR;await golpe(x,key==='granada'?4:2,tp)}C.area=0;C.quien=null;return void await reviso()}
 if(key==='humo'){C.humoR=1;gasta('heroe');son(sVuelta);fxHumo();return aviso(D('Humo: esta ronda nadie se te cuela.','Smoke: nobody slips through to you this round.'))}
 if(key==='relevo'){C.relevo=2;gasta('heroe');son(sVuelta);return aviso(D('Relevo: mueve a dos soldados gratis esta ronda.','Relief: move two soldiers for free this round.'))}
 if(key==='alambre'){const u=obj&&obj.u;if(!u)return;C.mando-=c.m;(C.alam=C.alam||{})[u.pos]=1;gasta('u'+u.s.id);son(sVuelta);return aviso(D(`Alambre de púas en el puesto de ${corto(u.s.nom)}.`,`Barbed wire at ${corto(u.s.nom)}'s post.`))}
 if(key==='bayoneta'){const u=obj&&obj.u;if(!u)return;if(u.pos>=3)return aviso(D('La bayoneta es para un soldado del frente.','The bayonet is for a front soldier.'));C.mando-=c.m;u.bayo=1;gasta('u'+u.s.id);son(sVuelta);return aviso(D(`${corto(u.s.nom)} cala la bayoneta.`,`${corto(u.s.nom)} fixes his bayonet.`))}
 if(key==='todos'){const z=obj&&obj.z;if(!z)return;const g=grupoDe(z);C.mando-=c.m;gasta();
  for(const u of enPie())if(!u.usado&&!(u.cl==='camillero'&&!u.pancho)&&alcanza(u)){const v=(g||[]).filter(x=>x.hp>0).sort((a,b)=>a.hp-b.hp)[0]||vivos()[0];if(!v)break;await atacar(u,v,false,true);if(!C||fase!=='pelea')return}
  return}
 if(key==='cubierto'){C.mando-=c.m;enPie().forEach(u=>{if(masB(u,T.cub,'cubierto'))setTimeout(()=>splat('u'+u.s.id,'+'+T.cub,'bloq'),300)});gasta();son(sVuelta);return aviso(D('¡Todos a cubierto!','Everyone takes cover!'))}
 if(key==='aliento'){const u=obj&&obj.u;if(!u||!u.usado)return aviso(D('Elige a un soldado que ya actuó.','Pick a soldier who already acted.'));C.mando-=c.m;u.usado=false;gasta('u'+u.s.id);return}
 if(key==='sacos'){C.heroCob+=3;gasta('heroe');son(sVuelta);setTimeout(()=>splat('heroe','+3','bloq'),300);return}
 if(key==='botiquin'){let id;const cv=c.v||5;if(obj&&obj.h){if(P.salud>=P.saludMax)return aviso(D('Estás entero: guárdalo.','You are at full health: save it.'));P.salud=Math.min(P.saludMax,P.salud+cv);id='heroe'}
   else if(obj&&obj.u){if(obj.u.s.hp>=obj.u.s.hpMax&&!conEstado(obj.u))return aviso(D(`${corto(obj.u.s.nom)} está entero: guárdalo.`,`${corto(obj.u.s.nom)} is at full health: save it.`));const td=alzar(obj.u);limpiaEst(obj.u);obj.u.s.hp=Math.min(obj.u.s.hpMax,obj.u.s.hp+cv);id='u'+obj.u.s.id;if(td)aviso(D(`El botiquín levanta a ${corto(obj.u.s.nom)}: vuelve a la pelea con ${obj.u.s.hp}.`,`The medkit gets ${corto(obj.u.s.nom)} back up: he rejoins the fight with ${obj.u.s.hp}.`))}else return;if(c.inf)P.inf=Math.max(0,P.inf-1);gasta(id);son(sVuelta);setTimeout(()=>splat(id,'+'+cv,'cura'),300);return}
 if(key==='trazadora'){const u=obj&&obj.u;if(!u)return;
   if(u.pancho||!TRAZ[u.cl])return aviso(D('Las trazadoras son para el Tirador, el Escopetero o el Señalero.','Tracers are for the Marksman, the Shotgunner or the Signalman.'));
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
function masB(u,n,k,fijo){if(!u||!n||u.acido>0)return false;u[fijo?'fijo':'blind']+=n;const m=u.pq=u.pq||{b:{},f:{}},o=fijo?m.f:m.b;o[k]=(o[k]||0)+n;return true}
const conEstado=u=>!!u&&(u.sangra>0||u.acido>0);
function limpiaEst(u){if(!conEstado(u))return null;const sg=u.sangra>0,ac=u.acido>0;u.sangra=0;u.acido=0;
 return sg&&ac?[' Le corta la hemorragia y le lava el ácido.',' The bleeding stops and the acid is washed off.']:sg?[' Le corta la hemorragia.',' The bleeding stops.']:[' Le lava el ácido.',' The acid is washed off.']}
function sangrar(u,z){if(!u||u.s.hp<=0||tendido(u))return;u.sangra=T.sangraR;P.stats.sangrados=(P.stats.sangrados||0)+1;if(z)P.reac[z.n]=1;const id='u'+u.s.id;
 if(!turbo)setTimeout(()=>{splat(id,D('SANGRA','BLEEDING'),'txt');onda(id,'#ff3a2a')},420);
 aviso(D(`${corto(u.s.nom)} quedó sangrando: pierde ${T.sangra} al empezar cada turno enemigo, ${T.sangraR} rondas. Cúralo y se corta.`,`${corto(u.s.nom)} is bleeding: he loses ${T.sangra} at the start of each enemy turn, for ${T.sangraR} rounds. Heal him to stop it.`))}
function acidar(u,z){if(!u||u.s.hp<=0||tendido(u))return;const pq=u.pq||{b:{},f:{}},pf=Object.values(pq.f||{}).reduce((a,b)=>a+b,0),q=[],qe=[];
 if(blindDe(u)>0){q.push('el blindaje');qe.push('his armor')}if(u.traz){q.push('las trazadoras');qe.push('his tracers')}if(u.bayo){q.push('la bayoneta');qe.push('his bayonet')}if(u.mina){q.push('la mina');qe.push('his mine')}if(C.alam&&C.alam[u.pos]){q.push('el alambre');qe.push('the wire')}
 u.fijo=Math.max(0,u.fijo-pf);u.blind=0;u.pq={b:{},f:{}};u.traz=0;u.bayo=0;u.mina=0;if(C.alam)delete C.alam[u.pos];
 u.acido=T.acidoR;u.acidoDe=C.ronda;P.stats.acidos=(P.stats.acidos||0)+1;if(z)P.reac[z.n]=1;const id='u'+u.s.id,y=a=>a.length>1?a.slice(0,-1).join(', ')+' y '+a[a.length-1]:a[0],and=a=>a.length>1?a.slice(0,-1).join(', ')+' and '+a[a.length-1]:a[0];
 if(!turbo)setTimeout(()=>{splat(id,D('ÁCIDO','ACID'),'txt');onda(id,'#a8ff3a')},420);
 aviso(D(`¡Ácido! ${corto(u.s.nom)}${q.length?' pierde '+y(q)+' y':''} no aguanta blindaje ni mejoras ${T.acidoR} rondas. Cúralo y se limpia.`,`Acid! ${corto(u.s.nom)}${qe.length?' loses '+and(qe)+' and':''} can hold no armor or upgrades for ${T.acidoR} rounds. Heal him to wash it off.`))}
const estados=u=>u.sangra>0||u.acido>0?`<i class="ests">${u.sangra>0?`<i class="est sg"><u>${u.sangra}</u></i>`:''}${u.acido>0?`<i class="est ac"><u>${u.acido}</u></i>`:''}</i>`:'';
function tumba(u){u.sangra=0;u.acido=0;if(u.pq)u.pq.b={};u.s.hp=0;u.grave=T.graveR;u.graveDe=C.ronda;u.s.graves=(u.s.graves||0)+1;u.usado=true;u.oculto=false;u.blind=0;P.stats.graves=(P.stats.graves||0)+1;cta('gv',u.cl);heLuego('cae',1,450);
 const q=T.graveMax-u.s.graves;aviso(D(`${u.s.nom} cayó herido de gravedad. Tienes ${T.graveR} rondas: cúralo y se levanta, o estabilízalo con 1 de Mando.${q<=0?' Ya no aguanta otra.':''}`,`${u.s.nom} is gravely wounded. You have ${T.graveR} rounds: heal him and he gets up, or stabilize him for 1 Command.${q<=0?' He cannot take another.':''}`))}
function caer(u,tarde){heLuego('pierde',1,650,5000);u.s.hp=0;u.grave=0;u.s.caido=P.mapa.n;C.caidos.push(u.s.nom);legar(u.s);(P.cayeronHoy=P.cayeronHoy||[]).push(u.s.nom);P.stats.bajas++;if(tarde)P.stats.bajasTarde=(P.stats.bajasTarde||0)+1;if(u.pos>=3)P.stats.bajasAtras=(P.stats.bajasAtras||0)+1;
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
const HE_PRI={orden:2,cae:2,pierde:2,gana:2,retira:2,alza:1,nombre:1,mal:1,mata:1,ve:1},DICHO=[];
let heUlt={},heT=0,heA=null,heP=0,heGT=0,heEsp=0;
function heLineas(k){const id=(P&&P.heroe)||'fusilero';
 if(k==='mata'||k==='retira'){let L=[];try{L=((DLG.heroe[id]||{})[k]||[]).filter(l=>!l.txt).slice(0,k==='mata'?4:3)}catch(e){}return L.map((l,i)=>({es:l.es,en:l.en,src:`voz/${id}-${k}-${i+1}.mp3`}))}
 if(k==='ve'){const v=(H.VE_ANOM||{})[id],q=v&&v.hurtador;return q?[{es:q[0],en:q[1],src:`voz/${id}-ve-hurtador.mp3`}]:[]}
 const t=HE_T[id]||{};return ((HE_DICE[id]||{})[k]||[]).map((l,i)=>({es:l[0],en:l[1],tm:t[k+(i+1)],src:t[k+(i+1)]?`voz/camp-${id}.mp3`:null}))}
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
async function reviso(){if(P.fin||!C)return true;limpia();if(!vivos().length&&C.ola>=C.olas.length){await ganar();return true}return false}
async function finRonda(){C.sel=null;C.msg='';C.dice=null;C.turnoZ=true;pintar();if(vivos().length)await banner(D('TURNO ENEMIGO','ENEMY TURN'),'rojo',1);
 for(const z of vivos().filter(z=>z.quema>0)){z.quema--;await golpe(z,T.quema+(amu('mechero')?1:0),'fuego')}
 if(await reviso())return;
 for(const u of enPie().filter(u=>u.sangra>0)){u.sangra--;u.s.hp-=T.sangra;P.stats.sangre=(P.stats.sangre||0)+T.sangra;const id='u'+u.s.id,e=!turbo&&elId(id),c0=e?centro(e):null;
  if(u.s.hp<=0){const gr=puedeGrave(u);if(gr)tumba(u);else{cta('cc',u.pancho?'pancho':u.cl);caer(u)}pintar();if(c0){splat(c0,gr?D('HERIDO','DOWN'):D('MURIÓ','DIED'),'txt');await espera(gr?500:900)}}
  else{pintar();if(c0){splat(c0,'−'+T.sangra,'txt');onda(id,'#ff3a2a');await espera(320)}}}
 const gs=C.grupos.filter(g=>g.some(z=>z.hp>0));let colo=0;
 const conDoble=g=>{const l=g.slice(),j=T.jefeDos&&l.find(z=>z.jefe&&z.hp>0);return j?l.concat([j]):l},otros=z=>{const vis=enPie().filter(u=>!u.oculto&&u!==z.ultObj),fr=vis.filter(u=>u.pos<3);return fr.length?fr:vis};
 for(let gi=0,fr=0;gi<gs.length;gi++,fr=0)for(const z of conDoble(gs[gi])){if(z.hp<=0)continue;const k=kz(z),seg=!!(z.jefe&&z.dioR===C.ronda);
  if(k.mula){z.rondas=(z.rondas||0)+1;if(z.rondas>=3){z.hp=0;P.reac[z.n]=1;aviso(D('La mula de carga se escapa.','The pack mule gets away.'));limpia();pintar()}continue}
  if(k.carga&&z.descansa){z.descansa=0;continue}
  if(k.olf){const o=enPie().find(u=>u.oculto);if(o){P.reac[z.n]=1;if(T.perc+1+rnd(6)>=T.sigilo){o.oculto=false;if(FXK())sfxS('z-perro-ladra');aviso(D(`¡El Perro olfateó a ${corto(o.s.nom)}!`,`The Dog sniffed out ${corto(o.s.nom)}!`));pintar();onda('u'+o.s.id,'#ff5a4a');splat('u'+o.s.id,D('DESCUBIERTO','SPOTTED'),'txt');await espera(600)}}}
  const cs=seg?otros(z):blancos(z,gi),obj=cs.length&&!seCuela(z,cs,fr)?elige(cs):null;if(z.jefe){z.dioR=C.ronda;if(!seg)z.ultObj=obj}
  if(obj&&!(z.prov>0)){fr++;if(T.puesto&&obj.pos===1&&fr>T.frena)sinergia('ancla','u'+obj.s.id)}
  if(!obj&&cs.length){colo++;P.stats.cuelan=(P.stats.cuelan||0)+1;if(amu('foto')&&!C.foto){C.foto=1;C.fotoZ=z.id}aviso(D(`¡Te rebasan! De cada agrupación solo frenan a ${T.frena}: ${colo>1?'se te colaron '+colo:'uno se te coló'}.`,`They break through! Only ${T.frena} of each cluster are held: ${colo>1?colo+' slipped past':'one slipped past'}.`))}
  if(obj&&k.dist)P.reac[z.n]=1;
  if(obj&&obj.pos>=3&&(k.infil||k.brecha)&&!(z.prov>0)&&enPie().some(u=>u.pos<3&&!u.oculto)){P.reac[z.n]=1;aviso(k.infil?D('¡El Paracaidista cae en tu retaguardia!','The Paratrooper drops behind your line!'):D('¡El Corredor se cuela por el hueco del frente!','The Runner slips through the gap in your front!'))}
  let d=atqZ(z);
  const id=obj?'u'+obj.s.id:'heroe';if(obj){if(k.perf)P.reac[z.n]=1;else d=Math.max(0,d-blindDe(obj)-parap(obj,z));if(parap(obj,z))sinergia('parapeto','u'+obj.s.id)}else{const a=Math.min(C.heroCob,d);C.heroCob-=a;d-=a}
  if(obj&&obj.mina&&!obj.pancho){obj.mina=0;aviso(D(`¡La mina de ${corto(obj.s.nom)}!`,`${corto(obj.s.nom)}'s mine!`));await fxMina(z);await golpe(z,5,'expl');if(z.hp<=0)continue}
  if(obj&&C.alam&&C.alam[obj.pos]&&!(C.alamT||{})[obj.pos]){(C.alamT=C.alamT||{})[obj.pos]=1;await golpe(z,3,'filo');if(z.hp<=0)continue}
  z.actuo=1;const ga=dirDe(z.id,id);vozZ('ataca',z);await embiste(z.id,id);if(k.carga){z.descansa=1;P.reac[z.n]=1}if(k.embos){C.menos=(C.menos||0)+1;P.reac[z.n]=1}if(obj&&obj.bayo&&!obj.pancho)await golpe(z,1,'filo');const e0=!turbo&&elId(id),c0=e0?centro(e0):null;if(!FXK())son(sGolpe);
  if(obj){if(obj.s.hp-d<=0){const m=enPie().find(x=>tiene(x,'morfina')&&!x.morf);if(m){m.morf=1;d=obj.s.hp-1;aviso(D(`${corto(m.s.nom)} le pone morfina a ${corto(obj.s.nom)}: aguanta con 1.`,`${corto(m.s.nom)} gives ${corto(obj.s.nom)} morphine: he holds at 1.`))}else if(amu('rosario')&&!C.rosario){C.rosario=1;d=obj.s.hp-1;aviso(D(`El rosario aguanta a ${corto(obj.s.nom)} con 1.`,`The rosary holds ${corto(obj.s.nom)} at 1.`))}}
   cta('zd',z.n,d);obj.s.hp-=d;const gr=obj.s.hp<=0&&puedeGrave(obj),cae=obj.s.hp<=0&&!gr;if(cae){cta('zk',z.n);cta('cc',obj.pancho?'pancho':obj.cl)}
   if(gr)tumba(obj);if(cae)caer(obj);if(!gr&&!cae){if(k.sangra&&T.sangraR>0&&d>0)sangrar(obj,z);if(k.acido&&T.acidoR>0)acidar(obj,z)}
   const gf=cae?clonar(id):null;pintar();await fxHerida(id,c0,ga,d,cae,false,gf);if(gr&&!turbo){onda(id,'#ff5a3a');splat(id,D('HERIDO','DOWN'),'txt');await espera(500)}}
  else{if(C.fotoZ===z.id){d=0;C.fotoZ=null;aviso(D('La foto doblada te cubre de ese golpe.','The folded photo shields you from that hit.'))}cta('zh',z.n,d);P.salud-=d;if(d>0&&P.salud>0&&P.salud<=Math.ceil(P.saludMax/3)&&!C.malDicho){C.malDicho=1;heLuego('mal',1,500)}P.stats.heridas=(P.stats.heridas||0)+d;pintar();await fxHerida(id,c0,ga,d,false,true);if(P.salud<=0){P.salud=0;return acabar('caiste')}}}
 for(const z of vivos())if(kz(z).medico){const h=(grupoDe(z)||[]).filter(x=>x.hp>0&&x.hp<x.max).sort((a,b)=>a.hp/a.max-b.hp/b.max)[0];if(h){h.hp=Math.min(h.max,h.hp+kz(z).medico);P.reac[z.n]=1;if(!turbo)splat(h.id,'+'+kz(z).medico,'cura')}}
 if(await reviso())return;
 for(const u of C.mesa.filter(tendido)){if(u.graveDe===C.ronda)continue;u.grave--;if(u.grave<=0){const e=!turbo&&elId('u'+u.s.id),c0=e?centro(e):null;caer(u,true);pintar();if(c0){splat(c0,D('MURIÓ','DIED'),'txt');await espera(900)}}}
 C.humoR=0;C.relevo=0;C.alamT={};C.aguanta=0;C.balaR=0;vivos().forEach(z=>{if(z.prov>0)z.prov--;z.supr=0;z.doble=0});C.mesa=enMesa();C.mesa.forEach(u=>{u.quieto=!u.usado;u.blind=0;if(u.pq)u.pq.b={};if(u.acido>0&&u.acidoDe!==C.ronda)u.acido--;u.usado=tendido(u);u.corr=0;u.gratis=0;if(u.cd>0)u.cd--});
 await nuevaRonda()}
async function ganar(){const n=nodo(C.nodo),salv=salvaTendidos();P.stats.peleas++;C.todos.forEach(n=>P.visto[n]=1);
 const nuevos=[];P.van.map(id=>P.plantel.find(s=>s.id===id)).forEach(s=>{if(s&&!s.caido){s.pel++;veterania(s,nuevos)}});
 C.rac+=(C.tipo==='emb'?1:T.racGana)+(amu('oro')?1:0);P.rac+=C.rac;llegar(n);if(amu('brazalete'))vivosP().forEach(s=>s.hp=Math.min(s.hpMax,s.hp+1));if(C.tipo==='elite')soltarAmu();
 const R={rac:C.rac,caidos:C.caidos,suero:C.suero,tipo:C.tipo,nuevos,salv};
 if(C.tipo!=='jefe')R.botin=armarBotin(C.tipo);
 if(C.tipo==='rescate'&&P.plantel.filter(s=>!s.caido).length<T.reserva){const r=C.resc||recluta(PESO_RESCATE),s=sold(r.nom,r.cl,r.rg);P.plantel.push(s);R.recluta=s;
  if(P.van.filter(id=>vivosP().some(q=>q.id===id)).length<T.salidaMax){P.van.push(s.id);R.recVa=1}sfxS('medalla')}
 if(C.tipo==='jefe'){R.vuelven=P.plantel.filter(s=>s.caido===P.mapa.n);R.vuelven.forEach(s=>{s.caido=0;s.hp=1});C=null;P.premio=R;return acabar('mapa1')}
 C=null;P.premio=R;fase='premio';guardar()}
// BOTÍN: tras cada pelea eliges 1 de 3: una carta nueva, una mejora para una carta de tu baraja, o provisiones (raciones o vendas)
function armarBotin(tipo){const b=[],mejs=k=>Object.keys(MEJ).filter(m=>MEJ[m].c===CAT(CARTAS[k]));
 const k=elige(PREMIOS);b.push({t:'carta',k:tipo==='elite'?k+'+'+elige(mejs(k)):k});
 const cand=[];P.mazo.forEach((k,i)=>{if(!CARTAS[k].mej)mejs(k).forEach(m=>cand.push([i,m]))});
 if(cand.length){const [i,m]=elige(cand);b.push({t:'mejora',i,m})}else b.push({t:'carta',k:elige(PREMIOS.filter(x=>x!==k))});
 b.push(Math.random()<.5?{t:'rac',v:3}:{t:'vendas'});return b}
function tomarBotin(j){const R=P.premio,o=R&&R.botin&&R.botin[j];if(!o)return;
 if(o.t==='carta')P.mazo.push(o.k);else if(o.t==='mejora')P.mazo[o.i]=P.mazo[o.i]+'+'+o.m;else if(o.t==='rac')P.rac+=o.v;
 else{P.salud=Math.min(P.saludMax,P.salud+3);vivosP().forEach(s=>s.hp=Math.min(s.hpMax,s.hp+2))}
 R.botin=null;R.tomo=o.t;son(sVuelta);guardar();pintar()}
function opBotin(o,j){let t,n,x,img;
 if(o.t==='carta'){const c=CARTAS[o.k];t=D('CARTA NUEVA','NEW CARD');n=D(...c.n);x=D(...c.x);img=c.img}
 else if(o.t==='mejora'){const c=CARTAS[P.mazo[o.i]],M=MEJ[o.m];t=D('MEJORA','UPGRADE');n=D(...c.n)+' → '+D(...M.n);x=D(...M.x);img=c.img}
 else if(o.t==='rac'){t=D('PROVISIONES','SUPPLIES');n=D(`+${o.v} raciones`,`+${o.v} rations`);x=D('Latas para el camino.','Tins for the road.');img='e-lanzamiento.jpg'}
 else{t=D('VENDAS','BANDAGES');n=D('Curar al pelotón','Patch up the platoon');x=D('Tú recuperas 3 de salud y cada soldado 2.','You recover 3 health and each soldier 2.');img='e-socorro.jpg'}
 return `<button class="opB" data-a="botin" data-i="${j}"><i style="background-image:url(${img})"></i><small>${t}</small><b>${n}</b><span>${x}</span></button>`}
// lo que toca decidir en la pantalla de victoria, de una cosa en una; vacío = ya puedes seguir
function pasoPremio(R){
 if(R.recluta&&!R.recOk){const s=P.plantel.find(q=>q.id===R.recluta.id)||R.recluta,cl=CL[s.cl],van=P.van.map(id=>P.plantel.find(q=>q.id===id)).filter(q=>q&&!q.caido&&q.hp>0&&q.id!==s.id);
  // con la salida completa tú decides: alguien regresa a la puerta y el rescatado toma su lugar, o el rescatado espera allá
  return `<div class="cRescP">${fichaSold(s,'va',{a:'nada'})}<div><p><b>${D('RESCATADO.','RESCUED.')}</b> ${D('Lo sacaste vivo:','You got him out alive:')} <b>${esc(s.nom)}</b>, ${D(...cl.n)}.</p><p class="chi">${D(...cl.x)}</p><p>${R.recVa?D('Toma un arma de los caídos y <b>marcha contigo desde ahora</b>.','He picks up a weapon and <b>marches with you from now on</b>.'):D(`Tu salida va completa. <b>Toca a quien regresa a la puerta</b> y ${esc(corto(s.nom))} toma su lugar, o déjalo esperando allá.`,`Your sortie is full. <b>Tap who goes back to the door</b> and ${esc(corto(s.nom))} takes his place, or let him wait there.`)}</p></div></div>`+
   (R.recVa?`<div class="ops"><button class="rojo" data-a="recok">${D('BIENVENIDO','WELCOME')}</button></div>`:`<div class="cRescV">${van.map(q=>fichaSold(q,'',{a:'reccambia'})).join('')}</div><div class="ops"><button class="chico" data-a="recok">${D('QUE ESPERE EN LA PUERTA','LET HIM WAIT AT THE DOOR')}</button></div>`)}
 if(R.botin)return `<p>${D('<b>Botín.</b> Elige una cosa:','<b>Loot.</b> Pick one:')}</p><div class="bot3">${R.botin.map(opBotin).join('')}</div>`;
 if(P.asc&&P.asc.length){const s=P.plantel.find(x=>x.id===P.asc[0]);if(!s||s.caido||s.pas){P.asc.shift();return pasoPremio(R)}
  return `<p><b>${D('Ascenso.','Promotion.')}</b> ${esc(s.nom)}, ${D(...CL[s.cl].n)}, ${D('ya es veterano. Elige su pasiva:','is a veteran now. Pick his passive:')}</p><div class="bot3">${PASIVAS_C[s.cl].map((o,j)=>`<button class="opB" data-a="asc" data-i="${j}"><i style="background-image:url(${CL[s.cl].img})"></i><small>${D('PASIVA','PASSIVE')}</small><b>${D(...o[1])}</b><span>${D(...o[2])}</span></button>`).join('')}</div>`}
 return ''}
function tomarCarta(k){if(k)P.mazo.push(k);if(modal&&modal.cartas){modal=null}else if(P.premio)P.premio.cartas=null;son(sVuelta);guardar();pintar()}

// ---------- pantalla ----------
const css=document.createElement('style');
css.textContent=`
#mBeta{position:relative;border-color:#5bd43f;color:#d9f5cf}
#mBeta small{position:absolute;right:8px;top:-8px;font:400 9px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.18em;background:#5bd43f;color:#0b1408;padding:2px 6px 1px;border-radius:2px}
#camp{position:fixed;inset:0;z-index:5000;display:none;flex-direction:column;background:#0c0f09 url(fondo.jpg) center/cover;color:#EDE3CF;font-family:'Source Sans 3',sans-serif;font-size:calc(var(--u,10)*1px);user-select:none;-webkit-user-select:none;overflow:hidden;overflow:clip;touch-action:none}
#camp::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,10,6,.8),rgba(6,8,5,.58) 45%,rgba(6,8,5,.84));pointer-events:none}
#camp.pelea::before{background:radial-gradient(ellipse 70% 62% at 50% 44%,rgba(255,226,160,.10),rgba(8,8,5,.5) 62%,rgba(4,4,3,.9))}
#camp.on{display:flex}.cTop,.cCuerpo,.cPie,.cInf,.cTab{position:relative}
#cFx{position:fixed;inset:0;z-index:5150;pointer-events:none;overflow:hidden;font-size:calc(var(--u,10)*1px);color:#EDE3CF}
#cVoz{position:fixed;inset:0;z-index:5160;pointer-events:none;overflow:hidden;font-size:calc(var(--u,10)*1px);color:#EDE3CF}
#camp .st,#camp button,#camp h3,#camp .cch,#camp .ft b,#camp .gl,#camp .plc,#camp .bd,#cFx .bd,#cFx .ft b{font-family:'Allerta Stencil',Oswald,sans-serif;letter-spacing:.12em}
#camp button{font-size:1.15em;min-height:3.6em;padding:0 1.1em;background:rgba(20,22,14,.92);color:#EDE3CF;border:1px solid #6b5a40;cursor:pointer}
#camp button.rojo{background:#5a1a12;border-color:#d23a26;color:#fff}#camp button.verde{background:#1d3a14;border-color:#5bd43f}#camp button:disabled{opacity:.4}
#camp button.chico{min-height:3em;font-size:1em;padding:0 .8em}#camp .cTop button{white-space:nowrap}
.cTop{display:flex;align-items:center;gap:.6em;padding:.5em .8em;flex:none;flex-wrap:nowrap}
.cTop .tit{font:400 1.15em 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;white-space:nowrap}.cTop .tit b{color:#8CFF6E;font-weight:400}
.cTop .sp{flex:1}
#camp .cch{font-size:1.1em;background:rgba(10,12,8,.9);border:1px solid #4a4433;padding:.45em .7em .3em;white-space:nowrap}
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
.bd.vid{right:-.42em}.bd.vid::before{border-radius:0 50% 50% 50%;transform:rotate(45deg) scale(.86);background:radial-gradient(circle at 60% 60%,#ff8a78,#a8160f 58%,#3c0503)}.bd.vid.her{color:#ffb9ad}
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

.ft .vet{position:absolute;left:.35em;top:1.75em;z-index:2;font:normal 400 .62em sans-serif;color:#f2c94c;letter-spacing:.06em;text-shadow:0 0 .25em #000,0 0 .1em #000}
.ft .mk{position:absolute;right:.3em;top:1.9em;z-index:3;font:normal 400 .72em 'Allerta Stencil',Oswald,sans-serif;color:#1a1206;background:#f2c94c;border-radius:.25em;padding:.08em .32em 0}
#camp .ft.u.grv{background-color:#5a1610;background-blend-mode:luminosity;transform:rotate(-6deg) translateY(.5em);box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #c2281a,0 0 0 .44em #0d0a07,0 .5em .8em rgba(0,0,0,.7);animation:cGrv 1.5s ease-in-out infinite}
#camp .ft.u.grv.sel{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .36em #ffd23a,0 0 0 .5em #0d0a07,0 0 1.4em rgba(255,210,58,.8);animation:none}
@keyframes cGrv{50%{box-shadow:0 0 0 .12em #0d0a07,0 0 0 .32em #ff5a3a,0 0 0 .44em #0d0a07,0 0 1.3em rgba(255,70,40,.9)}}
#camp .bd.rel{left:-.42em;color:#9c1309;text-shadow:none}#camp .bd.rel::before{background:radial-gradient(circle at 35% 30%,#fff,#e4dcc6 55%,#857a5e);box-shadow:0 0 0 .09em #130c05,0 0 0 .2em #ff5a3a,0 .18em .28em rgba(0,0,0,.65)}
#camp .ft .gv{position:absolute;right:.3em;top:1.9em;z-index:3;display:flex;gap:.14em}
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
#cPq em,.pqz em{font-style:normal;font-weight:700;color:#8cff6e}#cPq em.pqn,.pqz em.pqn{color:#ff8f7d}#cPq p.pqx,.pqz p.pqx{color:#cdbf9a;font-size:.93em;border-top:.06em solid rgba(226,191,106,.25);padding-top:.3em}
.pqz{margin-top:.7em;padding:.5em .7em;border-radius:.4em;background:rgba(0,0,0,.35);border:.06em solid #6b5a36;font-size:.92em}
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
.bot3{display:flex;gap:.7em;align-items:stretch}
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
.cBar{position:relative;display:flex;align-items:center;justify-content:center;gap:.6em;height:3em;padding:0 9.5em;flex:none;z-index:40}
.cBar .msg{font-size:1.15em;line-height:1.15;text-align:center;text-shadow:0 0 .4em #000,0 0 .3em #000;max-height:2.4em;overflow:hidden}.cBar .msg.dice{color:#ffb38a;font-style:italic}.cBar .msg.rojo{color:#ffb09a}.cBar .msg b{color:#ffd58a}
.cBar button{white-space:nowrap;flex:none}
.cBajo{position:relative;flex:none;height:calc(10em + min(var(--sob,0)*1em,2.5em));margin-top:auto;display:flex;align-items:flex-start;justify-content:space-between;padding:0 1em}
.cH{flex:none;width:9em;display:flex;justify-content:center;align-self:flex-end;padding-bottom:.6em}
.cMano{flex:1;display:flex;justify-content:center;align-items:flex-start;padding-top:.3em;min-width:0}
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
#cAban path{fill:rgba(255,226,122,.17);stroke:#ffe27a;stroke-width:2.4;stroke-dasharray:9 6;stroke-linejoin:round;animation:cDash .8s linear infinite}#cAban path.w2{fill:rgba(255,226,122,.11)}
@keyframes cDash{to{stroke-dashoffset:-30}}
#cAban .placa{fill:rgba(20,13,8,.9);stroke:#ffe27a;stroke-width:1.3}#cAban text{fill:#fff4d8;font:400 14px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;text-anchor:middle}#cAban .tg text{font-size:20px;fill:#ffe9a8}
#cArea .placa{fill:rgba(20,13,8,.88);stroke:#c9a24a;stroke-width:1.2}#cArea text{fill:#fff4d8;font:400 14px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;text-anchor:middle;}
`;
document.head.appendChild(css);
const raiz=document.createElement('div');raiz.id='camp';document.body.appendChild(raiz);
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
const SON_CL={senalero:'arma-colt',tirador:'arma-springfield',escopetero:'arma-escopeta',ametrallador:'arma-browning',granadero:'arma-granada',lanzallamas:'arma-lanzallamas',zapador:'arma-hacha',camillero:'arma-colt'};
const SON_HE={fusilero:'arma-garand',medico:'arma-colt',demoliciones:'arma-escopeta',francotirador:'arma-springfield'},PERFIL_HE={fusilero:'fusil',medico:'pistola',demoliciones:'escopeta',francotirador:'franco'},PERFIL_CL={senalero:'pistola',tirador:'franco',escopetero:'escopeta',zapador:'pala',camillero:'pistola'};
// voces de zombi: nunca dos encimadas (una ráfaga a tres zombis no suena a coro)
let vozUlt=0;
function vozZ(mom,z){if(turbo||!FXK())return;const t=performance.now();if(t-vozUlt<150)return;vozUlt=t;
 try{if(mom==='herido')return void H.sfx('z-herido-'+(1+rnd(4)),null,(z&&(z.jefe||z.elite)?.78:.92)+Math.random()*.16);
  if(z&&z.jefe)return void H.sfx('z-hurtador-'+mom,null,1);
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
async function fxRafaga(de,zs){if(turbo)return;if(!FXK())return void await estalla(de,zs,'bala');if(!elId(de))return;sfxS('arma-browning');let ult=null;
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
const fxArea=(de,zs,q)=>q==='granadero'?fxGranada(de,zs):q==='lanzallamas'?fxLlamas(de,zs):q==='ametrallador'?fxRafaga(de,zs):q==='molotov'?fxMolotov(de,zs):q==='carga'?fxGranada(de,zs,{k:1.35,cls:'car',vuelo:480}):estalla(de,zs,'bala');
async function fxMina(z){const e=!turbo&&elId(z.id);if(!e)return;const c=centro(e),u=medir();if(!FXK()){FXC=[c[0],c[1]+2*u,performance.now()];return}sfxS('arma-granada');await espera(200);boom(c[0],c[1]+2*u,5.5*u,.8);await espera(90)}

const nomZ=z=>z.nom||TR(z.n),pips=(n,max)=>Array.from({length:max},(_,i)=>`<i class="pip ${i<n?'':'g'}"></i>`).join('');
const BINOS={2:['deteriorados','worn'],3:['militares','military'],4:['de precisión','precision'],5:['de élite','elite']};
const RAREZA={E:'bas',D:'bas',C:'com',B:'poc',A:'rar',S:'leg'};
// Las cartas usan el diseño del juego base (frente / frenteEne). El arte de una carta nueva se presta un instante a ARTE y se retira: el juego base queda igual.
function cartaBase(o,img){const tenia=Object.prototype.hasOwnProperty.call(ARTE,o.n),v=ARTE[o.n];if(img)ARTE[o.n]=img;
 try{return frente(o)}catch(e){return ''}finally{if(img){if(tenia)ARTE[o.n]=v;else delete ARTE[o.n]}}}
function objCarta(k){const c=CARTAS[k],b=c.base||k;return {n:D(...c.n),t:c.t==='mun'?'mun':c.t==='arma'?'arma':c.t==='escudo'?'fort':'orden',cura:c.t==='cura',r:c.mej?'rar':c.t==='mun'?'bas':b==='todos'||b==='trazadora'?'poc':'com',v:c.t==='mun'?'+'+c.v:String(c.mun||''),x:D(...c.x),a:'',d:c.d||0,ag:b==='sacos'?3:0,holo:!!c.mej}}
function cartaZ(z){const b=ZOMBIS.find(c=>c.n===z.n)||{},sabe=z.jefe||z.elite||P.reac[z.n];
 try{return frenteEne({n:z.nom||z.n,a:b.a||'',id:b.id||'',r:b.r,img:z.img,vida:z.max,atq:z.atq,med:b.med||0,jefe:z.jefe?'x':0,elite:!!z.elite,x:sabe&&z.x?D(...z.x):D('Todavía no sabes cómo reacciona. Lo anotarás cuando lo veas.','You don\'t know how it reacts yet. You\'ll note it down when you see it.')})}catch(e){return ''}}
function cartaS(s){const cl=CL[s.cl];return cartaBase({n:s.nom,t:'orden',sub:D(...cl.n),r:s.pel>=T.verRango?RAREZA[s.rg]:'bas',x:D(...cl.x),a:'',d:cl.d||0},cl.img)}
function fichaSold(s,cls,extra){const cl=CL[s.cl],ve=s.pel>=T.verRango;
 return `<div class="ft u ${cls||''}" data-a="${extra&&extra.a||'sold'}" data-i="${s.id}" style="background-image:url(${cl.img})"><b>${esc(corto(s.nom))}</b>${estrellas(s)}${heridas(s)}<em>${D(...cl.n)}</em>${extra&&extra.num?`<span class="bd num">${extra.num}</span>`:''}<span class="bd rg">${ve?s.rg:'?'}</span><span class="bd vid ${s.hp<s.hpMax?'her':''}">${s.hp}</span></div>`}
function fichaU(u,i,am){const s=u.s,cl=CL[s.cl],sel=C.sel&&C.sel.t==='u'&&C.sel.i===i,b=blindDe(u),cam=u.cl==='camillero'&&!u.pancho,puede=!u.usado&&C.mando>=1&&!C.turnoZ;
 if(tendido(u))return `<div class="ft u grv ${sel?'sel':''}" data-a="u" data-i="${i}" data-id="u${s.id}" style="background-image:url(${cl.img})"><b>${u.pancho?'Pancho':esc(corto(s.nom))}</b>${heridas(s)}<i class="cin r">${D('HERIDO','DOWN')} · ${u.grave}</i><span class="bd rel">${u.grave}</span><span class="bd vid her">0</span></div>`;
 const v=danoVer(u),d=cam?'+'+curaDe(u):v.d,buf=!cam&&v.d>v.b;
 return `<div class="ft u ${sel?'sel':''} ${puede?'puede':''} ${u.usado?'gris':''} ${u.oculto?'ocu':''}" data-a="u" data-i="${i}" data-id="u${s.id}" style="background-image:url(${cl.img})"><b>${u.pancho?'Pancho':esc(corto(s.nom))}</b>${u.pancho?'':estrellas(s)}${heridas(s)}${estados(u)}${u.mina&&!u.pancho?'<i class="gra">▲</i>':''}${u.pancho?'<i class="csello">PANCHO</i>':u.oculto?`<i class="cin">${D('OCULTO','HIDDEN')}</i>`:''}${!u.pancho&&!alcanza(u)?`<i class="cin g">${D('SIN ALCANCE','NO REACH')}</i>`:''}${u.cl==='granadero'&&!u.pancho&&u.gran?`<i class="gra">${'●'.repeat(u.gran)}</i>`:''}${ame(am)}${b?`<span class="bd esc">${b}</span>`:''}<span class="bd atq ${cam?'cur':''} ${buf?'buf':''}">${d}</span><span class="bd vid ${s.hp<s.hpMax?'her':''}">${s.hp}</span></div>`}
// ---------- EL PORQUÉ (15-dic): tocas a un soldado y a la izquierda sale de dónde viene su daño, su blindaje y sus estados ----------
// Las cuentas del daño son las mismas de danoVer(): la suma de los renglones da el número de su moneda.
function porqueD(u){const L=[],s=u.s,sg=n=>(n>0?'+':'−')+Math.abs(n),rg=()=>s.pel>=T.verRango?D('rango ','rank ')+s.rg:D('su rango','his rank');
 if(u.pancho){L.push([PANCHO.d,D('culatazo','rifle butt')]);if(BONO[s.rg])L.push([sg(BONO[s.rg]),rg()]);return L}
 const cl=CL[u.cl],pist=u.cl==='granadero'&&!(u.gran>0);
 if(cl.area&&!pist){L.push([cl.d,D(...({granadero:['granada','grenade'],lanzallamas:['lanzallamas','flamethrower'],ametrallador:['ráfaga','burst']}[u.cl]||['su arma','his weapon']))]);if(cl.tipo==='expl'){if(amu('anilla'))L.push(['+1',D('la anilla','the pin')]);if(esH('demoliciones'))L.push(['+1',esc(corto(HE().nom))])}return L}
 const tp=pist?'bala':cl.tipo,base=pist?2:cl.d,ARM={senalero:['pistola','pistol'],camillero:['pistola','pistol'],zapador:['pala','shovel'],tirador:['rifle','rifle'],escopetero:['escopeta','shotgun']};L.push([base,pist?D('pistola','pistol'):D(...(ARM[u.cl]||['su arma','his weapon']))]);if(BONO[s.rg])L.push([sg(BONO[s.rg]),rg()]);if(tp!=='filo'&&u.traz)L.push(['+'+u.traz,D('trazadoras','tracers')]);
 const sub=base+BONO[s.rg]+(tp==='filo'?0:u.traz);if(sub<1)L.push(['+'+(1-sub),D('mínimo 1','minimum 1')]);
 if(!u.usado){if(T.puesto&&u.pos>=3&&tp==='bala'&&enPie().some(x=>x.pos===(u.pos===3?0:2)))L.push(['+1',D('por encima del hombro','over the shoulder')]);if(C.bono3)L.push(['+2',esc(corto(HE().nom))+D(': 3 cartas',': 3 cards')]);
  if(tp==='bala'&&esH('francotirador')&&!C.balaR)L.push(['+2',esc(corto(HE().nom))+D(': 1.ª bala de la ronda',': first bullet of the round')]);if(s.pas==='respira'&&u.quieto)L.push(['+3',D('Respira y dispara','Breathe and fire')])}
 return L}
function porqueB(u){const L=[],pq=u.pq||{b:{},f:{}},N={sacos:['sacos de arena','sandbags'],cubre:['resguardado','in cover'],cubierto:['¡A cubierto!','Take cover!'],aguanten:['¡Aguanten!','Hold the line!'],hombro:['mano en el hombro','hand on the shoulder'],trinchera:['trinchera','trench']};
 const pf=Object.values(pq.f||{}).reduce((a,b)=>a+b,0),prop=u.fijo-pf;if(prop>0)L.push(['+'+prop,D('de su clase','from his class')]);
 for(const k in (pq.f||{}))L.push(['+'+pq.f[k],D(...(N[k]||[k,k]))]);for(const k in (pq.b||{}))L.push(['+'+pq.b[k],D(...(N[k]||[k,k]))+D(' (esta ronda)',' (this round)')]);
 if(u.pos===1&&amu('pala'))L.push(['+1',D('la pala (frente centro)','the shovel (front center)')]);return L}
function porque(u,todo){if(!u||!C||tendido(u))return '';const s=u.s,cam=u.cl==='camillero'&&!u.pancho,d=porqueD(u),b=porqueB(u),e=[],c=[],area=!u.pancho&&CL[u.cl].area&&!(u.cl==='granadero'&&!(u.gran>0));
 const junta=L=>L.map((x,i)=>i?`<em${String(x[0])[0]==='−'?' class="pqn"':''}>${x[0]}</em> ${x[1]}`:`${x[0]} ${x[1]}`).join(' · ');
 if(u.oculto)e.push(['oc',D('Oculto: los zombis no lo ven.','Hidden: zombies cannot see him.')]);
 if(u.sangra>0)e.push(['sg',D(`Sangra: −${T.sangra} al empezar el turno enemigo, ${u.sangra===1?'1 ronda':u.sangra+' rondas'}. Cúralo.`,`Bleeding: −${T.sangra} at the start of the enemy turn, ${u.sangra} round${u.sangra===1?'':'s'}. Heal him.`)]);
 if(u.acido>0)e.push(['ac',D(`Ácido: sin blindaje ni mejoras, ${u.acido===1?'1 ronda':u.acido+' rondas'}. Cúralo.`,`Acid: no armor or upgrades, ${u.acido} round${u.acido===1?'':'s'}. Heal him.`)]);
 if(u.mina&&!u.pancho)e.push(['ot',D('Mina: el primero que lo ataque recibe 5.','Mine: the first to attack him takes 5.')]);if(u.bayo&&!u.pancho)e.push(['ot',D('Bayoneta: devuelve 1 a quien le pegue.','Bayonet: deals 1 back to whoever hits him.')]);
 if(C.alam&&C.alam[u.pos])e.push(['ot',D('Alambre: el primero que le pegue a su puesto recibe 3.','Wire: the first to hit his post takes 3.')]);
 if(!u.pancho&&!area&&!cam){if(T.puesto&&(u.pos===0||u.pos===2))c.push(['+1',D('contra la agrupación de su sector (Flanco)','vs the cluster of his sector (Flank)')]);
  if(s.ras==='sangre')c.push(['+2',D('contra agrupaciones de 3 o más (Sangre fría)','vs clusters of 3 or more (Cold blood)')]);if(s.ras==='rematador')c.push(['+3',D('contra zombis heridos (Rematador)','vs wounded zombies (Finisher)')]);
  if(s.pas==='quemarropa')c.push(['+2',D('contra la agrupación de su sector (A quemarropa)','vs the cluster of his sector (Point blank)')]);if(tiene(u,'cazalideres'))c.push(['×2',D('contra élites y jefes (Cazalíderes)','vs elites and bosses (Leader hunter)')])}
 if(!u.pancho&&s.ras==='racha'&&T.racha>0)c.push(['+'+T.racha,D('al siguiente de la agrupación, si mata (En racha)','to the next in the cluster, if he kills (On a roll)')]);
 if(!u.pancho&&u.cl==='tirador'&&T.limpio)c.push(['',D('Si su disparo mata, sigue oculto (Tiro limpio).','If his shot kills, he stays hidden (Clean shot).')]);
 const tot=danoVer(u).d,bt=blindDe(u),hayB=b.length||u.acido>0;
 if(!todo&&d.length<2&&!hayB&&!e.length&&!c.length)return '';
 return `<b class="pqt">${u.pancho?'PANCHO':esc(corto(s.nom)).toUpperCase()} · ${D('POR QUÉ','WHY')}</b>`+
  (cam?`<p><i class="pqm pqc">+${curaDe(u)}</i><span>${CL.camillero.cura} ${D('cura','heals')}${tiene(u,'manos')?' · <em>+2</em> '+D('Manos firmes','Steady hands'):''}</span></p>`:'')+
  `<p><i class="pqm">${tot}</i><span>${junta(d)}</span></p>`+
  (hayB?`<p><i class="pqm pqe">${bt}</i><span>${u.acido>0?D('el ácido se lo come','the acid eats it'):b.map(x=>`<em>${x[0]}</em> ${x[1]}`).join(' · ')}</span></p>`:'')+
  e.map(x=>`<p><i class="pqg pq${x[0]}"></i><span>${x[1]}</span></p>`).join('')+
  (c.length?`<p class="pqx"><span>${c.map(x=>x[0]?`<em>${x[0]}</em> ${x[1]}`:x[1]).join('<br>')}</span></p>`:'')}
// a la izquierda de la formación, encima de la barra de avisos: el mismo hueco que usa el globo del héroe
function huecoIzq(){const e=elId('heroe'),r=e?e.getBoundingClientRect():null;if(!r||!r.width)return null;const u=UU(),izq=Math.max(6,r.left),bq=raiz.querySelector('.cBar'),q=bq?bq.getBoundingClientRect():null,base=q&&q.height?Math.min(r.top,q.top):r.top;
 let tope=innerWidth-6;raiz.querySelectorAll('.pto').forEach(p=>{const z=p.getBoundingClientRect();if(z.width&&z.right>izq+u*4&&z.bottom>base-u*8&&z.top<base)tope=Math.min(tope,z.left)});
 return {u,izq,base,ancho:Math.max(u*9,Math.min(u*22,tope-izq-u*.5))}}
function pqPon(){let g=vz.querySelector('#cPq');const s=C&&fase==='pelea'&&!turbo&&T.porque&&!zoom&&!modal&&!expV&&!C.turnoZ&&C.sel&&C.sel.t==='u'?C.mesa[C.sel.i]:null,h=s?porque(s):'',H0=h?huecoIzq():null;
 if(!h||!H0){if(g)g.classList.remove('on');return}
 if(!g){g=document.createElement('div');g.id='cPq';vz.insertBefore(g,vz.firstChild)}
 g.innerHTML=h;g.style.left=H0.izq+'px';g.style.bottom=(innerHeight-H0.base+H0.u*.5)+'px';g.style.maxWidth=H0.ancho+'px';g.classList.add('on')}
const ame=a=>a&&(a.n||a.q)?`<span class="ame ${a.n&&!a.d&&!a.q?'blo':''}">−${a.n?a.d+(a.q?'+':''):'?'}</span>`:'';
function fichaZ(z,va){va=va===true;return `<div class="ft z ${z.jefe?'jefe':''} ${z.elite?'eli':''} ${z.prov>0?'prov':''} ${z.quema>0?'arde':''} ${va?'cuela':''}" data-a="z" data-id="${z.id}" style="background-image:url(${z.img})"><b>${esc(nomZ(z))}</b>${z.doble?'<i class="mk">×2</i>':z.marca?'<i class="mk">+3</i>':''}${z.jefe&&robados()?`<i class="cin r">${D('NOMBRES','NAMES')} ${robados()}</i>`:''}${z.prov>0?`<i class="cin r">${D('BENGALA','FLARE')}</i>`:va?`<i class="cin t">${D('VA POR TI','ON YOU')}</i>`:''}${z.quema>0?`<i class="cin f">${D('ARDE','BURNS')} ${z.quema}</i>`:''}<span class="bd atq ${z.supr||(z.prov>0&&z.humo)?'baja':''}">${atqZ(z)}</span><span class="bd vid ${z.hp<z.max?'her':''}">${Math.max(0,z.hp)}</span></div>`}
function cartaHTML(k,i,n){const c=CARTAS[k],sel=C.sel&&C.sel.t==='c'&&C.sel.i===i,no=(c.m&&C.mando<c.m)||(c.mun&&C.muni<c.mun),nth=C.mano.slice(0,i).filter(x=>x===k).length,off=i-(n-1)/2;
 return `<div class="ct t-${c.t} ${sel?'sel':''} ${no?'no':''} ${n>5?'muchas':''}" data-a="c" data-i="${i}" data-id="k-${k}-${nth}" style="--r:${(off*3.2).toFixed(1)}deg;--y:${(off*off*.2).toFixed(2)}em;z-index:${sel?30:10+i}">${cartaBase(objCarta(k),c.img)}${c.t==='orden'?`<i class="cm">${c.m}</i>`:''}</div>`}
function barraTop(extra){const atr=P.dia-T.meta;
 return `<div class="cTop"><span class="tit"><b>BETA</b></span><span class="cch">${D('DÍA','DAY')} <b>${Math.min(P.dia,T.dias)}</b>/${T.dias} · ${fecha(Math.min(P.dia,T.dias))}</span><span class="cch ${atr>0?'mal':'ok'}">${atr>0?D(`ATRASADO ${atr} D`,`${atr} D BEHIND`):D('A TIEMPO','ON TIME')}</span><span class="cch">${D('RACIONES','RATIONS')} <b>${P.rac}</b></span><span class="cch">${D('SALUD','HEALTH')} <b>${P.salud}</b>/${P.saludMax}</span><span class="cch">${D('INFEC.','INFEC.')} <b>${P.inf}</b>/${T.infMax}</span><button class="cch amuB" data-a="amus">${D('AMULETOS','AMULETS')} <b>${(P.amu||[]).length}</b>/${T.amuMax}</button><span class="sp"></span>${extra||''}</div>`}
function pBunker(){const h=HE(),espera2=P.plantel.filter(s=>!s.caido),caidos=P.plantel.filter(s=>s.caido);
 const fila=espera2.map(s=>fichaSold(s,'sombra '+(P.van.includes(s.id)?'va':''))).join('')+caidos.map(s=>fichaSold(s,'fuera',{a:'nada'})).join('');
 const toca=P.toca?`<div class="cNota">${D('<b>Alguien toca la puerta.</b> No puede entrar. Por la rendija se ve una sombra con equipo de','<b>Someone knocks at the door.</b> He cannot come in. Through the slot you see a shadow with the gear of a')} <b>${D(...CL[P.toca.cl].n)}</b>. <button class="chico verde" data-a="abre" ${P.rac<T.racRecluta?'disabled':''}>${D(`PASARLE ${T.racRecluta} RACIONES`,`PASS HIM ${T.racRecluta} RATIONS`)}</button> <button class="chico" data-a="noabre">${D('NO ABRIR','LEAVE HIM')}</button></div>`:'';
 return barraTop(`<button class="chico" data-a="cerrar">${D('MENÚ','MENU')}</button>`)+`<div class="cCuerpo"><div class="cHeroe"><div class="ret" data-a="heroeMas" style="background-image:url(${h.img})">${eclLibre()?`<i class="cmb">${D('CAMBIAR','CHANGE')}</i>`:''}<b>${esc(h.nom)}</b></div>
  <p><b>${D(...MANDO_H[P.heroe||'fusilero'].on)}</b> · ${ARMA_H[P.heroe||'fusilero'].n}</p><p>${D('Binoculares','Binoculars')}: <b>${D(...BINOS[P.binos])}</b> (${D('Hollis detecta','Hollis spots')} ${P.binos})</p><p>${D('Baraja','Deck')}: <b>${P.mazo.length}</b> ${D('cartas','cards')} · ${D('Mapa 1: la playa de las placas','Map 1: the beach of tags')}</p>${(colLee().eclMax||0)?`<p><button class="chico" data-a="eclMas" ${eclLibre()?'':'disabled'}>ECLIPSE ${P.ecl||0}/${colLee().eclMax}</button> ${P.ecl?ECL.slice(0,P.ecl).map(e=>D(e[0],e[1])).join(' · '):D('Sin eclipse. Tócalo antes de salir para subirlo.','No eclipse. Tap it before going out to raise it.')}</p>`:''}</div>
  <div class="cPuerta"><h3>${D('LOS QUE ESPERAN EN LA PUERTA','THE ONES WHO WAIT AT THE DOOR')} · ${D('salen','going')} ${P.van.length}/${T.salidaMax}${caidos.length?' · '+D(`Mammon tiene ${caidos.length}`,`Mammon holds ${caidos.length}`):''}</h3><div class="cFila">${fila}</div>
  ${(P.nota||[]).map(n=>`<div class="cNota">${n}</div>`).join('')}${toca}</div></div>
  <div class="cPie"><button class="rojo" data-a="salir" ${vivosP().length?'':'disabled'}>${D('SALIR (−1 DÍA)','GO OUT (−1 DAY)')}</button><button data-a="xpo">${D('EXPEDIENTES','FIELD FILES')} <small>${EXP.filter(e=>etapa(e.n)>=2).length}/${EXP.length}</small></button><button data-a="ayuda">${D('CÓMO SE JUEGA','HOW TO PLAY')}</button><button data-a="tienda">${D('INTENDENTE','QUARTERMASTER')}</button><span class="sp" style="flex:1"></span><button class="chico" data-a="reinicia">${D('EMPEZAR DE NUEVO','START OVER')}</button></div>`}
function pMapa(){const M=P.mapa,xy=n=>[7+n.c*12.3,(n.r+1)/(n.k+1)*100],al=alcanzables(),noche=P.hoy>=diaMax()+P.marcha;
 const lin=M.E.map(e=>{const a=xy(nodo(e[0])),b=xy(nodo(e[1])),h=P.limpios.includes(e[1])&&(e[0]==='ini'||P.limpios.includes(e[0]));return `<line class="${h?'hecho':''} ${e[2]?'atajo':''}" x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}"/>`}).join('');
 const nds=M.N.map(n=>{const p=xy(n),a=al.find(x=>x.n===n),t=NODO[n.t];return `<div class="nd ${n.id===P.pos?'aqui':''} ${a?'alc':''} ${a&&a.atajo?'atajo':''} ${P.limpios.includes(n.id)&&n.id!==P.pos?'limpio':''}" ${a?`data-a="ir" data-id="${n.id}"`:''} style="left:${p[0]}%;top:${p[1]}%;background-image:url(${t[2]})">${a&&a.atajo?`<i>${D('ATAJO','SHORTCUT')}</i>`:''}<b>${D(t[0],t[1])}</b></div>`}).join('');
 const sol=(ecl(5)&&!noche?`<span class="cch noche">${D('ECLIPSE: toda pelea es de noche','ECLIPSE: every fight is at night')}</span>`:'')+(noche?`<span class="cch noche">${D('NOCHE: +1 infección por parada','NIGHT: +1 infection per stop')}</span>`:`<span class="cch">${D('PARADAS DE DÍA','DAYLIGHT STOPS')} <b>${Math.max(0,diaMax()+P.marcha-P.hoy)}</b></span>`);
 return barraTop()+`<div class="cMapa"><svg viewBox="0 0 100 100" preserveAspectRatio="none">${lin}</svg>${nds}</div>
  <div class="cPie">${sol}<span class="cch">${P.rac>0?D('Parada: 1 ración','Stop: 1 ration'):D(`Sin raciones: −${T.hambre} de salud`,`No rations: −${T.hambre} health`)}</span><span style="flex:1"></span>${!P.marcha&&P.hoy>=diaMax()?`<button class="chico" data-a="marcha" ${P.salud<=T.marcha?'disabled':''}>${D(`MARCHA FORZADA (−${T.marcha})`,`FORCED MARCH (−${T.marcha})`)}</button>`:''}<button class="rojo" data-a="regresa">${D('REGRESAR','GO BACK')}</button></div>`}
// la parada de RESCATE, anunciada en el informe: a quién vas a sacar y qué ganas
function cajaResc(){const r=C.resc;if(!r)return `<div class="cResc"><i style="background-image:url(e-prisionero.jpg)"></i><div><h3>${D('RESCATE','RESCUE')}</h3><p>${D('«Hay uno de los nuestros ahí, sargento.» Pero en la puerta ya no cabe nadie más.','“One of ours is in there, Sarge.” But there is no room left at the door.')}</p></div></div>`;
 const hay=P.van.filter(id=>vivosP().some(s=>s.id===id)).length<T.salidaMax;
 return `<div class="cResc"><i style="background-image:url(e-prisionero.jpg)"></i><div><h3>${D('RESCATE','RESCUE')}</h3><p>${D('«Hay uno de los nuestros ahí, sargento.»','“One of ours is in there, Sarge.”')} ${D('Gana la pelea y','Win the fight and')} <b>${esc(r.nom)}</b>, ${D(...CL[r.cl].n)}, ${hay?D('<b>marcha contigo</b> desde ese momento.','<b>marches with you</b> from that moment.'):D('se une al pelotón. Tu salida va completa: <b>tú eliges si toma el lugar de alguien</b> o te espera en la puerta.','joins the platoon. Your sortie is full: <b>you choose whether he takes someone\'s place</b> or waits at the door.')}</p></div></div>`}
function pInforme(){const z1=C.grupos.flat(),det=z1.filter(z=>C.inf.includes(z.id));
 const fz=det.map(z=>P.visto[z.n]||z.jefe||z.elite?`<div class="ft z ${z.jefe?'jefe':''}" data-a="zi" data-id2="${z.id}" style="background-image:url(${z.img})"><b>${esc(nomZ(z))}</b><span class="bd atq">${z.atq}</span><span class="bd vid">${z.hp}</span></div>`:`<div class="ft z sil"><span>???</span></div>`).join('');
 const sabe=det.filter(z=>P.visto[z.n]&&P.reac[z.n]&&z.x).map(z=>`<p><b>${esc(nomZ(z))}:</b> ${D(...z.x)}</p>`).filter((v,i,a)=>a.indexOf(v)===i).join('');
 const fila=[3,0,1,2,4].map(p=>{const id=Object.keys(C.form).find(k=>C.form[k]===p),so=id?P.plantel.find(x=>x.id===+id):null;
   return `<div class="pto ${p>2?'ptR':''}" data-p="${p}" data-l="${p>2?D('ATRÁS','REAR'):''}">${so?fichaSold(so,C.swap===so.id?'sel':'',{a:'frm',num:C.orden.indexOf(so.id)+1}):`<div class="hue" data-a="pto" data-p="${p}"><span>${p>2?D('ATRÁS','REAR'):D('FRENTE','FRONT')}</span></div>`}</div>`}).join('');
 const ent=C.orden.map((id,i)=>`<button class="chico cent ${C.swapO===i?'sel':''}" data-a="ent" data-i="${i}"><b>${i+1}</b> ${esc(corto(P.plantel.find(x=>x.id===id).nom))}</button>`).join('');
 return barraTop()+`<div class="cInf"><div class="iz"><h3>${D('INFORME DE HOLLIS','HOLLIS\'S REPORT')}${C.noche?' · '+D('DE NOCHE','AT NIGHT'):''}</h3>
  <p>${det.length?D(`«Sargento, vi <b>${det.length}</b>. Puede haber más.»`,`“Sarge, I saw <b>${det.length}</b>. There may be more.”`):D('«No se ve nada, sargento. Están ahí, pero no los distingo.»','“Can\'t see a thing, Sarge. They\'re out there, but I can\'t make them out.”')}</p>
  <div class="cFila">${fz}</div>${sabe}${C.tipo==='jefe'?`<p><b>Mammon:</b> ${D(...BELIAL.x)}</p>`:''}${C.tipo==='rescate'?cajaResc():''}</div>
  <div class="de"><h3>${D('FORMACIÓN','FORMATION')}</h3><p>${D('Arrastra a cada soldado al puesto que quieras (o toca uno y luego el puesto). <b>Al frente les pegan primero.</b> Escopeta, lanzallamas y pala solo atacan desde el frente.','Drag each soldier to the post you want (or tap one, then the post). <b>The front gets hit first.</b> Shotgun, flamethrower and shovel only attack from the front.')}</p>
  <div class="cForm">${fila}</div>
  <h3>${D('ORDEN DE ENTRADA','ENTRY ORDER')} <small>${D('entran 2 y luego 1 por ronda · arrástralos para cambiar el orden','2 enter, then 1 per round · drag to reorder')}</small></h3><div class="cEnt">${ent}</div></div></div>
  <div class="cPie"><span style="flex:1"></span><button class="rojo" data-a="pelear">${D('A COMBATIR','FIGHT')}</button></div>`}
function pPelea(){const h=HE(),u=C.sel&&C.sel.t==='u'?C.mesa[C.sel.i]:null,ck=C.sel&&C.sel.t==='c'?CARTAS[C.mano[C.sel.i]]:null;
 const gs=C.grupos.filter(g=>g.some(z=>z.hp>0)).map(g=>g.filter(z=>z.hp>0));
 // si no caben todas las agrupaciones a lo ancho, la fila enemiga se encoge pareja
 const ancho=gs.reduce((a,g)=>a+Math.max(9.6,g.length*6.4+(g.length-1)*.9+1.7+(g.some(z=>z.jefe)?.8:0)),0)+(gs.length-1)*1.2,f=Math.min(1,62/ancho);
 const am=C.turnoZ?{m:{},heroe:0,hn:0,cu:{}}:amenazas();
 // debajo del letrero de cada agrupación va a quién le pega su sector
 const vaPor=(g,i)=>{const cs=blancos(g.every(z=>z.prov>0)?g[0]:{n:'',prov:0},i);return (cs.length===1?(cs[0].pancho?'Pancho':corto(cs[0].s.nom)):cs.length?'?':D('TÚ','YOU')).toUpperCase()+(cs.length&&g.some(z=>am.cu[z.id])?' + '+D('TÚ','YOU'):'')};
 const gz=gs.map((g,i)=>{const t=`${D('AGRUPACIÓN','CLUSTER')} ${i+1}`;return `<div class="grp" data-g="${i}"><span class="gl" data-a="g" data-id2="${g[0].id}" data-t="${t}">${g.length>1||g[0].jefe?t:D('AGR.','CL.')+' '+(i+1)}<i> ▸ ${esc(vaPor(g,i))}</i></span>${g.map(z=>fichaZ(z,!!am.cu[z.id])).join('')}</div>`}).join('');
 // la formación: retaguardia a los lados y más abajo; el que todavía no entra se ve como sombra en su puesto
 const tom=[],fan={};C.cola.forEach((q,i)=>{const d=destino(q,tom);if(d!=null){tom.push(d);fan[d]={q,r:C.ronda+1+i}}});
 const form=[3,0,1,2,4].map(p=>{const i=C.mesa.findIndex(x=>(x.s.hp>0||x.grave>0)&&x.pos===p),g=fan[p];
  return `<div class="pto ${p>2?'ptR':''}" data-p="${p}" data-l="${p>2?D('ATRÁS','REAR'):''}">${i>=0?fichaU(C.mesa[i],i,am.m[C.mesa[i].s.id]):`<div class="hue ${g?'fan':''}" data-a="pto" data-p="${p}"${g?` style="background-image:url(${CL[g.q.cl].img})"`:''}><span>${g?D('RONDA','ROUND')+' '+g.r:p>2?D('ATRÁS','REAR'):D('FRENTE','FRONT')}</span></div>`}</div>`}).join('');
  const libres=enPie().some(x=>!x.usado),listo=!C.turnoZ&&(C.mando<1||!libres),apZ=(u&&!C.mov&&!u.usado&&alcanza(u))||(ck&&ck.obj==='z'),apU=(ck&&(ck.obj==='u'||ck.obj==='a'))||(u&&u.cl==='camillero'&&!u.pancho&&!u.usado),apH=P.salud<P.saludMax&&((ck&&ck.obj==='a')||(u&&u.cl==='camillero'&&!u.pancho&&!u.usado&&!C.mov));
 const sm=!turbo&&C.sinMun&&performance.now()-C.sinMun<1500;
 let bar='';
 if(u&&C.mov)bar=`<span class="msg"><b>${u.pancho?'Pancho':esc(u.s.nom)}</b> · ${D('Toca un puesto vacío o al compañero con quien cambia de lugar.','Tap an empty post or the comrade he swaps with.')}</span><button class="chico" data-a="nomov">${D('CANCELAR','CANCEL')}</button>`;
 else if(u&&tendido(u))bar=`<span class="msg"><b>${esc(u.s.nom)}</b> · ${D(`Herido de gravedad: le ${u.grave===1?'queda 1 ronda':'quedan '+u.grave+' rondas'}. Cúralo y se levanta, o estabilízalo: sale vivo de la pelea.`,`Gravely wounded: ${u.grave} round${u.grave===1?'':'s'} left. Heal him and he gets up, or stabilize him: he leaves the fight alive.`)}</span><button class="chico verde" data-a="estab" ${C.mando<1||C.turnoZ?'disabled':''}>${D('ESTABILIZAR','STABILIZE')} ●</button><button class="chico" data-a="info">?</button>`;
 else if(u){const cl=CL[u.cl];bar=`<span class="msg ${sm?'rojo':''}">${sm?esc(C.msg||'')+'</span><span hidden>':''}<b>${u.pancho?'Pancho':esc(u.s.nom)}</b> · ${u.usado?D('Ya actuó esta ronda.','Already acted this round.'):!alcanza(u)?D('Desde atrás su arma no alcanza: muévelo al frente.','His weapon cannot reach from the rear: move him to the front.'):u.pancho?D('Sin nombre no tiene clase: solo da culatazos.','Nameless, he has no class: he can only club.'):u.cl==='camillero'?D('Toca a un herido, o a ti, para curarlo. O arrastra o toca a un zombi: dispara su pistola.','Tap a wounded comrade, or yourself, to heal. Or drag or tap a zombie: he fires his pistol.'):cl.area&&(u.cl!=='granadero'||u.gran>0)?D('Arrastra o toca una agrupación: le pega a todos.','Drag or tap a cluster: it hits them all.'):(u.cl==='escopetero'&&!u.pancho?D('Arrastra a un zombi: todo a uno. Apunta entre dos de la misma agrupación y reparte mitad y mitad.','Drag to a zombie: all to one. Aim between two of the same cluster to split it half and half.'):D('Arrastra o toca a un zombi para atacar.','Drag or tap a zombie to attack.'))}</span>`+
   (u.pancho?`<button class="chico verde" data-a="nombra">${D('DECIR SU NOMBRE','SAY HIS NAME')} ●</button>`:'')+
   (!u.usado?`<button class="chico" data-a="cubre">${D('RESGUARDAR','TAKE COVER')} ●</button>`:'')+
   (u.cl==='senalero'&&!u.pancho&&!u.usado&&u.cd<=0?`<button class="chico" data-a="beng">${D('BENGALA','FLARE')} ●</button>`:'')+
    `<button class="chico" data-a="mueve" ${C.movio||C.mando<1?'disabled':''}>${D('MOVER','MOVE')} ●</button><button class="chico" data-a="info">?</button>`}
 else if(ck){bar=`<span class="msg ${sm?'rojo':''}">${sm?esc(C.msg||'')+'</span><span hidden>':''}<b>${D(...ck.n)}</b> · ${D(...ck.x)}${ck.obj?' '+(ck.obj==='z'?D('<b>Arrastra o toca a un zombi.</b>','<b>Drag or tap a zombie.</b>'):ck.obj==='u'?D('<b>Toca a un soldado.</b>','<b>Tap a soldier.</b>'):D('<b>Toca a quién curar.</b>','<b>Tap who to heal.</b>')):''}</span>`+(ck.obj?'':`<button class="chico verde" data-a="juega">${D('JUGAR','PLAY')}</button>`)+`<button class="chico" data-a="info">?</button>`}
 else bar=`<span class="msg ${C.dice?'dice':sm?'rojo':''}">${C.dice?'Mammon: «'+C.dice+'»':C.msg||D('Toca a un soldado para darle una orden, o una carta para jugarla.','Tap a soldier to give him an order, or a card to play it.')}</span>`;
 return `<div class="cTab ${apZ?'apZ':''} ${apU?'apU':''} ${apH?'apH':''} ${C.mov?'mv':''}"><button class="chico ret" data-a="retira">${D('RETIRADA','RETREAT')}</button>
  <div class="cZ" style="font-size:${f.toFixed(3)}em">${gz}</div>
  <div class="cMid"><span class="plc ${C.noche?'noche':''}">${D('RONDA','ROUND')} <b>${C.ronda}</b> · ${D('OLEADA','WAVE')} <b>${C.ola}</b>/${C.olas.length}${C.noche?' · '+D('NOCHE','NIGHT'):''}${C.tipo==='rescate'&&C.resc?' · '+D('RESCATE','RESCUE'):''}</span>${(P.amu||[]).length?`<button class="plc amuB" data-a="amus">${D('AMULETOS','AMULETS')} <b>${P.amu.length}</b></button>`:''}<button class="bFin ${listo?'listo':''}" data-a="fin">${D('FIN DE RONDA','END ROUND')}</button></div>
  <div class="cS">${form}</div>
  <div class="cBar">${bar}</div>
  <div class="cBajo"><div class="cH"><div class="ft h" data-a="h" data-id="heroe" style="background-image:url(${h.img})"><b>${D('TÚ','YOU')} · ${esc(h.nom.split(' ').pop())}</b>${C.espec?'':`<i class="esp">★</i>`}${C.heroCob?`<span class="bd esc">${C.heroCob}</span>`:''}${am.hn?`<span class="ame ${am.heroe?'':'blo'}">−${am.heroe}</span>`:''}<span class="bd vid ${P.salud<P.saludMax?'her':''}">${P.salud}</span></div></div>
  <div class="cMano ${sm?'pide':''}">${C.mano.map((k,i)=>cartaHTML(k,i,C.mano.length)).join('')}</div>
  <div class="cRec"><span class="plc" data-id="mando">${D('MANDO','COMMAND')}<br>${pips(C.mando,T.mando)}</span><span class="plc ${sm?'falta':''}" data-id="muni">${D('MUNICIÓN','AMMO')}<b class="${C.muni>0?'':'cero'}">${C.muni}</b></span></div></div></div>`}
function pPremio(){const R=P.premio||{};let x=`<p>${D(`Ganaste. <b>+${R.rac} raciones.</b>`,`You won. <b>+${R.rac} rations.</b>`)}</p>`;const x0=x;
 if(R.salv&&R.salv.length)x+=`<p>${D('Heridos de gravedad que salen con vida','Gravely wounded who made it out')}: <b>${R.salv.map(esc).join(', ')}</b> (${D('con 1 de vida','at 1 health')}).</p>`;
 if(R.caidos&&R.caidos.length)x+=`<p>${D('Cayeron','Fallen')}: <b>${R.caidos.map(esc).join(', ')}</b>. ${D('Mammon tiene sus nombres. Si lo vences, regresan.','Mammon holds their names. Beat him and they return.')}</p>`;
 if(R.recluta)x+=`<p>${D('Lo sacaste vivo.','You got him out alive.')} <b>${esc(R.recluta.nom)}</b>, ${D(...CL[R.recluta.cl].n)}, ${R.recVa?D('marcha contigo.','marches with you.'):D('se une a los que esperan en la puerta.','joins the ones who wait at the door.')}${R.recPor&&P.plantel.find(q=>q.id===R.recPor)?' '+D(`<b>${esc(corto(P.plantel.find(q=>q.id===R.recPor).nom))}</b> regresó a la puerta.`,`<b>${esc(corto(P.plantel.find(q=>q.id===R.recPor).nom))}</b> went back to the door.`):''}</p>`;
 for(const [id,t] of R.nuevos||[]){const s=P.plantel.find(q=>q.id===id);if(!s)continue;
  x+=t==='ras'?`<p>${D(`<b>${esc(corto(s.nom))}</b> ya tiene oficio. Rasgo: <b>${RASGOS[s.ras].n[0]}</b>. ${RASGOS[s.ras].x[0]}`,`<b>${esc(corto(s.nom))}</b> knows the trade now. Trait: <b>${RASGOS[s.ras].n[1]}</b>. ${RASGOS[s.ras].x[1]}`)}</p>`:`<p>${D(`A <b>${esc(corto(s.nom))}</b> ya le dicen <b>«${s.apo[0]}»</b>. +1 de vida máxima.`,`They call <b>${esc(corto(s.nom))}</b> <b>“${s.apo[1]}”</b> now. +1 max health.`)}</p>`}
 const cs=R.cartas?`<p>${D('Elige una carta para tu baraja:','Pick a card for your deck:')}</p><div class="ops">${R.cartas.map(k=>`<button class="chico" data-a="toma" data-id="${k}">${D(...CARTAS[k].n)}</button>`).join('')}<button class="chico" data-a="toma" data-id="">${D('NINGUNA','NONE')}</button></div>`:`<div class="ops"><button class="rojo" data-a="sigue">${D('SEGUIR','CONTINUE')}</button></div>`;
 return barraTop()+`<div class="cModal" style="position:relative;flex:1;background:none"><div class="caja"><h2>${D('VICTORIA','VICTORY')}</h2>${pasoPremio(R)?x0+pasoPremio(R):x+cs}</div></div>`}
function pFin(){const R=P.premio||{},ok=P.fin==='mapa1',atr=P.dia-T.meta;
 const t={mapa1:D('MAPA 1 COMPLETADO','MAP 1 COMPLETE'),caiste:D('CAÍSTE','YOU FELL'),tiempo:D('SE ACABARON LOS 30 DÍAS','THE 30 DAYS ARE OVER'),hambre:D('EL HAMBRE TE ALCANZÓ','HUNGER CAUGHT YOU'),infeccion:D('OLVIDASTE QUIÉN ERES','YOU FORGOT WHO YOU ARE')}[P.fin];
 let x=ok?`<p>${D(`Mammon cayó el <b>día ${P.dia}</b> (meta: día ${T.meta}). ${atr>0?`Vas atrasado ${atr} días.`:'Vas a tiempo.'}`,`Mammon fell on <b>day ${P.dia}</b> (target: day ${T.meta}). ${atr>0?`You are ${atr} days behind.`:'You are on time.'}`)}</p>`+
  (R.vuelven&&R.vuelven.length?`<p>${D('Los nombres vuelven a la lata','The names return to the tin')}: <b>${R.vuelven.map(s=>esc(s.nom)).join(', ')}</b>.</p>`:'')+(P.eclNuevo?`<p>${D(`Se abrió el <b>Eclipse ${P.eclNuevo}: ${ECL[P.eclNuevo-1][0]}</b>. ${ECL[P.eclNuevo-1][2][0]} Lo eliges en el búnker al empezar de nuevo.`,`<b>Eclipse ${P.eclNuevo}: ${ECL[P.eclNuevo-1][1]}</b> is now open. ${ECL[P.eclNuevo-1][2][1]} Pick it in the bunker when you start over.`)}</p>`:'')+`<p>${D('Aquí termina la prueba: el mapa 2, la acería, todavía no existe.','The test ends here: map 2, the steel mill, does not exist yet.')}</p>`
  :`<p>${D(`Llegaste al día ${Math.min(P.dia,T.dias)}.`,`You reached day ${Math.min(P.dia,T.dias)}.`)}</p>`;
 x+=`<p>${D('Peleas ganadas','Fights won')}: <b>${P.stats.peleas}</b> · ${D('Soldados caídos','Soldiers fallen')}: <b>${P.stats.bajas}</b></p>`;
 return `<div class="cModal" style="position:relative;flex:1;background:none"><div class="caja"><h2>${t}</h2>${x}<div class="ops"><button class="rojo" data-a="reinicia2">${D('EMPEZAR DE NUEVO','START OVER')}</button><button data-a="cerrar">${D('MENÚ','MENU')}</button></div></div></div>`}
const AYUDA=()=>D(`<p><b>Tienes 30 días.</b> Cada salida gasta uno. Afuera avanzas por el mapa hasta que decides regresar; al volver te curas, pero el día ya se fue.</p><p><b>En la pelea</b> tienes 3 de Mando por ronda. Toca a un soldado y luego a un zombi para atacar (1 de Mando), o usa RESGUARDAR. Las cartas son tu baraja de líder: munición, órdenes y mejoras.</p><p><b>La formación:</b> 3 al frente y 2 en retaguardia. Cada agrupación le pega al soldado del frente de su sector (1 izquierda, 2 centro, 3 derecha); si falta, al del frente más cercano. A los de atrás solo les pegan si el frente queda vacío o si el zombi sabe llegar. Escopeta, lanzallamas y pala solo atacan desde el frente. MOVER cuesta 1 de Mando, una vez por ronda. El número rojo en cada soldado es lo que va a recibir.</p><p><b>Tú también estás en la mesa:</b> de cada agrupación, tus soldados frenan a ${T.frena} zombis. Del tercero en adelante se cuelan y te pegan a ti: llevan el letrero «VA POR TI». Deja menos de 3 por agrupación, usa la bengala (los que jala no cuentan) o cúbrete con Sacos de arena.</p><p>Los zombis vienen en agrupaciones; granadas, fuego y ráfagas le pegan a la agrupación entera.</p><p><b>Cuidado con las reacciones:</b> hay zombis que castigan la explosión o el fuego. Hollis te dice lo que alcanza a ver antes de cada pelea.</p><p><b>Herido de gravedad:</b> el soldado que llega a 0 no cae: queda tendido ${T.graveR} rondas, sin actuar. Cúralo (Camillero o Botiquín) y se levanta, o estabilízalo con 1 de Mando y sale de la pelea con vida. Cada soldado lo aguanta ${T.graveMax} veces por campaña: las cruces rojas de su ficha. Si nadie llega, o a la siguiente, cae y Mammon se lleva su nombre. Véncelo y regresan.</p><p><b>Estados:</b> la gota roja es <b>sangrado</b> (pierde ${T.sangra} al empezar cada turno enemigo, ${T.sangraR} rondas; lo dejan el Perro y el Corredor) y la verde es <b>ácido</b> (el Gaseado: pierde lo que le pusiste y ${T.acidoR} rondas no tiene blindaje ni mejoras). Curar al soldado quita los dos.</p><p><b>El porqué:</b> toca a un soldado y a la izquierda sale de dónde viene su daño, su blindaje y sus estados.</p>`,
 `<p><b>You have 30 days.</b> Each outing spends one. Outside you advance along the map until you choose to go back; back home you heal, but the day is gone.</p><p><b>In a fight</b> you get 3 Command per round. Tap a soldier and then a zombie to attack (1 Command), or use TAKE COVER. The cards are your leader's deck: ammo, orders and upgrades.</p><p><b>The formation:</b> 3 in front and 2 in the rear. Each cluster hits the front soldier of its sector (1 left, 2 center, 3 right); if he is missing, the nearest one in front. The rear only gets hit if the front is empty or the zombie knows a way in. Shotgun, flamethrower and shovel only attack from the front. MOVE costs 1 Command, once per round. The red number on each soldier is what he is about to take.</p><p><b>You are on the table too:</b> your soldiers hold ${T.frena} zombies of each cluster. From the third on they slip past and hit you: they carry the “ON YOU” tag. Thin clusters below 3, use the flare (lured ones do not count) or cover yourself with Sandbags.</p><p>Zombies come in clusters; grenades, fire and bursts hit the whole cluster.</p><p><b>Mind the reactions:</b> some zombies punish blasts or fire. Hollis tells you what he can see before each fight.</p><p><b>Gravely wounded:</b> a soldier who drops to 0 does not fall: he lies down for ${T.graveR} rounds and cannot act. Heal him (Stretcher bearer or Medkit) and he gets up, or stabilize him for 1 Command and he leaves the fight alive. Each soldier can take this ${T.graveMax} times per campaign: the red crosses on his token. If no one reaches him, or the next time, he falls and Mammon takes his name. Beat him and they return.</p><p><b>Statuses:</b> the red drop is <b>bleeding</b> (he loses ${T.sangra} at the start of each enemy turn, for ${T.sangraR} rounds; the Dog and the Runner cause it) and the green one is <b>acid</b> (the Gassed: he loses what you put on him and for ${T.acidoR} rounds he has no armor or upgrades). Healing the soldier removes both.</p><p><b>The why:</b> tap a soldier and, on the left, you see where his damage, armor and statuses come from.</p>`);
let faseAnt=null;
function pintar(){if(!raiz.classList.contains('on')||!P)return;
 // antes de repintar se anota dónde estaba cada ficha y carta: lo que se mueve se desliza, lo nuevo entra y lo que muere cae
 const vivo=!turbo&&fase==='pelea'&&faseAnt==='pelea',prev=new Map();
 if(vivo)raiz.querySelectorAll('[data-id]').forEach(e=>prev.set(e.dataset.id,{r:e.getBoundingClientRect(),h:e.classList.contains('ft')?e.outerHTML:null}));
 let h=fase==='bunker'?pBunker():fase==='mapa'?pMapa():fase==='informe'?pInforme():fase==='pelea'?pPelea():fase==='premio'?pPremio():pFin();
 if(modal)h+=`<div class="cModal"><div class="caja">${modal.img?`<div class="img" style="background-image:url(${modal.img})"></div>`:''}<h2>${modal.t}</h2><p>${modal.x}</p>${modal.cartas?`<div class="ops">${modal.cartas.map(k=>`<button class="chico" data-a="toma" data-id2="${k}">${D(...CARTAS[k].n)}</button>`).join('')}</div>`:modal.sinOk?'':`<div class="ops"><button class="${modal.no?'':'rojo'}" data-a="okm">${modal.no?D('CANCELAR','CANCEL'):D('SEGUIR','CONTINUE')}</button></div>`}</div></div>`;
 if(expV)h+=pExp();
 if(P.legado&&P.legado.length&&fase!=='pelea'&&!zoom&&!modal)h+=pLegado();
 if(tiendaV&&fase==='bunker')h+=pTienda();
 if(zoom)h+=`<div class="cModal" data-a="okz">${zoom.carta?`<div class="zFila"><div class="zc">${zoom.carta}</div><div class="zTxt">${zoom.x}</div></div>`:`<div class="caja">${zoom.x||zoom}</div>`}</div>`;
 raiz.classList.toggle('pelea',fase==='pelea');raiz.innerHTML=h;raiz.scrollTop=0;medir();if(FXM)regresa();if(expV&&expV.i>=0)xpArma();if(fase==='pelea'){manoReata();manoPon();pvPinta()}else{MH.d=null;MH.q=null;MH.hov=-1}pqPon();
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
const zoomS=s=>({carta:cartaS(s),x:`<h2>${esc(s.nom)}${s.apo?` <small>«${esc(D(...s.apo))}»</small>`:''}</h2><p><b>${D(...CL[s.cl].n)}</b> · ${D('Rango','Rank')} <b>${s.pel>=T.verRango?s.rg:'?'}</b> · ${D('Salud','Health')} <b>${s.hp}/${s.hpMax}</b></p><p>${D(...CL[s.cl].x)}</p>${vetTxt(s)}${T.grave&&s.graves?`<p><b>${D('Heridas de gravedad','Grave wounds')}: ${s.graves} ${D('de','of')} ${T.graveMax}.</b> ${s.graves>=T.graveMax?D('Ya no aguanta otra: la próxima vez que llegue a 0, cae.','He cannot take another: next time he drops to 0, he falls.'):D('Cada cruz roja es una vez que estuvo tendido.','Each red cross is a time he was down.')}</p>`:''}`});
const zoomC=k=>({carta:cartaBase(objCarta(k),CARTAS[k].img),x:`<h2>${D(...CARTAS[k].n)}</h2><p>${D(...TIPO_TXT[CARTAS[k].t])}${CARTAS[k].m!=null&&CARTAS[k].t==='orden'?' · '+CARTAS[k].m+' '+D('de Mando','Command'):''}${CARTAS[k].mun?' · '+CARTAS[k].mun+' '+D('de munición','ammo'):''}</p><p>${D(...CARTAS[k].x)}</p>`});


// ---------- expedientes: una lámina de campo por zombi (14-dic). Se llenan por etapas:
// 0 no visto · 1 visto · 2 abatido (descripción, estatura, dibujo) · 3 reacción vista · 4 identificado (debilidad + sello)
const EXP=[{"k": "caminante", "n": "Caminante", "num": "001", "el": 0, "alto": ["1.81 m", "5 ft 11 in", 597, 2070, 1520], "nt": [[140, 330, 620, "El más común. Lento: arrastra el pie izquierdo.", "The most common. Slow: drags its left foot.", -1.5, "", 2], [140, 560, 600, "Pega poco (2) pero aguanta (8).", "Hits soft (2) but takes a beating (8).", 1, "", 2], [140, 740, 600, "Sin reacción conocida. La bengala sí lo jala.", "No known reaction. The flare does pull it in.", -1, "", 3], [140, 1000, 600, "Lleva la chamarra abotonada. Alguien le enseñó a abotonarla.", "His jacket is buttoned up. Someone taught him to button it.", 1.5, "gris", 2], [140, 1420, 600, "DEBILIDAD: ninguna. Solo son muchos.", "WEAKNESS: none. There are just a lot of them.", -1, "rojo", 4], [140, 1610, 330, "↑ la suela suelta: así se oyen venir", "↑ loose sole: you hear them coming", -3, "", 2]]}, {"k": "rezagado", "n": "Rezagado", "num": "002", "el": 0, "alto": ["0.55 m", "1 ft 10 in", 824, 1530, 1573], "nt": [[140, 330, 1250, "Sin piernas. Se arrastra con los codos, siempre atrás de los demás.", "No legs. Drags itself on its elbows, always behind the rest.", -1, "", 2], [140, 500, 1250, "No va hacia la bengala. Ni la voltea a ver.", "It does not go for the flare. Does not even look at it.", 1, "", 3], [140, 640, 1250, "Débil: 1 de ataque, 3 de salud. Uno solo no es problema.", "Weak: 1 attack, 3 health. One alone is no problem.", -0.5, "", 2], [140, 780, 900, "Nunca viene solo.", "It never comes alone.", -2, "rojo", 4], [830, 1760, 650, "↑ uñas llenas de tierra. Lleva mucho tiempo arrastrándose.", "↑ nails full of dirt. It has been crawling for a long time.", -2, "gris", 2]]}, {"k": "soldado", "n": "Soldado infectado", "num": "003", "el": 0, "alto": ["1.80 m", "5 ft 11 in", 480, 2096, 1573], "nt": [[127, 496, 591, "Firme, como si siguiera de guardia. Trae la correa del fusil, sin fusil.", "Standing straight, as if still on watch. Rifle sling, no rifle.", -1, "", 2], [127, 824, 591, "Aguanta mucho: 12 de salud. Pega 3.", "Tough: 12 health. Hits for 3.", 1, "", 2], [127, 1014, 591, "Sin reacción conocida. Solo hay que pegarle mucho.", "No known reaction. You just have to hit it a lot.", -1, "", 3], [127, 1267, 591, "Tenía cara de muchacho. La mitad que le queda.", "He had a boy's face. The half that is left.", 1.5, "gris", 2], [127, 1468, 591, "Gástale granadas aquí: no explota.", "Spend your grenades here: it does not burst.", -1.5, "rojo", 4], [591, 2154, 845, "↑ el casco con el tiro. No le sirvió.", "↑ helmet with a bullet hole. No use.", -2, "", 2]]}, {"k": "perro", "n": "Perro infectado", "num": "004", "el": 0, "alto": ["0.78 m", "2 ft 7 in", 1066, 1647, 1573], "nt": [[140, 330, 1300, "Pastor alemán. Collar del ejército, correa rota.", "German shepherd. Army collar, broken leash.", -1, "", 2], [140, 480, 1300, "OLFATEA antes de atacar: descubre al oculto la mitad de las veces.", "SNIFFS before attacking: it finds the hidden one half the time.", 0.8, "", 3], [140, 620, 1300, "MUERDE: al que hiere lo deja sangrando. Curarlo lo corta.", "BITES: whoever it wounds is left bleeding. Healing stops it.", -1, "", 3], [140, 830, 1150, "¿De quién era? Nadie lo vino a buscar.", "Whose dog was it? Nobody came looking for it.", 1.2, "gris", 2], [800, 1820, 700, "Frágil: 4 de salud. Mátalo antes de que huela.", "Fragile: 4 health. Kill it before it smells you.", -1.5, "rojo", 4], [640, 2010, 700, "↑ la nariz siempre pegada al suelo", "↑ nose always to the ground", -3, "", 2]]}, {"k": "enfermera", "n": "Enfermera infectada", "num": "005", "el": 0, "alto": ["1.64 m", "5 ft 5 in", 496, 2086, 1531], "nt": [[140, 330, 560, "Sigue cargando el maletín. No lo suelta.", "Still carrying her bag. She will not let go.", -1.5, "", 2], [140, 560, 560, "Casi no pelea: pega 1.", "She barely fights: hits for 1.", 1, "", 2], [140, 700, 540, "A veces trae SUERO en el cinturón: baja la infección.", "Sometimes she carries SERUM on her belt: it lowers infection.", -1, "", 3], [140, 1030, 540, "No le apunten a la cara. Nadie me hizo caso.", "Don't aim for her face. Nobody listened to me.", 1.5, "gris", 2], [140, 1250, 540, "Que caiga primero: puede soltar el suero.", "Drop her first: she may drop the serum.", -1, "rojo", 4], [140, 1395, 470, "↓ medio frasco. ¿Para quién lo guardaba?", "↓ half a vial. Who was she saving it for?", -2, "", 2]]}, {"k": "portador", "n": "Portador", "num": "006", "el": 0, "alto": ["1.88 m", "6 ft 2 in", 539, 2107, 1552], "nt": [[140, 330, 1300, "Hinchado. Se huele desde veinte metros.", "Bloated. You can smell it from twenty yards.", -1, "", 2], [140, 470, 420, "Pega 2, aguanta 9.", "Hits 2, takes 9.", 1, "", 2], [140, 730, 400, "Bala sí. Fuego sí.", "Bullets, yes. Fire, yes.", -1, "", 3], [140, 930, 400, "NADA DE GRANADAS: si revienta por explosión salen dos.", "NO GRENADES: if a blast bursts it, two crawl out.", -2, "rojo", 3], [140, 1300, 400, "↓ dos adentro. Dupree no quiere hablar de esto.", "↓ two inside. Dupree won't talk about it.", -1.5, "gris", 2]]}, {"k": "corredor", "n": "Corredor", "num": "007", "el": 0, "alto": ["1.75 m", "5 ft 9 in", 507, 2049, 1573], "nt": [[127, 333, 1373, "Flaco. Corre con las manos por delante: pega 4 y DESGARRA (deja sangrando).", "Skinny. Runs hands first: hits for 4 and TEARS (leaves you bleeding).", -1, "", 2], [127, 496, 718, "BRECHA: si queda un hueco al frente, se cuela y le pega a los de atrás.", "BREACH: if there is a gap up front, it slips through and hits the rear.", 0.8, "", 3], [127, 1162, 401, "Tapa el hueco y pierde el paso.", "Fill the gap and it loses its way in.", -1.5, "rojo", 4], [127, 1320, 401, "Descalzo. ¿Dónde dejó las botas?", "Barefoot. Where did he leave his boots?", 1.5, "gris", 2], [127, 1531, 444, "↓ la planta del pie, rota por el alambre", "↓ the sole of the foot, torn by the wire", -2, "", 2]]}, {"k": "gaseado", "n": "Gaseado", "num": "008", "el": 0, "alto": ["1.70 m", "5 ft 7 in", 660, 2091, 1600], "nt": [[127, 333, 1373, "La máscara rota, un vidrio estrellado. Tose sin parar.", "Broken mask, one lens shattered. Coughs nonstop.", -1, "", 2], [127, 486, 1373, "A DISTANCIA: escupe el gas a cualquiera de las dos filas.", "RANGED: spits gas at either row.", 0.8, "", 3], [127, 676, 317, "ÁCIDO: deshace el blindaje y lo que le pusiste. Cúralo.", "ACID: eats the armor and what you put on him. Heal him.", -1.5, "", 3], [127, 972, 296, "No ve a los ocultos.", "It can't see hidden ones.", 1, "", 3], [127, 1267, 296, "Se ahoga dentro de su propia máscara.", "Drowning inside its own mask.", 1.2, "gris", 2], [190, 2154, 496, "↑ gotea por dentro", "↑ the lens drips inside", -2, "", 2], [739, 2160, 739, "Precisión: el Tirador lo tumba.", "Precision: one Marksman shot.", -1.5, "rojo", 4]]}, {"k": "artillero", "n": "Artillero blindado", "num": "009", "el": 0, "alto": ["1.85 m", "6 ft 1 in", 486, 2096, 1573], "nt": [[127, 496, 634, "Artillero de bombardero. Chamarra de borrego y chaleco de placas.", "Bomber gunner. Sheepskin jacket and a plated vest.", -1, "", 2], [127, 834, 634, "ACORAZADO: las balas le hacen 2 menos.", "ARMORED: bullets do 2 less.", 1, "", 3], [127, 1014, 634, "Lento. Pega 3, aguanta 7.", "Slow. Hits 3, takes 7.", -1, "", 2], [127, 1236, 634, "¿Cómo se bajó del avión? Nadie quiere adivinar.", "How did he get off the plane? Nobody wants to guess.", 1.2, "gris", 2], [127, 1478, 634, "Explosión, fuego o pala. Balas no.", "Blast, fire or shovel. Not bullets.", -1.5, "rojo", 4], [127, 1626, 612, "↓ placa con la bala aplastada adentro", "↓ plate with the flattened bullet inside", -2, "", 2]]}, {"k": "corneta", "n": "Corneta", "num": "010", "el": 0, "alto": ["1.74 m", "5 ft 9 in", 496, 2096, 1573], "nt": [[127, 333, 1373, "Sigue tocando. La quijada rota; la boca le abre de más.", "Still playing. Broken jaw; the mouth opens too wide.", -1, "", 2], [127, 655, 591, "CHILLÓN: si la bengala lo atrae, llama a otro.", "SCREAMER: if the flare lures it, it calls another.", 1, "", 3], [127, 908, 591, "Pega poquito (1). Aguanta 6.", "Barely hits (1). Takes 6.", -1, "", 2], [127, 1162, 591, "Toca diana. Siempre diana, aunque sea de noche.", "It plays reveille. Always reveille, even at night.", 1.2, "gris", 2], [127, 1415, 591, "No le prendas la bengala cerca: mátalo primero.", "Don't light the flare near it: kill it first.", -1.5, "rojo", 4], [127, 1690, 549, "↓ la boquilla, mordida", "↓ the mouthpiece, bitten", -2, "", 2]]}, {"k": "tanquista", "n": "Tanquista infectado", "num": "011", "el": 0, "alto": ["1.72 m", "5 ft 8 in", 454, 2096, 1542], "nt": [[127, 486, 655, "Casco acolchado y overol quemados. Todavía humea.", "Padded helmet and burned coveralls. Still smoking.", -1, "", 2], [127, 760, 655, "FÉNIX: si muere quemado, se vuelve a levantar. Más fuerte.", "PHOENIX: if it dies burning, it gets back up. Stronger.", 1, "", 3], [127, 1014, 655, "Pega 2, aguanta 11.", "Hits 2, takes 11.", -1, "", 2], [127, 1214, 655, "Salió del tanque. Los otros tres no.", "He got out of the tank. The other three didn't.", 1.2, "gris", 2], [127, 1415, 655, "Nada de fuego. Bala o explosión.", "No fire. Bullets or blasts.", -1.5, "rojo", 4], [158, 2101, 591, "↑ dedos pegados, brasas por dentro", "↑ fused fingers, embers inside", -2, "", 2]]}, {"k": "comando", "n": "Comando infectado", "num": "012", "el": 0, "alto": ["1.20 m", "3 ft 11 in", 729, 2017, 1632], "nt": [[127, 333, 1014, "Gorro de lana, la cara pintada. Siempre agachado, listo para saltar.", "Knit cap, painted face. Always crouched, ready to leap.", -1, "", 2], [127, 528, 1014, "PERFORADOR: los dedos son cuchillas, ignoran el blindaje.", "PIERCER: its fingers are blades; they ignore armor.", 0.8, "", 3], [127, 781, 486, "Pega 4, aguanta 7.", "Hits 4, takes 7.", -1, "", 2], [127, 972, 486, "Respeta la formación: va por el de enfrente.", "It keeps to the formation: it goes for the one in front.", 1, "", 3], [127, 1267, 486, "Agachado mide 1.20. De pie, como uno de nosotros.", "Crouched, under four feet. Standing, as tall as one of us.", 1.2, "gris", 2], [127, 1510, 486, "Mátalo antes de que llegue: los sacos no sirven.", "Kill it before it reaches you: sandbags are useless.", -1.5, "rojo", 4], [137, 2202, 845, "↑ uñas limadas contra algo", "↑ nails filed down on something", -2, "", 2]]}, {"k": "paracaidista", "n": "Paracaidista infectado", "num": "013", "el": 0, "alto": ["1.78 m", "5 ft 10 in", 760, 2017, 1573], "nt": [[127, 333, 1373, "Cayó con el cuello roto. Sigue arrastrando las cuerdas del paracaídas.", "It landed with a broken neck. Still dragging its parachute cords.", -1, "", 2], [127, 496, 1373, "INFILTRACIÓN: cae en la retaguardia y le pega a los de atrás.", "INFILTRATION: it drops behind your line and hits the rear.", 0.8, "", 3], [127, 803, 465, "No ve a los ocultos.", "It can't see hidden ones.", -1, "", 3], [127, 993, 465, "Pega 3, aguanta 9.", "Hits 3, takes 9.", 1, "", 2], [127, 1214, 465, "¿Cuántos se quedaron colgados en los árboles?", "How many are still hanging in the trees?", 1.2, "gris", 2], [127, 1478, 465, "Deja a alguien que aguante atrás.", "Keep someone tough in the rear.", -1.5, "rojo", 4], [180, 2160, 739, "↑ la rama de donde se soltó", "↑ the branch it came loose from", -2, "", 2]]}, {"k": "remendado", "n": "El Remendado", "num": "014", "el": 1, "alto": ["2.60 m", "8 ft 6 in", 634, 2101, 1584], "nt": [[127, 333, 1373, "Cosido con pedazos de varios. Un brazo no es suyo. Las botas tampoco.", "Stitched from pieces of several men. One arm isn't his. Neither are the boots.", -1, "", 2], [127, 486, 1373, "Cada vez que cae otro zombi, se REMIENDA 3. La bengala no lo atrae. Pega 4, aguanta 24.", "Every time another zombie falls, it MENDS 3. The flare doesn't lure it. Hits 4, takes 24.", 0.8, "", 3], [127, 697, 486, "¿Alguno de esos pedazos era de los nuestros?", "Were any of those pieces ours?", 1.2, "gris", 2], [127, 1003, 486, "Mátalo PRIMERO, antes que a los demás.", "Kill it FIRST, before the others.", -1.5, "rojo", 4], [180, 2154, 634, "↑ puntada fresca, tirante", "↑ fresh stitch, pulled tight", -2, "", 2]]}];
const EXP_N=Object.fromEntries(EXP.map(e=>[e.n,e])),SINREAC={'Caminante':1,'Soldado infectado':1};
// cómo se identifica cada uno: la debilidad de su lámina, puesta a prueba en la pelea
const REGLA={'Caminante':(z,t)=>P.muertos[z.n]>=5,'Rezagado':(z,t)=>P.muertos[z.n]>=3,'Perro infectado':z=>!z.actuo,'Portador':(z,t)=>t==='bala'||t==='fuego',
 'Soldado infectado':(z,t)=>t==='expl','Corredor':()=>enPie().filter(u=>u.pos<3).length===3,'Gaseado':()=>C.quien&&C.quien.cl==='tirador'&&!C.quien.pancho,
 'Artillero blindado':(z,t)=>t==='expl'||t==='fuego'||t==='filo','Corneta':z=>!z.actuo&&!z.fueProv,'Tanquista infectado':(z,t)=>t==='bala'||t==='expl',
 'Comando infectado':z=>!z.actuo,'Paracaidista infectado':()=>C.quien&&C.quien.pos>=3,'El Remendado':()=>!C.bajasZ};
function expId(n){if(!EXP_N[n]||P.ident[n])return;P.ident[n]=1;if(C)aviso(D(`Expediente: <b>${esc(TR(n))}</b> identificado.`,`File: <b>${esc(TR(n))}</b> identified.`))}
function expMuere(z,t){if(!C)return;expIni();P.muertos[z.n]=(P.muertos[z.n]||0)+1;P.visto[z.n]=1;const r=REGLA[z.n];try{if(r&&r(z,t))expId(z.n)}catch(e){}C.bajasZ=(C.bajasZ||0)+1}
function etapa(n){const k=(P.muertos||{})[n]||0;if(P.ident&&P.ident[n])return 4;if(k&&(P.reac[n]||(SINREAC[n]&&k>=2)))return 3;if(k)return 2;return P.visto[n]?1:0}
let expV=null;const XZ={z:1,x:0,y:0};
function pExp(){expIni();const L=EXP.map(e=>({e,et:etapa(e.n)})),hay=L.filter(x=>x.et>=2).length;
 if(expV.i<0)return `<div class="xpF"><div class="xpTop"><h2>${D('EXPEDIENTES','FIELD FILES')} <small>${hay}/${EXP.length}</small></h2><button class="chico" data-a="xpX">✕</button></div>
  <div class="xpG">${L.map(({e,et},i)=>`<div class="xpT e${et}" data-a="xpA" data-i="${i}">${et?`<span class="xm" style="background-position:${(i%7)/6*100}% ${i<7?0:100}%"></span>`:'<span class="xq">?</span>'}<b>N.º ${e.num}</b><em>${et>=2?esc(TR(e.n)):'???'}</em><i>${[2,3,4].map(k=>`<u class="${et>=k?'on':''}"></u>`).join('')}</i></div>`).join('')}</div>
  <p class="xpPie">${D('Se llenan peleando: al abatirlo, al ver cómo reacciona y al ganarle con su debilidad.','They fill in as you fight: when you kill it, when you see how it reacts, and when you beat it with its weakness.')}</p></div>`;
 const {e,et}=L[expV.i],en=LANG==='en',t=x=>en?x[4]:x[3];
 let n='';if(et>=2){
  n+=`<div class="xNum">${D('EXPEDIENTE','FILE')} N.º ${e.num}${e.el?' · '+D('ÉLITE','ELITE'):''}</div><div class="xNom"><u>${esc(TR(e.n))}</u></div>`;
  if(et>=4)n+=`<div class="xSel">${D('IDENTIFICADO','IDENTIFIED')}</div>`;
  e.nt.forEach(x=>{if(x[7]>et)return;const ar=/^[↑↓←]/.test(t(x));n+=`<div class="xT ${x[6]}" style="left:${x[0]}px;top:${x[1]}px;width:${x[2]}px;transform:rotate(${x[5]}deg)">${ar||x[6]?'':'— '}${esc(t(x))}</div>`});
  const [ae,aen,top,base,rx]=e.alto;n+=`<div class="xLn" style="left:${rx-120}px;top:${top}px;width:110px"></div><div class="xAl" style="left:${rx-420}px;top:${top-70}px;width:300px">${en?aen:ae}</div><div class="xLn" style="left:${rx-90}px;top:${base}px;width:80px"></div><div class="xAl" style="left:${rx-260}px;top:${base-62}px;width:160px;font-size:48px">0</div>`}
 else n+=`<div class="xNum">${D('EXPEDIENTE','FILE')} N.º ${e.num}</div><div class="xNom"><u>???</u></div><div class="xT" style="left:140px;top:360px;width:900px">${D('Avistado. Todavía no lo has abatido.','Sighted. You have not killed one yet.')}</div>`;
 return `<div class="xpF xpV"><div class="xpTop"><button class="chico" data-a="xpL">‹ ${D('LISTA','LIST')}</button><span class="xpC">${expV.i+1} / ${EXP.length}</span><button class="chico" data-a="xpX">✕</button></div>
  <button class="xpFl l" data-a="xpP" ${expV.i?'':'disabled'}>‹</button><button class="xpFl r" data-a="xpN" ${expV.i<EXP.length-1?'':'disabled'}>›</button>
  <div class="xpZona"><div class="xpHoja ${et<2?'vela':''}" style="background-image:url(exp-par-${(expV.i>>1)+1}.png),url(exp-minis.png);background-size:100% 200%,700% 200%;background-position:0 ${expV.i%2?100:0}%,${(expV.i%7)/6*100}% ${expV.i<7?0:100}%">${n}</div></div><p class="xpAy">${D('Toca la hoja para acercar · arrastra para moverla','Tap the page to zoom in · drag to move it')}</p></div>`}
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
const AC={
 cerrar(){raiz.classList.remove('on');fx.innerHTML='';vz.innerHTML='';clearTimeout(heEsp);son(()=>sonarMus('menu'))},
 reinicia(){modal={no:1,t:D('¿EMPEZAR DE NUEVO?','START OVER?'),x:D('Se borra esta campaña de prueba. El juego normal no se toca.','This test campaign is erased. The main game is untouched.')+` <button class="chico rojo" data-a="reinicia2">${D('SÍ, BORRAR','YES, ERASE')}</button>`};pintar()},
 reinicia2(){modal=null;nueva();pintar()},
 ayuda(){zoom=`<h2>${D('CÓMO SE JUEGA','HOW TO PLAY')}</h2>${AYUDA()}`;pintar()},
 okm(){modal=null;pintar()},
 xpo(){expV={i:-1};pintar()},xpX(){expV=null;pintar()},xpL(){expV={i:-1};pintar()},
 xpA(t,i){expV={i};XZ.z=1;XZ.x=XZ.y=0;son(sVuelta);pintar()},xpP(){if(expV.i>0){expV.i--;XZ.z=1;XZ.x=XZ.y=0;pintar()}},xpN(){if(expV.i<EXP.length-1){expV.i++;XZ.z=1;XZ.x=XZ.y=0;pintar()}},okz(){zoom=null;pintar()},nada(){},
 salir(){salir()},regresa(){regresar()},marcha(){marchaForzada()},abre(){abrirPuerta(true)},noabre(){abrirPuerta(false)},
 ir(t){accion(()=>irA(t.dataset.id))},
 sold(t,i){const s=P.plantel.find(x=>x.id===i);if(!s)return;const k=P.van.indexOf(i);if(k>=0)P.van.splice(k,1);else if(P.van.length<T.salidaMax)P.van.push(i);else{zoom=zoomS(s);return pintar()}son(sVuelta);guardar();pintar()},
 frm(t,i){if(C.swap==null)C.swap=i;else if(C.swap===i)C.swap=null;else{[C.form[C.swap],C.form[i]]=[C.form[i],C.form[C.swap]];C.swap=null}son(sVuelta);pintar()},
 ent(t,i){if(C.swapO==null)C.swapO=i;else{[C.orden[C.swapO],C.orden[i]]=[C.orden[i],C.orden[C.swapO]];C.swapO=null}son(sVuelta);pintar()},
 pto(t){const p=+t.dataset.p,s=C.sel;
  if(fase==='informe'){if(C.swap!=null){C.form[C.swap]=p;C.swap=null;son(sVuelta)}return pintar()}
  if(fase!=='pelea'||C.turnoZ)return;
  if(s&&s.t==='u'&&C.mov){mover(C.mesa[s.i],p);return pintar()}
  aviso(s&&s.t==='u'?D('Para moverlo ahí usa MOVER (1 de Mando, una vez por ronda).','To move him there use MOVE (1 Command, once per round).'):D('Puesto vacío. Toca a un soldado y usa MOVER para ocuparlo.','Empty post. Tap a soldier and use MOVE to fill it.'));pintar()},
 mueve(){const s=C.sel;if(s&&s.t==='u'&&!C.movio&&C.mando>=1){C.mov=true;pintar()}},nomov(){C.mov=false;pintar()},
 zi(t){const z=zPorId(t.dataset.id2);if(z){zoom=zoomZ(z);pintar()}},
 pelear(){accion(empezar)},
 fin(){if(fase==='pelea')accion(finRonda)},
 retira(){if(fase!=='pelea'||ocupado)return;modal={no:1,t:D('¿RETIRADA?','RETREAT?'),x:D('Vuelves al búnker y el día termina. Esta parada queda sin limpiar.','You return to the bunker and the day ends. This stop stays uncleared.')+` <button class="chico rojo" data-a="retira2">${D('SÍ, RETIRADA','YES, RETREAT')}</button>`};pintar()},
 retira2(){modal=null;const r=!!C&&heDice('retira');regresar(true);if(r&&DICHO.length)setTimeout(()=>heGlobo(DICHO[DICHO.length-1].txt,3000),60)},
 u(t,i){const u=C.mesa[i],s=C.sel;if(!u)return;
  if(C.mov&&s&&s.t==='u'){if(s.i!==i)mover(C.mesa[s.i],u.pos);else C.mov=false;return pintar()}
  if(s&&s.t==='c'){const c=CARTAS[C.mano[s.i]];if(c.obj==='u'||c.obj==='a')return accion(()=>jugarCarta(s.i,{u}))}
  if(s&&s.t==='u'&&s.i!==i){const m=C.mesa[s.i];if(m&&m.cl==='camillero'&&!m.pancho&&!m.usado){curar(m,u);return pintar()}}
  if(s&&s.t==='u'&&s.i===i){C.sel=null;return pintar()}
  C.sel={t:'u',i};C.dice=null;son(sVuelta);pintar()},
 h(){const s=C.sel;if(s&&s.t==='c'&&CARTAS[C.mano[s.i]].obj==='a')return accion(()=>jugarCarta(s.i,{h:1}));
  if(s&&s.t==='u'){const m=C.mesa[s.i];if(m&&m.cl==='camillero'&&!m.pancho&&!m.usado&&!C.turnoZ){curarH(m);return pintar()}}
  zoom=heroZoom();pintar()},
 z(t){sobreZ(zPorId(t.dataset.id))},
 g(t){sobreZ(zPorId(t.dataset.id2),true)},
 c(t,i){const k=C.mano[i],c=CARTAS[k];if(!c)return;if(c.t==='mun')return accion(()=>jugarCarta(i));
  if(C.sel&&C.sel.t==='c'&&C.sel.i===i){if(!c.obj)return accion(()=>jugarCarta(i));C.sel=null;return pintar()}
  C.sel={t:'c',i};C.dice=null;son(sVuelta);pintar()},
 juega(){const s=C.sel;if(s&&s.t==='c')accion(()=>jugarCarta(s.i))},
 cubre(){const s=C.sel;if(s&&s.t==='u'){resguardar(C.mesa[s.i]);pintar()}},
 estab(){const s=C.sel;if(s&&s.t==='u'){estabilizar(C.mesa[s.i]);pintar()}},
 nombra(){const s=C.sel;if(s&&s.t==='u'){nombrar(C.mesa[s.i]);pintar()}},
 beng(){const s=C.sel;if(s&&s.t==='u'){const u=C.mesa[s.i];if(u&&!u.usado&&C.mando>=1&&u.cd<=0){if(!bengC().length){aviso(SIN_BENG());return pintar()}C.mando--;u.usado=true;C.sel=null;accion(()=>bengala(u))}}},
 info(){const s=C.sel;if(!s)return;if(s.t==='u'){const u=C.mesa[s.i],pq=porque(u,1);zoom=zoomS(u.s);if(pq)zoom.x+=`<div class="pqz">${pq}</div>`}else zoom=zoomC(C.mano[s.i]);pintar()},
 toma(t){tomarCarta(t.dataset.id2!=null?t.dataset.id2:t.dataset.id)},
 amus(){zoom=amuLista()+sinLista()+colLista();pintar()},heroeMas(){zoom=heroLista();son(sVuelta);pintar()},heroePon(t,i){if(ponHeroe(ORDEN_H[i]))son(sVuelta);zoom=null;pintar()},eclMas(){const m=colLee().eclMax||0;if(m&&ponEclipse(((P.ecl||0)+1)%(m+1)))son(sVuelta);pintar()},ev(t,i){resolverEv(i)},espec(){const r=ordenEspecial();if(r&&r.then)return accion(()=>r);pintar()},
 tienda(){if(!P.tienda)surtir();tiendaV='menu';pintar()},tX(){tiendaV=null;pintar()},tCompra(t){const q=t.dataset.id2;if(q==='quitar'){tiendaV='quitar';return pintar()}comprar(q)},tQuita(t,i){comprar('quitar',i)},amuSi(){tomarAmu(null)},amuNo(){dejarAmu()},amuCambia(t,i){tomarAmu(i)},
 botin(t,i){tomarBotin(i)},asc(t,i){if(P.asc&&P.asc.length)elegirPasiva(P.asc[0],i)},
 recok(){if(P.premio){P.premio.recOk=1;son(sVuelta);guardar();pintar()}},
 reccambia(t,i){const R=P.premio,k=P.van.indexOf(i);if(!R||!R.recluta||R.recOk||R.recVa||k<0)return;P.van.splice(k,1,R.recluta.id);R.recVa=1;R.recPor=i;R.recOk=1;son(sVuelta);guardar();pintar()},
 sigue(){if(P.premio&&pasoPremio(P.premio))return;P.premio=null;fase='mapa';guardar();pintar()}};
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
 const u=C.mesa[src.i],cl=CL[u.cl];if(u.pancho||!cl.area||(u.cl==='granadero'&&u.gran<1))return null;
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
function infoEsc(src){if(src.t==='c'){const c=CARTAS[C.mano[src.i]];return c&&c.otro?{c:1}:null}const u=C.mesa[src.i];return u&&u.cl==='escopetero'&&!u.pancho?{u:1}:null}
// a quién le pega: zt = la ficha apuntada, x = dónde va el dedo. En el centro de la ficha, todo a uno; cargado hacia un vecino
// de la misma agrupación (o en el hueco entre los dos), mitad y mitad: la mitad hacia arriba para el apuntado.
function blancosEsc(a,zt,x){const z=zPorId(zt.dataset.id);if(!z||z.hp<=0)return null;const g=(grupoDe(z)||[]).filter(q=>q.hp>0);
 if(a.src.t==='c'){const c=CARTAS[C.mano[a.src.i]];if(!c)return null;const o=g.filter(q=>q!==z).sort((p,q)=>p.hp-q.hp)[0]||null,d=c.d+(amu('mira')?2:0);return {z,o,dz:prevGolpe(z,d,'bala',c.perf),do:o?prevGolpe(o,c.otro,'bala',c.perf):0,txt:o?`${d} + ${c.otro} ${D('DE BALA','BULLET')}`:`${d} ${D('DE BALA','BULLET')}`}}
 const u=C.mesa[a.src.i],d=danoA(u,z,CL.escopetero.d,'bala',1),r=zt.getBoundingClientRect(),f=(x-r.left)/r.width,m1=Math.ceil(d/2),m2=Math.floor(d/2);let o=null;
 if(g.length>1&&(f<.3||f>.7)){const els=[...zt.closest('.grp').querySelectorAll('[data-a="z"]')],ve=els[els.indexOf(zt)+(f<.5?-1:1)];if(ve)o=zPorId(ve.dataset.id)}
 return o&&o.hp>0?{z,o,dz:prevGolpe(z,m1,'bala'),do:prevGolpe(o,m2,'bala'),txt:`${m1} ${D('Y','AND')} ${m2} ${D('DE BALA','BULLET')}`}:{z,o:null,dz:prevGolpe(z,d,'bala'),do:0,txt:g.length>1?`${d} ${D('A UNO','TO ONE')} · \u25C2 \u25B8 ${m1} ${D('Y','AND')} ${m2}`:`${d} ${D('DE BALA','BULLET')}`}}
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
 const src={t:t.dataset.a,i:+t.dataset.i},pa=apunta(src),pm=src.t==='u'&&!C.movio&&C.mando>=1&&C.mesa[src.i]&&C.mesa[src.i].s.hp>0;if(!pa&&!pm)return;arr={src,el:t,x0:ev.clientX,y0:ev.clientY,on:false,area:pa?infoArea(src):null,esc:pa?infoEsc(src):null,mira:pa?infoMira(src):null,tactil:ev.pointerType!=='mouse',pa,pm}});
addEventListener('pointermove',ev=>{if(!arr)return;
 if(!arr.on){if(Math.hypot(ev.clientX-arr.x0,ev.clientY-arr.y0)<14)return;arr.on=true;FL.el=arr.el;const r=arr.el.getBoundingClientRect();FL.x=FL.tx=r.left+r.width/2;FL.y=r.top-30;FL.t0=performance.now();AR.x=ev.clientX;AR.y=ev.clientY;AR.r=20;
  fl.classList.add('on');if(arr.area){fl.classList.add('modo-area');const g=fl.querySelector('#cArea');g.style.setProperty('--area-color',arr.area.c);g.style.setProperty('--area-fill',arr.area.f)}FL.raf=requestAnimationFrame(flPaso);pvPinta()}
 flLimpia();const X=ev.clientX,Y=ev.clientY-(arr.mira&&arr.tactil?miraSube():0),el=document.elementFromPoint(X,Y),pt=puestoBajo(el,arr)||(arr.mira&&arr.tactil?puestoBajo(document.elementFromPoint(ev.clientX,ev.clientY),arr):null),zt=arr.pa&&!pt&&((el&&el.closest('[data-a="z"]'))||(!arr.area&&zCerca(X,Y,false))),gt=arr.pa&&!pt&&((el&&el.closest('.grp'))||(arr.area&&zCerca(X,Y,true)));
 fl.classList.toggle('mueve',!!pt);if(arr.area)fl.classList.toggle('modo-area',!pt);
 if(pt){const r=pt.getBoundingClientRect();FL.tx=r.left+r.width/2;FL.ty=r.top+r.height/2;FL.fijo=true;fl.classList.add('fijo');pt.classList.add('cmv');arr.escT=null;fl.classList.remove('modo-esc','modo-mira');raiz.classList.remove('conaban');miraQuita();danoPon(null);return}
 if(arr.area){const txt=fl.querySelector('#cArea text');
  if(gt){const r=gt.getBoundingClientRect(),zs=gt.querySelectorAll('[data-a="z"]');AR.tx=r.left+r.width/2;AR.ty=r.top+r.height/2;AR.tr=Math.hypot(r.width,r.height)/2+6;gt.classList.add('area');gt.style.setProperty('--ac',arr.area.c);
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
function zCerca(x,y,grp){let m=null,dm=1e9;raiz.querySelectorAll(grp?'.cTab>.cZ .grp':'.cTab>.cZ [data-a="z"]').forEach(e=>{const r=e.getBoundingClientRect(),q=Math.hypot(Math.max(r.left-x,0,x-r.right),Math.max(r.top-y,0,y-r.bottom));if(q<dm){dm=q;m=e}});return m&&dm<UU()*(grp?1.2:1.6)?m:null}
function puestoBajo(el,a){if(!a.pm||!el)return null;const pt=el.closest('.cS .pto');return pt&&C.mesa[a.src.i]&&+pt.dataset.p!==C.mesa[a.src.i].pos?pt:null}
function sueltaFl(ev){if(!arr)return;const a=arr;arr=null;if(!a.on)return;arrastro=true;setTimeout(()=>arrastro=false,120);flQuita();
 if(!ev||!C)return;const x=ev.clientX,y=ev.clientY-(a.mira&&a.tactil?miraSube():0),el=document.elementFromPoint(x,y),pt=puestoBajo(el,a)||(a.mira&&a.tactil?puestoBajo(document.elementFromPoint(ev.clientX,ev.clientY),a):null);
 if(pt){const u=C.mesa[a.src.i],p=+pt.dataset.p;return alLibre(()=>{mover(u,p);pintar()})}
 if(!a.pa)return;const g=a.area?((el&&el.closest('.grp'))||zCerca(x,y,true)):null,zt=(el&&el.closest('[data-a="z"]'))||(g?g.querySelector('[data-a="z"]'):(a.area?null:zCerca(x,y,false)));
 if(zt){const z=zPorId(zt.dataset.id),b=a.esc&&a.src.t==='u'?blancosEsc(a,zt,x):null,rep=b&&b.o?{otro:b.o}:undefined;alLibre(()=>{if(!z||z.hp<=0||(a.k&&C.mano[a.src.i]!==a.k))return pintar();C.sel=a.src;sobreZ(z,rep)})}}   // fuera de un blanco: se cancela sin gastar Mando ni munición
addEventListener('pointerup',sueltaFl);addEventListener('pointercancel',()=>sueltaFl(null));
// ---------- la mano, con la fluidez del juego base (14-dic): la carta bajo el dedo o el mouse se levanta grande y las vecinas
// se abren; deslizar de lado cambia de carta; hacia arriba la saca: flecha si apunta a un zombi, y si no la carta sigue al dedo
// y se suelta sobre un soldado, sobre ti o sobre la mesa. Un toque sigue eligiéndola, como antes. ----------
const MH={hov:-1,d:null,tactil:false},SUAVE='transform .26s cubic-bezier(.2,.9,.25,1),filter .14s';
const manoEls=()=>[...raiz.querySelectorAll('.cMano .ct')];
function manoPon(){const cs=manoEls(),n=cs.length;if(!n)return;const h=MH.hov>=0&&MH.hov<n?MH.hov:-1;let S=1,ty=0,abre=0;
 if(h>=0){const e=cs[h],hh=e.offsetHeight,top=e.offsetParent.getBoundingClientRect().top+e.offsetTop;S=MH.tactil?Math.min(1.9,innerHeight*.7/hh):1.3;
  ty=innerHeight-6-top-1.2*hh+.2*hh*S;abre=(S-1)*e.offsetWidth*.5+e.offsetWidth*.06}
 cs.forEach((e,j)=>{if((MH.d&&MH.d.mov&&MH.d.el===e)||(MH.q&&MH.q.el===e))return;const d=j-h;e.style.transition=SUAVE;e.classList.toggle('alza',h>=0&&!d);
  if(h<0){e.style.transform='';e.style.zIndex=e.classList.contains('sel')||e.classList.contains('arma')?30:10+j}
  else if(!d){e.style.transform=`translateY(${ty}px) scale(${S})`;e.style.zIndex=60}
  else{e.style.transform=`translate(${Math.sign(d)*abre/Math.abs(d)**.6}px,var(--y,0)) rotate(var(--r,0deg))`;e.style.zIndex=10+j}})}
function manoHov(i,tactil){if(i===MH.hov&&!!tactil===MH.tactil)return;MH.hov=i;MH.tactil=!!tactil;manoPon()}
// la carta de la mano que queda bajo el dedo: la más cercana a lo ancho, mientras el dedo siga a la altura de la mano
function manoBajo(x,y){const cs=manoEls();if(!cs.length)return -1;const op=cs[0].offsetParent.getBoundingClientRect(),top=op.top+cs[0].offsetTop;
 if(MH.hov>=0&&cs[MH.hov]){const r=cs[MH.hov].getBoundingClientRect();if(x>=r.left&&x<=r.right&&y>=r.top&&y<=r.bottom)return MH.hov}
 if(y<top-4||y>top+cs[0].offsetHeight+6)return -1;
 let m=-1,dm=1e9;cs.forEach((e,i)=>{const d=Math.abs(op.left+e.offsetLeft+e.offsetWidth/2-x);if(d<dm){dm=d;m=i}});return dm<cs[0].offsetWidth*.75?m:-1}
function manoLleva(d,x,y,fijo){const el=d.el,op=el.offsetParent.getBoundingClientRect(),hh=el.offsetHeight,Ox=op.left+el.offsetLeft+el.offsetWidth/2,Oy=op.top+el.offsetTop+1.2*hh;
 const a=fijo?0:Math.max(-12,Math.min(12,(x-d.x0)*.04)),s=fijo?.62:1.12,sube=fijo?.95:.3,ar=a*Math.PI/180;el.style.opacity=fijo?.9:'';   // el giro y la escala salen del pie de la carta: se compensa para que el centro siga al dedo
 el.style.transform=`translate(${x-Ox-.7*hh*s*Math.sin(ar)}px,${y-hh*s*sube-Oy+.7*hh*s*Math.cos(ar)}px) rotate(${a}deg) scale(${s})`}
// dónde cae la carta que llevas. Perdona la puntería (14-dic, noche): la que no pide blanco se juega con subirla un tercio
// de carta, sin llevar el dedo hasta la mesa; la que pide soldado se va al más cercano en cuanto sale de la mano (el aro
// verde dice a quién); encima de ti, a ti. Regresarla a la mano, o soltarla lejos de todo soldado, la cancela.
function manoBlanco(d,x,y){const k=C.mano[d.i],c=CARTAS[k];if(!c||c.obj==='z'||!d.el)return null;
 const hh=d.el.offsetHeight||1,b=raiz.querySelector('.cBajo'),fuera=(b&&y<b.getBoundingClientRect().top)||d.y0-y>hh*.33;
 if(!c.obj)return fuera?{el:null,o:undefined}:null;
 const lejos=e=>{const r=e.getBoundingClientRect();return Math.hypot(Math.max(r.left-x,0,x-r.right),Math.max(r.top-y,0,y-r.bottom))};
 const ht=c.obj==='a'?raiz.querySelector('.cBajo [data-a="h"]'):null,dh=ht?lejos(ht):1e9;
 if(dh<hh*.1)return {el:ht,o:{h:1}};if(!fuera)return null;
 const key=c.base||k,vale=u=>tendido(u)?key==='botiquin':key==='aliento'?u.usado:key==='botiquin'?u.s.hp<u.s.hpMax:key==='trazadora'?!u.pancho&&TRAZ[u.cl]&&!u.traz:key==='bayoneta'?u.pos<3&&!u.bayo:true;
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
  if(c.obj==='z'){if(!apunta({t:'c',i})){d.flecha=true;MH.hov=-1;C.sel=null;if(c.m&&C.mando<c.m)aviso(D(`Pide ${c.m} de Mando.`,`Needs ${c.m} Command.`));else faltaMun(c.mun,'heroe');pintar();return}   // no alcanza: el letrero dice qué falta
   d.flecha=true;MH.hov=-1;el.classList.add('arma');manoPon();arr={src:{t:'c',i},k:C.mano[i],el,x0:d.x0,y0:d.y0,on:false,area:infoArea({t:'c',i}),esc:infoEsc({t:'c',i}),mira:infoMira({t:'c',i}),tactil:d.tactil,pa:true,pm:false};return}
  d.mov=true;MH.hov=-1;manoPon();el.classList.remove('alza');el.classList.add('vuelo');el.style.transition='transform .1s ease-out';el.style.zIndex=70;el.style.pointerEvents='none';
  setTimeout(()=>{if(MH.d===d)el.style.transition='none'},110);if(c.obj==='u'||c.obj==='a'){const t=raiz.querySelector('.cTab');if(t){t.classList.add('arrU');t.classList.toggle('arrH',c.obj==='a')}}}
 raiz.querySelectorAll('.cdrop').forEach(e=>e.classList.remove('cdrop'));const b=manoBlanco(d,x,y),fijo=!!(b&&b.el);if(fijo)b.el.classList.add('cdrop');d.el.classList.toggle('lista',!!b);
 if(fijo!==d.fijo){d.fijo=fijo;d.el.style.transition='transform .14s ease-out';clearTimeout(d.tt);d.tt=setTimeout(()=>{if(MH.d===d)d.el.style.transition='none'},150)}manoLleva(d,x,y,fijo)});
function manoSuelta(ev){const d=MH.d;if(!d){if(MH.tactil&&MH.hov>=0)manoHov(-1,false);return}MH.d=null;
 if(d.flecha){d.el.classList.remove('arma');return}
 if(!d.mov){if(d.tactil)manoHov(-1,false);return}
 arrastro=true;setTimeout(()=>arrastro=false,120);const b=ev&&C?manoBlanco(d,ev.clientX,ev.clientY):null;manoLimpia();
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
 const urls=new Set([...Object.values(CL).map(c=>c.img),...Object.keys(ZC).map(n=>(ZOMBIS.find(z=>z.n===n)||{}).img||ARTE[n]),REMENDADO.img,BELIAL.img,...Object.values(CARTAS).map(c=>c.img),...Object.values(NODO).map(n=>n[2]),HEROES.find(x=>x.id==='fusilero').img,'e-trampa.jpg','papel.webp','marco.jpg']);
 urls.forEach(u=>{if(!u)return;const i=new Image();i.decoding='sync';i.src=u;i.style.cssText='width:2px;height:2px';pre.appendChild(i);if(i.decode)i.decode().catch(()=>{})});document.body.appendChild(pre)}
function abrir(){precarga();medir();if(!P&&!cargar())nueva();fase=P.fin?'fin':P.premio&&P.fuera?'premio':P.fuera?'mapa':'bunker';C=null;modal=null;zoom=null;raiz.classList.add('on');pintar()}
document.getElementById('mBeta').addEventListener('click',abrir);

// ---------- para las pruebas: un bot juega la campaña de prueba completa, sin animaciones ----------
const ORD_BOT=['senalero','zapador','escopetero','granadero','ametrallador','lanzallamas','tirador','camillero'];
function botPremio(){const R=P.premio;if(!R)return;if(R.cartas)tomarCarta(R.cartas[0]);
 if(R.botin){const b=R.botin,herido=P.salud<=P.saludMax-3||vivosP().some(s=>s.hp<=s.hpMax/2);let j=herido?b.findIndex(o=>o.t==='vendas'):-1;if(j<0)j=b.findIndex(o=>o.t==='mejora');if(j<0)j=0;tomarBotin(j)}
 while(P.asc&&P.asc.length)elegirPasiva(P.asc[0],rnd(2))}
PREMIOS.push('molotov','granada','humo','alambre','relevo','bayoneta');
async function botRonda(){
 for(let i=C.mano.length-1;i>=0;i--)if(CARTAS[C.mano[i]].t==='mun')await jugarCarta(i);
 const cart=k=>C.mano.findIndex(x=>baseDe(x)===k);

 for(const u of enPie().filter(u=>u.pancho))if(C.mando>=(T.jefeNom?1:2))nombrar(u);
 // heridos de gravedad: el Camillero levanta primero al que menos reloj le queda; si no, un Botiquín; y si ya es su última ronda, 1 de Mando lo estabiliza
 for(const g of C.mesa.filter(tendido).sort((a,b)=>a.grave-b.grave)){const cam=enPie().find(u=>u.cl==='camillero'&&!u.pancho&&!u.usado);
  if(cam&&C.mando>=1){curar(cam,g);continue}if(cart('botiquin')>=0){await jugarCarta(cart('botiquin'),{u:g});continue}
  if((P.heroe||'fusilero')==='medico'&&T.pasiva&&!C.espec){await ordenEspecial();continue}if(g.grave<=1&&C.mando>=1)estabilizar(g)}
 if(T.pasiva&&!C.espec&&vivos().length){const hid=P.heroe||'fusilero';
  if(hid==='medico'&&(enPie().filter(u=>u.s.hp<=u.s.hpMax-2).length>=2||enPie().some(u=>u.s.hp*2<=u.s.hpMax)))await ordenEspecial();
  if(hid==='demoliciones'){const gg=C.grupos.map(g=>g.filter(z=>z.hp>0)).sort((a,b)=>b.length-a.length)[0];if(gg&&gg.length>=3&&!gg.some(z=>P.reac[z.n]&&kz(z).vol))await ordenEspecial();if(!C||fase!=='pelea')return}
  if(hid==='francotirador'&&vivos().some(z=>z.hp>=9))await ordenEspecial()}
 // el bot cuida al que va a caer esta ronda: primero lo resguarda; si no basta, lo cambia por uno de atrás que sí aguante
 const riesgo=()=>{const m=amenazas().m;return enPie().filter(u=>m[u.s.id]&&m[u.s.id].d>=u.s.hp).map(u=>[u,m[u.s.id].d])};
 for(const [u] of riesgo()){if(C.mando<1)break;if(!u.usado){resguardar(u);if(!riesgo().some(r=>r[0]===u))continue}
  const d=(riesgo().find(r=>r[0]===u)||[0,0])[1];if(!C.movio&&C.mando>=1&&u.pos<3){const v=enPie().filter(x=>x.pos>=3&&x.s.hp>d).sort((a,b)=>b.s.hp-a.s.hp)[0];if(v)mover(u,v.pos)}}
 // el bot adelanta al que no alcanza desde atrás si hay un hueco al frente
 if(!C.movio&&C.mando>=2){const u=enPie().find(u=>!alcanza(u)),p=[0,1,2].find(p=>!enPie().some(x=>x.pos===p));if(u&&p!=null)mover(u,p)}
 if(cart('trazadora')>=0){const u=enPie().find(u=>['escopetero','tirador'].includes(u.cl));if(u)await jugarCarta(cart('trazadora'),{u})}
 if(cart('botiquin')>=0){const u=enPie().filter(u=>u.s.hp<=u.s.hpMax-5).sort((a,b)=>a.s.hp-b.s.hp)[0];if(P.salud<=P.saludMax-5&&(!u||P.salud<=6))await jugarCarta(cart('botiquin'),{h:1});else if(u)await jugarCarta(cart('botiquin'),{u})}
 for(const u of enPie()){if(!C||fase!=='pelea')return;if(u.usado||C.mando<1||!vivos().length)continue;
  if(!alcanza(u))continue;
  if(u.cl==='camillero'&&!u.pancho){const v=enPie().filter(x=>x.s.hp<=x.s.hpMax-2||(x!==u&&conEstado(x))).sort((a,b)=>a.s.hp-b.s.hp)[0];if(P.salud<=P.saludMax-3&&(!v||P.salud/P.saludMax<=v.s.hp/v.s.hpMax))curarH(u);else if(v)curar(u,v);continue}
  const cl=u.pancho?PANCHO:CL[u.cl],area=!u.pancho&&cl.area&&(u.cl!=='granadero'||u.gran>0);let z;
  if(area){const g=C.grupos.slice().sort((a,b)=>b.filter(x=>x.hp>0).length-a.filter(x=>x.hp>0).length)[0].filter(x=>x.hp>0);
   // el bot ya sabe las reacciones que vio: no le tira granadas al Portador ni fuego al Tanquista
   const mal=g.some(x=>P.reac[x.n]&&((cl.tipo==='expl'&&kz(x).vol)||(cl.tipo==='fuego'&&kz(x).fenix)));if(mal)continue;z=g[0]}
  else{const d=dano(u,cl.d||2,cl.tipo),mata=x=>x.hp<=d?1:0,cu=amenazas().cu;const col=x=>cu[x.id]&&mata(x)?1:0;z=vivos().sort((a,b)=>(col(b)-col(a))||(u.cl==='tirador'?(mata(b)-mata(a))||b.hp-a.hp:(mata(b)-mata(a))||b.atq-a.atq||a.hp-b.hp))[0]}
  if(z)await atacar(u,z)}
 if(!C||fase!=='pelea')return;
 let tiros=0;while(cart('garand')>=0&&C.muni>=CARTAS[C.mano[cart('garand')]].mun&&vivos().length&&tiros++<12){const cu=amenazas().cu,gd=CARTAS[C.mano[cart('garand')]].d;await jugarCarta(cart('garand'),{z:vivos().sort((a,b)=>((cu[b.id]&&b.hp<=gd?1:0)-(cu[a.id]&&a.hp<=gd?1:0))||(gd>=6?b.hp-a.hp:a.hp-b.hp))[0]});if(!C||fase!=='pelea')return}
 for(const kk of ['granada','molotov'])if(cart(kk)>=0&&C.mando>=2&&vivos().length){const gg=C.grupos.map(g=>g.filter(z=>z.hp>0)).sort((a,b)=>b.length-a.length)[0];if(gg&&gg.length>=2&&!(kk==='molotov'&&gg.some(z=>kz(z).fenix))&&!(kk==='granada'&&gg.some(z=>kz(z).vol)))await jugarCarta(cart(kk),{z:gg[0]});if(!C||fase!=='pelea')return}
 if(cart('sacos')>=0&&amenazas().heroe>0)await jugarCarta(cart('sacos'));else if(cart('humo')>=0&&amenazas().heroe>0)await jugarCarta(cart('humo'));else if(!C.espec&&(P.heroe||'fusilero')==='fusilero'&&amenazas().heroe>0)ordenEspecial();
 if(T.pasiva&&!C.espec&&(P.heroe||'fusilero')==='fusilero'){const am=amenazas().m;if(Object.values(am).reduce((t,a)=>t+a.d,0)>=6||enPie().some(u=>am[u.s.id]&&am[u.s.id].d>=u.s.hp))ordenEspecial()}
 if(cart('cubierto')>=0&&C.mando>=1&&vivos().length>2)await jugarCarta(cart('cubierto'));
 for(const u of enPie()){if(!C||fase!=='pelea')return;if(u.cl!=='camillero'||u.pancho||u.usado||C.mando<1||C.muni<CL.camillero.mun||!vivos().length)continue;const d=dano(u,CL.camillero.d,'bala');await atacar(u,vivos().sort((a,b)=>((b.hp<=d?1:0)-(a.hp<=d?1:0))||a.hp-b.hp)[0])}
 if(!C||fase!=='pelea')return;
 for(const u of enPie())if(!u.usado&&C.mando>=1)resguardar(u);
 await finRonda()}
async function auto(maxPasos){turbo=true;let pasos=0;const log=[];
 try{while(!P.fin&&pasos++<(maxPasos||400)){
  if(P.ev){resolverEv(P.ev==='trato'?2:P.ev==='mochila'?0:1);continue}
  if(P.legado&&P.legado.length&&fase!=='pelea'){tomarAmu((P.amu||[]).length>=T.amuMax?0:null);continue}
  if(modal){if(modal.cartas)tomarCarta(modal.cartas[0]);else modal=null;continue}
  if(fase==='bunker'){if(P.toca)abrirPuerta(P.rac>=T.racRecluta+(vivosP().length<4?0:3));P.van=vivosP().sort((a,b)=>b.hp/b.hpMax-a.hp/a.hpMax).slice(0,T.salidaMax).map(s=>s.id);salir();continue}
  if(fase==='premio'){botPremio();P.premio=null;fase='mapa';continue}
  if(fase==='mapa'){const al=alcanzables(),van=P.van.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0),sanos=van.filter(s=>s.hp>s.hpMax/2).length;
   const jefe=al.some(a=>a.n.t==='jefe'),mal=P.salud<=P.saludMax*.45||van.length<2||sanos<Math.min(3,van.length);
   if(!al.length||P.hoy>=diaMax()+P.marcha||(P.hoy>0&&(mal||jefe))||(P.hoy===0&&mal&&P.dia<T.dias-2)){regresar();continue}
   const op=al.filter(a=>!a.atajo),pref=op.find(a=>a.n.t==='socorro'&&sanos<van.length)||op.find(a=>a.n.t==='sumin')||elige(op.length?op:al);await irA(pref.n.id);continue}
  if(fase==='informe'){C.orden.sort((a,b)=>ORD_BOT.indexOf(P.plantel.find(s=>s.id===a).cl)-ORD_BOT.indexOf(P.plantel.find(s=>s.id===b).cl));await empezar();continue}
  if(fase==='pelea'){if(C.ronda>30||(C.ronda>1&&!enPie().length&&!C.cola.length&&(vivos().length>=2||P.salud<=5))){regresar(true);continue}await botRonda();continue}
  break}
 return {fin:P.fin,dia:P.dia,peleas:P.stats.peleas,bajas:P.stats.bajas,pasos}}finally{turbo=false;pintar()}}
window.CAMP={abrir,nueva,auto,T,CL,ZC,CARTAS,HP,EXP,etapa,get P(){return P},get C(){return C},get fase(){return fase},set fase(v){fase=v},get ocupado(){return ocupado},get dicho(){return DICHO},heDice,heLineas,HE_DICE,HE_T,porque,porqueD,porqueB,sangrar,acidar,limpiaEst,masB,blindDe,danoVer,infoArea,
 irA,salir,regresar,empezar,finRonda,atacar,blancos,amenazas,mover,alcanza,entra,jugarCarta,bengala,golpe,zom,prepararPelea,nuevaRonda,pintar,alcanzables,MEJ,armarBotin,tomarBotin,robar,MANDO_H,ARMA_H,ORDEN_H,armaHeroe,ponHeroe,HE,heroLista,robados,fxTiro,fxRafaga,fxGranada,fxMolotov,fxLlamas,fxHerida,fxBengala,boom,colLee,colSync,colCarga,colGana,ECL,ecl,diaMax,ponEclipse,elElite,jefeZ,EVS,evento,resolverEv,surtir,comprar,ordenEspecial,SIN,AFIJOS,eliteAfijo,sinergia,genOlas,AMU,legar,soltarAmu,tomarAmu,dejarAmu,RASGOS,PASIVAS_C,veterania,elegirPasiva,ganar,curar,curarH,resguardar,nombrar,estabilizar,tendido,dano,sold,botRonda,faltaMun,vivos:()=>vivos(),set turbo(v){turbo=v}};
})();
