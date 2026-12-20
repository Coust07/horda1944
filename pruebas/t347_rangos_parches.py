# t347 · v0.99.18 · RANGOS CON COLOR Y PARCHES: cada rango su color (E gris, D verde, C azul, B morado, A dorado, S rojo) en el marco de la ficha, la placa y el parche;
# el parche (galones inventados) va en vez de las estrellas y de la letra; el marco de la carta grande toma el color del rango.
import asyncio
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:800])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1280,height=720))
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        async def abre(url):
            await pg.goto(url,wait_until='domcontentloaded');await pg.wait_for_timeout(1800)
            await ev("localStorage.removeItem('nmd1944_campana');localStorage.removeItem('nmd1944_campana_nv');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(400)
            await ev("CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false")
        await abre('http://localhost:8766/index.html?prueba&nueva')
        r=await ev("(()=>{const s=CAMP.P.plantel[0];s.pel=3;s.ras='sangre';const h=CAMP.fichaSold(s);return {p:CAMP.T.parches,letra:h.includes('bd rg'),pch:h.includes('pch'),vet:h.includes('class=\"vet\"'),rgk:h.includes('rgk')}})()")
        chk('con ?prueba la ficha sigue con su letra y sus estrellas',not r['p'] and r['letra'] and r['vet'] and not r['pch'] and not r['rgk'],r)
        NV='http://localhost:8766/index.html?nueva'
        await abre(NV)
        r=await ev("""(()=>{const o={p:CAMP.T.parches,col:CAMP.RG_COL,svg:{}};'EDCBAS'.split('').concat([null]).forEach(g=>{const h=CAMP.parcheSvg(g);o.svg[g||'x']={gal:(h.match(/ L20 /g)||[]).length,arc:(h.match(/ Q20 /g)||[]).length,rombo:/l2\\.1 2\\.1 -2\\.1 2\\.1 -2\\.1 -2\\.1z/.test(h),q:h.includes('>?<'),col:g?h.includes(CAMP.RG_COL[g]):true}});return o})()""")
        chk('base nueva: parches prendidos; seis colores distintos',r['p'] and len(set(r['col'].values()))==6 and list(r['col'].keys())==['E','D','C','B','A','S'],r)
        g=r['svg']
        chk('galones: E 1, D 2, C 3; de B en adelante 3',[g[k]['gal'] for k in 'EDCBAS']==[1,2,3,3,3,3],g)
        chk('arcos: B 1, A 2, S 3; E, D y C ninguno',[g[k]['arc'] for k in 'EDCBAS']==[0,0,0,1,2,3],g)
        chk('solo S lleva el rombo; cada parche va en el color de su rango',[g[k]['rombo'] for k in 'EDCBAS']==[False]*5+[True] and all(g[k]['col'] for k in 'EDCBAS'),g)
        chk('rango sin conocer: parche con «?» y sin galones',g['x']['q'] and g['x']['gal']==0 and g['x']['arc']==0,g)
        # --- la ficha
        r=await ev("""(()=>{const P=CAMP.P,L=P.plantel.filter(s=>!CAMP.esStaff(s)),st=P.plantel.find(s=>CAMP.esStaff(s)),o={};const f=(s)=>{const h=CAMP.fichaSold(s);return {rgk:/class="ft u [^"]*rgk/.test(h),rc:(h.match(/--rc:(#[0-9a-f]{6})/)||[])[1],pch:h.includes('class="pch ar'),letra:h.includes('bd rg'),vet:h.includes('class="vet"'),q:/<text[^>]*>\\?<\\/text>/.test(h)}};
          L[0].rg='C';L[0].pel=3;L[0].ras='sangre';L[0].apo=['x','x'];o.c=f(L[0]);L[0].rg='B';o.b=f(L[0]);L[1].rg='A';L[1].pel=0;o.nuevo=f(L[1]);L[1].pel=2;o.conocido=f(L[1]);st.rg='S';o.staff=f(st);return o})()""")
        chk('la ficha lleva el marco del color de su rango y el parche; ya no la letra ni las estrellas',r['c']['rgk'] and r['c']['rc']=='#2f6fd0' and r['c']['pch'] and not r['c']['letra'] and not r['c']['vet'] and not r['c']['q'],r)
        chk('al subir de rango cambia de color (de azul a morado)',r['b']['rc']=='#8a3fd0',r)
        chk('un recién llegado: color neutro y parche «?» hasta su segunda pelea',r['nuevo']['rc']=='#6b675c' and r['nuevo']['q'] and r['conocido']['rc']=='#d9a520' and not r['conocido']['q'],r)
        chk('al personal del búnker se le ve el rango desde el primer día',r['staff']['rc']=='#cf3420' and not r['staff']['q'],r)
        # --- en pantalla: búnker y pelea
        r=await ev("""(async()=>{const P=CAMP.P,L=P.plantel.filter(s=>!CAMP.esStaff(s)),R=['E','D','C','B','A'];L.forEach((s,i)=>{s.rg=R[i];s.pel=3});CAMP.pintar();await new Promise(r=>setTimeout(r,400));const o={};
          const T=[...document.querySelectorAll('.ft.u')];o.bn=T.length;o.bpch=T.filter(e=>e.querySelector('.pch svg, .pch.img')).length;o.borde=T.slice(0,5).map(e=>getComputedStyle(e,'::after').borderTopColor);o.placa=getComputedStyle(T[2].querySelector('b')).borderTopColor;
          CAMP.turbo=true;const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();CAMP.turbo=false;CAMP.pintar();await new Promise(r=>setTimeout(r,500));
          const U=[...document.querySelectorAll('.ft.u[data-a=u]')];o.pn=U.length;o.ppch=U.filter(e=>e.querySelector('.pch.ar svg, .pch.ar.img')).length;o.prgk=U.filter(e=>e.classList.contains('rgk')).length;const pc=U[0]&&U[0].querySelector('.pch').getBoundingClientRect(),ft=U[0]&&U[0].getBoundingClientRect();o.arriba=pc&&ft&&pc.top<ft.top+ft.height*.45&&pc.left>ft.left+ft.width*.6;return o})()""")
        chk('búnker: las 6 fichas con parche y cada marco de su color',r['bn']==6 and r['bpch']==6 and r['borde']==['rgb(143, 140, 128)','rgb(79, 154, 58)','rgb(47, 111, 208)','rgb(138, 63, 208)','rgb(217, 165, 32)'] and r['placa']=='rgb(47, 111, 208)',r)
        chk('pelea: cada soldado en la mesa lleva su parche arriba a la derecha y su marco',r['pn']>=1 and r['ppch']==r['pn'] and r['prgk']==r['pn'] and r['arriba'],r)
        # --- carta grande, zoom y arte propio
        await abre(NV)
        r=await ev("""(()=>{const P=CAMP.P,s=P.plantel.find(q=>!CAMP.esStaff(q)),o={};s.pel=3;s.rg='C';o.c=CAMP.cartaS(s).includes('hue-rotate(200deg)');s.rg='B';o.b=CAMP.cartaS(s).includes('hue-rotate(265deg)');s.rg='S';o.s=CAMP.cartaS(s).includes('saturate(2.1)');s.pel=0;o.nuevo=CAMP.cartaS(s).includes('saturate(2.1)');s.pel=3;
          s.rg='A';CAMP.PCH_IMG.A='parche-a.png';const h=CAMP.fichaSold(s);o.img=h.includes('class="pch ar img"')&&h.includes('url(parche-a.png)')&&!/class="pch ar img"[^>]*><svg/.test(h);const gA=CAMP.PCH_IMG.A;delete CAMP.PCH_IMG.A;o.sinImg=CAMP.fichaSold(s).includes('<svg');if(gA)CAMP.PCH_IMG.A=gA;return o})()""")
        chk('el marco de la carta grande toma el color del rango (azul, morado, rojo)',r['c'] and r['b'] and r['s'] and not r['nuevo'],r)
        chk('si existe parche-a.png se usa esa imagen; si no, el parche dibujado',r['img'] and r['sinImg'],r)
        chk('sin errores JS',not errs,errs[:3])
        print(len(OK),'OK,',len(MAL),'MAL')
        await b.close()
asyncio.run(main())
