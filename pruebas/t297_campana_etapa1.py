# 16-dic: ETAPA 1 «elegir importa» (doc «Familias al máximo»): gustos de combate, reserva de 1, bengala verde (relevo),
# «conviene llevar» y elegir a tus 5 iniciales. Con ?prueba las perillas vienen apagadas; aquí se prenden a mano.
import asyncio,sys,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
PRE="""window.ON=o=>Object.assign(CAMP.T,{gusto:1,resv:1,rel:1,conv:1,elige5:0,rangos:1,caracter:0},o||{});
window.arma=async(grupos,form,o)=>{o=o||{};CAMP.turbo=true;CAMP.T.puesto=0;CAMP.T.grave=0;CAMP.nueva();const P=CAMP.P;
 (o.mas||[]).forEach(a=>P.plantel.push(CAMP.sold(...a)));if(o.pre)o.pre(P);CAMP.salir();P.plantel.forEach(s=>{s.hp=s.hpMax=30;s.pr=['x1','x2','x3']});
 if(o.gp)for(const k in o.gp)P.plantel.find(s=>s.id==k).gp=o.gp[k];
 await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C;
 C.olas=[grupos.map(g=>g.map(n=>CAMP.zom(n,false))),[]];C.grupos=C.olas[0];C.todos=[];
 if(o.informe)return true;
 for(const k in C.form)delete C.form[k];Object.assign(C.form,form);C.orden=Object.keys(form).map(Number);await CAMP.empezar();
 while(C.cola.length)await CAMP.entra(C.cola.shift());
 C.grupos.flat().forEach(z=>{z.prov=0;z.hp=z.max=60});C.mesa.forEach(u=>{u.fijo=0;u.blind=0;u.oculto=false});C.muni=200;C.mando=3;return true};
window.un=id=>CAMP.C.mesa.find(u=>u.s.id===id);window.S=id=>CAMP.P.plantel.find(s=>s.id===id);
window.suma=u=>CAMP.porqueD(u).reduce((t,r)=>t+(typeof r[0]==='number'?r[0]:+String(r[0]).replace('−','-')),0);0"""
TODOS="{1:0,3:1,5:2,2:3,4:4}"   # 1 Miller señalero · 2 Kaminski tirador · 3 Dupree escopetero · 4 Luján camillero · 5 El Viejo zapador
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=844,height=390));pg=await ctx.new_page();errs=[]
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(PRE);ev=pg.evaluate
        # ---------- 0 con ?prueba todo viene apagado ----------
        t=await ev("['gusto','resv','rel','conv','elige5'].map(k=>CAMP.T[k])");chk(t==[0,0,0,0,0],'con ?prueba las cinco perillas vienen apagadas '+str(t))
        # ---------- 1 gustos de combate ----------
        r=await ev("(()=>{CAMP.turbo=true;const o=[];for(let i=0;i<60;i++){CAMP.nueva();CAMP.P.plantel.forEach(s=>o.push([s.cl,s.gp]))}return o})()")
        chk(all(g in (0,1,2,3,4) for c,g in r),'todo soldado nace con puesto preferido')
        chk(all(g<3 for c,g in r if c in('escopetero','zapador','lanzallamas')),'los que solo atacan desde el frente prefieren un puesto del frente')
        chk(len(set(g for c,g in r if c=='tirador'))==5,'el Tirador puede preferir cualquiera de los cinco')
        await ev("ON()");await ev(f"arma([['Caminante']],{TODOS},{{gp:{{2:3,3:1,4:4,5:2,1:0}}}})")
        d=await ev("(()=>{const f=()=>[CAMP.dano(un(2),7,'bala'),CAMP.dano(un(3),6,'bala'),CAMP.dano(un(5),3,'filo'),CAMP.dano(un(4),2,'bala'),CAMP.dano(un(1),2,'bala')],a=f();CAMP.T.gusto=0;const b=f();CAMP.T.gusto=1;return [a,b,suma(un(2)),suma(un(3))]})()")
        chk(d[0][:2]==[d[1][0]+1,d[1][1]+1] and d[2]==d[0][0] and d[3]==d[0][1],'en su puesto, Tirador y Escopetero hacen 1 más que sin la regla, y su porqué cuadra '+str(d))
        chk(d[0][2:]==d[1][2:],'Zapador, Camillero y Señalero no ganan daño en su puesto '+str(d[0][2:]))
        h=await ev("[1,4,5,2,3].map(i=>[S(i).hp,S(i).hpMax,S(i).gx||0])")
        chk(h==[[32,32,2],[32,32,2],[32,32,2],[30,30,0],[30,30,0]],'Zapador, Camillero y Señalero entran con 2 más de vida; los demás no '+str(h))
        r=await ev("(()=>{const C=CAMP.C;C.mando=3;C.movio=false;const a=CAMP.mover(un(2),0);return [a,CAMP.dano(un(2),7,'bala'),suma(un(2)),S(1).hp,S(1).hpMax,S(1).gx||0,un(1).pos]})()")
        chk(r==[True,7,7,30,30,0,3],'fuera de su puesto el Tirador pierde el +1, y el Señalero que cambió con él pierde la vida extra '+str(r))
        r=await ev("(()=>{const C=CAMP.C;C.mando=3;C.movio=false;CAMP.mover(un(2),3);return [CAMP.dano(un(2),7,'bala'),S(1).hp,S(1).hpMax,un(1).pos]})()")
        chk(r==[8,30,30,0],'de vuelta en su puesto el Tirador recupera el +1; la vida extra del Señalero no se da dos veces '+str(r))
        r=await ev("(()=>{S(4).hp=20;CAMP.gxLimpia();return [S(4).hp,S(4).hpMax,S(5).hp,S(5).hpMax,CAMP.P.plantel.some(s=>s.gx)]})()")
        chk(r==[20,30,30,30,False],'al acabar la pelea se quita la vida extra: el herido se queda como estaba y el sano vuelve a su máximo '+str(r))
        # arma de agrupación y pasiva rara
        await ev(f"arma([['Caminante']],{{6:1,2:3}},{{mas:[['Rossi','ametrallador','D']],gp:{{6:1,2:3}}}})")
        d=await ev("[CAMP.dArea(un(6)),suma(un(6))]");chk(d==[3,3],'Ametrallador en su puesto: ráfaga de 3 y su porqué cuadra '+str(d))
        d=await ev("(()=>{S(2).pr[0]='sulugar';S(2).rg='C';const a=CAMP.dano(un(2),7,'bala'),b=suma(un(2));S(2).rg='D';return [a,b,CAMP.dano(un(2),7,'bala')]})()")
        chk(d==[10,10,8],'«En su sitio» duplica el bono (rango C: 7+1 de rango+2) y solo cuando ya se abrió '+str(d))
        await ev(f"arma([['Caminante']],{{4:4,2:3}},{{gp:{{4:4,2:3}},pre:P=>0}})")
        r=await ev("(async()=>{CAMP.T.gusto=0;const a=CAMP.dano(un(2),7,'bala');CAMP.T.gusto=1;return a})()");chk(r==7,'con la perilla apagada no hay bono')
        r=await ev("(()=>{let n=0,a=0;CAMP.turbo=true;for(let i=0;i<400;i++){CAMP.nueva();CAMP.P.plantel.forEach(s=>{if(s.pr&&s.pr[0]==='sulugar'){n++;if(CAMP.CL[s.cl].area)a++}})}return [n,a]})()")
        chk(40<r[0]<320 and r[1]==0,'la pasiva rara sale poco (de 2,000 soldados: %d) y nunca a un arma de agrupación'%r[0])
        # el bot acomoda por gusto sin mandar atrás a uno de frente
        r=await ev(f"(async()=>{{await arma([['Caminante']],{TODOS},{{informe:1,gp:{{1:3,2:0,3:1,4:4,5:2}}}});const C=CAMP.C;Object.assign(C.form,{{1:0,2:3,3:1,4:4,5:2}});CAMP.botGusto();return C.form}})()")
        chk(r=={'1':3,'2':0,'3':1,'4':4,'5':2},'el bot manda a cada quien a su puesto preferido '+str(r))
        # ---------- 2 reserva de 1 ----------
        await ev("CAMP.turbo=false;CAMP.T.elige5=0;CAMP.nueva();[['Rossi','granadero','C'],['Novak','lanzallamas','D']].forEach(a=>CAMP.P.plantel.push(CAMP.sold(...a)));CAMP.fase='bunker';CAMP.pintar()")
        await pg.click('#mBeta');await pg.wait_for_timeout(300);await ev("CAMP.fase='bunker';CAMP.pintar()")
        t=await pg.inner_text('.cPuerta .bkCab');chk('RESERVA 0/1' in t.upper().replace('\n',' '),'el búnker dice reserva 0/1')
        chk(await pg.locator('.cPuerta .cNota').first.inner_text()!='' and 'reserva' in (await pg.locator('.cPuerta').inner_text()).lower(),'y avisa que puedes llevar a uno más de reserva')
        await pg.click('.cPuerta .ft[data-i="6"]');r=await ev("[CAMP.P.res,CAMP.P.van.length]");chk(r==[6,5],'tocar al sexto lo vuelve reserva '+str(r))
        chk(await pg.locator('.cPuerta .ft.res[data-i="6"] .cin').inner_text()=='RESERVA','y su ficha lleva el letrero RESERVA')
        await pg.click('.cPuerta .ft[data-i="6"]');r=await ev("CAMP.P.res");chk(r is None,'tocarlo otra vez lo quita de reserva')
        await pg.click('.cPuerta .ft[data-i="7"]');await pg.click('.cPuerta .ft[data-i="6"]');r=await ev("[CAMP.P.res,!!CAMP.modal||!!document.querySelector('.cModal')]")
        chk(r==[7,True],'con reserva ocupada, tocar a otro abre su ficha y no cambia nada '+str(r))
        await ev("document.querySelector('.cModal')&&document.querySelector('.cModal').click()")
        await pg.click('[data-a="salir"]');await pg.wait_for_timeout(300)
        r=await ev("(async()=>{const P=CAMP.P;await CAMP.prepararPelea(CAMP.alcanzables()[0].n,'combate',false);return [CAMP.fase,P.res,CAMP.C.orden.length]})()");chk(r==['informe',7,5],'en el informe siguen 5 y la reserva aparte '+str(r))
        await pg.wait_for_timeout(200);chk('Novak' in await pg.inner_text('.cRes'),'el informe muestra a la reserva')
        await pg.click('[data-a="resv"]');await pg.click('.cForm .ft[data-i="3"]');await pg.wait_for_timeout(150)
        r=await ev("(()=>{const P=CAMP.P,C=CAMP.C;return [P.res,P.van.includes(7),P.van.includes(3),C.orden.includes(7),C.orden.includes(3),C.form[7]!=null,C.form[3]==null,P.van.length]})()")
        chk(r==[3,True,False,True,False,True,True,5],'tocar la reserva y a un soldado los cambia: sale, orden y puesto '+str(r))
        await pg.click('.cForm .ft[data-i="2"]');await pg.click('[data-a="resv"]');await pg.wait_for_timeout(150)
        r=await ev("[CAMP.P.res,CAMP.P.van.includes(3)]");chk(r==[2,True],'también al revés: primero el soldado y luego la reserva '+str(r))
        r=await ev("(async()=>{const P=CAMP.P;CAMP.turbo=true;await CAMP.empezar();CAMP.C.grupos=[];CAMP.C.olas=[[]];const pel=S(2).pel;await CAMP.ganar();CAMP.turbo=false;return [S(2).pel,pel,S(3).pel]})()")
        chk(r[0]==r[1] and r[2]==1,'la reserva no pelea: no suma pelea, y el que entró sí '+str(r))
        r=await ev("(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.plantel.push(CAMP.sold('Rossi','granadero','C'));P.res=6;CAMP.salir();S(3).hp=0;S(3).caido=1;await CAMP.prepararPelea(CAMP.alcanzables()[0].n,'combate',false);return [P.van.length,P.van.includes(6),P.res,CAMP.C.resEntra,CAMP.C.orden.includes(6),P.stats.reservas]})()")
        chk(r==[5,True,None,'Rossi',True,1],'si llegas con menos de 5, la reserva entra sola a cubrir la baja '+str(r))
        r=await ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;[['Novak','lanzallamas','D']].forEach(a=>P.plantel.push(CAMP.sold(...a)));P.res=6;CAMP.salir();await CAMP.prepararPelea(CAMP.alcanzables()[0].n,'combate',false);const C=CAMP.C;
          Object.assign(C.form,{1:0,3:1,5:2,2:3,4:4});CAMP.fase='informe';CAMP.resCambia(2);return [C.form[6],C.form[1],C.form[2]==null,Object.values(C.form).sort().join('')]})()""")
        chk(r==[0,3,True,'01234'],'si la reserva solo ataca desde el frente y le tocaría atrás, cambia de puesto con uno que sí alcanza '+str(r))
        # ---------- 3 bengala verde ----------
        r=await ev("(()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;[['Rossi','granadero','C'],['Novak','lanzallamas','D'],['Murphy','ametrallador','B']].forEach(a=>P.plantel.push(CAMP.sold(...a)));P.res=6;const a=CAMP.relQuedan();CAMP.salir();const o=[a,CAMP.relQuedan()];for(const g of 'EDCBAS'){S(1).rg=g;o.push(CAMP.relQuedan())}S(1).rg='D';return o})()")
        chk(r==[0,1,1,1,2,2,3,3],'en el búnker no hay bengala; afuera, 1 con rango E o D, 2 con C o B y 3 con A o S '+str(r))
        r=await ev("(()=>{const P=CAMP.P;S(2).hp=2;const x=CAMP.relHacer(2,8);return [!!x,P.van.includes(8),P.van.includes(2),P.van.indexOf(8),CAMP.relQuedan(),P.stats.relevos,CAMP.relBanca().map(s=>s.id)]})()")
        chk(r==[True,True,False,1,0,1,[2,7]],'el relevo cambia al herido por el del búnker, en su mismo lugar, y gasta la bengala '+str(r))
        r=await ev("(()=>{const x=CAMP.relHacer(3,7);return [!!x,CAMP.P.van.includes(3)]})()");chk(r==[False,True],'sin bengalas no hay relevo '+str(r))
        r=await ev("(()=>{const P=CAMP.P;P.relUso=0;S(1).rg='A';const x=CAMP.relHacer(6,7);return [!!x,P.res,CAMP.relQuedan()]})()");chk(r==[True,7,2],'también se puede relevar a la reserva '+str(r))
        r=await ev("(()=>{const P=CAMP.P;const x=CAMP.relHacer(1,6);return [!!x,CAMP.relQuedan(),!!CAMP.relSen()]})()");chk(r==[True,0,False],'si mandas de regreso al Señalero, ya no quedan bengalas '+str(r))
        r=await ev("(()=>{const P=CAMP.P;CAMP.regresar();P.van=[1,2,3,4,5];CAMP.salir();return [P.relUso,CAMP.relQuedan()]})()");chk(r==[0,3],'cada salida empieza con sus bengalas completas '+str(r))
        # en pantalla: mapa -> botón -> a quién mandas -> quién viene
        await ev("CAMP.turbo=false;CAMP.T.elige5=0;CAMP.nueva();[['Rossi','granadero','C'],['Novak','lanzallamas','D']].forEach(a=>CAMP.P.plantel.push(CAMP.sold(...a)));CAMP.salir()");await pg.wait_for_timeout(300)
        chk('BENGALA VERDE' in (await pg.inner_text('.cPie')).upper(),'el mapa tiene el botón BENGALA VERDE')
        await pg.click('[data-a="relv"]');await pg.wait_for_timeout(150);n=await pg.locator('.cRelF .ft').count();chk(n==5,'primero pregunta a quién mandas de regreso: los 5 que traes (%d)'%n)
        await pg.click('.cRelF .ft[data-i="3"]');await pg.wait_for_timeout(150);n=await pg.locator('.cRelF .ft').count();chk(n==2,'luego quién viene: los 2 del búnker (%d)'%n)
        await pg.click('.cRelF .ft[data-i="7"]');await pg.wait_for_timeout(200);r=await ev("[CAMP.P.van.includes(7),CAMP.P.van.includes(3),CAMP.relQuedan()]");t=await pg.inner_text('.cModal')
        chk(r==[True,False,0] and 'Novak' in t and 'Dupree' in t,'el relevo queda hecho y lo dice: '+t.replace('\n',' ')[:90])
        await pg.click('[data-a="okm"]');await pg.wait_for_timeout(150);chk(await pg.locator('[data-a="relv"]').is_disabled(),'sin bengalas el botón queda apagado')
        # ---------- 4 conviene llevar ----------
        r=await ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;[['Rossi','granadero','C'],['Novak','lanzallamas','D']].forEach(a=>P.plantel.push(CAMP.sold(...a)));P.res=6;CAMP.salir();
          await CAMP.prepararPelea(CAMP.alcanzables()[0].n,'combate',false);const C=CAMP.C;C.olas=[[['Artillero blindado','Portador','Corredor'].map(x=>CAMP.zom(x,false))],[]];C.grupos=C.olas[0];C.inf=C.grupos.flat().map(z=>z.id);
          const det=C.grupos.flat(),a=CAMP.convLinea(det);det.forEach(z=>{P.visto[z.n]=1;P.reac[z.n]=1});const o=CAMP.convDe(det);return [a,Object.keys(o.si).sort(),Object.keys(o.no),CAMP.convLinea(det)]})()""")
        chk(r[0]=='','de enemigos que no conoces no dice nada')
        chk(r[1]==['camillero','granadero','lanzallamas','zapador'] and r[2]==['granadero'],'conocidos: conviene '+str(r[1])+' y mejor no '+str(r[2]))
        chk('CONVIENE LLEVAR' in r[3] and 'MEJOR NO' in r[3] and 'cconv va' in r[3] and 'cconv rs' in r[3] and 'cconv bk' in r[3],'el renglón marca lo que ya llevas, lo que va de reserva y lo que está en el búnker')
        z=await ev("CAMP.convZoom('granadero')");chk('Artillero blindado' in z and 'Portador' in z and 'reserva' in z,'al tocar una familia explica por qué y dónde la tienes')
        # ---------- 5 elegir a tus 5 ----------
        r=await ev("(()=>{CAMP.turbo=false;localStorage.removeItem('nmd1944_campana');CAMP.T.elige5=1;CAMP.nueva();CAMP.pintar();return [CAMP.fase,CAMP.P.plantel.length,localStorage.getItem('nmd1944_campana')]})()")
        chk(r==['inicio',0,None],'una campaña nueva abre en la pantalla de elegir y todavía no guarda nada '+str(r[:2]))
        # 18-dic: pantalla nueva, los dos caminos en la misma pantalla (recomendado a la izquierda, los 8 tipos a la derecha)
        chk(await pg.locator('[data-a="iniRec"]').count()==1 and await pg.locator('.cPan').count()==2,'hay dos caminos: pelotón recomendado y elegir a mis 5')
        chk(await pg.locator('.rej [data-a="iniCl"]').count()==8,'elegir muestra los 8 tipos básicos')
        chk(await pg.locator('[data-a="iniOk"]').is_disabled(),'EMPEZAR está apagado hasta tener 5')
        for c in ('tirador','granadero','lanzallamas','ametrallador','camillero','zapador'): await pg.click(f'.rej [data-id2="{c}"]')
        r=await ev("CAMP.P.inicio.sel");chk(r==['tirador','granadero','lanzallamas','ametrallador','camillero'],'no deja pasar de 5 '+str(r))
        await pg.click('[data-a="iniOk"]');await pg.wait_for_timeout(250)
        r=await ev("(()=>{const P=CAMP.P;return [CAMP.fase,P.plantel.map(s=>s.cl).sort(),P.plantel.every(s=>s.ini===1&&s.rg==='D'&&s.gp!=null),P.van.length,!!localStorage.getItem('nmd1944_campana'),P.inicio]})()")
        chk(r==['bunker',['ametrallador','camillero','granadero','lanzallamas','tirador'],True,5,True,None],'empieza con los 5 elegidos, rango D, marcados como iniciales, y ya guarda '+str(r[1]))
        r=await ev("(()=>{CAMP.nueva();CAMP.pintar();document.querySelector('[data-a=iniRec]').click();const P=CAMP.P;return [CAMP.fase,P.plantel.map(s=>s.cl),P.plantel.map(s=>s.rg).join(''),P.plantel.every(s=>s.ini===1)]})()")
        chk(r==['bunker',['senalero','tirador','escopetero','camillero','zapador'],'DDEDC',True],'el recomendado es el pelotón de siempre '+str(r[1]))
        # ---------- 6 el bot con todo prendido ----------
        R=await ev("""(async()=>{const out=[];ON({caracter:1,enem1:1,botGusto:1,botRel:1});for(let i=0;i<40;i++){CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(900);const P=CAMP.P;r.gx=P.plantel.some(s=>s.gx);r.mal=P.plantel.filter(s=>!s.caido&&(s.hp>s.hpMax||s.hpMax>16||s.hpMax<1)).length;r.dup=new Set(P.van).size!==P.van.length||P.van.includes(P.res);r.rel=P.stats.relevos||0;r.res=P.stats.reservas||0;out.push(r)}return out})()""")
        chk(all(r['fin'] for r in R),'40 campañas del bot con todo prendido terminan')
        chk(not any(r['gx'] or r['mal'] or r['dup'] for r in R),'sin vida extra pegada, sin vidas raras y sin soldados repetidos entre salida y reserva')
        chk(sum(r['res'] for r in R)>0,'el bot usa la reserva (%d veces) y la bengala verde (%d veces)'%(sum(r['res'] for r in R),sum(r['rel'] for r in R)))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:4])
        await b.close()
asyncio.run(main())
