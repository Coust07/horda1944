# t471 · v0.99.202 · LOS NOMBRES LARGOS YA CABEN. Raúl, 29-dic 01:43: «y después arregla lo de los nombres largos».
#   Antes «Experimento fugado» salía «Experimen…», «Portaescudos» «Portaescu…» y «La Comadrona» «La Comadr…», en su carta y en la fila de turnos.
#   1) el nombre de CADA enemigo del juego cabe completo en su carta, también cuando hay varios iguales y llevan número; el que no cabe se encoge, y si ni así se lee bien va en dos renglones;
#   2) en la fila de turnos va su nombre corto y también cabe, aunque la pelea esté llena; ningún nombre corto se confunde con el de otro enemigo;
#   3) en la lista de «Probar enemigos» caben todos; 4) el nombre no mueve la barra de vida ni las habilidades de su carta; 5) los que ya cabían quedan igual de grandes.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,sys,re,os
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
JUEGO=os.environ.get('JUEGO',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900],flush=True)
MIDE="""([L,num])=>{const D=DADOS.D;D.z.forEach((z,i)=>{const n=L[i%L.length];z.nom=n+(num?' '+(i+2):'')});DADOS.pinta();const out=[];
 D.z.slice(0,L.length).forEach((z,i)=>{const c=document.querySelector(`.ddC.z[data-id="${z.id}"]`),pi=c.querySelector('.pi').getBoundingClientRect(),b=c.querySelector('.pi b'),q=b.querySelector('.nw'),R=document.createRange();R.selectNodeContents(b);const r=R.getBoundingClientRect(),g=c.querySelector('.pg').getBoundingClientRect(),h=c.querySelector('.hb').getBoundingClientRect(),cr=c.getBoundingClientRect();
  const t=[...document.querySelectorAll('.tn')].find(e=>e.dataset.id2===String(z.id)),tq=t.querySelector('.nw'),tr=tq.getBoundingClientRect(),ti=t.getBoundingClientRect();
  out.push({n:z.nom,tx:b.textContent,izq:r.left-pi.left,der:pi.right-r.right,dos:!!b.querySelector('.dos'),px:parseFloat(getComputedStyle(q||b).fontSize),k:cr.width/7,corta:b.scrollWidth>b.clientWidth+1&&!b.querySelector('.dos'),pg:(g.top-cr.top)/cr.height,hb:(h.top-cr.top)/cr.height,pisa:r.bottom-g.top,
   ft:tq.textContent,fi:tr.left-ti.left,fd:ti.right-tr.right,fp:parseFloat(getComputedStyle(tq).fontSize)})});return out}"""
async def main():
    s=open(JUEGO+'/campana.js',encoding='utf8').read();chk('la versión es la 0.99.202 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=202)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for vp,nom in ((dict(width=1280,height=720),'pantalla'),(dict(width=844,height=390),'celular')):
            c=await b.new_context(viewport=vp);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
            await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
            await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1700)
            N=await g.evaluate("DD_Z.map(z=>z.n)");J=await g.evaluate("DD_Z.filter(z=>z.jefe).map(z=>z.n)")
            await g.evaluate("([L])=>{document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=L;DADOS.pinta();DADOS.modo(1)}",[['Caminante','Soldado infectado','Corredor','Bruto']]);await g.wait_for_timeout(400)
            r=await g.evaluate("()=>[...document.querySelectorAll('.ddG')].map(e=>{const u=e.querySelector('u'),q=u.querySelector('.nw'),a=q.getBoundingClientRect(),b=e.getBoundingClientRect();return [q.textContent,(a.left-b.left)/b.width,(b.right-a.right)/b.width,parseFloat(getComputedStyle(q).fontSize)]})")
            chk(f'{nom}: en «Probar enemigos» caben los {len(r)} nombres, con su orilla',len(r)>=60 and all(x[1]>.07 and x[2]>.07 for x in r),[x for x in r if not(x[1]>.07 and x[2]>.07)])
            await g.click('[data-dd=arma]');await g.wait_for_timeout(300);await g.click('[data-dd=va]')
            for _ in range(600):
                await g.wait_for_timeout(50)
                if await g.evaluate("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0&&!document.querySelector('.ddPy')&&!!document.querySelector('.tn')"):break
            await g.wait_for_timeout(400);nz=await g.evaluate("DADOS.D.z.length");R=[];base=(await g.evaluate(MIDE,[['Soldado infectado']*nz,0]))[0]
            for num in (0,1):
                for i in range(0,len(N),nz):
                    L=N[i:i+nz]
                    for x in await g.evaluate(MIDE,[L,num]):x['num']=num;R.append(x)
            chk(f'{nom}: los {len(N)} nombres caben completos en su carta, también con número',len(R)==2*len(N) and all(x['izq']>1 and x['der']>1 and not x['corta'] and re.sub(' infectad[oa]','',x['n']).replace(' ','')==x['tx'].replace(' ','') for x in R),[x for x in R if not(x['izq']>1 and x['der']>1 and not x['corta'])][:4])
            chk(f'{nom}: ninguno queda de menos de la mitad de su tamaño',min(x['px']/x['k'] for x in R)>.5*base['px']/base['k'],sorted((round(x['px']/x['k'],2),x['n']) for x in R)[:4])
            chk(f'{nom}: la barra de vida y las habilidades no se mueven de su lugar',all(abs(x['pg']-base['pg'])<.012 and abs(x['hb']-base['hb'])<.012 for x in R),[(x['n'],round(x['pg']-base['pg'],3),round(x['hb']-base['hb'],3)) for x in R if abs(x['pg']-base['pg'])>=.012 or abs(x['hb']-base['hb'])>=.012][:5])
            chk(f'{nom}: los que ya cabían siguen del mismo tamaño',all(abs(x['px']/x['k']-base['px']/base['k'])<.02 for x in R if x['n'] in('Caminante','Soldado infectado','Bruto','El Payaso','Enfermera infectada')),0)
            D2={x['tx'] for x in R if x['dos']};chk(f'{nom}: en dos renglones van solo los que lo necesitan, y nunca se queda solo un «El» o «La»',D2 and all(len(t.split())>1 and not t.startswith(('El ','La ','Los ')) for t in D2),D2)
            chk(f'{nom}: en la fila de turnos caben todos los nombres cortos y se alcanzan a leer',all(x['fi']>-1 and x['fd']>-1 and x['fp']>=(7 if nom=='pantalla' else 4.4) for x in R),[(x['ft'],round(x['fi'],1),round(x['fd'],1),x['fp']) for x in R if not(x['fi']>-1 and x['fd']>-1 and x['fp']>=(7 if nom=='pantalla' else 4.4))][:6])
            C={}
            for x in R:
                if not x['num']:C.setdefault(x['ft'],[]).append(x['n'])
            chk(f'{nom}: ningún nombre corto se confunde con el de otro',all(len(v)==1 for v in C.values()),{k:v for k,v in C.items() if len(v)>1})
            chk(f'{nom}: sin errores de página',not E,E);await c.close()
        await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal');sys.exit(1 if MAL else 0)
asyncio.run(main())
