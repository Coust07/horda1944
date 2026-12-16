# 16-dic: EL CUARTEL: tres tipos que no pelean (Radioperador, Mensajero, Cirujano), señales del radio en el mapa, mensajero,
# enfermería y misiones de la banca. Con ?prueba la perilla viene apagada; aquí se prende a mano.
import asyncio,sys,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
PRE="""window.ON=o=>Object.assign(CAMP.T,{cuartel:1,contrato:1,reloj:0,obst:0,gusto:0,resv:0,rel:0,conv:0,elige5:0,rangos:1,caracter:1},o||{});
window.S=id=>CAMP.P.plantel.find(s=>s.id===id);
window.NUE=(mas)=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.nota=[];(mas||[]).forEach(a=>P.plantel.push(CAMP.sold(...a)));return P};
window.FIJO=(v,f)=>{const R=Math.random;Math.random=()=>v;try{return f()}finally{Math.random=R}};0"""
STAFF="[['Okonski','radioperador','C'],['Reid','mensajero','D'],['Tanner','cirujano','D'],['Rossi','granadero','C'],['Novak','lanzallamas','D']]"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=844,height=390));pg=await ctx.new_page();errs=[]
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(PRE);ev=pg.evaluate
        r=await ev("(()=>{const P=NUE();CAMP.salir();CAMP.regresar();return [CAMP.T.cuartel,(P.sen||[]).length,!!CAMP.staffDe('radioperador'),P.toca&&P.toca.cl]})()")
        chk(r[0]==0 and r[1]==0 and r[2] is False and r[3] not in('radioperador','mensajero','cirujano'),'con ?prueba el cuartel viene apagado: sin señales y nadie del cuartel toca la puerta')
        await ev("ON()")
        # ---------- los tres tipos que no pelean ----------
        r=await ev(f"(()=>{{const P=NUE({STAFF});return [6,7,8].map(i=>[S(i).cl,S(i).car,S(i).pr.length,S(i).gp===undefined,CAMP.esStaff(S(i)),CAMP.libreS(S(i))])}})()")
        chk(all(x[1]=='oficio' and x[2]==0 and x[3] and x[4] and not x[5] for x in r),'Radioperador, Mensajero y Cirujano nacen «de oficio», sin pasivas de pelea ni puesto preferido')
        r=await ev("(()=>{const P=CAMP.P;P.van=[1,2,6,7,8];P.res=6;CAMP.salir();return [P.van,P.res,CAMP.relBanca().map(s=>s.id)]})()")
        chk(r[0]==[1,2] and r[1] is None and r[2]==[3,4,5,9,10],'no salen a pelear ni van de reserva, y la bengala verde no los ofrece '+str(r))
        r=await ev("(()=>{const P=NUE();CAMP.salir();CAMP.regresar();const a=P.toca&&P.toca.cl;CAMP.abrirPuerta(true);return [a,P.plantel.some(s=>s.cl==='radioperador'),P.van.length,P.radioYa]})()")
        chk(r[0]=='radioperador' and r[1] and r[3]==1,'el primer día que vuelves toca la puerta un Radioperador '+str(r))
        # ---------- radio y señales ----------
        r=await ev(f"(()=>{{const o={{}};for(const g of 'EDCBAS'){{let n=0,sab=new Set();for(let i=0;i<60;i++){{const P=NUE({STAFF});S(6).rg=g;CAMP.T.senProb=1;FIJO(.9,()=>CAMP.radioDia());n+=P.sen.length;P.sen.forEach(s=>sab.add(s.sabe))}}o[g]=[n/60,[...sab].join('')]}}CAMP.T.senProb=.7;return o}})()")
        chk([r[g][0] for g in 'EDCBAS']==[1,1,1,2,2,3] and [r[g][1] for g in 'EDCBAS']==['0','0','1','1','2','2'],'el rango del Radioperador decide cuántas capta (1,1,1,2,2,3) y qué tanto sabe de ellas (nada, tipo y días, si es falsa) '+str(r))
        r=await ev(f"(()=>{{const P=NUE({STAFF});CAMP.T.senProb=1;for(let d=0;d<9;d++)CAMP.radioDia();CAMP.T.senProb=.7;const M=P.mapa;return [P.sen.length<=4,P.sen.every(s=>{{const n=M.N.find(x=>x.id===s.n);return n&&n.t!=='ini'&&n.t!=='jefe'&&s.mapa===1&&s.fin>P.dia}}),new Set(P.sen.map(s=>s.n)).size===P.sen.length,(P.mis||[]).length<=2]}})()")
        chk(r==[True,True,True,True],'nunca hay más de 4 señales vivas ni 2 misiones, cada una en su casilla y con días contados')
        r=await ev(f"(()=>{{const P=NUE({STAFF});const nd=P.mapa.N.find(n=>n.c===2);P.sen=[{{id:99,t:'lanz',n:nd.id,mapa:1,fin:9,falsa:0,sabe:1}}];P.dia=9;CAMP.radioDia();return [P.sen.filter(s=>s.id===99).length,P.nota.join(' ').includes('se apagó')]}})()")
        chk(r[0]==0 and r[1],'la señal caduca si nadie va y la nota lo dice')
        r=await ev(f"""(()=>{{const P=NUE({STAFF});CAMP.salir();const M=P.mapa,nd=CAMP.alcanzables()[0].n,o=[];
          const pon=(t,f)=>{{P.sen=[{{id:9,t,n:nd.id,mapa:1,fin:99,falsa:f||0,sabe:1}}]}};
          pon('lanz');let q=P.rac;CAMP.llegar(nd);o.push(P.rac-q,P.sen.length);
          pon('ars');q=P.mazo.length;CAMP.llegar(nd);o.push(P.mazo.length-q);
          pon('aux');q=P.plantel.length;FIJO(.99,()=>CAMP.llegar(nd));const s=P.plantel[P.plantel.length-1];o.push(P.plantel.length-q,s.hp<s.hpMax,P.van.includes(s.id));
          pon('lanz',1);q=P.salud;CAMP.llegar(nd);o.push(q-P.salud);
          pon('rel');q=(P.legado||[]).length;CAMP.llegar(nd);o.push((P.legado||[]).length-q,P.stats.senales);return o}})()""")
        chk(r==[4,0,1,1,True,False,2,1,5],'al pasar por la casilla: lanzamiento +4 raciones, arsenal una carta, auxilio un recluta malherido que se va al búnker, falsa −2 de salud, reliquia un amuleto '+str(r))
        r=await ev(f"""(()=>{{const P=NUE({STAFF});CAMP.salir();const nd=CAMP.alcanzables()[0].n;P.sen=[{{id:9,t:'aux',n:nd.id,mapa:1,fin:99,falsa:0,sabe:1}}];FIJO(.01,()=>CAMP.llegar(nd));const s=P.plantel[P.plantel.length-1];return [CAMP.CARACTER[s.car].t,s.carV,s.hp>=1&&s.hp<=s.hpMax]}})()""")
        chk(r==['m',1,True],'el recluta de un auxilio puede llegar con un mal ya conocido '+str(r))
        await ev(f"CAMP.turbo=false;CAMP.T.elige5=0;CAMP.nueva();{STAFF}.forEach(a=>CAMP.P.plantel.push(CAMP.sold(...a)));CAMP.salir();const nd=CAMP.alcanzables()[0].n;CAMP.P.sen=[{{id:9,t:'lanz',n:nd.id,mapa:1,fin:99,falsa:0,sabe:1}},{{id:10,t:'aux',n:CAMP.P.mapa.N.find(n=>n.c===5).id,mapa:1,fin:99,falsa:0,sabe:0}}]")
        await pg.click('#mBeta');await pg.wait_for_timeout(300);await ev("CAMP.fase='mapa';CAMP.pintar()");await pg.wait_for_timeout(300)
        t=await pg.locator('.nd.marca .ob.sen').all_inner_texts();chk(sorted(t)==['LANZAMIENTO','SEÑAL'] and await pg.locator('.nd.marca u.sen').count()==2,'las casillas con señal brillan en amarillo sobre la niebla; si el radio no sabe qué es, solo dice SEÑAL '+str(t))
        # ---------- mensajero ----------
        r=await ev(f"""(()=>{{const P=NUE({STAFF});const M=P.mapa,a=M.N.find(n=>n.c===2),b=M.N.find(n=>n.c===5);const d=[CAMP.msjDias(S(7),a),CAMP.msjDias(S(7),b)];S(7).rg='B';d.push(CAMP.msjDias(S(7),a),CAMP.msjDias(S(7),b));S(7).rg='D';
          P.sen=[{{id:9,t:'lanz',n:a.id,mapa:1,fin:99,falsa:0,sabe:1}}];const k=CAMP.msjManda(9),q=P.rac;P.dia=2;FIJO(.99,()=>CAMP.msjDia());return [d,k,P.sen.length,P.rac-q,!!P.msj,P.nota.join(' ').includes('Reid')]}})()""")
        chk(r==[[1,2,1,1],True,0,4,False,True],'el Mensajero tarda 1 día cerca y 2 lejos (rango B: 1 menos), y vuelve con el lanzamiento '+str(r))
        r=await ev(f"""(()=>{{const o=[];for(const f of [1,0]){{const P=NUE({STAFF});P.sen=[{{id:9,t:'lanz',n:P.mapa.N.find(n=>n.c===2).id,mapa:1,fin:99,falsa:f,sabe:0}}];CAMP.msjManda(9);P.dia=2;FIJO(f?.99:.01,()=>CAMP.msjDia());o.push([!!S(7).caido,P.stats.bajas])}}
          const P=NUE({STAFF});P.sen=[{{id:9,t:'rel',n:P.mapa.N.find(n=>n.c===2).id,mapa:1,fin:99,falsa:0,sabe:0}}];CAMP.msjManda(9);P.dia=2;FIJO(.99,()=>CAMP.msjDia());o.push([!!S(7).caido,P.sen.length,P.nota.join(' ').includes('manos vacías')]);return o}})()""")
        chk(r==[[True,1],[True,1],[False,1,True]],'de una señal falsa no vuelve; en una verdadera también puede perderse; a una reliquia hay que ir tú '+str(r))
        # ---------- enfermería ----------
        r=await ev(f"""(()=>{{const P=NUE({STAFF});[1,2,3,4,5,9,10].forEach(i=>{{S(i).hp=2;S(i).hpMax=10}});P.van=[1,2,3,5,9];CAMP.salir();const a=[S(10).hp];CAMP.regresar();a.push(S(10).hp,S(1).hp);return a}})()""")
        chk(r==[2,8,6],'con un Camillero en el búnker, el que se quedó sana 2 más que los que salieron (6 contra 4) '+str(r))
        r=await ev(f"""(()=>{{const P=NUE({STAFF});const s=S(9);s.car='asusta';s.carV=1;const m0=s.hpMax;const a=[CAMP.cirMal(s),CAMP.cirOpera(9,'mal'),P.cir.fin,CAMP.libreS(s),CAMP.cirOpera(10,'cruz')];P.van=[1,2,3,4,9];CAMP.salir();a.push(P.van.includes(9));CAMP.regresar();a.push(!!P.cir);CAMP.salir();CAMP.regresar();a.push(!!P.cir,s.car,s.hpMax-m0,CAMP.libreS(s));return a}})()""")
        chk(r[:9]==[True,True,3,False,False,False,True,False,'curado'] and r[10] is True,'el Cirujano quita un mal en 2 días, de uno en uno, y ese soldado no sale mientras tanto '+str(r))
        r=await ev(f"""(()=>{{const P=NUE({STAFF});const s=S(9);s.graves=2;const a=[CAMP.cirOpera(9,'cruz')];P.dia=3;CAMP.cirDia();a.push(s.graves);S(8).rg='B';a.push(CAMP.cirOpera(9,'cruz'),P.cir.fin-P.dia);return a}})()""")
        chk(r==[True,1,True,1],'cierra una cruz por operación; con rango B tarda un día menos '+str(r))
        r=await ev(f"""(()=>{{const P=NUE({STAFF});const s=S(9);P.rac=20;const v0=s.pr.slice(),c=[CAMP.pasCosto(s,0),CAMP.pasCosto(s,1)],ops=CAMP.pasOps(s,0,3);const a=CAMP.cirOpera(9,'pas',{{slot:0,elige:1,nueva:ops[1]}}),q=20-P.rac;P.dia=2;CAMP.cirDia();
          const b=CAMP.cirOpera(9,'pas',{{slot:2}}),q2=20-q-P.rac;P.dia=3;CAMP.cirDia();return [c,ops.length,ops.every(k=>CAMP.PR[k].f===CAMP.PRF.granadero&&!v0.includes(k)),a,q,s.pr[0]===ops[1],b,q2,s.pr[2]!==v0[2]&&CAMP.PR[s.pr[2]].f==='g',s.pr[1]===v0[1]]}})()""")
        chk(r==[[3,6],3,True,True,6,True,True,5,True,True],'cambiar pasiva: al azar 3, elegida 6 (1 de 3 de su familia), y el segundo cambio al mismo soldado cuesta 2 más '+str(r))
        # ---------- misiones ----------
        r=await ev(f"""(()=>{{const P=NUE({STAFF});const m={{id:50,pide:['granadero','tirador'],dias:2,riesgo:.3,pr:{{rac:7}},fin:9,sabe:2}};P.mis=[m];const R=[CAMP.misRiesgoDe(m,[3]),CAMP.misRiesgoDe(m,[9]),CAMP.misRiesgoDe(m,[9,2])].map(x=>Math.round(x*100));
          const k=CAMP.misManda(50,[9,2,6]),a=P.misAct[0];P.van=[1,2,3,9,10];CAMP.salir();const v=P.van.slice();CAMP.regresar();const med=!!P.misAct.length;const q=P.rac,p9=S(9).pel;P.dia=3;FIJO(.99,()=>CAMP.misDia());
          return [R,k,a.ids,v,med,P.rac-q,S(9).pel-p9,S(9).mis===undefined,P.nota.join(' ').includes('Informe de misión')]}})()""")
        chk(r==[[30,14,5],True,[9,2],[1,3,10],True,7,1,True,True],'misión: el riesgo baja con los tipos que piden y en grupo; los que van no salen contigo, vuelven a los 2 días con el botín y una pelea más '+str(r))
        r=await ev(f"""(()=>{{const P=NUE({STAFF});P.mis=[{{id:50,pide:['granadero','tirador'],dias:2,riesgo:.3,pr:{{rac:7}},fin:9,sabe:0}}];CAMP.misManda(50,[9]);P.dia=3;const h=S(9).hp;FIJO(.01,()=>CAMP.misDia());const a=[!!S(9).caido];
          P.mis=[{{id:51,pide:['granadero','tirador'],dias:2,riesgo:.3,pr:{{rac:7}},fin:9,sabe:0}}];CAMP.misManda(51,[10]);P.dia=5;const h2=S(10).hp;FIJO(.15,()=>CAMP.misDia());a.push(!!S(10).caido,S(10).hp<h2);return a}})()""")
        chk(r==[True,False,True],'una misión puede costar al soldado o devolverlo herido '+str(r))
        # ---------- en pantalla ----------
        await ev(f"CAMP.turbo=false;CAMP.nueva();{STAFF}.forEach(a=>CAMP.P.plantel.push(CAMP.sold(...a)));const P=CAMP.P;P.sen=[{{id:9,t:'lanz',n:P.mapa.N.find(n=>n.c===2).id,mapa:1,fin:9,falsa:0,sabe:1}}];P.mis=[{{id:50,pide:['granadero','tirador'],dias:2,riesgo:.3,pr:{{rac:7}},fin:9,sabe:2}}];S(9).car='asusta';S(9).carV=1;CAMP.fase='bunker';CAMP.pintar()");await pg.wait_for_timeout(200)
        chk(await pg.locator('.cPuerta .ft .cin', has_text='CUARTEL').count()==3,'en el búnker los tres llevan el letrero CUARTEL')
        await pg.click('[data-a="cuartel"]');await pg.wait_for_timeout(150);t=await pg.inner_text('.cCu');chk('Lanzamiento' in t and 'MANDAR MENSAJERO' in t.upper(),'CUARTEL · radio: lista la señal y deja mandar al Mensajero')
        await pg.click('[data-a="cuMsj"]');await pg.wait_for_timeout(150);r=await ev("[!!CAMP.P.msj,CAMP.P.sen.length]");chk(r==[True,0],'mandar al Mensajero desde la pantalla')
        await pg.click('[data-a="cuTab"][data-id2="mis"]');await pg.click('[data-a="cuMis"]');await pg.click('.cCu [data-a="cuSel"][data-i="9"]');await pg.wait_for_timeout(120);t=await pg.inner_text('.cCu');chk('Granadero y Tirador' in t and '%' in t,'CUARTEL · misiones: dice qué piden y, con buen radio, el riesgo')
        await pg.click('[data-a="cuMisOk"]');await pg.wait_for_timeout(150);r=await ev("[CAMP.P.misAct.length,S(9).mis]");chk(r==[1,50],'enviar al grupo desde la pantalla')
        await pg.click('[data-a="cuTab"][data-id2="enf"]');await pg.wait_for_timeout(120);await pg.click('.cCu [data-a="cuPas"][data-i="10"]');await pg.click('.cCu [data-a="cuPasS"][data-i="0"]');await pg.wait_for_timeout(120)
        chk(await pg.locator('.cCu [data-a="cuPasE"]').count()==3 and await pg.locator('.cCu [data-a="cuPasA"]').count()==1,'CUARTEL · enfermería: cambiar pasiva ofrece al azar o 1 de 3')
        await pg.click('.cCu [data-a="cuPasA"]');await pg.wait_for_timeout(150);r=await ev("[CAMP.P.cir&&CAMP.P.cir.k,CAMP.P.cir&&CAMP.P.cir.id]");chk(r==['pas',10],'y la operación queda en curso')
        await pg.click('[data-a="cuX"]');await pg.wait_for_timeout(120);chk(await pg.locator('.cPuerta .ft .cin', has_text='EN MISIÓN').count()==1 and await pg.locator('.cPuerta .ft .cin', has_text='ENFERMERÍA').count()==1,'las fichas dicen quién está EN MISIÓN y quién en la ENFERMERÍA')
        # ---------- el bot con todo prendido ----------
        R=await ev("""(async()=>{const out=[];ON({enem1:1,gusto:1,resv:1,rel:1,reloj:1,obst:1,mapas:2});for(let i=0;i<40;i++){CAMP.turbo=true;CAMP.nueva();const r=await CAMP.auto(1500);const P=CAMP.P;r.st=P.stats;r.malo=P.van.some(id=>{const s=P.plantel.find(x=>x.id===id);return !s||CAMP.esStaff(s)})||P.rac<0||P.plantel.some(s=>!s.caido&&(s.hp>s.hpMax||s.hpMax<1));out.push(r)}CAMP.T.mapas=1;return out})()""")
        chk(all(r['fin'] for r in R),'40 campañas del bot de dos mapas con todo prendido terminan')
        chk(not any(r['malo'] for r in R),'nadie del cuartel sale a pelear, sin raciones negativas ni vidas raras')
        g=lambda k:sum((r['st'] or {}).get(k,0) for r in R)/40
        print('   bot por campaña: señales cobradas %.2f · mensajes %.2f · misiones %.2f · cirugías %.2f · auxilios %.2f'%(g('senales'),g('mensajes'),g('misiones'),g('cirugias'),g('auxilios')))
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:4])
        await b.close()
asyncio.run(main())
