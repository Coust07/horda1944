# 15-dic: el abanico de la escopeta. Al apuntar se ve a quién le pega, como el círculo de la granada y el molotov.
# Regla del juego original (modoEsc uno/dos): todo a tu objetivo, o la mitad hacia arriba a tu objetivo y la mitad a otro.
import asyncio,sys,re,io,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
aqui=lambda n:io.open(__file__.replace('t281_campana_abanico_escopeta',n),encoding='utf-8').read()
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
        sec='[A uno]';f,zs,ids=await monta()
        r=await lleva(f,zs[1]['cx'],zs[1]['cy'])
        chk(r[0] and r[2]==['−6',None] and r[4] and not r[5] and r[3]==[] and re.search(r'6 (A UNO|TO ONE)',r[1]) and re.search(r'3 (Y|AND) 3',r[1]),'apuntando al centro de un zombi: un cono, «−6» y la placa «6 A UNO», con la pista de que a un lado son 3 y 3 '+json.dumps(r,ensure_ascii=False))
        sec='[Repartido]'
        r=await lleva(f,zs[1]['x']+zs[1]['w']*.88,zs[1]['cy'])
        chk(r[0] and r[2]==['−3','−3'] and r[4] and r[5] and r[3]==[ids[2]] and re.search(r'^3 (Y|AND) 3',r[1]),'cargado hacia el vecino de la derecha: dos conos, «−3» y «−3», y el vecino queda marcado '+json.dumps(r,ensure_ascii=False))
        r=await lleva(f,zs[1]['x']+zs[1]['w']*.12,zs[1]['cy'])
        chk(r[2]==['−3','−3'] and r[3]==[ids[0]],'cargado hacia la izquierda, reparte con el de la izquierda '+json.dumps(r[2:4],ensure_ascii=False))
        r=await lleva(f,zs[1]['x']+zs[1]['w']+(zs[2]['x']-zs[1]['x']-zs[1]['w'])*.4,zs[1]['cy'])
        chk(r[2]==['−3','−3'] and r[3]==[ids[2]],'en el hueco entre dos fichas también reparte entre esos dos '+json.dumps(r[2:4],ensure_ascii=False))
        r=await lleva(f,zs[0]['x']+zs[0]['w']*.1,zs[0]['cy'])
        chk(r[2]==['−6',None],'en la orilla sin vecino de ese lado, todo a uno '+json.dumps(r[2],ensure_ascii=False))
        r=await ev("(async()=>{const g=CAMP.C.grupos[0],z=g[0];return zf(z)})()");r=await lleva(f,r['x']+r['w']*.9,r['cy'])
        chk(r[2]==['−6',None] and not re.search(r'◂',r[1]),'un zombi solo en su agrupación: un cono y sin pista de repartir '+json.dumps(r[1:3],ensure_ascii=False))
        sec='[Dispara lo que se ve]';f,zs,ids=await monta()
        h0=await ev("CAMP.C.grupos[1].map(z=>z.hp)");await lleva(f,zs[1]['x']+zs[1]['w']*.88,zs[1]['cy'],True);await pg.wait_for_timeout(1500)
        r=await ev("[CAMP.C.grupos[1].map(z=>z.hp),CAMP.C.muni,CAMP.C.mesa.find(u=>u.s.id===3).usado]")
        chk(r[0]==[h0[0],h0[1]-3,h0[2]-3] and r[1]==190 and r[2],'al soltar repartido: 3 al apuntado y 3 al vecino, nada al tercero; gasta 10 '+str([h0,r]))
        f,zs,ids=await monta();h0=await ev("CAMP.C.grupos[1].map(z=>z.hp)");await lleva(f,zs[1]['cx'],zs[1]['cy'],True);await pg.wait_for_timeout(1500)
        r=await ev("CAMP.C.grupos[1].map(z=>z.hp)");chk(r==[h0[0],h0[1]-6,h0[2]],'al soltar en el centro: los 6 al apuntado '+str([h0,r]))
        await ev("listo([],{%s,turbo:true})"%G)
        r=await ev("(async()=>{const P=CAMP.P,C=CAMP.C,u=un(3);u.s.rg='C';const g=C.grupos[1],h=g.map(z=>z.hp);await CAMP.atacar(u,g[0],{otro:g[2]});return [h,g.map(z=>z.hp)]})()")
        chk(r[1]==[r[0][0]-4,r[0][1],r[0][2]-3],'con daño impar (7): la mitad hacia arriba para el apuntado (4) y la otra al elegido (3), como en el juego original '+str(r))
        await ev("listo([],{%s,turbo:true})"%G)
        r=await ev("(async()=>{const P=CAMP.P,C=CAMP.C,u=un(3);u.s.rg='D';const g=C.grupos[1];g[0].hp=30;g[1].hp=9;g[2].hp=20;const h=g.map(z=>z.hp);await CAMP.atacar(u,g[0],true);return [h,g.map(z=>z.hp)]})()")
        chk(r[1]==[30,6,17],'tocar el letrero de la agrupación sigue repartiendo entre los dos más débiles '+str(r))
        sec='[Otras armas]';await ev("listo([],{%s})"%G);await pg.mouse.move(5,5);await pg.wait_for_timeout(500)
        f1=await ev("ficha(1)");z=await ev("zf(CAMP.C.grupos[1][1])");r=await lleva(f1,z['x']+z['w']*.9,z['cy'])
        chk(not r[0] and r[3]==[],'la pistola del Señalero no saca abanico '+str(r[0]))
        sec='[M1897 de Muro]';await ev("listo(['garand','mun10'],{heroe:'demoliciones',%s})"%G);await ev("(()=>{const g=CAMP.C.grupos[1];g[0].hp=40;g[1].hp=50;g[2].hp=20;CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(500)
        ids=await ev("CAMP.C.grupos[1].map(z=>z.id)");zs=await ev("CAMP.C.grupos[1].map(z=>zf(z))");c=await ev("carta('garand')");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('garand')")
        r=await lleva(c,zs[0]['cx'],zs[0]['cy'],True,10);await pg.wait_for_timeout(1500)
        r2=await ev("CAMP.C.grupos[1].map(z=>z.hp)")
        chk(r[0] and r[2]==['−3','−2'] and r[3]==[ids[2]] and re.search(r'3 \+ 2',r[1]) and r2==[37,50,18],'la escopeta de Muro enseña 3 al apuntado y 2 al más débil de su agrupación, y eso es lo que pega '+json.dumps([r[1:4],r2],ensure_ascii=False))
        sec='[Texto]';r=await ev("[/Apunta entre dos/.test(CAMP.CL.escopetero.x[0]),/letrero/.test(CAMP.CL.escopetero.x[0])]");chk(r==[True,False],'la ficha del Escopetero explica cómo repartir '+str(r))
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
