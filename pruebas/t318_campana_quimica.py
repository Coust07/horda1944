# 17-dic: química de grupo estilo FIFA (etapa 50). Con 3 en su puesto preferido, todos pegan +1; con los 5, +1 de vida (una vez por pelea).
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
        r=await ev("""(async()=>{const T=CAMP.T;T.gusto=1;T.quim=1;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);
 const C=CAMP.C;C.orden.forEach(id=>{const s=P.plantel.find(x=>x.id===id);CAMP.gpPon(s)});return [C.orden.length,CAMP.quimForm()]})()""")
        sec='[Formación]';chk(r[0]==5 and 'Química' in r[1],'la formación muestra la química '+str(r))
        r=await ev("""(()=>{const C=CAMP.C,P=CAMP.P,ss=C.orden.map(id=>P.plantel.find(x=>x.id===id));ss.forEach(s=>{C.form[s.id]=s.gp});return CAMP.quimForm()})()""")
        chk('5/5' in r and 'on' in r,'con todos en su puesto marca 5/5 '+str(r))
        sec='[Pelea]'
        r=await ev("""(async()=>{const C=CAMP.C,P=CAMP.P;await CAMP.empezar();while(C.mesa.length<5&&C.cola&&C.cola.length)C.mesa.push(C.cola.shift());C.mesa.forEach(u=>{u.pos=u.s.gp});const n0=CAMP.quimN();
 const u=C.mesa.find(x=>!CAMP.GUSTO_VIDA[CAMP.famDe(x.cl)])||C.mesa[0];const ot=C.mesa.filter(x=>x!==u);ot.forEach(x=>x.pos=(x.s.gp+1)%5);const a=CAMP.quimD(u);
 ot.forEach(x=>x.pos=-9);ot.slice(0,2).forEach(x=>x.pos=x.s.gp);const n3=CAMP.quimN(),b=CAMP.quimD(u);return [C.mesa.length,n0,a,n3,b]})()""")
        chk(r[2]==0 and r[3]>=3 and r[4]==1,'con menos de 3 no hay bono; con 3 en su puesto, +1 de daño '+str(r))
        r=await ev("""(()=>{const C=CAMP.C,P=CAMP.P;while(C.mesa.length<5&&C.cola&&C.cola.length)C.mesa.push(C.cola.shift());const all=C.orden.map(id=>P.plantel.find(x=>x.id===id));
 if(C.mesa.length<5)return ['mesa',C.mesa.length];C.mesa.forEach(u=>u.pos=u.s.gp);const h0=C.mesa.map(u=>u.s.hpMax);CAMP.quimRev();const h1=C.mesa.map(u=>u.s.hpMax);CAMP.quimRev();const h2=C.mesa.map(u=>u.s.hpMax);
 CAMP.qxFuera(C.mesa[0].s);return [h1.every((v,i)=>v===h0[i]+1),h2.every((v,i)=>v===h1[i]),C.mesa[0].s.hpMax===h0[0]]})()""")
        chk(r==[True,True,True],'con los 5: +1 de vida una sola vez, y se quita al acabar '+str(r))
        r=await ev("(()=>{CAMP.T.quim=0;const a=CAMP.quimN();CAMP.T.quim=1;return a})()");chk(r==0,'con la perilla apagada no cuenta')
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
