# t387 · v0.99.93 · LA GUÍA EN VIDEO: cada combo y cada sinergia tiene su video, carga, corre solo, marca el paso y se puede navegar. Corre contra /tmp/sitio en :8766
import asyncio,os
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c:print('MAL',n,'·',str(x)[:600])
AQ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','guia')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel=os.environ.get('CANAL'))
        for t,w,h,m in (('compu ',1280,720,False),('cel ',844,390,True)):
            c=await b.new_context(viewport=dict(width=w,height=h),is_mobile=m,has_touch=m);await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
            pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]));ev=pg.evaluate
            async def rango(r):   # el servidor de pruebas no manda pedazos (Range) y sin eso no se puede brincar; GitHub Pages sí los manda
                d=open(f"{AQ}/{r.request.url.split('/')[-1]}",'rb').read();q=r.request.headers.get('range','bytes=0-')[6:].split('-');i=int(q[0]);f=int(q[1]) if q[1] else len(d)-1
                await r.fulfill(status=206,body=d[i:f+1],headers={'Content-Type':'video/mp4','Accept-Ranges':'bytes','Content-Range':f'bytes {i}-{f}/{len(d)}'})
            await pg.route('**/guia/*.mp4',rango)
            await pg.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await pg.wait_for_timeout(2200);await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.arena();document.querySelector('[data-a=caAb]').click()")
            L=await ev("CAMP.guLista().map(o=>[o.v,o.n,!!CAMP.GUIA[o.v]])")
            if not m:
                n=await ev("CAMP.COMBOS.length+Object.keys(CAMP.SIN).length");chk('hay un video por combo y por sinergia',len(L)==n and all(x[2] for x in L),L);chk('todos los archivos están',all(os.path.getsize(f'{AQ}/{x[0]}.mp4')>100000 for x in L))
                bad=await ev("(()=>{const N=s=>s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/[^a-z]+/g,'-').replace(/^-|-$/g,'');return CAMP.COMBOS.filter((c,i)=>N(c.n)!==CAMP.GU_C[i]).map((c,i)=>[c.n,N(c.n)])})()");chk('cada combo apunta a su propio video',not bad,bad)
            await ev("document.querySelector('[data-a=caT][data-id2=combos]').click()");chk(t+'cada combo trae VER',await ev("document.querySelectorAll('[data-sc=ca] [data-a=guV]').length")==await ev("CAMP.COMBOS.length"))
            await ev("document.querySelector('[data-a=caT][data-id2=sold]').click()");chk(t+'cada sinergia trae VER',await ev("document.querySelectorAll('[data-sc=ca] [data-a=guV]').length")==12)
            await pg.locator('[data-sc=ca] [data-a=guV]').first.click();await pg.wait_for_timeout(1500)
            r=await ev("(()=>{const v=document.querySelector('.guM video'),r=document.querySelector('.guP').getBoundingClientRect();return {t:v.currentTime,m:v.muted,p:v.paused,e:v.error&&v.error.message,rs:v.readyState,in:r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,h:document.querySelector('.guD h3').textContent,falla:document.querySelector('.guM').className}})()")
            chk(t+'abre a la vista y dentro de la pantalla',r['in'] and r['h']=='Avivar',r)
            if r['e'] or r['rs']==0:print(t,'(este navegador no trae H.264: no se prueba la reproducción)',r['e'])
            else:
                chk(t+'corre solo y sin sonido',r['t']>.3 and r['m'] and not r['p'],r)
                await pg.locator('.guD li').nth(1).click();await pg.wait_for_timeout(700);chk(t+'tocar un paso brinca ahí y se enciende',await ev("document.querySelectorAll('.guD li')[1].classList.contains('on')&&document.querySelector('.guM video').currentTime>=CAMP.GUIA.avivar[1][1][0]-.2"))
                await pg.locator('.guM').click();await pg.wait_for_timeout(200);chk(t+'tocar el video lo pausa',await ev("document.querySelector('.guM video').paused"))
            await pg.locator('[data-a=guA][data-id2="1"]').click();await pg.wait_for_timeout(200);chk(t+'siguiente',await ev("document.querySelector('.guD h3').textContent")=='Blanco fijo')
            await pg.locator('[data-a=guX]').last.click();await pg.wait_for_timeout(200);chk(t+'cerrar',await ev("!document.querySelector('.guF')"))
            await ev("document.querySelector('[data-a=caT][data-id2=combos]').click();document.querySelector('[data-sc=ca] [data-a=guV]').click()");await pg.wait_for_timeout(200);await pg.locator('.guD [data-a=caP]').click();await pg.wait_for_timeout(200);chk(t+'PROBARLO desde el video arma el mazo',await ev("!document.querySelector('.guF')&&CAMP.ARN.cfg.pri.join()==='gasolina,fosforo'"))
            chk(t+'sin errores',not E,E[:3]);await c.close()
        await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
