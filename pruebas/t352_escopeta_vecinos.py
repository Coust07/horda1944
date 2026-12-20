# 20-dic (v0.99.26): la escopeta. Raúl: «a veces cuando apunto así no agarra a los 2, nomás a uno».
# La vista previa y el disparo tienen que decidir igual: no ofrece repartir con un vecino al que no llega, y avisa si el de al lado es de otra agrupación.
import asyncio,sys,re,io,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
aqui=lambda n:io.open(__file__.replace('t352_escopeta_vecinos',n),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
G="g:[['Caminante'],['Enfermera infectada','Caminante','Portador'],['Aullador','Caminante']],form:{1:0,3:1,5:2,2:3,4:4}"
LEE="[document.querySelector('#cFlecha').classList.contains('modo-esc'),document.querySelector('#cAban .tt text').textContent,[...document.querySelectorAll('#cAban .tg')].map(t=>t.style.display==='none'?null:t.querySelector('text').textContent),[...document.querySelectorAll('#camp .ft.afectado')].map(e=>e.dataset.id),!!document.querySelector('#cAban path.w1').getAttribute('d'),!!document.querySelector('#cAban path.w2').getAttribute('d')]"
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=1141,height=898));errs=[];ev=pg.evaluate
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(UT)
        async def lleva(o,x,y,suelta=False,pasos=8):
            await pg.mouse.move(o['cx'],o['cy']);await pg.mouse.down()
            for i in range(1,pasos+1):await pg.mouse.move(o['cx']+(x-o['cx'])*i/pasos,o['cy']+(y-o['cy'])*i/pasos)
            await pg.wait_for_timeout(250);r=await ev(LEE)
            if suelta:await pg.mouse.up()
            else:
                await pg.mouse.move(30,880);await pg.mouse.up()
            await pg.wait_for_timeout(250);return r
        async def monta(extra=''):
            await ev("listo([],{%s%s})"%(G,extra));await ev("(()=>{const P=CAMP.P;P.plantel.find(s=>s.id===3).rg='D';CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(500)
            return await ev("ficha(3)"),await ev("CAMP.C.grupos[1].map(z=>zf(z))"),await ev("CAMP.C.grupos[1].map(z=>z.id)")
        sec='[No llega al otro]';f,zs,ids=await monta()
        await ev("(()=>{CAMP.C.grupos[1][2].ocu=1;CAMP.pintar()})()");await pg.wait_for_timeout(300)
        zs=await ev("CAMP.C.grupos[1].map(z=>zf(z))")
        h0=await ev("CAMP.C.grupos[1].map(z=>z.hp)")
        r=await lleva(f,zs[1]['x']+zs[1]['w']*.88,zs[1]['cy'])
        chk(r[2]==['−6',None] and re.search(r'NO LLEGA|CAN.T REACH',r[1]),'el vecino oculto: la vista previa dice 6 a uno y que no llega al otro '+json.dumps(r[1:3],ensure_ascii=False))
        await lleva(f,zs[1]['x']+zs[1]['w']*.88,zs[1]['cy'],True);await pg.wait_for_timeout(1500)
        r=await ev("CAMP.C.grupos[1].map(z=>z.hp)")
        chk(r==[h0[0],h0[1]-6,h0[2]],'y al soltar pega lo mismo que enseñó: 6 al apuntado, nada al oculto '+str([h0,r]))
        sec='[Otra agrupación]';f,zs,ids=await monta()
        r=await lleva(f,zs[2]['x']+zs[2]['w']*.9,zs[2]['cy'])
        chk(r[2]==['−6',None] and re.search(r'OTRA AGRUPACI|OTHER CLUSTER',r[1]),'en la orilla, con el vecino de otra agrupación: 6 a uno y la placa lo dice '+json.dumps(r[1:3],ensure_ascii=False))
        r=await lleva(f,zs[1]['x']+zs[1]['w']*.88,zs[1]['cy'])
        chk(r[2]==['−3','−3'],'dentro de la misma agrupación sigue repartiendo 3 y 3 '+json.dumps(r[2],ensure_ascii=False))
        print(ok,'OK,',mal,'MAL',errs[:3]);await b.close()
asyncio.run(main())
