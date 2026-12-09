// ============================================================================
// HORDA 1944 · BETA — «Modo General» (sistema de juego nuevo)
// Vive aparte del juego base: este archivo agrega su propia pantalla y se abre con el botón
// BETA GAME del menú. Reutiliza el arte, las cartas y los zombis del juego base (solo los lee);
// no modifica sus reglas ni sus partidas. Diseño y decisiones en BETA.md.
// v0.1 (8-dic-2026): combate con soldados en la mesa contra el Científico.
// v0.2 (8-dic-2026): los soldados son cartas y salen de su propia baraja (derecha); las cartas normales, de la suya (izquierda).
// v0.3 (8-dic-2026): tú colocas y armas; los soldados disparan solos, al azar, salvo que su habilidad les dé criterio (MIRAS).
// v0.4 (8-dic-2026): alistas a tus 5 en el búnker, los armas con las cartas que robas y la batalla la pelean ellos solos;
//   tú la ves y puedes ordenar la retirada. Al volver sale el parte.
// v0.6 (8-dic-2026): FASE 2A — el búnker por días: comida y agua, cansancio con colapso, y la salida del General solo.
// ============================================================================
(function(){
'use strict';
const {VENTA,C_MUN10,C_MUN20,C_CUCHILLO,C_COLT,C_REAB,ARMA_HEROE,ZOMBIS,HEROES,OBJ,SON_ARMA,frente,frenteEne,esc,sfx,sonZ,sonarMus,sDesliz,sGolpe,sVuelta}=window.HORDA;
const D=(es,en)=>dual(es,en),$b=id=>document.getElementById(id);
const rnd=n=>Math.random()*n|0,elige=a=>a[rnd(a.length)],baraja=a=>{for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a};

// perillas de balance (las pruebas las mueven por BETA.T)
const T={robo:10,culata:2,hp:4,descanso:2,vuelta:1,ref:1,ref4:1,ole:1,
 // fase 2A: cansancio (0 a fatMax), colapso, comida y agua, y el General
 fat:2,fatCae:1,rep:2,fatMax:6,limite:5,encierro:3,pHuye:.4,pCong:.5,comidaIni:9,aguaIni:9,bonoGana:1,genHp:18,genCura:2,genZ:3,genBono:5,escala:2,minPl:3,botin:1,botinF:2};
// ---------- catálogo: cartas y zombis del juego base que ya funcionan en la beta ----------
const CAT={};[...VENTA,C_MUN10,C_MUN20,C_CUCHILLO,C_COLT,C_REAB,...Object.values(ARMA_HEROE)].forEach(c=>{if(!CAT[c.n])CAT[c.n]=c});
// cartas cuyo texto cambia en la beta (en la batalla no hay mano de la que robar)
const CX={'Kar 98k con mira':['<b>10</b> de daño. Si lo mata, recuperas <b>10</b> de munición.','<b>10</b> damage. If it kills, you get <b>10</b> ammo back.'],
 'Cuchillo M3':['<b>3</b> de daño. No gasta munición.','<b>3</b> damage. Uses no ammo.',{d:3}]};
Object.keys(CX).forEach(n=>{if(CAT[n]){CAT[n]={...CAT[n],...(CX[n][2]||{}),x:CX[n][0]};if(typeof EN==='object'&&!EN[CX[n][0]])EN[CX[n][0]]=CX[n][1]}});
const MAZO_INICIAL=['Munición x10','Munición x10','Munición x10','Munición x10','Munición x10','Munición x10','Munición x20','Munición x20','Cuchillo M3','Colt M1911','Carabina M1','M1 Garand','Reabastecimiento','Botiquín','Granada Mk 2'];
const PREMIOS=['Thompson','Carabina M1','Browning M1919','Kar 98k con mira','Lanzallamas M2','Colt M1911','M1 Garand','Munición x30','Caja de munición','Botiquín','Granada Mk 2','Bomba molotov','Reabastecimiento'];
// textos de zombis que cambian en la beta (los demás son iguales al juego base)
const ZX={'Enfermera infectada':['Ataca por <b>1</b>.','Attacks for <b>1</b>.'],
 'Zapador infectado':['Ataca por <b>2</b>. Al morir <b>explota</b>: 3 de daño al soldado que tiene enfrente y a los demás zombis.','Attacks for <b>2</b>. When it dies it <b>explodes</b>: 3 damage to the soldier in front of it and to the other zombies.'],
 'Oficial infectado':['Ataca por <b>3</b>. Mientras esté en la mesa, los demás zombis hacen <b>+1</b>.','Attacks for <b>3</b>. While it is on the table, the other zombies deal <b>+1</b>.'],
 'Médico infectado':['Ataca por <b>2</b>. Al final de cada ronda cura <b>3</b> al zombi más herido.','Attacks for <b>2</b>. At the end of each round it heals the most wounded zombie by <b>3</b>.'],
 'Emboscador':['Ataca por <b>2</b>. <b>Emboscada:</b> al aparecer te tira <b>10</b> de munición.','Attacks for <b>2</b>. <b>Ambush:</b> when it appears it knocks away <b>10</b> of your ammo.']};
Object.values(ZX).forEach(([es,en])=>{if(typeof EN==='object'&&!EN[es])EN[es]=en});
const NIVELES=[['Caminante','Rezagado','Enfermera infectada','Perro infectado','Corredor'],
 ['Aullador','Zapador infectado','Emboscador','Soldado infectado','Tanquista infectado','Artillero blindado'],
 ['Gaseado','Comando infectado','Médico infectado','Bruto'],['Paracaidista infectado','Sargento infectado','Oficial infectado']];
const zDef=n=>{const z={...ZOMBIS.find(x=>x.n===n)};if(ZX[n])z.x=ZX[n][0];return z};
// la horda sube de nivel más despacio que las salidas ganadas (T.escala)
const nivelH=salida=>Math.floor(1+(salida-1)/T.escala);
const tamOleada=salida=>{const s=nivelH(salida);return (s<4?5:s<7?6:s<10?7:8)+T.ole};
function oleada(sal){
 const salida=nivelH(sal),nivel=Math.min(3,(salida-1)/2|0),n=tamOleada(sal),pool=[];
 NIVELES.forEach((l,i)=>{if(i<=nivel)l.forEach(z=>{for(let k=0;k<(i===nivel?2:i===0?2:1);k++)pool.push(z)})});
 const w=[];let fuertes=0;
 while(w.length<n){const z=zDef(elige(pool));if(z.vida>=14){if(fuertes>=1+(salida>6))continue;fuertes++}w.push(z)}
 return w}

// ---------- soldados: se generan al azar, nunca hay dos iguales ----------
const GRUPOS={pist:['Pistolas','Pistols'],fus:['Fusiles','Rifles'],auto:['Automáticas','Automatics'],esc:['Escopetas','Shotguns'],cc:['Cuerpo a cuerpo','Melee'],exp:['Explosivos','Explosives']};
const grupo=c=>({'Pistola':'pist','Fusil':'fus','Fusil de precisión':'fus','Subfusil':'auto','Ametralladora':'auto','Escopeta':'esc','Cuerpo a cuerpo':'cc','Explosivo':'exp','Lanzallamas':'exp'})[c.sub]||'fus';
const HABS={rapido:['Gatillo rápido','Quick Trigger','Dispara 2 veces por ronda.','Fires twice per round.'],
 guardia:['Centinela','Sentry','Al empezar cada ronda hace un disparo gratis (mitad de daño).','At the start of each round he takes a free shot (half damage).'],
 camarada:['Camarada','Buddy','+1 de daño por cada compañero que tenga al lado.','+1 damage for each comrade standing next to him.'],
 sanitario:['Sanitario','Field Medic','Al final de cada ronda cura 1 al soldado más herido.','At the end of each round he heals the most wounded soldier by 1.'],
 duro:['Duro de matar','Tough','Recibe 1 menos de cada golpe.','Takes 1 less from every hit.'],
 ahorrador:['Ahorrador','Thrifty','Su arma cuesta 10 menos de munición.','His weapon costs 10 less ammo.'],
 carronero:['Carroñero','Scavenger','Cada zombi que mata deja 1 ración más (comida o agua).','Every zombie he kills leaves 1 more ration (food or water).'],
 sangrefria:['Sangre fría','Cold Blood','+2 de daño contra zombis con la salud completa.','+2 damage against zombies at full health.'],
 dinamitero:['Dinamitero','Blaster','Sus explosivos hacen +2.','His explosives deal +2.'],
 bengala:['Bengala roja','Red Flare','Enciende una bengala: los zombis de su carril y de los dos de al lado lo atacan a él.','He lights a flare: the zombies in his lane and the two next to it attack him.'],
 voluntad:['Última voluntad','Last Will','Al caer, su granada estalla (4 de daño a todos los zombis) y le deja su arma a un compañero de al lado.','When he falls his grenade goes off (4 damage to every zombie) and he leaves his weapon to a comrade next to him.'],
 // puntería: cambian a quién le dispara (sin una de estas, dispara al azar)
 rematador:['Rematador','Finisher','Siempre dispara al zombi con menos salud.','Always shoots the zombie with the least health.'],
 cazador:['Caza mayor','Big Game','Siempre dispara al zombi con la salud más llena.','Always shoots the zombie with the fullest health.'],
 frente:['Firme en su puesto','Holds His Post','Siempre dispara al zombi que tiene enfrente.','Always shoots the zombie in front of him.'],
 protector:['Guardaespaldas','Bodyguard','Siempre dispara al zombi que amenaza a tu soldado más herido.','Always shoots the zombie threatening your most wounded soldier.'],
 selecto:['Tirador selecto','Marksman','Siempre dispara al zombi que pega más fuerte.','Always shoots the zombie that hits hardest.']};
// cómo se lee en la carta, junto al arma
const MIRAS={rematador:['al más débil','the weakest'],cazador:['al más sano','the healthiest'],frente:['al de enfrente','the one in front'],protector:['al que amenaza','the threat'],selecto:['al más peligroso','the deadliest']};
const miraTxt=s=>MIRAS[s.hab]?D(...MIRAS[s.hab]):D('al azar','at random');
const RANGOS={G:{hp:18,b:0,m:0,hab:0,bono:2,p:0},S:{hp:9,b:2,m:0,hab:1,bono:3,p:.03},A:{hp:8,b:1,m:0,hab:1,bono:3,p:.09},B:{hp:7,b:1,m:1,hab:.7,bono:2,p:.2},C:{hp:6,b:1,m:1,hab:.35,bono:2,p:.3},D:{hp:5,b:1,m:1,hab:0,bono:2,p:.25},E:{hp:4,b:0,m:2,hab:0,bono:2,p:.13}};
const NOMBRES=['Frank','Joe','Hank','Ray','Gus','Lou','Sal','Tony','Earl','Bud','Vince','Stan','Mick','Otis','Dale','Roy','Pete','Abe','Manny','Leo','Chuck','Red','Tex','Paco','Nacho','Hal','Curt','Ike','Benny','Clyde','Woody','Ozzie','Rudy','Chico','Lefty','Duke'];
const APELLIDOS=['Kowalski',"O'Brien",'Rossi','Novak','Schmidt','Hernández','Johnson','Kaminski','Murphy','Cohen','Jackson','Moretti','Olsen','Ramírez','Sullivan','Baker','Dubois','Petrov','Navarro','Tanaka','Whitehorse','McCoy','Lombardi','Garza','Fitzgerald','Wojcik','Castillo','Henderson','Yazzie','Papadakis','Lindqvist','Abernathy','Trujillo','Zielinski','Gallagher','Montoya'];
const HEROES_BETA={fusilero:{rg:'A',buena:['fus'],hab:'duro'},medico:{rg:'A',buena:['pist'],hab:'sanitario'},demoliciones:{rg:'A',buena:['exp'],hab:'dinamitero'},francotirador:{rg:'S',buena:['fus','pist'],hab:'sangrefria'}};
function rangoAzar(){let r=Math.random();for(const k in RANGOS){if(RANGOS[k].p&&(r-=RANGOS[k].p)<0)return k}return 'C'}
function genSoldado(rg){
 rg=rg||rangoAzar();const R=RANGOS[rg],gs=baraja(Object.keys(GRUPOS).filter(g=>g!=='exp'));
 const usados=P.plantel.map(s=>s.nom);let nom;do{nom=elige(NOMBRES)+' '+elige(APELLIDOS)}while(usados.includes(nom));
 const habs=Object.keys(HABS).filter(h=>h!=='dinamitero');
 return {id:++P.nid,nom,rg,hpMax:R.hp+T.hp,hp:R.hp+T.hp,buena:gs.slice(0,R.b),mala:gs.slice(R.b,R.b+R.m),hab:Math.random()<R.hab?elige(habs):null,tono:rnd(6),salidas:0,bajas:0,fatiga:0,enc:0}}
function genHeroe(id){const h=HEROES.find(x=>x.id===id),B=HEROES_BETA[id],R=RANGOS[B.rg];
 return {id:++P.nid,nom:h.nom,heroe:id,img:h.img,rg:B.rg,hpMax:R.hp+1+T.hp,hp:R.hp+1+T.hp,buena:B.buena,mala:[],hab:B.hab,tono:0,salidas:0,bajas:0,fatiga:0,enc:0}}
const nomS=s=>s.general?D('El General','The General'):s.heroe?tr(s.nom):D('Sdo. ','Pvt. ')+s.nom;
// el General: sale solo cuando falta comida o agua; si cae, se acaba la partida
const elGeneral=()=>({id:0,general:true,nom:'General',rg:'G',hpMax:T.genHp,hp:P.gen.hp,buena:Object.keys(GRUPOS),mala:[],hab:'rapido',tono:1,salidas:0,bajas:0,fatiga:0,enc:0});
const consumo=()=>Math.ceil(P.plantel.length/2);

// ---------- partida de la beta (se guarda en este navegador) ----------
let P=null;
const CLAVE='horda1944_beta';
function nueva(){P={v:3,nid:0,plantel:[],mazo:MAZO_INICIAL.slice(),comida:T.comidaIni,agua:T.aguaIni,dia:1,salida:1,ganadas:0,gen:{hp:T.genHp},fin:null};['B','C','C','D','D','E'].forEach(r=>P.plantel.push(genSoldado(r)));guardar()}
function guardar(){try{localStorage.setItem(CLAVE,JSON.stringify(P))}catch(e){}}
function cargar(){try{const p=JSON.parse(localStorage.getItem(CLAVE)||'null');if(p&&p.v===3&&p.plantel&&p.gen){P=p;return}}catch(e){}nueva()}

// ---------- frases de los soldados (por ahora solo texto; las voces van después) ----------
const FRASES={buena:[['¡Gracias, jefe!','Thanks, boss!'],['Ahora sí nos entendemos.',"Now we're talking."],['Esta me la sé de memoria.','This one I know by heart.']],
 mala:[['No soy muy bueno con esta, pero lo intentaré.',"I'm no good with this one, but I'll try."],['¿Está seguro, señor?','You sure about this, sir?'],['Nunca he disparado una de estas…','Never fired one of these…']],
 neutra:[['Sí, señor.','Yes, sir.'],['Servirá.',"It'll do."],['Cargada y lista.','Loaded and ready.']],
 mata:[['Uno menos.','One less.'],['¡Le di!','Got him!'],['Quédate en el suelo.','Stay down.']],
 herido:[['¡Me dieron!',"I'm hit!"],['¡Me mordió, maldita sea!','It bit me, damn it!'],['¡Sigo de pie!','Still standing!']],
 entra:[['A sus órdenes, General.','Reporting, General.'],['En la línea, señor.','On the line, sir.'],['Aquí estoy, jefe.',"I'm here, boss."]],
 sinbalas:[['¡No hay balas, jefe!','No ammo, boss!'],['Necesito munición.','I need ammo.']],
 sinarma:[['¿Y con qué les disparo, señor?','What do I shoot them with, sir?']],
 cura:[['Eso está mejor.',"That's better."],['Gracias, señor.','Thank you, sir.']],
 cae:[['Díganle a mi madre…','Tell my mother…'],['Fue un honor, General.','It was an honor, General.']]};
const frase=k=>D(...elige(FRASES[k]));
const CIENTIFICO=[['Veamos de qué están hechos sus hombres, General.',"Let's see what your men are made of, General."],['Cada soldado que pierde es uno más para mí.','Every soldier you lose is one more for me.'],['Mis criaturas no descansan. ¿Los suyos sí?','My creatures never rest. Do yours?']];

// ---------- estado de la salida: preparación (paso 'prep') y batalla automática (paso 'pelea') ----------
let C=null,bloqueo=false,turbo=false,vel=1;
const N=5,CARR=[0,1,2,3,4],CULATA={n:'Culatazo',t:'arma',sub:'Cuerpo a cuerpo',v:'0',d:1};
const esp=ms=>turbo?Promise.resolve():new Promise(r=>setTimeout(r,ms/vel));
const son=f=>{if(!turbo)try{f()}catch(e){}};
const vivosZ=()=>C.zs.filter(Boolean),enMesa=()=>C.sold.filter(Boolean);
const mkZ=z=>({c:z,hp:z.vida,ya:false,imp:false,fuego:false});
function alistar(ids,general){
 let uid=0;const sol=general?[elGeneral()]:ids.map(id=>P.plantel.find(s=>s.id===id)).filter(Boolean);
 const ole=general?baraja(NIVELES[0].slice()).slice(0,T.genZ).map(zDef):oleada(P.salida);
 C={paso:'prep',general:!!general,mazo:baraja(P.mazo.map(n=>({...CAT[n],uid:++uid}))),mano:[],auto:[],muni:0,ronda:0,oleada:ole,zs:CARR.map(()=>null),
  sold:general?[null,null,sol[0],null,null]:CARR.map(i=>sol[i]||null),
  fueron:sol.slice(),sel:null,comida:0,agua:0,bajas:0,caidos:[],fin:null,total:0,retira:false,seco:{},cong:{},congVisto:{},parte:{}};
 C.total=C.oleada.length;
 sol.forEach(s=>{s.arma=null;s.equipo=null;s.tiros=0;C.parte[s.id]={hp0:s.hp,bajas:0,dano:0}});
 // el Científico pone su línea boca arriba: la ves antes de armar y acomodar a tus hombres
 for(const L of (general?[1,2,3]:CARR)){if(!C.oleada.length)break;C.zs[L]=mkZ(C.oleada.pop())}
 robar(T.robo);
 fase='combate';pintar();setTimeout(()=>hablaCientifico(D(...elige(CIENTIFICO))),turbo?0:500)}
// robas antes de salir: la munición se cuenta sola y las cartas que dicen «Roba» roban solas
function robar(n){for(let i=0;i<n&&C.mazo.length;i++){const c=C.mazo.pop();
 if(c.t==='mun'){C.muni+=parseInt(String(c.v).replace('+',''))||0;C.auto.push(c)}
 else if(c.t==='orden'&&!c.cura)C.auto.push(c);
 else C.mano.push(c);
 if(c.roba)n+=c.roba}}
const ranura=c=>c.sub==='Explosivo'||c.cura?'equipo':'arma';
function equipar(k,s){const c=C.mano[k];if(!c||!s)return;const r=ranura(c);
 C.mano.splice(k,1);if(s[r])C.mano.push(s[r]);s[r]=c;C.sel=null;
 const a=r==='arma'?afinidad(s,c):0;son(sGolpe);pintar();decir(s,frase(a>0?'buena':a<0?'mala':'neutra'))}
function quitar(s,r){if(s&&s[r]){C.mano.push(s[r]);s[r]=null;son(sVuelta);pintar()}}
function mover(i,j){[C.sold[i],C.sold[j]]=[C.sold[j],C.sold[i]];C.sel=null;son(sDesliz);pintar()}
const costoArma=(s,c)=>Math.max(0,(parseInt(c.v)||0)-(s.hab==='ahorrador'?10:0))+(c.sub!=='Cuerpo a cuerpo'&&c.sub!=='Explosivo'&&vivosZ().some(z=>z.c.gas)?10:0);
function afinidad(s,c){const g=grupo(c);return s.buena.includes(g)?1:s.mala.includes(g)?-1:0}
function danoBase(s,c,multi){const a=afinidad(s,c),R=RANGOS[s.rg],i=C?C.sold.indexOf(s):-1;
 const lado=s.hab==='camarada'&&i>=0?(C.sold[i-1]?1:0)+(C.sold[i+1]?1:0):0;
 return Math.max(1,c.d+(a>0?(multi?1:R.bono):a<0?(multi?-1:-2):0)+(s.hab==='dinamitero'&&grupo(c)==='exp'?2:0)+lado)}
// ---------- la batalla: la pelean ellos; tú la ves y puedes ordenar la retirada ----------
async function aLaBatalla(){
 if(bloqueo||!C||C.paso!=='prep'||!enMesa().length)return;bloqueo=true;C.paso='pelea';C.sel=null;
 C.fueron.forEach(s=>{s.salidas++;if(!s.general&&s.fatiga>=T.limite&&Math.random()<T.pCong)C.cong[s.id]=1});son(()=>sonarMus('batalla'));pintar();
 try{await esp(600);
  for(const L of CARR){const e=C.zs[L];if(e&&!C.fin)await alAparecer(L,e)}
  while(!acabo())await ronda();
 }finally{bloqueo=false}
 return C.fin}
function acabo(){
 if(C.fin)return true;
 if(!vivosZ().length&&!C.oleada.length){terminar('gano');return true}
 if(!enMesa().length){terminar('perdio');return true}
 return false}
// lo que hace un zombi al aparecer
async function alAparecer(L,e){const z=e.c;
 if(z.n==='Emboscador'&&C.muni>0){const q=Math.min(10,C.muni);C.muni-=q;aviso(D(`¡Emboscada! Pierdes ${q} de munición.`,`Ambush! You lose ${q} ammo.`));flash('z',L,'ataca');pintar();await esp(600)}
 if(z.n==='Corredor'&&enMesa().length){e.ya=true;await atacaZ(L)}
 if(C.zs[L]===e&&!C.fin){
  if(z.n==='Aullador'&&C.oleada.length&&CARR.some(i=>!C.zs[i])){aviso(D('El Aullador llama a otro.','The Howler calls another one.'));await entraZombi()}
  if(z.n==='Perro infectado'&&CARR.some(i=>!C.zs[i])){const i=C.oleada.findIndex(x=>x.n==='Perro infectado');if(i>=0){const [p]=C.oleada.splice(i,1);aviso(D('¡Jauría!','Pack!'));await entraZombi(p)}}}}
// refuerzo del Científico: entra frente a tu soldado más débil que tenga el carril libre
async function entraZombi(zf){
 const libres=CARR.filter(i=>!C.zs[i]);if(!libres.length||(!zf&&!C.oleada.length))return null;
 const z=zf||C.oleada.pop();libres.sort((a,b)=>(C.sold[a]?C.sold[a].hp:99)-(C.sold[b]?C.sold[b].hp:99));
 const L=libres[0],e=mkZ(z);C.zs[L]=e;
 son(()=>{sDesliz();setTimeout(()=>sonZ('aparece',z),250)});pintar();flash('z',L,'entra');await esp(520);
 await alAparecer(L,e);return e}
async function ronda(){
 C.ronda++;enMesa().forEach(s=>s.tiros=s.hab==='rapido'?2:1);pintar();await esp(C.ronda>1?550:150);
 // Centinelas: un disparo gratis a mitad de daño
 for(const i of CARR){const s=C.sold[i];if(!s||s.hab!=='guardia'||!s.arma||C.cong[s.id]||C.fin||!vivosZ().length)continue;
  decir(s,D('¡Lo tengo!','Got eyes on him!'));await pegar(s,s.arma,eligeBlanco(s),Math.ceil(danoBase(s,s.arma)/2));await esp(220)}
 // tus soldados, de izquierda a derecha
 for(const i of CARR){const s=C.sold[i];if(!s||C.fin)continue;if(!vivosZ().length)break;await turno(i,s)}
 if(acabo())return;
 await esp(350);
 // los zombis
 for(const L of CARR){const e=C.zs[L];if(!e||C.fin)continue;if(!enMesa().length)break;
  if(e.ya){e.ya=false;continue}
  if(e.c.n==='Bruto'&&(e.imp=!e.imp)){aviso(D('El Bruto toma impulso: la próxima ronda pega.','The Brute builds momentum: next round it hits.'));flash('z',L,'entra');await esp(450);continue}
  await atacaZ(L)}
 for(const L of CARR){const e=C.zs[L];if(e&&e.fuego){aviso(D('Se quema.','It burns.'));await golpeZ(L,3,null,true)}}
 const med=vivosZ().find(z=>z.c.n==='Médico infectado');if(med){const h=vivosZ().filter(z=>z.hp<z.c.vida).sort((a,b)=>(b.c.vida-b.hp)-(a.c.vida-a.hp))[0];if(h){h.hp=Math.min(h.c.vida,h.hp+3);flotar('z',C.zs.indexOf(h),'+3','#8CFF6E');pintar();await esp(300)}}
 for(const s of enMesa())if(s.hab==='sanitario'){const h=enMesa().filter(x=>x.hp<x.hpMax).sort((a,b)=>a.hp-b.hp)[0];if(h){h.hp++;flotar('s',C.sold.indexOf(h),'+1','#8CFF6E');pintar();await esp(250)}}
 if(acabo())return;
 if(C.retira||C.ronda>=40)return terminar('retiro');
 // refuerzos: 1 por ronda (2 desde la salida 4); si la mesa quedó limpia, entra uno seguro
 for(let k=0;k<(P.salida>=4?T.ref4:T.ref);k++)if(C.oleada.length&&!C.fin)await entraZombi();
 if(!vivosZ().length&&C.oleada.length&&!C.fin)await entraZombi();
 pintar()}
// el turno de un soldado: se cura si lleva botiquín y va a la mitad, lanza su explosivo, y dispara
async function turno(i,s){
 if(C.cong[s.id]){if(!C.congVisto[s.id]){C.congVisto[s.id]=1;pintar();decir(s,D('No… no puedo…',"I… I can't…"));aviso(D(`${nomS(s)} se quedó congelado: no va a pelear.`,`${nomS(s)} froze up: he won't fight.`));await esp(900)}return}
 const q=s.equipo;
 if(q&&q.cura&&s.hp<=s.hpMax/2){s.equipo=null;consumir(q);s.hp=Math.min(s.hpMax,s.hp+q.cura);pintar();flotar('s',i,'+'+q.cura,'#8CFF6E');decir(s,frase('cura'));son(sGolpe);await esp(500)}
 else if(q&&q.sub==='Explosivo'&&(OBJ[q.n]!=='todos'||vivosZ().length>=2||!C.oleada.length)){
  s.equipo=null;consumir(q);pintar();son(()=>sfx(q.llamas?'arma-molotov':'arma-granada'));flash('s',i,'dispara');await esp(380);const d=danoBase(s,q);
  if(OBJ[q.n]==='todos'){for(const L of CARR)if(C.zs[L])await golpeZ(L,d,s)}
  else{const L=eligeBlanco(s);if(!(await golpeZ(L,d,s))&&q.llamas&&C.zs[L])C.zs[L].fuego=true}
  await esp(250)}
 while(s.tiros>0&&C.sold[i]===s&&!C.fin&&vivosZ().length){
  if(!(await disparar(s))){s.tiros=0;await pegar(s,CULATA,eligeBlanco(s),T.culata);await esp(200);break} // sin arma o sin balas: a golpes
  await esp(220)}}
// a quién ataca un zombi: al de la bengala roja si lo tiene a un carril; si no, al soldado de su carril; si no hay, al más cercano
function blanco(L){const b=CARR.filter(i=>C.sold[i]&&C.sold[i].hab==='bengala'&&Math.abs(i-L)<=1).sort((a,b)=>Math.abs(a-L)-Math.abs(b-L)||C.sold[a].hp-C.sold[b].hp);if(b.length)return b[0];
 const c=CARR.filter(i=>C.sold[i]).sort((a,b)=>Math.abs(a-L)-Math.abs(b-L)||C.sold[a].hp-C.sold[b].hp);return c.length?c[0]:-1}
async function atacaZ(L){
 const e=C.zs[L];if(!e)return;const i=blanco(L);if(i<0)return;const s=C.sold[i];
 const of=e.c.n!=='Oficial infectado'&&vivosZ().some(z=>z.c.n==='Oficial infectado')?1:0;
 const d=Math.max(0,e.c.atq+of-(s.hab==='duro'?1:0));
 flash('z',L,'ataca');son(()=>sonZ('ataca',e.c));await esp(260);
 await herir(i,d)}
async function herir(i,d){
 const s=C.sold[i];if(!s)return;s.hp=Math.max(0,s.hp-d);C.parte[s.id].dano+=d;flotar('s',i,'-'+d,'#ff6a4a');flash('s',i,'golpe');pintar();
 if(s.hp<=0){decir(s,frase('cae'));await esp(650);const arma=s.arma;C.sold[i]=null;s.arma=null;s.equipo=null;C.caidos.push(s);P.plantel=P.plantel.filter(x=>x!==s);son(()=>sfx('muere'));pintar();await esp(250);
  if(s.hab==='voluntad'&&!C.fin){ // última voluntad: deja su arma al de al lado que no tenga, y su granada estalla
   const v=[i-1,i+1].filter(j=>C.sold[j]&&!C.sold[j].arma);
   if(arma&&v.length){const j=elige(v),o=C.sold[j];o.arma=arma;pintar();flash('s',j,'entra');decir(o,D('Yo termino por ti.',"I'll finish it for you."));await esp(450)}
   if(vivosZ().length){aviso(D(`Última voluntad de ${nomS(s)}: su granada estalla.`,`${nomS(s)}'s last will: his grenade goes off.`));son(()=>sfx('arma-granada'));await esp(300);for(const L of CARR)if(C.zs[L])await golpeZ(L,4,s)}}}
 else if(d>0){if(Math.random()<.5)decir(s,frase('herido'));await esp(300)}}
// daño a un zombi
async function golpeZ(L,d,quien,perfora){
 const e=C.zs[L];if(!e)return false;if(e.c.blindaje&&!perfora)d=Math.max(0,d-e.c.blindaje);
 e.hp-=d;flotar('z',L,'-'+d,'#ffd27a');flash('z',L,'golpe');son(()=>sfx('golpe'));pintar();
 if(e.hp>0)return false;
 C.zs[L]=null;C.bajas++;const u=((e.c.med||1)>=3?T.botinF:T.botin)+(quien&&quien.hab==='carronero'?1:0);let co=0;for(let k=0;k<u;k++)if(Math.random()<.5)co++;const ag=u-co;C.comida+=co;C.agua+=ag;if(quien){quien.bajas++;C.parte[quien.id].bajas++}
 son(()=>sonZ('muere',e.c));flotar('z',L,(co?'+'+co+' '+D('COMIDA','FOOD')+' ':'')+(ag?'+'+ag+' '+D('AGUA','WATER'):''),'#e0b84a');pintar();await esp(380);
 if(e.c.zapador){aviso(D('¡El Zapador explota!','The Sapper explodes!'));son(()=>sfx('arma-granada'));const i=blanco(L);if(i>=0)await herir(i,3);for(const o of CARR)if(C.zs[o])await golpeZ(o,3,null)}
 if(e.c.n==='Soldado infectado'&&C.oleada.length&&!C.fin){aviso(D('¡Sale otro de la horda!','Another one comes out!'));await entraZombi()}
 return true}
async function pegar(s,c,L,d){
 son(()=>sfx(SON_ARMA[c.n]||(c===CULATA?'arma-cuchillo':'arma-garand')));flash('s',C.sold.indexOf(s),'dispara');await esp(180);
 const e=C.zs[L];if(!e)return;const d2=d+(s.hab==='sangrefria'&&e.hp===e.c.vida?2:0);
 const mato=await golpeZ(L,d2,s);
 if(mato){if(Math.random()<.5&&s.hp>0)decir(s,frase('mata'));if(c.robaMata){C.muni+=10;flotar('s',C.sold.indexOf(s),'+10 '+D('MUN','AMMO'),'#8CFF6E');pintar()}}
 else if(c.llamas&&C.zs[L])C.zs[L].fuego=true}
// a quién le dispara un soldado: al azar, salvo que su habilidad le dé criterio (los empates, al azar)
function eligeBlanco(s){
 const v=CARR.filter(i=>C.zs[i]);if(!v.length)return -1;
 const mas=f=>{const m=Math.max(...v.map(f));return elige(v.filter(i=>f(i)===m))},yo=C.sold.indexOf(s);
 if(s.hab==='rematador')return mas(i=>-C.zs[i].hp);
 if(s.hab==='cazador')return mas(i=>C.zs[i].hp/C.zs[i].c.vida*1000+C.zs[i].hp);
 if(s.hab==='selecto')return mas(i=>C.zs[i].c.atq);
 if(s.hab==='frente'&&C.zs[yo])return yo;
 if(s.hab==='protector'){const h=CARR.filter(i=>C.sold[i]).sort((a,b)=>C.sold[a].hp-C.sold[b].hp)[0],a=v.filter(i=>blanco(i)===h);if(a.length)return elige(a)}
 return elige(v)}
// un disparo de un soldado; devuelve false si no pudo (sin arma, sin balas o sin blanco)
async function disparar(s){
 const c=s.arma;if(!c||s.tiros<=0||!vivosZ().length)return false;
 const costo=costoArma(s,c);if(costo>C.muni){if(!C.seco[s.id]){C.seco[s.id]=1;decir(s,frase('sinbalas'));await esp(350)}return false}
 C.muni-=costo;s.tiros--;const L=eligeBlanco(s),obj=OBJ[c.n];
 if(obj==='todos'){for(const i of CARR)if(C.zs[i])await pegar(s,c,i,danoBase(s,c))}
 else if(obj==='azar3'){for(let k=0;k<3;k++){const v=CARR.filter(i=>C.zs[i]);if(!v.length)break;await pegar(s,c,elige(v),danoBase(s,c,true))}}
 else if(obj==='fila2'){const otros=CARR.filter(i=>i!==L&&C.zs[i]),otro=otros.length?elige(otros):null;await pegar(s,c,L,danoBase(s,c));if(otro!=null&&C.zs[otro])await pegar(s,c,otro,danoBase(s,c))}
 else await pegar(s,c,L,danoBase(s,c));
 return true}
// cuánta munición gastan tus soldados en una ronda y a quién le alcanza con la de ahora
function planFuego(){let m=C.muni,pide=0;const tiros={};
 for(const s of C.sold){if(!s||!s.arma)continue;const k=costoArma(s,s.arma),n=s.hab==='rapido'?2:1;tiros[s.id]=0;for(let t=0;t<n;t++){pide+=k;if(k<=m){m-=k;tiros[s.id]++}}}
 return {tiros,pide}}
function consumir(c){const i=P.mazo.indexOf(c.n);if(i>=0)P.mazo.splice(i,1)}
let premio=null,noc=null;
function terminar(res){
 C.fin=res;const gano=res==='gano',gen=C.general;
 // el parte: cómo le fue a cada uno
 const parte=C.fueron.map(s=>({nom:nomS(s),rg:s.rg,cayo:C.caidos.includes(s),hp:s.hp,hpMax:s.hpMax,...C.parte[s.id],cong:!!C.congVisto[s.id]}));
 C.fueron.forEach(s=>{s.arma=null;s.equipo=null});
 const bono=gano?(gen?T.genBono:T.bonoGana):0,co=gano?C.comida+bono:Math.floor(C.comida/2),ag=gano?C.agua+bono:Math.floor(C.agua/2);
 P.comida+=co;P.agua+=ag;
 premio={res,gano,gen,comida:co,agua:ag,caidos:C.caidos.slice(),bajas:C.bajas,rondas:C.ronda,parte,cartas:[],recluta:null,fueron:C.fueron.map(s=>s.id)};
 if(gen){const g=C.fueron[0];P.gen.hp=Math.max(0,g.hp);if(C.caidos.includes(g))P.fin={dia:P.dia,ganadas:P.ganadas}}
 else{
  // el cansancio de la batalla; ver caer a un compañero pesa más
  C.fueron.forEach(s=>{if(!C.caidos.includes(s))s.fatiga=Math.min(T.fatMax,(s.fatiga||0)+T.fat+(C.caidos.length?T.fatCae:0))});
  if(gano){P.salida++;P.ganadas++;premio.cartas=baraja(PREMIOS.slice()).slice(0,3);
   if(P.plantel.length<8&&Math.random()<.45){const libres=Object.keys(HEROES_BETA).filter(id=>!P.plantel.some(s=>s.heroe===id));
    premio.recluta=libres.length&&Math.random()<.12?genHeroe(elige(libres)):genSoldado();P.plantel.push(premio.recluta);premio.fueron.push(premio.recluta.id)}}}
 guardar();fase='fin';son(()=>sonarMus(gano?'victoria':'derrota'));pintar()}
// ---------- la noche: comen y beben, descansan, y el que ya no puede más se quiebra ----------
function noche(fueronIds){
 const fue=new Set(fueronIds||[]),need=consumo(),R={dia:P.dia,need,comio:Math.min(P.comida,need),bebio:Math.min(P.agua,need),muertos:[],huyen:[],encierran:[],salen:[],reemplazos:[],curados:0};
 const falta=(P.comida<need?1:0)+(P.agua<need?1:0);R.sinComida=P.comida<need;R.sinAgua=P.agua<need;
 P.comida-=R.comio;P.agua-=R.bebio;
 for(const s of P.plantel.slice()){
  if(falta){s.hp-=falta;if(s.hp<=0){P.plantel=P.plantel.filter(x=>x!==s);R.muertos.push(nomS(s));continue}}
  else{const h=Math.min(s.hpMax,s.hp+(fue.has(s.id)?T.vuelta:T.descanso));if(h>s.hp)R.curados++;s.hp=h}
  if(!fue.has(s.id)){
   if(s.enc>0){s.enc--;if(!s.enc){s.fatiga=2;R.salen.push(nomS(s))}}
   else s.fatiga=Math.max(0,(s.fatiga||0)-T.rep)}
  // colapso: ya no puede más
  if(s.fatiga>=T.fatMax&&!s.enc){
   if(Math.random()<T.pHuye){P.plantel=P.plantel.filter(x=>x!==s);R.huyen.push(nomS(s))}
   else{s.enc=T.encierro;R.encierran.push(nomS(s))}}}
 P.gen.hp=falta?Math.max(1,P.gen.hp-falta):Math.min(T.genHp,P.gen.hp+T.genCura);
 while(P.plantel.length<T.minPl){const r=genSoldado(Math.random()<.5?'D':'E');P.plantel.push(r);R.reemplazos.push(nomS(r))}
 P.dia++;guardar();noc=R;fase='noche';C=null;premio=null;escuadra=[];son(()=>sonarMus('menu'));pintar()}
const disponibles=()=>P.plantel.filter(s=>!s.enc);
const urgeGeneral=()=>P.comida<consumo()||P.agua<consumo();

// ---------- pantalla ----------
let fase='lobby',escuadra=[],zoom=null;const MAX_ESC=5;
const css=document.createElement('style');
css.textContent=`
#mBeta{position:relative;border-color:#5bd43f;color:#d9f5cf}
#mBeta small{position:absolute;right:8px;top:-8px;font:400 9px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.18em;background:#5bd43f;color:#0b1408;padding:2px 6px 1px;border-radius:2px}
.cel #menu .btns{gap:7px;margin-top:10px}.cel #menu .btnG{min-height:38px}.cel #menu .idiomas.menu .bIdioma{min-height:34px}
#beta{position:fixed;inset:0;z-index:5000;display:none;flex-direction:column;background:#0c0f09 url(fondo.jpg) center/cover;color:#EDE3CF;font-family:'Source Sans 3',sans-serif;user-select:none;-webkit-user-select:none;overflow:hidden}
#beta::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,14,6,.72),rgba(6,8,5,.5) 45%,rgba(6,8,5,.78));pointer-events:none}
#beta.on{display:flex}#beta>*{position:relative}
#beta .st{font-family:'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em}
#bBarra{display:flex;align-items:center;gap:10px;padding:8px 12px;flex:none}
#bBarra .tit{font:400 15px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.16em}#bBarra .tit b{color:#8CFF6E;font-weight:400}
#bBarra .chipB{font:400 12px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;background:rgba(10,12,8,.88);border:1px solid #3f5a2e;padding:6px 10px 4px;white-space:nowrap}
#bBarra .chipB b{color:#8CFF6E;font-weight:400;font-size:15px}#bBarra .chipB.mal{border-color:#d23a26}#bBarra .chipB.mal b{color:#ff8a6a}#bBarra .esp{flex:1}
#beta button.bb{font:400 12px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#EDE3CF;background:rgba(16,11,9,.9);border:1px solid #6b5a3a;border-radius:2px;min-height:36px;padding:0 12px;cursor:pointer}
#beta button.bb.rojo{background:#5a1a12;border-color:#d23a26;color:#fff}#beta button.bb:disabled{opacity:.4}
#bCuerpo{flex:1;min-height:0;display:flex;flex-direction:column}
/* ---- búnker (lobby) ---- */
.bLobby{flex:1;min-height:0;overflow:auto;padding:4px 14px 14px}
.bLobby h3{margin:6px 0 2px;font:400 clamp(18px,3vw,26px) 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em}
.bLobby p{margin:0 0 10px;font-size:14px;color:#cfc4ad;max-width:74ch}
.bPlantel{display:flex;flex-wrap:wrap;gap:12px}
.bLob{display:flex;flex-direction:column;gap:5px;align-items:stretch}
.bLob .bC{--hw:var(--lw);--k:var(--kl)}.bLob .bC:hover{transform:none}
.bLob.on .bC{box-shadow:0 0 0 3px #8CFF6E,0 0 22px rgba(140,255,110,.45)}
.bLob .marca{font:400 10px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.16em;text-align:center;color:#6f7a5f}.bLob.on .marca{color:#8CFF6E}
.bAcc{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-top:12px}
.bPie{flex:none;margin:0;padding:8px 14px 10px;background:rgba(8,10,6,.9);border-top:1px solid #3a3324}
.cel .bPie{padding:5px 10px 6px;gap:6px}.cel .bPie .st{display:none}
.bLob.no .bC{filter:grayscale(.8) brightness(.6);cursor:default}.bLob.no .marca{color:#ff8a6a}.bLob.lim .marca{color:#ffb14a}
.bRec{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 10px}.bRec .chipB{font:400 12px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.12em;background:rgba(10,12,8,.88);border:1px solid #3f5a2e;padding:7px 11px 5px}.bRec .chipB b{color:#8CFF6E;font-weight:400;font-size:16px}.bRec .chipB.mal{border-color:#d23a26}.bRec .chipB.mal b{color:#ff8a6a}.bRec .chipB i{font-style:normal;color:#a8997e;font-size:10px}
.bNoche p{font-size:15px}.bNoche p.t{color:#a8997e;font-size:12px;letter-spacing:.14em;margin-top:12px}
/* ---- combate ---- */
.bMesa{flex:1;min-height:0;display:grid;grid-template-rows:auto auto 1fr;gap:1.1vh;padding:0 10px 6px}
.bMesa.pelea{grid-template-rows:auto auto;align-content:center;gap:2vh}
.bK.beng{box-shadow:0 0 0 3px #ff3b2a,0 0 26px rgba(255,60,40,.75);animation:bBeng 1.1s ease-in-out infinite alternate}
@keyframes bBeng{from{box-shadow:0 0 0 2px #ff3b2a,0 0 12px rgba(255,60,40,.45)}to{box-shadow:0 0 0 3px #ff5a3a,0 0 30px rgba(255,70,40,.9)}}
.bK.selS{box-shadow:0 0 0 3px #8CFF6E,0 0 22px rgba(140,255,110,.55);transform:translateY(-4%)}
.bNota{font:400 11px/1.5 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;color:#cfc4ad;text-align:right;max-width:34vw}.bNota b{color:#8CFF6E;font-weight:400}.bNota i{color:#a8997e;font-style:normal;display:block}
.bParte{margin:6px 0 10px;border-top:1px solid #3a3324}.bParte div{display:flex;gap:10px;align-items:baseline;justify-content:space-between;padding:5px 0;border-bottom:1px solid #3a3324;font-size:14px}.bParte span{color:#a8997e}.bParte .mal b{color:#ff8a6a}
.bFila{display:flex;justify-content:center;align-items:flex-end;gap:var(--gap);position:relative}
.bL{width:var(--lw2);display:flex;justify-content:center;flex:none}
.bZ,.bK{position:relative;width:var(--zw);height:calc(var(--zw)*1.4);--k:var(--kz);border-radius:calc(var(--zw)*.05);overflow:hidden;cursor:pointer;box-shadow:0 6px 16px rgba(0,0,0,.6);flex:none}
.bZ.vacio,.bK.vacio{background:rgba(10,14,8,.45);border:1px dashed #33402a;box-shadow:none;cursor:default;display:flex;align-items:center;justify-content:center;color:#6f7a5f;font:400 10px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;text-align:center}
.bK.vacio.pon{border-color:#8CFF6E;color:#8CFF6E;cursor:pointer;animation:bPulso 1s ease-in-out infinite alternate}
.bK.dest{box-shadow:0 0 0 3px #8CFF6E,0 0 20px rgba(140,255,110,.5);animation:bPulso 1s ease-in-out infinite alternate}
.bK.listo{box-shadow:0 0 0 3px #e0b84a,0 0 18px rgba(224,184,74,.45)}.bK.hecho{filter:brightness(.62)}
.bEtq{position:absolute;left:50%;top:44%;transform:translate(-50%,-50%) rotate(-6deg);font:400 calc(var(--zw)*.1) 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.08em;background:rgba(10,12,8,.92);border:1px solid #a8997e;color:#EDE3CF;padding:3px 7px 1px;white-space:nowrap;pointer-events:none}.bEtq.mal{border-color:#d23a26;color:#ff8a6a}
.bDer .pide{font:400 10px/1.35 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.12em;color:#a8997e;text-align:right}.bDer .pide.mal{color:#ff8a6a}
.bZ.fuego{box-shadow:0 0 0 3px #ff7a2a,0 0 26px rgba(255,110,30,.8)}
.bZ .vz{position:absolute;left:0;right:0;bottom:0;background:rgba(6,8,5,.92);font:400 calc(var(--zw)*.1) 'Allerta Stencil',Oswald,sans-serif;text-align:center;padding:3px 0 1px;color:#8CFF6E;letter-spacing:.06em}
.bZ .vz u{display:block;height:3px;background:#e0463a;text-decoration:none}
.bZ .a{position:absolute;left:50%;transform:translateX(-50%);bottom:calc(var(--zw)*.17);font:400 calc(var(--zw)*.085) 'Allerta Stencil',Oswald,sans-serif;background:rgba(90,26,18,.95);border:1px solid #d23a26;padding:2px 5px 0;color:#fff;max-width:92%;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bDer{position:absolute;right:0;bottom:0;display:flex;flex-direction:column;gap:6px;align-items:flex-end;max-width:var(--der)}
.bDer .mun{font:400 13px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;background:rgba(10,12,8,.9);border:1px solid #3f5a2e;padding:7px 12px 5px}.bDer .mun b{color:#8CFF6E;font-weight:400;font-size:20px}
.bMano{display:flex;justify-content:space-between;align-items:flex-end;gap:8px;padding-bottom:2px;min-height:0}
.bGrupo{display:flex;align-items:flex-end;gap:calc(var(--hw)*-.14);min-width:0}.bGrupo.der{justify-content:flex-end}
.bLadoM{display:flex;align-items:flex-end;gap:10px;min-width:0}
.bC{position:relative;width:var(--hw);height:calc(var(--hw)*1.4);--k:var(--kh);border-radius:calc(var(--hw)*.05);overflow:hidden;cursor:pointer;box-shadow:0 6px 14px rgba(0,0,0,.6);flex:none;transition:transform .12s}
.bC:hover{transform:translateY(-6%)}.bC.sel{transform:translateY(-14%);box-shadow:0 0 0 3px #8CFF6E,0 10px 22px rgba(0,0,0,.7);z-index:5}
.bPilaC{display:flex;flex-direction:column;align-items:center;gap:3px;flex:none;font:400 9px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.14em;color:#a8997e;text-align:center}
.bPilaC b{font-weight:400;color:#EDE3CF}
.bDor{position:relative;width:calc(var(--hw)*.72);height:calc(var(--hw)*1.008);border-radius:calc(var(--hw)*.04);overflow:hidden;background:#5a2018 url(dorso.jpg) center/100% 100% no-repeat;box-shadow:2px 2px 0 #1a1410,4px 4px 0 #0d0a08,0 6px 12px rgba(0,0,0,.6)}
.bDor.sol{filter:hue-rotate(60deg) saturate(.7) brightness(.85)}.bDor.vac{opacity:.25;box-shadow:none}
#bZoom{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:60;width:var(--zo);height:calc(var(--zo)*1.4);--k:var(--kzo);border-radius:14px;overflow:hidden;box-shadow:0 20px 70px #000,0 0 0 100vmax rgba(0,0,0,.55);display:none;cursor:pointer}
#bZoom.on{display:block}
#bAviso{position:absolute;left:50%;top:8px;transform:translateX(-50%);z-index:50;background:rgba(12,10,8,.94);border:1px solid #e0b84a;color:#EDE3CF;font:400 12px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em;padding:7px 12px 5px;opacity:0;transition:opacity .25s;pointer-events:none;max-width:86vw;text-align:center}
#bCien{position:absolute;right:10px;top:0;z-index:40;max-width:min(21vw,260px);background:rgba(10,14,8,.92);border:1px solid #5bd43f;padding:8px 10px;font:400 12px/1.35 'Special Elite',monospace;color:#d9f5cf;opacity:0;transition:opacity .4s;pointer-events:none}
#bCien b{display:block;font:400 10px 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.2em;color:#8CFF6E;margin-bottom:3px}
.bGlobo{position:absolute;z-index:45;transform:translate(-50%,-100%);background:#EDE3CF;color:#17130f;font:600 12px/1.25 'Source Sans 3',sans-serif;padding:6px 9px;border-radius:8px;max-width:200px;text-align:center;box-shadow:0 4px 12px rgba(0,0,0,.6);pointer-events:none;animation:bGlobo 2.1s ease-out forwards}
.bGlobo::after{content:"";position:absolute;left:50%;bottom:-6px;margin-left:-6px;border:6px solid transparent;border-top-color:#EDE3CF;border-bottom:0}
.bFlota{position:absolute;z-index:46;transform:translate(-50%,-50%);font:400 22px 'Allerta Stencil',Oswald,sans-serif;text-shadow:0 2px 0 #000,0 0 10px #000;pointer-events:none;animation:bFlota 1s ease-out forwards;white-space:nowrap}
@keyframes bGlobo{0%{opacity:0;margin-top:8px}10%{opacity:1;margin-top:0}85%{opacity:1}100%{opacity:0}}
@keyframes bFlota{0%{opacity:0;margin-top:0}15%{opacity:1}100%{opacity:0;margin-top:-46px}}
@keyframes bPulso{from{box-shadow:0 0 0 1px rgba(140,255,110,.2)}to{box-shadow:0 0 0 3px rgba(140,255,110,.55)}}
.fx-golpe{animation:bSacude .3s}.fx-entra{animation:bEntra .45s ease-out}.fx-ataca{animation:bAtaca .3s}.fx-dispara{animation:bDispara .22s}
@keyframes bSacude{25%{transform:translateX(-6px);filter:brightness(1.8)}50%{transform:translateX(5px)}75%{transform:translateX(-3px)}}
@keyframes bEntra{from{opacity:0;transform:translateY(-18px) scale(.9)}}
@keyframes bAtaca{50%{transform:translateY(14px) scale(1.05)}}@keyframes bDispara{50%{transform:translateY(-8px);filter:brightness(1.6)}}
/* ---- panel de fin ---- */
.bPanel{position:absolute;inset:0;z-index:70;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.72);padding:12px}
.bPanel .caja{max-width:720px;width:100%;max-height:94%;overflow:auto;background:rgba(12,14,9,.97);border:1px solid #5a4a30;padding:18px 20px}
.bPanel h3{margin:0 0 8px;font:400 clamp(20px,4vw,30px) 'Allerta Stencil',Oswald,sans-serif;letter-spacing:.1em}
.bPanel p{margin:0 0 8px;font-size:14px;color:#d8ccb4}.bPanel .mal{color:#ff8a6a}.bPanel .bien{color:#8CFF6E}
.bPrem{display:flex;gap:12px;justify-content:center;margin:10px 0}.bPrem .bC{--hw:var(--pw);--k:var(--kp)}.bPrem .bC:hover{transform:translateY(-3%)}
.cel #bBarra{padding:4px 10px}.cel #bBarra .tit{font-size:11px}.cel #bBarra .chipB{font-size:10px;padding:4px 7px 2px}.cel #beta button.bb{min-height:30px;font-size:10px;padding:0 9px}
.cel .bMesa{gap:.6vh}.cel .bGlobo{font-size:10px;max-width:150px}.cel .bFlota{font-size:16px}.cel .bLobby p{font-size:12px}`;
document.head.appendChild(css);
const raiz=document.createElement('div');raiz.id='beta';document.body.appendChild(raiz);

const TONOS=['#c9a27e','#b98d66','#e0b99a','#8d6a4c','#d7ae8a','#a87c5a'];
const RGC={G:'#F2D36B',S:'#E6BC3F',A:'#D9DCE0',B:'#C98A4B',C:'#8F9498',D:'#7d7363',E:'#6a5a4a'},PA='position:absolute;';
const gruposTxt=a=>a.map(g=>D(...GRUPOS[g])).join(', ');
const habTxt=s=>s.hab?D(HABS[s.hab][0],HABS[s.hab][1]):'';
// la carta de un soldado: mismo tamaño y armazón que las demás cartas (500×700), en verde caqui
function cartaSoldado(s,mesa){
 const st="'Allerta Stencil',Oswald,sans-serif",col=RGC[s.rg],nom=nomS(s),c=mesa?s.arma:null,nf=nom.length>19?20:nom.length>15?23:27;
 const arte=s.img?`<div style="${PA}left:46px;top:110px;width:408px;height:304px;background:url(${s.img}) center 22%/cover"></div>`
  :`<svg viewBox="0 0 64 48" preserveAspectRatio="xMidYMid slice" style="${PA}left:46px;top:110px;width:408px;height:304px"><rect width="64" height="48" fill="#232a1d"/><path d="M10 56c0-15 10-22 22-22s22 7 22 22z" fill="#4d5a35"/><circle cx="32" cy="22" r="11" fill="${TONOS[s.tono%6]}"/><path d="M18 19c0-9 6-15 14-15s14 6 14 15c-5-3-23-3-28 0z" fill="#3c4a2a"/><path d="M16 20h32v2.600H16z" fill="#2c371f"/><circle cx="28" cy="24" r="1.300" fill="#1a1410"/><circle cx="36" cy="24" r="1.300" fill="#1a1410"/><path d="M28.500 29q3.500 ${1+s.tono%3} 7 0" stroke="#1a1410" stroke-width="1.100" fill="none"/></svg>`;
 let arma='',dano='';
 if(c){const a=afinidad(s,c),ca=a>0?'#8CFF6E':a<0?'#ff8a6a':'#e0b84a',tri=OBJ[c.n]==='azar3',d=danoBase(s,c,tri);
  arma=`<div style="${PA}left:46px;top:330px;width:408px;height:84px;background:rgba(8,10,7,.93);border-top:4px solid ${ca};display:flex;flex-direction:column;justify-content:center;padding:2px 14px 0;color:${ca}"><span style="font:400 27px ${st};letter-spacing:.04em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(tr(c.n))}</span><span style="font:600 23px 'Source Sans 3',sans-serif;color:#EDE3CF">${costoArma(s,c)} ${D('de munición','ammo')}${s.hab==='rapido'?' ×2':''} · ${miraTxt(s)}</span></div>`;
  dano=`<div style="${PA}left:64px;top:596px;width:76px;height:76px;display:flex;align-items:center;justify-content:center"><div style="${PA}left:12px;top:12px;width:52px;height:52px;transform:rotate(45deg);background:#0d0a08;border:3px solid ${ca}"></div><span style="position:relative;font:400 ${tri?22:30}px/1 ${st};color:#ff6a4a">${d}${tri?'×3':''}</span></div>`}
 const q=mesa?s.equipo:null,mochila=q?`<div style="${PA}left:46px;top:110px;width:408px;height:44px;background:rgba(8,10,7,.9);border-bottom:3px solid #e0b84a;display:flex;align-items:center;padding:3px 14px 0;font:400 21px ${st};letter-spacing:.06em;color:#e0b84a;white-space:nowrap;overflow:hidden">${D('LLEVA','CARRIES')}: ${esc(tr(q.n))}</div>`:'';
 const txt=`${s.buena.length?`<span style="color:#1f5a12"><b>${D('Bueno con','Good with')}:</b> ${gruposTxt(s.buena)}.</span>`:''}${s.mala.length?` <span style="color:#8a2414"><b>${D('Torpe con','Clumsy with')}:</b> ${gruposTxt(s.mala)}.</span>`:''}<br>${s.hab?`<b>${habTxt(s)}:</b> ${D(HABS[s.hab][2],HABS[s.hab][3])}`:D('Sin habilidad especial.','No special ability.')}`;
 return `<div class="in">
 <div style="${PA}inset:0;background:#3a3a22 url(marco.jpg) center/100% 100%;filter:sepia(.9) hue-rotate(12deg) saturate(.95) brightness(1.02)"></div>
 <div style="${PA}inset:0;border-radius:25px;box-shadow:inset 0 0 0 5px ${col}${s.rg==='S'?',inset 0 0 26px rgba(230,188,63,.55)':''}"></div>
 <div style="${PA}left:112px;top:38px;width:334px;height:54px;background:rgba(14,13,9,.92);border:2px solid #000;border-radius:3px;box-shadow:0 3px 8px rgba(0,0,0,.55),inset 0 0 0 1px ${col};display:flex;align-items:center;padding:4px 14px 0;font:400 ${nf}px ${st};letter-spacing:.04em;text-transform:uppercase;white-space:nowrap;color:#EDE3CF;overflow:hidden">${esc(nom)}</div>
 <div style="${PA}left:30px;top:24px;width:84px;height:84px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#2a2a20,#0d0d08 70%);border:4px solid ${col};box-shadow:0 4px 10px rgba(0,0,0,.6),inset 0 0 0 2px #000;display:flex;align-items:center;justify-content:center;font:400 46px/1 ${st};color:${col};padding-top:6px">${s.rg}</div>
 <div style="${PA}left:42px;top:106px;width:416px;height:312px;background:#1a1f15;border:4px solid #0b0908;box-shadow:0 4px 12px rgba(0,0,0,.6)"></div>${arte}${arma}${mochila}
 <div style="${PA}left:42px;top:426px;width:416px;height:38px;background:rgba(10,10,7,.94);border:2px solid #000;display:flex;align-items:center;justify-content:space-between;padding:3px 12px 0;font:400 15px ${st};letter-spacing:.16em;text-transform:uppercase;color:#EDE3CF">
  <span style="display:flex;align-items:center;gap:10px"><i style="width:14px;height:14px;background:#8a9a4a;border:2px solid #EDE3CF;display:inline-block"></i>${s.general?D('GENERAL','GENERAL'):D('SOLDADO','SOLDIER')}</span><span style="color:${col}">${s.general?D('TÚ','YOU'):D('RANGO','RANK')+' '+s.rg}</span></div>
 <div style="${PA}left:50px;top:470px;width:400px;height:154px;background:linear-gradient(175deg,#dcd7b8,#bdb891);border-radius:2px;box-shadow:0 4px 10px rgba(0,0,0,.55),inset 0 0 22px rgba(90,100,50,.35);transform:rotate(-.5deg);padding:12px 20px 26px;font:600 18px/22px 'Source Sans 3',sans-serif;color:#1d1a11;text-align:center;display:flex;align-items:center;justify-content:center"><span>${txt}</span></div>
 ${dano}
 <div style="${PA}left:360px;top:596px;width:76px;height:76px;display:flex;align-items:center;justify-content:center"><div style="${PA}left:6px;top:6px;width:64px;height:64px;border-radius:50%;background:#0d0a08;border:3px solid ${s.hp<=2?'#e0463a':'#5bd43f'}"></div><span style="position:relative;font:400 ${s.hp<s.hpMax?22:28}px/1 ${st};color:${s.hp<=2?'#ff6a4a':'#8CFF6E'}">${s.hp}${s.hp<s.hpMax?'/'+s.hpMax:''}</span></div>
 ${s.general?'':`<div style="${PA}left:142px;top:616px;width:216px;height:50px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px"><span style="font:400 13px ${st};letter-spacing:.16em;color:#cfc4ad;text-shadow:0 1px 2px #000">${D('CANSANCIO','FATIGUE')}</span><span style="display:flex;gap:5px">${Array.from({length:T.fatMax},(_,k)=>`<i style="width:25px;height:16px;border:2px solid #0b0908;background:${k<(s.fatiga||0)?((s.fatiga||0)>=T.limite?'#e0463a':'#e0b84a'):'#2a2a20'}"></i>`).join('')}</span></div>`}
 </div>`}
function fichaLobby(s){const on=escuadra.includes(s.id),lim=(s.fatiga||0)>=T.limite;
 const marca=s.enc?D(`ENCERRADO · ${s.enc} ${s.enc===1?'DÍA':'DÍAS'}`,`LOCKED IN · ${s.enc} ${s.enc===1?'DAY':'DAYS'}`):on?(lim?D('✔ VA, PERO ESTÁ AL LÍMITE','✔ GOING, BUT ON THE EDGE'):D('✔ VA A LA SALIDA','✔ GOING OUT')):lim?D('AL LÍMITE · NECESITA DESCANSO','ON THE EDGE · NEEDS REST'):D('SE QUEDA A DESCANSAR','STAYS TO REST');
 return `<div class="bLob ${on?'on':''} ${s.enc?'no':''} ${lim?'lim':''}"><div class="bC" data-a="esc" data-id="${s.id}">${cartaSoldado(s)}</div><div class="marca">${marca}</div><button class="bb" data-a="ver" data-id="${s.id}" style="min-height:28px;font-size:10px">${D('VER DE CERCA','LOOK CLOSER')}</button></div>`}
let plan={tiros:{},pide:0};
function soldadoMesa(s,i){
 const prep=C.paso==='prep'&&!C.fin,carta=prep&&typeof C.sel==='number',mov=prep&&C.sel&&C.sel.s!=null;
 if(!s)return `<div class="bL"><div class="bK vacio ${mov?'pon':''}" data-a="hueco" data-i="${i}" data-sl="${i}"><span>${mov?D('MOVER<br>AQUÍ','MOVE<br>HERE'):D('LIBRE','EMPTY')}</span></div></div>`;
 const c=s.arma,n=c?plan.tiros[s.id]:0;
 const etq=C.congVisto[s.id]?`<div class="bEtq mal">${D('CONGELADO','FROZEN')}</div>`:!prep?'':!c?`<div class="bEtq">${D('A GOLPES','BARE HANDS')}</div>`:!n?`<div class="bEtq mal">${D('SIN BALAS','NO AMMO')}</div>`:'';
 return `<div class="bL"><div class="bK ${s.hab==='bengala'?'beng':''} ${carta?'dest':''} ${mov&&C.sel.s===i?'selS':''}" data-a="sold" data-i="${i}" data-sl="${i}" data-sid="${s.id}">${cartaSoldado(s,true)}${etq}</div></div>`}
function zombiHTML(e,L){
 if(!e)return `<div class="bL"><div class="bZ vacio" data-zl="${L}"></div></div>`;
 const i=blanco(L),at=i>=0?C.sold[i]:null,of=e.c.n!=='Oficial infectado'&&vivosZ().some(z=>z.c.n==='Oficial infectado')?1:0;
 const nota=e.ya?D('ya atacó','already attacked'):e.c.n==='Bruto'&&!e.imp?D('toma impulso','building up'):at?`${e.c.atq+of} → ${esc(at.nom.split(' ').pop())}`:'';
 return `<div class="bL"><div class="bZ ${e.fuego?'fuego':''}" data-a="zombi" data-i="${L}" data-zl="${L}">${frenteEne(e.c)}${nota?`<div class="a">${nota}</div>`:''}<div class="vz">${Math.max(0,e.hp)}/${e.c.vida}<u style="width:${Math.max(0,e.hp)/e.c.vida*100}%"></u></div></div></div>`}
function medidas(){const W=innerWidth,H=innerHeight,cel=H<=520,set=(k,v)=>raiz.style.setProperty(k,v);
 const pelea=fase!=='lobby'&&C&&C.paso==='pelea',der=cel?150:205,gap=Math.max(4,W*.006);
 const zw=pelea?Math.min((W-der-40)/N/1.08,(H-(cel?62:100))/2/1.4):Math.min((W-der-40)/N/1.08,H*(cel?.262:.28)/1.4);
 const hw=Math.min(W*.1,H*(cel?.262:.26)/1.4),lw=Math.min(210,W*.2,H*.5/1.4);
 const zo=Math.min(H*.7/1.4,W*.7),pw=Math.min(W*.2,H*.3/1.4,160);
 set('--zw',zw+'px');set('--kz',zw/500);set('--hw',hw+'px');set('--kh',hw/500);set('--lw2',zw*1.06+'px');set('--lw',lw+'px');set('--kl',lw/500);set('--der',der+'px');
 set('--gap',gap+'px');set('--zo',zo+'px');set('--kzo',zo/500);set('--pw',pw+'px');set('--kp',pw/500)}
function pintar(){
 if(!raiz.classList.contains('on'))return;medidas();
 const barra=`<div id="bBarra"><div class="tit">HORDA 1944 · <b>BETA</b></div><div class="esp"></div>
  ${fase==='combate'||fase==='fin'?`<div class="chipB">${C&&C.general?D('SALE EL GENERAL','THE GENERAL GOES'):D('SALIDA','SORTIE')+` <b>${fase==='fin'&&premio&&premio.gano?P.salida-1:P.salida}</b>`}</div><div class="chipB">${D('RONDA','ROUND')} <b>${C?C.ronda:1}</b></div><div class="chipB">${D('HORDA','HORDE')} <b>${C?C.oleada.length:0}</b></div>`:''}
  <div class="chipB">${D('DÍA','DAY')} <b>${P.dia}</b></div><div class="chipB ${P.comida<consumo()?'mal':''}">${D('COMIDA','FOOD')} <b>${P.comida}${fase==='combate'&&C&&C.comida?' +'+C.comida:''}</b></div><div class="chipB ${P.agua<consumo()?'mal':''}">${D('AGUA','WATER')} <b>${P.agua}${fase==='combate'&&C&&C.agua?' +'+C.agua:''}</b></div>
  <button class="bb" data-a="menu">${D('MENÚ','MENU')}</button></div>`;
 let cuerpo='';
 if(P.fin&&fase!=='fin'&&fase!=='combate'){
  cuerpo=`<div class="bPanel"><div class="caja bNoche"><h3 class="mal">${D('EL GENERAL HA CAÍDO','THE GENERAL HAS FALLEN')}</h3>
   <p>${D(`Sin ti, el búnker no aguanta. Resististe <b>${P.fin.dia}</b> días y ganaste <b>${P.fin.ganadas}</b> salidas.`,`Without you the bunker cannot hold. You lasted <b>${P.fin.dia}</b> days and won <b>${P.fin.ganadas}</b> sorties.`)}</p>
   <div class="bAcc" style="justify-content:flex-end"><button class="bb rojo" data-a="reiniciar">${D('EMPEZAR DE NUEVO','START OVER')}</button></div></div></div>`}
 else if(fase==='noche'&&noc){const r=noc;
  cuerpo=`<div class="bPanel"><div class="caja bNoche"><h3>${D(`NOCHE DEL DÍA ${r.dia}`,`NIGHT OF DAY ${r.dia}`)}</h3>
   <p class="${r.sinComida||r.sinAgua?'mal':''}">${D(`Comieron <b>${r.comio}</b> de ${r.need} y bebieron <b>${r.bebio}</b> de ${r.need}.`,`They ate <b>${r.comio}</b> of ${r.need} and drank <b>${r.bebio}</b> of ${r.need}.`)}
    ${r.sinComida||r.sinAgua?D(` No alcanzó ${r.sinComida&&r.sinAgua?'ni la comida ni el agua':r.sinComida?'la comida':'el agua'}: nadie se cura y todos pierden ${(r.sinComida?1:0)+(r.sinAgua?1:0)} de salud.`,` There was not enough ${r.sinComida&&r.sinAgua?'food or water':r.sinComida?'food':'water'}: nobody heals and everyone loses ${(r.sinComida?1:0)+(r.sinAgua?1:0)} health.`):D(' Los que descansaron recuperan salud y nervios.',' Those who rested recover health and nerve.')}</p>
   ${r.muertos.length?`<p class="mal">${D('No pasaron la noche','Did not make it through the night')}: ${r.muertos.map(esc).join(', ')}.</p>`:''}
   ${r.encierran.length?`<p class="mal">${D(`<b>Colapso.</b> Se encierran y se niegan a salir ${T.encierro} días`,`<b>Breakdown.</b> They lock themselves in and refuse to go out for ${T.encierro} days`)}: ${r.encierran.map(esc).join(', ')}.</p>`:''}
   ${r.huyen.length?`<p class="mal">${D('<b>Colapso.</b> Huyeron del búnker en la noche','<b>Breakdown.</b> They fled the bunker in the night')}: ${r.huyen.map(esc).join(', ')}.</p>`:''}
   ${r.salen.length?`<p class="bien">${D('Ya se calmaron y vuelven a estar disponibles','They have calmed down and are available again')}: ${r.salen.map(esc).join(', ')}.</p>`:''}
   ${r.reemplazos.length?`<p>${D('Te mandan reemplazos','Replacements were sent to you')}: ${r.reemplazos.map(esc).join(', ')}.</p>`:''}
   <p class="t st">${D(`QUEDAN ${P.comida} DE COMIDA Y ${P.agua} DE AGUA · MAÑANA PIDEN ${consumo()} Y ${consumo()}`,`${P.comida} FOOD AND ${P.agua} WATER LEFT · TOMORROW THEY NEED ${consumo()} AND ${consumo()}`)}</p>
   <div class="bAcc" style="justify-content:flex-end"><button class="bb rojo" data-a="amanecer">${D('AMANECER','DAYBREAK')}</button></div></div></div>`}
 else if(fase==='lobby'){
  const n=tamOleada(P.salida),need=consumo(),urge=urgeGeneral();escuadra=escuadra.filter(id=>P.plantel.some(s=>s.id===id&&!s.enc));
  cuerpo=`<div class="bLobby"><h3>${D(`EL BÚNKER · DÍA ${P.dia}`,`THE BUNKER · DAY ${P.dia}`)}</h3>
   <div class="bRec"><div class="chipB ${P.comida<need?'mal':''}">${D('COMIDA','FOOD')} <b>${P.comida}</b> <i>${D(`−${need} ESTA NOCHE`,`−${need} TONIGHT`)}</i></div><div class="chipB ${P.agua<need?'mal':''}">${D('AGUA','WATER')} <b>${P.agua}</b> <i>${D(`−${need} ESTA NOCHE`,`−${need} TONIGHT`)}</i></div><div class="chipB">${D('EL GENERAL','THE GENERAL')} <b>${P.gen.hp}/${T.genHp}</b></div></div>
   <p>${D(`Eres el General. Cada día eliges: mandar una escuadra (hasta <b>${MAX_ESC}</b>; el Científico trae <b>${n} zombis</b>) o dejar que todos descansen. <b>La batalla la pelean ellos solos</b> y de ella traen la comida y el agua. Cada noche comen y beben; pelear cansa (+${T.fat}) y descansar repone (−${T.rep}). El que llega al límite puede quedarse congelado en la batalla, y el que se pasa se quiebra: se encierra o huye. Si no alcanza la comida o el agua, sales tú solo a buscarlas.`,`You are the General. Each day you choose: send a squad (up to <b>${MAX_ESC}</b>; the Scientist brings <b>${n} zombies</b>) or let everyone rest. <b>They fight the battle on their own</b> and bring back the food and water. Every night they eat and drink; fighting wears them down (+${T.fat}) and resting restores them (−${T.rep}). A man on the edge may freeze in battle, and one pushed past it breaks: he locks himself in or runs. If the food or water runs short, you go out alone to find it.`)}</p>
   <div class="bPlantel">${P.plantel.map(fichaLobby).join('')}</div>
   <p style="margin-top:12px;font-size:12px;color:#8a8170">${D('En construcción (fase 2B): reclutas con rango oculto y expediciones.','Under construction (phase 2B): recruits with hidden rank and expeditions.')}</p></div>
   <div class="bAcc bPie"><button class="bb rojo" data-a="salir" ${escuadra.length?'':'disabled'}>${D('ALISTAR ESCUADRA','READY THE SQUAD')} (${escuadra.length}/${MAX_ESC})</button>
    <button class="bb" data-a="descansar">${D('DESCANSAR HOY','REST TODAY')}</button>
    <button class="bb ${urge?'rojo':''}" data-a="general" ${urge?'':'disabled'} title="${D('Solo cuando la comida o el agua no alcanzan para esta noche','Only when the food or water will not last tonight')}">${D('SALE EL GENERAL, SOLO','THE GENERAL GOES ALONE')}</button>
    <span class="st" style="font-size:11px;color:#a8997e">${D(`BARAJA ${P.mazo.length} CARTAS · SALIDAS GANADAS ${P.ganadas}`,`DECK ${P.mazo.length} CARDS · SORTIES WON ${P.ganadas}`)}</span><span style="flex:1"></span>
    <button class="bb" data-a="reiniciar">${D('REINICIAR BETA','RESET BETA')}</button></div>`}
 else{
  plan=planFuego();const prep=C.paso==='prep'&&!C.fin,selS=prep&&C.sel&&C.sel.s!=null?C.sold[C.sel.s]:null,rondas=plan.pide?Math.floor(C.muni/plan.pide):0;
  const der=prep?`<div class="mun">${D('MUNICIÓN','AMMO')} <b>${C.muni}</b></div>
     ${plan.pide?`<div class="pide ${rondas<2?'mal':''}">${D(`GASTAN ${plan.pide} POR RONDA · ALCANZA PARA ${rondas}`,`THEY USE ${plan.pide} A ROUND · ENOUGH FOR ${rondas}`)}</div>`:''}
     ${selS&&selS.arma?`<button class="bb" data-a="quitar" data-q="arma">${D('QUITAR ARMA','TAKE WEAPON')}</button>`:''}${selS&&selS.equipo?`<button class="bb" data-a="quitar" data-q="equipo">${D('QUITAR MOCHILA','TAKE PACK')}</button>`:''}
     <button class="bb rojo" data-a="fin" style="min-height:44px;font-size:13px" ${enMesa().length?'':'disabled'}>${D('¡A LA BATALLA!','INTO BATTLE!')}</button>`
   :`<div class="mun">${D('MUNICIÓN','AMMO')} <b>${C.muni}</b></div>
     <button class="bb" data-a="vel">${D('VELOCIDAD','SPEED')} ×${vel===1?1:2}</button>
     <button class="bb rojo" data-a="retira" style="min-height:44px;font-size:13px" ${C.retira||C.fin?'disabled':''}>${C.retira?D('SE RETIRAN AL ACABAR LA RONDA','FALLING BACK AFTER THIS ROUND'):D('RETIRADA','RETREAT')}</button>`;
  const mun=C.auto.filter(c=>c.t==='mun').length,otras=C.auto.filter(c=>c.t!=='mun');
  cuerpo=`<div class="bMesa ${prep?'':'pelea'}">
   <div class="bFila">${C.zs.map(zombiHTML).join('')}<div id="bCien"><b>${D('EL CIENTÍFICO','THE SCIENTIST')}</b><span></span></div></div>
   <div class="bFila">${C.sold.map(soldadoMesa).join('')}<div class="bDer">${der}</div></div>
   ${prep?`<div class="bMano">
    <div class="bLadoM"><div class="bPilaC"><div class="bDor ${C.mazo.length?'':'vac'}"></div><span>${D('TU BARAJA','YOUR DECK')} <b>${C.mazo.length}</b></span></div>
     <div class="bGrupo">${C.mano.map((c,k)=>`<div class="bC ${C.sel===k?'sel':''}" data-a="carta" data-i="${k}">${frente(c)}</div>`).join('')}</div></div>
    <div class="bNota">${D(`TE SALIERON <b>${C.mano.length+C.auto.length+enMesa().reduce((n,s)=>n+(s.arma?1:0)+(s.equipo?1:0),0)}</b> CARTAS · <b>${mun}</b> DE MUNICIÓN = <b>+${C.auto.filter(c=>c.t==='mun').reduce((n,c)=>n+(parseInt(String(c.v).replace('+',''))||0),0)}</b>`,`YOU DREW <b>${C.mano.length+C.auto.length+enMesa().reduce((n,s)=>n+(s.arma?1:0)+(s.equipo?1:0),0)}</b> CARDS · <b>${mun}</b> AMMO = <b>+${C.auto.filter(c=>c.t==='mun').reduce((n,c)=>n+(parseInt(String(c.v).replace('+',''))||0),0)}</b>`)}${otras.length?' · '+otras.map(c=>esc(tr(c.n))).join(', '):''}
     <i>${D('Toca una carta y luego a un soldado para dársela. Toca a un soldado y luego a otro para cambiarlos de lugar.','Tap a card and then a soldier to hand it over. Tap a soldier and then another to swap their places.')}</i>
     ${C.total>N?`<i>${D(`El Científico guarda ${C.oleada.length} zombis más de refuerzo.`,`The Scientist holds ${C.oleada.length} more zombies in reserve.`)}</i>`:''}</div></div>`:''}</div>`;
  if(fase==='fin'&&premio){const p=premio;
   cuerpo+=`<div class="bPanel"><div class="caja"><h3 class="${p.gano?'bien':'mal'}">${p.gano?(p.gen?D('EL GENERAL VUELVE CON PROVISIONES','THE GENERAL RETURNS WITH SUPPLIES'):D('OLEADA DERROTADA','WAVE DEFEATED')):p.res==='retiro'?D('RETIRADA','RETREAT'):p.gen?D('EL GENERAL HA CAÍDO','THE GENERAL HAS FALLEN'):D('ESCUADRA PERDIDA','SQUAD LOST')}</h3>
    <p>${D(`Duró <b>${p.rondas}</b> rondas · zombis abatidos: <b>${p.bajas}</b> · traen <b class="bien">+${p.comida}</b> de comida y <b class="bien">+${p.agua}</b> de agua`,`It lasted <b>${p.rondas}</b> rounds · zombies killed: <b>${p.bajas}</b> · they bring <b class="bien">+${p.comida}</b> food and <b class="bien">+${p.agua}</b> water`)}</p>
    <div class="bParte">${p.parte.map(x=>`<div class="${x.cayo?'mal':''}"><b>${esc(x.nom)} <span>${x.rg}</span></b><span>${x.bajas} ${D(x.bajas===1?'baja':'bajas',x.bajas===1?'kill':'kills')} · ${x.cayo?D('cayó en combate','killed in action'):x.cong?D('se quedó congelado','froze up'):x.dano?D(`volvió herido (${x.hp}/${x.hpMax})`,`came back wounded (${x.hp}/${x.hpMax})`):D('volvió ileso','came back unhurt')}</span></div>`).join('')}</div>
    ${p.recluta?`<p class="bien">${D('Un soldado llegó a tu búnker','A soldier reached your bunker')}: <b>${esc(nomS(p.recluta))}</b> <span class="rg rg-${p.recluta.rg}">${p.recluta.rg}</span></p>`:''}
        ${p.cartas.length?`<p class="st" style="font-size:12px;letter-spacing:.16em">${D('ELIGE UNA CARTA PARA TU BARAJA','PICK A CARD FOR YOUR DECK')}</p><div class="bPrem">${p.cartas.map(n=>`<div class="bC" data-a="premio" data-n="${esc(n)}">${frente(CAT[n])}</div>`).join('')}</div>`
     :`<div class="bAcc" style="justify-content:flex-end"><button class="bb rojo" data-a="bunker">${D('VOLVER AL BÚNKER','BACK TO THE BUNKER')}</button></div>`}</div></div>`}}
 raiz.innerHTML=barra+`<div id="bCuerpo">${cuerpo}</div><div id="bAviso"></div><div id="bZoom" data-a="cerrarZoom"></div>`;
 if(zoom){const z=$b('bZoom');z.innerHTML=zoom;z.classList.add('on')}
 if(cienTxt&&$b('bCien')){$b('bCien').querySelector('span').textContent=cienTxt;$b('bCien').style.opacity=1}}
// efectos que sobreviven al repintado: van en coordenadas de pantalla
function caja(tipo,i){const e=raiz.querySelector(tipo==='z'?`[data-zl="${i}"]`:`[data-sl="${i}"]`);return e?e.getBoundingClientRect():null}
function flotar(tipo,i,txt,color){if(turbo)return;const r=caja(tipo,i);if(!r)return;const f=document.createElement('div');f.className='bFlota';f.textContent=txt;f.style.color=color;f.style.left=r.left+r.width/2+(Math.random()-.5)*20+'px';f.style.top=r.top+r.height*.35+'px';document.body.appendChild(f);f.style.zIndex=5100;f.style.position='fixed';setTimeout(()=>f.remove(),1000)}
function flash(tipo,i,cls){if(turbo)return;requestAnimationFrame(()=>{const e=raiz.querySelector(tipo==='z'?`[data-zl="${i}"]`:`[data-sl="${i}"]`);if(e){e.classList.remove('fx-'+cls);void e.offsetWidth;e.classList.add('fx-'+cls)}})}
function decir(s,txt){if(turbo)return;requestAnimationFrame(()=>{const e=raiz.querySelector(`[data-sid="${s.id}"]`);if(!e)return;const r=e.getBoundingClientRect(),g=document.createElement('div');g.className='bGlobo';g.textContent=txt;g.style.position='fixed';g.style.zIndex=5100;g.style.left=r.left+r.width/2+'px';g.style.top=r.top-4+'px';document.body.appendChild(g);setTimeout(()=>g.remove(),2100)})}
let tAv=null,cienTxt='',tCien=null;
function aviso(t){if(turbo)return;requestAnimationFrame(()=>{const a=$b('bAviso');if(!a)return;a.textContent=t;a.style.opacity=1;clearTimeout(tAv);tAv=setTimeout(()=>{const b=$b('bAviso');if(b)b.style.opacity=0},2200)})}
function hablaCientifico(t){if(turbo)return;cienTxt=t;pintar();clearTimeout(tCien);tCien=setTimeout(()=>{cienTxt='';const c=$b('bCien');if(c)c.style.opacity=0},4200)}

// ---------- toques ----------
raiz.addEventListener('click',ev=>{
 const t=ev.target.closest('[data-a]');if(zoom){zoom=null;pintar();return}if(!t)return;const a=t.dataset.a,i=+t.dataset.i;
 if(a==='menu'){cerrar();return}
 if(a==='esc'){const id=+t.dataset.id,so=P.plantel.find(x=>x.id===id);if(so&&so.enc){aviso(D('Está encerrado: no va a salir.','He has locked himself in: he will not go out.'));return}if(escuadra.includes(id))escuadra=escuadra.filter(x=>x!==id);else if(escuadra.length<MAX_ESC)escuadra.push(id);else aviso(D(`Máximo ${MAX_ESC} soldados por salida.`,`${MAX_ESC} soldiers per sortie at most.`));son(sVuelta);return pintar()}
 if(a==='ver'){const so=P.plantel.find(x=>x.id===+t.dataset.id);if(so){zoom=cartaSoldado(so);pintar()}return}
 if(a==='salir'&&escuadra.length){alistar(escuadra.slice());return}
 if(a==='general'&&fase==='lobby'&&urgeGeneral()){alistar(null,true);return}
 if(a==='descansar'&&fase==='lobby'){noche([]);return}
 if(a==='amanecer'){noc=null;fase='lobby';return pintar()}
 if(a==='reiniciar'){nueva();escuadra=[];noc=null;C=null;premio=null;fase='lobby';return pintar()}
 if(a==='bunker'){const f=premio?premio.fueron:[];if(P.fin){C=null;premio=null;fase='lobby';return pintar()}return noche(f)}
 if(a==='premio'){P.mazo.push(t.dataset.n);son(sGolpe);return noche(premio.fueron)}
 if(!C||C.fin)return;
 if(a==='vel'){vel=vel===1?2.6:1;return pintar()}
 if(a==='retira'){if(C.paso==='pelea'&&!C.retira){C.retira=true;aviso(D('Orden dada: se retiran al acabar esta ronda.','Order given: they fall back when this round ends.'));pintar()}return}
 if(a==='zombi'){if(C.zs[i]){zoom=frenteEne(C.zs[i].c);pintar()}return}
 if(C.paso!=='prep'){if(a==='sold'&&C.sold[i]){zoom=cartaSoldado(C.sold[i],true);pintar()}return}
 if(bloqueo)return;
 if(a==='fin')return void aLaBatalla();
 if(a==='carta'){if(C.sel===i&&C.mano[i]){zoom=frente(C.mano[i]);return pintar()}C.sel=i;son(sVuelta);return pintar()}
 if(a==='quitar'){if(C.sel&&C.sel.s!=null)quitar(C.sold[C.sel.s],t.dataset.q);return}
 if(a==='hueco'){if(C.sel&&C.sel.s!=null)mover(C.sel.s,i);return}
 if(a==='sold'){const s=C.sold[i];if(!s)return;
  if(typeof C.sel==='number')return equipar(C.sel,s);
  if(C.sel&&C.sel.s!=null){if(C.sel.s===i){C.sel=null;zoom=cartaSoldado(s,true);return pintar()}return mover(C.sel.s,i)}
  C.sel={s:i};son(sVuelta);return pintar()}
});
addEventListener('resize',()=>pintar());
const alIdioma=window.alCambiarIdioma;window.alCambiarIdioma=function(){if(alIdioma)alIdioma.apply(this,arguments);pintar()};
function abrir(){if(!P)cargar();fase='lobby';C=null;premio=null;noc=null;escuadra=[];raiz.classList.add('on');pintar()}
function cerrar(){raiz.classList.remove('on');C=null;fase='lobby';son(()=>sonarMus('menu'))}
$b('mBeta').addEventListener('click',abrir);

// ---------- para las pruebas: un bot sencillo juega una salida completa sin animaciones ----------
async function auto(){
 turbo=true;try{
  if(P.fin)return 'fin';
  if(fase==='noche'){noc=null;fase='lobby'}
  if(fase==='lobby'){
   // salen los que están enteros y descansados; si no hay suficientes, descansan; si falta comida o agua, sale el General
   const listos=disponibles().filter(s=>(s.fatiga||0)<T.limite-1&&s.hp>s.hpMax/2).sort((a,b)=>b.hp-a.hp).slice(0,MAX_ESC);
   if(listos.length>=4||(listos.length>=3&&urgeGeneral()&&P.gen.hp<T.genHp*.6))alistar(listos.map(s=>s.id));
   else if(urgeGeneral()&&P.gen.hp>=T.genHp*.5)alistar(null,true);
   else{noche([]);return 'descanso'}}
  if(C&&C.paso==='prep'){
   for(const c of C.mano.filter(c=>ranura(c)==='arma').sort((a,b)=>b.d-a.d)){const l=enMesa().filter(s=>!s.arma).sort((a,b)=>afinidad(b,c)-afinidad(a,c))[0];if(l)equipar(C.mano.indexOf(c),l)}
   for(const c of C.mano.filter(c=>ranura(c)==='equipo')){const l=enMesa().filter(s=>!s.equipo)[0];if(l)equipar(C.mano.indexOf(c),l)}
   await aLaBatalla()}
  const r=(C.general?'gen-':'')+C.fin,caidos=C.caidos.length;
  if(premio&&premio.cartas.length)P.mazo.push(premio.cartas[0]);
  if(P.fin){C=null;premio=null;fase='lobby';return 'fin'}
  noche(premio.fueron);return r+':'+caidos}finally{turbo=false;pintar()}}
window.BETA={abrir,cerrar,auto,nueva,version:'0.6',T,noche:f=>noche(f),get noc(){return noc},blanco:L=>blanco(L),herir:(i,d)=>herir(i,d),eligeBlanco:s=>eligeBlanco(s),get bloqueo(){return bloqueo},get P(){return P},get C(){return C},get fase(){return fase},genSoldado:r=>genSoldado(r)};
})();
