// COMBATE CON DADOS · LA BARAJA (etapa 191, 23-dic, idea de Raúl: «lo mejor es usar cartas y los dados… si no te sale ninguna, el tirador tiene su ataque base»).
// El jugador arma su baraja antes de salir: de cada familia mete las que quiera (mínimo 2) y de las generales también (máximo 2 iguales). Mínimo 20 en total, sin tope.
// Una carta por línea:  clave|nombre|clase|A o R|dados|tipo|alcance|foto|grupo|texto|extras      A = acción · R = rápida · alcance 0 cerca, 1 hasta en medio, 2 a cualquier distancia
// grupo: d daño · a aguante · c cura · s apoyo · extras: k:v separados por ; (cd, at, ca, nb, emp, ef, si, rema, us…). La ficha de cada clase de carta vive en dados.js (ataca, zona, apoyo)
// ef de zombi: san sangra 1d8 · que arde 1d6 (3 rondas) · pie no avanza ni reacciona · sal pierde reacción y ataca con desventaja · pico −2 CA · sre sin reacciones toda la pelea
const DD_CARTAS_TX={
'Kaminski':`
cabeza|Tiro a la cabeza|atq|A|4d10+4|bala|2|mira|d|A cualquier zona.
perfor|Bala perforante|atq|A|3d10+4|bala|2|bala-becker|d|Para este tiro el zombi tiene 4 menos de CA.|ca:4
fila2|Dos en fila|multi|A|3d10+2|bala|2|d-fila2|d|A dos zombis de la misma zona, un d20 para cada uno.|nb:2
ejec|Ejecutar|atq|A|6d10|bala|2|rematar|d|Solo a uno con la mitad de su vida o menos.|si:mitad
cazador|Cazador|atq|A|3d10+4|bala|2|paciencia|d|Si lo mata, tira otra vez con su ataque base.|rema:1
herida|Herida que sangra|atq|A|2d10+4|bala|2|sangrexsangre|d|Lo deja sangrando: 1d8 por ronda, 3 rondas.|ef:san
pierna|Tiro a la pierna|atq|A|2d10+4|bala|2|d-pierna|d|Hasta que pase su turno, el zombi no avanza ni reacciona.|ef:pie
vigila|Vigilancia|vigila|A|4d10+4|bala|2|contragolpe|d|No tira ahora: el primer zombi que ataque a un compañero recibe el tiro antes de pegar.
ocul|Ocultarse|oculta|R||||nadievio|s|Tira DES (+6) contra el zombi que mejor ve. Si pasa, nadie lo ve y su siguiente ataque va con ventaja y +2d6.
aliento|Contener el aliento|fino|R||||marcado|s|En su siguiente ataque, si el dado saca 18, 19 o 20 ya es crítico. Normalmente solo con 20.
movil|Blanco en movimiento|atq|A|2d10+4|bala|2|d-movil|d|Si a ese zombi lo jalaron, lo empujaron o lo tumbaron y todavía no le toca, hace +2d10.|mv:1
abrir|Abrir la herida|atq|A|3d10+4|bala|2|d-abrir|d|A cualquier zona. +1d10 por cada cosa mala que ya traiga: sangra, veneno, fuego, tumbado o marcado. Hasta +4d10.|abre:1
primer|Primer disparo|atq|A|3d10+4|bala|2|d-primer|d|A cualquier zona. Si el enemigo tiene la vida completa, +2d10.|lleno:1
nombre|Bala con su nombre|nombre|R||||d-nombre|s|Escoges a un enemigo: su siguiente tiro de bala contra él no falla, solo tira el daño.`,
'Dupree':`
quema|A quemarropa|atq|A|5d8+4|bala|0|escopeta|d|Solo a los que están cerca.|cc:1
dcanon|Doble cañón|atq|A|6d8+4|bala|1|ithaca|d|Su siguiente turno lo pierde recargando.|cc:1;pierde:1
postas|Postas a la bola|sal|A|3d8|bala|1|postas|d|A toda una zona, cerca o en medio. DES para recibir la mitad.|cd:14;at:DES
abanico|Abanico|multi|A|2d8+4|bala|1|ac-rec|d|Hasta 3 zombis de una zona, un d20 para cada uno.|nb:3;cc:1
limpieza|Limpieza|atq|A|4d8|bala|1|d-limpieza|d|Si lo mata, ataca otra vez con su ataque base.|rema:1;cc:1
incen|Cartucho incendiario|atq|A|3d8|bala|1|ac-drag|d|Lo deja ardiendo: 1d6 por ronda, 3 rondas.|ef:que;cc:1
psal|Postas de sal|atq|A|3d8|bala|1|sal|d|Pierde su reacción y su siguiente ataque va con desventaja.|ef:sal;cc:1
culatazo|Culatazo brutal|atq|A|3d6+4|golpe|0|d-culatazo|d|El zombi tira FUE contra 14. Si falla, sale volando a la zona de en medio.|emp:14
guardia|Guardia|guardia|A|4d8+4|bala|0|d-guardia|d|No ataca ahora: el primero que llegue cerca recibe el escopetazo.
furia|Furia|furia|R||||suero-furia|a|3 rondas: +3 de daño y recibe la mitad de los golpes, el filo y las mordidas.
barrida|Barrida|atq|A|3d6+4|golpe|0|d-barrida|d|Le barre las piernas y lo tumba.|tum:1
embest|Embestida|multi|A|1d8+4|golpe|0|d-embest|d|Hasta 3 zombis de los que están cerca, un d20 para cada uno. Cada golpe tira FUE contra 14 o sale volando a la zona de en medio.|nb:3;emp:14
rastro|Rastro de sangre|rastro|R||||d-rastro|s|Hasta su siguiente turno ataca con ventaja a los que sangran o están envenenados.
debes|Me la debes|atq|A|4d8+4|bala|1|d-debes|d|Cerca o en medio. Contra el último enemigo que le pegó a él o a un compañero, +2d8.|debe:1
dosporuno|Dos por uno|atq|A|3d8+4|bala|1|d-dosporuno|d|Cerca o en medio. Si lo mata, el daño que sobra le pega completo a otro de su zona.|sobra:1`,
'El Viejo':`
demol|Carga de demolición|sal|A|6d6|expl|1|carga-muro|d|A toda una zona, cerca o en medio. DES para recibir la mitad.|cd:14;at:DES
palazo|Palazo|atq|A|3d10+6|filo|0|pala|d|Cuerpo a cuerpo.|son:arma-hacha
pcab|Pala en la cabeza|atq|A|5d10+6|filo|0|d-pcab|d|Solo a uno tumbado, atorado o que perdió su turno.|si:atorado;son:arma-hacha
pico|Golpe de pico|atq|A|2d10+4|filo|0|d-pico|d|El zombi pierde 2 de CA el resto de la pelea.|ef:pico;son:arma-hacha
mina|Mina|mina|A|5d6|expl|1|tr-minado|d|La entierra cerca o en medio. El primero que llegue a esa zona la pisa.
barri|Barricada|barr|A||||sacos|a|Aguanta 25 de daño antes que tu frente.
alam|Alambre de púas|alambre|R|2d6|filo|0|alambre|a|El siguiente zombi que llegue cerca recibe el daño y se atora: pierde ese turno.
sacos|Sacos de arena|sacos|R||||d-sacos|a|Todo tu frente tiene +3 de CA hasta el siguiente turno de El Viejo.
frente|¡De frente!|provoca|R||||firmes|a|Hasta su siguiente turno, los que estén cerca solo le pueden pegar a él.
refugio|Refugio|refugio|R||||atrincherarse|a|Hasta el siguiente turno de El Viejo, a ese compañero nadie lo puede atacar.|a:u
gancho|Gancho y cuerda|atq|A|2d8+4|filo|2|d-gancho|d|Llega a cualquier zona y lo jala hasta CERCA. Si pasa FUE contra 14, solo avanza una zona.|jala:2;soga:gancho
minado|Campo minado|minado|A|4d6|expl|2|d-minado|d|Entierra 3 minas de una vez, una en cada zona. El primero que llegue a cada zona la pisa.
foso|El foso|foso|A||||d-foso|a|Durante 3 rondas, el que avance por EN MEDIO tira DES contra 14 o cae al foso: queda tumbado y pierde su turno.`,
'Miller':`
fuego|Pedir fuego|obus|A|8d6|expl|2|pedirfuego|d|Marca una zona, en medio o lejos. El obús cae al empezar su siguiente turno. DES para la mitad.|cd:14;at:DES
marca|Blanco marcado|marca|A||||correccion|s|Hasta su siguiente turno, las cartas que le peguen a ese zombi hacen +2d6.
beng|Bengala|luz|A||||bengala|s|Ilumina una zona: todos le tiran con ventaja hasta su siguiente turno.
panico|Bengala de pánico|panico|A||||tr-beng|s|Los de una zona tiran SAB. Los que fallan se atacan entre ellos en su turno.|cd:14;at:SAB
arenga|Arenga|arenga|R||||avanzar|s|Un compañero suma 1d6 a su siguiente ataque.|a:u
radio|Radio|roba|R||||tr-senuelo|s|Robas 2 cartas.|ro:2
cubre|Cubrir a un compañero|cubre|R||||relevoguardia|a|Hasta su siguiente turno, los golpes de ese compañero los recibe él.|a:u
verde|Bengala verde|verde|R||||d-verde|a|Hasta su siguiente turno nadie puede atacar a tus soldados de atrás.
aqui|¡Por aquí!|aqui|R||||coltm|a|Todos los zombis lo atacan a él hasta su siguiente turno, con +4 de CA.
curarse|Curarse|cura|R|2d8+4|||d-curarse|c|Se cura él solo.|yo:1
senue|Señuelo|llama|R||||tr-falsa|s|Todos los que están LEJOS avanzan una zona hacia ti.
barrera|Barrera de fuego|barrera|A|5d6|expl|2|d-barrera|d|Al empezar su siguiente turno cae un obús en cada zona. DES para la mitad.|cd:14;at:DES
canal|Canal abierto|canal|R||||d-canal|s|Escoges la carta que quieras de tu montón y la pones en tu mano.`,
'Luján':`
cura|Curar heridas|cura|A|3d8+6|||botiquin|c|Levanta a un caído. Quita sangrado, veneno, ácido, fuego y parálisis.|a:u;caido:1
doblev|Doble vendaje|cura|A|2d8+3|||torniquete|c|A dos compañeros: escoge a los dos.|a:u;caido:1;dos:1
reani|Reanimar|cura|A||||suero-lazaro|c|Levanta a un caído con la mitad de su vida, y no le cuenta como una de sus 3.|a:u;caido:1;ko:1
rezo|Rezar|rezo|A||||estola|s|3 rondas: todos suman 1d4 a sus ataques y salvaciones. Quita el miedo.
cruz|¡Atrás, muertos!|expulsa|A||||d-cruz|a|Los que están cerca tiran SAB. Los que fallan huyen hasta el fondo y pierden su turno.|cd:14;at:SAB
exor|Exorcismo|atq|A|5d8|sagrado|2|ojo-eclipse|d|A un demonio, o a uno que le duela lo sagrado. Pierde sus reacciones el resto de la pelea.|ef:sre;si:demonio
morf|Morfina|morfina|R|1d10+5|||sulfamida|a|Vida temporal para un compañero: se gasta antes que la suya.|a:u
adren|Adrenalina|adren|R||||bencedrina|s|Ese compañero gana otra acción en su turno y pierde 1d6 de vida.|a:u
suero|Suero|suero|R||||d-suero|c|Un compañero se cura 1d8 al empezar sus siguientes 3 turnos.|a:u
calma|Calma|calma|R||||d-calma|c|Le quita todo lo malo a un compañero.|a:u
carnada|Carnada|mueve|R||||corazon-eclipse|s|Escoge a uno: viene solo hasta CERCA y pierde su reacción.|pa:2;cebo:1
pacto|Pacto de sangre|pacto|R||||d-pacto|s|Un compañero pierde 1d8 de vida y su siguiente ataque hace +3d8.|a:u
bbend|Bala bendita|mun|R||||d-bendita|s|El siguiente ataque de bala de un compañero le hace +2d8 a un demonio y le quita su reacción.|a:u;mun:bend;mn:1
malamed|Mala medicina|malamed|R||||d-medicina|d|A uno que ya sangra, arde o está envenenado: eso le pega ahora mismo y le dura 2 rondas más.|si:mal`,
'Sánchez':`
mk2|Granada Mk 2|sal|A|4d6|expl|2|granada|d|A toda una zona. DES para recibir la mitad.|cd:14;at:DES
molo|Bomba molotov|sal|A|2d6|fuego|2|zanja|d|A toda una zona, y quedan ardiendo: 1d6 por ronda, 3 rondas. DES para la mitad.|cd:14;at:DES;ef:que
bayo|Bayoneta calada|atq|A|3d8+4|filo|0|bayoneta|d|Cuerpo a cuerpo.|son:arma-bayoneta
botiq|Botiquín|cura|A|1d8+3|||d-botiq|c|Levanta a un caído.|a:u;caido:1
ahora|¡Ahora, muchachos!|ayuda|R||||carguen|s|Un soldado tira su siguiente ataque con ventaja y se le quita el miedo.|a:u
esf|Un esfuerzo más|otra|R||||aliento|s|El soldado en turno gana otra acción. Solo puedes llevar 1.|max:1
traz|Munición trazadora|traz|R||||mun10|s|Los siguientes 3 ataques de un soldado hacen +1d6.|a:u
casco|Casco de acero|casco|R||||d-casco|a|Un soldado tiene +2 de CA toda la pelea. Uno por soldado.|a:u
humo|Granada de humo|humo|R||||granada-humo|a|Hasta la siguiente ronda, a los tuyos les tiran de lejos con desventaja.
relevo|Relevo|relevo|R||||relevo|a|Dos soldados cambian de fila: escoge uno del frente y uno de atrás.|a:u;dos:1
cafe|Café|roba|R||||cafe|s|Robas 2 cartas.|ro:2
muni|Caja de munición|muni|R||||caja-municion|s|Llena las balas de los dos soldados que traigan menos.
jalon|Jalón|mueve|R||||d-jalon|s|Jala a un zombi una zona hacia ti.|pa:1;soga:lazo
empujon|Empujón|mueve|R||||d-empujon|a|A uno que esté cerca: lo avienta a la zona de en medio.|pa:1;atr:1
cepo|Cepo con cadena|atq|A|1d6+4|filo|2|d-cepo|d|Llega a cualquier zona: lo muerde, lo tumba y lo jala una zona hacia ti.|tum:1;jala:1;soga:cepo
concu|Granada de concusión|sal|A|2d6|expl|2|fosforo|d|A toda una zona. DES para la mitad. Los que fallan se mueven una zona; a los de EN MEDIO tú dices hacia dónde.|cd:14;at:DES;onda:1
apecho|A pecho descubierto|apecho|R||||d-pecho|d|Un soldado: hasta su siguiente turno cada ataque suyo hace +2d8, y mientras tanto tiene 4 menos de CA.|a:u
naves|Quemar las naves|naves|R||||d-naves|d|Se queman al azar 1, 2 o 3 cartas de tu mano: por cada una, el siguiente ataque del pelotón hace el doble. No vuelven en esta pelea. Una vez por pelea.|max:1
vaciar|Vaciar el cargador|vaciar|A||||d-cargador|d|El soldado tira su ataque base 3 veces contra el mismo enemigo. Se queda sin balas: no puede recargar este turno, y el siguiente no tiene rápida.
bveneno|Bala envenenada|mun|R||||d-veneno|s|Los siguientes 2 ataques de bala de un soldado envenenan: 1d6 por ronda, 3 rondas, y ataca con desventaja.|a:u;mun:tox;mn:2
bexpan|Bala expansiva|mun|R||||d-expansiva|s|Los siguientes 2 ataques de bala de un soldado dejan sangrando. Si ya sangraba, se suma: hemorragia.|a:u;mun:san;mn:2
cmarcada|Carta marcada|cmarca|R||||d-marcada|s|Escoges una carta de tu mano: nadie te la puede quitar ni embargar, y cada vez que la juegas robas 1.
lomio|Lo mío es mío|atq|A|3d8|golpe|2|d-mio|d|A cualquier zona. Si le pega a uno que trae o embarga una carta tuya, la suelta en ese momento y robas 1.|suel:1;soga:lazo`};
const DD_CARTAS={},DD_FAM=Object.keys(DD_CARTAS_TX);
// CAMPAÑA (v0.99.137): las básicas de las 3 familias nuevas, del documento «Cartas y enemigos». Las de tienda, mapa y jefe todavía no están hechas
const DD_FAM2=['Novak','Haskell','Whitaker'],DD_CARTAS_TX2={
'Novak':`
frag|Granada de fragmentación|sal|A|3d8|expl|2|granada|d|A toda una zona. DES para recibir la mitad.|cd:14;at:DES
rebot|Granada rebotada|sal|A|3d6|expl|2|petardos|d|A toda una zona. DES para la mitad; el que falla queda tumbado.|cd:14;at:DES;tumF:1
dosvez|Dos a la vez|sal|A|2d6|expl|2|doblecarga|d|A dos zonas: la que escojas y la otra donde haya más. DES para la mitad.|cd:14;at:DES;dosz:1
tcarab|Tiro de carabina|atq|A|3d8+4|bala|2|carabina|d|A cualquier zona.
cuchara|Cuchara suelta|cuchara|R|2d6|||cargahueca|s|Su siguiente explosión de este turno suma 2d6.
pecho|Pecho a tierra|pecho|R||||cubierto|a|Él y un compañero de su fila tienen +3 de CA hasta su siguiente turno.|a:u
`,
'Haskell':`
chorro|Chorro|atq|A|3d8|fuego|0|lanzallamas|d|Solo CERCA. Lo deja ardiendo: 1d6 por ronda, 3 rondas.|ef:que;son:arma-lanzallamas
barrfu|Barrida de fuego|multi|A|2d8|fuego|0|reguero|d|A todos los de CERCA, un d20 para cada uno.|nb:9;son:arma-lanzallamas
botella|Botella|sal|A|2d6|fuego|1|molotov|d|A toda una zona, hasta EN MEDIO. Los deja ardiendo. DES para la mitad.|cd:14;at:DES;ef:que
cortina|Cortina|cortina|R||||fosforo|a|Hasta su siguiente turno, el que llegue CERCA arde.
sopla|Sóplale|sopla|R|1d8|||soplar|d|Todos los que ya arden reciben 1d8 ahora mismo.
cauter|Cauterizar|cauter|R||||sulfamida|c|Le quita el sangrado, el veneno y el fuego a un compañero.|a:u
`,
'Whitaker':`
rafaga|Ráfaga|multi|A|2d8+4|bala|2|browning|d|Hasta 3 de una misma zona, un d20 para cada uno.|nb:3;raf:1
suprim|Suprimir|sal|A|2d6|bala|2|zonabatida|d|A una zona. Los que reciban daño atacan con desventaja.|sinS:1;ef:sup
emplaz|Emplazar|emplaza|R||||atrincherarse|a|Mientras no cambie de fila: +2 de CA y sus ráfagas hacen +1d6.
tirot|Tiro a tiro|atq|A|3d8+4|bala|2|bar|d|A uno, en cualquier zona.
cinta|Cinta nueva|cinta|R||||cinta|s|Arma llena, y su siguiente ráfaga le pega a uno más.
agach|Agáchense|agacha|R||||cobertura|a|Tus soldados de atrás tienen +3 de CA hasta su siguiente turno.
`};
DD_FAM.concat(DD_FAM2).forEach(de=>(DD_CARTAS_TX[de]||DD_CARTAS_TX2[de]).trim().split('\n').forEach(l=>{const [id,n,k,q,d,t,al,img,g,x,e]=l.split('|'),c={id,n,k,r:q==='R'?1:0,img,g,x,de:de==='Sánchez'?null:de,fam:de,carta:1};if(d)c.d=d;if(t)c.t=t;if(al!=='')c.al=+al;(e||'').split(';').filter(Boolean).forEach(p=>{const [a,b]=p.split(':');c[a]=/^\d+$/.test(b)?+b:b});if(['luz','marca','panico','mueve','malamed','nombre'].includes(k))c.al=c.atr?0:2;DD_CARTAS[id]=c}));
const DD_DE=f=>Object.values(DD_CARTAS).filter(c=>c.fam===f),DD_TOPE=c=>c.de?1:c.max||2;
// una pasiva por soldado (las de su clase en la campaña, pasadas a dados) y las cartas que le quedan
const DD_PAS={
'Sánchez':['Voz de mando','Juega una general en su turno y robas 1. Una por ronda.',['ahora','cafe','traz','humo','esf']],
'El Viejo':['Muro','Al frente detiene a 3 zombis en vez de 2.',['sacos','barri','frente','alam']],
'Dupree':['Corredera rápida','Si mata, tira otra vez con su ataque base. Una vez por ronda.',['abanico','quema','incen','dcanon']],
'Kaminski':['Cazalíderes','+1d10 de daño contra élites y jefes.',['cabeza','perfor','aliento','pierna']],
'Miller':['Marcar','Si pega con su Colt, el siguiente golpe que reciba ese zombi hace +3.',['marca','arenga','radio']],
'Luján':['Manos firmes','Todas sus curaciones dan 4 más.',['cura','doblev','botiq']],
'Novak':['Mecha corta','Sus explosiones hacen +1d6.',['frag','rebot','dosvez','cuchara']],
'Haskell':['Mecha lenta','Los que él prende arden una ronda más.',['chorro','botella','sopla','cortina']],
'Whitaker':['Fuego sostenido','Cada turno seguido que dispara hace +2 de daño, hasta +6.',['rafaga','tirot','emplaz','cinta']]};
// combos: carta, carta, lo que ganas
const DD_COMBO=[['marca','cabeza','El tiro de Kaminski sube de 26 a 33.'],['marca','quema','El escopetazo sube de 26 a 33.'],['marca','fila2','El marcado recibe +2d6 y el otro también cobra.'],['beng','fila2','Los dos tiros van con ventaja.'],['beng','abanico','Los tres escopetazos van con ventaja.'],['ahora','aliento','Ventaja y crítico con 18: casi 3 de cada 10 son críticos.'],['aliento','cabeza','8 dados de 10 si sale 18 o más.'],['ocul','fila2','Ventaja y +2d6 en el primer tiro.'],['frente','quema','Le pegan a El Viejo mientras Dupree dispara de cerca.'],['culatazo','demol','Junta zombis en medio y los vuela.'],['culatazo','fuego','Los avienta a donde va a caer el obús.'],['alam','pcab','El que se atora recibe la pala.'],['pierna','pcab','Al que cojea lo remata la pala.'],['cruz','fuego','Huyen al fondo, justo donde cae el obús.'],['pierna','fuego','El herido no sale de la zona marcada.'],['adren','cabeza','Dos tiros fuertes en el mismo turno.'],['aqui','casco','Miller aguanta mejor cuando lo atacan todos.'],['aqui','curarse','Atrae los golpes y se cura.'],['furia','abanico','+3 a cada uno de los tres.'],['furia','frente','Si a Dupree le pegan, es la mitad.'],['pico','perfor','Entre los dos le bajan 6 de CA.'],['guardia','culatazo','Los avienta, y al regresar los espera la escopeta.'],['reani','esf','Lo levanta y todavía actúa.'],['traz','abanico','+1d6 en los tres tiros.'],['barri','cura','Tiempo para curar al frente.'],
['jalon','guardia','Lo jalas y Dupree lo recibe con 4d8+4.'],['jalon','mina','Lo jalas encima de la mina: 5d6.'],['jalon','movil','Kaminski le hace +2d10.'],['empujon','mina','Lo avientas encima de la mina: 5d6.'],['empujon','fuego','Lo avientas a donde va a caer el obús.'],['empujon','movil','Kaminski le hace +2d10.'],
['cepo','pcab','Tumbado, la pala en la cabeza ya se puede: 5d10+6.'],['cepo','quema','Tumbado y cerca: la escopeta va con ventaja.'],['cepo','movil','Kaminski le hace +2d10.'],['concu','demol','Junta a todos en medio y los vuela.'],['concu','movil','Kaminski le hace +2d10 a uno de los que movió.'],['concu','postas','Los saca del fondo y los deja donde llega la escopeta.'],
['gancho','quema','Del fondo a quemarropa.'],['gancho','alam','Llega jalado al alambre: 2d6 y pierde su turno.'],['gancho','guardia','Lo jala y Dupree lo recibe con 4d8+4.'],['gancho','movil','Kaminski le hace +2d10.'],
['senue','mina','Los del fondo entran juntos y el primero pisa la mina.'],['senue','demol','Los del fondo quedan al alcance de la carga.'],['senue','abanico','Los del fondo quedan al alcance de la escopeta.'],
['barrida','pcab','Lo tumba y la pala lo remata: 5d10+6.'],['barrida','palazo','Tumbado: El Viejo pega con ventaja.'],['barrida','bayo','Tumbado: la bayoneta va con ventaja.'],['barrida','movil','Kaminski le hace +2d10.'],
['embest','postas','Los junta en medio y les tira a todos.'],['embest','fuego','Los avienta a donde va a caer el obús.'],['embest','mina','El primero que avienta pisa la mina.'],['carnada','guardia','Llega solo y Dupree lo recibe con 4d8+4.'],['carnada','quema','Viene solo hasta la escopeta.'],['carnada','alam','Viene solo hasta el alambre y pierde su turno.']];
DD_COMBO.push(["apecho", "refugio", "Pega +2d8 y nadie lo puede atacar: el precio no se paga."],["apecho", "cubre", "Pega +2d8 y los golpes los recibe Miller."],["apecho", "esf", "Dos ataques en el turno, los dos con +2d8."],["apecho", "adren", "Dos ataques en el turno, los dos con +2d8."],["naves", "ejec", "Ejecutar pasa de 6d10 a 12d10."],["naves", "demol", "La carga pasa de 6d6 a 12d6 en toda la zona."],["naves", "dcanon", "El doble cañón pasa de 6d8+4 a 12d8+8."],["radio", "naves", "Robas 2: con más cartas en la mano es menos fácil que se queme la buena."],["cafe", "naves", "Robas 2: con más cartas en la mano es menos fácil que se queme la buena."],["cmarcada", "naves", "La carta marcada no se quema: la salvas del azar."],["bexpan", "rafaga", "Una sola ráfaga deja sangrando hasta a 3 de la zona."],["bexpan", "abrir", "Kaminski le suma 1d10 por la herida."],["bveneno", "abrir", "Kaminski le suma 1d10 por el veneno."],["herida", "bexpan", "Dos heridas en el mismo: hemorragia, 2d8 por ronda."],["bveneno", "aqui", "Todos se le van encima a Miller, y los envenenados le tiran con desventaja."],["chorro", "malamed", "El fuego cobra dos veces en la misma ronda."],["botella", "malamed", "Lo prendes y el fuego le cobra de una vez."],["sopla", "malamed", "Con las dos, el fuego cobra tres veces en la ronda."],["herida", "malamed", "La herida le cobra ahora mismo y le dura 2 rondas más."],["pacto", "morf", "La vida temporal paga el 1d8: el +3d8 sale gratis."],["pacto", "cabeza", "El tiro a la cabeza sube de 4d10+4 a 4d10+4 más 3d8."],["vaciar", "traz", "Tres tiros con +1d6 cada uno."],["vaciar", "muni", "Le rellenas el arma después de vaciarla."],["cmarcada", "cabeza", "Tu mejor carta no te la quitan y cada vez te regresa otra."],["bexpan", "rastro", "Dupree les tira con ventaja a los que dejaste sangrando."],["bveneno", "rastro", "Dupree les tira con ventaja a los envenenados."],["herida", "rastro", "Kaminski lo hace sangrar y Dupree le tira con ventaja."],["cepo", "abrir", "Tumbado: Kaminski le suma otro 1d10."],["marca", "abrir", "Marcado: Kaminski le suma 1d10, además del +2d6."],["bbend", "cabeza", "Contra un demonio: +2d8 y no puede usar su reacción."]);
// la rareza de una carta es de dónde sale (documento de combos, 25-dic): básica común · tienda poco común · mapa rara · alijo o jefe oculto épica · jefe legendaria
const DD_RZ={T:['poc','Poco común','Uncommon'],M:['rar','Rara','Rare'],X:['epi','Épica','Epic'],J:['leg','Legendaria','Legendary']},DD_RAREZA=id=>DD_RZ[DD_ORI[id]]||['com','Común','Common'];
// v0.99.154: los combos de las 8 raras de familia
DD_COMBO.push(["aliento", "primer", "Con la vida completa son 5d10+4, y crítico con 18, 19 o 20."],["marca", "primer", "Marcado: +2d6 encima del primer disparo."],["nombre", "ejec", "Ejecutar no falla: 6d10 seguros."],["nombre", "cabeza", "El tiro a la cabeza no falla."],["frente", "debes", "Le pegan a El Viejo y Dupree se la cobra con +2d8."],["jalon", "dosporuno", "Los juntas en una zona: lo que sobra le pega al otro."],["naves", "dosporuno", "Al doble sobra más daño para el segundo."],["empujon", "minado", "Lo empujas sobre una mina."],["jalon", "minado", "Lo jalas sobre una mina."],["senue", "minado", "Todos avanzan… sobre las minas."],["foso", "abrir", "Tumbado en el foso: Kaminski le suma 1d10."],["empujon", "foso", "Lo regresas y tiene que volver a pasar por el foso."],["foso", "barrera", "No avanzan y el obús les cae encima."],["alam", "barrera", "Atorados en el alambre cuando cae el obús."],["canal", "fuego", "Sacas Pedir fuego del montón justo cuando están lejos."],["canal", "barrera", "Sacas la barrera cuando ya los tienes repartidos."]);
const DD_LAZOS=k=>DD_COMBO.filter(c=>c[0]===k||c[1]===k).map(c=>({con:c[0]===k?c[1]:c[0],x:c[2]}));
// la recomendada: 30 cartas
const DD_RECOM={cabeza:1,fila2:1,ejec:1,aliento:1,quema:1,abanico:1,limpieza:1,furia:1,demol:1,palazo:1,gancho:1,alam:1,fuego:1,marca:1,senue:1,radio:1,cura:1,reani:1,cruz:1,morf:1,mk2:2,molo:1,cepo:1,botiq:2,ahora:1,esf:1,traz:1,cafe:1};
const DD_MIN=20,DD_MINF=2;

// de dónde sale cada carta en la campaña (documento «Cartas y enemigos»): B básica · T tienda · M mapa · J jefe. DD_MEJ = con qué pasiva de rango o nata mejora (v0.99.153): llaves de PR y CARACTER de la campaña · DD_MEJN = su nombre y qué es (p pasiva, n nata)
// v0.99.150: T tienda · M élite o evento · X alijo o jefe oculto (épica)
const DD_ORI={"primer":"M","nombre":"M","debes":"M","dosporuno":"M","minado":"M","foso":"M","barrera":"M","canal":"M","abrir":"M","rastro":"T","pacto":"T","bbend":"M","malamed":"M","apecho":"M","naves":"X","vaciar":"M","bveneno":"M","bexpan":"M","cmarcada":"M","lomio":"M","cabeza":"B","perfor":"B","ejec":"B","herida":"B","pierna":"B","ocul":"B","fila2":"T","cazador":"T","vigila":"T","aliento":"T","movil":"T","quema":"B","postas":"B","abanico":"B","psal":"B","culatazo":"B","furia":"B","dcanon":"T","limpieza":"T","incen":"T","guardia":"T","barrida":"T","embest":"T","palazo":"B","pcab":"B","mina":"B","barri":"B","alam":"B","sacos":"B","demol":"T","pico":"T","frente":"T","refugio":"T","gancho":"T","fuego":"B","marca":"B","beng":"B","arenga":"B","radio":"B","curarse":"B","panico":"T","cubre":"T","verde":"T","aqui":"T","senue":"T","cura":"B","reani":"B","rezo":"B","morf":"B","suero":"B","calma":"B","doblev":"T","cruz":"T","exor":"T","adren":"T","carnada":"T","jalon":"B","empujon":"B","botiq":"B","bayo":"B","mk2":"M","molo":"M","ahora":"M","esf":"M","traz":"M","casco":"M","humo":"M","relevo":"M","cafe":"M","muni":"M","cepo":"M","concu":"M","frag":"B","rebot":"B","dosvez":"B","tcarab":"B","cuchara":"B","pecho":"B","chorro":"B","barrfu":"B","botella":"B","cortina":"B","sopla":"B","cauter":"B","rafaga":"B","suprim":"B","emplaz":"B","tirot":"B","cinta":"B","agach":"B"},DD_MEJ={"cabeza":["cabeza","fresco"],"perfor":["cazador"],"ejec":["untiro","sangrecal"],"herida":["emboscado"],"pierna":["puntoalto"],"ocul":["emboscado"],"fila2":["hermano"],"cazador":["cazador","untiro"],"vigila":["contratiro","pies"],"aliento":["buenpulso"],"movil":["halcon"],"quema":["primera","temerario"],"postas":["limpia"],"abanico":["limpia"],"psal":["culatazo"],"culatazo":["culatazo"],"furia":["acorralado","temerario"],"dcanon":["cartucho"],"limpieza":["limpia","sangrecal"],"incen":["buenpulso"],"guardia":["tapon","pies"],"barrida":["culatazo"],"embest":["primera","espalda"],"palazo":["pala"],"pcab":["pala"],"mina":["desactivador"],"barri":["terreno"],"alam":["alambre2"],"sacos":["terreno","agradecido","sulugar"],"demol":["desactivador"],"pico":["pala"],"frente":["espalda","pieldura","sulugar"],"refugio":["terreno"],"gancho":["tunel"],"fuego":["clave"],"marca":["luz"],"beng":["bengala2"],"arenga":["corre"],"radio":["linea"],"curarse":["veterano"],"panico":["bengala2"],"cubre":["espalda","duro"],"verde":["bengala2"],"aqui":["curtido","pieldura"],"senue":["luz"],"cura":["vendaje","triage"],"reani":["triage"],"rezo":["palabras"],"morf":["vendaje","agradecido"],"suero":["buenojo"],"calma":["buenojo"],"doblev":["bolsallena"],"cruz":["pies"],"exor":["palabras"],"adren":["bolsallena"],"carnada":["pato"],"frag":["mecha"],"rebot":["onda"],"dosvez":["brazo"],"tcarab":["buenpulso","recoge"],"cuchara":["mecha"],"pecho":["agradecido","cuidado"],"chorro":["mechalenta","tanque"],"barrfu":["cortina"],"botella":["mechalenta"],"cortina":["cortina"],"sopla":["mechalenta","ceniza"],"cauter":["cauteriza"],"rafaga":["artillero","caliente"],"suprim":["barrido"],"emplaz":["emplazado"],"tirot":["buenpulso"],"cinta":["sostenido"],"agach":["emplazado"],"jalon":["espalda"],"empujon":["espalda"],"botiq":["veterano"],"bayo":["primera"],"mk2":["buenpulso"],"molo":["temerario"],"ahora":["hermano"],"esf":["manosrapidas"],"traz":["buenpulso"],"casco":["agradecido","curtido"],"humo":["nocturno"],"relevo":["manosrapidas","sulugar"],"cafe":["madrugador"],"muni":["manosrapidas"],"cepo":["terco"],"concu":["buenpulso"],"abrir":["puntoalto","cazador"],"rastro":["limpia","meladebes"],"pacto":["triage","pato"],"bbend":["palabras"],"malamed":["buenojo"],"apecho":["temerario","primera"],"naves":["ultimo","acorralado"],"vaciar":["cartucho","caliente","manosrapidas"],"bveneno":["estomago"],"bexpan":["cristal"],"cmarcada":["supersticioso","madrugador"],"lomio":["terco","comepoco"],"primer":["cabeza","fresco"],"nombre":["untiro"],"debes":["meladebes"],"dosporuno":["limpia"],"minado":["desactivador"],"foso":["alambre2"],"barrera":["clave","linea"],"canal":["linea"]},DD_MEJN={"acorralado":["Acorralado","n"],"agradecido":["Agradecido","n"],"alambre2":["Segundo alambre","p"],"artillero":["Pulso de artillero","p"],"barrido":["Barrido","p"],"bengala2":["Segunda bengala","p"],"bolsallena":["Bolsa llena","p"],"brazo":["Brazo largo","p"],"buenojo":["Buen ojo","p"],"buenpulso":["Buen pulso","p"],"cabeza":["A la cabeza","p"],"caliente":["Cañón caliente","p"],"cartucho":["Cartucho en el bolsillo","p"],"cauteriza":["Cauteriza","p"],"cazador":["Cazador","n"],"ceniza":["Ceniza","p"],"clave":["Clave","p"],"comepoco":["Come poco","p"],"contratiro":["Contratiro","p"],"corre":["Corre y avisa","p"],"cortina":["Cortina de fuego","p"],"cristal":["Cristal","n"],"cuidado":["Con cuidado","p"],"culatazo":["Culatazo","p"],"curtido":["Curtido","n"],"desactivador":["Desactivador","p"],"duro":["Duro de roer","n"],"emboscado":["Emboscado","n"],"emplazado":["Emplazado","p"],"espalda":["Espalda ancha","n"],"estomago":["Estómago de hierro","p"],"fresco":["Fresco","n"],"halcon":["Ojo de halcón","p"],"hermano":["Hermano de armas","p"],"limpia":["Limpia trincheras","p"],"linea":["Línea abierta","p"],"luz":["Luz roja","p"],"madrugador":["Madrugador","p"],"manosrapidas":["Manos rápidas","p"],"mecha":["Mecha corta","p"],"mechalenta":["Mecha lenta","p"],"meladebes":["Me la debes","p"],"nocturno":["Ojo nocturno","p"],"onda":["Onda","p"],"pala":["Pala afilada","p"],"palabras":["Últimas palabras","p"],"pato":["Sangre de pato","p"],"pieldura":["Piel dura","n"],"pies":["Nervios de acero","p"],"primera":["De primera línea","n"],"puntoalto":["Punto alto","p"],"recoge":["Recoge lo que hay","p"],"sangrecal":["Sangre caliente","n"],"sostenido":["Fuego sostenido","p"],"sulugar":["En su sitio","p"],"supersticioso":["Supersticioso","n"],"tanque":["Tanque lleno","p"],"tapon":["Tapón","p"],"temerario":["Temerario","n"],"terco":["Terco","n"],"terreno":["Buen terreno","p"],"triage":["Triage","p"],"tunel":["Túnel","p"],"ultimo":["Último en caer","p"],"untiro":["Un tiro, una baja","p"],"vendaje":["Vendaje preventivo","p"],"veterano":["Veterano","p"]};
// ¿la carta tira dados? (los que trae escritos en su tira) · con qué mejora, en palabras
const DD_TIRA_D=c=>!!c&&/^\d+d\d+/.test(c.d||''),DD_MEJ_TX=id=>(DD_MEJ[id]||[]).map(k=>DD_MEJN[k][0]).join(' · ');
