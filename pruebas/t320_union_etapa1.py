# 17-dic · unión, etapas 1 y 2: solo Sánchez se puede elegir (los otros 3 bloqueados), ya no hay compañero héroe en el búnker
# y en el prólogo te rescata Miller, un soldado de tu pelotón. El juego viejo (?prueba) se conserva para las pruebas viejas.
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){};window._prol=1;window._modo='normal'");pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));E=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba&u1');await pg.wait_for_timeout(1200)
        await E("()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');window._modo='normal'}")
        await pg.click('#mJugar');await pg.wait_for_timeout(1400)
        sec='[Elegir]'
        r=await E("[...document.querySelectorAll('.fol')].map(f=>f.classList.contains('bloq'))")
        chk(r==[False,True,True,True],'Sánchez libre y los otros 3 bloqueados '+str(r))
        f=await pg.query_selector_all('.fol');await f[2].click();await pg.wait_for_timeout(700)
        r=await E("(()=>{const b=document.getElementById('eElegir');return [!!b&&b.disabled,b&&b.textContent]})()")
        chk(r[0] and 'BLOQUEADO' in (r[1] or ''),'el expediente de un bloqueado se puede leer pero no elegir '+str(r))
        await pg.click('#eCerrar');await pg.wait_for_timeout(500)
        f=await pg.query_selector_all('.fol');await f[0].click();await pg.wait_for_timeout(700)
        await pg.click('#eElegir');await pg.wait_for_timeout(3000)
        sec='[Partida]'
        r=await E("(()=>{const f=document.getElementById('prolF');return [_p.heroe&&_p.heroe.id,_p.companero,f?f.getAttribute('src'):null]})()")
        chk(r[0]=='fusilero' and r[1] is None,'juegas con Sánchez y sin compañero héroe '+str(r[:2]))
        chk(r[2] and 'c=soldado' in r[2] and 'cn=Miller' in r[2],'el prólogo arranca con Miller de rescatador '+str(r[2]))
        sec='[Prólogo]'
        fr=next((x for x in pg.frames if 'prologo' in x.url),None)
        if fr:
            await pg.wait_for_timeout(1500)
            r=await fr.evaluate("[C,SOLD,TX.mano[C]&&TX.mano[C].es]")
            chk(r[0]=='soldado' and r[1]=='Miller' and r[2],'dentro del cómic el compañero es el soldado Miller '+str(r))
        else: chk(False,'no cargó el prólogo')
        sec='[Búnker]'
        await pg.goto('http://localhost:8766/index.html?prueba&u1');await pg.wait_for_timeout(1200)
        await E("()=>{document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')}")
        await pg.click('#mJugar');await pg.wait_for_timeout(1200)
        f=await pg.query_selector_all('.fol');await f[0].click();await pg.wait_for_timeout(600)
        await E("()=>{window._prol=0}")
        await pg.click('#eElegir');await pg.wait_for_timeout(2500)
        n0=len(errs)
        r=await E('''async()=>{const out=[];const prueba=async(k,f)=>{try{await Promise.race([Promise.resolve(f()),new Promise(r=>setTimeout(r,1500))]);out.push(k+':ok')}catch(e){out.push(k+':'+String(e).slice(0,90))}};
          await prueba('cuartel',()=>_p.pantalla('cuartel'));
          await prueba('fogata',()=>_p.tocaFogata&&_p.tocaFogata());
          await prueba('platicaFogata',()=>_p.platicaFogata&&_p.platicaFogata());
          await prueba('platicar',()=>_p.platicar&&_p.platicar());
          await prueba('regalos',()=>_p.pintarRegalos&&_p.pintarRegalos());
          await prueba('regaloDelDia',()=>_p.regaloDelDia&&_p.regaloDelDia());
          await prueba('mesa',()=>_p.mesaSentar&&_p.mesaSentar());
          await prueba('mesaLevantar',()=>_p.mesaLevantar&&_p.mesaLevantar());
          await prueba('favPon',()=>_p.favPon&&_p.favPon());
          await prueba('favComenta',()=>_p.favComenta&&_p.favComenta());
          await prueba('fogVictoria',()=>_p.fogVictoria&&_p.fogVictoria('p',{n:'Rezagado'}));
          await prueba('platicaVictoria',()=>_p.platicaVictoria&&_p.platicaVictoria());
          await prueba('volverDePelea',()=>_p.volverDePelea&&_p.volverDePelea());
          await prueba('guardar',()=>_p.guardarPartida());
          return out}''')
        chk(all(x.endswith(':ok') for x in r) and len(errs)==n0,'el búnker funciona sin compañero héroe '+str([x for x in r if not x.endswith(':ok')]+errs[n0:n0+3]))
        sec='[Práctica]'
        await E("()=>{window._rapido=1;window._sinVoz=1;_p.practica()}");await pg.wait_for_timeout(6000)
        r=await E("(()=>{const t=document.getElementById('tutoP');return [!!_p.PRACT,t&&t.querySelector('b')&&t.querySelector('b').textContent]})()")
        chk(r[0] and r[1]=='MILLER','la pelea de práctica la guía Miller '+str(r))
        await E("()=>{window._sinVoz=0;_p.practica()}");await pg.wait_for_timeout(6000)
        r=await E("performance.getEntriesByType('resource').some(x=>x.name.includes('comp-guia-soldado.mp3'))")
        chk(r,'Miller habla en la práctica (carga voz/comp-guia-soldado.mp3)')
        sec='[Pelotón]'
        await E("()=>{PRACT=null;document.body.classList.remove('pract');CAMP.T.elige5=1;_p.pantalla('menu');CAMP.unionNueva()}");await pg.wait_for_timeout(1200)
        r=await E("(()=>{const x=document.body.innerText;return [/Miller ya está contigo/.test(x),!!document.querySelector('[data-a=iniRec]')]})()")
        chk(r[0] and r[1],'tras el prólogo eliges pelotón y dice que Miller ya va contigo '+str(r))
        await pg.click('[data-a=iniLibre]');await pg.wait_for_timeout(500)
        await pg.click('[data-a=iniCl][data-id2=senalero]');await pg.wait_for_timeout(300)
        r=await E("(()=>{const m=document.querySelector('[data-a=iniCl][data-id2=senalero]');return [m.classList.contains('sel'),m.classList.contains('fijo'),m.innerText.includes('Thomas Miller')]})()")
        chk(r==[True,True,True],'en ELEGIR A MIS 5 el señalero es Miller y no se puede quitar '+str(r))
        for c in ['tirador','granadero','ametrallador','camillero']:
            await pg.click(f'[data-a=iniCl][data-id2={c}]');await pg.wait_for_timeout(200)
        await pg.click('[data-a=iniOk]');await pg.wait_for_timeout(1200)
        r=await E("(()=>{const P=CAMP.P||null;return null})()")
        r=await E("(()=>{const c=CAMP.hayCamp();const t=document.body.innerText;return [c&&c.dia,/Miller te trajo hasta aquí/.test(t)||/Miller got you/.test(t)]})()")
        chk(r[0]==1,'se guardó la campaña nueva (día 1) '+str(r))
        sec='[Menú]'
        await pg.click('[data-a=cerrar]');await pg.wait_for_timeout(800)
        r=await E("(()=>{const b=document.getElementById('mSeguir'),m=document.getElementById('mBeta');return [b.style.display!=='none',b.innerText.replace(/\\s+/g,' '),m.style.display]})()")
        chk(r[0] and 'DÍA 1' in r[1] and r[2]=='none','el menú ofrece CONTINUAR tu campaña y ya no muestra BETA GAME '+str(r))
        await E("_p.pantalla('menu')");await pg.wait_for_timeout(900)
        await pg.click('#mSeguir');await pg.wait_for_timeout(1500)
        r=await E("[document.getElementById('cuartel').classList.contains('on'),document.querySelector('#irBatalla span').innerText]")
        chk(r==[True,'LA PUERTA'],'CONTINUAR te deja en el búnker de tu campaña (etapa 3) '+str(r))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
