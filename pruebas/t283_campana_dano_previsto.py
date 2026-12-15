# 15-dic: «cuando un soldado está buffado y hace mucho daño no sale cuánto daño hace». La ficha del soldado enseña lo que pega
# ahora mismo (con anillo verde y ▲ si trae algo encima) y, con un soldado o un arma tuya en la mano, cada zombi enseña «−N»
# con lo que de verdad va a perder; con la flecha fija, el del apuntado sube arriba de su ficha.
import asyncio,sys,re,io,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
aqui=lambda n:io.open(__file__.replace('t283_campana_dano_previsto',n),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
G="g:[['Caminante'],['Enfermera infectada','Caminante','Artillero blindado'],['Aullador','Caminante']],form:{1:0,3:1,5:2,2:3,4:4}"
MIO="""window.pv=()=>Object.fromEntries([...document.querySelectorAll('#camp .cTab>.cZ [data-a="z"]')].map(e=>{const p=e.querySelector('.pv');return [e.dataset.id,p?[-parseInt(p.textContent.replace('\\u2212','-')),p.className.replace('pv','').trim(),p.textContent,getComputedStyle(p).display]:null]}));
window.mon=id=>{const e=document.querySelector('#camp .cS [data-id="u'+id+'"] .bd.atq');return [e.textContent,e.classList.contains('buf')]};
window.placa=()=>{const g=document.querySelector('#cDano');return getComputedStyle(g).display==='none'?null:[-parseInt(g.querySelector('text').textContent.replace('\\u2212','-')),g.getAttribute('class')||'',g.querySelector('text').textContent]};
window.Zn=n=>CAMP.vivos().find(z=>z.n===n);window.Zc=k=>CAMP.vivos().filter(z=>z.n==='Caminante')[k];0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        pg=await b.new_page(viewport=dict(width=1280,height=720));pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(UT);await ev(MIO)
        async def monta(extra='',mano="['mun10']",pre=''):
            await ev("listo(%s,{%s%s})"%(mano,G,extra));await ev("(()=>{const C=CAMP.C,P=CAMP.P;P.plantel.find(s=>s.id===2).rg='D';%s;CAMP.pintar()})()"%pre);await pg.mouse.move(5,5);await pg.wait_for_timeout(420)
        async def toca(sel):
            r=await ev(sel);await pg.mouse.click(r['cx'],r['cy']);await pg.wait_for_timeout(300);await pg.mouse.move(5,5)
        async def arrastra(o,z,suelta=None,pasos=9):
            await pg.mouse.move(o['cx'],o['cy']);await pg.mouse.down()
            for i in range(1,pasos+1):await pg.mouse.move(o['cx']+(z['cx']-o['cx'])*i/pasos,o['cy']+(z['cy']-o['cy'])*i/pasos)
            await pg.wait_for_timeout(350);r=[await ev("pv()"),await ev("placa()")]
            if suelta:await pg.mouse.up();await pg.wait_for_timeout(1700)
            elif suelta is None:
                await pg.mouse.move(40,700);await pg.mouse.up();await pg.wait_for_timeout(250)
            return r
        # ---------------- la ficha del soldado ----------------
        sec='[Ficha]';await monta(",heroe:'fusilero'")
        r=[await ev("mon(%d)"%i) for i in (2,1,3,5,4)];chk(r==[['7',False],['2',False],['5',False],['4',False],['+3',False]],'sin nada encima, cada ficha dice su arma y su rango, sin marca de mejora '+str(r))
        await ev("CAMP.C.bono3=1;CAMP.pintar()");r=[await ev("mon(%d)"%i) for i in (2,1,3,5,4)]
        chk(r==[['9',True],['4',True],['7',True],['6',True],['+3',False]],'con el +2 de Sánchez listo, todos los que pueden atacar enseñan su número ya sumado y en verde (el camillero no) '+str(r))
        await toca("ficha(2)");z=await ev("zf(Zc(0))");h0=await ev("Zc(0).hp");await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(1700);await pg.mouse.move(5,5)
        r=[await ev("Zc(0).hp"),await ev("mon(1)"),await ev("mon(3)"),await ev("CAMP.C.bono3")];chk(r==[h0-9,['2',False],['5',False],0],'el Tirador pegó los 9 que decía y, gastado el +2, los demás vuelven a su número '+str([h0,r]))
        await monta(",heroe:'fusilero'",pre="C.mesa.find(u=>u.s.id===3).traz=2");r=[await ev("mon(3)"),await ev("mon(2)")];chk(r==[['7',True],['7',False]],'las trazadoras se ven en la ficha de quien las lleva: 5 → 7 en verde, y solo en él '+str(r))
        await monta(",heroe:'francotirador'",pre="CAMP.T.pasiva=1;C.balaR=0");r=[await ev("mon(%d)"%i) for i in (2,1,5)];chk(r==[['9',True],['4',True],['4',False]],'con Becker, su primera bala (+2) se ve en los que tiran balas, no en la pala del Zapador '+str(r))
        await toca("ficha(1)");z=await ev("zf(Zc(1))");await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(1700);await pg.mouse.move(5,5);r=await ev("mon(2)");await ev("CAMP.T.pasiva=0");chk(r==['7',False],'gastada esa bala, el Tirador vuelve a 7 '+str(r))
        await monta(",heroe:'fusilero',puesto:1");r=[await ev("mon(2)"),await ev("mon(1)")];chk(r==[['8',True],['2',False]],'el de atrás con un compañero enfrente enseña su +1 de apoyo: Tirador 8 '+str(r))
        await monta(",heroe:'fusilero'",pre="C.mesa.find(u=>u.s.id===1).usado=true;C.bono3=1");r=[await ev("mon(1)"),await ev("mon(2)")];chk(r==[['2',False],['9',True]],'el que ya actuó no presume un +2 que no va a usar '+str(r))
        # ---------------- «−N» sobre los zombis con un soldado seleccionado ----------------
        sec='[Seleccionado]';PRE="Zn('Aullador').marca=1;Zc(2).doble=1;Zc(1).hp=6"
        await monta(",heroe:'fusilero'",pre=PRE);chk(not any((await ev("pv()")).values()),'sin nadie seleccionado no hay fichas de daño')
        await toca("ficha(2)");r=await ev("(()=>{const p=pv(),id=z=>z.id;return {n:Object.values(p).filter(x=>x).length,nor:p[id(Zc(0))],mar:p[id(Zn('Aullador'))],bli:p[id(Zn('Artillero blindado'))],dob:p[id(Zc(2))],cae:p[id(Zc(1))]}})()")
        chk(r['n']==7 and r['nor'][:2]==[7,''] and r['mar'][:2]==[10,'mas'] and r['bli'][:2]==[5,'menos'] and r['dob'][:2]==[14,'mas'],'al seleccionar al Tirador cada zombi dice lo que perdería: 7 normal, 10▲ el marcado, 5▼ el blindado, 14▲ el de daño doble '+str([r['n'],r['nor'],r['mar'],r['bli'],r['dob']]))
        chk(r['cae'][:2]==[7,'cae'] and re.search('CAE|KILL',r['cae'][2]) and '▲' in r['mar'][2] and '▼' in r['bli'][2],'el que no aguanta el tiro sale en rojo con «CAE»; ▲ y ▼ dicen si es más o menos que su ficha '+str([r['cae'][2],r['mar'][2],r['bli'][2]]))
        await toca("ficha(2)");chk(not any((await ev("pv()")).values()),'al soltarlo se quitan')
        res=[]
        for nom,Z in (('marcado',"Zn('Aullador')"),('blindado',"Zn('Artillero blindado')"),('doble',"Zc(2)"),('normal',"Zc(0)")):
            await monta(",heroe:'fusilero'",pre=PRE);await toca("ficha(2)");d=(await ev("pv()[%s.id]"%Z))[0];h0=await ev("%s.hp"%Z);z=await ev("zf(%s)"%Z);await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(1700);await pg.mouse.move(5,5);res.append((nom,d,h0-await ev("%s.hp"%Z)))
        chk(all(d==q for _,d,q in res),'y es lo que de verdad quita al disparar '+str(res))
        await monta(",heroe:'fusilero',puesto:1",pre="C.mesa.find(u=>u.s.id===1).s.rg='D'");await toca("ficha(1)");r=await ev("(()=>{const p=pv(),g=CAMP.C.grupos.filter(g=>g.some(x=>x.hp>0));return [g[0].map(z=>p[z.id][0]),g[1].map(z=>p[z.id][0]),mon(1)]})()")
        chk(set(r[0])=={3} and set(r[1])=={2} and r[2]==['2',False],'lo que depende de a quién le tire (el +1 de flanco) sale en el zombi, no en la ficha: Señalero 2, y 3▲ contra la agrupación de su lado '+str(r))
        d=(await ev("pv()[CAMP.C.grupos[0][0].id]"));h0=await ev("CAMP.C.grupos[0][0].hp");z=await ev("zf(CAMP.C.grupos[0][0])");await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(1700);await pg.mouse.move(5,5);h1=await ev("CAMP.C.grupos[0][0].hp");chk(d[:2]==[3,'mas'] and h0-h1==3,'y pega esos 3 '+str([d,h0,h1]))
        await monta(",heroe:'fusilero'");await toca("ficha(4)");r=await ev("(()=>{const p=pv(),b=Zn('Artillero blindado').id;return [Object.keys(p).filter(k=>k!==b).map(k=>p[k][0]),p[b]]})()");chk(r[0]==[2]*6 and r[1][:2]==[0,'menos'],'el Camillero seleccionado enseña los 2 de su pistola, y que al blindado no le hace nada: «%s»'%r[1][2])
        await monta(",heroe:'fusilero'",pre="C.mando=0");await toca("ficha(2)");chk(not any((await ev("pv()")).values()),'sin Mando no puede atacar: no promete daño')
        await monta(",heroe:'fusilero'",pre="C.bono3=1");await toca("ficha(2)");await pg.wait_for_timeout(200);r=await ev("[CAMP.C.bono3,CAMP.C.bonoUso||0]");chk(r==[1,0],'enseñar los números no gasta el +2 '+str(r))
        # ---------------- con la flecha ----------------
        sec='[Flecha]';await monta(",heroe:'fusilero'",pre=PRE);f=await ev("ficha(1)");z=await ev("zf(Zn('Aullador'))");ida=await ev("Zn('Aullador').id");r=await arrastra(f,z)
        chk(len([x for x in r[0].values() if x])==7 and r[1] and r[1][:2]==[5,'mas'] and r[0][ida][3]=='none','al arrastrar la flecha salen las fichas y la del apuntado sube arriba de su ficha, encima de la flecha: «%s»'%(r[1] and r[1][2]))
        chk(not any((await ev("pv()")).values()) and await ev("placa()") is None,'al cancelar se quita todo')
        g=await ev("(()=>{const f=ficha(1),z=zf(Zn('Aullador'));return [f.cx,f.cy,z.cx,z.cy]})()");await pg.mouse.move(g[0],g[1]);await pg.mouse.down()
        for i in range(1,10):await pg.mouse.move(g[0]+(g[2]-g[0])*i/9,g[1]+(g[3]-g[1])*i/9)
        await pg.wait_for_timeout(300);pos=await ev("(()=>{const p=document.querySelector('#cDano rect').getBoundingClientRect(),t=document.querySelector('#camp .cTab [data-id=\"'+Zn('Aullador').id+'\"]'),r=t.getBoundingClientRect(),b=t.querySelector('b').getBoundingClientRect();return [p.bottom<=b.top+2,p.top>=0,Math.abs((p.left+p.right)/2-(r.left+r.right)/2)<2]})()")
        h0=await ev("Zn('Aullador').hp");await pg.mouse.up();await pg.wait_for_timeout(1700);h1=await ev("Zn('Aullador').hp");chk(pos==[True,True,True] and h0-h1==5,'la placa queda centrada arriba, sin tapar el nombre ni salirse de la pantalla, y el tiro quita lo que decía '+str([pos,h0,h1]))
        await monta(",heroe:'fusilero'",pre=PRE+";Zc(1).hp=2");f=await ev("ficha(1)");z=await ev("zf(Zc(1))");r=await arrastra(f,z);chk(r[1] and r[1][1]=='cae' and re.search('CAE|KILL',r[1][2]),'si lo mata, la placa lo dice: «%s»'%(r[1] and r[1][2]))
        sec='[Mira]';await monta(",heroe:'fusilero'",pre=PRE);f=await ev("ficha(2)");z=await ev("zf(Zn('Aullador'))");await pg.mouse.move(f['cx'],f['cy']);await pg.mouse.down()
        for i in range(1,10):await pg.mouse.move(f['cx']+(z['cx']-f['cx'])*i/9,f['cy']+(z['cy']-f['cy'])*i/9)
        await pg.wait_for_timeout(350);r=await ev("[document.querySelector('#cMira .lec').textContent,pv()[Zn('Aullador').id],placa(),document.querySelectorAll('#cMira .esc .pv').length,Object.values(pv()).filter(x=>x&&x[3]!=='none').length]");await pg.mouse.move(40,700);await pg.mouse.up();await pg.wait_for_timeout(250)
        chk(re.search(r'· 10 ',r[0]) and r[1][3]=='none' and r[2] is None and r[3]==0 and r[4]==6,'con la mira, el apuntado lo dice la lectura (sin ficha doble ni copias dentro de la lente) y los demás siguen con la suya '+str(r))
        # ---------------- armas de agrupación ----------------
        sec='[Área]';await monta(",heroe:'fusilero',cl:{5:'granadero'}",pre="Zn('Aullador').marca=1;Zc(1).quema=2");gi=await ev("CAMP.C.grupos.findIndex(g=>g.includes(Zn('Aullador')))");ids=await ev("CAMP.C.grupos[%d].map(z=>z.id)"%gi)
        f=await ev("ficha(5)");z=await ev("zf(CAMP.C.grupos[%d][1])"%gi);h0=await ev("CAMP.C.grupos[%d].map(z=>z.hp)"%gi);r=await arrastra(f,z,True);h1=await ev("%s.map(id=>CAMP.vivos().find(z=>z.id===id).hp)"%json.dumps(ids));d=[r[0][i][0] for i in ids]
        chk(d==[a-c for a,c in zip(h0,h1)] and len(set(d))>=2 and r[1] is None and await ev("mon(5)")==['4',False],'con la granada cada zombi de la agrupación dice lo suyo (el marcado +3, el que arde +2) y es lo que pierde '+str([d,h0,h1]))
        await monta(",heroe:'fusilero',cl:{5:'granadero'}");bg=await ev("CAMP.vivos().filter(z=>z.prov>0).map(z=>z.id)");await toca("ficha(5)");r=await ev("pv()");chk(len(bg)>0 and all(r[i][:2]==[5,'mas'] for i in bg) and all(v[0]==4 for k,v in r.items() if k not in bg),'los que jaló la bengala están juntos: la granada les hace 5▲; a los demás, 4 '+str([len(bg),sorted(set(v[0] for v in r.values()))]))
        # ---------------- la carta de arma del héroe ----------------
        sec='[Carta]';await monta(",heroe:'fusilero'","['garand','mun10']",pre=PRE);c=await ev("carta('garand')");await pg.mouse.click(c['cx'],c['cy']);await pg.wait_for_timeout(350);await pg.mouse.move(5,5);await pg.wait_for_timeout(250)
        r=await ev("(()=>{const p=pv();return [CAMP.C.sel&&CAMP.C.sel.t,p[Zc(0).id],p[Zn('Aullador').id],p[Zn('Artillero blindado').id]]})()");chk(r[0]=='c' and r[1][:2]==[4,''] and r[2][:2]==[7,'mas'] and r[3][:2]==[2,'menos'],'con tu Garand seleccionado también: 4, 7▲ al marcado y 2▼ al blindado '+str(r))
        h0=await ev("Zn('Aullador').hp");z=await ev("zf(Zn('Aullador'))");await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(1700);h1=await ev("Zn('Aullador').hp");chk(h0-h1==7,'y el disparo quita esos 7 %s → %s'%(h0,h1))
        # ---------------- no estorba ----------------
        sec='[Limpio]';await monta(",heroe:'fusilero'");await ev("CAMP.turbo=true;CAMP.C.sel={t:'u',i:CAMP.C.mesa.findIndex(u=>u.s.id===2)};CAMP.pintar()");r=await ev("Object.values(pv()).filter(x=>x).length");await ev("CAMP.turbo=false;CAMP.C.sel=null;CAMP.pintar()");chk(r==0,'al bot (modo rápido) no le pinta nada')
        await monta(",heroe:'fusilero',cl:{5:'granadero'}");await toca("ficha(5)");z=await ev("zf(Zc(0))");await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(250);r=[await ev("CAMP.ocupado"),await ev("Object.values(pv()).filter(x=>x).length")];await pg.wait_for_timeout(2600);chk(r==[True,0],'mientras corre el ataque no hay fichas viejas en la mesa '+str(r))
        await pg.close()
        # ---------------- celular ----------------
        sec='[Dedo]';ctx=await b.new_context(viewport=dict(width=844,height=390),has_touch=True,is_mobile=True);pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.tap('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(UT);await ev(MIO)
        await ev("listo(['mun10'],{%s,heroe:'fusilero'})"%G);await ev("(()=>{CAMP.P.plantel.find(s=>s.id===2).rg='D';Zn('Aullador').marca=1;Zc(2).doble=1;Zc(1).hp=6;CAMP.C.bono3=1;CAMP.pintar()})()");await pg.wait_for_timeout(450)
        f=await ev("ficha(2)");await pg.touchscreen.tap(f['cx'],f['cy']);await pg.wait_for_timeout(400)
        r=await ev("""[...document.querySelectorAll('#camp .cTab>.cZ [data-a="z"]')].map(e=>{const p=e.querySelector('.pv');if(!p)return null;const a=p.getBoundingClientRect(),t=e.getBoundingClientRect(),q=e.querySelector('.bd.atq').getBoundingClientRect(),v=e.querySelector('.bd.vid').getBoundingClientRect();return [a.left>=q.right-a.width*.18,a.right<=v.left+a.width*.18,a.left>=t.left&&a.right<=t.right,Math.round(a.height)]})""")
        chk(len(r)==7 and all(x and x[0] and x[1] and x[2] for x in r),'en el celular, al tocar a un soldado las fichas caben entre el ataque y la vida de cada zombi '+str([x[3] for x in r if x]))
        r=await ev("[mon(2),Object.values(pv()).map(x=>x[0]).sort((a,b)=>a-b).join()]");chk(r[0]==['9',True] and r[1]=='7,9,9,9,9,12,18','con sus números: el Tirador con el +2 marca 9 y los zombis 9, 12▲, 18▲, 7▼ '+str(r))
        await ctx.close()
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
