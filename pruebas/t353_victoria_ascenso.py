# 20-dic (v0.99.27): Victoria con ascenso como la maqueta de Raúl. Retrato + placa, dos cartas de pasiva con su ilustración
# (pas-<clave>.jpg), elegir marca la carta y CONFIRMAR PASIVA la guarda; todo va en un escenario que se escala junto.
import asyncio
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
PREP="""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await (async()=>{const P=CAMP.P,C=CAMP.C,hp0={},ord=C.orden.map(id=>P.plantel.find(s=>s.id===id)).filter(s=>s&&!s.caido&&s.hp>0);ord.forEach(s=>hp0[s.id]=s.hp);C.mesa=ord.map(s=>({s,cl:s.cl,pos:C.form[s.id],grave:0}));C.cola=[];await CAMP.ddFin({fin:'gana',ronda:3,bajas:0,u:[{sid:'h',n:'h',hp:P.salud,max:P.saludMax,muerto:0,rev:0,bj:[0,0,0]}].concat(ord.map(s=>({sid:s.id,n:s.nom,hp:s.hp,max:s.hpMax,muerto:0,rev:0,bj:[0,0,0]}))),z:[]},hp0)})();CAMP.turbo=false;const R=P.premio;R.rec3=null;R.recluta=null;R.recOk=1;R.botin=null;R.elige3=null;
 const s=P.plantel.find(x=>x.cl==='senalero');s.pas=null;P.asc=[s.id];CAMP.pintar();return s.id})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nom,vw,vh in (('compu',1276,677),('cel',844,390)):
            pg=await b.new_page(viewport=dict(width=vw,height=vh));errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
            await pg.goto('http://localhost:8766/index.html');await pg.wait_for_timeout(1500)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
            sid=await ev(PREP);await pg.wait_for_timeout(1200)
            r=await ev("""(()=>{const st=document.querySelector('#camp .ascSt'),r=st&&st.getBoundingClientRect(),cs=[...document.querySelectorAll('#camp button.ascC')];
              return {st:!!st,dentro:r?r.left>=0&&r.right<=innerWidth+1&&r.bottom<=innerHeight+1:false,n:cs.length,img:cs.map(c=>getComputedStyle(c.querySelector('.ascIl')).backgroundImage),
              conf:document.querySelector('#camp button.ascConf').disabled,nom:(document.querySelector('#camp .ascNom b')||{}).textContent,tit:(document.querySelector('#camp .ascTit h2')||{}).textContent}})()""")
            chk(r['st'] and r['dentro'],f'[{nom}] todo cabe en un solo bloque dentro de la pantalla {r["dentro"]}')
            chk(r['n']==2 and 'pas-humo.jpg' in r['img'][0] and 'pas-marcar.jpg' in r['img'][1],f'[{nom}] dos cartas con sus ilustraciones pas-humo y pas-marcar')
            chk(r['conf'] and r['nom']=='Thomas Miller' and r['tit'] in ('VICTORIA','VICTORY'),f'[{nom}] el botón de confirmar empieza apagado; placa y título {r["nom"]} {r["tit"]}')
            await pg.click('#camp button.ascC[data-i="1"]');await pg.wait_for_timeout(400)
            r=await ev("[document.querySelector('#camp button.ascC[data-i=\"1\"]').classList.contains('on'),document.querySelector('#camp button.ascConf').disabled,CAMP.P.plantel.find(x=>x.cl==='senalero').pas]")
            chk(r[0] and not r[1] and r[2] is None,f'[{nom}] tocar una carta solo la marca (todavía no la guarda) {r}')
            await pg.click('#camp button.ascConf');await pg.wait_for_timeout(500)
            r=await ev("[CAMP.P.plantel.find(x=>x.cl==='senalero').pas,(CAMP.P.asc||[]).length,!!document.querySelector('#camp .ascSt')]")
            chk(r==['marcar',0,False],f'[{nom}] confirmar guarda la pasiva y sigue {r}')
            chk(not errs,f'[{nom}] sin errores de JavaScript {errs[:2]}');await pg.close()
        await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
