# Cómic del sueño de Abaddon (así comienza el mapa 2) · 1 hoja

Mismo motor que `comic-mapa1/`, `comic-comadrona/` y `comic-sacristan/`. Copiar la carpeta completa al repo como `comic-abaddon/`.

| Hoja | Viñetas | Momento |
|---|---|---|
| 1 · Las tres y diez | h1 h2 h3 h4 h5 | En el descanso obligado al desbloquear el mapa 2, antes de que aparezca el mapa |

## Cómo abrirlo
`comic-abaddon/index.html?juego=1&hoja=1&l=es&miller=1&viejo=1` en un iframe con `allow="autoplay; fullscreen"`, igual que los otros.
- `l` es / en (las voces siempre en inglés)
- `miller=0` / `viejo=0`: si ya cayó. No sale ni habla. Sin el Viejo, al despertar contesta Miller desde fuera de cuadro. Sin los dos nadie contesta: nomás se oye el reloj.
- Al terminar o al saltar manda `postMessage({nmd:'comic-fin', jefe:'abaddon', mapa:2, hoja:1})`. Ahí se quita el iframe y se enseña el mapa 2.
- Antes de abrirlo hay que bajar la música del juego: trae la suya.
- Se ve una vez por campaña.

## Con el juego
- No es una pelea: es el sueño. Abaddon sale como «???» y nunca dice su nombre.
- Dura poco más de dos minutos en automático.
- Termina con el silbato de la acería y los martillos: el mapa 2 entra justo después.

## Voces
Abaddon `bwCXcoVxWNYMlC6Esa8u` (ya trae el filtro, no volver a ponérselo) · Sánchez `GLSWsaquVBsIPLPPRi2s` · Miller = Lukas `wSqOdjeNqDrHcoK0zorF` · El Viejo = Richard Hall `oEFDU85ldyKkncC5oOmC`.

## Archivos
- `*-plana.jpg`: la viñeta fija de la página de papel (`-m` sin Miller, `-v` sin el Viejo). `*-antes.jpg`: cómo empieza.
- `audio/m-run.mp3`: la canción. Va a 60 golpes por minuto y los tramos están en `TRAMO` dentro de `index.html`: cada cambio espera el golpe del martillo y se cruza con el anterior. No cambiarle el inicio ni recortarla.
- `audio/despierta.mp3`: el último golpe del sueño, con su eco.
- `audio/reloj3.mp3` (el sueño) y `reloj1.mp3` (despierto), `horno`, `fuego`, `pasos`, `silbato`: los efectos.
- `h2-casas.webp`, `h2-porton.webp`, `h2-cielo.jpg`: la carrera. La misma capa de casas sale tres veces a distinto tamaño y se repite cada 2.1 veces: por eso la calle no se acaba nunca.
- `h3-aro.webp` y `h3-ojo0…6.webp`: la cabeza de Abaddon recortada de la imagen del jefe. El párpado se abre en 7 cuadros.
