# 16-dic: VOCES DEL CUARTEL Y DE LOS OBSTÁCULOS: el Radioperador, el Mensajero, el Cirujano y el Camillero hablan cuando los visitas
# o hacen algo; el Zapador, el Granadero y el Lanzallamas, cuando abren un obstáculo. Los obstáculos se dibujan en el mapa como apunte de libreta.
# Con ?prueba la perilla T.ofHabla viene apagada; aquí se prende a mano.
import asyncio,sys,json,re
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
PRE="""window.ON=o=>Object.assign(CAMP.T,{cuartel:1,contrato:0,reloj:0,obst:1,gusto:0,resv:0,rel:0,conv:0,elige5:0,rangos:1,caracter:1,ofHabla:1},o||{});
window.S=id=>CAMP.P.plantel.find(s=>s.id===id);
window.NUE=(mas)=>{CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.nota=[];(mas||[]).forEach(a=>P.plantel.push(CAMP.sold(...a)));CAMP.turbo=false;return P};
window.FIJO=(v,f)=>{const R=Math.random;Math.random=()=>v;try{return f()}finally{Math.random=R}};
window.CLIC=q=>{const e=document.querySelector(q);if(!e)return false;e.click();return true};0"""
STAFF="[['Okonski','radioperador','C'],['Reid','mensajero','D'],['Tanner','cirujano','D'],['Rossi','granadero','C'],['Novak','lanzallamas','D'],['Bell','camillero','D'],['Kovac','zapador','D']]"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=dict(width=844,height=390));pg=await ctx.new_page();errs=[]
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(PRE);ev=pg.evaluate
        await ev("localStorage.removeItem('nmd1944_campana');CAMP.T.elige5=0");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        # ---------- apagado con ?prueba ----------
        r=await ev(f"(()=>{{const t0=CAMP.T.ofHabla;ON({{ofHabla:t0}});const P=NUE({STAFF});CAMP.fase='bunker';CAMP.pintar();CLIC('[data-a=cuartel]');return [t0,!!CAMP.CU.dice,!!document.querySelector('.cOf'),CAMP.ofCita(S(6),'senal')]}})()")
        chk(r==[0,False,False,''],'con ?prueba nadie habla: sin globo en el cuartel y sin cita en el parte '+str(r))
        await ev("CLIC('[data-a=cuX]');ON()")
        # ---------- el texto ----------
        D=await ev("CAMP.OF_DICE")
        tot=sum(len(L) for c in D.values() for L in c.values())
        chk(set(D)=={'radioperador','mensajero','cirujano','camillero','zapador','granadero','lanzallamas'} and tot>=130,f'hablan los 4 del búnker y los 3 que abren obstáculos: {tot} frases')
        chk(all(len(l)==2 and len(l[0])>5 and len(l[1])>5 for c in D.values() for L in c.values() for l in L),'cada frase trae su subtítulo en español y su voz en inglés')
        mom={c:sorted(v) for c,v in D.items()}
        chk(mom['radioperador']==['baja','manda','mision','saluda','senal'] and mom['mensajero']==['sale','saluda','vacio','vuelve'] and mom['cirujano']==['bien','ocupado','opera','pasiva','saluda'] and mom['camillero']==['cura','saluda'] and all(mom[c]==['ob_abre','ob_ve'] for c in ('zapador','granadero','lanzallamas')),'cada tipo tiene sus momentos (visita, lo que hace, cómo le fue)')
        malas=[l for c in D.values() for L in c.values() for l in L if re.search(r'muert|infierno|fantasma|\bdead\b|\bdied\b|\bhell\b|ghost|afterlife',(l[0]+' '+l[1]).lower())]
        chk(not malas,'nadie dice que están muertos ni nombra el infierno (eso solo lo revela la Entidad) '+str(malas[:2]))
        r=await ev(f"(()=>{{NUE({STAFF});const a=[];for(let i=0;i<8;i++)a.push(CAMP.ofLinea(S(6),'saluda').i);const s=S(8);s.rt='ret/s-cirujano-m1.jpg';return [new Set(a).size,CAMP.ofLinea(s,'saluda').sx,CAMP.ofLinea(S(6),'saluda').sx,CAMP.ofLinea(S(6),'no_existe')]}})()")
        chk(r[0]==8 and r[1]=='m' and r[2]=='h' and r[3] is None,'no repite frase hasta agotar las del momento, y la voz sigue al retrato (hombre o mujer) '+str(r))
        # ---------- al visitar el cuartel ----------
        r=await ev(f"""(()=>{{const P=NUE({STAFF});CAMP.fase='bunker';const o=[];for(let i=0;i<12;i++){{CAMP.pintar();CLIC('[data-a=cuartel]');const d=CAMP.CU.dice;o.push(d.cl+':'+d.k);CLIC('[data-a=cuX]')}}
          CLIC('[data-a=cuartel]');const g=document.querySelector('.cCu .cOf');const t=g?g.textContent:'';CLIC('[data-a=cuX]');return [[...new Set(o)].sort(),t.includes('«'),/OKONSKI|REID/.test(t)]}})()""")
        chk(r[0]==['mensajero:saluda','radioperador:saluda'] and r[1] and r[2],'al entrar te recibe el Radioperador o el Mensajero, con su nombre y su frase '+str(r))
        r=await ev("""(()=>{const P=CAMP.P;P.msj={t:'lanz',falsa:0,vuelve:9,id:7};const o=[];for(let i=0;i<8;i++){CAMP.pintar();CLIC('[data-a=cuartel]');o.push(CAMP.CU.dice.cl);CLIC('[data-a=cuX]')}P.msj=null;return [...new Set(o)]})()""")
        chk(r==['radioperador'],'si el Mensajero anda en camino no está para recibirte '+str(r))
        r=await ev("""(()=>{CAMP.pintar();CLIC('[data-a=cuartel]');CLIC('[data-a=cuTab][data-id2=mis]');const a=CAMP.CU.dice;const o=[];for(let i=0;i<12;i++){CLIC('[data-a=cuTab][data-id2=enf]');const d=CAMP.CU.dice;o.push(d.cl+':'+d.k)}
          CAMP.P.cir={id:1,k:'cruz',fin:9};const q=[];for(let i=0;i<12;i++){CLIC('[data-a=cuTab][data-id2=enf]');const d=CAMP.CU.dice;q.push(d.cl+':'+d.k)}CAMP.P.cir=null;CLIC('[data-a=cuX]');return [a.cl+':'+a.k,[...new Set(o)].sort(),[...new Set(q)].sort()]})()""")
        chk(r[0]=='radioperador:mision' and r[1]==['camillero:saluda','cirujano:saluda'] and r[2]==['camillero:saluda','cirujano:ocupado'],'en MISIONES habla el radio; en la ENFERMERÍA, el Cirujano o el Camillero, y si está operando te lo dice '+str(r))
        # ---------- cuando hacen algo ----------
        r=await ev(f"""(()=>{{const P=NUE({STAFF});const nd=P.mapa.N.find(n=>n.c===2);P.sen=[{{id:9,t:'lanz',n:nd.id,mapa:1,fin:9,falsa:0,sabe:1}}];P.mis=[{{id:50,pide:['granadero','tirador'],dias:2,riesgo:.3,pr:{{rac:7}},fin:9,sabe:2}}];P.plantel.filter(s=>s.id<=5).forEach(s=>s.graves=1);
          CAMP.fase='bunker';CAMP.pintar();CLIC('[data-a=cuartel]');CLIC('[data-a=cuMsj]');const a=CAMP.CU.dice;
          CLIC('[data-a=cuTab][data-id2=mis]');CLIC('[data-a=cuMis]');CLIC('.cCu [data-a=cuSel]');CLIC('[data-a=cuMisOk]');const b=CAMP.CU.dice;
          CLIC('[data-a=cuTab][data-id2=enf]');CLIC('[data-a=cuOp]');const c=CAMP.CU.dice;const t=document.querySelector('.cCu .cOf').textContent;CLIC('[data-a=cuX]');
          return [a&&a.cl+':'+a.k,!!P.msj,b&&b.cl+':'+b.k,(P.misAct||[]).length,c&&c.cl+':'+c.k,!!P.cir,t.includes('TANNER')]}})()""")
        chk(r==['mensajero:sale',True,'radioperador:manda',1,'cirujano:opera',True,True],'el Mensajero habla al salir, el radio al despachar la misión y el Cirujano al empezar a operar '+str(r))
        r=await ev(f"""(()=>{{const o=[];let P=NUE({STAFF});P.msj={{t:'lanz',falsa:0,vuelve:P.dia,id:7}};FIJO(.99,()=>CAMP.msjDia());o.push(P.nota.join('|'));
          P=NUE({STAFF});P.msj={{t:'rel',falsa:0,vuelve:P.dia,id:7}};FIJO(.99,()=>CAMP.msjDia());o.push(P.nota.join('|'));
          P=NUE({STAFF});P.msj={{t:'lanz',falsa:1,vuelve:P.dia,id:7}};CAMP.msjDia();o.push(P.nota.join('|'));
          P=NUE({STAFF});CAMP.T.senProb=1;FIJO(.9,()=>CAMP.radioDia());CAMP.T.senProb=.7;o.push(P.nota.join('|'));
          P=NUE({STAFF});S(1).graves=1;P.cir={{id:1,k:'cruz',fin:P.dia}};CAMP.cirDia();o.push(P.nota.join('|'));
          P=NUE({STAFF});P.van=[1,2];S(3).hp=1;CAMP.enfDia();o.push(P.nota.join('|'),S(3).hp);return o}})()""")
        dij=lambda t:'cDijo' in t and '«' in t
        print(r[0:3]);chk(dij(r[0]) and 'volvió' in r[0] and dij(r[1]) and 'manos vacías' in r[1] and dij(r[2]) and 'no volvió' in r[2],'el parte de la mañana trae lo que dijo el Mensajero al volver (o el radio, si no volvió)')
        chk(dij(r[3]) and 'Parte del radio' in r[3] and dij(r[4]) and 'cruz' in r[4],'también lo que dijo el Radioperador al captar algo y el Cirujano al terminar')
        chk(dij(r[5]) and 'cuidó a un herido' in r[5] and 'enfermería' in r[5] and r[6]==3,'el Camillero que se queda cuida a los heridos y lo cuenta '+str(r[5])[:90])
        # ---------- obstáculos ----------
        r=await ev(f"""(()=>{{const P=NUE({STAFF});CAMP.salir();const al=CAMP.alcanzables()[0].n;P.mapa.O=[{{n:al.id,t:'rocas',ok:0}}];P.van=[1,2,3];CAMP.MAPA.dice=null;CAMP.ofAlLlegar(al);const a=CAMP.MAPA.dice;
          P.van=[1,2,9];CAMP.ofAlLlegar(al);const b=CAMP.MAPA.dice;P.pos=al.id;CAMP.pintar();const h=document.querySelector('#camp').innerHTML,rot=document.querySelector('.cExD');
          return [a,b&&b.q,b&&b.k,h.includes('e-ob-rocas-dib.png'),!!document.querySelector('.nd .obi'),rot?rot.textContent:'']}})()""")
        chk(r[0] is None and r[1]=='Rossi' and r[2]=='ob_ve' and 'ROSSI' in r[5],'al llegar a un derrumbe el Granadero dice que él lo abre (y si no traes uno, nadie dice nada) '+str(r[1:3]))
        chk(r[3] and r[4],'el obstáculo se dibuja en el mapa como apunte de libreta')
        r=await ev("""(()=>{const P=CAMP.P;FIJO(.99,()=>CAMP.obstAbre());const m=document.querySelector('.cModal'),t=m?m.innerHTML:'';CAMP.pintar();const h=document.querySelector('#camp').innerHTML;return [t.includes('cOfM'),t.includes('Rossi:'),t.includes('e-ob-rocas-abierta'),h.includes('e-ob-rocas-abierta-dib.png')]})()""")
        chk(r==[True,True,True,True],'al volarlo habla otra vez, la ventana enseña la pintura y el apunte del mapa cambia al paso abierto '+str(r))
        r=await ev(f"""(()=>{{const o={{}};for(const [t,id] of [['tierra',12],['ramas',10]]){{const P=NUE({STAFF});CAMP.salir();const al=CAMP.alcanzables()[0].n;P.mapa.O=[{{n:al.id,t,ok:0}}];P.van=[1,2,id];P.pos=al.id;CAMP.ofAlLlegar(al);const q=CAMP.MAPA.dice&&CAMP.MAPA.dice.q;CAMP.obstAbre();CAMP.pintar();const m=document.querySelector('.cModal');o[t]=[q,m?m.textContent:''];CAMP.MAPA.dice=null}}return o}})()""")
        chk(r['tierra'][0]=='Kovac' and 'Kovac:' in r['tierra'][1] and r['ramas'][0]=='Novak' and 'Novak:' in r['ramas'][1],'el Zapador habla al cavar y el Lanzallamas al quemar')
        # ---------- las mujeres dicen frases propias, y todas tienen voz ----------
        DM=await ev("CAMP.OF_DICE_M");T=await ev("CAMP.OF_T")
        chk({c:{k:len(L) for k,L in x.items()} for c,x in DM.items()}=={c:{k:len(L) for k,L in x.items()} for c,x in D.items()},'las mujeres tienen los mismos tipos, momentos y cantidades de frases (133)')
        hs={l[1] for c in D.values() for L in c.values() for l in L};ms={l[1] for c in DM.values() for L in c.values() for l in L}
        chk(len(ms)==133 and not (hs&ms),'ninguna frase de ellas repite una de ellos')
        malas=[l for c in DM.values() for L in c.values() for l in L if re.search(r'muert|infierno|fantasma|\bdead\b|\bdied\b|\bhell\b|ghost|afterlife',(l[0]+' '+l[1]).lower())]
        chk(not malas,'tampoco ellas dicen que están muertos ni nombran el infierno '+str(malas[:2]))
        r=await ev(f"(()=>{{NUE({STAFF});const s=S(8);s.rt='ret/s-cirujano-m1.jpg';const a=CAMP.ofLinea(s,'opera'),b=CAMP.ofLinea(S(6),'senal');return [a.en,a.sx,CAMP.ofArch(a),CAMP.ofTramo(a),b.en,CAMP.ofArch(b),CAMP.ofTramo(b)]}})()")
        chk(r[0] in [l[1] for l in DM['cirujano']['opera']] and r[1]=='m' and r[2]=='voz/of-cirujano-m.mp3' and r[3] and r[3][1]>r[3][0] and r[4] in [l[1] for l in D['radioperador']['senal']] and r[5]=='voz/of-radioperador-h.mp3' and r[6],'cada frase sabe su archivo de voz y su tramo, según sea hombre o mujer '+str(r[2:4]))
        import os,subprocess
        esp={c+'-'+sx:{k+str(i+1) for k,L in (DM if sx=='m' else D)[c].items() for i in range(len(L))} for c in D for sx in 'hm'}
        chk(set(T)==set(esp) and all(set(T[k])==esp[k] for k in esp),'hay tramo de voz para las 266 frases (14 archivos)')
        dur={k:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','/home/claude/mazo/voz/of-'+k+'.mp3'],capture_output=True,text=True).stdout or 0) for k in T}
        chk(all(dur[k]>5 and all(0<=a<b<=dur[k]+.05 and .6<b-a<7 for a,b in T[k].values()) for k in T),'los 14 archivos existen y cada tramo cae dentro de su archivo (de 0.6 a 7 s)')
        chk(all(sorted(T[k].values())==list(T[k].values()) and all(y[0]>=x[1]-.05 for x,y in zip(list(T[k].values()),list(T[k].values())[1:])) for k in T),'los tramos van en orden y no se pisan')
        # ---------- música del cuartel ----------
        r=await ev(f"""(()=>{{const P=NUE({STAFF});try{{CAMP.modal=null}}catch(e){{}}CAMP.fase='bunker';CAMP.pintar();const o=[CAMP.T.cuMus];CLIC('[data-a=cuartel]');o.push(CAMP.CU_MUS);CLIC('[data-a=cuX]');CAMP.T.cuMus=1;
          CLIC('[data-a=cuartel]');o.push(CAMP.CU_MUS);CLIC('[data-a=cuTab][data-id2=mis]');o.push(CAMP.CU_MUS);CLIC('[data-a=cuTab][data-id2=enf]');o.push(CAMP.CU_MUS);CLIC('[data-a=cuTab][data-id2=radio]');o.push(CAMP.CU_MUS);CLIC('[data-a=cuX]');o.push(CAMP.CU_MUS);CAMP.T.cuMus=0;return o}})()""")
        chk(r==[0,'','sala-radio','sala-radio','enfermeria','sala-radio','menu'],'en la sala de radio y misiones suena su tema, en la enfermería el suyo, y al cerrar vuelve el del búnker '+str(r))
        import os as _os
        idx=open('/home/claude/mazo/index.html',encoding='utf8').read()
        chk("'sala-radio':'mus/m-sala-radio.mp3'" in idx and "enfermeria:'mus/m-enfermeria.mp3'" in idx and _os.path.getsize('/home/claude/mazo/mus/m-sala-radio.mp3')>1e6 and _os.path.getsize('/home/claude/mazo/mus/m-enfermeria.mp3')>1e6,'los dos temas están en la tabla de música y en la carpeta mus/')
        # ---------- jefes derrotados, también como apunte ----------
        r=await ev(f"""(()=>{{const P=NUE({STAFF});CAMP.salir();const M=P.mapa,j=M.N.find(n=>n.t==='jefe'),g=M.N.find(n=>n.c===5);g.t='guarida';g.jo='sacristan';const a=[CAMP.jefeDib(j),CAMP.jefeDib(g)];P.limpios.push(j.id,g.id);
          const b=[CAMP.jefeDib(j),CAMP.jefeDib(g)];CAMP.T.jefeDib=1;const c=[CAMP.jefeDib(j),CAMP.jefeDib(g),CAMP.jefeDib(M.N.find(n=>n.c===1))];CAMP.pintar();const h=document.querySelector('#camp').innerHTML;CAMP.T.jefeDib=0;
          return [a,b,c,(h.match(/class="nd [^"]*caido/g)||[]).length,Object.keys(CAMP.JEFE_DIB).length]}})()""")
        chk(r[0]==['',''] and r[1]==['',''] and r[2]==['z-hurtador-dib.png','j-sacristan-dib.png',''] and r[3]==2 and r[4]==7,'el demonio y el jefe oculto derrotados quedan dibujados en el mapa (los vivos y las casillas comunes no) '+str(r[2:]))
        import os
        chk(all(os.path.exists('/home/claude/mazo/'+k.replace('.jpg','-dib.png')) for k in ['z-hurtador.jpg','z-anomalia.jpg','j-sacristan.jpg','j-trapero.jpg','j-gemelos.jpg','j-zancudo.jpg','z-payaso.jpg']) and all(os.path.exists(f'/home/claude/mazo/e-ob-{t}{x}-dib.png') for t in ('tierra','rocas','ramas') for x in ('','-abierta')),'están los 13 apuntes (7 jefes, 6 obstáculos)')
        print(f'\n{ok} OK, {mal} MAL');print('ERRORES JS:',errs);await b.close()
asyncio.run(main())
