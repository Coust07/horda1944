# 16-dic: PASO 4 (etapa 24). (1) LAS GUARIDAS AVISAN: antes de entrar sale la sombra y una frase del Explorador, y asomarse no gasta nada.
# (2) LA LUZ DEL MAPA cambia con el momento del día. (3) VOLVER A UN MAPA TERMINADO: se guarda al pasar de mapa y desde el búnker puedes regresar; ir cuesta días.
# Con ?prueba las tres perillas (T.guaAvisa, T.luzMapa, T.volver) vienen apagadas.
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
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        sec='[Apagado]';r=await ev("[CAMP.T.guaAvisa,CAMP.T.luzMapa,CAMP.T.volver]")
        chk(r==[0,0,0],'con ?prueba las tres perillas vienen apagadas '+str(r))
        # ---------------- 1 · las guaridas avisan ----------------
        PON="(()=>{const P=CAMP.P;Object.assign(CAMP.T,{ocultos:1,demMenor:1,dmGuarida:1,niebla:0});P.mapa=CAMP.genMapa(1);P.limpios=[];const g=P.mapa.N.find(x=>x.dm),e=P.mapa.E.find(e=>e[1]===g.id);P.pos=e[0];P.fuera=true;P.hoy=0;P.fin=null;P.rac=9;CAMP.fase='mapa';CAMP.turbo=false;CAMP.modal=null;CAMP.pintar();return g.id})()"
        sec='[Avisan]';await ev("CAMP.T.guaAvisa=0;0");gid=await ev(PON)
        r=await ev("(async()=>{CAMP.turbo=true;await CAMP.irA('%s');return [CAMP.fase,CAMP.P.hoy,!!CAMP.C]})()"%gid)
        chk(r==['informe',1,True],'perilla apagada: entras directo a la pelea, como antes '+str(r))
        await ev("CAMP.T.guaAvisa=1;0");gid=await ev(PON)
        r=await ev("(async()=>{await CAMP.irA('%s');const m=CAMP.modal||{};return [CAMP.fase,CAMP.P.hoy,CAMP.P.rac,m.t,/faroles/.test(m.x||''),!!m.sil,/z-comadrona/.test(m.img||''),!!document.querySelector('#camp .cModal .img.sil'),!!document.querySelector('#camp [data-a=guaEntra]')]})()"%gid)
        chk(r==['mapa',0,9,'UNA GUARIDA',True,True,True,True,True],'encendida: sale el aviso con la sombra y la frase del Explorador, y asomarse no gasta ración ni parada '+str(r))
        r=await ev("(()=>{document.querySelector('#camp [data-a=okm]').click();return [CAMP.modal,CAMP.fase,CAMP.P.hoy,CAMP.P.pos!=='%s']})()"%gid)
        chk(r==[None,'mapa',0,True],'CANCELAR te deja donde estabas '+str(r))
        r=await ev("(async()=>{await CAMP.irA('%s');document.querySelector('#camp [data-a=guaEntra]').click();await new Promise(r=>setTimeout(r,700));return [CAMP.fase,CAMP.P.hoy,CAMP.P.rac,CAMP.C&&CAMP.C.dmG,CAMP.modal]})()"%gid)
        chk(r==['informe',1,8,'La Comadrona',None],'ENTRAR sí gasta la parada y la ración y arma la pelea de la guarida '+str(r))
        r=await ev("Object.keys(CAMP.GUA_TX).sort()")
        chk(r==sorted(['La Comadrona','El Notario','El Sastre','sacristan','trapero','gemelos','zancudo','payaso']),'hay frase para los 3 demonios y los 5 jefes ocultos')
        r=await ev("Object.values(CAMP.GUA_TX).flat().filter(t=>/\\b(muert[oa]s?|infierno|dead|hell)\\b/i.test(t))")
        chk(r==[],'el Explorador no dice que están muertos ni nombra el infierno')
        gid=await ev(PON)
        r=await ev("(async()=>{CAMP.turbo=true;await CAMP.irA('%s');return [CAMP.fase,CAMP.modal]})()"%gid)
        chk(r==['informe',None],'el robot no se detiene en el aviso '+str(r))
        # ---------------- 2 · la luz del mapa ----------------
        sec='[Luz]'
        LUZ="(h=>{const P=CAMP.P;CAMP.T.luzMapa=%s;CAMP.turbo=false;CAMP.modal=null;P.fin=null;P.fuera=true;P.hoy=h;P.marcha=0;CAMP.fase='mapa';CAMP.pintar();const e=document.querySelector('#camp .cMapa .cLuz');return [CAMP.momento(),e?e.className:null,Math.round(CAMP.horaAhora()*10)/10]})"
        await ev(PON);r=await ev(LUZ%"0"+"(0)")
        chk(r[1]==None,'perilla apagada: el mapa no lleva capa de luz')
        r0=await ev(LUZ%"1"+"(0)");dm=await ev("CAMP.diaMax()");r1=await ev(LUZ%"1"+"(%d)"%max(1,(dm+1)//2+0));r2=await ev(LUZ%"1"+"(%d)"%(dm+1))
        chk(r0[:2]==['man','cLuz man'],'al salir es de mañana: capa de mañana '+str(r0))
        chk(r1[0]=='tar' and r1[1]=='cLuz tar','a media jornada es de tarde: capa de tarde '+str(r1))
        chk(r2[0]=='noc' and r2[1]=='cLuz noc','pasadas las paradas del día cae la noche: capa de noche '+str(r2))
        r=await ev("(()=>{const e=document.querySelector('#camp .cMapa .cLuz'),s=getComputedStyle(e);return [s.pointerEvents,s.position]})()")
        chk(r==['none','absolute'],'la capa de luz no estorba los toques '+str(r))
        # ---------------- 3 · volver a un mapa terminado ----------------
        sec='[Volver]'
        INI="(()=>{const P=CAMP.P;Object.assign(CAMP.T,{mapas:2,volver:%s,niebla:0});CAMP.turbo=true;P.hechos=null;P.frente=null;P.fin=null;P.mapa=CAMP.genMapa(1);P.limpios=['ini','n1','n3','jefe'];P.pos='jefe';P.dia=6;P.fuera=false;P.loop={n:1,dia:6,dem:'x'};CAMP.sigMapa();return [P.mapa.n,P.pos,P.limpios.length,P.frente,!!(P.hechos&&P.hechos[1]),P.dia]})()"
        r=await ev(INI%"0")
        chk(r[0]==2 and r[4]==False,'perilla apagada: al pasar de mapa el anterior se pierde, como antes '+str(r))
        chk(await ev("CAMP.volverLista()")==[] and await ev("CAMP.volverBtns()")=='','y no hay botón para volver')
        r=await ev(INI%"1");d0=r[5]
        chk(r[0]==2 and r[3]==2 and r[4]==True,'encendida: al pasar al mapa 2 se guarda el mapa 1 y el frente es el 2 '+str(r))
        r=await ev("(()=>{CAMP.fase='bunker';CAMP.turbo=false;CAMP.pintar();const b=[...document.querySelectorAll('#camp [data-a=volver]')].map(x=>x.textContent.replace(/\\s+/g,' ').trim());return [CAMP.volverLista(),b,CAMP.volverFalta(1)]})()")
        chk(r[0]==[1] and len(r[1])==1 and 'VOLVER AL MAPA 1' in r[1][0] and '−2' in r[1][0],'en el búnker sale el botón VOLVER AL MAPA 1 con su costo '+str(r[1]))
        r=await ev("(()=>{const P=CAMP.P;P.mapa.N.forEach(()=>0);P.limpios=['ini','n2'];P.pos='n2';document.querySelector('#camp [data-a=volver]').click();const m=CAMP.modal||{};const d=P.dia;document.querySelector('#camp [data-a=okm]').click();return [/VOLVER AL MAPA 1/.test(m.t||''),/2 días/.test(m.x||''),P.dia===d,P.mapa.n,CAMP.modal]})()")
        chk(r==[True,True,True,2,None],'pregunta antes de gastar los días, y CANCELAR no cambia nada '+str(r))
        r=await ev("(()=>{const P=CAMP.P;document.querySelector('#camp [data-a=volver]').click();document.querySelector('#camp [data-a=volverSi]').click();return [P.mapa.n,P.pos,P.limpios,P.dia,CAMP.frenteN(),CAMP.fase,!!P.hechos[2],P.hechos[2].pos,P.hechos[2].limpios]})()")
        chk(r[0]==1 and r[1]=='ini' and r[2]==['ini','n1','n3','jefe'] and r[3]==d0+2 and r[4]==2 and r[5]=='bunker','vuelves al mapa 1 desde la salida, con lo que ya habías limpiado, 2 días después y en el búnker '+str(r[:6]))
        chk(r[6] and r[7]=='n2' and r[8]==['ini','n2'],'el mapa 2 queda guardado tal como lo dejaste '+str(r[6:]))
        r=await ev("(()=>{CAMP.pintar();const t=document.querySelector('#camp .cTop').textContent,b=[...document.querySelectorAll('#camp [data-a=volver]')].map(x=>x.textContent.replace(/\\s+/g,' ').trim());return [/de regreso/.test(t),b]})()")
        chk(r[0] and len(r[1])==1 and 'AL FRENTE · MAPA 2' in r[1][0] and '−1' in r[1][0],'la barra dice «de regreso» y el botón ahora es AL FRENTE · MAPA 2 (−1 día) '+str(r[1]))
        # cruzar una casilla limpia no arma pelea; una que dejaste sí
        r=await ev("(async()=>{const P=CAMP.P;CAMP.turbo=true;CAMP.salir();const al=P.mapa.E.filter(e=>e[0]==='ini').map(e=>e[1]);const lim=al.find(id=>P.limpios.includes(id)),no=al.find(id=>!P.limpios.includes(id));const h0=P.hoy;await CAMP.irA(lim);const a=[CAMP.fase,P.pos===lim,P.hoy-h0,!!CAMP.C];return [a,no||null]})()")
        chk(r[0]==['mapa',True,1,False],'una casilla ya limpia se cruza sin pelear (gasta su parada) '+str(r[0]))
        r=await ev("(async()=>{const P=CAMP.P;P.pos='ini';const no=P.mapa.E.filter(e=>e[0]==='ini').map(e=>e[1]).find(id=>!P.limpios.includes(id));if(!no)return 'sin';await CAMP.irA(no);return [CAMP.fase,!!CAMP.C]})()")
        chk(r=='sin' or r==['informe',True],'una casilla que dejaste sin pisar sí arma su pelea '+str(r))
        r=await ev("(()=>{const P=CAMP.P;CAMP.C=null;P.fuera=false;CAMP.fase='bunker';const d=P.dia;const ok=CAMP.volverA(2);return [ok,P.mapa.n,P.pos,P.limpios,P.dia-d,!!P.hechos[1]]})()")
        chk(r==[True,2,'n2',['ini','n2'],1,True],'AL FRENTE te regresa al mapa 2 donde lo dejaste y cuesta 1 día '+str(r))
        r=await ev("(()=>{const P=CAMP.P;P.fuera=true;const a=CAMP.volverLista();P.fuera=false;P.dia=CAMP.T.dias-1;const ok=CAMP.volverA(1);return [a,ok,P.fin]})()")
        chk(r==[[],False,'tiempo'],'fuera del búnker no se puede; y si no te alcanzan los días, se acaba el tiempo '+str(r))
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
