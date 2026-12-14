# 14-dic: reacciones del combate nuevo — explosión, fuego, bala y la prueba de percepción del perro
import asyncio
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
PREP="""(async(nombres)=>{CAMP.turbo=true;CAMP.T.puesto=0;CAMP.nueva();CAMP.salir();const P=CAMP.P;await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C;
 C.olas=[[nombres.map(n=>CAMP.zom(n,false))],[]];C.grupos=C.olas[0];C.todos=nombres;C.orden=[4,2,1,3,5];await CAMP.empezar();C.muni=200;return true})"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800)
        # granadero (id 4 no existe en el pelotón inicial): se arma uno a mano
        gran="CAMP.C.mesa[0].cl='granadero';CAMP.C.mesa[0].gran=2;CAMP.C.mesa[0].usado=false;CAMP.C.mando=3;"
        await pg.evaluate(PREP+"(['Portador','Caminante'])")
        r=await pg.evaluate("(async()=>{"+gran+"const z=CAMP.vivos().find(z=>z.n==='Portador');z.hp=3;await CAMP.atacar(CAMP.C.mesa[0],z);return [CAMP.vivos().map(z=>z.n+':'+z.hp),CAMP.P.reac['Portador']]})()")
        chk(r[0].count('Caminante:5')==2 and r[1]==1,'Portador muerto por explosión suelta 2 Caminantes '+str(r[0]))
        await pg.evaluate(PREP+"(['Portador','Caminante'])")
        r=await pg.evaluate("(async()=>{const z=CAMP.vivos().find(z=>z.n==='Portador');z.hp=1;await CAMP.golpe(z,4,'bala');return CAMP.vivos().map(z=>z.n)})()")
        chk(r==['Caminante'],'Portador muerto a balazos no suelta nada '+str(r))
        await pg.evaluate(PREP+"(['Tanquista infectado'])")
        r=await pg.evaluate("(async()=>{const z=CAMP.vivos()[0],m=z.max,a=z.atq;z.hp=1;await CAMP.golpe(z,2,'fuego');const v=[z.hp>m,z.atq===a+1];z.hp=1;await CAMP.golpe(z,2,'fuego');return [...v,CAMP.C?CAMP.vivos().length:0]})()")
        chk(r[0] and r[1],'Tanquista muerto por fuego se levanta con más salud y +1 de ataque');chk(r[2]==0,'el Tanquista solo se levanta una vez')
        await pg.evaluate(PREP+"(['Artillero blindado','Caminante'])")
        r=await pg.evaluate("(async()=>{const z=CAMP.vivos().find(z=>z.n==='Artillero blindado'),h=z.hp;await CAMP.golpe(z,4,'bala');const a=h-z.hp;await CAMP.golpe(z,4,'expl');return [a,h-a-z.hp]})()")
        chk(r==[2,4],'al Artillero las balas le hacen 2 menos y la explosión completa '+str(r))
        # el perro: con dado alto descubre al tirador, con dado bajo no
        for dado,esp in ((0.99,False),(0.0,True)):
            await pg.evaluate(PREP+"(['Perro infectado'])")
            r=await pg.evaluate("(async(d)=>{const C=CAMP.C,t=C.mesa.find(u=>u.cl==='tirador')||C.mesa[1];t.cl='tirador';t.oculto=true;const R=Math.random;Math.random=()=>d;try{await CAMP.finRonda()}finally{Math.random=R}return t.oculto})",dado)
            chk(r==esp,f'perro con dado {"alto" if dado>.5 else "bajo"}: el tirador queda {"oculto" if esp else "descubierto"}')
        # bengala: el Rezagado no va, la Corneta llama refuerzo
        await pg.evaluate("""(async()=>{CAMP.turbo=true;CAMP.T.puesto=0;CAMP.nueva();CAMP.salir();const P=CAMP.P;await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C;
          C.olas=[[['Rezagado','Corneta','Caminante'].map(n=>CAMP.zom(n,false))],[]];C.grupos=C.olas[0];C.todos=[];await CAMP.empezar()})()""")
        r=await pg.evaluate("[CAMP.C.grupos.map(g=>g.map(z=>z.n+(z.prov?'*':''))),CAMP.C.mesa[0].cl]")
        chk(r[0][0]==['Rezagado'] and sorted(r[0][1])==sorted(['Corneta*','Caminante*','Caminante']),'bengala: el Rezagado se queda, la Corneta llama un refuerzo '+str(r[0]))
        # el orden de entrada decide a quién le pegan
        r=await pg.evaluate("(async()=>{const C=CAMP.C;C.grupos.flat().forEach(z=>z.prov=0);const f=C.mesa[0],h0=f.s.hp,h1=C.mesa[1].s.hp;f.fijo=0;f.cl='escopetero';await CAMP.finRonda();return [h0-f.s.hp>0,h1-C.mesa[1].s.hp]})()")
        chk(r[0],'sin nadie al frente, los zombis le pegan a la retaguardia')
        chk(not errs,'sin errores '+str(errs[:3]))
        await b.close()
    print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
