# 17-dic: MAPAS 3, 4 Y 5 (etapa 30). Raúl: «los jefes de cada mapa ya están: son las cuatro anomalías del juego original»
# y «el eclipse se ve más lejos y cada vez más cerca». Mapa 3 Azazel (Acechador), 4 Legión (Espejo), 5 la Entidad.
# Con ?prueba T.mapas vale 1 y el eclipse viene apagado: las pruebas viejas no se mueven.
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
PELEA="""(async n=>{const T=CAMP.T;Object.assign(T,{mapas:5,eclMapa:1});CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(n);P.pos='ini';
 const j=P.mapa.N.find(x=>x.t==='jefe');await CAMP.prepararPelea(j,'jefe',false);await CAMP.empezar();return 1})"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        sec='[Apagado]';r=await ev("[CAMP.T.mapas,CAMP.T.eclMapa,(CAMP.turbo=true,CAMP.nueva(),CAMP.eclHtml())]")
        chk(r==[1,0,''],'con ?prueba: 1 mapa y sin eclipse '+str(r))
        sec='[Jefes]';r=await ev("(()=>{Object.assign(CAMP.T,{mapas:5,eclMapa:1});const P=CAMP.P,o=[];for(const n of [1,2,3,4,5]){P.mapa=CAMP.genMapa(n);o.push(CAMP.DEMS[n].anom)}return o})()")
        chk(r==['hurtador','heraldo','acechador','espejo','entidad'],'mapa 1 a 5: Mammon, Abaddon, Azazel, Legión y la Entidad '+str(r))
        r=await ev("[CAMP.AZAZEL.img,CAMP.LEGION.img,CAMP.ENTIDAD.img]")
        chk(r==['z-acechador.jpg','z-espejo.jpg','z-entidad.jpg'],'usan el arte de las anomalías del juego principal '+str(r))
        sec='[Eclipse]';r=await ev("(()=>{const P=CAMP.P,o=[];for(const n of [1,3,5]){P.mapa=CAMP.genMapa(n);o.push(CAMP.eclHtml())}return o})()")
        chk(all(f'cTinte e{n}' in h and f'cEcl e{n}' in h for n,h in zip((1,3,5),r)),'cada mapa trae su tinte y su eclipse (e1, e3, e5)')
        r=await ev("(async()=>{CAMP.turbo=false;const P=CAMP.P;P.mapa=CAMP.genMapa(5);P.pos='ini';P.limpios=[];CAMP.salir();CAMP.pintar();await new Promise(r=>setTimeout(r,300));const W=document.querySelector('.cMapW'),e=W&&W.querySelector('.cEcl'),t=W&&W.querySelector('.cTinte');const o=e?[Math.round(e.getBoundingClientRect().height/W.getBoundingClientRect().height*100),getComputedStyle(e).zIndex,getComputedStyle(t).mixBlendMode]:null;CAMP.turbo=true;return o})()")
        chk(r is not None and (r[0]>=80 and r[1]=='3' and r[2]=='multiply'),'en el mapa 5 el eclipse ocupa casi toda la altura, encima de la niebla, y el papel se tiñe '+str(r))
        sec='[Azazel]';await ev(PELEA+"(3)")
        r=await ev("(()=>{const C=CAMP.C,a=CAMP.vivos().find(CAMP.esAza),ras=CAMP.enPie().some(u=>u.cl==='rastreador'&&!u.pancho);return [C.tipo,!!a,a&&a.ocu,ras,C.ronda]})()")
        chk(r[0]=='jefe' and r[1] and r[4]==1 and (r[2]==3 or r[3]),'ronda 1: Azazel se esconde (o tu Rastreador no lo deja) '+str(r))
        await ev("(()=>{CAMP.enPie().forEach(u=>{if(u.cl==='rastreador')u.cl='fusilero'});const a=CAMP.vivos().find(CAMP.esAza);a.ocu=3;return 0})()")
        r=await ev("(async()=>{const a=CAMP.vivos().find(CAMP.esAza),h=a.hp;await CAMP.golpe(a,6,'expl');return [h,a.hp]})()")
        chk(r[0]==r[1],'escondido no le llegan ni las explosiones '+str(r))
        r=await ev("(()=>{const u=CAMP.enPie(),m=Math.min(...u.map(x=>x.s.hp)),b=CAMP.azaBlanco();return [b.length,b[0]&&b[0].s.hp===m]})()")
        chk(r==[1,True],'cuando ataca escondido va por el soldado con menos vida '+str(r))
        r=await ev("(async()=>{const C=CAMP.C;CAMP.P.salud=99;CAMP.vivos().filter(z=>!z.jefe).forEach(z=>z.hp=0);CAMP.enPie().forEach(u=>{u.s.hp=40;u.s.hpMax=40});await CAMP.finRonda();const a=CAMP.vivos().find(CAMP.esAza);return [C.ronda,a&&a.ocu,a&&a.actuo]})()")
        chk(r[0]==2 and r[1]==0,'después de atacar se deja ver, y en la ronda 2 sigue a la vista '+str(r))
        r=await ev("(async()=>{const C=CAMP.C;await CAMP.finRonda();const a=CAMP.vivos().find(CAMP.esAza);return [C.ronda,a&&a.ocu]})()")
        chk(r==[3,3],'ronda 3: se vuelve a esconder '+str(r))
        sec='[Legión]';await ev(PELEA+"(4)")
        r=await ev("(async()=>{const C=CAMP.C;CAMP.enPie().forEach(u=>{u.s.hp=40;u.s.hpMax=40});const n0=CAMP.legN();await CAMP.finRonda();return [C.ronda,n0,CAMP.legN(),CAMP.vivos().filter(z=>z.refl).every(z=>z.hp===z.max)]})()")
        chk(r[0]==2 and r[1]==0 and r[2]==1 and r[3],'ronda 2: copia a un zombi de la mesa, el Reflejo entra con la vida completa '+str(r))
        r=await ev("(async()=>{const l=CAMP.vivos().find(CAMP.esLeg),h=l.hp;await CAMP.golpe(l,6,'bala',true);const a=h-l.hp;CAMP.vivos().filter(z=>z.refl).forEach(z=>z.hp=0);const h2=l.hp;await CAMP.golpe(l,6,'bala',true);return [a,h2-l.hp]})()")
        chk(r==[3,6],'con Reflejo vivo tu golpe le hace la mitad; roto el espejo, completo '+str(r))
        r=await ev("(async()=>{const C=CAMP.C;for(let i=0;i<8&&CAMP.C&&CAMP.legN()<3;i++){CAMP.enPie().forEach(u=>{u.s.hp=40});CAMP.P.salud=99;const l=CAMP.vivos().find(CAMP.esLeg);if(l)l.hp=l.max;await CAMP.finRonda()}return CAMP.C?CAMP.legN():-1})()")
        chk(r==3,'nunca pasa de 3 Reflejos '+str(r))
        sec='[Entidad]';await ev(PELEA+"(5)")
        r=await ev("(async()=>{const C=CAMP.C,e=CAMP.vivos().find(CAMP.esEnt);CAMP.enPie().forEach(u=>{u.s.hp=40;u.s.hpMax=40});await CAMP.finRonda();return [C.ronda,CAMP.ecoN(),CAMP.vivos().filter(z=>z.eco).map(z=>z.n),CAMP.ZC[e.n].perf]})()")
        chk(r[0]==2 and r[1]==1 and r[2]==['Eco'] and r[3]==1,'ronda 2: se desdobla en un Eco; su golpe ignora el blindaje '+str(r))
        sec='[Final]'
        r=await ev("(()=>{CAMP.turbo=false;const P=CAMP.P;P.mapa=CAMP.genMapa(5);CAMP.acabar('mapa1');const t=document.querySelector('#camp').textContent;CAMP.turbo=true;return [/LA ENTIDAD CAYÓ/.test(t),/termina la campaña/.test(t),/todavía no existe/.test(t)]})()")
        chk(r==[True,True,False],'al caer la Entidad: «LA ENTIDAD CAYÓ» y termina la campaña (ya no dice que el mapa 6 no existe) '+str(r))
        r=await ev("(()=>{CAMP.turbo=false;const P=CAMP.P;P.mapa=CAMP.genMapa(4);P.fin=null;CAMP.acabar('mapa1');const t=document.querySelector('#camp').textContent;CAMP.turbo=true;return /MAPA 4 COMPLETADO/.test(t)})()")
        chk(r,'en los demás mapas sigue diciendo «MAPA N COMPLETADO»')
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
