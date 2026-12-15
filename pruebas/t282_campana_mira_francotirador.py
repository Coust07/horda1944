# 15-dic: la mira de francotirador (diseño del paquete de Raúl «Código y diseño mira»). Para el Tirador y el Springfield de
# Becker la flecha se cambia por una lente que sigue al dedo, aumenta a los zombis y enmarca en ámbar al apuntado.
import asyncio,sys,re,io,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
aqui=lambda n:io.open(__file__.replace('t282_campana_mira_francotirador',n),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
G="g:[['Caminante'],['Enfermera infectada','Caminante','Portador'],['Aullador','Caminante']],form:{1:0,3:1,5:2,2:3,4:4}"
LEE="""(()=>{const m=document.querySelector('#cMira'),on=!!m&&m.style.display!=='none',r=on?m.getBoundingClientRect():null,e=on?m.querySelector('.esc'):null;
 return {on,txt:on?m.querySelector('.lec').textContent:null,fijo:on&&m.classList.contains('fijo'),pto:on?m.querySelector('.pto').getAttribute('fill'):null,cx:on?r.left+r.width/2:0,cy:on?r.top+r.height/2:0,d:on?r.width:0,
  marco:[...document.querySelectorAll('#camp .cTab .ft.cmira')].map(x=>x.dataset.id),copia:on?m.querySelectorAll('.esc .ft').length:0,esc:on?getComputedStyle(e).transform:null,
  flecha:document.querySelector('#cFlecha').classList.contains('modo-mira'),oscuro:document.querySelector('#camp').classList.contains('mirando'),mueve:document.querySelector('#cFlecha').classList.contains('mueve')}})()"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        pg=await b.new_page(viewport=dict(width=1141,height=898));pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(UT)
        async def lleva(o,x,y,suelta=False,pasos=9):
            await pg.mouse.move(o['cx'],o['cy']);await pg.mouse.down()
            for i in range(1,pasos+1):await pg.mouse.move(o['cx']+(x-o['cx'])*i/pasos,o['cy']+(y-o['cy'])*i/pasos)
            await pg.wait_for_timeout(350);r=await ev(LEE)
            if suelta:await pg.mouse.up()
            else:
                await pg.mouse.move(40,880);await pg.mouse.up()
            await pg.wait_for_timeout(250);return r
        async def monta(extra='',mano="['mun10']"):
            await ev("listo(%s,{%s%s})"%(mano,G,extra));await ev("(()=>{CAMP.P.plantel.find(s=>s.id===2).rg='D';CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(500)
            return await ev("ficha(2)"),await ev("CAMP.C.grupos[1].map(z=>zf(z))"),await ev("CAMP.C.grupos[1].map(z=>z.id)")
        sec='[Tirador]';f,zs,ids=await monta()
        x,y=zs[1]['cx']+8,zs[1]['y']+zs[1]['h']*.4;r=await lleva(f,x,y)
        chk(r['on'] and r['flecha'] and r['oscuro'] and abs(r['cx']-x)<1.5 and abs(r['cy']-y)<1.5,'al apuntar sale la lente en el dedo, sin flecha, y la fila de zombis se oscurece un poco '+str([r['on'],r['flecha'],r['oscuro'],round(r['cx']-x,1),round(r['cy']-y,1)]))
        chk(r['marco']==[ids[1]] and r['fijo'] and r['pto']=='#ffa849' and re.search(r'· 7 ',r['txt'] or ''),'con blanco: marco ámbar en la ficha, punto ámbar y la lectura con el zombi y su daño: «%s»'%r['txt'])
        u=await ev("Math.min(innerWidth/66.7,innerHeight/37.5)");chk(abs(r['d']-7.4*u)<1 and r['copia']>=6 and 'matrix(1.48' in (r['esc'] or ''),'la lente mide 7.4 de ancho y lleva dentro la fila de zombis aumentada ×1.48 '+str([round(r['d'],1),r['copia'],(r['esc'] or '')[:22]]))
        # la geometría del aumento: el punto bajo el dedo queda en el centro de la lente
        await pg.mouse.move(f['cx'],f['cy']);await pg.mouse.down()
        for i in range(1,10):await pg.mouse.move(f['cx']+(zs[2]['cx']-f['cx'])*i/9,f['cy']+(zs[2]['cy']-f['cy'])*i/9)
        await pg.wait_for_timeout(300)
        g=await ev("(()=>{const m=document.querySelector('#cMira'),r=m.getBoundingClientRect(),reales=[...document.querySelectorAll('#camp .cTab>.cZ .ft')],k=reales.findIndex(e=>e.dataset.id==='%s'),c=m.querySelectorAll('.esc .ft')[k].getBoundingClientRect(),o=reales[k].getBoundingClientRect();return [r.left+r.width/2-(c.left+c.width/2),r.top+r.height/2-(c.top+c.height/2),c.width/o.width]})()"%ids[2])
        await pg.mouse.move(40,880);await pg.mouse.up();await pg.wait_for_timeout(250)
        chk(abs(g[0])<2 and abs(g[1])<2 and abs(g[2]-1.48/1.04)<.08,'apuntando al centro de una ficha, su copia aumentada queda centrada en la lente '+str([round(v,2) for v in g]))
        r=await lleva(f,zs[2]['x']+zs[2]['w']+70,zs[2]['cy']+170)
        chk(r['on'] and not r['fijo'] and r['marco']==[] and r['pto']=='#fff3cf' and re.search(r'Sin blanco|No target',r['txt'] or ''),'sin blanco: lente oscura, punto marfil y «%s»'%r['txt'])
        h0=await ev("[CAMP.C.grupos[1][1].hp,CAMP.C.muni]");await lleva(f,zs[1]['cx'],zs[1]['cy'],True);await pg.wait_for_timeout(1500)
        r=await ev("[CAMP.C.grupos[1][1].hp,CAMP.C.muni,CAMP.C.mesa.find(u=>u.s.id===2).usado,!!document.querySelector('#cMira')&&document.querySelector('#cMira').style.display!=='none',document.querySelector('#camp').classList.contains('mirando')]")
        chk(r==[h0[0]-7,h0[1]-20,True,False,False],'al soltar sobre el zombi dispara: 7 de bala, gasta 20, y la lente se va '+str([h0,r]))
        f,zs,ids=await monta();h0=await ev("[CAMP.vivos().map(z=>z.hp).join(),CAMP.C.muni,CAMP.C.mando]");await lleva(f,zs[2]['x']+zs[2]['w']+70,zs[2]['cy']+170,True);await pg.wait_for_timeout(500)
        r=await ev("[CAMP.vivos().map(z=>z.hp).join(),CAMP.C.muni,CAMP.C.mando,CAMP.C.mesa.find(u=>u.s.id===2).usado]");chk(r[:3]==h0 and not r[3],'soltar sin blanco cancela: no gasta munición ni Mando '+str(r[1:]))
        sec='[Mover]';f,zs,ids=await monta();f4=await ev("ficha(4)");p0=await ev("CAMP.C.mesa.find(u=>u.s.id===2).pos")
        r=await lleva(f,f4['cx'],f4['cy'],True);await pg.wait_for_timeout(500);p1=await ev("CAMP.C.mesa.find(u=>u.s.id===2).pos")
        chk(not r['on'] and r['mueve'] and p1!=p0,'arrastrarlo a otro puesto sigue moviéndolo, con la flecha azul y sin lente (puesto %s → %s)'%(p0,p1))
        sec='[Otros]';f,zs,ids=await monta();f1=await ev("ficha(1)");r=await lleva(f1,zs[1]['cx'],zs[1]['cy'])
        chk(not r['on'] and not r['flecha'] and not r['oscuro'],'el Señalero sigue con su flecha: la mira es solo de francotiradores')
        sec='[Becker]';f,zs,ids=await monta(",heroe:'francotirador'","['garand','mun10']");c=await ev("carta('garand')");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('garand')")
        h0=await ev("[CAMP.C.grupos[1][1].hp,CAMP.C.muni]");r=await lleva(c,zs[1]['cx'],zs[1]['cy'],True,10);await pg.wait_for_timeout(1500);h1=await ev("[CAMP.C.grupos[1][1].hp,CAMP.C.muni]")
        chk(r['on'] and r['marco']==[ids[1]] and re.search(r'· 6 ',r['txt'] or '') and h1==[h0[0]-6,h0[1]-20],'el Springfield de Becker apunta con la misma mira y pega lo que dice: «%s», %s → %s'%(r['txt'],h0,h1))
        f,zs,ids=await monta(",heroe:'fusilero'","['garand','mun10']");c=await ev("carta('garand')");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('garand')")
        r=await lleva(c,zs[1]['cx'],zs[1]['cy'],False,10);chk(not r['on'],'el Garand de Sánchez sigue con flecha')
        sec='[Lectura]'
        async def apunta(o,z,suelta):
            await pg.mouse.move(o['cx'],o['cy']);await pg.mouse.down()
            for i in range(1,10):await pg.mouse.move(o['cx']+(z['cx']-o['cx'])*i/9,o['cy']+(z['cy']-o['cy'])*i/9)
            await pg.wait_for_timeout(350);t=await ev("(()=>{const m=document.querySelector('#cMira');return m&&m.style.display!=='none'?m.querySelector('.lec').textContent:''})()")
            if suelta:await pg.mouse.up()
            else:
                await pg.mouse.move(40,880);await pg.mouse.up()
            await pg.wait_for_timeout(1500 if suelta else 250);m=re.search(r'· (\d+) ',t or '');return int(m.group(1)) if m else None
        res=[]
        for nom,pre in (('normal',''),('marcado','z.marca=1'),('doble','z.doble=1'),('suprimido','z.supr=1'),('blindado','')):
            GG=G.replace("'Portador'","'Artillero blindado'") if nom=='blindado' else G
            Z="CAMP.vivos().find(z=>z.n==='Artillero blindado')" if nom=='blindado' else "CAMP.C.grupos[1][1]"
            await ev("listo(['mun10'],{%s})"%GG);await ev("(()=>{CAMP.P.plantel.find(s=>s.id===2).rg='D';const z=%s;%s;CAMP.pintar()})()"%(Z,pre));await pg.mouse.move(5,5);await pg.wait_for_timeout(450)
            f=await ev("ficha(2)");z=await ev("zf(%s)"%Z);h0=await ev("%s.hp"%Z);d=await apunta(f,z,True);h1=await ev("%s.hp"%Z);res.append((nom,d,h0-h1))
        chk(all(d is not None and d==q for _,d,q in res) and len(set(d for _,d,_ in res))==5,'la lectura dice lo que de verdad quita: normal, marcado (+3), blanco doble (×2), suprimido (+2) y blindado (−2) '+str(res))
        await ev("listo(['mun10'],{%s,heroe:'fusilero'})"%G);await ev("(()=>{CAMP.P.plantel.find(s=>s.id===2).rg='D';CAMP.C.bono3=1;CAMP.C.bonoUso=0;CAMP.P.sin={};CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(450)
        f=await ev("ficha(2)");z=await ev("zf(CAMP.C.grupos[1][1])");d=await apunta(f,z,False);r=await ev("[CAMP.C.bono3,CAMP.C.bonoUso||0,Object.keys(CAMP.P.sin||{}).join()]")
        chk(r==[1,0,''],'apuntar y arrepentirse no gasta el +2 de Sánchez ni descubre sinergias '+str([d,r]))
        h0=await ev("CAMP.C.grupos[1][1].hp");d2=await apunta(f,z,True);r=await ev("[CAMP.C.grupos[1][1].hp,CAMP.C.bono3]");chk(d2==d and h0-r[0]==d and r[1]==0,'y al disparar sí lo gasta, con el daño que decía la lectura '+str([d,h0,r]))
        await ev("listo(['mun10'],{%s,heroe:'francotirador'})"%G);await ev("(()=>{CAMP.T.pasiva=1;CAMP.P.plantel.find(s=>s.id===2).rg='D';CAMP.C.balaR=0;CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(450)
        f=await ev("ficha(2)");z=await ev("zf(CAMP.C.grupos[1][1])");d=await apunta(f,z,False);b0=await ev("CAMP.C.balaR||0");h0=await ev("CAMP.C.grupos[1][1].hp");d2=await apunta(f,z,True);r=await ev("[CAMP.C.grupos[1][1].hp,CAMP.C.balaR||0]");await ev("CAMP.T.pasiva=0")
        chk(b0==0 and d2==d and h0-r[0]==d and r[1]==1,'con Becker, apuntar no gasta su primera bala (+2): la gasta el disparo '+str([d,b0,h0,r]))
        await ev("listo(['mun10'],{%s,heroe:'fusilero',cl:{5:'escopetero'}})"%G);await ev("(()=>{CAMP.C.bono3=1;CAMP.C.bonoUso=0;CAMP.P.sin={};CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(450)
        f5=await ev("ficha(5)");z=await ev("zf(CAMP.C.grupos[2][0])");await pg.mouse.move(f5['cx'],f5['cy']);await pg.mouse.down()
        for i in range(1,10):await pg.mouse.move(f5['cx']+(z['cx']-f5['cx'])*i/9,f5['cy']+(z['cy']-f5['cy'])*i/9)
        await pg.wait_for_timeout(300);ab=await ev("document.querySelector('#cFlecha').classList.contains('modo-esc')");await pg.mouse.move(40,880);await pg.mouse.up();await pg.wait_for_timeout(250)
        r=await ev("[CAMP.C.bono3,CAMP.C.bonoUso||0,Object.keys(CAMP.P.sin||{}).join()]");chk(ab and r==[1,0,''],'lo mismo con el abanico de la escopeta: apuntar no gasta el +2 ni descubre «flanco» '+str([ab,r]))
        sec='[Repintado]';f,zs,ids=await monta()
        await pg.mouse.move(f['cx'],f['cy']);await pg.mouse.down()
        for i in range(1,8):await pg.mouse.move(f['cx']+(zs[1]['cx']-f['cx'])*i/7,f['cy']+(zs[1]['cy']-f['cy'])*i/7)
        await pg.wait_for_timeout(250);await ev("(()=>{document.querySelector('#cMira .esc').firstElementChild.setAttribute('data-vieja','1');CAMP.pintar()})()")
        await pg.mouse.move(zs[1]['cx']+3,zs[1]['cy']+2);await pg.wait_for_timeout(200);r=await ev(LEE);v=await ev("!!document.querySelector('#cMira .esc [data-vieja]')");h0=await ev("CAMP.C.grupos[1][1].hp")
        chk(r['on'] and r['copia']>=5 and r['marco']==[ids[1]] and not v,'si la mesa se repinta mientras apuntas, la lente sigue ahí con una copia nueva de los zombis '+str([r['on'],r['copia'],v]))
        await pg.mouse.up();await pg.wait_for_timeout(1500);h1=await ev("CAMP.C.grupos[1][1].hp");chk(h1==h0-7,'y el disparo sale igual %s → %s'%(h0,h1))
        await pg.close()
        # ---------------- con el dedo ----------------
        sec='[Dedo]';ctx=await b.new_context(viewport=dict(width=844,height=390),has_touch=True,is_mobile=True);pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.tap('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev(UT)
        cdp=await ctx.new_cdp_session(pg)
        async def toca(tipo,x=0,y=0):await cdp.send('Input.dispatchTouchEvent',dict(type=tipo,touchPoints=[] if tipo=='touchEnd' else [dict(x=x,y=y,id=1)]))
        await ev("listo(['mun10'],{%s})"%G);await ev("(()=>{CAMP.P.plantel.find(s=>s.id===2).rg='D';CAMP.pintar()})()");await pg.wait_for_timeout(500)
        f=await ev("ficha(2)");zs=await ev("CAMP.C.grupos[1].map(z=>zf(z))");ids=await ev("CAMP.C.grupos[1].map(z=>z.id)");u=await ev("Math.min(innerWidth/66.7,innerHeight/37.5)")
        dx,dy=zs[1]['cx'],zs[1]['cy']+5*u;await toca('touchStart',f['cx'],f['cy'])
        for i in range(1,9):await toca('touchMove',f['cx']+(dx-f['cx'])*i/8,f['cy']+(dy-f['cy'])*i/8)
        await pg.wait_for_timeout(350);r=await ev(LEE);h0=await ev("[CAMP.C.grupos[1][1].hp,CAMP.C.muni]")
        chk(r['on'] and abs(r['cx']-dx)<1.5 and abs(r['cy']-(dy-5*u))<1.5 and r['marco']==[ids[1]],'con el dedo la lente va 5 de alto arriba de él, para que no la tape, y apunta con su centro '+str([round(r['cx']-dx,1),round(r['cy']-dy,1),r['marco']]))
        await toca('touchEnd');await pg.wait_for_timeout(1500);h1=await ev("[CAMP.C.grupos[1][1].hp,CAMP.C.muni]");chk(h1==[h0[0]-7,h0[1]-20],'y al soltar dispara al que marcaba la lente %s → %s'%(h0,h1))
        await ctx.close()
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
