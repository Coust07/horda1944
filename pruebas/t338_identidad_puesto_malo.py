# t338 · v0.99.8 · en la base nueva vuelven carácter, fatiga, puesto preferido y química; y el PUESTO MALO (1 favorito, neutrales, 1 malo).
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:500])
PREP="""(async()=>{CAMP.T.elige5=0;CAMP.T.menor=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;C.mando=3;C.muni=100;
 for(let q=0;q<6&&C.cola.length;q++)await CAMP.entra(C.cola.shift());CAMP.vivos().forEach(x=>{x.n='Caminante';x.hp=x.max=40;x.blin=0;x.fondo=0;x.alto=0});return CAMP.enPie().length})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url);await pg.wait_for_timeout(1500)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
        # --- sin ?prueba, la base nueva trae la identidad prendida y la administración apagada
        await abre('http://localhost:8766/index.html')
        r=await ev("({c:CAMP.T.caracter,f:CAMP.T.fatiga,g:CAMP.T.gusto,q:CAMP.T.quim,gm:CAMP.T.gustoMal,con:CAMP.T.contrato,rel:CAMP.T.reloj,cu:CAMP.T.cuartel,ob:CAMP.T.obst})")
        chk('base nueva: carácter, fatiga, puesto y química prendidos',all([r['c'],r['f'],r['g'],r['q'],r['gm']]),r)
        chk('base nueva: paga, reloj y obstáculos siguen apagados; el cuartel volvió en v0.99.14',not any([r['con'],r['rel'],r['ob']]) and r['cu']==1,r)
        await abre('http://localhost:8766/index.html?vieja')
        r=await ev("({c:CAMP.T.caracter,f:CAMP.T.fatiga,g:CAMP.T.gusto,con:CAMP.T.contrato})")
        chk('base anterior: todo como estaba',all([r['c'],r['f'],r['g'],r['con']]),r)
        # --- reparto del puesto malo por clase
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("""(()=>{CAMP.turbo=true;CAMP.nueva();const o={todo:[],frente:[],atras:[]};for(let i=0;i<120;i++){const a=CAMP.sold('A'+i,'tirador','D'),b=CAMP.sold('B'+i,'escopetero','D'),c=CAMP.sold('C'+i,'mortero','D');o.todo.push([a.gp,a.gm]);o.frente.push([b.gp,b.gm]);o.atras.push([c.gp,c.gm])}return o})()""")
        chk('5 puestos: favorito y malo distintos, los dos entre 0 y 4',all(g is not None and m is not None and g!=m and 0<=m<=4 for g,m in r['todo']) and len(set(m for g,m in r['todo']))>=4,r['todo'][:6])
        chk('solo frente: favorito y malo en 0..2 y distintos',all(g in (0,1,2) and m in (0,1,2) and g!=m for g,m in r['frente']),r['frente'][:6])
        chk('solo atrás: favorito en 3 o 4 y sin puesto malo',all(g in (3,4) and m is None for g,m in r['atras']),r['atras'][:6])
        # --- efecto en la pelea: −1 de daño en el malo, +1 en el favorito, 0 en neutral
        n=await ev(PREP)
        r=await ev("""(()=>{CAMP.T.gusto=1;CAMP.T.gustoMal=1;const C=CAMP.C,u=CAMP.enPie().find(x=>x.cl==='tirador')||CAMP.enPie()[0];const s=u.s;s.gp=4;s.gm=3;const p0=u.pos;
          u.pos=3;const mal=CAMP.gustoD(u),on=CAMP.malOn(u),dMal=CAMP.danoVer(u).d;s.gp=3;s.gm=1;const fav=CAMP.gustoD(u),dFav=CAMP.danoVer(u).d;s.gp=4;s.gm=1;const neu=CAMP.gustoD(u),dNeu=CAMP.danoVer(u).d;u.pos=p0;return {cl:u.cl,mal,on,fav,neu,dMal,dFav,dNeu}})()""")
        chk('daño: −1 en el puesto malo, +1 en el favorito, 0 en neutral',r['mal']==-1 and r['on'] and r['fav']==1 and r['neu']==0,r)
        chk('el número de la carta lo refleja (mismo puesto, cambia solo el gusto)',r['dFav']-r['dNeu']==1 and r['dNeu']-r['dMal']==1,r)
        # --- apoyo: menos vida mientras siga en su puesto malo, y la recupera al salir de él
        r=await ev("""(()=>{const u=CAMP.enPie().find(x=>['zapador','camillero','senalero'].includes(x.cl));if(!u)return {skip:1};const s=u.s;CAMP.gxLimpia&&CAMP.gxLimpia();delete s.gx;u.gV=0;s.hp=s.hpMax;const m0=s.hpMax;s.gp=0;s.gm=2;u.pos=2;CAMP.gustoPos(u);const m1=s.hpMax,h1=s.hp;u.pos=1;CAMP.gustoPos(u);const m2=s.hpMax;return {m0,m1,h1,m2}})()""")
        if not r.get('skip'): chk('apoyo: 2 menos de vida en su puesto malo y la recupera al moverse',r['m1']==r['m0']-2 and r['h1']==r['m1'] and r['m2']==r['m0'],r)
        # --- la ficha lo enseña
        r=await ev("""(()=>{const s=CAMP.sold('Zeta','tirador','D');s.gp=4;s.gm=1;const h=CAMP.gpTag(s,1),h2=CAMP.gpTag(s,0);return {rojo:(h.match(/class="[^"]*\\bm\\b/g)||[]).length,mal:/gp mal/.test(h),neutro:/gp mal/.test(h2),tx:CAMP.gustoTxt(s)}})()""")
        chk('la ficha marca en rojo el puesto malo',r['rojo']==1 and r['mal'] and not r['neutro'],r)
        chk('el zoom dice cuál es y qué pierde','Puesto malo' in r['tx'] and 'frente central' in r['tx'] and 'menos de daño' in r['tx'],r['tx'][-200:])
        # --- partidas ya empezadas: los soldados reciben su puesto malo al despertar, una sola vez
        r=await ev("""(()=>{const s=CAMP.sold('Vieja','tirador','D');delete s.gm;const g=s.gp;CAMP.gpPon(s);const m=s.gm;CAMP.gpPon(s);return {g,g2:s.gp,m,m2:s.gm}})()""")
        chk('un soldado de una partida vieja recibe su puesto malo sin perder el favorito',r['g']==r['g2'] and r['m'] is not None and r['m']==r['m2'],r)
        chk('sin errores JS',not errs,errs[:3])
        await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
