# 17-dic: fatiga de los soldados (etapa 51). Verde / amarilla (−1 de daño) / roja (−1 de daño y una habilidad al azar bloqueada).
# +1 por pelea, +1 extra si termina muy herido; 3 → amarilla, 6 → roja; un día sin salir baja un tramo.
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
        await ev("(async()=>{const T=CAMP.T;T.fatiga=1;T.rangos=1;T.caracter=1;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar()})()")
        sec='[Tramos]'
        r=await ev("(()=>{const s=CAMP.P.plantel[0],o=[];for(const f of [0,2,3,5,6,9]){s.fat=f;o.push(CAMP.fatT(s))}s.fat=0;return o})()")
        chk(r==[0,0,1,1,2,2],'0-2 verde, 3-5 amarilla, 6+ roja '+str(r))
        sec='[Daño]'
        r=await ev("""(()=>{const C=CAMP.C,u=C.mesa[0];u.s.fat=0;const d0=CAMP.dano(u,5,'bala');u.s.fat=3;const d1=CAMP.dano(u,5,'bala');u.s.fat=0;const p0=CAMP.dano(u,1,'bala');u.s.fat=4;const p1=CAMP.dano(u,1,'bala');u.s.fat=0;return [d0,d1,p0,p1]})()""")
        chk(r[1]==r[0]-1 and r[3]>=1,'amarilla pega 1 menos y nunca baja de 1 '+str(r))
        sec='[Bloqueo]'
        r=await ev("""(()=>{const u=CAMP.C.mesa[0],s=u.s;s.pas=s.pas||'quemarropa';s.fat=6;delete s.fatB;CAMP.fatPon(s);const k=s.fatB,[t,c]=(k||':').split(':');
 const bl=t==='pas'?!CAMP.tiene(u,c):t==='pr'?!CAMP.tieneP(u,c):t==='car'?!CAMP.tieneC(u,c):false;s.fat=3;CAMP.fatPon(s);const libre=!s.fatB;s.fat=0;return [k,bl,libre,CAMP.fatHabs(s).length]})()""")
        chk(r[0] and r[1] and r[2],'en roja se bloquea una habilidad suya al azar y al bajar a amarilla se libera '+str(r))
        sec='[Pelea]'
        r=await ev("""(()=>{const C=CAMP.C,P=CAMP.P,ids=C.orden.slice(0,2),a=P.plantel.find(x=>x.id===ids[0]),b=P.plantel.find(x=>x.id===ids[1]);a.fat=0;b.fat=0;a.hp=a.hpMax;b.hp=1;delete C.fatH;CAMP.fatPelea();CAMP.fatPelea();return [a.fat,b.fat]})()""")
        chk(r==[1,2],'cada pelea suma 1, y 2 si termina muy herido; no cuenta dos veces '+str(r))
        sec='[Descanso]'
        r=await ev("""(()=>{const P=CAMP.P;const s=P.plantel.find(x=>!P.van.includes(x.id))||P.plantel[P.plantel.length-1];P.van=P.van.filter(id=>id!==s.id);if(P.res===s.id)P.res=null;s.fat=7;CAMP.fatDescansa();const a=s.fat;CAMP.fatDescansa();const b=s.fat;
 const v=P.plantel.find(x=>P.van.includes(x.id));v.fat=4;CAMP.fatDescansa();return [a,b,v.fat]})()""")
        chk(r==[3,0,4],'un día sin salir baja un tramo (roja→amarilla→verde); el que sale no descansa '+str(r))
        sec='[Carta]'
        r=await ev("""(()=>{const u=CAMP.C.mesa[0];u.s.fat=6;CAMP.fatPon(u.s);const h=CAMP.porque(u,1),t=CAMP.fatTag(u.s);u.s.fat=0;CAMP.fatPon(u.s);return [h.includes('Fatiga roja'),h.includes('bloqueada')||!CAMP.fatHabs(u.s).length,(t.match(/class="on"/g)||[]).length]})()""")
        chk(r==[True,True,3],'la carta trae la barrita y el porqué dice la fatiga y qué se bloqueó '+str(r))
        r=await ev("(()=>{CAMP.T.fatiga=0;const s=CAMP.P.plantel[0];s.fat=9;const a=CAMP.fatT(s),t=CAMP.fatTag(s);s.fat=0;CAMP.T.fatiga=1;return [a,t]})()")
        chk(r==[0,''],'con la perilla apagada no hay fatiga '+str(r))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
