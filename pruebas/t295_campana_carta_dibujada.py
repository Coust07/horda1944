# 15-dic · beta 0.22 · LA CARTA SE VA DIBUJANDO («como mapa antiguo: conforme caminas y matas jefes se dibuja y ahí se queda»).
# Relieve dibujado por código (sierras, lomas, pinos, campos con seto, casas, cráteres), solo estético. Empieza en blanco,
# se entinta alrededor de lo caminado, las élites/guaridas/jefe dejan su X con nombre, y al caer Mammon se entinta todo,
# sale la rosa de los vientos y en la pantalla de victoria hay VER LA CARTA (sin niebla).
import asyncio,os
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
TINTA="""(()=>{const c=document.querySelector('#camp .cRelieve');if(!c)return -1;const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=3;i<d.length;i+=16)if(d[i]>40)n++;return Math.round(n*4000/(c.width*c.height))/1000})()"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=844,height=390));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev("(()=>{CAMP.T.niebla=1;CAMP.turbo=true;CAMP.nueva();CAMP.P.mapa.sem=4242;CAMP.salir();CAMP.turbo=false;CAMP.fase='mapa';CAMP.pintar()})()");await pg.wait_for_timeout(600)

        sec='[Empieza]'
        r=await ev("""(()=>{const c=document.querySelector('#camp .cRelieve'),w=document.querySelector('#camp .cMapW');return [!!c,getComputedStyle(c).mixBlendMode,Math.abs(c.width/c.height-w.clientWidth/w.clientHeight)<.05]})()""")
        chk(r==[True,'multiply',True],'el lienzo del relieve está bajo los caminos, se multiplica sobre el papel y tiene la forma del mundo '+str(r))
        t0=await ev(TINTA);chk(0<=t0<.12,'al salir casi todo el papel está en blanco (solo se entinta alrededor de La Puerta) '+str(t0))

        sec='[Caminar]'
        for k in range(3):
            await ev("""(()=>{const P=CAMP.P,al=CAMP.alcanzables(),a=al.find(x=>!x.atajo)||al[0];P.pos=a.n.id;P.limpios.push(a.n.id);CAMP.pintar()})()""");await pg.wait_for_timeout(300)
        t1=await ev(TINTA);await pg.wait_for_timeout(2900);t2=await ev(TINTA)
        chk(t1<t2,'la tinta nueva crece después de llegar (no aparece de golpe) %s → %s'%(t1,t2))
        chk(t2>t0,'lo caminado queda dibujado %s → %s'%(t0,t2))
        await ev("CAMP.pintar()");await pg.wait_for_timeout(200);t3=await ev(TINTA)
        chk(abs(t3-t2)<.01,'al repintar se queda igual: lo dibujado no se borra ni se vuelve a animar %s'%t3)
        await ev("(()=>{CAMP.fase='bunker';CAMP.pintar();CAMP.fase='mapa';CAMP.pintar()})()");await pg.wait_for_timeout(200);t4=await ev(TINTA)
        chk(abs(t4-t2)<.01,'al volver de otra pantalla sigue igual de dibujado %s'%t4)

        sec='[Jefe]'
        await ev("""(()=>{const P=CAMP.P;P.mapa.N.forEach(n=>{if(n.t==='elite'||n.t==='jefe')P.limpios.push(n.id)});CAMP.pintar()})()""");await pg.wait_for_timeout(2600)
        t5=await ev(TINTA);chk(t5>t2+.05,'al caer el jefe del mapa se entinta la carta completa %s → %s'%(t2,t5))
        r=await ev("""(()=>{const c=document.querySelector('#camp .cRelieve'),P=CAMP.P,j=P.mapa.N.find(n=>n.t==='jefe'),p=CAMP.mxy(j),W=c.width,H=c.height,cx=p[0]/100*W,u=H/100;
          const zona=(x0,y0,w,h)=>{const d=c.getContext('2d').getImageData(Math.max(0,x0),Math.max(0,y0),w,h).data;let n=0;for(let i=0;i<d.length;i+=4)if(d[i+3]>150&&d[i]<110)n++;return n};
          return [zona(Math.round(Math.min(cx,W-60)-40),Math.round(H*.5+u*8),80,Math.round(u*30))>40]})()""")
        chk(r==[True],'el jefe deja su X con «Aquí cayó Mammon» junto a su casilla '+str(r))

        sec='[Victoria]'
        await ev("(()=>{CAMP.acabar('mapa1')})()");await pg.wait_for_timeout(300)
        chk(await ev("!!document.querySelector('[data-a=\"carta\"]')"),'en la pantalla de MAPA 1 COMPLETADO está VER LA CARTA')
        await pg.click('[data-a="carta"]');await pg.wait_for_timeout(600)
        r=await ev("""(()=>{const m=document.querySelector('#camp .cMapa.carta'),n=document.querySelector('#camp .cNiebla');return [!!m,!!n&&getComputedStyle(n).display,!!document.querySelector('[data-a="cartaFin"]'),!document.querySelector('[data-a="otear"]')]})()""")
        chk(r==[True,'none',True,True],'la carta se ve sin niebla ni barra del explorador, con un botón VOLVER '+str(r))
        t6=await ev(TINTA);chk(t6>=t5-.01,'y entintada completa %s'%t6)
        await pg.click('[data-a="cartaFin"]');await pg.wait_for_timeout(300)
        chk(await ev("CAMP.fase==='fin'&&!!document.querySelector('[data-a=\"reinicia2\"]')"),'VOLVER regresa a la pantalla de victoria')
        await pg.click('[data-a="reinicia2"]');await pg.wait_for_timeout(300)
        chk(await ev("CAMP.fase!=='mapa'||!document.querySelector('#camp .cMapa.carta')"),'al empezar de nuevo no se queda en modo carta')

        sec='[Turbo]'
        r=await ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();const x=await CAMP.auto(1800);CAMP.turbo=false;return !!x})()""")
        chk(r,'el bot juega una campaña entera sin tropezar con el dibujo')
        chk(not errs,'sin errores de JS '+str(errs[:2]))
        print(f'{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
