// FRASES DE COMBATE de los soldados (23-dic, pedido de Raúl): globo de cómic al disparar (d) y al matar (m).
// Una frase por renglón: español | inglés. Al inicio: ! = grito (globo de picos) · ~ = susurro (globo punteado) · nada = globo normal.
// Cada personalidad tiene frases distintas para hombre (h) y mujer (m). Miller y El Viejo tienen las suyas.
// n = nombre de la personalidad (español, inglés, femenino) · x = cómo es: sale en la bio del soldado.
// Para agregar más: escribe otro renglón. Lore: nadie habla del más allá ni de que ya cayó; solo de la pelea.
const FRASES={
bravo:{n:['Bravo','Hothead','Brava'],x:['Grita y se enoja en cada tiro.','Yells and rages with every shot.'],
h:{d:`
!¡MUÉRETE!|DIE!
!¡TOMA ESTO!|TAKE THIS!
!¡VENGAN POR MÍ!|COME GET ME!
!¡TRAGA ESTO!|EAT THIS!
!¡AAAAH!|AAAAGH!
!¡FUERA DE AQUÍ!|GET OUTTA HERE!
!¡NI UN PASO MÁS!|NOT ONE MORE STEP!
!¡A MÍ NO ME ASUSTAS!|YOU DON'T SCARE ME!
¡Te estoy hablando a ti, feo!|I'm talkin' to you, ugly!
¡Uno por uno o todos juntos!|One at a time or all at once!
¡Hoy vengo de malas!|I'm in a real bad mood today!
¡Acércate, ándale!|Come on, come closer!
`,m:`
!¡Y NO TE LEVANTES!|AND STAY DOWN!
!¡ESO ES!|THAT'S RIGHT!
!¡EL QUE SIGUE!|WHO'S NEXT?!
!¡AL SUELO!|DOWN YOU GO!
!¡SÍ, SEÑOR!|YES, SIR!
!¡ASÍ SE HACE!|THAT'S HOW IT'S DONE!
¿Eso era todo? ¿ESO?|That's it? THAT'S ALL?
Ya no te veo tan bravo.|Not so tough now, are ya?
¡Tráiganme otro!|Bring me another one!
¡Te lo advertí!|I warned ya!
Ese ya no muerde a nadie.|That one's done biting.
¡Uno menos! ¡Sigan llegando!|One down! Keep 'em comin'!
¡Ese era mío y fue mío!|That one was mine!
¡Con eso tienes!|That'll do ya!
`},
m:{d:`
!¡CÁETE YA!|GO DOWN ALREADY!
!¡QUÍTATE DE MI VISTA!|OUT OF MY SIGHT!
!¡ESTO ES PARA TI!|THIS ONE'S YOURS!
!¡AQUÍ ESTOY!|I'M RIGHT HERE!
!¡ATRÁS!|GET BACK!
!¡NO PASAS!|YOU'RE NOT GETTING PAST ME!
!¡CÓMETE ÉSTA!|CHEW ON THIS!
!¡MÍRAME CUANDO TE DISPARO!|LOOK AT ME WHEN I SHOOT YOU!
¡Conmigo no, asqueroso!|Not with me, you filthy thing!
¡Elegiste mal a quién perseguir!|You picked the wrong girl to chase!
¡Ven, que me falta coraje por sacar!|Come on, I've got plenty of anger left!
¡No me voy a mover de aquí!|I'm not moving an inch!
`,m:`
!¡Y QUÉDATE AHÍ!|AND STAY THERE!
!¡ABAJO!|DOWN!
!¡SÍ! ¡SÍ!|YES! YES!
!¡OTRO! ¡DENME OTRO!|ANOTHER! GIVE ME ANOTHER!
!¡ESO TE GANAS!|THAT'S WHAT YOU GET!
!¡FUERA!|OUT!
Se lo buscó.|He was asking for it.
¿Quién más quiere?|Anybody else want some?
¡Y todavía tengo ganas!|And I'm just getting warmed up!
A ése ya se le quitó lo valiente.|Took the fight right out of him.
¡Ni las manos metió!|Never even saw it coming!
¡Lo tumbé yo! ¡Que quede claro!|I dropped him! Write that down!
Así de fácil. Así de rápido.|That easy. That quick.
¡No vuelvas!|Don't come back!
`}},
burlon:{n:['Burlón','Joker','Burlona'],x:['Todo lo vuelve chiste, hasta esto.','Turns everything into a joke, even this.'],
h:{d:`
Con permiso, va pasando el plomo.|Pardon me, lead coming through.
¿Pidió usted una bala, caballero?|You ordered the special, mister?
¡Sonríe para la foto!|Smile for the camera!
Esto te va a doler más a ti que a mí.|This'll hurt you more than me.
¡Entrega especial!|Special delivery!
Toc, toc.|Knock, knock.
Hueles a mi cuñado.|You smell like my brother-in-law.
¿Bailamos?|Shall we dance?
¡Fila india, por favor! ¡Hay para todos!|Single file, folks! Plenty for everyone!
Esa cara no la arregla nadie.|Nobody's fixing that face.
Más feo que el rancho del lunes.|Uglier than Monday's chow.
!¡AHÍ TE VA!|HEADS UP!
`,m:`
Que descanse… otra vez.|Sweet dreams… again.
¡Y el público se pone de pie!|And the crowd goes wild!
Ése ya no viene a cenar.|He won't be joining us for dinner.
Se cayó solito. Lo juro.|He tripped. I swear.
¿Dije que apuntaba a ése?|Was I even aiming at that one?
Perdón, ¿era amigo tuyo?|Sorry, friend of yours?
Me debes una bala, amigo.|You owe me a bullet, pal.
Así quedó el último que me ganó a las cartas.|Last guy who beat me at cards looked like that.
Uno menos en la fila del comedor.|One less in the chow line.
Le falló la cabeza.|He really lost his head.
¿Quién ordenó el siguiente?|Who ordered the next one?
Y mi mamá decía que no servía para nada.|And Ma said I was no good at anything.
!¡BINGO!|BINGO!
¡Gracias, gracias, estaré aquí toda la noche!|Thank you, I'm here all night!
`},
m:{d:`
Lo siento, hoy no bailo.|Sorry, my dance card's full.
¿Nadie te enseñó a tocar la puerta?|Nobody taught you to knock?
Hola, guapo. Adiós, guapo.|Hello, handsome. Goodbye, handsome.
Con esa cara, yo tampoco saldría.|With that face, I'd stay home too.
¡Te traje un regalito!|Brought you a little something!
A ver, di «aaah».|Open wide. Say 'aah'.
He tenido citas peores.|I've been on worse dates.
¡Cuidado, está caliente!|Careful, it's hot!
Ese peinado no te favorece.|That haircut isn't doing you any favors.
¿Vienes solo o traes amigos?|You here alone, or with friends?
No es nada personal. Bueno, tantito.|Nothing personal. Well, a little.
!¡SORPRESA!|SURPRISE!
`,m:`
Ay, qué delicado.|My, aren't we delicate.
Y ni siquiera me despeiné.|Didn't even muss my hair.
Ya, ya. A dormir.|There, there. Nap time.
No me llames. Yo te llamo.|Don't call me. I'll call you.
Uno que ya no pide segunda cita.|No second date for that one.
Uy. ¿Eso lo hice yo?|Oops. Was that me?
Le gané por una cabeza.|Won it by a head.
¡Se cayó y ni música había!|He dropped, and there wasn't even music!
Mi abuela pega más fuerte, y tiene ochenta.|My grandma hits harder, and she's eighty.
¿Y ése quién era? Ya ni modo.|Who was that? Oh well.
Ese vestido de tierra le queda bien.|He looks good in dirt.
Apúntenlo en mi cuenta.|Put it on my tab.
!¡PREMIO PARA LA SEÑORITA!|GIVE THE LADY A PRIZE!
Pasen, pasen, que hay lugar en el suelo.|Step right up, plenty of room on the floor.
`}},
frio:{n:['Frío','Cold-blooded','Fría'],x:['Pocas palabras. Puro trabajo.','Few words. All business.'],
h:{d:`
~Respira. Aprieta.|Breathe. Squeeze.
~Ya te vi.|I see you.
~Quieto…|Hold still…
Blanco en la mira.|Target in sight.
Desde aquí no fallo.|I don't miss from here.
Sin prisa.|No hurry.
~Un poco a la izquierda.|A little to the left.
Fuego.|Firing.
Un tiro. Es lo que necesito.|One shot. All I need.
Trabajo es trabajo.|A job's a job.
~No me mires. Mira al frente.|Don't look at me. Look ahead.
Ése es mío.|That one's mine.
`,m:`
Uno menos.|One less.
Siguiente.|Next.
Blanco abatido.|Target down.
~Ya. Tranquilo.|There. Easy now.
Limpio.|Clean.
Donde puse el ojo.|Right where I looked.
No sintió nada.|He never felt it.
Hecho.|Done.
Llevo la cuenta. No pregunten.|I keep count. Don't ask.
Dejó de moverse. Con eso basta.|It stopped moving. Good enough.
~Descansa.|Rest.
Despejado por aquí.|Clear on this side.
Como en el campo de tiro.|Just like the range.
Queda más trabajo.|There's more work to do.
`},
m:{d:`
~Un latido más…|One more heartbeat…
~Te tengo.|Got you.
~No te muevas.|Don't move.
Yo me encargo.|I'll handle this.
Lo tengo medido.|I've got him measured.
Distancia corta. Fácil.|Short range. Easy.
Tirando.|Taking the shot.
~Mano firme.|Steady hand.
No necesito dos.|I won't need two.
Va el mío.|Here's mine.
Cállense, que estoy apuntando.|Quiet. I'm aiming.
~Ahí. Justo ahí.|There. Right there.
`,m:`
Resuelto.|Handled.
Otro.|Another.
Cayó. Sigan.|He's down. Keep going.
~Sin ruido.|Nice and quiet.
Como lo pensé.|Just as I figured.
Ése ya no estorba.|He's out of the way.
Exacto.|Exactly.
No hacía falta mirar dos veces.|No need to look twice.
Tachado de la lista.|Crossed off the list.
Eso fue todo.|That was all.
~Duérmete.|Go to sleep.
Mi lado está limpio.|My side's clear.
Ni una bala de sobra.|Not a bullet wasted.
¿Cuántos quedan?|How many left?
`}},
nervioso:{n:['Nervioso','Jumpy','Nerviosa'],x:['Le tiemblan las manos, pero dispara.','Shaking hands, but the shots go out.'],
h:{d:`
!¡NO, NO, NO!|NO, NO, NO!
!¡ALÉJATE!|STAY AWAY!
!¡AY, MAMÁ!|OH, MAMA!
!¡AHÍ VIENE! ¡AHÍ VIENE!|HERE HE COMES! HERE HE COMES!
¡No te acerques más!|Don't come any closer!
~No tiembles, no tiembles…|Don't shake, don't shake…
¿Tenía puesto el seguro?|Was the safety on?
¡¿Por qué me mira a mí?!|Why's he looking at ME?!
¡Voy a disparar! ¡Ya disparé!|I'm gonna shoot! I shot!
¡Cierro los ojos y ya!|I'll just close my eyes!
~Tú puedes, tú puedes…|You can do it, you can do it…
¡Alguien más dispare también!|Somebody else shoot too!
`,m:`
¿Le di? ¡¿Le di?!|Did I get him? Did I?!
!¡LE DI!|I GOT HIM!
¿Ya no se mueve? ¿Seguros?|He's not moving? You're sure?
Creo que me voy a sentar.|I think I need to sit down.
No me vean las manos.|Don't look at my hands.
¡¿Vieron eso?! ¡Fui yo!|Did you see that?! That was me!
~Ya pasó. Ya pasó.|It's over. It's over.
¡Que no se levante, que no se levante!|Don't get up, don't get up!
Ni yo me la creo.|I don't believe it either.
Quería darle al de al lado…|I was aiming at the one next to him…
¿Puedo abrir los ojos?|Can I open my eyes now?
!¡SIGO AQUÍ! ¡SIGO AQUÍ!|I'M STILL HERE! STILL HERE!
Que alguien le escriba a mi mamá que soy valiente.|Somebody write my ma and tell her I'm brave.
Bueno… uno. Faltan todos los demás.|Okay… one. Just all the others left.
`},
m:{d:`
!¡QUÍTENMELO!|GET IT OFF ME!
!¡QUE NO ME TOQUE!|DON'T LET IT TOUCH ME!
!¡AY, DIOS! ¡AY, DIOS!|OH GOD! OH GOD!
!¡VIENE PARA ACÁ!|IT'S COMING THIS WAY!
~No grites, no grites…|Don't scream, don't scream…
¡Que funcione, que funcione!|Please work, please work!
¡No quiero ver!|I can't look!
~Aguanta, corazón.|Easy, heart. Easy.
¡¿Tan cerca tenían que llegar?!|Did they have to get this close?!
¡Tomen! ¡Ya váyanse!|Here! Now go away!
Ya, ya, ya… ¡ya!|Okay, okay, okay… NOW!
¡Me están temblando hasta las botas!|Even my boots are shaking!
`,m:`
¿Fui yo? ¿De veras fui yo?|Was that me? Was that really me?
!¡SÍ PUDE!|I DID IT!
~Respira, respira…|Breathe, breathe…
Que alguien revise que no se mueva.|Somebody check he's not moving.
¡Le pegué! ¡Y con los ojos cerrados!|I hit him! With my eyes shut!
Perdón. ¡Perdón! …No, perdón no.|Sorry. Sorry! …No, not sorry.
No me aplaudan, que me caigo.|Don't clap, I'll faint.
Voy a soñar con ése.|I'm gonna dream about that one.
Un ratito. Denme un ratito.|A second. Give me a second.
¡Cayó! ¡Cayó! ¿Verdad que cayó?|He fell! He fell, right?
Ya no siento los dedos, pero le di.|Can't feel my fingers, but I got him.
!¡NO ME ALCANZÓ!|HE DIDN'T GET ME!
Creo que ya le estoy agarrando.|I think I'm getting the hang of this.
¿Cuántos faltan? No, no me digan.|How many left? No, don't tell me.
`}},
devoto:{n:['Devoto','Devout','Devota'],x:['Reza entre tiro y tiro.','Prays between shots.'],
h:{d:`
~Dame pulso, Señor.|Lord, steady my hand.
~Perdóname por esto.|Forgive me for this.
!¡ATRÁS, EN SU NOMBRE!|BACK, IN HIS NAME!
Padre nuestro… ¡agáchate!|Our Father… get down!
Que Él guíe la bala.|May He guide it.
~Santa María, ruega por nosotros.|Holy Mary, pray for us.
No tengo miedo. No tengo miedo.|I will not fear. I will not fear.
Dios cuida a los que se cubren.|God looks after those who keep their heads down.
~No me dejes fallar.|Don't let me miss.
!¡QUE SE HAGA LA LUZ!|LET THERE BE LIGHT!
Traigo un rosario y mucho plomo.|I got a rosary and plenty of lead.
Con fe y buena puntería.|Faith and good aim.
`,m:`
Descansa, hermano.|Rest now, brother.
~Ve en paz.|Go in peace.
Amén.|Amen.
Que alguien lo reciba.|May somebody take him in.
Una oración por él. Y otra por mí.|One prayer for him. And one for me.
Gracias, Señor. Otra vez.|Thank You, Lord. Again.
Alguien rezó por ti alguna vez.|Somebody prayed for you once.
Ya no sufres.|No more pain for you.
~Que su madre no se entere.|May his mother never know.
!¡ALABADO SEA!|PRAISE BE!
Me estoy quedando sin oraciones.|I'm running out of prayers.
Eso no fui yo. Fue la mano de arriba.|That wasn't me. That was the hand above.
Polvo eres, amigo.|Dust to dust, friend.
Esta noche rezo doble.|Double prayers tonight.
`},
m:{d:`
~Virgencita, no me sueltes.|Blessed Mother, hold on to me.
~Que no tiemble mi mano.|Let my hand be still.
!¡ALÉJATE DE LOS MÍOS!|GET AWAY FROM MY PEOPLE!
~Líbranos del mal…|Deliver us from evil…
Mi abuela rezaba. Yo rezo y disparo.|Grandma prayed. I pray and shoot.
Si hay alguien arriba, que apunte conmigo.|If somebody's up there, aim with me.
No me vas a quitar la fe.|You won't take my faith.
~Un avemaría y ya.|One Hail Mary, then.
!¡BENDITA SEA ESTA BALA!|BLESSED BE THIS SHOT!
Hoy no nos llevas a ninguno.|You're not taking any of us today.
~Cuídame la espalda, San Miguel.|Watch my back, Saint Michael.
Creo en Dios… y en apuntar bien.|I believe in God… and good aim.
`,m:`
Ya está. Ya descansas.|It's done. You can rest.
~Te cierro los ojos después.|I'll close your eyes later.
Alguna vez fuiste el niño de alguien.|You were somebody's boy once.
Le prendo una vela al rato.|I'll light him a candle later.
Así sea.|So be it.
Que encuentre el camino a casa.|May he find his way home.
~Perdón. Tenía que ser.|I'm sorry. It had to be.
Las velas no me van a alcanzar.|I won't have candles enough.
!¡GRACIAS, MADRE SANTA!|THANK YOU, HOLY MOTHER!
Alguien allá arriba nos quiere.|Somebody up there likes us.
Vete tranquilo.|Go easy now.
Ése también tenía nombre.|That one had a name, too.
Me cuidaron. Lo sentí.|I was looked after. I felt it.
Un milagro chiquito. Me sirve.|A small miracle. I'll take it.
`}},
presumido:{n:['Presumido','Show-off','Presumida'],x:['No hay nadie mejor. Pregúntale.','Nobody does it better. Just ask.'],
h:{d:`
Miren y aprendan.|Watch and learn.
Apúntenle, que esto sale en el periódico.|Write this down, it'll make the papers.
Déjenle el trabajo al bueno.|Leave this to the good one.
¿Con cuál mano quieren que tire?|Which hand should I use?
Ni voy a apuntar.|I won't even aim.
Háganse a un lado, muchachos.|Step aside, boys.
Esto es lo mío.|This is what I do.
Con los ojos cerrados le doy.|I could hit him blindfolded.
!¡AQUÍ VA EL CAMPEÓN!|HERE COMES THE CHAMP!
Lástima que no hay cámaras.|Shame there's no cameras.
En mi pueblo gané tres ferias.|Won three county fairs back home.
Observen la técnica.|Observe the technique.
`,m:`
Soy muy bueno.|I'm very good.
¿Vieron eso? Claro que lo vieron.|You see that? 'Course you did.
!¡QUÉ TIRAZO!|WHAT A SHOT!
Demasiado fácil.|Too easy.
Otra para mi colección.|Another one for my collection.
Ni sudé.|Didn't even break a sweat.
De nada.|You're welcome.
Aplausos, por favor.|Applause, please.
A veces me asusto solo.|Sometimes I scare myself.
Me van a dar una medalla. O dos.|They'll give me a medal. Or two.
Y eso que ando cansado.|And that's me on a slow day.
¿Quién es el mejor? No contesten todos.|Who's the best? Not all at once.
Cayó como todos los demás.|Dropped like all the rest.
¿Alguien lleva la cuenta? Yo sí.|Anybody counting? 'Cause I am.
`},
m:{d:`
Permiso, va una profesional.|Excuse me, professional coming through.
Tomen nota, muchachos.|Take notes, boys.
¿Quieren ver algo bonito?|Wanna see something pretty?
Ésta va dedicada.|This one's got a dedication.
Yo sí le voy a dar.|I'm actually gonna hit him.
Fíjense en la mano. Ni se mueve.|Look at that hand. Steady as a rock.
Y decían que no era para mujeres.|And they said it was no job for a woman.
Este tiro lo van a contar.|You'll be telling folks about this shot.
!¡ABRAN CANCHA!|MAKE ROOM!
Nací para esto.|Born for this.
Le doy en el botón que me digan.|Pick a button. I'll hit it.
Esto dura poco. Miren bien.|This'll be quick. Watch close.
`,m:`
Soy buenísima.|I'm so good.
¿A que ustedes no?|Bet you boys can't do that.
!¡Y SIN DESPEINARME!|AND NOT A HAIR OUT OF PLACE!
Perfecto. Como siempre.|Perfect. As usual.
Cierren la boca, muchachos.|Close your mouths, boys.
Me deben una cena.|You all owe me dinner.
¿Lo repito más despacio?|Want me to do it again, slower?
Así se escribe mi nombre.|That's how you spell my name.
Ya ni me sorprendo.|I don't even surprise myself anymore.
Pónganle marco a ése.|Put a frame on that one.
Otro que no creyó en mí.|Another one who doubted me.
Llevo más que tú. Sí, tú.|I've got more than you. Yeah, you.
!¡QUÉ PUNTERÍA, SEÑORES!|NOW THAT'S AIM, GENTLEMEN!
Me gusta cuando se caen así.|I like it when they drop like that.
`}},
// ---- los dos de la historia ----
miller:{n:['Miller','Miller'],x:['Siempre va primero y siempre pendiente del sargento.','Always goes first, always watching the Sarge.'],p:['Entusiasta','Eager'],
h:{d:`
¡Mire ésta, sargento!|Watch this one, Sarge!
!¡AHÍ LES VA!|HERE IT COMES!
¡Yo lo cubro, sargento!|I got you, Sarge!
¡Éste es por el chocolate!|This one's for the chocolate!
~Como en la feria. Como en la feria.|Just like the fair. Just like the fair.
¡Yo primero! ¡Siempre voy primero!|Me first! I always go first!
¡Oigan! ¡Por aquí!|Hey! Over here!
¡No le quiten la vista al sargento!|Keep your eyes on Sarge!
¿Le doy yo? ¡Le doy yo!|Should I? I'll do it!
!¡DÉJENLO EN PAZ!|LEAVE HIM ALONE!
Tengo frío en las manos, pero ahí va.|My hands are cold, but here goes.
¡A éste lo tengo, creo!|Got this one! I think!
`,m:`
¡¿Vio eso, sargento?!|You see that, Sarge?!
!¡LE DI, SARGENTO!|I GOT HIM, SARGE!
¿Ése cuenta? ¡Cuéntelo!|Does that count? Count it!
¡A que no me lo creen en casa!|They'll never believe this back home!
Uno. ¿O ya van dos?|That's one. Or is it two?
¡Le gané un oso de peluche a mi novia así!|Won my girl a teddy bear like that!
Perdón, amigo.|Sorry, pal.
¿Está bien, sargento? ¿Todo bien?|You okay, Sarge? You good?
¡Ja! ¡Y el viejo decía que tiro chueco!|Ha! And the old man says I shoot crooked!
~Ya estuvo. Ya estuvo.|That's it. That's it.
Se veía más grande de lejos.|Looked bigger from far away.
¡Sigo de pie! ¿Y ustedes?|Still standing! How about you?
Anótelo en su libreta, sargento.|Put it in your book, Sarge.
Ése no lo vuelve a tocar.|He won't touch you again.
`}},
russo:{n:['Russo','Russo'],x:['Nervioso, y no se duerme hasta que los revisa a todos.','Nervous, and he won\'t sleep till he\'s looked at everybody.'],p:['Cálido','Warm']},   // v0.99.211: lo que dice en la pelea está en frases-dados.js
viejo:{n:['El Viejo','The Old Man'],x:['Tranquilo. Se pone enfrente para que no te toquen.','Calm. Stands in front so nothing reaches you.'],p:['Protector','Protective'],
h:{d:`
Detrás de mí, sargento.|Behind me, Sergeant.
~Despacio. Con calma.|Slow. Easy.
A mi edad ya no se corre. Se apunta.|At my age you don't run. You aim.
!¡A ÉL NO!|NOT HIM!
Aprendan, muchachos: sin prisa.|Watch, boys: no rush.
¡De frente! ¡Yo no me quito!|Straight at me! I'm not moving!
He quemado cosas peores.|I've burned worse than you.
~Aquí te espero.|I'm right here waiting.
Cuidado con los dedos, muchacho.|Mind your fingers, kid.
!¡AGÁCHESE, SARGENTO!|GET DOWN, SERGEANT!
Esto ya lo he hecho antes.|I've done this before.
De aquí no pasa ninguno.|None of 'em gets past here.
`,m:`
Ya. Ya se acabó.|There. All done.
¿Está entero, sargento?|You in one piece, Sergeant?
Uno menos que cargar.|One less to carry.
Descansa, muchacho.|Rest up, kid.
Todavía sirvo para algo.|Still good for something.
~Perdónanos.|Forgive us.
No lo mire, sargento. Mire al frente.|Don't look at him, Sergeant. Eyes front.
Tome agua. Luego seguimos.|Drink some water. Then we go on.
Los viejos también sabemos.|Old men know a trick or two.
Más lento que mi rodilla.|Slower than my bad knee.
Bien. Ahora respiren.|Good. Now breathe.
No me gusta. Pero se hace.|I don't like it. But it gets done.
!¡SIGAN JUNTOS!|STAY TOGETHER!
Mientras yo esté, no lo tocan.|Long as I'm here, they won't touch you.
`}}
};
// ---- tiempos de cada voz: voz/fr-<personalidad>-<h|m>.mp3, en el mismo orden de los renglones. Un renglón nuevo sin voz sale solo escrito (agrégalo al final de su lista).
const FRASES_T={"bravo-h":{"d":[[0.05,1.03],[1.38,2.63],[2.98,4.41],[4.76,6.32],[6.67,8.32],[8.67,10.18],[10.53,12.89],[13.24,15.02],[15.37,17.17],[17.52,19.8],[20.15,22.61],[22.96,25.0]],"m":[[25.35,26.77],[27.12,28.52],[28.87,30.24],[30.59,31.93],[32.28,33.62],[33.97,35.64],[35.99,39.02],[39.37,42.95],[43.3,44.95],[45.3,46.54],[46.89,49.71],[50.06,52.29],[52.64,54.22],[54.57,57.63]]},"bravo-m":{"d":[[0.05,1.87],[2.22,3.89],[4.24,5.91],[6.26,7.85],[8.2,9.44],[9.79,11.92],[12.27,14.1],[14.45,16.61],[16.96,19.55],[19.9,22.19],[22.54,25.58],[25.93,27.9]],"m":[[28.25,29.72],[30.07,31.11],[31.46,33.67],[34.02,36.71],[37.06,38.49],[38.84,39.79],[40.14,42.39],[42.74,44.5],[44.85,47.56],[47.91,50.14],[50.49,52.67],[53.02,55.67],[56.02,59.1],[59.45,60.94]]},"burlon-h":{"d":[[0.05,2.48],[2.83,4.74],[5.09,6.79],[7.14,10.06],[10.41,12.2],[12.55,13.95],[14.3,17.27],[17.62,18.98],[19.33,22.44],[22.79,26.15],[26.5,28.97],[29.32,30.33]],"m":[[30.68,33.96],[34.31,36.75],[37.1,39.55],[39.9,41.95],[42.3,44.41],[44.76,47.71],[48.06,50.07],[50.42,54.3],[54.65,56.39],[56.74,59.82],[60.17,61.58],[61.93,65.33],[65.68,66.93],[67.28,71.54]]},"burlon-m":{"d":[[0.05,2.84],[3.19,5.16],[5.51,8.77],[9.12,12.55],[12.9,14.95],[15.3,18.01],[18.36,21.09],[21.44,23.56],[23.91,27.66],[28.01,30.77],[31.12,34.48],[34.83,36.32]],"m":[[36.67,39.33],[39.68,41.71],[42.06,44.47],[44.82,47.69],[48.04,50.81],[51.16,53.91],[54.26,57.04],[57.39,60.66],[61.01,64.24],[64.59,66.75],[67.1,70.13],[70.48,71.84],[72.19,74.36],[74.71,77.95]]},"devoto-h":{"d":[[0.05,2.46],[2.81,4.45],[4.8,7.18],[7.53,9.21],[9.56,11.03],[11.38,13.87],[14.22,17.65],[18.0,20.61],[20.96,22.47],[22.82,24.69],[25.04,27.57],[27.92,30.01]],"m":[[30.36,32.07],[32.42,33.72],[34.07,35.98],[36.33,38.46],[38.81,42.52],[42.87,46.1],[46.45,48.61],[48.96,50.73],[51.08,52.94],[53.29,54.74],[55.09,57.34],[57.69,61.08],[61.43,63.37],[63.72,66.84]]},"devoto-m":{"d":[[0.05,2.74],[3.09,5.04],[5.39,7.36],[7.71,9.16],[9.51,12.93],[13.28,15.98],[16.33,18.42],[18.77,21.12],[21.47,23.43],[23.78,26.19],[26.54,28.34],[28.69,31.53]],"m":[[31.88,34.29],[34.64,36.56],[36.91,39.16],[39.51,41.69],[42.04,43.8],[44.15,46.3],[46.65,49.38],[49.73,51.9],[52.25,54.36],[54.71,57.83],[58.18,59.57],[59.92,61.84],[62.19,65.46],[65.81,69.45]]},"frio-h":{"d":[[0.05,2.92],[3.27,4.72],[5.07,6.54],[6.89,8.12],[8.47,12.63],[12.98,14.12],[14.47,16.17],[16.52,17.33],[17.68,20.36],[20.71,22.56],[22.91,25.32],[25.67,27.43]],"m":[[27.78,29.04],[29.39,31.38],[31.73,32.74],[33.09,35.46],[35.81,36.95],[37.3,39.16],[39.51,41.06],[41.41,43.2],[43.55,46.17],[46.52,49.88],[50.23,51.26],[51.61,52.71],[53.06,55.99],[56.34,58.12]]},"frio-m":{"d":[[0.05,2.16],[2.51,3.49],[3.84,5.29],[5.64,7.26],[7.61,9.37],[9.72,11.96],[12.31,13.51],[13.86,15.66],[16.01,17.79],[18.14,19.31],[19.66,21.87],[22.22,24.48]],"m":[[24.83,25.89],[26.24,27.42],[27.77,29.44],[29.79,32.09],[32.44,34.49],[34.84,36.71],[37.06,38.57],[38.92,40.82],[41.17,43.41],[43.76,45.17],[45.52,47.01],[47.36,48.38],[48.73,50.84],[51.19,52.79]]},"miller-h":{"d":[[0.05,1.79],[2.14,3.57],[3.92,5.26],[5.61,7.54],[7.89,11.36],[11.71,14.51],[14.86,16.87],[17.22,19.07],[19.42,21.76],[22.11,23.88],[24.23,28.87],[29.22,32.21]],"m":[[32.56,34.0],[34.35,36.09],[36.44,38.75],[39.1,41.8],[42.15,44.88],[45.23,48.35],[48.7,50.17],[50.52,53.0],[53.35,57.27],[57.62,60.21],[60.56,63.86],[64.21,66.83],[67.18,68.92],[69.27,71.41]]},"nervioso-h":{"d":[[0.05,2.3],[2.65,4.06],[4.41,5.99],[6.34,8.51],[8.86,10.56],[10.91,14.45],[14.8,16.21],[16.56,18.36],[18.71,21.03],[21.38,24.03],[24.38,27.24],[27.59,29.54]],"m":[[29.89,31.68],[32.03,33.62],[33.97,36.34],[36.69,38.63],[38.98,40.63],[40.98,44.48],[44.83,47.77],[48.12,50.29],[50.64,52.54],[52.89,55.56],[55.91,58.67],[59.02,62.12],[62.47,65.81],[66.16,71.93]]},"nervioso-m":{"d":[[0.05,1.46],[1.81,3.36],[3.71,6.68],[7.03,8.69],[9.04,11.95],[12.3,14.74],[15.09,17.27],[17.62,20.36],[20.71,22.98],[23.33,25.44],[25.79,29.65],[30.0,32.17]],"m":[[32.52,35.46],[35.81,37.11],[37.46,40.73],[41.08,43.19],[43.54,47.14],[47.49,51.19],[51.54,54.03],[54.38,56.61],[56.96,60.63],[60.98,63.13],[63.48,67.31],[67.66,69.66],[70.01,73.38],[73.73,76.69]]},"presumido-h":{"d":[[0.05,2.21],[2.56,5.18],[5.53,7.47],[7.82,10.55],[10.9,12.93],[13.28,15.29],[15.64,17.49],[17.84,20.92],[21.27,23.45],[23.8,26.44],[26.79,29.34],[29.69,32.3]],"m":[[32.65,34.81],[35.16,38.43],[38.78,40.39],[40.74,42.66],[43.01,45.38],[45.73,48.02],[48.37,49.98],[50.33,52.22],[52.57,55.24],[55.59,58.07],[58.42,61.06],[61.41,64.25],[64.6,66.57],[66.92,69.54]]},"presumido-m":{"d":[[0.05,3.22],[3.57,5.28],[5.63,7.65],[8.0,10.76],[11.11,13.88],[14.23,17.51],[17.86,21.04],[21.39,23.85],[24.2,25.59],[25.94,27.42],[27.77,29.65],[30.0,32.67]],"m":[[33.02,35.11],[35.46,38.55],[38.9,41.06],[41.41,43.87],[44.22,46.98],[47.33,49.33],[49.68,52.61],[52.96,54.97],[55.32,58.1],[58.45,60.61],[60.96,63.04],[63.39,66.21],[66.56,68.88],[69.23,72.82]]},"viejo-h":{"d":[[0.05,1.44],[1.79,4.44],[4.79,8.18],[8.53,9.99],[10.34,12.48],[12.83,15.41],[15.76,17.97],[18.32,20.3],[20.65,22.25],[22.6,24.17],[24.52,26.49],[26.84,28.92]],"m":[[29.27,32.05],[32.4,34.67],[35.02,37.33],[37.68,39.11],[39.46,43.18],[43.53,44.9],[45.25,47.76],[48.11,50.91],[51.26,54.54],[54.89,58.82],[59.17,61.95],[62.3,65.5],[65.85,67.71],[68.06,71.01]]}};
