# 14-dic: campaña beta v0.10 «peso de combate». Cada arma suena con su audio y trae su efecto; la capa de efectos queda limpia;
# los números no cambian (las reglas son las mismas); en turbo no corre nada; T.fx=0 deja los efectos de antes.
import asyncio,sys,re,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA=re.search(r'ARMA="""(.*?)"""',io.open(__file__.replace('t276_campana_peso_de_combate','t272_campana_sinergias_elites_zombis_cartas'),encoding='utf-8').read(),re.S).group(1)
# pelea armada en turbo y mostrada en pantalla, con el registro de sonidos encendido
VER="""window.ver=async(grupos,form,o)=>{await arma(grupos,form,o);gordo();CAMP.turbo=false;CAMP.pintar();window._sfxLog=[];await new Promise(r=>setTimeout(r,150));return true};
window.nfx=()=>document.querySelectorAll('#cFx > *').length;
window.clases=()=>[...new Set([...document.querySelectorAll('#cFx > *')].map(e=>e.className.split(' ')[0]))].sort().join(',');
window.mide=async(fn)=>{window._sfxLog=[];const t=performance.now();let pico=0,cl=new Set();const iv=setInterval(()=>{pico=Math.max(pico,nfx());document.querySelectorAll('#cFx > *').forEach(e=>cl.add(e.className.split(' ')[0]))},16);const r=await fn();const ms=Math.round(performance.now()-t);await new Promise(r=>setTimeout(r,1500));clearInterval(iv);return {r,ms,pico,cl:[...cl].sort().join(','),son:window._sfxLog.slice(),queda:nfx()}};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=844,height=390));pg=await ctx.new_page();errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(900);await pg.evaluate("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await pg.evaluate(ARMA);await pg.evaluate(VER);ev=pg.evaluate
        Z3="[['Caminante','Caminante','Caminante'],['Soldado infectado']]"
        sec='[Armas de un blanco]'
        await ev("ver(%s,{1:3,2:4,3:0,4:1,5:2},{sinBeng:1,cl:{1:'senalero',2:'tirador',3:'escopetero',4:'ametrallador',5:'zapador'}})"%Z3)
        casos=[(1,'arma-colt','Señalero: pistola',900),(2,'arma-springfield','Tirador: fusil de francotirador',1100),(3,'arma-escopeta','Escopetero: escopeta',1100),(5,'arma-hacha','Zapador: pala',1100)]
        tiempos={}
        for sid,son,nom,tope in casos:
            r=await ev("mide(async()=>{const z=zs()[0],h=z.hp;un(%d).usado=false;CAMP.C.mando=3;CAMP.C.muni=200;await CAMP.atacar(un(%d),z);return h-z.hp})"%(sid,sid))
            tiempos[nom]=r['ms']
            chk(son in r['son'] and r['r']>0 and r['queda']==0 and r['ms']<tope,f"{nom}: suena {son}, pega {r['r']}, {r['ms']} ms, capa limpia (pico {r['pico']} piezas: {r['cl']})")
        r=await ev("mide(async()=>{const g=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length)[0],h=g.map(z=>z.hp);un(3).usado=false;CAMP.C.mando=3;await CAMP.atacar(un(3),g[0],true);return g.map((z,i)=>h[i]-z.hp)})")
        chk('arma-escopeta' in r['son'] and sum(1 for x in r['r'] if x>0)==2 and r['queda']==0,f"Escopeta repartida: dos conos, pega a dos {r['r']}, {r['ms']} ms")
        sec='[Armas de área]'
        r=await ev("mide(async()=>{const g=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length)[0],h=g.map(z=>z.hp);un(4).usado=false;CAMP.C.mando=3;await CAMP.atacar(un(4),g[0]);return g.map((z,i)=>h[i]-z.hp)})")
        chk('arma-browning' in r['son'] and all(x>0 for x in r['r']) and r['queda']==0 and 'trz' in r['cl'] and r['ms']<1700,f"Ametrallador: ráfaga con casquillos, pega a los 3 {r['r']}, {r['ms']} ms ({r['cl']})")
        tiempos['Ametrallador']=r['ms']
        await ev("ver(%s,{1:0,2:1,3:2},{sinBeng:1,cl:{1:'granadero',2:'lanzallamas',3:'camillero'}})"%Z3)
        r=await ev("mide(async()=>{const g=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length)[0],h=g.map(z=>z.hp);CAMP.C.mando=3;await CAMP.atacar(un(1),g[0]);return g.map((z,i)=>h[i]-z.hp)})")
        chk('arma-granada' in r['son'] and all(x>0 for x in r['r']) and r['queda']==0 and 'gra' in r['cl'] and 'est' in r['cl'] and r['ms']<2100,f"Granadero: la granada vuela y revienta, pega a los 3 {r['r']}, {r['ms']} ms ({r['cl']})")
        tiempos['Granadero']=r['ms']
        r=await ev("mide(async()=>{const g=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length)[0],h=g.map(z=>z.hp);CAMP.C.mando=3;CAMP.C.muni=200;await CAMP.atacar(un(2),g[0]);return [g.map((z,i)=>h[i]-z.hp),g.every(z=>z.quema>0)]})")
        chk('arma-lanzallamas' in r['son'] and all(x>0 for x in r['r'][0]) and r['r'][1] and r['queda']==0 and r['ms']<2300,f"Lanzallamas: chorro que barre y los deja ardiendo {r['r']}, {r['ms']} ms")
        tiempos['Lanzallamas']=r['ms']
        sec='[Cartas del héroe]'
        for carta,son,marca in [('molotov','arma-molotov','mol'),('granada','arma-granada','gra')]:
            r=await ev("mide(async()=>{const g=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length)[0],h=g.map(z=>z.hp);CAMP.C.mando=3;CAMP.C.mano=['%s'];await CAMP.jugarCarta(0,{z:g[0]});return g.map((z,i)=>h[i]-z.hp)})"%carta)
            chk(son in r['son'] and all(x>0 for x in r['r']) and r['queda']==0 and marca in r['cl'],f"{carta}: suena {son}, pega a los 3 {r['r']}, {r['ms']} ms ({r['cl']})")
        for h,son in [('fusilero','arma-garand'),('medico','arma-colt'),('demoliciones','arma-escopeta'),('francotirador','arma-springfield')]:
            await ev("ver(%s,{1:0,2:1,3:2},{sinBeng:1,heroe:'%s'})"%(Z3,h))
            r=await ev("mide(async()=>{const z=zs()[0],hp=z.hp;CAMP.C.muni=200;CAMP.C.mano=['garand'];await CAMP.jugarCarta(0,{z});return hp-z.hp})")
            chk(son in r['son'] and r['r']>0 and r['queda']==0,f"arma de {h}: suena {son}, pega {r['r']}, {r['ms']} ms")
        sec='[Muerte y último golpe]'
        await ev("ver(%s,{1:0,2:1,3:2},{sinBeng:1,cl:{1:'tirador',2:'granadero',3:'lanzallamas'}})"%Z3)
        r=await ev("mide(async()=>{const z=zs()[0];z.hp=1;CAMP.C.mando=3;CAMP.C.muni=200;const n=zs().length;await CAMP.atacar(un(1),z);return [n-zs().length,document.querySelectorAll('#cFx > .ft').length]})")
        chk(r['r'][0]==1 and 'ft' in r['cl'] and r['queda']==0 and any(x.startswith('z-muere') or x=='muere' for x in r['son']),f"al morir, la ficha cae en la capa de efectos y suena su voz ({r['cl']}; {[x for x in r['son'] if 'muere' in x]})")
        r=await ev("mide(async()=>{CAMP.C.ola=CAMP.C.olas.length;zs().forEach(z=>z.hp=1);CAMP.C.mando=3;const g=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length)[0];await CAMP.atacar(un(2),g[0]);const q=zs();if(q.length){CAMP.C.mando=3;CAMP.C.muni=200;un(1).usado=false;await CAMP.atacar(un(1),q[0])}return CAMP.fase})")
        chk(r['r']!='pelea' and r['queda']==0,f"el último zombi cae y la pelea se gana; no queda nada colgado ({r['r']})")
        sec='[El zombi pega]'
        await ev("ver([['Caminante','Caminante']],{1:0,2:1,3:2},{sinBeng:1})")
        r=await ev("mide(async()=>{await CAMP.finRonda();return hp()[1]})")
        chk(r['r']==30 and 'caer' in r['son'] and 'zar' not in r['cl'] and r['queda']==0,f"un golpe que el blindaje para suena a golpe seco y no deja zarpazo ({r['cl']}; {sorted(set(r['son']))})")
        await ev("ver([['Caminante','Caminante']],{1:0,2:1,3:2},{sinBeng:1})")
        r=await ev("mide(async()=>{zs().forEach(z=>z.atq=5);const a=hp(),h=CAMP.P.salud;await CAMP.finRonda();const b=hp();return [Object.keys(a).filter(k=>a[k]!==b[k]).length,h-CAMP.P.salud]})")
        chk(r['r'][0]>=1 and 'zar' in r['cl'] and 'golpe' in r['son'] and any(x.startswith('z-ataque') or x=='zarpazo' for x in r['son']) and r['queda']==0,f"el zombi gruñe, deja el zarpazo y suena el golpe ({r['cl']}; {sorted(set(r['son']))})")
        await ev("ver([['Caminante','Caminante','Caminante','Caminante']],{1:0},{sinBeng:1,frena:1})")
        r=await ev("mide(async()=>{const h=CAMP.P.salud;await CAMP.finRonda();return h-CAMP.P.salud})")
        chk(r['r']>0 and 'pan' in r['cl'] and r['queda']==0,f"cuando te pegan a ti, la pantalla se enrojece por los bordes (−{r['r']}; {r['cl']})")
        await ev("ver([['Caminante','Caminante']],{1:0},{sinBeng:1,hp:1})")
        r=await ev("mide(async()=>{zs().forEach(z=>z.atq=5);const n=CAMP.C.mesa.filter(u=>u.s.hp>0).length;await CAMP.finRonda();return [n,CAMP.C?CAMP.C.mesa.filter(u=>u.s.hp>0).length:0,CAMP.P.stats.bajas]})")
        chk(r['r'][2]>=1 and 'ft' in r['cl'] and r['queda']==0,f"un soldado cae despacio en la capa de efectos y luego se limpia ({r['r']}; {r['cl']})")
        sec='[Sin efectos]'
        await ev("arma(%s,{1:0,2:1,3:2},{sinBeng:1,cl:{1:'tirador',2:'granadero',3:'escopetero'}})"%Z3)
        r=await ev("(async()=>{gordo();window._sfxLog=[];const g=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length)[0],o=[];let h=g[0].hp;await CAMP.atacar(un(1),g[0]);o.push(h-g[0].hp);h=g.map(z=>z.hp);CAMP.C.mando=3;await CAMP.atacar(un(2),g[0]);o.push(g.map((z,i)=>h[i]-z.hp).join(','));return [o,nfx(),window._sfxLog.length]})()")
        chk(r[1]==0 and r[2]==0 and r[0][0]>0,f"en turbo (bot y pruebas) no corre ningún efecto ni sonido y los números son los mismos {r[0]}")
        await ev("ver(%s,{1:0,2:1,3:2},{sinBeng:1,cl:{1:'tirador',2:'granadero',3:'escopetero'}})"%Z3);await ev("CAMP.T.fx=0")
        r=await ev("mide(async()=>{const g=CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length)[0];CAMP.C.mando=3;CAMP.C.muni=200;await CAMP.atacar(un(1),g[0]);CAMP.C.mando=3;await CAMP.atacar(un(2),g[0]);return 1})")
        chk(not any(x.startswith('arma-') for x in r['son']) and 'est' not in r['cl'] and 'fog' not in r['cl'] and r['queda']==0,f"con T.fx=0 quedan los efectos de antes ({r['cl']}; {sorted(set(r['son']))})")
        await ev("CAMP.T.fx=1")
        print('TIEMPOS ms:',tiempos);print('ERRORES JS:',errs);print(f'\n{ok} OK, {mal} MAL');await b.close()
asyncio.run(main())
