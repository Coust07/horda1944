// COMBATE CON DADOS · fichas (etapas 188 y 189). Raúl, 23-dic 12:01: «ya no saldrán hordas, ya serán nomás esos, así que dales habilidades y diferentes tipos de ataque para cada zombi».
// Reglas de base: las del reglamento abierto SRD 5.2 (CC-BY-4.0); los números, los nombres y las habilidades de aquí son propios.
// @nombre|imagen|tipo|CA|dados de PG|velocidad|FUE,DES,CON,INT,SAB,CAR|desafío|rasgos
// A ataque|bono|dado|daño|alcance (0 cerca·1 medio·2 lejos)|efectos si pega (clave, o clave:CD:atributo si hay salvación)
// S habilidad|CD|atributo|dado|daño|alcance|a quién (1, 2, f o a = la mitad del pelotón (antes eran el frente y la retaguardia), t todos)|efectos si falla|recarga (se recupera con ese número o más en 1d6; u1 = una vez)
// G apoyo a los suyos|clase|valor|recarga · M ataque múltiple (números de los A) · R reacción · L puntos|opciones legendarias · K guarida · F cuál S suelta gratis al llegar a la mitad
const DD_Z_TX=`
@Caminante|z-caminante.jpg|Muerto mediano|10|6d8|6|15,6,16,3,6,5|1|ag,sangriento
A Manotazo|4|1d8+3|golpe|0|
A Mordida podrida|4|1d6+2|mordida|0|env:11:CON
S Se te echa encima|12|FUE|1d8+3|golpe|0|1|der,pre|5
@Rezagado|z-rezagado.jpg|Muerto mediano|9|5d8|3|14,5,15,2,5,4|1/2|ag,bajo
A Mordida al tobillo|4|1d8+2|mordida|0|len
S Se te cuelga de la pierna|12|FUE|1d6+2|golpe|0|1|pre|5
@Corredor|z-corredor.jpg|Muerto mediano|14|6d8|15|13,17,13,4,8,5|2|carga,cuela
A Embestida|5|1d8+3|golpe|0|
A Dentellada al paso|5|1d6+3|mordida|0|san
R huida
@Soldado infectado|z-soldado.jpg|Muerto mediano|13|7d8|9|16,11,15,7,8,7|2|ag,memoria
A Bayoneta calada|5|1d10+3|filo|0|san
A Tiro perdido|4|1d10+2|bala|2|
S Granada sin seguro|13|DES|3d6|expl|1|f||u1
@Bruto|z-bruto.jpg|Muerto grande|11|9d10|6|21,6,18,4,6,5|4|bestia
A Puño de piedra|7|2d8+5|golpe|0|der:14:FUE
S Barrida|14|DES|2d8+5|golpe|0|f|der|5
S Lanza un escombro|14|DES|3d10|golpe|2|1|atu|6
M 1,1
@Médico infectado|z-medico.jpg|Muerto mediano|13|7d8|9|11,14,14,14,14,8|2|
A Bisturí|5|1d6+3|filo|0|san
A Jeringa|5|1d4+3|veneno|1|par:12:CON
G Cirugía sucia|cura|3d8|5
@Aullador|z-aullador.jpg|Muerto mediano|12|7d8|9|11,13,13,5,10,15|2|sangriento
A Mordida|4|1d8+2|mordida|0|
S Aullido|13|SAB|1d6|psíquico|2|t|mie|5
G Llamado de caza|orden||6
@Portador|z-portador.jpg|Muerto mediano|10|8d8|6|14,7,17,3,6,4|2|hedor,gas
A Manotazo hinchado|4|1d8+2|golpe|0|env:12:CON
S Vómito|13|DES|3d6|ácido|1|2|aci|5
@Artillero blindado|z-artillero.jpg|Muerto mediano|17|7d8|6|17,8,15,7,8,6|3|duro
A Culatazo|6|1d10+4|golpe|0|der:13:FUE
S Ráfaga de MG 42|13|DES|2d8|bala|2|2||5
S Fuego de contención|13|SAB||bala|2|f|len|6
@Emboscador|z-emboscador.jpg|Muerto mediano|15|6d8|12|12,18,12,10,13,7|3|acecha,embosca,salto
A Cuchillo de trinchera|6|1d6+4|filo|0|san
G Se pierde en el humo|oculta||4
R esquiva
M 1,1
@Enfermera infectada|z-enfermera.jpg|Muerta mediana|13|6d8|9|10,15,12,12,13,14|2|
A Jeringa sucia|5|1d4+3|veneno|0|env:12:CON
S Doble dosis|13|CON|2d6|veneno|1|1|par|5
G Vuelve a la camilla|levanta|2|u1
G Vendaje|cura|2d8|4
@Paracaidista infectado|z-paracaidista.jpg|Muerto mediano|15|8d8|12|16,17,14,9,11,9|4|salto,embosca
A Navaja de salto|6|1d8+4|filo|0|
A Cuerdas del paracaídas|6|1d4+4|golpe|0|pre
S Cae encima|14|DES|2d8+4|golpe|2|1|der|5
M 1,1
@Perro infectado|z-perro.jpg|Bestia mediana|14|6d8|18|15,16,14,3,14,6|2|jauria,olfato
A Dentellada|5|1d8+3|mordida|0|der:12:FUE
S No suelta|13|FUE|1d8+3|mordida|0|1|pre,san|5
@Zapador infectado|z-zapador.jpg|Muerto mediano|13|7d8|9|15,12,15,10,9,6|2|explota
A Pala afilada|5|1d10+3|filo|0|
S Mina pegajosa|13|DES|4d6|expl|1|f||6
S Corta el alambre|12|DES|1d8|filo|0|2|san|5
@Gaseado|z-gaseado.jpg|Muerto mediano|11|7d8|6|12,8,16,5,8,5|2|hedor
A Escupitajo|5|2d4+2|ácido|2|aci
S Nube de cloro|13|CON|2d6|veneno|2|a|env,cie|5
S Aliento de mostaza|13|CON|3d6|ácido|0|f|que|6
@Saqueador infectado|z-saqueador.jpg|Muerto mediano|13|7d8|9|14,15,13,10,10,8|2|
A Cachazo|5|1d8+3|golpe|0|rob
S Arrebato|13|FUE|1d6|golpe|0|1|lle|5
A Tu propia pistola|4|2d6+1|bala|1|
@Tanquista infectado|z-tanquista.jpg|Muerto mediano|14|8d8|6|17,8,17,8,8,7|3|vuelve,ardiente
A Llave inglesa|6|1d12+4|golpe|0|atu:12:CON
S Bidón encendido|13|DES|3d6|fuego|1|f|que|5
@Desmembrado|z-desmembrado.jpg|Muerto mediano|10|8d8|3|16,6,17,3,6,4|2|ag,bajo
A Mordida|5|1d10+3|mordida|0|
S Manos sueltas|13|FUE|1d8|golpe|1|2|pre|5
@Comando infectado|z-comando.jpg|Muerto mediano|16|7d8|12|15,17,14,11,13,9|4|embosca,perfora
A Puñal|6|1d8+4|filo|0|san
A Sten con silenciador|6|2d6+3|bala|1|
S Garrote por la espalda|14|FUE|2d6+3|golpe|0|1|pre,atu|5
R parada
M 1,1
@Sargento infectado|z-sargento.jpg|Muerto mediano|16|9d8|9|18,11,16,11,12,16|4|manda
A Bastonazo|6|1d10+4|golpe|0|atu:12:CON
G ¡Tú, ataca!|orden||4
S Grito de instrucción|13|SAB|2d6|psíquico|1|f|mie|5
R vengativo
M 1,1
@Experimento fugado|z-experimento.jpg|Aberración grande|14|10d10|9|19,13,18,5,8,6|5|regen,sangriento
A Garra|7|2d6+4|filo|0|
A Tentáculo|7|1d8+4|golpe|1|pre
S Desgarrar|14|FUE|4d6|filo|0|1|san,dre|5
M 1,2
@Adiestrador|z-adiestrador.jpg|Muerto mediano|13|7d8|9|14,14,14,12,14,14|3|manda
A Correa con púas|5|1d6+3|filo|1|san
S Silbato|13|SAB|1d6|psíquico|2|1|mar|4
G ¡Muérdelo!|orden||4
@Camillero infectado|z-camillero.jpg|Muerto mediano|12|7d8|9|15,10,14,8,11,8|2|
A Barra de camilla|5|1d8+3|golpe|0|der:12:FUE
G Lo levanta|levanta|2|u1
S Lo amarra a la camilla|13|FUE|1d6|golpe|0|1|pre,len|5
@Corneta|z-corneta.jpg|Muerto mediano|13|6d8|9|11,14,13,8,11,17|3|
A Cornetazo|5|1d6+3|trueno|1|
S Toque de degüello|13|CON|2d6|trueno|1|t|atu|6
G A la carga|avanza||5
@Alambrado|z-alambrado.jpg|Muerto mediano|15|7d8|6|16,8,16,3,6,4|2|puas
A Abrazo de púas|5|2d4+3|filo|0|pre
S Látigo de alambre|13|DES|2d8|filo|1|2|san|5
@Centinela|z-centinela.jpg|Muerto mediano|18|7d8|6|17,9,16,9,16,8|3|olfato,duro,alto
A Bayoneta oxidada|6|1d10+4|filo|0|
R guardia
@Oficial infectado|z-oficial.jpg|Muerto mediano|16|9d8|9|14,15,14,14,14,18|5|manda
A Luger|6|2d6+3|bala|2|
A Sable|6|1d8+3|filo|0|san
G Orden de fuego|orden||4
S Sentencia|14|SAB|2d8|psíquico|2|1|mal,mar|5
S Los fusilo a todos|14|SAB|2d6|psíquico|2|t|mie|u1
R parada
@Mula de carga|z-mula.jpg|Bestia grande|12|10d10|12|19,10,17,2,10,4|3|carga
A Coz|6|2d6+4|golpe|0|der:14:FUE
S Estampida|14|DES|3d8|golpe|1|f|der|5
@Ratas de trinchera|z-ratas.png|Enjambre|13|9d6|9|6,16,12,2,10,3|2|enjambre
A Mil mordidas|5|3d4+2|mordida|0|san
S Se meten en la ropa|12|DES|3d6|mordida|0|1|env,pre|5
S Por todos lados|12|DES|2d6|mordida|0|f||6
@Monaguillo|z-monaguillo.png|Muerto chico|14|6d6|9|8,17,12,9,12,15|2|manda
A Campanazo|5|1d6+3|trueno|1|
S Campanilla de misa|13|SAB|1d8|necrótico|2|1|mal|4
G Bendición torcida|cura|2d8|5
R huida
@Enterrador|z-enterrador.png|Muerto mediano|13|8d8|6|18,8,17,7,11,7|3|entierra
A Pala de panteón|6|1d10+4|filo|0|
S Tierra a los ojos|13|DES|1d6|golpe|0|2|cie|5
S Medio enterrado|14|FUE|2d8|golpe|0|1|pre,atu|6
@Centinela ciego|z-centinela-ciego.png|Muerto grande|15|8d10|6|19,7,17,5,17,5|4|ag,olfato
A Lanzazo a ciegas|6|2d8+4|filo|0|
S Barre con la lanza|14|DES|2d8+4|filo|0|f||5
R represalia
@Cavador|z-cavador.png|Muerto mediano|15|7d8|12|15,15,14,4,12,4|3|salto,acecha
A Zarpa|5|1d8+3|filo|0|
S Lo jala bajo tierra|14|FUE|2d8+3|golpe|2|1|pre,cie|5
G Se entierra|oculta||4
M 1,1
@Madre de ratas|z-madre-ratas.png|Bestia grande|13|8d10|6|15,12,16,4,12,6|4|hedor
A Mordida|5|1d12+3|mordida|0|env:13:CON
S Alfombra de ratas|13|DES|3d6|mordida|2|a|san|5
S Se le trepan todas|13|FUE|4d4|mordida|1|1|pre|5
@Carroñero|z-carronero.png|Muerto mediano|13|6d8|12|13,16,13,6,13,6|2|carronero
A Picotazo|5|1d8+3|mordida|0|
S A los ojos|13|DES|1d8+3|mordida|0|1|cie|5
R huida
@Pagador|z-pagador.png|Muerto mediano|13|8d8|9|12,12,13,15,12,15|3|cobra
A Caja fuerte|4|1d12+2|golpe|0|der:12:FUE
S Te cobra la paga|13|SAB|2d6|necrótico|2|1|mal|4
S Lluvia de monedas|13|DES|2d8|filo|1|f||5
@Cortacables|z-cortacables.png|Muerto mediano|15|6d8|12|14,17,12,12,13,7|3|salto
A Pinzas|6|1d8+4|filo|0|tra:12:DES
S Alambre al cuello|14|DES|2d6+3|filo|1|1|pre,san|5
G Corta la línea|corta||6
@Ladrón de botas|z-ladron-botas.png|Muerto chico|16|6d6|15|10,18,12,10,12,10|2|cuela,embosca
A Tirón|6|1d6+4|golpe|0|der:12:DES
S Te deja descalzo|13|DES|1d6|golpe|0|1|len,sac|4
R huida
M 1,1
@Usurero|z-usurero.png|Muerto mediano|14|8d8|9|11,14,14,17,14,17|4|crece
A Pluma envenenada|6|2d6+3|veneno|1|env:13:CON
S Interés|14|SAB|2d8|necrótico|2|1|dre|4
S Embargo|14|SAB||psíquico|2|2|emb|5
@El Trapichero|z-trapichero.jpg|Muerto mediano|13|5d8|9|10,16,14,14,12,16|2|
A Naipe con filo|4|1d8+3|filo|1|
S Te la cambia|12|SAB||psíquico|2|1|cam|4
@Portaescudos infectado|z-portaescudos.png|Muerto mediano|19|7d8|6|18,8,17,7,10,6|3|
A Golpe de escudo|6|1d8+4|golpe|0|der:14:FUE
S Aplasta contra el muro|14|FUE|2d8+4|golpe|0|1|pre,atu|5
G Muro|blinda||4
R guardia
@Furriel infectado|z-furriel.png|Muerto mediano|14|7d8|9|13,13,13,12,12,11|2|
A Casco volador|5|1d8+3|golpe|1|atu:11:CON
G Reparte cascos|blinda||4
S Caja de granadas|13|DES|3d6|expl|1|f||6
@Francotirador infectado|z-francotirador.png|Muerto mediano|14|6d8|6|11,19,12,12,17,7|4|lejano,verdugo
A Kar 98k|7|2d10+4|bala|2|
S Te tiene en la mira|14|SAB||psíquico|2|1|mar|4
S Bala explosiva|14|DES|4d8|expl|2|1|der|6
@El Obús|z-obus.png|Cuadrilla|12|9d10|3|15,8,15,10,11,7|4|quieto,duro
A Bala de mano|4|2d6+2|golpe|0|
S Obús de mortero|13|DES|3d6|expl|2|a|der|4
S Fósforo blanco|13|DES|2d6|fuego|2|f|que|5
@La Barricada|z-barricada.png|Muro de cuerpos|9|12d10|3|20,3,20,1,3,2|4|lento,puas
A Aplaste|6|2d8+5|golpe|0|der:14:FUE
S Se te viene encima|14|FUE|3d8|golpe|0|f|pre|5
S Brazos del montón|13|FUE|2d6|golpe|1|2|pre|5
R guardia
@El Devuelto|z-devuelto.png|Muerto mediano|13|7d8|9|15,13,16,8,11,9|3|vuelve,sabe,vengador
A Zarpazo|5|1d8+3|filo|0|
S Tú me mataste|14|SAB|2d8|psíquico|2|1|mar|5
M 1,1
@La Marea|z-marea.png|Enjambre grande|10|11d8|6|17,8,15,3,6,3|5|enjambre
A Ocho manos|6|3d6+3|golpe|0|pre
S Pasa por encima|14|FUE|3d8|golpe|0|f|der|5
S Los arrastra|14|FUE|2d6|golpe|1|2|sac,der|5
@Penitente|z-penitente.png|Muerto mediano|11|6d8|6|14,9,15,7,13,9|2|martir
A Látigo|5|1d8+3|filo|1|san
S Comparte la culpa|13|SAB|2d8|necrótico|1|1|mal|4
@El Carnicero|z-carnicero.png|Élite grande|14|11d10|9|21,11,18,7,9,9|6|verdugo,sangriento
A Cuchilla|8|2d8+5|filo|0|san
A Gancho|7|1d10+5|filo|1|pre
S A la tabla|15|FUE|4d8|filo|0|1|dre,der|5
M 1,1
@El Susurrador|z-susurrador.png|Muerto mediano|15|7d8|9|8,16,13,15,17,19|5|etereo
A Frío en la nuca|6|2d6+4|frío|2|
S Le habla al oído|14|SAB|1d8|psíquico|2|1|sus|4
S Todos lo escuchan|14|SAB|2d6|psíquico|2|t|mal|6
@La Sirena|z-sirena.png|Muerta mediana|15|7d8|9|10,17,13,13,15,20|5|
A Uñas|6|1d8+4|filo|0|san
A Canto|6|2d6+4|psíquico|2|
S Ven conmigo|14|SAB||psíquico|2|2|sac,atu|5
S Beso helado|14|CON|3d8|frío|0|1|par|5
@El Pánico|z-panico.png|Élite grande|15|11d10|12|20,16,17,7,11,18|8|pavor
A Mil brazos|8|2d8+5|golpe|0|der:15:FUE
S Todos a correr|15|SAB|2d8|psíquico|2|t|mie,sac|5
S Te aplasta el corazón|15|CON|4d8|psíquico|1|1|par|6
M 1,1
@Remendado chico|z-remendado.jpg|Muerto mediano|13|8d8|9|17,10,17,4,8,5|3|vuelve
A Puño cosido|6|1d10+4|golpe|0|
S Te cose a él|14|DES|2d6|filo|0|1|pre,san|5
R represalia
@El Sacristán|j-sacristan.jpg|Jefe oculto|16|16d10|9|18,14,18,13,18,17|9|jefe,entierra,pavor
A Incensario|8|2d8+4|fuego|1|que:13:DES
A Garra de panteón|8|1d10+4|necrótico|0|dre
S Réquiem|14|SAB|2d8|psíquico|2|t|mie|5
S Entiérrenlo|14|FUE|3d8|golpe|1|1|pre,cie|5
G Misa de muertos|cura|5d8|u1
M 1,2
L 1|1,3
@El Trapero|j-trapero.jpg|Jefe oculto|15|24d10|12|20,17,18,11,14,9|9|jefe,hedor
A Ganchos|8|2d8+5|filo|0|pre
A Costal|8|1d10+5|golpe|1|der:15:FUE
S Al costal|15|FUE|4d6|golpe|0|1|pre,cie|5
S Lluvia de trapos|14|DES|2d6|golpe|2|t|len|5
G Se hace bulto|oculta||5
M 1,2
L 1|1,2
@Los Gemelos|j-gemelos.jpg|Jefe oculto|16|25d10|9|18,18,17,13,13,14|10|jefe,embosca
A Navaja izquierda|8|1d10+5|filo|0|san
A Navaja derecha|8|1d10+5|filo|0|san
S Los dos a la vez|14|DES|4d8|filo|0|1|dre|5
S Se cambian de lugar|14|SAB|2d6|psíquico|2|2|cie|5
R parada
M 1,2,1
L 1|1,3
@El Zancudo|j-zancudo.jpg|Jefe oculto|16|18d12|15|22,15,19,9,15,11|11|jefe,salto,etapa
A Pata afilada|9|2d8+6|filo|1|der:15:DES
A Trompa|8|1d10+5|mordida|0|chu
S Pisotón|15|DES|3d6|golpe|1|f|der|5
S Lo ensarta|15|DES|4d10|filo|1|1|pre,san|6
M 1,1
L 2|1,3
@El Payaso|z-payaso.jpg|Jefe oculto|17|14d10|12|15,20,17,15,13,21|11|jefe,embosca
A Naipes de acero|9|3d4+3|filo|2|san
A Mazo de feria|8|2d8+1|golpe|0|der:15:FUE
S Carcajada|14|SAB|2d8|psíquico|2|t|atu|5
S Flor de ácido|14|DES|4d6|ácido|1|1|aci,cie|4
S Truco de magia|14|SAB|2d6|psíquico|2|2|sac,tra|5
R huida
M 1,1
L 2|1,5
@El Impenitente|z-impenitente.png|Demonio grande|15|15d10|9|22,10,20,9,10,13|10|jefe,vuelve,sangriento
A Cadenas|9|2d10+6|golpe|1|pre
A Hierro al rojo|9|1d10+6|fuego|0|que
S Arrodíllense|15|FUE|2d8|golpe|1|f|der|5
S No me arrepiento|14|SAB|4d6|necrótico|2|1|mal,mar|5
M 1,2
L 1|1,2
@El Notario|z-notario.png|Demonio mediano|17|14d8|9|10,15,15,21,17,19|10|jefe,crece
A Pluma de hueso|9|2d8+5|necrótico|2|
A Sello|8|1d10+5|golpe|0|atu:15:CON
S Cláusula final|15|SAB|3d6|psíquico|2|t|mal|5
S Firma aquí|15|SAB|2d10|necrótico|2|1|sus|5
S Embargo de armas|14|SAB||psíquico|2|2|tra|4
M 1,1
L 2|1,5
@La Comadrona|z-comadrona.png|Demonio grande|15|23d10|9|18,16,19,14,17,14|9|jefe,hedor
A Fórceps|8|2d8+4|filo|0|pre
A Cordón|8|1d10+4|golpe|1|len
S Parto de sangre|14|CON|3d6|necrótico|1|f|san,env|5
S Canción de cuna|14|SAB|2d6|psíquico|2|2|par|6
G Regresa a mi vientre|cura|5d8|u1
M 1,1
L 1|1,2
@El Coro|z-coro.png|Demonio grande|13|17d10|6|16,9,18,11,15,21|10|jefe
A Voz grave|8|2d8+4|psíquico|2|
A Voz aguda|8|2d6+4|trueno|2|atu:14:CON
S Nota sostenida|15|CON|3d6|trueno|2|t|atu|5
S Canon|14|SAB|3d6|psíquico|2|2|sus|6
S Silencio|14|SAB|2d8|psíquico|2|1|par|5
M 1,2
L 2|1,5
@El Sastre|z-sastre.png|Demonio mediano|17|14d8|12|14,21,16,16,14,15|10|jefe,embosca
A Agujas|9|2d4+6|filo|2|san
A Tijeras|9|2d8+6|filo|0|dre
S Costura|15|DES|2d8|filo|1|f|pre|5
S Le toma medidas|14|SAB|2d6|psíquico|2|1|mar,mal|4
S Le cose los ojos|15|DES|3d6|filo|0|1|cie,san|5
R esquiva
M 1,2
L 2|1,4
@El Tamborilero|z-tamborilero.png|Demonio mediano|15|25d8|9|17,15,17,12,14,19|9|jefe,manda
A Redoble|8|2d8+4|trueno|1|
A Baqueta|8|1d8+4|golpe|0|atu:14:CON
S Paso de carga|14|CON|2d6|trueno|2|t|der|5
S A mi ritmo|14|SAB|2d8|psíquico|2|2|len|4
G Más rápido|avanza||5
M 1,1
L 1|1,4
@El Huésped|z-huesped.png|Demonio mediano|16|17d8|9|15,16,19,17,18,18|10|jefe,regen
A Manos prestadas|9|2d8+5|golpe|0|chu
A Voz conocida|8|2d6+5|psíquico|2|
S Se mete en ti|15|SAB|3d6|necrótico|1|1|sus,dre|5
S Todas las caras|14|SAB|2d8|psíquico|2|f|mie|5
M 1,1
L 2|1,3
@Mammon|z-hurtador.jpg|Demonio · mapa 1|17|10d12|9|24,13,21,18,16,21|13|jefe,pavor
A Garra de deuda|8|2d6+5|filo|1|rob
A Puño de monedas|8|2d8+5|golpe|0|der:17:FUE
S Onda del cobro|13|DES|3d6|golpe|2|t|der|5
S Se cobra solo|13|SAB|4d6|necrótico|2|1|dre,mal|4
S Lo que más quieres|13|SAB|2d6|psíquico|2|2|sus|6
M 1,2
L 2|1,4
K La cuenta crece|12|CON|2d6|necrótico|1|dre
F 3
@Abaddon|z-anomalia.jpg|Demonio · mapa 2|18|10d12|12|23,17,21,18,17,20|14|jefe,hedor
A Aguijón|8|2d6+5|veneno|1|env:16:CON
A Tenazas|8|2d8+5|filo|0|pre
S Plaga|13|CON|3d6|veneno|2|t|env|5
S Se lo lleva la nube|13|FUE|4d6|mordida|2|1|pre,cie|5
M 1,2
L 2|1,4
K Langostas|12|DES|2d4|mordida|2|san
F 3
@Azazel|z-acechador.jpg|Demonio · mapa 3|18|10d12|12|21,21,20,20,18,22|15|jefe,verdugo,salto
A Guadaña|9|2d8+4|filo|1|san
A Mano sin reloj|8|2d4+4|necrótico|0|dre
S La hora|14|SAB|3d6|psíquico|2|t|len|5
S Se te acabó el tiempo|13|CON|5d6|necrótico|2|1|par|6
S Ayer te vi morir|13|SAB|3d6|psíquico|2|2|mie,mar|4
M 1,2
L 2|1,5
K Se para el reloj|12|SAB||psíquico|1|atu
F 3
@Legión|z-espejo.jpg|Demonio · mapa 4|17|12d12|12|22,18,21,20,19,23|16|jefe,sangriento
A Mil caras|8|2d6+4|golpe|1|
A Boca de todos|7|2d4+4|mordida|0|chu
A Voz de alguien tuyo|7|2d6+3|psíquico|2|
S Somos muchos|13|SAB|2d6|psíquico|2|t|mie|5
S Uno de los nuestros|12|SAB|2d6|psíquico|2|2|sus|5
M 1,2
L 2|1,3,5
K Los del suelo|11|FUE|2d6|golpe|2|pre
F 4
@La Entidad|z-entidad.jpg|La Entidad · mapa 5|18|10d12|12|24,19,22,24,24,26|18|jefe,regen
A Rasgadura|9|2d8+4|filo|2|
A Lo que no se nombra|8|3d6+3|necrótico|1|dre
S El otro lado|13|SAB|2d6|psíquico|2|t|atu|5
S Te enseña la puerta|13|SAB|3d6|psíquico|2|1|par,mal|5
S Se rompe el aire|13|DES|2d6|frío|2|f|sac,der|4
M 1,2
L 2|1,5
K La puerta se abre|12|CON|2d6|necrótico|2|mal
F 3`;
// estados de un soldado: [letrero, qué hace, atributo para quitárselo al final de su turno ('' = se quita solo)]
const DD_EST={
 env:['ENVENENADO','Ataca con desventaja.','CON'],mie:['ATERRADO','Ataca con desventaja.','SAB'],par:['PARALIZADO','Pierde su turno. Le pegan con ventaja, y de cerca siempre es crítico.','CON'],
 der:['DERRIBADO','De cerca le pegan con ventaja. Pararse le cuesta su acción rápida.',''],pre:['APRESADO','Pierde 1d6 PG al empezar su turno. Se suelta con su rápida.',''],cie:['CEGADO','Ataca con desventaja y le pegan con ventaja. Dura un turno.',''],
 san:['SANGRA','Pierde 1d4 PG al empezar cada turno, hasta que lo curen.','x'],aci:['ÁCIDO','Tiene menos CA hasta que lo curen.','x'],que:['SE QUEMA','Pierde 1d6 PG al empezar cada turno.','DES'],
 atu:['ATURDIDO','No tiene acción este turno, solo su rápida. Le pegan con ventaja.',''],len:['LENTO','En su turno usa la acción o la rápida, no las dos.',''],mar:['MARCADO','Todos le pegan con ventaja. Dura un turno.',''],mal:['MALDITO','Resta 1d4 a sus ataques y a sus salvaciones.','SAB'],sus:['OYE VOCES','En su turno le pega a un compañero.','']};
const DD_EFE=Object.assign({rob:['','pierde 3 cartuchos'],tra:['','se le traba el arma: hay que recargar'],sac:['','lo saca de su puesto: en su siguiente turno no tiene acción rápida'],dre:['','sus PG máximos bajan la mitad del daño'],chu:['','el que muerde recupera la mitad del daño'],lle:['','se lleva de tu mano la última carta que robaste. Si lo matas, regresa'],emb:['','te embarga una carta de la mano: no la puedes jugar mientras él viva'],cam:['','te cambia una carta de la mano por otra al azar de tu baraja; la tuya vuelve a tu montón. La carta marcada no la toca']},{});
const DD_RAS={
 ag:['Aguante de muerto','Si el daño lo deja en 0, tira CON contra 5 + el daño. Si la pasa, queda con 1 PG. No le sirve contra un crítico, el fuego ni una explosión.'],sangriento:['Sangriento','Con la mitad de sus PG o menos, ataca con ventaja.'],
 bajo:['A ras del suelo','Dispararle desde lejos o en medio es con desventaja.'],cuela:['Se cuela','No lo detiene nadie que esté cubriendo a un compañero: le pega al que escogió.'],salto:['Va por el herido','De cerca, casi siempre le pega a tu soldado más herido.'],
 carga:['Carga','Si avanzó este turno, su primer golpe hace 2d6 más y tira FUE contra 13 para no caer.'],memoria:['Memoria de soldado','Mientras no esté cerca se cubre: +2 de CA.'],bestia:['Golpe brutal','En sus críticos tira el triple de dados.'],
 hedor:['Hedor','El que empieza su turno con él CERCA tira CON contra 12. Si falla, queda envenenado.'],gas:['Panza de gas','Al morir revienta: si estaba cerca, la mitad de tu pelotón tira CON contra 13 o recibe 2d6 de veneno y queda envenenado.'],
 duro:['Duro','Cada golpe le hace 3 menos, menos el fuego y las explosiones.'],acecha:['Acecha','Empieza escondido: le tiras con desventaja y su primer golpe es con ventaja.'],embosca:['Ataque furtivo','Una vez por turno, si pega con ventaja, hace 2d6 más.'],
 olfato:['Olfato','Encuentra a los ocultos.'],jauria:['Jauría','Ataca con ventaja si hay otro de los suyos en su zona.'],perfora:['Perfora','Los sacos de arena no cuentan contra él.'],explota:['Carga explosiva','Al morir revienta: 3d6 a los de su zona, y a la mitad de tu pelotón si estaba cerca. DES contra 12 para la mitad.'],
 vuelve:['Se levanta','La primera vez que cae se para otra vez con la cuarta parte de sus PG. No puede si lo mató un crítico o el fuego.'],ardiente:['Todavía arde','El que lo golpea cuerpo a cuerpo recibe 1d6 de fuego.'],puas:['Púas','El que lo golpea cuerpo a cuerpo recibe 1d6 de filo.'],
 manda:['Da órdenes','Mientras viva, los demás de su zona tienen +2 para pegar.'],regen:['Se regenera','Recupera 6 PG al empezar su turno. Un crítico, el fuego o una explosión se lo impiden una ronda.'],enjambre:['Enjambre','Recibe la mitad de balas, filo y golpes, y el doble de fuego y explosiones.'],
 carronero:['Huele la sangre','Ataca con ventaja a los que tengan la mitad de sus PG o menos.'],crece:['Intereses','Hace 1 de daño más por cada ronda de la pelea, hasta 5.'],lejano:['Bien cubierto','Dispararle desde lejos es con desventaja, a menos que lo ilumine una bengala.'],verdugo:['Verdugo','Hace crítico con 18, 19 y 20.'],
 quieto:['Emplazado','No se mueve de donde está.'],lento:['Pesado','Si avanza, ese turno no ataca.'],vengador:['Te recuerda','Ataca con ventaja al último que le hizo daño.'],martir:['Mártir','El que le hace daño recibe 1d6 necrótico.'],
 etereo:['No está del todo aquí','Recibe la mitad de todo, menos de los críticos, el fuego y las explosiones.'],pavor:['Presencia','Al empezar tu turno con él CERCA, tira SAB contra 13 o queda aterrado. Si la pasa, ya no le afecta.'],etapa:['Patas largas','Pegarle cuerpo a cuerpo es con desventaja.'],entierra:['Entierra','Cada vez que cae alguien, de los suyos o de los tuyos, recupera 2d6 PG.'],
 cobra:['Cobra por todo','Mientras viva, cada carta rápida que juegues le cuesta 1d6 PG al que la juega. No lo tumba.'],sabe:['Ya me la sé','Cuando se levanta, la carta que lo mató ya no le hace nada.'],alto:['¡Alto ahí!','Una vez por ronda le dispara al primer soldado que recargue.'],
 jefe:['Voluntad de jefe','2 veces por pelea, si falla una salvación, la pasa.']};
// reacciones: una por ronda, fuera de su turno
const DD_REA={parada:['Parada','Suma 3 a su CA contra un golpe que le iba a dar.'],esquiva:['Esquiva','Un golpe que le da le hace la mitad.'],guardia:['Se atraviesa','Recibe él un golpe que iba para otro de su zona.'],huida:['Se escabulle','Cuando le pegan, se aleja una zona.'],represalia:['Represalia','Al que le pega cuerpo a cuerpo le contesta con un ataque.'],vengativo:['Venganza','Cuando cae uno de los suyos, ataca de inmediato.']};
const DD_G={corta:()=>'La siguiente ronda robas 1 carta en vez de 3.',cura:v=>tD`El más herido de su zona recupera ${v} PG.`,orden:()=>'Otro de los suyos ataca de inmediato.',oculta:()=>'Se esconde: le tiras con desventaja y su siguiente golpe es con ventaja.',blinda:()=>'Él y los de su zona tienen +3 de CA hasta su siguiente turno.',levanta:()=>'Vuelve a parar a uno de los suyos que ya había caído, con la mitad de sus PG.',avanza:()=>'Todos los suyos avanzan una zona.',niebla:()=>'Hasta su siguiente turno, tus disparos a los que no estén cerca son con desventaja.'};
const DD_CR={'1/8':25,'1/4':50,'1/2':100,1:200,2:450,3:700,4:1100,5:1800,6:2300,7:2900,8:3900,9:5000,10:5900,11:7200,12:8400,13:10000,14:11500,15:13000,16:15000,18:20000};
const DD_AT=['FUE','DES','CON','INT','SAB','CAR'],ddMod=v=>Math.floor((v-10)/2),ddSig=n=>(n<0?'−':'+')+Math.abs(n);
// con la baraja tu pelotón pega más: todos los zombis suben 1 para pegar y 1 de daño (v0.99.120, medido con peleas de prueba)
const ddMas=d=>/d/.test(d)?d.replace(/(\d+d\d+)(?:\s*\+(\d+))?$/,(_,a,b)=>`${a}+${(+b||0)+1}`):d;
const DD_Z=DD_Z_TX.trim().split('\n@').map(b=>{const L=b.replace(/^@/,'').split('\n'),c=L[0].split('|'),at=c[6].split(',').map(Number),[nd,d]=c[4].split('d').map(Number),ef=x=>(x||'').split(',').filter(Boolean).map(q=>{const [k,cd,a]=q.split(':');return {k,cd:+cd||0,at:a}});
 const z={n:c[0],img:c[1],tipo:c[2],ca:+c[3],pgT:`${nd}d${d} ${ddSig(ddMod(at[2])*nd)}`,pg:Math.floor(nd*(d+1)/2)+ddMod(at[2])*nd,vel:+c[5],at,cr:c[7],ras:(c[8]||'').split(',').filter(Boolean),atq:[],hab:[],mul:null,rea:null,leg:null,gua:null,fase:0};z.jefe=z.ras.includes('jefe');
 L.slice(1).forEach(l=>{const q=l.slice(2).split('|');if(l[0]==='A')z.atq.push({n:q[0],b:+q[1]+1,d:ddMas(q[2]),t:q[3],al:+q[4],ef:ef(q[5])});if(l[0]==='S')z.hab.push({k:'S',n:q[0],cd:+q[1],at:q[2],d:q[3],t:q[4],al:+q[5],q:q[6],ef:ef(q[7]),rec:q[8]});if(l[0]==='G')z.hab.push({k:'G',n:q[0],g:q[1],v:q[2],rec:q[3]});if(l[0]==='M')z.mul=q[0].split(',').map(x=>x-1);if(l[0]==='R')z.rea=q[0];if(l[0]==='L')z.leg={p:+q[0],o:q[1].split(',').map(x=>x-1)};if(l[0]==='K')z.gua={k:'S',n:q[0],cd:+q[1],at:q[2],d:q[3],t:q[4],al:2,q:q[5],ef:ef(q[6])};if(l[0]==='F')z.fase=+q[0]});return z});
// ---------- tu pelotón, nivel 4. k: atq = tira d20 contra CA · sal = el enemigo tira salvación · los demás son apoyo. r:1 = acción rápida · cg = cargador · us = usos por pelea · al = hasta dónde llega
// Tus seis. Aquí solo va el ataque base de cada quien (gasta balas); lo demás son cartas y viven en dados-cartas.js. bg = bono con su arma, bm = bono de cerca
const DD_H=[
 {n:'Sánchez',cl:'Fusilero',img:'h-fusilero.jpg',dst:0,ca:15,pg:36,vel:9,at:[16,14,14,10,12,13],son:'arma-garand',bg:6,bm:5,ac:[
  {id:'garand',n:'Garand M1',k:'atq',b:6,d:'1d10+4',t:'bala',al:2,cg:8,x:'Rifle. Llega a cualquier zona.'},
  {id:'bay0',n:'Bayoneta',k:'atq',b:5,d:'1d8+3',t:'filo',al:0,son:'arma-bayoneta',x:'Cuerpo a cuerpo. No gasta balas.'}]},
 {n:'El Viejo',cl:'Zapador',img:'ret/s-zapador-h3.jpg',dst:0,ca:16,pg:42,vel:9,at:[17,10,16,12,15,14],son:'arma-colt',bg:4,bm:6,ac:[
  {id:'pala0',n:'Pala',k:'atq',b:6,d:'1d10+4',t:'filo',al:0,son:'arma-hacha',empB:1,x:'Cuerpo a cuerpo. No gasta balas. Si pega, el zombi tira FUE: si falla, retrocede a EN MEDIO. Una vez por ronda; a los jefes y a los grandes no los mueve.'},
  {id:'colt',n:'Colt 1911',k:'atq',b:4,d:'2d6',t:'bala',al:1,cg:7,x:'Pistola. De lejos tira con desventaja.'}]},
 {n:'Dupree',cl:'Escopetero',img:'s-escopetero.jpg',dst:0,ca:14,pg:40,vel:9,at:[18,12,16,8,11,12],son:'arma-escopeta',bg:6,bm:6,ac:[
  {id:'m97',n:'Escopeta M1897',k:'atq',b:6,d:'1d12+4',t:'bala',al:1,cg:5,x:'De lejos tira con desventaja. A corta distancia no le estorban los zombis.',cc:1},
  {id:'cul0',n:'Culatazo',k:'atq',b:6,d:'1d6+4',t:'golpe',al:0,empB:1,x:'Cuerpo a cuerpo. No gasta balas. Si pega, el zombi tira FUE: si falla, retrocede a EN MEDIO. Una vez por ronda; a los jefes y a los grandes no los mueve.'}]},
 {n:'Kaminski',cl:'Tirador',img:'s-tirador.jpg',dst:1,ca:14,pg:29,vel:9,at:[10,18,13,12,15,13],son:'arma-springfield',bg:7,bm:6,ac:[
  {id:'spring',n:'Springfield 1903',k:'atq',b:7,d:'1d10+4',t:'bala',al:2,cg:5,x:'Rifle de precisión. Llega a cualquier zona.'},
  {id:'cuch',n:'Cuchillo',k:'atq',b:6,d:'1d6+4',t:'filo',al:0,son:'arma-cuchillo',x:'Cuerpo a cuerpo. No gasta balas.'}]},
 {n:'Miller',cl:'Señalero',img:'s-radio.jpg',dst:1,ca:13,pg:28,vel:9,at:[11,14,12,13,12,17],son:'arma-colt',bg:5,bm:3,ac:[
  {id:'colt',n:'Colt 1911',k:'atq',b:5,d:'1d8+3',t:'bala',al:1,cg:7,x:'Pistola. De lejos tira con desventaja.'},
  {id:'pun0',n:'Puñetazo',k:'atq',b:3,d:'1d4+1',t:'golpe',al:0,x:'Cuerpo a cuerpo. No gasta balas.'}]},
 {n:'Luján',cl:'Camillero',img:'s-camillero.jpg',dst:1,ca:13,pg:30,vel:9,at:[11,12,14,13,17,14],son:'arma-colt',bg:5,bm:3,ac:[
  {id:'colt',n:'Colt 1911',k:'atq',b:5,d:'1d8+2',t:'bala',al:1,cg:7,x:'Pistola. De lejos tira con desventaja.'},
  {id:'vend',n:'Vendar',k:'cura',d:'1d6+1',a:'u',caido:1,x:'Cura un poco y levanta a un caído.'},
  {id:'pun0',n:'Puñetazo',k:'atq',b:3,d:'1d4+1',t:'golpe',al:0,x:'Cuerpo a cuerpo. No gasta balas.'}]}];
// CAMPAÑA (v0.99.137): las 3 familias que faltaban en dados. Sus cartas viven en dados-cartas.js. No entran al pelotón fijo de la BETA 2
const DD_H2=[
 {n:'Novak',cl:'Granadero',img:'s-granadero.jpg',dst:1,ca:13,pg:32,vel:9,at:[13,15,14,11,12,12],son:'arma-carabina',bg:6,bm:4,ac:[
  {id:'carab',n:'Carabina M1',k:'atq',b:6,d:'1d8+3',t:'bala',al:2,cg:15,x:'Carabina. Llega a cualquier zona.'},
  {id:'gran0',n:'Granada de mano',k:'sal',d:'2d6',t:'expl',al:2,cd:13,at:'DES',us:2,x:'A toda una zona. DES para la mitad. Trae 2 por pelea.'},
  {id:'cuch',n:'Cuchillo',k:'atq',b:4,d:'1d6+2',t:'filo',al:0,son:'arma-cuchillo',x:'Cuerpo a cuerpo. No gasta balas.'}]},
 {n:'Haskell',cl:'Lanzallamas',img:'s-lanzallamas.jpg',dst:0,ca:14,pg:38,vel:9,at:[15,12,16,10,12,11],son:'arma-colt',bg:5,bm:6,ac:[
  {id:'lanz0',n:'Lanzallamas M2',k:'atq',b:6,d:'2d6+2',t:'fuego',al:0,cg:5,son:'arma-lanzallamas',x:'Solo CERCA. Gasta tanque.'},
  {id:'colt0',n:'Colt 1911',k:'atq',b:5,d:'1d8+2',t:'bala',al:1,x:'Pistola. De lejos tira con desventaja.'}]},
 {n:'Whitaker',cl:'Ametrallador',img:'s-ametrallador.jpg',dst:1,ca:14,pg:36,vel:9,at:[16,13,15,10,12,11],son:'arma-bar',bg:6,bm:5,ac:[
  {id:'bar0',n:'BAR M1918',k:'atq',b:6,d:'1d10+4',t:'bala',al:2,cg:5,x:'Fusil automático. Llega a cualquier zona.'},
  {id:'cul0',n:'Culatazo',k:'atq',b:5,d:'1d6+3',t:'golpe',al:0,empB:1,x:'Cuerpo a cuerpo. No gasta balas. Si pega, el zombi tira FUE: si falla, retrocede a EN MEDIO. Una vez por ronda; a los jefes y a los grandes no los mueve.'}]}];
// la plantilla de cada familia por su nombre, y qué plantilla le toca a cada familia de la campaña
const DD_HT={};DD_H.concat(DD_H2).forEach(h=>DD_HT[h.n]=h);
const DD_FCL={tirador:'Kaminski',escopetero:'Dupree',zapador:'El Viejo',senalero:'Miller',camillero:'Luján',granadero:'Novak',lanzallamas:'Haskell',ametrallador:'Whitaker'};
const DD_CLASE={'Sánchez':'GENERAL','Kaminski':'TIRADOR','Dupree':'ESCOPETERO','El Viejo':'ZAPADOR','Miller':'SEÑALERO','Luján':'SANITARIO','Novak':'GRANADERO','Haskell':'LANZALLAMAS','Whitaker':'AMETRALLADOR'};
// en la campaña las cartas son de la familia, no de la persona: el rótulo dice TIRADOR en vez de Kaminski
let DD_CAMP=0;const DD_ROT=n=>tD.c(DD_CAMP?DD_CLASE[n]||n:n);
// LE DUELE y LE RESBALA (v0.99.133, del documento de cartas y enemigos): nombre|le duele (la mitad más)|le resbala (la mitad). b bala · f filo · g golpe · e explosión · q fuego · s sagrado
// Los 5 grandes no llevan nada. El enjambre ya traía lo suyo (el doble y la mitad): aquí nomás se apunta para que salga en su ficha.
const DD_DR_TX=`Caminante|q|
Rezagado|g|
Corredor|b|
Soldado infectado||
Bruto|q|g
Médico infectado|b|
Aullador|b|
Portador|e|g
Artillero blindado|e|f
Emboscador|e|
Enfermera infectada|q|
Paracaidista infectado|f|
Perro infectado|g|
Zapador infectado|e|
Gaseado|q|
Saqueador infectado|b|
Tanquista infectado|e|q
Desmembrado|g|
Comando infectado|e|
Sargento infectado|b|
Experimento fugado|q|f
Adiestrador|b|
Camillero infectado|f|
Corneta|b|
Alambrado|q|f
Centinela|g|b
Oficial infectado|b|
Mula de carga|e|g
Ratas de trinchera|qe|bfg
Monaguillo|s|
Enterrador|g|
Centinela ciego|e|
Cavador|e|
Madre de ratas|q|
Carroñero|b|
Pagador|g|
Cortacables|g|
Ladrón de botas|b|
Usurero|q|
El Trapichero||
Portaescudos infectado|e|b
Furriel infectado|e|
Francotirador infectado|e|
El Obús|q|b
La Barricada|q|b
El Devuelto|s|
La Marea|qe|bfg
Penitente|s|
El Carnicero|q|g
El Susurrador|s|
La Sirena|f|
El Pánico|s|b
Remendado chico|f|
El Sacristán|s|q
El Trapero|q|b
Los Gemelos|e|
El Zancudo|g|f
El Payaso|q|
El Impenitente|s|q
El Notario|q|
La Comadrona|s|
El Coro|e|
El Sastre|q|f
El Tamborilero|g|
El Huésped|s|`,DD_TP={bala:'bala',filo:'filo',golpe:'golpe',expl:'explosión',fuego:'fuego',sagrado:'sagrado'};
DD_DR_TX.split('\n').forEach(l=>{const [n,a,b]=l.split('|'),K={b:'bala',f:'filo',g:'golpe',e:'expl',q:'fuego',s:'sagrado'},z=DD_Z.find(z=>z.n===n);z.du=[...a].map(k=>K[k]);z.re=[...b].map(k=>K[k])});
