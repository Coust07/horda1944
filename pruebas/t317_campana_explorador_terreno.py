# 17-dic: el Explorador lee el terreno (etapa 49). Raúl: que el explorador te diga cómo es el tablero
# (p. ej. que no hay torre y entonces ahí no te sirve un francotirador).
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
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}");pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev("(()=>{const T=CAMP.T;T.exTer=1;T.tablero=1;T.tbVaria=1;T.rasgo=1;T.gusto=1;T.conv=1;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini'})()")
        sec='[Mapa]'
        r=await ev("(()=>{const P=CAMP.P,n=P.mapa.N.filter(x=>x.t==='combate'||x.t==='elite'||x.t==='rescate');return [n.length,n.every(x=>CAMP.TB_AZAR.includes(CAMP.tbNodo(x))),n.every(x=>CAMP.tbNodo(x)===x.tb),CAMP.tbNodo(P.mapa.N.find(x=>x.t==='sumin')||{t:'sumin'})]})()")
        chk(r[0]>0 and r[1] and r[2] and r[3] is None,'cada casilla de pelea trae su tablero fijo; las demás no '+str(r))
        r=await ev("(()=>{const n=CAMP.P.mapa.N.find(x=>x.t==='combate');const z=CAMP.terNodo(n);CAMP.P.mapa.vis={[n.id]:1};n.tb='loma';const a=CAMP.terNodo(n);n.tb='muralla';const b=CAMP.terNodo(n);n.tb='ruinas';return [z,a,b,CAMP.terNodo(n)]})()")
        chk(r==['','Loma · sin alto, 2 pozos','Fortín en ruinas · 2 altos','Ruinas · 1 alto, 1 pozo'],'bajo la niebla no se sabe; ya vista, en el mapa se lee el terreno '+str(r))
        r=await ev("(()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='combate');P.limpios.push(n.id);const a=CAMP.terNodo(n);P.limpios.pop();CAMP.T.exTer=0;const b=CAMP.terNodo(n);CAMP.T.exTer=1;return [a,b]})()")
        chk(r==['',''],'ya limpia o con la perilla apagada no se marca '+str(r))
        sec='[Pelea]'
        r=await ev("""(async()=>{const P=CAMP.P,n=P.mapa.N.find(x=>x.t==='combate');n.tb='loma';await CAMP.prepararPelea(n,'combate',false);return CAMP.tbCual()})()""")
        chk(r=='loma','la pelea usa el tablero que el Explorador anunció '+str(r))
        r=await ev("(()=>{const o=CAMP.convDe([]);return [!!o.no.tirador,!!o.si.tirador,o.no.tirador&&o.no.tirador[0][1][0]]})()")
        chk(r[0] and not r[1],'loma sin alto: el Tirador sale en «mejor no» '+str(r))
        r=await ev("(()=>{const C=CAMP.C;C.tbK='muralla';const o=CAMP.convDe([]);return [!!o.si.tirador,!!o.no.tirador,CAMP.convZoom('tirador').includes('Terreno')]})()")
        chk(r==[True,False,True],'muralla con dos altos: el Tirador conviene y el detalle dice «Terreno» '+str(r))
        r=await ev("""(()=>{const C=CAMP.C,P=CAMP.P;C.tbK='loma';const t=P.plantel.find(s=>s.cl==='tirador')||P.plantel[0];t.cl='tirador';if(!C.orden.includes(t.id))C.orden[0]=t.id;
 P.expl.sx='h';delete C.terTx;const h=CAMP.terDice();P.expl.sx='m';delete C.terTx;const m=CAMP.terDice();C.tbK='muralla';delete C.terTx;const a=CAMP.terDice();return [h,m,a]})()""")
        chk(('subir' in r[0] or 'torre' in r[0]) and ('altura' in r[1] or 'plano' in r[1]) and ('alto' in r[2] or 'altura' in r[2]),'el Explorador comenta el terreno; la Exploradora con otras palabras '+str(r))
        r=await ev("(()=>{const C=CAMP.C;C.dmG='El Sastre';delete C.terTx;const a=CAMP.terDice();delete C.dmG;return a})()")
        chk(r=='','en una guarida no comenta (el tablero es del demonio) '+str(r))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
