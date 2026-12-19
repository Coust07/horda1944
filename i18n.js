// ============================================================
// Horda 1944 · idioma
// El juego está en inglés por defecto; el español es opcional.
// Las voces siempre son en inglés; los subtítulos salen en el idioma elegido.
//  - dual(es,en): frases escritas directo en el código (paneles, avisos).
//  - tr(es): datos del juego (cartas, zombis, héroes, etiquetas). La llave es el texto en español.
//  - DLG: diálogos con voz y charla del compañero ({en,es}).
// Este archivo se genera con textos/armar_i18n.py (no editar i18n.js a mano).
// ============================================================
let LANG='en';try{LANG=localStorage.getItem('horda1944_idioma')||'en'}catch(e){}
const dual=(es,en)=>LANG==='es'?es:en;
const EN={
 // ---- tipos y categorías de carta ----
 'Munición':'Ammo','Arma':'Weapon','Orden':'Order','Fortificación':'Fortification','Curación':'Healing','Apoyo':'Support','Trampa':'Trap','Accesorio':'Attachment',
 'Cuerpo a cuerpo':'Melee','Pistola':'Pistol','Fusil':'Rifle','Fusil de precisión':'Sniper rifle','Subfusil':'SMG','Explosivo':'Explosive','permanente':'Permanent',
 'ILUSTRACIÓN 4:3':'ILLUSTRATION 4:3','ZOMBI':'ZOMBIE',
 // ---- nombres de cartas ----
 'Munición x10':'Ammo x10','Munición x20':'Ammo x20','Munición x30':'Ammo x30','Munición Mark VII':'Mark VII Ammo',
 'Cuchillo':'Knife','Cuchillo M3':'M3 Knife','Revólver Webley':'Webley Revolver','Lee-Enfield largo':'Long Lee-Enfield','Fusil de periscopio':'Periscope Rifle',
 'Silbato del oficial':"Officer's Whistle",'Relevo':'Relief','Reabastecimiento':'Resupply','Aligerar la carga':'Lighten the Load','Sacos de arena':'Sandbags','Cruz Victoria':'Victoria Cross',
 'Colt M1911':'Colt M1911','M1 Garand':'M1 Garand','Thompson':'Thompson','Springfield M1903':'Springfield M1903','Granada Mk 2':'Mk 2 Grenade','Botiquín':'First Aid Kit',
 'Bomba molotov':'Molotov Cocktail','Fusil BAR M1918':'BAR M1918','Carabina M1':'M1 Carbine','Recuperar equipo':'Recover Gear','Soltar lastre':'Drop Dead Weight',
 // ---- textos de cartas ----
 '<b>+10</b> de munición.':'<b>+10</b> ammo.','<b>+20</b> de munición.':'<b>+20</b> ammo.','<b>+30</b> de munición.':'<b>+30</b> ammo.',
 '<b>+20</b> de munición. Tu siguiente disparo hace <b>+2</b>.':'<b>+20</b> ammo. Your next shot deals <b>+2</b>.',
 '<b>3</b> de daño. No gasta munición.':'<b>3</b> damage. Uses no ammo.','<b>2</b> de daño. No gasta munición.':'<b>2</b> damage. Uses no ammo.',
 '<b>4</b> de daño.':'<b>4</b> damage.','<b>5</b> de daño.':'<b>5</b> damage.','<b>8</b> de daño.':'<b>8</b> damage.','<b>14</b> de daño.':'<b>14</b> damage.',
 '<b>6</b> de daño y <b>4</b> de Cobertura.':'<b>6</b> damage and <b>4</b> Cover.',
 '<b>+2</b> Órdenes. Roba <b>1</b>.':'<b>+2</b> Orders. Draw <b>1</b>.',
 'Descarta toda tu mano y roba <b>5</b>.':'Discard your whole hand and draw <b>5</b>.',
 'Roba <b>2</b>.':'Draw <b>2</b>.',
 'Desecha <b>1</b> carta de tu mano para siempre.':'Remove <b>1</b> card in your hand for good.',
 '<b>Aguante 5.</b>':'<b>Endurance 5.</b>',
 'Tus ataques <b>cuerpo a cuerpo</b> hacen el <b>doble</b> de daño.':'Your <b>melee</b> attacks deal <b>double</b> damage.',
 '<b>4</b> de daño. Roba <b>1</b>.':'<b>4</b> damage. Draw <b>1</b>.',
 '<b>9</b> de daño. Atraviesa a <b>2</b> enemigos en fila.':'<b>9</b> damage. Pierces <b>2</b> enemies in a row.',
 'Recupera <b>5</b> de salud. <b>Un solo uso.</b>':'Restore <b>5</b> health. <b>Single use.</b>',
 '<b>6</b> de daño a todos. <b>Un solo uso.</b>':'<b>6</b> damage to all. <b>Single use.</b>',
 '<b>6</b> de daño. Se va al usarla.':'<b>6</b> damage. Gone once used.',
 '<b>3</b> de daño <b>3</b> veces a enemigos al azar.':'<b>3</b> damage <b>3</b> times to random enemies.',
 '<b>4</b> de daño y deja al zombi <b>en llamas</b>. <b>Un solo uso.</b>':'<b>4</b> damage and sets the zombie <b>on fire</b>. <b>Single use.</b>',
 '<b>8</b> de daño. <b>Ráfaga larga:</b> con 40 de munición hace <b>16</b>, pero pierdes la carta.':'<b>8</b> damage. <b>Long burst:</b> with 40 ammo it deals <b>16</b>, but you lose the card.',
 'Toma <b>1</b> carta de tu descarte. Si está vacío, roba <b>1</b>.':'Take <b>1</b> card from your discard. If it is empty, draw <b>1</b>.',
 'Desecha para siempre <b>1</b> carta de tu mano. Roba <b>2</b>.':'Remove <b>1</b> card in your hand for good. Draw <b>2</b>.',
 // ---- zombis ----
 'Caminante':'Walker','Corredor':'Runner','Soldado infectado':'Infected Soldier','Bruto':'Brute','Médico infectado':'Infected Medic','Aullador':'Howler',
 'Portador':'Carrier','Artillero blindado':'Armored Gunner','Emboscador':'Ambusher','Enfermera infectada':'Infected Nurse','Oficial infectado':'Infected Officer',
 'Paracaidista infectado':'Infected Paratrooper','Payaso infectado':'Infected Clown',
 'Ataca por <b>1</b>. Es probable que lleve <b>suero</b>.':'Attacks for <b>1</b>. Likely to carry <b>serum</b>.',
 'Ataca por <b>2</b>.':'Attacks for <b>2</b>.',
 'Ataca por <b>4</b> en cuanto aparece, aunque lo mates.':'Attacks for <b>4</b> as soon as it appears, even if you kill it.',
 'Ataca por <b>3</b>. Al morir, sale otro de la horda.':'Attacks for <b>3</b>. When it dies, another one comes out of the horde.',
 'Ataca por <b>5</b>, pero una ronda sí y otra no: primero toma impulso.':'Attacks for <b>5</b>, but only every other round: first it builds momentum.',
 'Ataca por <b>2</b>. Al escapar, cura <b>3</b> al zombi más herido de la horda.':'Attacks for <b>2</b>. When it gets away, it heals the most wounded zombie in the horde by <b>3</b>.',
 'Ataca por <b>2</b>. Al aparecer, aúlla y saca otro zombi de la horda (si quedan).':'Attacks for <b>2</b>. When it appears, it howls and pulls another zombie from the horde (if any are left).',
 'Ataca por <b>2</b>, <b>+1</b> por cada otro Portador. Si se escapa, deja una copia suya en la horda.':'Attacks for <b>2</b>, <b>+1</b> for each other Carrier. If it gets away, it leaves a copy of itself in the horde.',
 'Ataca por <b>3</b>. <b>Blindaje 2:</b> cada golpe que recibe hace 2 menos.':'Attacks for <b>3</b>. <b>Armor 2:</b> every hit it takes deals 2 less.',
 'Ataca por <b>2</b>. <b>Emboscada:</b> al aparecer te tira 1 carta al azar al descarte.':'Attacks for <b>2</b>. <b>Ambush:</b> when it appears, it knocks 1 random card from your hand into the discard.',
 'Ataca por <b>3</b>. Mientras siga en la horda, los demás hacen <b>+1</b>.':'Attacks for <b>3</b>. While it stays in the horde, the others deal <b>+1</b>.',
 // ---- héroes ----
 'FUSILERO':'RIFLEMAN','MÉDICO':'MEDIC','DEMOLICIONES':'DEMOLITIONS','FRANCOTIRADOR':'SNIPER',
 'Sgto. Grimaldo Sánchez':'Sgt. Grimaldo Sánchez','Cabo Eddie Russo':'Cpl. Eddie Russo','Sdo. Jack Muro':'Pvt. Jack Muro','Sdo. Walt Becker':'Pvt. Walt Becker',
 'Cada 3 cartas que juegas en un combate, tu siguiente arma hace <em>+2</em>.':'Every 3 cards you play in a fight, your next weapon deals <em>+2</em>.',
 'Al empezar cada combate recuperas <em>1</em> de salud.':'At the start of each fight, restore <em>1</em> health.',
 'Tus explosivos hacen <em>+2</em> a todos los zombis.':'Your explosives deal <em>+2</em> to every zombie.',
 'Tu primer disparo de cada ronda hace el <em>doble</em>. Si solo hay <em>un</em> zombi en la mesa, te pega <em>1</em> menos.':'Your first shot each round deals <em>double</em>. While only <em>one</em> zombie is on the table, it hits you for <em>1</em> less.',
 'Indiana Harbor, Indiana':'Indiana Harbor, Indiana','Brooklyn, Nueva York':'Brooklyn, New York','Chicago, Illinois':'Chicago, Illinois','Montana':'Montana',
 '2.º Batallón, 116.º Regimiento de Infantería':'2nd Battalion, 116th Infantry Regiment',
 'Compañía Médica, 29.ª División de Infantería':'Medical Company, 29th Infantry Division',
 'Batallón de Ingenieros de Combate':'Combat Engineer Battalion',
 'Pelotón de reconocimiento, 101.ª Aerotransportada':'Recon Platoon, 101st Airborne',
 'Obrero de acería':'Steel mill worker','Estudiante de medicina':'Medical student','Minero y dinamitero':'Miner and blaster','Guía de cacería en las montañas':'Mountain hunting guide',
 'Terco · Protector · No suelta el cigarro':'Stubborn · Protective · Never without a cigarette',
 'Cálido · Nervioso · No duerme':"Warm · Nervous · Doesn't sleep",
 'Bromista · Temerario · Ruidoso':'Joker · Reckless · Loud',
 'Paciente · Callado · Observador':'Patient · Quiet · Watchful',
 '“Nadie se queda atrás. Ni vivo ni muerto.”':'“Nobody gets left behind. Not alive, not dead.”',
 '“Quédate quieto. Ya te tengo.”':"“Hold still. I've got you.”",
 '“De lo oscuro se sale. Yo ya salí una vez.”':"“You can get out of the dark. I already did once.”",
 '“Respira. Exhala la mitad. Y en el silencio entre dos latidos…”':'“Breathe. Let half of it out. And in the quiet between two heartbeats…”',
 'Hijo de un obrero de la acería, entró a los hornos a los quince años y salió de ahí con la nariz rota y sin ganas de explicarla. Carga una lata vieja de cigarros donde apunta el nombre de cada hombre que pierde. El 6 de junio de 1944 bajó la rampa en Normandía con su pelotón; el parte de ese día no dice más.':
  "The son of a steel mill worker, he walked into the furnaces at fifteen and walked out with a broken nose he doesn't care to explain. He carries an old cigarette tin where he writes the name of every man he loses. On June 6, 1944, he went down the ramp in Normandy with his platoon; that day's report says nothing more.",
 'Dejó la escuela de medicina a dos años de graduarse para alistarse, y no deja que nadie le diga doctor. La cruz de su brazalete está chueca y es de un rojo raro; se ha negado cinco veces a cambiarla por la del reglamento. En junio de 1944 atendía heridos entre los setos de Normandía, de noche y bajo fuego. Ahí se le pierde el rastro.':
  "He left medical school two years short of graduating to enlist, and he won't let anyone call him doctor. The cross on his armband is crooked and an odd shade of red; five times he has refused to trade it for the regulation one. In June 1944 he was treating the wounded in the Normandy hedgerows, at night and under fire. That is where his trail ends.",
 'Bajó a la mina antes de aprender a manejar, y ahí aprendió a abrir la piedra con dinamita. Lleva un 33 tatuado en el cuello y cuenta chistes malísimos, sobre todo cuando tiene miedo; hay uno, el del pato, que nunca termina. En junio de 1944 abría paso entre los escombros de un pueblo normando para sacar a unos hombres atrapados. No hay parte posterior.':
  "He went down the mine before he learned to drive, and that is where he learned to open rock with dynamite. He has a 33 tattooed on his neck and tells terrible jokes, mostly when he's scared; there is one, about a duck, that he never finishes. In June 1944 he was clearing the rubble of a Norman village to reach some trapped men. No later report exists.",
 'Fue el mejor rastreador de su valle antes de cumplir veinte años, y se fue de Montana sin despedirse de nadie. Nunca se quita la bufanda de lana gris, ni en verano, y talla pájaros de madera con una navaja vieja. Saltó sobre Normandía en junio de 1944 y perdió a su observador a los pocos días. Su último puesto conocido fue el campanario de un pueblo.':
  "He was the best tracker in his valley before he turned twenty, and he left Montana without saying goodbye to anyone. He never takes off his gray wool scarf, not even in summer, and he carves wooden birds with an old knife. He jumped over Normandy in June 1944 and lost his spotter within days. His last known position was the bell tower of a village.",
 // ---- pasivas ----
 'Bayoneta calada':'Fixed Bayonet','Recarga rápida':'Quick Reload','Fuego de cobertura':'Covering Fire','Veterano de Normandía':'Normandy Veteran',
 'Vendaje firme':'Tight Bandage','Morfina':'Morphine','Diagnóstico':'Diagnosis','La libreta':'The Notebook',
 'Mecha corta':'Short Fuse','Metralla':'Shrapnel','Bolsillos llenos':'Full Pockets','Gran estruendo':'Big Bang',
 'Ojo de halcón':'Hawk Eye','Paciencia':'Patience','Tiro a la cabeza':'Headshot','Un tiro, una baja':'One Shot, One Kill',
 'Tu primera arma de cada ronda hace <em>+1</em>.':'Your first weapon each round deals <em>+1</em>.',
 'Al empezar cada combate robas <em>1</em> carta extra.':'At the start of each fight, draw <em>1</em> extra card.',
 'Si juegas <em>2</em> armas en una ronda, ganas <em>2</em> de Cobertura esa ronda.':'If you play <em>2</em> weapons in a round, gain <em>2</em> Cover for that round.',
 '<em>+3</em> de salud máxima y al ganar un combate recuperas <em>1</em> de salud.':'<em>+3</em> max health, and winning a combat restores <em>1</em> health.',
 'Al ganar un combate recuperas <em>2</em> de salud.':'When you win a fight, restore <em>2</em> health.','Al ganar un combate recuperas <em>1</em> de salud.':'When you win a fight, restore <em>1</em> health.',
 'Una vez por combate, si fueras a caer a 0, te quedas en <em>1</em>.':'Once per fight, if you would drop to 0, you stay at <em>1</em>.',
 'Ves la siguiente carta de la horda antes de que salga.':'See the next horde card before it comes out.',
 'Cuando encuentras suero, la infección baja <em>1</em> más.':'When you find serum, the infection drops <em>1</em> more.',
 'Colt M1911 ×2':'Colt M1911 ×2','Munición x20 ×2':'Ammo x20 ×2',
 'Tu primer explosivo de cada combate roba <em>1</em> carta.':'Your first explosive in each fight draws <em>1</em> card.',
 'Cuando un zombi muere por explosión, el siguiente recibe <em>2</em> de daño.':'When a zombie dies in an explosion, the next one takes <em>2</em> damage.',
 'Empiezas cada combate con una Granada Mk 2 en la mano.':'Start each fight with a Mk 2 Grenade in your hand.',
 'Una vez por combate, tu explosivo hace el <em>doble</em>.':'Once per fight, your explosive deals <em>double</em>.',
 '<em>+2</em> de daño contra zombis con la salud completa.':'<em>+2</em> damage against zombies at full health.',
 'Si no juegas armas en una ronda, tu siguiente disparo hace <em>+4</em>.':'If you play no weapons in a round, your next shot deals <em>+4</em>.',
 '<em>1</em> de cada <em>4</em> disparos es crítico y hace el doble.':'<em>1</em> in every <em>4</em> shots is a critical hit and deals double.',
 'Si tu primer disparo de la ronda mata a un zombi, recuperas <em>1</em> de salud.':'If your first shot of the round kills a zombie, you recover <em>1</em> health.',
 'A DISTANCIA -1':'AT RANGE -1', 'COBERTURA':'COVER','COB':'COV', 'El Eclipse':'The Eclipse','En <b>3</b> días el sol se apaga. El Eclipse dura <b>2</b> días: salen las anomalías y el Intendente cierra.':'In <b>3</b> days the sun goes dark. The Eclipse lasts <b>2</b> days: the anomalies come out and the Quartermaster closes.','El sol con una mordida negra sobre el campo':'The sun with a black bite out of it, over the field','ECLIPSE EN 3 DÍAS':'ECLIPSE IN 3 DAYS',
 'Diente de oro':'Gold Tooth','Casquillo de la suerte':'Lucky Casing','Encendedor de trinchera':'Trench Lighter','La moneda negra':'The Black Coin','CASQUILLO +10 MUNICIÓN':'LUCKY CASING +10 AMMO','ENCENDEDOR +1 CIGARRO':'LIGHTER +1 SMOKE',
 'La cuenta de Sánchez':"Sánchez's Count",'La libreta de Russo':"Russo's Notebook",'La última carga de Muro':"Muro's Last Charge",'La bala sin disparar':'The Unfired Round',
 'Tu siguiente arma <b>no gasta munición</b> y hace <b>+4</b>.':'Your next weapon <b>costs no ammo</b> and deals <b>+4</b>.','Recuperas <b>4</b> de salud y tu infección baja <b>1</b>.':'Restore <b>4</b> health and your infection drops by <b>1</b>.',
 '<b>10</b> de daño a <b>todos</b> los zombis. No gasta munición.':'<b>10</b> damage to <b>all</b> zombies. Costs no ammo.','Tu siguiente disparo hace el <b>triple</b> de daño.':'Your next shot deals <b>triple</b> damage.',
 'SIGUIENTE ARMA GRATIS +4':'NEXT WEAPON FREE +4','SIGUIENTE DISPARO ×3':'NEXT SHOT ×3','BALA SIN DISPARAR ×3':'UNFIRED ROUND ×3',
 'Placas de identificación con muescas, colgadas de su cadena':'Notched dog tags hanging from their chain','Libreta de campaña llena de notas y dibujos':'Field notebook full of notes and sketches','Carga de demolición hecha a mano, con su mecha':'Hand-built demolition charge with its fuse','Un solo cartucho de rifle con una muesca':'A single rifle cartridge with a notch','UN TIRO, UNA BAJA +1':'ONE SHOT, ONE KILL +1','UN TIRO, UNA BAJA +10 MUNICIÓN':'ONE SHOT, ONE KILL +10 AMMO','Una vez por día, si tu primer disparo de la ronda mata a un zombi, recuperas <em>10</em> de munición.':'Once a day, if your first shot of the round kills a zombie, you get <em>10</em> ammo back.',
 // ---- descripción de la ilustración (sale si la imagen no carga) ----
 "Artillero de bombardero con chaleco antimetralla":"Bomber gunner in a flak vest",
 "Botella con trapo encendido sobre una caja":"Bottle with a burning rag on a crate",
 "Botiquín abierto con vendas y jeringas":"Open first aid kit with bandages and syringes",
 "Caja de cartuchos abierta":"Open box of cartridges",
 "Caja de munición roja llena de cartuchos":"Red ammo box full of cartridges",
 "Cajas bajando de un camión en la noche":"Crates unloaded from a truck at night",
 "Cajas bajando de una lancha en la playa":"Crates unloaded from a landing craft on the beach",
 "Carabina M1 recargada en una mochila":"M1 Carbine leaning on a backpack",
 "Cartuchos Mark VII en su cargador":"Mark VII rounds in their clip",
 "Cruz de bronce con cinta carmesí":"Bronze cross with a crimson ribbon",
 "Cuchillo clavado en un tablón de la trinchera":"Knife stuck in a trench plank",
 "Cuchillo de trinchera M3 clavado en una caja":"M3 trench knife stuck in a crate",
 "Doctor de bata blanca ensangrentada, infectado":"Infected doctor in a bloody white coat",
 "Dos peines de 5 balas sobre una manta caqui":"Two 5-round clips on a khaki blanket",
 "Dos peines de 8 balas para M1 Garand sobre una manta":"Two 8-round M1 Garand clips on a blanket",
 "Enfermera de campaña infectada con su maletín":"Infected field nurse with her bag",
 "Explorador infectado saltando desde la oscuridad":"Infected scout leaping out of the dark",
 "Fusil M1 Garand acostado sobre una caja":"M1 Garand rifle lying on a crate",
 "Fusil acostado sobre el parapeto":"Rifle lying on the parapet",
 "Fusil automático BAR con bípode sobre sacos":"BAR automatic rifle on its bipod over sandbags",
 "Fusil montado en su armazón de espejos":"Rifle mounted in its mirror frame",
 "Granadas en una charola de madera":"Grenades in a wooden tray",
 "Mochila abierta tirada en la arena":"Open backpack dropped in the sand",
 "Mochila abierta tirando equipo viejo":"Open backpack spilling old gear",
 "Muro de sacos de arena recién apilado":"Freshly stacked sandbag wall",
 "Oficial con gorra y abrigo largo, ojos verdes":"Officer in a cap and long coat, green eyes",
 "Pistola Colt recargada en un saco":"Colt pistol leaning on a sack",
 "Revólver recargado en un saco de arena":"Revolver leaning on a sandbag",
 "Rifle Springfield con mira recargado en un parapeto":"Scoped Springfield rifle leaning on a parapet",
 "Silbato y reloj de bolsillo sobre una caja":"Whistle and pocket watch on a crate",
 "Soldado con casco y media cara podrida":"Soldier in a helmet with half his face rotted",
 "Soldado hinchado, cubierto de bubones verdes":"Bloated soldier covered in green buboes",
 "Soldado infectado arrastrando los pies por la trinchera":"Infected soldier shuffling through the trench",
 "Soldado recogiendo equipo caído en el lodo":"Soldier picking up fallen gear in the mud",
 "Soldados cambiando de puesto en la trinchera":"Soldiers changing posts in the trench",
 "Subfusil Thompson sobre la mesa de intendencia":"Thompson SMG on the quartermaster's table",
 "Zombi con la mandíbula abierta, gritando":"Zombie screaming with its jaw wide open",
 "Zombi corriendo entre el alambre de púas":"Zombie running through the barbed wire",
 "Zombi enorme con restos de uniforme":"Huge zombie in the remains of a uniform",
 // ---- tanda 2 ----
 'Perro infectado':'Infected Dog','Zapador infectado':'Infected Sapper','Gaseado':'Gassed Soldier','Rezagado':'Straggler',
 'Ataca por <b>4</b>.':'Attacks for <b>4</b>.','Ataca por <b>1</b>.':'Attacks for <b>1</b>.',
 'Ataca por <b>2</b>. <b>Jauría:</b> si queda otro Perro en la horda, sale con él.':'Attacks for <b>2</b>. <b>Pack:</b> if another Dog is left in the horde, it comes out with it.',
 'Ataca por <b>2</b>. Al morir <b>explota</b>: 3 de daño a ti y a los demás zombis.':'Attacks for <b>2</b>. When it dies it <b>explodes</b>: 3 damage to you and to the other zombies.',
 'Ataca por <b>3</b>. Mientras esté en la mesa, tus armas de fuego cuestan <b>10</b> más.':'Attacks for <b>3</b>. While it is on the table, your firearms cost <b>10</b> more.',
 'Paracaidista infectado colgado de su paracaídas en un árbol':'Infected paratrooper hanging from his parachute in a tree','Perro militar infectado gruñendo':'Snarling infected military dog',
 'Zapador infectado con dinamita amarrada al pecho':'Infected sapper with dynamite strapped to his chest','Soldado infectado con máscara de gas rota':'Infected soldier in a cracked gas mask',
 'Zombi débil que se arrastra detrás de los demás':'Weak zombie crawling behind the others',
 'Browning M1919':'Browning M1919','Ametralladora':'Machine gun','Escopeta':'Shotgun','Escopeta M1897':'M1897 Shotgun','Caja de munición':'Ammo Crate','Seguir avanzando':'Keep Pushing',
 '<b>18</b> de daño.':'<b>18</b> damage.',
 '<b>8</b> de daño a uno, o <b>4</b> y <b>4</b> a dos zombis.':'<b>8</b> damage to one, or <b>4</b> and <b>4</b> to two zombies.',
 '<b>Cobertura 3</b> por hoy: cada ataque que recibas hace 3 menos.':'<b>Cover 3</b> for today: every attack you take deals 3 less.',
 '<b>+20</b> de munición. Roba <b>1</b>.':'<b>+20</b> ammo. Draw <b>1</b>.',
 'Roba <b>1</b>. Cuando limpies la mesa, puedes sacar <b>otro</b> zombi sin gastar ronda; ese vale <b>+1</b> medalla.':'Draw <b>1</b>. When you clear the table, you can draw <b>another</b> zombie without spending a round; it is worth <b>+1</b> medal.',
 'Ametralladora Browning sobre sacos de arena':'Browning machine gun over sandbags','Escopeta de trinchera junto a cartuchos rojos':'Trench shotgun next to red shells',
 'Caja de munición abierta llena de cartuchos':'Open ammo can full of cartridges','Soldado cruzando el seto hacia el campo':'Soldier pushing through the hedgerow into the field',
 '¡JAURÍA!':'PACK!','¡GAS! ARMAS +10':'GAS! WEAPONS +10','¡EXPLOTA!':'IT EXPLODES!','SEGUIR AVANZANDO':'KEEP PUSHING','+1 MEDALLA':'+1 MEDAL',
 // ---- etiquetas que salen junto al zombi ----
 '+2 RITMO':'+2 RHYTHM','+1 BAYONETA':'+1 BAYONET','+2 EXPLOSIVO':'+2 EXPLOSIVE','GRAN ESTRUENDO ×2':'BIG BANG ×2','+2 OJO DE HALCÓN':'+2 HAWK EYE',
 '+4 PACIENCIA':'+4 PATIENCE','PRIMER DISPARO ×2':'FIRST SHOT ×2','¡TIRO A LA CABEZA! ×2':'HEADSHOT! ×2','+2 COBERTURA':'+2 COVER','RÁFAGA LARGA':'LONG BURST',
 'MECHA CORTA':'SHORT FUSE','LA LIBRETA ×2':'THE NOTEBOOK ×2','ARMA PERDIDA':'WEAPON LOST','UN SOLO USO':'SINGLE USE','SIGUIENTE ARMA +2':'NEXT WEAPON +2',
 '¡EMBOSCADA!':'AMBUSH!','¡AÚLLA! LLAMA A OTRO':'HOWL! IT CALLS ANOTHER','¡SALE OTRO DE LA HORDA!':'ANOTHER ONE COMES OUT!','+1 SALUD':'+1 HEALTH','METRALLA':'SHRAPNEL',
 'BOLSILLOS LLENOS':'FULL POCKETS','RECARGA RÁPIDA':'QUICK RELOAD','¡ACTÚA PRIMERO!':'STRIKES FIRST!','TOMA IMPULSO':'BUILDS MOMENTUM','MORFINA':'MORPHINE',
 '+1 OFICIAL':'+1 OFFICER','EN LLAMAS':'ON FIRE','NORMAL':'NORMAL',
 // ---- tanda 3 ----
 'Saqueador infectado':'Infected Looter','Tanquista infectado':'Infected Tanker','Desmembrado':'Dismembered','Comando infectado':'Infected Commando',
 'Sargento infectado':'Infected Sergeant','Experimento fugado':'Escaped Experiment','Mula de carga':'Pack Mule','Mano reptante':'Crawling Hand',
 'Ataca por <b>2</b>. Si se escapa se lleva <b>10</b> suministros; si lo matas, los recuperas.':'Attacks for <b>2</b>. If it gets away it takes <b>10</b> supplies; kill it to get them back.',
 'Ataca por <b>2</b>. Al aparecer mete una <b>Mano reptante</b> en tu descarte (máx. 2). Si lo matas, sus manos se van.':'Attacks for <b>2</b>. When it appears it puts a <b>Crawling Hand</b> in your discard pile (max 2). Kill it and its hands go away.',
 'Ataca por <b>3</b>. Si se escapa, vuelve con la <b>salud completa</b>.':'Attacks for <b>3</b>. If it gets away, it comes back at <b>full health</b>.',
 'No ataca. Si la matas da <b>40</b> suministros. Huye al acabar el día y conserva su daño.':'Does not attack. Kill it for <b>40</b> supplies. It runs off at the end of the day and keeps its damage.',
 'No se juega. Al robarla te hace <b>1</b> de daño y se va al descarte.':'Cannot be played. When you draw it, it deals <b>1</b> damage to you and goes to the discard pile.',
 'Saqueador infectado con un costal de provisiones robadas':'Infected looter with a sack of stolen supplies','Tanquista quemado saliendo de un tanque destruido':'Burned tanker climbing out of a wrecked tank',
 'Zombi sin piernas arrastrándose por la trinchera':'Legless zombie dragging itself through the trench','Comando infectado saltando desde las sombras':'Infected commando lunging out of the shadows',
 'Sargento enorme con silbato y pala de trinchera':'Huge sergeant with a whistle and a trench shovel','Experimento con bata de paciente y sueros clavados':'Experiment in a patient gown with serum vials stuck in him',
 'Mula infectada cargada de cajas de suministros':'Infected mule loaded with supply crates','Mano de zombi arrastrándose sola sobre la mesa':'Zombie hand crawling across the table by itself',
 'Kar 98k con mira':'Scoped Kar 98k','Lanzallamas M2':'M2 Flamethrower','Escopeta Ithaca 37':'Ithaca 37 Shotgun','Suero Lázaro':'Lazarus Serum','Bencedrina':'Benzedrine','Suero de furia':'Fury Serum',
 'Lanzallamas':'Flamethrower','Suministro':'Supply','Zombi':'Zombie',
 '<b>10</b> de daño. Si lo mata, roba <b>1</b>.':'<b>10</b> damage. If it kills, draw <b>1</b>.',
 '<b>5</b> de daño a <b>todos</b> y los deja <b>en llamas</b>.':'<b>5</b> damage to <b>all</b> and sets them <b>on fire</b>.',
 '<b>7</b> de daño. Puedes dispararla <b>dos veces</b> el mismo día.':'<b>7</b> damage. You can fire it <b>twice</b> in the same day.',
 '<b>+5</b> de salud máxima para siempre y te cura por completo. <b>Un solo uso.</b>':'<b>+5</b> max health for good and heals you fully. <b>Single use.</b>',
 'Hoy: <b>+4</b> de salud temporal. Roba <b>2</b>. <b>Un solo uso.</b>':'Today: <b>+4</b> temporary health. Draw <b>2</b>. <b>Single use.</b>',
 'Hoy tus armas hacen <b>+3</b>. Al terminar el día pierdes <b>3</b> de salud. <b>Un solo uso.</b>':'Today your weapons deal <b>+3</b>. At the end of the day you lose <b>3</b> health. <b>Single use.</b>',
 'Fusil Kar 98k capturado, con mira':'Captured Kar 98k rifle with a scope','Lanzallamas con sus tanques junto a los sacos':'Flamethrower and its tanks by the sandbags',
 'Escopeta Ithaca sobre el cofre de un jeep':'Ithaca shotgun on the hood of a jeep','Jeringa con suero dorado en un estuche de terciopelo':'Syringe of golden serum in a velvet case',
 'Lata de pastillas de bencedrina sobre una caja':'Tin of Benzedrine tablets on a crate','Autoinyector roto con suero rojo hirviendo':'Cracked auto-injector with boiling red serum',
 'SE QUEMA':'BURNING',
 '¡UNA MANO SE TE METE!':'A HAND CRAWLS IN!','LA MULA HUYE':'THE MULE FLEES','¡UNA MULA CARGADA!':'A LOADED MULE!','LISTA PARA OTRO TIRO':'READY FOR ANOTHER SHOT','¡ABATIDO! ROBA 1':'KILL! DRAW 1',
 // tanda 4: eventos, jefes y holos
 '¡Horda!':'Horde!','Trampa cazabobos':'Booby Trap','Noche cerrada':'Pitch-Black Night','Lanzamiento aéreo':'Airdrop','Puesto de socorro':'Aid Station','Búnker abandonado':'Abandoned Bunker',
 'Salen <b>3</b> zombis de golpe. Cada zombi extra que mates vale <b>+1</b> medalla.':'<b>3</b> zombies come out at once. Each extra zombie you kill is worth <b>+1</b> medal.',
 'Pierdes <b>2</b> de salud. Demoliciones la desarma y se queda con la granada.':'You lose <b>2</b> health. Demolitions disarms it and keeps the grenade.',
 'Hoy todos los zombis pegan <b>+1</b>.':'Today every zombie hits for <b>+1</b>.',
 'Tres cartas boca abajo: toca una y te la llevas.':'Three cards face down: tap one and it is yours.',
 'Recuperas <b>4</b> de salud.':'You restore <b>4</b> health.',
 '¿Lo registras? Puede haber <b>20</b> suministros… o un zombi que ataca primero.':'Search it? There may be <b>20</b> supplies… or a zombie that attacks first.',
 'El Remendado':'The Stitched One','Paciente Cero':'Patient Zero',
 'El Zancudo':'The Stilt Walker','El Sacristán':'The Sexton','El Trapero':'The Rag Man','Los Gemelos':'The Twins','Gemelo':'Twin',
 'Ataca por <b>5</b> e <b>ignora tu Cobertura</b>. Cada 2 rondas da un <b>pisotón</b>: tumba a tus soldados de la mesa y te hace <b>1</b> de daño.':'Attacks for <b>5</b> and <b>ignores your Cover</b>. Every 2 rounds it <b>stomps</b>: it knocks your soldiers off the table and deals <b>1</b> damage to you.',
 'Ataca por <b>4</b>. Cada ronda <b>toca la campana</b> y llama a otro zombi de la horda.':'Attacks for <b>4</b>. Every round it <b>rings the bell</b> and calls another zombie from the horde.',
 'Ataca por <b>3</b>. Cada ronda <b>te roba una carta</b> de la mano y la guarda en su pecho. Mátalo y recuperas todas.':'Attacks for <b>3</b>. Every round it <b>steals a card</b> from your hand and keeps it in its chest. Kill it to get them all back.',
 'Son dos (cada uno 30 de vida, ataca por 3). Si cae solo uno, el otro lo levanta al día siguiente: <b>mata a los dos el mismo día</b>.':'There are two (30 health each, attack for 3). If only one falls, the other raises him the next day: <b>kill both on the same day</b>.',
 'La otra mitad de Los Gemelos. Si cae solo, su hermano lo levanta al día siguiente.':'The other half of The Twins. If he falls alone, his brother raises him the next day.',
 'Minijefe. Ataca por <b>4</b>. Al aparecer trae a otro zombi; cuando uno muere junto a él, se <b>remienda 3</b>.':'Miniboss. Attacks for <b>4</b>. It brings another zombie when it appears; when one dies beside it, it <b>stitches 3</b>.',
 'Minijefe. Ataca por <b>4</b>. Si se queda solo, levanta a otro zombi. Cada vez que se escapa: <b>+1</b> de ataque y <b>+1</b> de Blindaje (máx. 3).':'Miniboss. Attacks for <b>4</b>. Left alone, it raises another zombie. Each time it gets away: <b>+1</b> attack and <b>+1</b> Armor (max. 3).',
 'Criatura gigante de patas larguísimas con un cuerno en forma de luna':'Giant creature with extremely long legs and a crescent-moon horn','Zombi muy delgado con máscara de hueso en la puerta de una iglesia':'Very thin zombie with a bone mask in a church doorway',
 'Zombi de cuatro brazos con el pecho lleno de cosas robadas':'Four-armed zombie with its chest full of stolen things','Dos zombis iguales cosidos espalda con espalda':'Two identical zombies stitched back to back',
 'Ataca por <b>4</b>. Cada día sale un zombi a su lado; cuando uno muere junto a él, se <b>remienda 3</b>. No vuelve a la horda.':'Attacks for <b>4</b>. Each day a zombie comes out at its side; when one dies next to it, it <b>stitches back 3</b>. Never returns to the horde.',
 'Ataca por <b>4</b>. Si se queda solo, levanta a otro zombi. Cada día que sigue vivo: <b>+1</b> de ataque y <b>+1</b> de Blindaje (máx. 3).':'Attacks for <b>4</b>. Left alone, it raises another zombie. Each day it stays alive: <b>+1</b> attack and <b>+1</b> Armor (max 3).',
 'Zombi gigante cosido con pedazos de varios soldados':'Giant zombie stitched together from several soldiers','El origen de la plaga saliendo de su cámara de cuarentena':'The source of the plague stepping out of its quarantine chamber',
 'Calibrada':'Calibrated','+2 de daño (+1 por golpe si pega varias veces).':'+2 damage (+1 per hit if it hits several times).','Ligera':'Light','Cuesta 10 menos de munición.':'Costs 10 less ammo.',
 'Rápida':'Quick','Roba 1.':'Draw 1.','Perforante':'Piercing','Ignora el Blindaje.':'Ignores Armor.','Incendiaria':'Incendiary','Deja al zombi en llamas.':'Sets the zombie on fire.',
 'De trofeo':'Trophy','+5 suministros si mata.':'+5 supplies if it kills.','Dos usos':'Two uses','Se puede usar dos veces.':'Can be used twice.','Le queda 1 uso.':'1 use left.',
 'Caja llena':'Full box','+10 de munición extra.':'+10 extra ammo.','Bien empacada':'Well packed','Trazadora':'Tracer','Tu siguiente arma hace +2.':'Your next weapon deals +2.',
 'De reserva':'Reserve','Guarda 10 de munición para mañana.':'Saves 10 ammo for tomorrow.','Dosis doble':'Double dose','+2 a su efecto.':'+2 to its effect.',
 'Estabilizadora':'Stabilizing','Baja 1 la infección.':'Lowers the infection by 1.','Con vendas':'With bandages','Cobertura 1 por hoy.':'Cover 1 for today.',
 'Ágil':'Nimble','Roba 1 extra.':'Draw 1 extra.','Con parque':'With ammo','+10 de munición.':'+10 ammo.','Táctica':'Tactical','Atrincherada':'Dug in',
 'EVENTO':'EVENT','PASAS DE LARGO':'YOU WALK PAST','¡VIENEN TRES!':'THREE INCOMING!','¡DESARMADA!':'DISARMED!','ZOMBIS +1 HOY':'ZOMBIES +1 TODAY','¡HABÍA UNO ADENTRO!':'ONE WAS INSIDE!',
 'TROFEO +5':'TROPHY +5','+10 PARA MAÑANA':'+10 FOR TOMORROW','−1 INFECCIÓN':'−1 INFECTION','+10 MUNICIÓN':'+10 AMMO','LE QUEDA 1 USO':'1 USE LEFT','TRAE A OTRO':'BRINGS ANOTHER','LEVANTA A OTRO':'RAISES ANOTHER',
 // tanda 5A: zombis que se bufan y Granada de humo
 'Adiestrador':'Dog Handler','Camillero infectado':'Infected Stretcher-Bearer','Corneta':'Bugler','Granada de humo':'Smoke Grenade',
 'Ataca por <b>2</b>. Al aparecer suelta a un <b>Perro</b>. Mientras siga en la mesa, los demás zombis tienen <b>+1</b> ataque y <b>+2</b> salud.':'Attacks for <b>2</b>. When it appears it lets a <b>Dog</b> loose. While it stays on the table, the other zombies get <b>+1</b> attack and <b>+2</b> health.',
 'Ataca por <b>2</b>. Sale con su pareja. Si al final de la ronda solo cayó uno, el otro lo <b>levanta</b> con 4 de salud.':'Attacks for <b>2</b>. Comes out with his partner. If only one of them fell by the end of the round, the other <b>picks him up</b> with 4 health.',
 'Ataca por <b>1</b>. Al final de cada ronda que siga en la mesa, toca y sale <b>otro zombi</b> de la horda.':'Attacks for <b>1</b>. At the end of every round it stays on the table, it blows and <b>another zombie</b> comes out of the horde.',
 'Esta ronda se apagan los bufos de los zombis y ninguno llama refuerzos. Roba <b>1</b>. <b>Un solo uso.</b>':'This round the zombies lose their buffs and none of them can call for backup. Draw <b>1</b>. <b>Single use.</b>',
 'Adiestrador de perros infectado con cadenas en las manos':'Infected dog handler holding chains','Camillero infectado arrastrando una camilla':'Infected stretcher-bearer dragging a stretcher',
 'Corneta infectado tocando sobre los escombros':'Infected bugler blowing on top of the rubble','Bote de humo sobre una lona':'Smoke canister on a tarp',
 'JAURÍA: +1 ATAQUE · +2 SALUD':'PACK: +1 ATTACK · +2 HEALTH','¡SUELTA A LOS PERROS!':'LETS THE DOGS LOOSE!','¡LEVANTA A SU PAREJA!':'PICKS UP HIS PARTNER!','¡VIENE CON SU PAREJA!':'HE BRINGS HIS PARTNER!','¡TOCA LA CORNETA!':'BLOWS THE BUGLE!',
 'SE APAGA EL BUFO':'BUFF GONE','HUMO: SIN BUFOS NI REFUERZOS':'SMOKE: NO BUFFS, NO BACKUP','HUMO':'SMOKE','+1 JAURÍA':'+1 PACK',
 // tanda 5B: escuadrón
 'Granadero':'Grenadier','Ametrallador':'Machine Gunner','Tirador':'Marksman','Camillero':'Field Medic','Escopetero':'Trench Gunner','Zapador':'Combat Engineer','Radio':'Radioman',
 'Granadas':'Grenades','Rifle con mira':'Scoped rifle','Escopeta de trinchera':'Trench shotgun','Pala y minas':'Shovel and mines','Radio de campaña':'Field radio',
 'Lanza una granada: <b>4</b> a todos. Si mata, lanza otra.':'Throws a grenade: <b>4</b> to all. If it kills, he throws another.',
 '<b>3</b> de daño por cada zombi en la mesa, al azar. Si quedan 2 o más, repite.':'<b>3</b> damage for each zombie on the table, at random. If 2 or more are left, he repeats.',
 '<b>7</b> al zombi con más salud. Si lo mata, dispara a otro.':'<b>7</b> to the zombie with the most health. If it dies, he shoots another.',
 'Te cura <b>2</b>, +1 por cada zombi en la mesa. Si sigues a media salud o menos, te cura otra vez.':'Heals you <b>2</b>, +1 for each zombie on the table. If you are still at half health or less, he heals you again.',
 '<b>5</b> al zombi apuntado y <b>2</b> a los demás. Si mata, te da Cobertura 1 y dispara otra vez.':'<b>5</b> to the targeted zombie and <b>2</b> to the rest. If he kills, you get Cover 1 and he fires again.',
 'Prende a todos los zombis. Si alguno ya ardía, <b>3</b> a todos; si mata, repite.':'Sets every zombie on fire. If one was already burning, <b>3</b> to all; if he kills, he repeats.',
 '<b>Cobertura 2</b> esta ronda. Con 2 o más zombis deja una mina: el siguiente que salga recibe 5.':'<b>Cover 2</b> this round. With 2 or more zombies he lays a mine: the next one to come out takes 5.',
 'Llama a otro soldado de tu escuadrón. Si no hay otro, te da +10 de munición y robas 1.':'Calls another soldier from your squad. If there is none, you get +10 ammo and draw 1.',
 'Sangre fría':'Cold Blood','+2 de daño si hay 3 zombis en la mesa.':'+2 damage if there are 3 zombies on the table.',
 'Cazalíderes':'Leader Hunter','Doble daño contra Adiestrador, Corneta, Camilleros y jefes.':'Double damage against Dog Handler, Bugler, Stretcher-Bearers and bosses.',
 'Rematador':'Finisher','+3 de daño a los zombis heridos.':'+3 damage to wounded zombies.',
 'Mano larga':'Long Reach','Encadena una vez más.':'Chains one more time.',
 'Buen camarada':'Good Buddy','Al irse, robas 1 carta.':'When he leaves, you draw 1 card.',
 'Suertudo':'Lucky','1 de cada 4 veces se queda y actúa otra ronda.':'1 time in 4 he stays and acts another round.',
 'Parque propio':'Own Ammo','Al llegar te da +10 de munición.':'When he arrives he gives you +10 ammo.',
 'Nervioso':'Jumpy','Con 3 zombis en la mesa se paraliza y no actúa.':'With 3 zombies on the table he freezes and does nothing.',
 'Tragón':'Big Eater','Cada vez que lo llamas cuesta 5 suministros.':'Every time you call him it costs 5 supplies.',
 '¡SE PARALIZA!':'FREEZES!','¡OTRA VEZ!':'AGAIN!','¡GRANADA!':'GRENADE!','¡RÁFAGA!':'BURST!','¡DISPARO!':'SHOT!','¡ESCOPETAZO!':'SHOTGUN BLAST!','¡FUEGO!':'FIRE!',
 'DEJA UNA MINA':'LAYS A MINE','¡PIDE REFUERZOS!':'CALLS FOR BACKUP!','−5 SUMINISTROS':'−5 SUPPLIES','¡SE QUEDA!':'HE STAYS!','ROBAS 1':'DRAW 1',
 'Soldado acorralado':'Cornered Soldier','Patrulla perdida':'Lost Patrol','Prisionero':'Prisoner','Colt de mando':'Command Colt',
 'Un soldado pelea a tu lado contra los zombis que lo acechan. Si los matas a todos, puedes <b>reclutarlo</b>.':'A soldier fights by your side against the zombies stalking him. Kill them all and you can <b>recruit him</b>.',
 'Dos soldados perdidos: puedes llevarte a <b>uno</b> a tu escuadrón.':'Two lost soldiers: you can take <b>one</b> into your squad.',
 'Lo cuida el zombi más fuerte de la horda. Si lo matas <b>hoy</b>, lo liberas.':'The strongest zombie in the horde guards him. Kill it <b>today</b> and you free him.',
 'Soldado contra la pared de un callejón, rodeado por tres zombis':'Soldier against an alley wall, surrounded by three zombies','Dos soldados saliendo de la niebla, uno herido':'Two soldiers coming out of the fog, one wounded',
 'Soldado encerrado en una jaula, con un zombi de guardia':'Soldier locked in a cage, with a zombie on guard','Pistola Colt con silbato de mando':'Colt pistol with a command whistle',
 '<b>5</b> de daño. Roba <b>1</b>. <b>Llama</b> a un soldado de tu escuadrón.':'<b>5</b> damage. Draw <b>1</b>. <b>Call</b> a soldier from your squad.',
 'Ataca por <b>2</b>. Ya salió quemado de su tanque: <b>no arde</b>.':'Attacks for <b>2</b>. It already crawled out of its tank burnt: <b>it does not burn</b>.','NO ARDE':'WILL NOT BURN',
 'Ataca por <b>3</b>. <b>Blindaje 1:</b> cada golpe que recibe hace 1 menos.':'Attacks for <b>3</b>. <b>Armor 1:</b> every hit it takes deals 1 less.',
 'Camuflaje':'Camouflage','El primer zombi de cada combate no te ve: no te ataca en la primera ronda.':'The first zombie of each combat cannot see you: it does not attack you in the first round.',
 'Si tu primer disparo de la ronda mata a un zombi, tu siguiente disparo también hace el <em>doble</em>.':'If your first shot of the round kills a zombie, your next shot also deals <em>double</em>.',
 'Ves la siguiente carta de la horda, y el primer zombi de cada combate llega con <em>2</em> de daño.':'You see the next horde card, and the first zombie of each combat arrives with <em>2</em> damage.',
 'NO TE VE':'CANNOT SEE YOU','¡TIRO A LA CABEZA!':'HEADSHOT!','IGNORA TU COBERTURA':'IGNORES YOUR COVER',
 // ---- Eclipse (9-dic) ----
 'El Heraldo':'The Herald','El Acechador':'The Lurker','El Hurtador':'The Thief','El Espejo':'The Mirror',
 'Corazón del Eclipse':'Heart of the Eclipse','Ojo del Eclipse':'Eye of the Eclipse','Esquirla de Espejo':'Mirror Shard','Eclipse':'Eclipse','ANOMALÍA':'ANOMALY',
 'Ataca por <b>5</b> e <b>ignora tu Cobertura</b>. La más grande del Eclipse.':'Attacks for <b>5</b> and <b>ignores your Cover</b>. The largest of the Eclipse.',
 'Ataca por <b>4</b>. Está <b>oculto</b>: no le haces daño hasta que te ataque la primera vez.':'Attacks for <b>4</b>. It is <b>hidden</b>: you cannot damage it until it attacks you for the first time.',
 'Ataca por <b>3</b>. Al aparecer <b>te roba una carta</b> de la mano. Mátalo y te la devuelve en holo.':'Attacks for <b>3</b>. When it appears it <b>steals a card</b> from your hand. Kill it and you get it back as a holo.',
 'Ataca por <b>3</b>. Al aparecer <b>copia</b> al zombi que tenga al lado; la copia no vuelve a la horda.':'Attacks for <b>3</b>. When it appears it <b>copies</b> the zombie next to it; the copy never returns to the horde.',
 '<b>+2</b> de salud máxima para siempre y la infección baja a <b>0</b>. Un solo uso.':'<b>+2</b> max health for good and the infection drops to <b>0</b>. Single use.',
 'Mira las <b>3</b> cartas de arriba de la horda y elige cuál sale primero.':'Look at the top <b>3</b> cards of the horde and choose which one comes out first.',
 'Tu siguiente arma <b>dispara dos veces</b>.':'Your next weapon <b>fires twice</b>.',
 'Criatura de patas larguísimas con un cuerno en forma de luna bajo un eclipse':'Creature with very long legs and a moon-shaped horn under an eclipse',
 'Anomalía muy delgada escondida en la sombra de una iglesia':'Very thin anomaly hiding in the shadow of a church',
 'Anomalía de cuatro brazos con el pecho lleno de cosas robadas':'Four-armed anomaly with its chest full of stolen things',
 'Dos cuerpos iguales unidos como un reflejo':'Two identical bodies joined like a reflection',
 'Un corazón negro que late dentro de un frasco':'A black heart beating inside a jar','Un ojo sin párpado en una placa de hueso':'A lidless eye in a plate of bone','Un pedazo de espejo roto que refleja otra cosa':'A piece of broken mirror that reflects something else',
 'NO LO VES':'YOU CANNOT SEE IT','¡AHORA LO VES!':'NOW YOU SEE IT!','¡TE ROBA UNA CARTA!':'IT STEALS A CARD!','¡TE REFLEJA!':'IT REFLECTS!','TE DEVUELVE LO ROBADO':'YOU GET BACK WHAT IT STOLE','CARTA NEGRA':'BLACK CARD',
 'CORAZÓN DEL ECLIPSE':'HEART OF THE ECLIPSE',
 'La Entidad':'The Entity','Eco':'Echo','SE DESDOBLA':'IT UNFOLDS',
 'Ataca por <b>4</b> e <b>ignora tu Cobertura</b>. Al final de cada ronda <b>se desdobla</b>: deja un Eco en la mesa.':'Attacks for <b>4</b> and <b>ignores your Cover</b>. At the end of each round it <b>unfolds</b>: it leaves an Echo on the table.',
 'Ataca por <b>2</b>. Una copia de la Entidad. No vuelve a la horda.':'Attacks for <b>2</b>. A copy of the Entity. It never returns to the horde.',
 'Un soldado repetido muchas veces a la vez, con un eclipse en el pecho':'A soldier repeated many times at once, with an eclipse in his chest','Una copia sin cara de la Entidad':'A faceless copy of the Entity','SIGUIENTE ARMA ×2':'NEXT WEAPON ×2','ESPEJO: OTRA VEZ':'MIRROR: AGAIN','¡LO TIENE CUBIERTO!':'HAS HIM PINNED!','NO PUEDE ACTUAR':'CANNOT ACT',
 'Ataca por <b>4</b>. Cae detrás de ti: <b>ignora tu Cobertura</b>.':'Attacks for <b>4</b>. Drops in behind you: <b>ignores your Cover</b>.',
 'Ataca por <b>4</b>. Mientras esté en la mesa, el primer soldado que llames en cada ronda <b>no actúa</b>.':'Attacks for <b>4</b>. While it is on the table, the first soldier you call each round <b>does not act</b>.',
 'Te cura <b>2</b>, +1 por cada zombi en la mesa; a media salud o menos, otra vez. La primera vez de cada día baja <b>1</b> la infección.':'Heals you <b>2</b>, +1 for each zombie on the table; at half health or less, again. The first time each day he lowers the infection by <b>1</b>.',
 'Trueque':'Barter','Desecha para siempre <b>1</b> carta de tu mano. Ganas <b>10</b> suministros.':'Remove <b>1</b> card in your hand from your deck for good. Gain <b>10</b> supplies.','Soldado cambiando equipo viejo por latas de comida':'Soldier trading old gear for food cans',
 'Bengala de señales':'Signal Flare','<b>Llama</b> a un soldado de tu escuadrón. Roba <b>1</b>.':'<b>Call</b> a soldier from your squad. Draw <b>1</b>.','Pistola de bengalas sobre un mapa':'Flare pistol on a map',
 '¡LO TIENEN RODEADO!':'THEY HAVE HIM SURROUNDED!','¡SON DE LOS NUESTROS!':'THEY ARE OURS!','¡LO TIENEN ENCERRADO!':'THEY HAVE HIM LOCKED UP!',
 // tandas 6 y 7
 'Revólver M1917':'M1917 Revolver','Bayoneta':'Bayonet','Hacha de trinchera':'Trench Axe','Subfusil M3':'M3 Grease Gun','Luger capturada':'Captured Luger','Lata de gasolina':'Gasoline Can',
 'Motosierra':'Chainsaw','Katana':'Katana','MG 42 capturada':'Captured MG 42','Rifle antitanque':'Anti-Tank Rifle','Alambrado':'Wirebound','Centinela':'Sentry','El Payaso':'The Clown','Payasito':'Little Clown',
 '<b>3</b> de daño, <b>+2</b> por cada arma que ya jugaste esta ronda.':'<b>3</b> damage, <b>+2</b> for each weapon you already played this round.',
 '<b>3</b> de daño. Si ya disparaste un <b>fusil</b> esta ronda: <b>6</b> y roba <b>1</b>.':'<b>3</b> damage. If you already fired a <b>rifle</b> this round: <b>6</b> and draw <b>1</b>.',
 '<b>3</b> de daño, <b>+3</b> a zombis heridos. Si mata, vuelve a tu mano.':'<b>3</b> damage, <b>+3</b> against wounded zombies. If it kills, it returns to your hand.',
 '<b>4</b> de daño, <b>+3</b> por cada otro zombi en la mesa.':'<b>4</b> damage, <b>+3</b> for each other zombie on the table.',
 '<b>4</b> de daño. Roba <b>1</b>. Si llamaste a un soldado esta ronda, hace <b>el doble</b>.':'<b>4</b> damage. Draw <b>1</b>. If you called a soldier this round, it deals <b>double</b>.',
 '<b>4</b> de daño a cada zombi que ya esté <b>en llamas</b>.':'<b>4</b> damage to every zombie that is already <b>on fire</b>.',
 '<b>6</b> de daño. Si mata, vuelve a tu mano.':'<b>6</b> damage. If it kills, it returns to your hand.',
 '<b>6</b> de daño a <b>todos</b> los zombis. No gasta munición.':'<b>6</b> damage to <b>all</b> zombies. Uses no ammo.',
 '<b>5</b> de daño <b>4</b> veces a zombis al azar.':'<b>5</b> damage <b>4</b> times to random zombies.',
 '<b>25</b> de daño. Lo que sobre pasa al siguiente zombi.':'<b>25</b> damage. Whatever is left over carries on to the next zombie.',
 'Ataca por <b>2</b>. Va envuelto en alambre de púas: cada golpe <b>cuerpo a cuerpo</b> que le das te devuelve <b>2</b>.':'Attacks for <b>2</b>. It is wrapped in barbed wire: every <b>melee</b> hit you land on it deals <b>2</b> back to you.',
 'Ataca por <b>2</b>. <b>Blindaje 2.</b> Mientras esté en la mesa, los soldados que llames <b>no encadenan</b>.':'Attacks for <b>2</b>. <b>Armor 2.</b> While it is on the table, the soldiers you call <b>do not chain</b>.',
 'Ataca por <b>4</b>. Llama a <b>2 Payasitos</b>: mientras quede uno en la mesa recibe <b>la mitad</b> del daño. Si lo matas, suelta un <b>arma legendaria</b>.':'Attacks for <b>4</b>. Calls <b>2 Little Clowns</b>: while one stays on the table he takes <b>half</b> damage. Kill him and he drops a <b>legendary weapon</b>.',
 'Ataca por <b>2</b>. Mientras siga en la mesa, El Payaso recibe la mitad del daño.':'Attacks for <b>2</b>. While it stays on the table, The Clown takes half damage.',
 'Revólver M1917 con sus clips de media luna':'M1917 revolver with its half-moon clips','Bayoneta calada en la punta de un fusil':'Bayonet fixed to the tip of a rifle','Hacha de trinchera clavada en un tronco':'Trench axe stuck in a log',
 'Subfusil M3 sobre una caja de munición':'M3 submachine gun on an ammo crate','Pistola Luger capturada con su funda':'Captured Luger pistol with its holster','Bidón de gasolina abollado junto a una fogata':'Dented jerrycan next to a campfire',
 'Motosierra de dos hombres manchada de sangre':'Two-man chainsaw stained with blood','Katana de oficial capturada en el Pacífico':'Officer katana captured in the Pacific','Ametralladora MG 42 con su cinta de balas':'MG 42 machine gun with its ammo belt','Rifle antitanque Boys sobre su bípode':'Boys anti-tank rifle on its bipod',
 'Zombi envuelto en alambre de púas':'Zombie wrapped in barbed wire','Centinela infectado con casco y escudo de trinchera':'Infected sentry with helmet and trench shield','Payaso de circo infectado con uniforme de soldado':'Infected circus clown in a soldier uniform','Payaso pequeño infectado con un cuchillo':'Small infected clown with a knife',
 'BAYONETA CALADA +3':'FIXED BAYONET +3','A LA HERIDA +3':'INTO THE WOUND +3','CON EL ESCUADRÓN ×2':'WITH THE SQUAD ×2','VUELVE A TU MANO':'BACK TO YOUR HAND','¡GASOLINA AL FUEGO!':'FUEL ON THE FIRE!',
 '¡NO ENCADENAN!':'NO CHAINING!','EL CENTINELA LO FRENA':'THE SENTRY HOLDS HIM','FUNCIÓN COMPLETA: LA MITAD':'FULL SHOW: HALF DAMAGE','¡LLAMA A SUS PAYASITOS!':'HE CALLS HIS LITTLE CLOWNS!','¡ARMA LEGENDARIA!':'LEGENDARY WEAPON!',
};
// textos con números
const EN_PAT=[
 [/^HERIDO -(\d+)$/,'WOUNDED -$1'],[/^BLINDAJE −(\d+)$/,'ARMOR −$1'],[/^\+(\d+) SUMINISTROS$/,'+$1 SUPPLIES'],
 [/^\+(\d+) PLAGA$/,'+$1 PLAGUE'],[/^COBERTURA -(\d+)$/,'COVER -$1'],[/^\+(\d+) COBERTURA$/,'+$1 COVER'],
 [/^RECUPERAS \+(\d+)$/,'RECOVERED +$1'],[/^\+(\d+) SALUD MÁXIMA$/,'+$1 MAX HEALTH'],[/^\+(\d+) SALUD TEMPORAL$/,'+$1 TEMP HEALTH'],[/^FURIA: ARMAS \+(\d+)$/,'FURY: WEAPONS +$1'],[/^\+(\d+) FURIA$/,'+$1 FURY'],
 [/^TRAMPA −(\d+)$/,'TRAP −$1'],[/^\+(\d+) SALUD$/,'+$1 HEALTH'],[/^SE REMIENDA \+(\d+)$/,'STITCHES BACK +$1'],[/^\+(\d+) NOCHE$/,'+$1 NIGHT'],[/^\+(\d+) CALIBRADA$/,'+$1 CALIBRATED'],[/^\+(\d+) APOYO$/,'+$1 SUPPORT'],[/^¡MINA! −(\d+)$/,'MINE! −$1'],[/^METRALLA −(\d+)$/,'SHRAPNEL −$1'],[/^DIAGNÓSTICO −(\d+)$/,'DIAGNOSIS −$1'],[/^\+(\d+) JAURÍA$/,'+$1 PACK'],[/^JAURÍA: \+(\d+) ATAQUE · \+(\d+) SALUD$/,'PACK: +$1 ATTACK · +$2 HEALTH'],
 [/^\+(\d+) COMBO$/,'+$1 COMBO'],[/^\+(\d+) RODEADO$/,'+$1 SURROUNDED'],[/^ALAMBRE −(\d+)$/,'BARBED WIRE −$1'],[/^ATRAVIESA: (\d+) AL SIGUIENTE$/,'PUNCHES THROUGH: $1 TO THE NEXT']];
function tr(s){
 if(LANG==='es'||s==null||s==='')return s;
 const k=String(s);if(Object.prototype.hasOwnProperty.call(EN,k))return EN[k];
 for(const [r,v] of EN_PAT)if(r.test(k))return k.replace(r,v);
 if(window._faltan)window._faltan.add(k);
 return k;
}
// textos fijos del HTML: el español queda en el HTML y el inglés en data-en
function aplicarIdioma(){
 document.documentElement.lang=LANG;
 document.querySelectorAll('[data-en]').forEach(e=>{if(e._es==null)e._es=e.innerHTML;e.innerHTML=LANG==='en'?e.dataset.en:e._es});
 document.querySelectorAll('[data-en-title]').forEach(e=>{if(e._esT==null)e._esT=e.title;e.title=LANG==='en'?e.dataset.enTitle:e._esT});
 document.querySelectorAll('[data-cab-es]').forEach(e=>e.dataset.cab=LANG==='en'?e.dataset.cabEn:e.dataset.cabEs);
 document.querySelectorAll('.bIdioma').forEach(b=>b.classList.toggle('on',b.dataset.l===LANG));
}
function ponerIdioma(l){LANG=l==='es'?'es':'en';try{localStorage.setItem('horda1944_idioma',LANG)}catch(e){}aplicarIdioma();if(typeof alCambiarIdioma==='function')alCambiarIdioma()}

// ---- diálogos (de textos/dialogos.py) ----
const DLG={
"general": {
"quedarse": [
{
"en": "Have you gone deaf, soldier? There's a massacre out there and you're warming your cot.",
"es": "¿Te volviste sordo, soldado? Allá afuera hay una masacre y tú calentando el catre."
},
{
"en": "Quit hiding, coward. If you don't get out there, your buddy dies, and it's on you.",
"es": "Deja de esconderte, cobarde. Si no sales, tu compañero se muere y será tu culpa."
},
{
"en": "That bug is eating your buddy alive, and you're reading the paper? Move it!",
"es": "Ese virus se está comiendo vivo a tu compañero, ¿y tú leyendo el periódico? ¡Muévete!"
},
{
"en": "Listen up, soldier: either you go out and fight, or you'll be scrubbing latrines for the rest of this war.",
"es": "Escúchame bien, soldado: o sales a pelear o te mando a limpiar letrinas el resto de la guerra."
},
{
"en": "Your buddy thinks you're a hero. Prove him right.",
"es": "Tu compañero cree que eres un héroe. Demuéstrale que no se equivocó."
},
{
"en": "If you're not fighting, you're helping the dead. Your call.",
"es": "Si no estás peleando, estás ayudando a los muertos. Tú decides."
},
{
"en": "In forty-four, cowards don't make it to forty-five, soldier. Get out there.",
"es": "En el 44 los cobardes no llegan al 45, soldado. Sal de ahí."
},
{
"en": "How many more days you plan on hiding in that hole?",
"es": "¿Cuántos días más piensas quedarte metido en ese agujero?"
}
],
"espera": [
{
"en": "Still sitting there, soldier? The clock is ticking for your buddy.",
"es": "¿Sigues ahí sentado, soldado? El reloj corre para tu compañero."
},
{
"en": "I can hear you breathing, soldier. Make up your mind: are you going out or not?",
"es": "Te estoy oyendo respirar, soldado. Decide de una vez: ¿sales o no?"
},
{
"en": "Command waits for no one. Not you, not your buddy.",
"es": "El mando no espera a nadie. Ni a ti ni a tu compañero."
}
],
"critico": [
{
"en": "Your buddy won't last much longer. If you don't bring that cure, get the body bag ready.",
"es": "Tu compañero ya no aguanta mucho. Si no traes esa cura, prepárale la bolsa."
},
{
"en": "Last warning. One more day like this and you'll be carrying his body.",
"es": "Último aviso. Un día más así y vas a tener que cargar su cuerpo."
}
]
},
"comp": {
"bajo": [
{
"en": "It hurts... a little more every day. I can feel it crawling up my arm.",
"es": "Duele... cada día duele un poco más. Siento cómo sube por el brazo."
},
{
"en": "I'm fine. Go on. Just... don't take too long.",
"es": "Estoy bien. Ve tranquilo. Nada más... no tardes."
},
{
"en": "The wound feels hot. They say that's a good sign, right?",
"es": "La herida está caliente. Dicen que eso es buena señal, ¿verdad?"
}
],
"medio": [
{
"en": "I'm cold... I can't feel my legs anymore. Please, find the cure.",
"es": "Tengo frío... ya no siento las piernas. Por favor, consigue la cura."
},
{
"en": "Last night I dreamed about them. I was walking with them.",
"es": "Anoche soñé con ellos. Caminaba con ellos."
},
{
"en": "My hands won't stop shaking. I can't even hold my canteen.",
"es": "Me tiemblan las manos. No puedo ni sostener la cantimplora."
}
],
"alto": [
{
"en": "Don't leave me here... please. I can feel it in my blood. Stay with me a little longer.",
"es": "No me dejes aquí... por favor. Ya lo siento en la sangre. Quédate conmigo un ratito más."
},
{
"en": "I can't see you right anymore... everything looks green.",
"es": "Ya no te veo bien... todo se ve verde."
},
{
"en": "If I get up different... don't hesitate. Shoot.",
"es": "Si me levanto distinto... no lo dudes. Dispara."
}
],
"cobarde": [
{
"en": "I heard the General on the radio... he's right, isn't he? I'm dead weight to you.",
"es": "Oí al General por la radio... tiene razón, ¿verdad? Soy un peso muerto para ti."
},
{
"en": "Why didn't you go out today?",
"es": "¿Por qué no saliste hoy?"
}
],
"alivio": [
{
"en": "That medicine... it took some of the cold away. Thank you.",
"es": "Esa medicina... me quitó un poco el frío. Gracias."
},
{
"en": "For the first time in days, I could sleep.",
"es": "Por primera vez en días pude dormir."
}
]
},
"muerto": {
"en": "{c}'s cot is empty. Someone covered his face with his jacket.",
"es": "La cama de {c} está vacía. Alguien le cubrió la cara con su chaqueta."
},
"heroe": {
"fusilero": {
"mata": [
{
"en": "Stay down.",
"es": "Quédate abajo."
},
{
"en": "That one's for the boys at Omaha.",
"es": "Esa va por los muchachos de Omaha."
},
{
"en": "Next!",
"es": "¡El que sigue!"
},
{
"en": "Not on my watch.",
"es": "No mientras yo esté de guardia."
}
],
"retira": [
{
"en": "Fall back! We'll finish this tomorrow.",
"es": "¡Repliéguense! Esto lo terminamos mañana."
},
{
"en": "Damn it... nobody's dying tonight. Move!",
"es": "Maldita sea... hoy nadie se muere. ¡Muévanse!"
},
{
"en": "Pull back! They'll keep till morning.",
"es": "¡Atrás! Mañana seguirán aquí."
}
],
"payaso": [
{
"en": "Oh my God... there's always a fucking clown.",
"es": "Oh, por Dios... siempre hay un maldito payaso."
},
{
"en": "A clown. Of course it's a clown. It's always a fucking clown.",
"es": "Un payaso. Claro que es un payaso. Siempre es un maldito payaso."
},
{
"en": "Normandy, the Ardennes... and now a goddamn clown.",
"es": "Normandía, las Ardenas... y ahora un maldito payaso."
}
],
"habla": [
{
"en": "Hold on... you can talk?!",
"es": "Espera... ¿¡puedes hablar!?"
},
{
"en": "Did that thing just speak?",
"es": "¿Esa cosa acaba de hablar?"
}
]
},
"medico": {
"mata": [
{
"en": "Sorry, pal. You were already gone.",
"es": "Lo siento, amigo. Ya no había nada que hacer."
},
{
"en": "Time of death... right now.",
"es": "Hora de la muerte... ahora mismo."
},
{
"en": "Clean shot. No suffering.",
"es": "Tiro limpio. No sufrió."
},
{
"en": "Stay down. Please stay down.",
"es": "Quédate abajo. Por favor, quédate abajo."
}
],
"retira": [
{
"en": "We can't save everyone today. Fall back!",
"es": "Hoy no podemos salvar a todos. ¡Atrás!"
},
{
"en": "I'm out of bandages and out of luck. Retreat!",
"es": "Me quedé sin vendas y sin suerte. ¡Retirada!"
},
{
"en": "Back to the tents! Move, move!",
"es": "¡A las tiendas! ¡Rápido, rápido!"
}
],
"payaso": [
{
"en": "Oh my God... why is there always a fucking clown?",
"es": "Oh, por Dios... ¿por qué siempre hay un maldito payaso?"
},
{
"en": "Please tell me that's not a clown... It's a clown.",
"es": "Díganme que eso no es un payaso... Es un payaso."
},
{
"en": "I hate clowns. I hated them before they were dead.",
"es": "Odio a los payasos. Los odiaba desde antes de que estuvieran muertos."
}
],
"habla": [
{
"en": "It... it talks? That's not medically possible!",
"es": "¿Ha... habla? ¡Eso no es médicamente posible!"
},
{
"en": "You can speak?!",
"es": "¿¡Puedes hablar!?"
}
]
},
"demoliciones": {
"mata": [
{
"en": "Boom! Ha! Did you see that?",
"es": "¡Bum! ¡Ja! ¿Viste eso?"
},
{
"en": "Pieces! Little pieces!",
"es": "¡En pedacitos! ¡Pedacitos!"
},
{
"en": "Somebody sweep that up!",
"es": "¡Que alguien barra eso!"
},
{
"en": "That's what I call a dirty job.",
"es": "A eso le llamo yo un trabajo sucio."
}
],
"retira": [
{
"en": "Okay, okay, I'm out of boom! Run!",
"es": "Ya, ya, ¡me quedé sin bum! ¡Corran!"
},
{
"en": "Tactical retreat! That means run, genius!",
"es": "¡Retirada táctica! ¡Eso significa correr, genio!"
},
{
"en": "Next time I'm bringing a bigger bag of dynamite.",
"es": "La próxima traigo un costal de dinamita más grande."
}
],
"payaso": [
{
"en": "Oh my God, a clown?! There's always a fucking clown! Blow it up!",
"es": "¿Oh, por Dios, un payaso? ¡Siempre hay un maldito payaso! ¡Vuélenlo!"
},
{
"en": "A clown? Great. I've always wanted to blow one up.",
"es": "¿Un payaso? Perfecto. Siempre quise volar uno."
},
{
"en": "Why is it always a fucking clown?!",
"es": "¿¡Por qué siempre es un maldito payaso!?"
}
],
"habla": [
{
"en": "Whoa, whoa! It talks?!",
"es": "¡Wow, wow! ¿¡Habla!?"
},
{
"en": "Since when do clowns talk back?!",
"es": "¿¡Desde cuándo los payasos contestan!?"
}
]
},
"francotirador": {
"mata": [
{
"en": "One shot.",
"es": "Un tiro."
},
{
"en": "Another notch.",
"es": "Otra marca en la culata."
},
{
"en": "Easier than elk.",
"es": "Más fácil que un alce."
},
{
"en": "Didn't even see it coming.",
"es": "Ni lo vio venir."
}
],
"retira": [
{
"en": "Bad ground. We pull out.",
"es": "Mal terreno. Nos retiramos."
},
{
"en": "Too many. Live to hunt tomorrow.",
"es": "Son demasiados. Hay que vivir para cazar mañana."
},
{
"en": "Fall back. Quiet.",
"es": "Atrás. En silencio."
}
],
"payaso": [
{
"en": "Oh my God. A clown. There's always a fucking clown.",
"es": "Oh, por Dios. Un payaso. ...Siempre hay un maldito payaso."
},
{
"en": "Clown. Twelve o'clock. Of course.",
"es": "Payaso. A las doce. Claro."
},
{
"en": "I've hunted bears, wolves... never a fucking clown.",
"es": "He cazado osos, lobos... nunca un maldito payaso."
}
],
"habla": [
{
"en": "...It speaks.",
"es": "...Habla."
},
{
"en": "You can talk. Wonderful.",
"es": "Puedes hablar. Maravilloso."
}
]
}
},
"vend": {
"hola": [
{
"en": "Welcome to Supply. If I don't have it, the army lost it.",
"es": "Bienvenido a la intendencia. Si no lo tengo, es que el ejército lo perdió."
},
{
"en": "Still alive. That's good for business.",
"es": "Sigues vivo. Eso es bueno para el negocio."
},
{
"en": "No credit. Dead men don't pay.",
"es": "No fío. Los muertos no pagan."
},
{
"en": "Everything you see belonged to somebody who doesn't need it anymore.",
"es": "Todo lo que ves fue de alguien que ya no lo necesita."
},
{
"en": "Pick fast. That door won't hold another night.",
"es": "Escoge rápido. La puerta no aguanta otra noche."
},
{
"en": "You again? I'm starting to think you're hard to kill.",
"es": "¿Otra vez tú? Empiezo a creer que eres difícil de matar."
}
],
"camion": [
{
"en": "A truck came in last night. The driver didn't.",
"es": "Llegó un camión anoche. El chofer no."
},
{
"en": "New merchandise. Still smells like gunpowder... and something else.",
"es": "Mercancía nueva. Todavía huele a pólvora... y a otra cosa."
},
{
"en": "Fresh stock. Don't ask where it came from.",
"es": "Surtido fresco. No preguntes de dónde salió."
}
],
"arma": [
{
"en": "That one shoots. Most of the time.",
"es": "Esa dispara. Casi siempre."
},
{
"en": "Good iron. Didn't do the last owner much good.",
"es": "Buen fierro. Al dueño anterior no le sirvió de mucho."
},
{
"en": "Aim for the head. Everything else is wasted bullets.",
"es": "Apunta a la cabeza. Lo demás es desperdiciar balas."
},
{
"en": "I cleaned that one myself. Well, most of the blood.",
"es": "Esa la limpié yo mismo. Bueno, casi toda la sangre."
}
],
"mun": [
{
"en": "Bullets. The only thing worth more than gold around here.",
"es": "Balas. Lo único que aquí vale más que el oro."
},
{
"en": "Without ammo, that rifle's just an expensive stick.",
"es": "Sin munición, ese rifle es un palo caro."
},
{
"en": "Count 'em good. Nobody out there's gonna lend you any.",
"es": "Cuéntalas bien. Allá afuera nadie te va a prestar."
}
],
"orden": [
{
"en": "Clean bandages. Well... mostly clean.",
"es": "Vendas limpias. Bueno... casi limpias."
},
{
"en": "That keeps you on your feet one more day. And one more day is a lot.",
"es": "Eso te mantiene en pie un día más. Y un día más es mucho."
},
{
"en": "It's no miracle, but it helps.",
"es": "No hace milagros, pero ayuda."
}
],
"compra": [
{
"en": "Done. No refunds.",
"es": "Hecho. Sin devoluciones."
},
{
"en": "Use it well. I don't wanna buy it back off your corpse.",
"es": "Úsala bien. No quiero comprártela de vuelta a tu cadáver."
},
{
"en": "A pleasure doing business with someone who's still breathing.",
"es": "Un placer hacer negocios con alguien que todavía respira."
},
{
"en": "Nice buy. Hope you live long enough to brag about it.",
"es": "Buena compra. Ojalá vivas para presumirla."
}
],
"pobre": [
{
"en": "That won't even buy you a single cartridge.",
"es": "Con eso no te alcanza ni para el cartucho."
},
{
"en": "We don't take promises here, soldier.",
"es": "Aquí no aceptamos promesas, soldado."
},
{
"en": "Come back when you've got supplies. If you come back.",
"es": "Vuelve cuando tengas suministros. Si vuelves."
},
{
"en": "Do I look like the Red Cross to you?",
"es": "¿Me ves cara de Cruz Roja?"
}
],
"reroll": [
{
"en": "Let me see what's in the back...",
"es": "Déjame ver qué hay atrás..."
},
{
"en": "Let's see if this convinces you, princess.",
"es": "A ver si esto te convence, princesa."
},
{
"en": "Last batch from the front. Still has mud on it.",
"es": "Lo último que llegó del frente. Todavía tiene barro."
},
{
"en": "Picky, huh? That's not how you win a war.",
"es": "Exigente, ¿eh? Así no se gana una guerra."
}
],
"ultimo": [
{
"en": "That was the last crate. Nothing more till tomorrow.",
"es": "Esa era la última caja. Hasta mañana no hay más."
},
{
"en": "That's all there is. Another truck comes tomorrow... if it comes.",
"es": "Ya no hay más. Mañana llega otro camión... si llega."
}
],
"sinRe": [
{
"en": "Out of crates for today. Take it or leave it.",
"es": "Se acabaron las cajas por hoy. Tómalo o déjalo."
},
{
"en": "I got nothing else. Want me to sell you the chair?",
"es": "No tengo más. ¿Quieres que te venda la silla?"
}
],
"vacio": [
{
"en": "You cleaned out my shelf. Even I'm scared now.",
"es": "Me dejaste el estante vacío. Hasta yo tengo miedo."
},
{
"en": "Nothing left. Come back tomorrow, if there is a tomorrow.",
"es": "No queda nada. Vuelve mañana, si mañana existe."
}
],
"infectado": [
{
"en": "Your buddy doesn't look so good. We don't sell miracles here.",
"es": "Tu compañero no se ve bien. Aquí no vendemos milagros."
},
{
"en": "If your friend starts growling, don't bring him in my shop.",
"es": "Si tu amigo empieza a gruñir, no lo traigas a mi tienda."
}
]
},
"charla": {
"salir": [
{
"en": "Be careful out there, {yo}. I've got your back... even if it's just praying.",
"es": "Ve con cuidado, {yo}. Yo te cubro... aunque sea rezando."
},
{
"en": "If you don't come back, who's gonna bring me the cure?",
"es": "Si no regresas, ¿quién me va a traer la cura?"
},
{
"en": "Aim for the head. That's what the sergeant always told me.",
"es": "Apunta a la cabeza. Eso me decía el sargento."
}
],
"grande": [
{
"en": "That one's huge... don't let it reach you.",
"es": "Ese es enorme... no dejes que te alcance."
},
{
"en": "Good Lord, {yo}... look at the size of that thing.",
"es": "Por Dios, {yo}... mira el tamaño de esa cosa."
}
],
"oficial": [
{
"en": "It's an officer! If he falls, the rest lose their order.",
"es": "¡Es un oficial! Si cae, los demás se desordenan."
},
{
"en": "That one's still giving orders... even dead.",
"es": "Ese todavía da órdenes... aunque esté muerto."
}
],
"mata": [
{
"en": "Yes! One less.",
"es": "¡Eso! Uno menos."
},
{
"en": "That's how it's done, {yo}.",
"es": "Así se hace, {yo}."
},
{
"en": "Nice shot. I barely shake anymore when I see them fall.",
"es": "Buen tiro. Ya casi no tiemblo cuando los veo caer."
}
],
"herido": [
{
"en": "You're bleeding, {yo}! Don't push your luck.",
"es": "¡Te están sangrando, {yo}! No te arriesgues de más."
},
{
"en": "Come back alive, you hear me? Alive.",
"es": "Regresa vivo, ¿me oíste? Vivo."
}
],
"raro": [
{
"en": "Smells like blood... smells good. Sorry. I don't know why I said that.",
"es": "Huele a sangre... huele bien. Perdón. No sé por qué dije eso."
},
{
"en": "Sometimes I hear them calling me... from out there.",
"es": "A veces los oigo llamarme... desde allá afuera."
},
{
"en": "I'm hungry, {yo}. But not for food.",
"es": "Tengo hambre, {yo}. Pero no de comida."
}
]
},
"payaso": {
"entrada": [
{
"en": "Did somebody order... a clown?",
"es": "¿Alguien pidió... un payaso?"
},
{
"en": "Honk honk! The show must go on!",
"es": "¡Honk, honk! ¡La función debe continuar!"
},
{
"en": "Step right up, soldier! Front row seats!",
"es": "¡Pase, soldado, pase! ¡Asientos de primera fila!"
}
],
"responde": [
{
"en": "Of course I speak! I'm a zombie clown. What did you expect?",
"es": "¡Claro que hablo! Soy un payaso zombi. ¿Qué esperabas?"
},
{
"en": "Of course I talk! What do you think I am, a mime?",
"es": "¡Claro que hablo! ¿Qué te crees que soy, un mimo?"
},
{
"en": "Talking, biting, juggling... I'm a professional!",
"es": "Hablar, morder, hacer malabares... ¡soy un profesional!"
}
],
"ataca": [
{
"en": "Honk!",
"es": "¡Honk!"
},
{
"en": "Smile for me!",
"es": "¡Sonríeme!"
}
],
"muere": [
{
"en": "The show... is over...",
"es": "La función... se acabó..."
},
{
"en": "Nobody... laughs... at my jokes...",
"es": "Nadie... se ríe... de mis chistes..."
}
]
},
"sold": {
"granadero": {
"llama": [
{
"en": "Fire in the hole!",
"es": "¡Fuego en el agujero!"
},
{
"en": "Grenade out! Get down!",
"es": "¡Granada! ¡Al suelo!"
}
],
"gracias": [
{
"en": "Thought I was done for... I owe you one. Point me at 'em.",
"es": "Creí que era mi fin... te debo una. Dime a quién le tiro."
}
]
},
"ametrallador": {
"llama": [
{
"en": "Hose 'em down!",
"es": "¡Bárranlos!"
},
{
"en": "Belt's loaded. Let 'em come!",
"es": "La cinta está puesta. ¡Que vengan!"
}
],
"gracias": [
{
"en": "Ran out of ammo an hour ago. Got any spare belts?",
"es": "Me quedé sin balas hace una hora. ¿Tienes cintas de sobra?"
}
]
},
"tirador": {
"llama": [
{
"en": "Target acquired.",
"es": "Blanco fijado."
},
{
"en": "Got him in my sights.",
"es": "Lo tengo en la mira."
}
],
"gracias": [
{
"en": "Appreciate it. I don't miss twice.",
"es": "Te lo agradezco. Yo no fallo dos veces."
}
]
},
"camillero": {
"llama": [
{
"en": "Medic coming through!",
"es": "¡Paso al médico!"
},
{
"en": "Hang on, I got you!",
"es": "¡Aguanta, ya te tengo!"
}
],
"gracias": [
{
"en": "I patch people up. I don't usually need patching. Thanks.",
"es": "Yo remiendo gente. No suelo ser el remendado. Gracias."
}
]
},
"escopetero": {
"llama": [
{
"en": "Get in close, ugly.",
"es": "Acércate, feo."
},
{
"en": "Say hello to Mister Twelve-Gauge.",
"es": "Salúdame al señor calibre doce."
}
],
"gracias": [
{
"en": "Still kicking. Mind if I tag along?",
"es": "Sigo pateando. ¿Te molesta si me uno?"
}
]
},
"lanzallamas": {
"llama": [
{
"en": "Light 'em up!",
"es": "¡Quémenlos!"
},
{
"en": "Everybody gets warm tonight.",
"es": "Esta noche todos van a entrar en calor."
}
],
"gracias": [
{
"en": "They tried to put my fire out. Bad idea.",
"es": "Quisieron apagar mi fuego. Mala idea."
}
]
},
"zapador": {
"llama": [
{
"en": "Mind your step, boys.",
"es": "Cuidado dónde pisan, muchachos."
},
{
"en": "Charges set. Don't step there.",
"es": "Cargas puestas. No pises ahí."
}
],
"gracias": [
{
"en": "Much obliged, partner. I know my way around a minefield.",
"es": "Muy agradecido, compañero. Conozco bien los campos minados."
}
]
},
"radio": {
"llama": [
{
"en": "Fire mission, danger close!",
"es": "¡Misión de fuego, peligro cercano!"
},
{
"en": "Requesting support, over!",
"es": "¡Solicito apoyo, cambio!"
}
],
"gracias": [
{
"en": "Radio's busted, but I can still call in a favor. Thanks.",
"es": "La radio está rota, pero todavía puedo pedir un favor. Gracias."
}
]
}
}
};
const dlg=o=>o?(LANG==='es'?o.es:o.en):'';
