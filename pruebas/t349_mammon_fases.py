# t349 · v0.99.20 · MAMMON CON FASES: la vida va en 3 tercios y en una ronda no baja más allá del tercio en que está; al cruzarlo cambia de fase
# (refuerzos y +1 de golpe). Fase 2: la jaula y decir un nombre cuesta 2 de Mando. Fase 3: tres golpes y «pone precio» (6 sin blindaje, salvo oculto o a cubierto).
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:900])
PREP="""(async()=>{const P=CAMP.P;P.plantel.forEach(s=>{s.hpMax=60;s.hp=60});const n=P.mapa.N.find(x=>x.t==='jefe');await CAMP.prepararPelea(n,'jefe',false);await CAMP.empezar();const C=CAMP.C,z=C.grupos.flat().find(q=>q.jefe);window.Z=z;return {max:z.max,hp:z.hp,fase:z.fase||0,atq:z.atq,x:(z.x||[''])[0],zs:C.grupos.flat().length}})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url,wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
            await ev("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva()")
        # --- con ?prueba: Mammon de siempre
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev(PREP)
        chk('con ?prueba no hay fases: Mammon sin fase y con su texto de antes',not await ev("CAMP.T.jefeFases") and r['fase']==0 and '3 fases' not in r['x'] and r['max']!=90,r)
        r2=await ev("(async()=>{const z=window.Z,h=z.hp;await CAMP.golpe(z,99,'bala');const a=h-z.hp;await CAMP.golpe(z,99,'bala');return {a,b:h-a-z.hp,tope:Math.ceil(z.max/3),nom:CAMP.nomCosto(),on:CAMP.fasOn(z)}})()")
        chk('con ?prueba sigue el tope por golpe (un tercio cada golpe, dos en la misma ronda)',r2['a']==r2['tope'] and r2['b']==r2['tope'] and r2['nom']==1 and not r2['on'],r2)
        # --- base nueva
        await abre('http://localhost:8766/index.html?nueva')
        r=await ev(PREP)
        chk('base nueva: Mammon entra con 90 de vida, en fase 1, pegando 3',r['max']==90 and r['hp']==90 and r['fase']==1 and r['atq']==3,r)
        chk('su ficha explica las 3 fases','en 3 fases' in r['x'] and 'Fase 2' in r['x'] and 'Fase 3' in r['x'] and 'tercio' in r['x'],r['x'][:200])
        r=await ev("(async()=>{const z=window.Z,C=CAMP.C,o={};await CAMP.golpe(z,25,'bala');o.a=z.hp;await CAMP.golpe(z,25,'bala');o.b=z.hp;await CAMP.golpe(z,25,'expl');o.c=z.hp;o.msg=C.msg;o.piso=CAMP.fasPiso(z);o.fase=z.fase;o.nom=CAMP.nomCosto();return o})()")
        chk('ya no hay tope por golpe: 25 le quitan 25',r['a']==65,r)
        chk('el seguro: en la ronda no baja de 60 (lo que sobra se pierde) y lo avisa',r['b']==60 and r['c']==60 and r['piso']==60 and 'se repliega' in r['msg'] and r['fase']==1,r)
        await ev("CAMP.pintar()");r=await ev("(()=>{const e=document.querySelector('.ft.z.jefe .cin.fs');return e?e.textContent:''})()")
        chk('la ficha del jefe dice la fase y que se cubre','FASE 1/3' in r and 'SE CUBRE' in r,r)
        r=await ev("(async()=>{const z=window.Z,C=CAMP.C,o={z0:C.grupos.flat().filter(q=>q.hp>0).length};await CAMP.finRonda();o.ronda=C.ronda;o.fase=z.fase;o.atq=z.atq;o.z1=C.grupos.flat().filter(q=>q.hp>0).length;o.nom=CAMP.nomCosto();o.jaula=(C.jaula||[]).length;o.fase2=C.fase2;o.hp=z.hp;o.msg=C.msg;o.dice=C.dice;return o})()")
        chk('a la ronda siguiente pasa a fase 2: pega 1 más y llegan 2 refuerzos',r['ronda']==2 and r['fase']==2 and r['atq']==4 and r['z1']>=r['z0']+2 and r['hp']==60,r)
        chk('fase 2: abre la jaula (te quita una carta) y decir un nombre cuesta 2',r['jaula']==1 and r['nom']==2,r)
        chk('el aviso de la fase 2 se queda en pantalla (no lo tapa la frase de Mammon)','Fase 2' in r['msg'] and '2 de Mando' in r['msg'] and not r['dice'],r)
        r=await ev("""(()=>{const C=CAMP.C,u=C.mesa.find(x=>x.s.hp>0);C.mesa.forEach(x=>x.pancho=false);u.pancho=true;const o={};C.mando=1;CAMP.nombrar(u);o.con1=[u.pancho,C.mando,C.msg];C.mando=3;C.sel={t:'u',i:C.mesa.indexOf(u)};CAMP.pintar();const bt=document.querySelector('[data-a=nombra]');o.btn=bt?bt.textContent:'';CAMP.nombrar(u);o.con3=[u.pancho,C.mando];C.sel=null;return o})()""")
        chk('con 1 de Mando no alcanza y lo dice; con 3 se cobra 2',r['con1'][0] is True and r['con1'][1]==1 and 'cuesta 2' in r['con1'][2] and r['con3']==[False,1],r)
        chk('el botón de decir su nombre enseña 2 puntos de Mando','●●' in r['btn'] and '●●●' not in r['btn'],r)
        r=await ev("(async()=>{const z=window.Z,C=CAMP.C,o={};await CAMP.golpe(z,99,'bala');o.hp=z.hp;o.piso=CAMP.fasPiso(z);C.mesa.forEach(u=>{u.pancho=false;u.oculto=false});await CAMP.finRonda();o.ronda=C.ronda;o.fase=z.fase;o.atq=z.atq;o.pr=C.precio&&C.precio.r===C.ronda?C.precio.id:null;o.msg=C.msg;o.dice=C.dice;o.piso3=CAMP.fasPiso(z);return o})()")
        chk('en fase 2 el seguro es 30; a la siguiente ronda pasa a fase 3 pegando 5',r['hp']==30 and r['piso']==30 and r['fase']==3 and r['atq']==5 and r['piso3']==0,r)
        chk('fase 3: le pone precio a un soldado y lo avisa, sin que la frase de Mammon lo tape',r['pr'] is not None and 'Fase 3' in r['msg'] and 'pone precio' in r['msg'] and '6' in r['msg'] and not r['dice'],r)
        await ev("CAMP.pintar()")
        r=await ev("""(()=>{const C=CAMP.C,v=C.mesa.find(u=>u.s.id===C.precio.id),o={};const le=()=>{CAMP.pintar();const e=document.querySelector('.pto.ojo');return e?e.dataset.ojo:''};v.oculto=false;v.pq={b:{},f:{}};v.blind=0;o.sin=le();o.am=(CAMP.amenazas().m[v.s.id]||{}).d||0;v.oculto=true;o.ocu=le();o.amO=(CAMP.amenazas().m[v.s.id]||{}).d||0;v.oculto=false;v.usado=false;CAMP.resguardar(v);o.cub=le();o.salva=CAMP.fasSalva(v);return o})()""")
        chk('el puesto del soldado marcado dice PRECIO −6 y la amenaza lo cuenta',r['sin']=='PRECIO −6' and r['am']>=6,r)
        chk('oculto o a cubierto: el letrero cambia a A SALVO y la amenaza baja',r['ocu']=='A SALVO' and r['amO']<r['am'] and r['cub']=='A SALVO' and r['salva'],r)
        r=await ev("""(async()=>{const C=CAMP.C,P=CAMP.P,o={};const v=C.mesa.find(u=>u.s.id===C.precio.id),pr=Object.assign({},C.precio);
          let h=v.s.hp;await CAMP.fasCobra();o.cubierto=h-v.s.hp;o.msgC=C.msg;o.limpio=C.precio===null;
          C.precio=Object.assign({},pr);v.oculto=false;v.pq={b:{},f:{}};v.blind=9;v.fijo=0;h=v.s.hp;await CAMP.fasCobra();o.blindado=h-v.s.hp;o.msgB=C.msg;return o})()""")
        chk('a cubierto no le cobra nada',r['cubierto']==0 and 'no alcanza a cobrarle' in r['msgC'] and r['limpio'],r)
        chk('sin cubrirse le cobra 6 aunque traiga blindaje 9',r['blindado']==6 and 'le cobra' in r['msgB'],r)
        r=await ev("""(async()=>{const z=window.Z,C=CAMP.C,o={};C.mesa.forEach(u=>{u.oculto=false;u.pancho=false});o.vis=C.mesa.filter(u=>u.s.hp>0).length;const h0=C.mesa.map(u=>u.s.hp);await CAMP.finRonda();o.objs=(z.objs||[]).map(u=>u.s.id);o.dist=new Set(o.objs).size;o.heridos=C.mesa.filter((u,i)=>u.s.hp<h0[i]).length;return o})()""")
        chk('fase 3: tres golpes en la ronda, a tres soldados distintos',r['vis']>=3 and len(r['objs'])==3 and r['dist']==3,r)
        r=await ev("(async()=>{const z=window.Z,C=CAMP.C,P=CAMP.P;await CAMP.golpe(z,99,'bala');return {hp:z.hp,C:!!CAMP.C,premio:!!P.premio,fin:P.fin||''}})()")
        chk('en fase 3 ya no hay seguro: un golpe de 99 lo tumba',r['hp']<=0,r)
        chk('sin errores JS',not errs,errs[:3])
        print(len(OK),'OK,',len(MAL),'MAL')
        await b.close()
asyncio.run(main())
