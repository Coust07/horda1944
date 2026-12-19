# t342 · v0.99.12 · CRÍTICO, ROZA Y RANGO DE DAÑO: el crítico solo suma, la falla es «roza» (mitad) y solo cuando te arriesgas, y las armas de 4+ pegan ±1.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:500])
PREP="""(async()=>{CAMP.T.elige5=0;CAMP.T.menor=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();const C=CAMP.C;C.mando=9;C.muni=300;C.mano=[];C.desc=[];
 for(let q=0;q<6&&C.cola.length;q++)await CAMP.entra(C.cola.shift());CAMP.vivos().forEach(x=>{x.n='Caminante';x.hp=x.max=60;x.blin=0;x.fondo=0;x.alto=0;x.elite=0;x.jefe=0;x.ocu=0;x.tierra=0;x.marca=0;x.supr=0;x.prov=0});
 CAMP.enPie().forEach(u=>{u.usado=false;u.oculto=false});C.turnoZ=false;window.RND=Math.random;window.fijo=v=>{let n=0;Math.random=()=>{n++;return v};return ()=>n};window.suelta=()=>{Math.random=window.RND};
 window.pega=async(q,z,d,tipo)=>{const h=z.hp;C.quien=q;await CAMP.golpe(z,d,tipo||'bala');C.quien=null;return h-z.hp};return CAMP.enPie().map(u=>u.cl)})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url,prep=True):
            await pg.goto(url);await pg.wait_for_timeout(1500)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
            return await ev(PREP) if prep else None
        await abre('http://localhost:8766/index.html',False);a=await ev("CAMP.T.azar")
        await abre('http://localhost:8766/index.html?vieja',False);v=await ev("CAMP.T.azar")
        chk('base nueva: azar prendido; base anterior: apagado',bool(a) and not v,(a,v))
        NV='http://localhost:8766/index.html?prueba&nueva'
        await abre(NV)
        r=await ev("""(async()=>{const T=CAMP.T,C=CAMP.C,t=CAMP.enPie().find(x=>x.cl==='tirador'),s=CAMP.enPie().find(x=>x.cl==='senalero'),zs=CAMP.vivos();const o={off:T.azar};
          o.base=await pega(t,zs[0],7);T.azar=1;
          fijo(.5);o.medio=await pega(t,zs[0],7);fijo(.99);o.alto=await pega(t,zs[0],7);fijo(0);o.crit=await pega(t,zs[0],7);o.ult=CAMP.P.stats.az;
          fijo(.15);o.critTir=await pega(t,zs[0],7);o.noCritSen=await pega(s,zs[0],2);fijo(.05);o.critSen=await pega(s,zs[0],2);fijo(.99);o.senAlto=await pega(s,zs[0],2);suelta();return o})()""")
        chk('con ?prueba viene apagado y el golpe es exacto',not r['off'] and r['base']>=7,r);B=r['base']
        chk('dado al centro: mismo daño que sin azar',r['medio']==B,r)
        chk('rango: el Tirador (arma de 7) puede pegar +1',r['alto']==B+1,r)
        chk('crítico: −1 del rango y luego +50 % (7→6→9)',r['crit']==B-7+9,r)
        chk('el Tirador critica con 20 %; los demás con 10 %',r['critTir']>B and r['noCritSen']==r['senAlto'] and r['critSen']>r['noCritSen'],r)
        chk('las armas de 2 y 3 no tienen rango; su crítico es mínimo +2',r['critSen']==r['noCritSen']+2,r)
        chk('se cuentan críticos',(r['ult'] or {}).get('crit',0)>=1,r['ult'])
        # --- roza: solo cuando te arriesgas
        await abre(NV)
        r=await ev("""(async()=>{const T=CAMP.T,C=CAMP.C,t=CAMP.enPie().find(x=>x.cl==='tirador'),g=C.grupos.find(g=>g.filter(z=>z.hp>0).length>=2);if(!g)return {skip:1};const [a,b]=g.filter(z=>z.hp>0);T.azar=1;const f0=T.fondo;T.fondo=1;b.fondo=1;const o={al:CAMP.alFondo(b)};
          o.pN=CAMP.azarRoza(t,a,'bala');o.pF=CAMP.azarRoza(t,b,'bala');o.pExpl=CAMP.azarRoza(t,b,'expl');
          fijo(.5);o.sin=await pega(t,b,7);fijo(.3);o.roza=await pega(t,b,7);o.cerca=await pega(t,a,7);
          C.heD=4;C.heMira=0;o.heSin=CAMP.azarRoza('heroe',b,'bala');C.heMira=1;o.heMira=CAMP.azarRoza('heroe',b,'bala');C.heD=null;C.heMira=0;
          T.fatiga=1;t.s.fat=6;o.fat=CAMP.azarRoza(t,a,'bala');t.s.fat=0;T.fatiga=0;T.fondo=f0;suelta();return o})()""")
        if not r.get('skip'):
            chk('tirarle a uno de enfrente no roza nunca (con el mismo dado pega 6: solo el −1 del rango)',r['pN']==0 and r['cerca']==6,r)
            chk('tirarle con bala al del fondo sin punto alto: 35 % de rozar; con explosivo no',r['al'] and abs(r['pF']-.35)<1e-9 and r['pExpl']==0,r)
            chk('la roza hace la mitad hacia arriba, nunca cero (7 −1 de rango = 6 → 3)',r['roza']==3 and r['sin']>=7,r)
            chk('el héroe roza al fondo sin mira y no roza con mira',abs(r['heSin']-.35)<1e-9 and r['heMira']==0,r)
            chk('con fatiga roja: 25 % de rozar a cualquiera',abs(r['fat']-.25)<1e-9,r)
        # --- el héroe, las trampas y lo que sigue ardiendo
        await abre(NV)
        r=await ev("""(async()=>{const T=CAMP.T,C=CAMP.C,zs=CAMP.vivos();T.azar=1;const o={};
          C.mano=['garand'];fijo(.5);let h=zs[0].hp;await CAMP.jugarCarta(0,{z:zs[0]});o.he=h-zs[0].hp;C.mano=['garand'];fijo(0);h=zs[0].hp;await CAMP.jugarCarta(0,{z:zs[0]});o.heCrit=h-zs[0].hp;
          C.mano=['colt'];fijo(.99);h=zs[1].hp;await CAMP.jugarCarta(0,{z:zs[1]});const colt=h-zs[1].hp;C.mano=['colt'];fijo(.5);h=zs[1].hp;await CAMP.jugarCarta(0,{z:zs[1]});o.coltIgual=colt===h-zs[1].hp;
          fijo(0);o.trampa=await pega('heroe',zs[2],6);h=zs[2].hp;C.tick=1;await CAMP.golpe(zs[2],2,'fuego');C.tick=0;o.fuego=h-zs[2].hp;o.heD=C.heD;
          const u=CAMP.enPie()[0];const n=fijo(.5);C.quien=u;C.area=1;for(const z of zs.slice(0,3))await CAMP.golpe(z,4,'expl');C.area=0;C.quien=null;o.dados=n();suelta();return o})()""")
        chk('el Garand del héroe (4): exacto con el dado al centro',r['he']==4,r);chk('y crítico con el dado en 0 (4 −1 = 3 → 5)',r['heCrit']==5,r)
        chk('la Colt (menos de 4) no tiene rango',r['coltIgual'],r)
        chk('una trampa o un golpe que no es carta no tira dados',r['trampa']==6 and r['heD'] is None,r);chk('el fuego que sigue ardiendo tampoco',r['fuego']==2,r)
        chk('un arma de agrupación tira sus dados una sola vez para toda la agrupación',r['dados']==3,r)
        # --- se ve
        await abre(NV)
        r=await ev("""(()=>{const T=CAMP.T,C=CAMP.C;T.azar=1;CAMP.turbo=false;const i=CAMP.enPie().findIndex(x=>x.cl==='tirador');C.sel={t:'u',i:C.mesa.indexOf(CAMP.enPie()[i])};CAMP.pintar();
          const t=document.querySelector('.ft.u[data-id="u'+CAMP.enPie()[i].s.id+'"] .bd.atq'),s=CAMP.enPie().find(x=>x.cl==='senalero'),e=s&&document.querySelector('.ft.u[data-id="u'+s.s.id+'"] .bd.atq');
          return {tir:t&&t.textContent,sen:e&&e.textContent,pq:(document.querySelector('#cPq')||{}).innerText||''}})()""")
        chk('la carta del Tirador enseña su rango (6–8) y la del Señalero un número solo',('–' in (r['tir'] or '')) and ('–' not in (r['sen'] or '–')),r)
        await pg.wait_for_timeout(300)
        r2=await ev("(document.querySelector('#cPq')||{}).innerText||''")
        chk('el porqué dice su porcentaje de crítico',('20 %' in r2) or ('20 %' in r['pq']),(r2 or r['pq'])[-200:])
        chk('sin errores JS',not errs,errs[:3])
        await b.close();print(len(OK),'OK,',len(MAL),'MAL')
asyncio.run(main())
