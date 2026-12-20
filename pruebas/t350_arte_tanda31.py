# t350 · v0.99.21 · ARTE DE RAÚL (tanda 31): 22 cartas de doctrina, 5 trampas y su reverso, 2 accesorios, 2 eventos de demonio, 5 parches de rango
# y la primera foto por rango (s-incendiario-h1 veterano y élite). Todo entra solo por nombre de archivo; aquí se revisa que de verdad se use.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:900])
DOC=['combustible','soplar','reguero','humonegro','zanja','fosforo','pedirfuego','doblecarga','crater','cargahueca','barrera','nadievio','paciencia','sombra','gracia','contragolpe','relevoguardia','atrincherarse','rematar','carguen','impetu','sincuartel']
TR=['tr_emb','tr_senuelo','tr_cuerda','tr_falsa','tr_bidon']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nom,vw,vh,q in (('compu',1280,720,'?nueva'),('celular',844,390,'?nueva&movil')):
            ctx=await b.new_context(viewport=dict(width=vw,height=vh))
            await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
            pg=await ctx.new_page();errs=[];falta=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
            pg.on('response',lambda r:falta.append(r.url.split('/')[-1]) if r.status==404 and any(k in r.url for k in ['c-'+x+'.' for x in DOC]+['c-'+x.replace('_','-')+'.' for x in TR]+['c-ac-espe','c-ac-carg','parche-','ev-detras','ev-toque','dorso-trampa','incendiario-h1-']) else None)
            ev=pg.evaluate
            await pg.goto('http://localhost:8766/index.html'+q,wait_until='domcontentloaded');await pg.wait_for_timeout(2500)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(600)
            await ev("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;CAMP.pintar()");await pg.wait_for_timeout(1500)
            r=await ev("""([D,TR])=>{const K=CAMP.CARTAS;return {doc:D.map(k=>[k,K[k]&&K[k].img]),tr:TR.map(k=>[k,K[k]&&K[k].img]),ac:['ac_espe','ac_carg','ac_mira'].map(k=>[k,K[k]&&K[k].img])}}""",[DOC,TR])
            chk(f'{nom} · CARTAS se puede leer',r is not None,r)
            if r:
                mal=[a for a,b in r['doc'] if b!='c-'+a+'.jpg'];chk(f'{nom} · las 22 doctrinas usan su arte propio',not mal,mal)
                mal=[a for a,b in r['tr'] if b!='c-'+a.replace('_','-')+'.jpg'];chk(f'{nom} · las 5 trampas usan su arte propio',not mal,mal)
                ac=dict(r['ac']);chk(f'{nom} · munición especial y cargador extra con su arte; la mira sigue prestada',ac['ac_espe']=='c-ac-espe.jpg' and ac['ac_carg']=='c-ac-carg.jpg' and ac['ac_mira']!='c-ac-mira.jpg',ac)
            r=await ev("getComputedStyle(document.documentElement).getPropertyValue('--trDorso')")
            chk(f'{nom} · el reverso de las trampas es dorso-trampa.jpg','dorso-trampa.jpg' in r,r)
            r=await ev("Object.keys(CAMP.PCH_IMG).filter(k=>k!=='ini').sort().join('')")
            chk(f'{nom} · cargan los 5 parches con imagen (B sigue dibujado)',r=='ACDES',r)
            await ev("CAMP.pintar()");await pg.wait_for_timeout(400)
            r=await ev("[...document.querySelectorAll('.pch.img')].length")
            chk(f'{nom} · en el búnker se ven parches con imagen',r>=1,r)
            r=await ev("(()=>{const E=CAMP.EV2;return {d:E.detras.img,t:E.toque.img,m:E.moneda.img}})()")
            esp='movil/ev-detras.jpg' if nom=='celular' else 'ev-detras.png'
            chk(f'{nom} · los eventos «El que camina detrás» y «El toque» usan su arte; «La moneda» sigue prestada',r and r['d']==esp and r['t']==esp.replace('detras','toque') and 'ev-moneda' not in r['m'],r)
            # foto por rango
            r=await ev("""(()=>{const s=CAMP.P.plantel.find(x=>!CAMP.esStaff(x));const o={};s.rt='ret/s-incendiario-h1.png';s.cl='incendiario';s.pel=3;
              for(const g of ['E','D','C','B','A','S']){s.rg=g;o[g]=CAMP.fotoS(s)}s.pel=0;s.rg='A';o.nuevo=CAMP.fotoS(s);s.pel=3;s.rt='ret/s-incendiario-h2.png';o.otro=CAMP.fotoS(s);return o})()""")
            base='ret/movil/s-incendiario-h1' if nom=='celular' else 'ret/s-incendiario-h1';ext='.jpg' if nom=='celular' else '.png'
            chk(f'{nom} · E y D: su retrato de siempre',r['E']==base+ext and r['D']==base+ext,r)
            chk(f'{nom} · C y B: el veterano',r['C']==base+'-v'+ext and r['B']==base+'-v'+ext,r)
            chk(f'{nom} · A y S: el élite',r['A']==base+'-e'+ext and r['S']==base+'-e'+ext,r)
            chk(f'{nom} · si su rango aún no se ve, la foto no lo delata',r['nuevo']==base+ext,r)
            chk(f'{nom} · un retrato sin fotos por rango se queda igual',r['otro'].endswith('s-incendiario-h2'+ext),r)
            r=await ev("""(async()=>{const P=CAMP.P,s=P.plantel.find(x=>!CAMP.esStaff(x));s.rt='ret/s-incendiario-h1.png';s.cl='incendiario';s.pel=3;s.rg='S';CAMP.pintar();await new Promise(r=>setTimeout(r,300));
               const e=[...document.querySelectorAll('.ft.u')].find(x=>(x.style.backgroundImage||'').includes('s-incendiario-h1-e'));if(!e)return null;const u=(e.style.backgroundImage.match(/url\\("?([^")]+)/)||[])[1];
               const ok=await new Promise(res=>{const i=new Image();i.onload=()=>res([i.naturalWidth,i.naturalHeight]);i.onerror=()=>res(0);i.src=u});return ok})()""")
            chk(f'{nom} · la ficha del búnker enseña la foto de élite y el archivo carga',bool(r) and r[0]>=1000,r)
            # cada archivo nuevo carga (tamaño real)
            fs=[f'c-{k}.jpg' for k in DOC]+[f"c-{k.replace('_','-')}.jpg" for k in TR]+['c-ac-espe.jpg','c-ac-carg.jpg','dorso-trampa.jpg']+[f'parche-{k}.png' for k in 'edcas']+(['movil/ev-detras.jpg','movil/ev-toque.jpg','ret/movil/s-incendiario-h1-v.jpg','ret/movil/s-incendiario-h1-e.jpg'] if nom=='celular' else ['ev-detras.png','ev-toque.png','ret/s-incendiario-h1-v.png','ret/s-incendiario-h1-e.png'])
            r=await ev("""async fs=>{const o={};await Promise.all(fs.map(f=>new Promise(res=>{const i=new Image();i.onload=()=>{o[f]=[i.naturalWidth,i.naturalHeight];res()};i.onerror=()=>{o[f]=0;res()};i.src=f})));return o}""",fs)
            mal=[f for f,v in r.items() if not v];chk(f'{nom} · los {len(fs)} archivos nuevos cargan',not mal,mal)
            chk(f'{nom} · sin errores JS ni archivos faltantes de esta tanda',not errs and not [x for x in falta if 'parche-b' not in x],(errs[:3],falta[:6]))
            await ctx.close()
        # con ?prueba: nada de foto por rango
        ctx=await b.new_context(viewport=dict(width=1280,height=720));pg=await ctx.new_page();ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba&nueva',wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
        await ev("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva()")
        r=await ev("""(()=>{const s=CAMP.P.plantel.find(x=>!CAMP.esStaff(x));s.rt='ret/s-incendiario-h1.png';s.cl='incendiario';s.pel=3;s.rg='S';return [CAMP.T.fotoRg,CAMP.fotoS(s)]})()""")
        chk('con ?prueba la foto por rango está apagada',not r[0] and r[1]=='ret/s-incendiario-h1.png',r)
        print(len(OK),'OK,',len(MAL),'MAL')
        await b.close()
asyncio.run(main())
