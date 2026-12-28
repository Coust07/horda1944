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
nombre|Bala con su nombre|nombre|R||||d-nombre|s|Escoges a un enemigo: su siguiente tiro de bala contra él no falla, solo tira el daño.
ultimo|El último cartucho|atq|A|10d10|bala|2|d-ultimo|d|Una vez por pelea. A uno, en cualquier zona. Si lo mata, robas 3 cartas.|una:1;roba3:1
torre|Tiro desde la torre|atq|A|4d10+4|bala|2|d-torre|d|Solo desde la fila de atrás. A cualquier zona.|atras:1
bajate|Bájate de ahí|atq|A|3d10+4|bala|2|d-bajate|d|A uno en alto o escondido, sin desventaja. Si le pega, cae EN MEDIO.|si:altoc;sinD:1;caeM:1;baja:1`,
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
dosporuno|Dos por uno|atq|A|3d8+4|bala|1|d-dosporuno|d|Cerca o en medio. Si lo mata, el daño que sobra le pega completo a otro de su zona.|sobra:1
viuda|La Viuda|atq|A|8d8+8|bala|0|d-viuda|d|Una vez por pelea. Solo CERCA. Si queda vivo, sale volando hasta el fondo.|una:1;vuela:1;cc:1
puerta|Puerta cerrada|puerta|R|2d8|||d-puerta|a|Hasta su siguiente turno nadie pasa con los de atrás: el que lo intente recibe el daño y se queda con el frente.`,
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
foso|El foso|foso|A||||d-foso|a|Durante 3 rondas, el que avance por EN MEDIO tira DES contra 14 o cae al foso: queda tumbado y pierde su turno.
cerro|Echar el cerro abajo|sal|A|12d6|expl|2|d-cerro|d|Una vez por pelea. A una zona completa. Los que sobreviven quedan enterrados: pierden su siguiente turno.|sinS:1;entierra:1;una:1
trindob|Trinchera doble|trindob|A||||d-trindob|a|2 rondas: tu frente tiene +2 de CA y nadie lo derriba ni lo saca de su puesto.
portunel|Por el túnel|relevo|R||||d-portunel|a|Dos compañeros cambian de fila sin que les peguen. El que sale al frente ataca con ventaja.|a:u;dos:1;tun:1
tiron|Tirón de alambre|sal|A|2d6|filo|1|d-tiron|d|A toda una zona, CERCA o EN MEDIO. DES para la mitad; el que falla queda tumbado.|cd:14;at:DES;tumF:1`,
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
canal|Canal abierto|canal|R||||d-canal|s|Escoges la carta que quieras de tu montón y la pones en tu mano.
nuestros|Vienen los nuestros|nuestros|A||||d-nuestros|s|Una vez por pelea. Entra un soldado del cuartel por 3 rondas: tira con su ataque base ahora y al empezar cada ronda.|una:1
correc|Corrección de tiro|correc|R|2d6|||d-correc|d|Cambia de zona el obús que ya pediste (EN MEDIO o LEJOS) y le suma el daño.|min:1
mediodia|Luz de mediodía|mediodia|A||||d-mediodia|s|2 rondas: las 3 zonas quedan alumbradas. Todos tiran con ventaja y nadie de ellos se esconde.`,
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
malamed|Mala medicina|malamed|R||||d-medicina|d|A uno que ya sangra, arde o está envenenado: eso le pega ahora mismo y le dura 2 rondas más.|si:mal
levtodos|Levántense todos|levtodos|A||||d-levtodos|c|Una vez por pelea. Levanta a todos los caídos con 10 de vida, sin gastar una de sus 3.|una:1
torniq|Torniquete|cura|R|1d8|||d-torniq|c|A dos compañeros: les corta el sangrado y el fuego, y se curan.|a:u;dos:1;corta:1
transf|Transfusión|transf|A|2d8|||d-transf|c|Él pierde hasta 15 de vida y se los pasa a un compañero, más el dado.|a:u
notevas|No te me vas|notevas|R||||d-notevas|c|Hasta su siguiente turno, el primero que vaya a caer se queda en 1 de vida.
aguab|Agua bendita|sal|A|4d8|sagrado|2|d-aguab|d|A toda una zona. A los demonios les hace el doble y les quita lo que les dio un compañero.|sinS:1;bend:1
ronda|Ronda de vendas|curat|A|1d8+3|||d-ronda|c|Todos tus soldados en pie se curan. No levanta caídos.
hospital|Hospital de campaña|hospital|A|1d6|||d-hospital|c|3 rondas: al empezar cada ronda se curan los que sigan en pie. Se acaba si el camillero cae.
limpiar|Limpiar heridas|limpiar|R||||d-limpiar|c|Le quita el sangrado, el veneno, el ácido y el fuego a todo el pelotón.`,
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
lomio|Lo mío es mío|atq|A|3d8|golpe|2|d-mio|d|A cualquier zona. Si le pega a uno que trae o embarga una carta tuya, la suelta en ese momento y robas 1.|suel:1;soga:lazo
garra|Garra de Mammon|atq|A|6d8|filo|2|d-garra|d|A uno, en cualquier zona. Le arranca una habilidad: él ya no la usa, y esta carta se queda en tu mano convertida en ella, para usarla una vez.|garra:1;max:1
ordenat|Orden de ataque|xturno|R||||d-ordenat|s|El siguiente soldado de la fila juega un turno extra ahora mismo. Luego sigue el tuyo.
segaire|Segundo aire|segaire|R||||d-segaire|s|Regresa a tu mano la última carta que jugaste.
bperf|Balas perforantes|bperf|R||||d-bperf|s|Los siguientes 3 ataques de un soldado: el enemigo tiene 4 menos de CA y la bala no le resbala.|a:u
pata|Pata de conejo|pata|R||||d-pata|s|Si el ataque de este soldado acaba de fallar, vuelve a tirar el d20.
mascara|Máscara de gas|mascara|R||||d-mascara|a|A un soldado no le hacen nada el veneno ni el gas en toda la pelea.|a:u
planb|Plan B|planb|R||||d-planb|s|Cambia toda tu mano por cartas nuevas.
suelo|¡Todos al suelo!|suelo|R||||d-suelo|a|El pelotón recibe la mitad de la siguiente habilidad que les caiga a varios.
venganza|Venganza|atq|A|4d8|bala|2|d-venganza|d|A cualquier zona. Suma 1d8 por cada compañero caído.|veng:1
cegadora|Granada cegadora|cegadora|A||||d-cegadora|d|A una zona: CON contra 14 o pierden sus habilidades y atacan con desventaja un turno.
botin|Botín de guerra|botin|R||||d-botin|s|Marcas a un enemigo: si muere en esta ronda, al ganar escoges una carta más. Una por pelea.
rancho|Rancho caliente|curat|R|1d6|||d-rancho|c|Todo el pelotón en pie se cura. Solo puedes llevar 1.|max:1
atrast|¡Atrás todos!|atrast|R||||d-atrast|a|Todos los enemigos de CERCA: FUE contra 14 o salen a EN MEDIO. No hace daño.
munit|Munición para todos|munit|R||||d-munit|s|Llena las balas de todo el pelotón.
cfrente|Cambio de frente|cfrente|R||||d-cfrente|a|En este turno acomodas a todos: toca a cada soldado que quieras cambiar de fila. No gastan su rápida y no les pegan.
discrec|¡Fuego a discreción!|discrec|A||||d-discrec|d|Una vez por pelea. Cada compañero en pie tira su ataque base contra el enemigo que escojas.|una:1;max:1
ojoab|Ojo de Abaddon|ojoab|R||||d-ojoab|s|Una vez por pelea. 3 rondas: ves a quién va a atacar cada enemigo y con qué.|una:1;max:1
relojaz|Reloj de Azazel|xturno|R||||d-relojaz|s|Una vez por pelea. Un soldado que ya jugó en esta ronda vuelve a jugar su turno completo.|a:u;rel:1;una:1;max:1
espejo|Espejo de Legión|espejo|A||||d-espejo|s|Una vez por pelea. Repite la última carta que jugaste, con el doble de dados.|una:1;max:1
puertae|La puerta entreabierta|puertae|A||||d-puertae|d|Una vez por pelea. Un enemigo que no sea jefe sale de la pelea y ya no vuelve.|si:nojefe;una:1;max:1
payaso|Naipe del Payaso|payaso|R||||d-payaso|s|Una vez por pelea. Te da una carta al azar de todo el juego. Cualquiera, y la juega quien sea.|una:1;max:1`};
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
bazuca|Bazuca|atq|A|7d8|expl|2|d-bazuca|d|A uno, en cualquier zona. Los demás de su zona reciben 2d6. Su siguiente turno lo pierde recargando.|salp:2d6;rec:1
mortero|Mortero|sal|A|5d6|expl|2|d-mortero|d|A toda una zona, EN MEDIO o LEJOS. Solo desde atrás. DES para la mitad.|cd:14;at:DES;min:1;atras:1
pegajosa|Granada pegajosa|pega|A|5d6|expl||d-pegajosa|d|Se la pegas a un enemigo: truena al empezar su turno y le toca a toda su zona. DES para la mitad.
regalo|Regalo envenenado|regalo|A|4d6|expl||d-regalo|d|La dejas con un soldado tuyo: al primer enemigo que lo ataque le truena en su zona. DES para la mitad.|a:u
metra|Metralla|sal|A|3d6|expl|2|d-metra|d|A toda una zona, y los deja sangrando. DES para la mitad.|cd:14;at:DES;ef:san
rebusca|Rebusca|rebusca|R||||d-rebusca|s|Robas 1 carta. Si es de explosión, robas otra.
cadena|Reacción en cadena|sal|A|3d8|expl|2|d-cadena|d|A toda una zona. Si mata a alguien, truena otra vez en la zona de al lado.|sinS:1;cadena:1
cohete|Cohete al de arriba|atq|A|6d8|expl|2|d-cohete|d|Solo a uno en alto (los que saltan, los parapetados, los de zancos) o a una máquina. Lo baja y lo tumba.|si:alto;baja:1;tum:1
fosforo|Fósforo blanco|sal|A|3d6|expl|2|d-fosforo|d|A toda una zona: arden, y mientras ardan no se curan.|sinS:1;ef:que;fos:1
lagrande|La grande|tres|A|10d8|expl|2|d-lagrande|d|Una vez por pelea. A las tres zonas. DES para la mitad.|cd:14;at:DES;una:1
`,
'Haskell':`
chorro|Chorro|atq|A|3d8|fuego|0|lanzallamas|d|Solo CERCA. Lo deja ardiendo: 1d6 por ronda, 3 rondas.|ef:que;son:arma-lanzallamas
barrfu|Barrida de fuego|multi|A|2d8|fuego|0|reguero|d|A todos los de CERCA, un d20 para cada uno.|nb:9;son:arma-lanzallamas
botella|Botella|sal|A|2d6|fuego|1|molotov|d|A toda una zona, hasta EN MEDIO. Los deja ardiendo. DES para la mitad.|cd:14;at:DES;ef:que
cortina|Cortina|cortina|R||||fosforo|a|Hasta su siguiente turno, el que llegue CERCA arde.
sopla|Sóplale|sopla|R|1d8|||soplar|d|Todos los que ya arden reciben 1d8 ahora mismo.
cauter|Cauterizar|cauter|R||||sulfamida|c|Le quita el sangrado, el veneno y el fuego a un compañero.|a:u
boquilla|Boquilla larga|atq|A|3d8|fuego|1|d-boquilla|d|Hasta EN MEDIO. Lo deja ardiendo: 1d6 por ronda, 3 rondas.|ef:que;son:arma-lanzallamas
tquemada|Tierra quemada|tquemada|A|1d8|fuego|1|d-tquemada|d|CERCA o EN MEDIO: esa zona arde 3 rondas. El que entre o empiece ahí su turno recibe el daño.
reserva|Tanque de reserva|reserva|R|2d8|||d-reserva|s|Su siguiente ataque de fuego suma este daño.
nolev|Que no se levante|atq|A|4d8|fuego|1|d-nolev|d|Hasta EN MEDIO. Si lo mata, ya no vuelve: ni se levanta ni lo levantan.|nolev:1;son:arma-lanzallamas
atrasf|Atrás con el fuego|sal|A|2d8|fuego|0|d-atrasf|d|A todos los de CERCA. Tiran SAB contra 14 o retroceden una zona.|sinS:1;atrasf:14;son:arma-lanzallamas
brasas|Lluvia de brasas|brasas|A|4d6|fuego||d-brasas|d|A todos los que ya arden, estén donde estén.|si:arde
brinca|El fuego brinca|atq|A|4d8|fuego|1|d-brinca|d|Hasta EN MEDIO. Lo deja ardiendo; si muere ardiendo, el fuego pasa a otros dos.|ef:que;brinca:1;son:arma-lanzallamas
muro|Muro de fuego|muro|A|3d8|fuego||d-muro|a|Durante 3 rondas, el que cruce hacia CERCA recibe el daño y queda ardiendo.
bcal|Balas calientes|bcal|R|1d6|||d-bcal|s|Durante 2 rondas, las balas de todo tu pelotón suman este daño.
ardatodo|Que arda todo|tres|A|8d8|fuego|2|d-ardatodo|d|Una vez por pelea. A las tres zonas: todos quedan ardiendo. DES para la mitad.|cd:14;at:DES;ef:que;una:1
`,
'Whitaker':`
rafaga|Ráfaga|multi|A|2d8+4|bala|2|browning|d|Hasta 3 de una misma zona, un d20 para cada uno.|nb:3;raf:1
suprim|Suprimir|sal|A|2d6|bala|2|zonabatida|d|A una zona. Los que reciban daño atacan con desventaja.|sinS:1;ef:sup
emplaz|Emplazar|emplaza|R||||atrincherarse|a|Mientras no cambie de fila: +2 de CA y sus ráfagas hacen +1d6.
tirot|Tiro a tiro|atq|A|3d8+4|bala|2|bar|d|A uno, en cualquier zona.
cinta|Cinta nueva|cinta|R||||cinta|s|Arma llena, y su siguiente ráfaga le pega a uno más.
agach|Agáchense|agacha|R||||cobertura|a|Tus soldados de atrás tienen +3 de CA hasta su siguiente turno.
gatillo|No sueltes el gatillo|atq|A|3d6+4|bala|2|d-gatillo|d|A uno, en cualquier zona. Cada turno seguido que dispare suma 1d6, hasta 3d6.|gat:1
barrer|Barrer la trinchera|sal|A|2d8|bala|2|d-barrer|d|A toda una zona, y la mitad a la de al lado. DES para la mitad.|cd:14;at:DES;lado:1
rojo|Cañón al rojo|atq|A|4d8|bala|2|d-rojo|d|A uno, y lo deja ardiendo. En su siguiente turno solo tiene la rápida.|ef:que;soloR:1
clavar|Clavarlos en su lugar|sal|A|2d8|bala|2|d-clavar|d|A toda una zona. Los que reciban daño no avanzan en su turno.|sinS:1;ef:clav
cobert|Fuego de cobertura|cobert|R||||d-cobert|s|Al siguiente compañero que actúe nadie le reacciona ni le contesta.
acabar|Acabarse la cinta|atq|A|6d6+4|bala|2|d-acabar|d|A uno, en cualquier zona. Se queda sin balas.|vaciaC:1
cruzado|Fuego cruzado|atq|A|3d8+4|bala|2|d-cruzado|d|A uno. Si sigue vivo, un compañero le tira gratis con su ataque base.|cruz:1
nido|Nido de ametralladora|nido|A|2d8|bala||d-nido|d|Durante 3 rondas, al empezar cada ronda le tira solo a la zona con más enemigos.
hasta|Hasta que falle|atq|A|2d8+4|bala|2|d-hasta|d|Sigue tirándole a los de esa zona mientras acierte, hasta 4 veces.|hasta:4
sierra|La Sierra|multi|A|4d8+4|bala|2|d-sierra|d|Una vez por pelea. A todos los enemigos, un d20 para cada uno.|nb:99;todos:1;una:1
`};
DD_FAM.concat(DD_FAM2).forEach(de=>(DD_CARTAS_TX[de]||DD_CARTAS_TX2[de]).trim().split('\n').forEach(l=>{const [id,n,k,q,d,t,al,img,g,x,e]=l.split('|'),c={id,n,k,r:q==='R'?1:0,img,g,x,de:de==='Sánchez'?null:de,fam:de,carta:1};if(d)c.d=d;if(t)c.t=t;if(al!=='')c.al=+al;(e||'').split(';').filter(Boolean).forEach(p=>{const [a,b]=p.split(':');c[a]=/^\d+$/.test(b)?+b:b});if(['luz','marca','panico','mueve','malamed','nombre','pega','botin','puertae','discrec'].includes(k))c.al=c.atr?0:2;DD_CARTAS[id]=c}));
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
// v0.99.155: los combos de las cartas de Granadero, Lanzallamas, Ametrallador y las de jefe
DD_COMBO.push(["cuchara", "bazuca", "La bazuca sube a 9d8."],["pegajosa", "empujon", "Se la pegas y lo avientas a donde están los demás."],["pegajosa", "senue", "Los llamas a todos junto al que trae la granada."],["regalo", "frente", "Todos le pegan a El Viejo… y a El Viejo le dejaste el regalo."],["regalo", "aqui", "Miller los llama, y el regalo truena con el primero."],["metra", "abrir", "Sangran todos: Abrir la herida cobra un dado más."],["metra", "malamed", "La zona entera sangra y la mala medicina se los cobra."],["cadena", "jalon", "Juntas a dos zonas pegadas para que la cadena alcance."],["fosforo", "sopla", "Arden todos y Haskell les sopla."],["fosforo", "brasas", "Toda la zona arde: la lluvia de brasas les cae a todos."],["boquilla", "brasas", "Prendes a uno de en medio y luego les llueve."],["tquemada", "alam", "Atorado en el alambre, encima de la tierra que arde."],["tquemada", "foso", "Cae al foso en medio del fuego."],["reserva", "ardatodo", "Que arda todo, con 2d8 más en cada zona."],["atrasf", "tquemada", "Los regresas a la zona que ya arde."],["brinca", "sopla", "El que arde se muere soplándole, y el fuego brinca."],["muro", "senue", "Los llamas a todos a cruzar el muro."],["muro", "jalon", "Lo jalas a través del muro."],["bcal", "rafaga", "Cada bala de la ráfaga lleva 1d6 más."],["bcal", "sierra", "La Sierra con balas calientes: 1d6 más a cada enemigo."],["gatillo", "emplaz", "Emplazado y sin soltar el gatillo."],["clavar", "fuego", "No avanzan, y el obús les cae encima."],["clavar", "tquemada", "Se quedan parados en la tierra que arde."],["cobert", "viuda", "Dupree se acerca y dispara La Viuda sin que le contesten."],["cruzado", "marca", "El marcado recibe los dos tiros."],["hasta", "cinta", "Arma llena para las 4 ráfagas."],["nombre", "ultimo", "El último cartucho no falla: 10d10 seguros."],["aliento", "ultimo", "Crítico con 18: el doble de dados del último cartucho."],["viuda", "guardia", "Lo avientas al fondo y lo esperas de guardia."],["cerro", "pcab", "Enterrados: la pala en la cabeza les entra."],["cerro", "fuego", "Enterrados donde va a caer el obús."],["garra", "marca", "El marcado recibe +2d6 de la garra."],["mortero", "clavar", "No avanzan: el mortero les cae donde están."],["rebusca", "cuchara", "Buscas otra granada y la sueltas con 2d6 más."],["cohete", "abrir", "Tumbado: Abrir la herida cobra un dado más."],["cuchara", "lagrande", "La grande con la cuchara suelta: 2d6 más en la primera zona."],["reserva", "nolev", "Con el tanque de reserva son 6d8 para que no se levante."],["bcal", "barrer", "Con balas calientes la barrida lleva 1d6 más."],["rojo", "sopla", "Lo prendes con el cañón y Haskell le sopla."],["acabar", "cinta", "Te acabas la cinta y metes cinta nueva."],["clavar", "nido", "No avanzan, y el nido les sigue tirando."],["radio", "nuestros", "Pides refuerzos y robas 2."],["levtodos", "adren", "Los levantas a todos y a uno le das otra acción."]);
// v0.99.159: los combos de las cartas que faltaban
DD_COMBO.push(["mediodia", "ultimo", "Con la luz de mediodía el último cartucho va con ventaja."],["correc", "fuego", "Pides el obús y lo corriges a donde se fueron: suma 2d6."],["puerta", "frente", "El Viejo los llama al frente y Dupree les cierra la puerta."],["atrast", "fuego", "Los echas a EN MEDIO, justo donde cae el obús."],["atrast", "tquemada", "Los sacas a la tierra que arde."],["tiron", "pcab", "Tumbados: la pala en la cabeza les entra con ventaja."],["tiron", "abrir", "Tumbado: Abrir la herida cobra un dado más."],["bperf", "hasta", "Cuatro ráfagas contra 4 menos de CA."],["bperf", "vaciar", "Tres tiros contra 4 menos de CA."],["segaire", "fuego", "Pides fuego dos veces."],["espejo", "ultimo", "El último cartucho otra vez, ahora con 20d10."],["cegadora", "frente", "Cegados: le pegan a El Viejo con desventaja."],["notevas", "frente", "El Viejo aguanta todos los golpes y no cae."],["ronda", "hospital", "Vendas ahora, y el hospital las 3 rondas que siguen."],["discrec", "beng", "Todos le tiran con ventaja."],["discrec", "bcal", "Cada tiro lleva las balas calientes."],["botin", "ejec", "Lo marcas y lo ejecutas en la misma ronda."],["portunel", "quema", "Dupree sale al frente y dispara con ventaja."],["cfrente", "emplaz", "Acomodas a todos y Whitaker se emplaza donde quedó."],["relojaz", "lagrande", "Novak juega otra vez su turno completo."]);
const DD_LAZOS=k=>DD_COMBO.filter(c=>c[0]===k||c[1]===k).map(c=>({con:c[0]===k?c[1]:c[0],x:c[2]}));
// la recomendada: 30 cartas
const DD_RECOM={cabeza:1,fila2:1,ejec:1,aliento:1,quema:1,abanico:1,limpieza:1,furia:1,demol:1,palazo:1,gancho:1,alam:1,fuego:1,marca:1,senue:1,radio:1,cura:1,reani:1,cruz:1,morf:1,mk2:2,molo:1,cepo:1,botiq:2,ahora:1,esf:1,traz:1,cafe:1};
const DD_MIN=20,DD_MINF=2;

// de dónde sale cada carta en la campaña (documento «Cartas y enemigos»): B básica · T tienda · M mapa · J jefe. DD_MEJ = con qué pasiva de rango o nata mejora (v0.99.153): llaves de PR y CARACTER de la campaña · DD_MEJN = su nombre y qué es (p pasiva, n nata)
// v0.99.150: T tienda · M élite o evento · X alijo o jefe oculto (épica)
const DD_ORI={"torre":"T","bajate":"M","puerta":"M","trindob":"T","portunel":"M","tiron":"T","correc":"T","mediodia":"M","torniq":"T","transf":"M","notevas":"M","aguab":"M","ronda":"T","hospital":"M","limpiar":"T","ordenat":"M","segaire":"M","bperf":"M","pata":"M","mascara":"M","planb":"M","suelo":"M","venganza":"M","cegadora":"M","botin":"M","rancho":"M","atrast":"M","munit":"T","cfrente":"T","discrec":"M","ojoab":"J","relojaz":"J","espejo":"J","puertae":"J","payaso":"J","bazuca":"T","mortero":"T","pegajosa":"T","regalo":"T","metra":"T","rebusca":"T","cadena":"M","cohete":"M","fosforo":"M","lagrande":"J","boquilla":"T","tquemada":"T","reserva":"T","nolev":"T","atrasf":"T","brasas":"T","brinca":"M","muro":"M","bcal":"M","ardatodo":"J","gatillo":"T","barrer":"T","rojo":"T","clavar":"T","cobert":"T","acabar":"T","cruzado":"M","nido":"M","hasta":"M","sierra":"J","ultimo":"J","viuda":"J","cerro":"J","nuestros":"J","levtodos":"J","garra":"J","primer":"M","nombre":"M","debes":"M","dosporuno":"M","minado":"M","foso":"M","barrera":"M","canal":"M","abrir":"M","rastro":"T","pacto":"T","bbend":"M","malamed":"M","apecho":"M","naves":"X","vaciar":"M","bveneno":"M","bexpan":"M","cmarcada":"M","lomio":"M","cabeza":"B","perfor":"B","ejec":"B","herida":"B","pierna":"B","ocul":"B","fila2":"T","cazador":"T","vigila":"T","aliento":"T","movil":"T","quema":"B","postas":"B","abanico":"B","psal":"B","culatazo":"B","furia":"B","dcanon":"T","limpieza":"T","incen":"T","guardia":"T","barrida":"T","embest":"T","palazo":"B","pcab":"B","mina":"B","barri":"B","alam":"B","sacos":"B","demol":"T","pico":"T","frente":"T","refugio":"T","gancho":"T","fuego":"B","marca":"B","beng":"B","arenga":"B","radio":"B","curarse":"B","panico":"T","cubre":"T","verde":"T","aqui":"T","senue":"T","cura":"B","reani":"B","rezo":"B","morf":"B","suero":"B","calma":"B","doblev":"T","cruz":"T","exor":"T","adren":"T","carnada":"T","jalon":"B","empujon":"B","botiq":"B","bayo":"B","mk2":"M","molo":"M","ahora":"M","esf":"M","traz":"M","casco":"M","humo":"M","relevo":"M","cafe":"M","muni":"M","cepo":"M","concu":"M","frag":"B","rebot":"B","dosvez":"B","tcarab":"B","cuchara":"B","pecho":"B","chorro":"B","barrfu":"B","botella":"B","cortina":"B","sopla":"B","cauter":"B","rafaga":"B","suprim":"B","emplaz":"B","tirot":"B","cinta":"B","agach":"B"},DD_MEJ={"cabeza":["cabeza","fresco"],"perfor":["cazador","bocajarro"],"ejec":["untiro","sangrecal"],"herida":["emboscado"],"pierna":["puntoalto"],"ocul":["emboscado"],"fila2":["hermano"],"cazador":["cazador","untiro"],"vigila":["contratiro","pies"],"aliento":["buenpulso"],"movil":["halcon"],"quema":["primera","temerario"],"postas":["limpia"],"abanico":["limpia"],"psal":["culatazo"],"culatazo":["culatazo"],"furia":["acorralado","temerario"],"dcanon":["cartucho"],"limpieza":["limpia","sangrecal"],"incen":["buenpulso"],"guardia":["tapon","pies"],"barrida":["culatazo"],"embest":["primera","espalda"],"palazo":["pala","derriba"],"pcab":["pala"],"mina":["desactivador"],"barri":["terreno"],"alam":["alambre2"],"sacos":["terreno","agradecido","sulugar"],"demol":["desactivador"],"pico":["pala"],"frente":["espalda","pieldura","sulugar"],"refugio":["terreno"],"gancho":["tunel"],"fuego":["clave"],"marca":["luz"],"beng":["bengala2"],"arenga":["corre"],"radio":["linea"],"curarse":["veterano"],"panico":["bengala2"],"cubre":["espalda","duro"],"verde":["bengala2"],"aqui":["curtido","pieldura"],"senue":["luz"],"cura":["vendaje","triage"],"reani":["triage"],"rezo":["palabras"],"morf":["vendaje","agradecido"],"suero":["buenojo"],"calma":["buenojo"],"doblev":["bolsallena"],"cruz":["pies"],"exor":["palabras"],"adren":["bolsallena"],"carnada":["pato"],"frag":["mecha"],"rebot":["onda"],"dosvez":["brazo"],"tcarab":["buenpulso","recoge"],"cuchara":["mecha"],"pecho":["agradecido","cuidado"],"chorro":["mechalenta","tanque"],"barrfu":["cortina"],"botella":["mechalenta"],"cortina":["cortina"],"sopla":["mechalenta","ceniza"],"cauter":["cauteriza"],"rafaga":["artillero","caliente"],"suprim":["barrido"],"emplaz":["emplazado"],"tirot":["buenpulso"],"cinta":["sostenido"],"agach":["emplazado"],"jalon":["espalda"],"empujon":["espalda"],"botiq":["veterano"],"bayo":["primera"],"mk2":["buenpulso"],"molo":["temerario"],"ahora":["hermano"],"esf":["manosrapidas"],"traz":["buenpulso"],"casco":["agradecido","curtido"],"humo":["nocturno"],"relevo":["manosrapidas","sulugar"],"cafe":["madrugador"],"muni":["manosrapidas"],"cepo":["terco"],"concu":["buenpulso"],"abrir":["puntoalto","cazador"],"rastro":["limpia","meladebes"],"pacto":["triage","pato"],"bbend":["palabras"],"malamed":["buenojo"],"apecho":["temerario","primera"],"naves":["ultimo","acorralado"],"vaciar":["cartucho","caliente","manosrapidas"],"bveneno":["estomago"],"bexpan":["cristal"],"cmarcada":["supersticioso","madrugador"],"lomio":["terco","comepoco"],"primer":["cabeza","fresco"],"nombre":["untiro"],"debes":["meladebes"],"dosporuno":["limpia"],"minado":["desactivador"],"foso":["alambre2"],"barrera":["clave","linea"],"canal":["linea"],"bazuca":["cuidado","cazador"],"mortero":["retaguardia"],"pegajosa":["cuidado"],"regalo":["cuidado"],"metra":["onda"],"rebusca":["recoge"],"cadena":["brazo","mecha"],"cohete":["buenpulso"],"fosforo":["onda"],"lagrande":["mecha","cuidado"],"boquilla":["tanque"],"tquemada":["cortina"],"reserva":["tanque"],"nolev":["ceniza"],"atrasf":["pies"],"brasas":["mechalenta","ceniza"],"brinca":["ceniza"],"muro":["cortina","temerario"],"bcal":["hermano"],"ardatodo":["tanque","temerario"],"gatillo":["sostenido"],"barrer":["barrido"],"rojo":["caliente"],"clavar":["barrido"],"cobert":["artillero"],"acabar":["sostenido","temerario"],"cruzado":["hermano"],"nido":["emplazado"],"hasta":["sostenido"],"sierra":["artillero","emplazado"],"ultimo":["cazador"],"viuda":["cartucho"],"cerro":["terco"],"nuestros":["corre"],"levtodos":["triage","bolsallena"],"torre":["puntoalto","retaguardia"],"bajate":["halcon"],"puerta":["tapon"],"trindob":["terreno"],"portunel":["tunel"],"correc":["clave"],"mediodia":["bengala2","luz"],"torniq":["vendaje"],"transf":["espalda","veterano"],"notevas":["palabras","terco"],"aguab":["palabras"],"ordenat":["madrugador"],"segaire":["manosrapidas"],"bperf":["buenpulso"],"pata":["fresco"],"mascara":["estomago"],"planb":["madrugador"],"suelo":["pies"],"venganza":["ultimo"],"cegadora":["nocturno"],"botin":["comepoco"],"ronda":["vendaje","triage"],"hospital":["triage","veterano"],"limpiar":["vendaje"],"rancho":["comepoco"],"atrast":["pies"],"tiron":["alambre2"],"munit":["recoge","cartucho"],"cfrente":["tunel","sulugar"],"discrec":["hermano"]},DD_MEJN={"derriba":["Al suelo","p"],"bocajarro":["Tiro a bocajarro","p"],"acorralado":["Acorralado","n"],"agradecido":["Agradecido","n"],"alambre2":["Segundo alambre","p"],"artillero":["Pulso de artillero","p"],"barrido":["Barrido","p"],"bengala2":["Segunda bengala","p"],"bolsallena":["Bolsa llena","p"],"brazo":["Brazo largo","p"],"buenojo":["Buen ojo","p"],"buenpulso":["Buen pulso","p"],"cabeza":["A la cabeza","p"],"caliente":["Cañón caliente","p"],"cartucho":["Cartucho en el bolsillo","p"],"cauteriza":["Cauteriza","p"],"cazador":["Cazador","n"],"ceniza":["Ceniza","p"],"clave":["Clave","p"],"comepoco":["Come poco","p"],"contratiro":["Contratiro","p"],"corre":["Corre y avisa","p"],"cortina":["Cortina de fuego","p"],"cristal":["Cristal","n"],"cuidado":["Con cuidado","p"],"culatazo":["Culatazo","p"],"curtido":["Curtido","n"],"desactivador":["Desactivador","p"],"duro":["Duro de roer","n"],"emboscado":["Emboscado","n"],"emplazado":["Emplazado","p"],"espalda":["Espalda ancha","n"],"estomago":["Estómago de hierro","p"],"fresco":["Fresco","n"],"halcon":["Ojo de halcón","p"],"hermano":["Hermano de armas","p"],"limpia":["Limpia trincheras","p"],"linea":["Línea abierta","p"],"luz":["Luz roja","p"],"madrugador":["Madrugador","p"],"manosrapidas":["Manos rápidas","p"],"mecha":["Mecha corta","p"],"mechalenta":["Mecha lenta","p"],"meladebes":["Me la debes","p"],"nocturno":["Ojo nocturno","p"],"onda":["Onda","p"],"pala":["Pala afilada","p"],"palabras":["Últimas palabras","p"],"pato":["Sangre de pato","p"],"pieldura":["Piel dura","n"],"pies":["Nervios de acero","p"],"primera":["De primera línea","n"],"puntoalto":["Punto alto","p"],"recoge":["Recoge lo que hay","p"],"sangrecal":["Sangre caliente","n"],"sostenido":["Fuego sostenido","p"],"sulugar":["En su sitio","p"],"supersticioso":["Supersticioso","n"],"tanque":["Tanque lleno","p"],"tapon":["Tapón","p"],"temerario":["Temerario","n"],"terco":["Terco","n"],"terreno":["Buen terreno","p"],"triage":["Triage","p"],"tunel":["Túnel","p"],"ultimo":["Último en caer","p"],"untiro":["Un tiro, una baja","p"],"vendaje":["Vendaje preventivo","p"],"veterano":["Veterano","p"],"retaguardia":["De retaguardia","n"]};
// ¿la carta tira dados? (los que trae escritos en su tira) · con qué mejora, en palabras
const DD_TIRA_D=c=>!!c&&/^\d+d\d+/.test(c.d||''),DD_MEJ_TX=id=>(DD_MEJ[id]||[]).map(k=>DD_MEJN[k][0]).join(' · ');

// v0.99.159 · LOS PACTOS EN CARTAS DE DADOS. La campaña guarda la carta como d_<id>+pac_<pacto>; a la pelea llega como <id>~<pacto> y copia() le pone c.pac
const DD_PAC={hambrienta:['Hambrienta','la mitad más de dados','el que la juega pierde 1d6 de vida (nunca baja de 1)','cartas que le pegan a uno'],
 sinnombre:['Sin nombre','se vuelve RÁPIDA','un compañero al azar pierde su nombre hasta acabar su siguiente turno: solo su ataque base y cartas generales','cartas de ACCIÓN que no hacen daño'],
 prestada:['Prestada','su efecto ocurre dos veces','solo se juega una vez por pelea','cualquier carta'],
 eco:['Eco','la primera vez de cada ronda que la juegas, vuelve a tu mano','si la jugaste en la pelea, +1 de infección al terminar','cualquier carta'],
 ceniza:['Ceniza','+1d6 a cada enemigo','cada soldado de tu frente recibe 1d4','cartas que le pegan a varios'],
 susurro:['Susurro','al jugarla robas 2','el enemigo más adelantado que no esté CERCA avanza una zona en ese momento','cualquier carta']};
const DD_PAC_NO=['atq','multi','vaciar','sal','tres','obus','brasas','pega','regalo','nido','tquemada','barrera','minado','mina','muro','guardia','vigila','discrec','cegadora','puertae','marca','panico'];
// ¿esa carta admite ese pacto? Ni las legendarias ni las de «una vez por pelea»
const DD_PAC_OK=(id,p)=>{const c=DD_CARTAS[id];if(!c||!DD_PAC[p]||c.una||DD_ORI[id]==='J'||DD_ORI[id]==='X'||/na vez por pelea/.test(c.x))return false;
 if(p==='hambrienta')return c.k==='atq'&&DD_TIRA_D(c);if(p==='sinnombre')return !c.r&&!c.t&&!DD_PAC_NO.includes(c.k);if(p==='ceniza')return ['sal','multi','tres'].includes(c.k);return true};
const DD_PAC_D=d=>d?d.replace(/^(\d+)d/,(m,n)=>Math.ceil(+n*1.5)+'d'):d;
