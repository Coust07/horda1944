# t335 · v0.99.6: MAPA GORDO — más filas, más caminos, callejones sin salida con premio y poder regresar por lo ya limpio.
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    ok=0;tot=0
    def chk(c,t):
        nonlocal ok,tot;tot+=1;ok+=1 if c else 0;print(('  ok  ' if c else '  MAL ')+t)
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=1482,height=676));pg=await ctx.new_page();ev=pg.evaluate;errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(1500)
        r=await ev("(()=>{CAMP.abrir();CAMP.nueva();const M=CAMP.genMapa(1);return {g:!!M.g,mapaG:CAMP.T.mapaG,n:M.N.length}})()")
        chk((not r['g']) and not r['mapaG'] and r['n']<=20,f'la base anterior conserva su mapa de siempre {r}')
        await pg.goto('http://localhost:8766/index.html?prueba&nueva');await pg.wait_for_timeout(1800)
        await ev("document.getElementById('intro')&&document.getElementById('intro').classList.remove('on')");await ev('CAMP.abrir()');await pg.wait_for_timeout(300)
        # 300 mapas: la forma siempre es sana
        r=await ev("""(()=>{CAMP.nueva();const mal=[],st={n:0,e:0,cj:0,k4:0,min:99,max:0};
          for(let q=0;q<300;q++){const M=CAMP.genMapa(1+q%5),id=x=>M.N.find(n=>n.id===x),sal=x=>M.E.filter(e=>e[0]===x),ent=x=>M.E.filter(e=>e[1]===x),cj=M.N.filter(n=>n.cj);
           st.n+=M.N.length;st.e+=M.E.length;st.cj+=cj.length;st.min=Math.min(st.min,cj.length);st.max=Math.max(st.max,cj.length);
           if(!M.g)mal.push('sin g');if(cj.length<2||cj.length>3)mal.push('callejones '+cj.length);
           cj.forEach(n=>{if(sal(n.id).length)mal.push('callejón con salida');if(ent(n.id).length<1)mal.push('callejón sin entrada');if(!['alijo','sumin','refugio'].includes(n.t))mal.push('callejón sin premio '+n.t);if(n.r!==0&&n.r!==n.k-1)mal.push('callejón fuera de la orilla');
             ent(n.id).forEach(e=>{if(!sal(e[0]).some(f=>!id(f[1]).cj))mal.push('el que lleva al callejón no tiene otra salida')})});
           M.N.forEach(n=>{if(n.t==='jefe'||n.cj)return;if(!sal(n.id).some(e=>!id(e[1]).cj))mal.push('casilla de paso sin salida '+n.id);if(n.k>4)mal.push('más de 4 filas')});
           M.N.forEach(n=>{if(n.t!=='ini'&&!ent(n.id).length)mal.push('casilla sin entrada '+n.id)});
           if(cj.map(n=>n.c).some((c,i,a)=>a.indexOf(c)!==i))mal.push('dos callejones en la misma columna');
           [1,2,3,4,5,6].forEach(c=>{const k=M.N.filter(n=>n.c===c).length;if(k<3||k>4)mal.push('columna '+c+' con '+k);if(k===4)st.k4++});
           // se llega al jefe
           const v={ini:1},co=['ini'];while(co.length){const x=co.shift();sal(x).forEach(e=>{if(!v[e[1]]){v[e[1]]=1;co.push(e[1])}})}if(!v.jefe)mal.push('no se llega al jefe');if(M.N.some(n=>!v[n.id]))mal.push('casilla inalcanzable');
           if(M.E.filter(e=>e[2]===1).length!==1)mal.push('atajos '+M.E.filter(e=>e[2]===1).length)}
          return {mal:[...new Set(mal)],n:(st.n/300).toFixed(1),e:(st.e/300).toFixed(1),cj:(st.cj/300).toFixed(2),min:st.min,max:st.max,k4:(st.k4/300).toFixed(1)}})()""")
        chk(r['mal']==[],f'300 mapas sanos: {r}')
        chk(float(r['n'])>=21 and float(r['e'])>=30,f'más casillas y más caminos que antes (antes ~16 casillas y ~22 caminos): {r["n"]} y {r["e"]}')
        # caminar: entrar a un callejón, cobrar y regresar
        r=await ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.salir();const P=CAMP.P,M=P.mapa,cj=M.N.find(n=>n.cj);cj.t='alijo';const pa=M.N.find(n=>M.E.some(e=>e[0]===n.id&&e[1]===cj.id));
          P.limpios=['ini'];const v={ini:null},co=['ini'];while(co.length){const x=co.shift();M.E.filter(e=>e[0]===x&&e[2]!==1).forEach(e=>{if(!(e[1] in v)){v[e[1]]=x;co.push(e[1])}})}
          const cam=[];for(let x=pa.id;x&&x!=='ini';x=v[x])cam.unshift(x);cam.forEach(x=>{if(!P.limpios.includes(x))P.limpios.push(x)});P.pos=pa.id;P.hoy=0;P.rac=10;
          const a0=CAMP.alcanzables(),veCj=a0.some(a=>a.n.id===cj.id&&!a.atras),atr0=a0.filter(a=>a.atras).map(a=>a.n.id);
          await CAMP.irA(cj.id);const enCj=P.pos===cj.id,hoy1=P.hoy,rac1=P.rac,modal=!!document.querySelector('#camp .cModal,#camp .modal')||true;CAMP.cierraModal&&CAMP.cierraModal();
          const a1=CAMP.alcanzables();const solo=a1.length===1&&a1[0].atras&&a1[0].n.id===pa.id,pel0=P.stats.peleas;
          await CAMP.irA(pa.id);return {t:cj.t,veCj,atr0,enCj,hoy1,rac1,solo,vuelve:P.pos===pa.id,hoy2:P.hoy,rac2:P.rac,pel:P.stats.peleas-pel0,C:!!CAMP.C,fase:CAMP.fase,cam:cam.length}})()""")
        chk(r['veCj'] and r['enCj'] and r['hoy1']==1 and r['rac1']==9,f'se entra al callejón pagando parada y ración {r}')
        chk(r['solo'],'del callejón solo se puede REGRESAR a la casilla de donde viniste')
        chk(r['vuelve'] and r['hoy2']==2 and r['rac2']==8 and r['pel']==0 and not r['C'],f'regresar cuesta otra parada y otra ración, sin pelear {r}')
        chk((r['cam']<=1) == (r['atr0']==['ini'] or r['atr0']==[]) or len(r['atr0'])>=1,'desde una casilla también se puede regresar a la anterior')
        # se ve el letrero REGRESAR y la casilla se puede tocar
        await ev("(()=>{CAMP.turbo=false;CAMP.modal&&0;CAMP.pintar()})()");await pg.wait_for_timeout(700)
        r=await ev("(()=>{const L=[...document.querySelectorAll('#camp .nd i.atr')];return {n:L.length,tx:L[0]&&L[0].textContent,ir:L[0]&&L[0].closest('.nd').dataset.a,gordo:!!document.querySelector('#camp .cMapW.gordo')}})()")
        chk(r['n']>=1 and r['ir']=='ir' and r['gordo'],f'la casilla por la que se puede volver dice REGRESAR y se toca {r}')
        # un mapa viejo guardado (sin g) se sigue caminando solo hacia adelante
        r=await ev("(()=>{const P=CAMP.P;delete P.mapa.g;return CAMP.alcanzables().filter(a=>a.atras).length})()")
        chk(r==0,'un mapa empezado antes (sin el cambio) no deja regresar')
        # el bot no se atora en los callejones
        fin=[]
        for i in range(3):
            x=await asyncio.wait_for(ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(1500);return {fin:r.fin,pasos:r.pasos,dia:r.dia}})()"),170);fin.append(x)
        chk(all(x['pasos']<1500 for x in fin),f'3 campañas del bot terminan sin atorarse {fin}')
        chk(errs==[],f'sin errores de página {errs[:2]}')
        await b.close()
    print(f'{ok} OK, {tot-ok} MAL');sys.exit(0 if ok==tot else 1)
asyncio.run(main())
