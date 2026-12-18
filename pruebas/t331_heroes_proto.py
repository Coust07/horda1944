# t331 · prototipo «cuatro héroes» (heroes/index.html): mapa libre, órdenes que se resuelven al final, mazo por colores.
import asyncio,sys,json
from playwright.async_api import async_playwright
URL='http://localhost:8766/heroes/index.html?mudo'
BOT=r"""
async (n)=>{const P=PROTO,E=P.E;P.P.turbo=true;const out=[];
 const turno=async()=>{const C=P.C;if(!C)return;const viv=()=>P.vivos();
  const pie=['S','M'].filter(h=>!C.h[h].sinN);
  // quemar si falta munición: la carta menos útil
  const blanco=()=>{const v=viv().filter(z=>!(z.int==='tierra'&&(z.ve||C.oteo)));return (v.length?v:viv()).sort((a,b)=>a.hp-b.hp)[0]};
  for(const h of pie){const C2=P.C;if(C2.ord.some(o=>o.h===h))continue;const z=blanco();if(!z)break;
   const mano=C2.mano.map((k,i)=>({k,i})).filter(c=>!C2.ord.some(o=>o.ci===c.i));const tiene=k=>mano.find(c=>c.k===k);
   const juega=(c,obj)=>{C2.sel=h;P.tocaCarta(c.i);if(P.C.pend){if(P.C.pend.obj==='z')P.tocaZ(obj.id);else P.tocaH(obj)}};
   if(h==='S'){
    if(C2.h.M.sinN&&!C2.nombrado){C2.sel='S';P.accion('nombre');continue}
    if(P.libre()<10){const q=mano.filter(c=>!['cuchillo','vendas','granada','molotov'].includes(c.k))[0];if(q){C2.quema=true;P.tocaCarta(q.i);C2.quema=false}}
    const m2=P.C.mano.map((k,i)=>({k,i})).filter(c=>!P.C.ord.some(o=>o.ci===c.i));const t2=k=>m2.find(c=>c.k===k);
    const fuerte=viv().find(q=>q.int==='fuerte');
    if(fuerte&&t2('sacos')){C2.sel='S';P.tocaCarta(t2('sacos').i);continue}
    if(viv().length>1&&t2('granada')){C2.sel='S';P.tocaCarta(t2('granada').i);continue}
    if(t2('escopeta')&&P.libre()>=10){C2.sel='S';P.tocaCarta(t2('escopeta').i);P.tocaZ(z.id);continue}
    if(P.libre()>=10){C2.sel='S';P.tocaZ(z.id);continue}
    if(t2('cuchillo')){C2.sel='S';P.tocaCarta(t2('cuchillo').i);P.tocaZ(z.id);continue}
    C2.sel='S';P.accion('cubrete');P.tocaH('S');continue}
   // Miller
   const herido=['S','M'].filter(q=>!C2.h[q].sinN).sort((a,b)=>(C2.h[a].hp/P.HEROES[a].hp)-(C2.h[b].hp/P.HEROES[b].hp))[0];
   const falta=P.HEROES[herido].hp-C2.h[herido].hp;
   const llama=viv().find(q=>q.int==='llama'&&(q.ve||C2.oteo));
   if(llama&&tiene('cobertura')){juega(tiene('cobertura'),llama);continue}
   if(falta>=3&&tiene('vendas')){juega(tiene('vendas'),herido);continue}
   if(falta>=2){C2.sel='M';P.accion('remiendo');P.tocaH(herido);continue}
   if(tiene('trazadora')){juega(tiene('trazadora'),'S');continue}
   if(tiene('colt')&&P.libre()>=10+(pie.includes('S')?0:0)&&P.libre()-10>=0&&P.C.ord.reduce((a,o)=>a+(o.mun||0),0)===0){juega(tiene('colt'),z);continue}
   if(tiene('cafe')){juega(tiene('cafe'));continue}
   if(tiene('cubierto')&&viv().length>1){juega(tiene('cubierto'));continue}
   C2.sel='M';P.tocaZ(z.id)}
  // quema lo que sobre (deja 2)
  {const C3=P.C;C3.quema=true;let g=0;while(C3.mano.filter((k,i)=>!C3.ord.some(o=>o.ci===i)).length>2&&g++<8){const i=C3.mano.findIndex((k,i)=>!C3.ord.some(o=>o.ci===i)&&!['vendas','granada','molotov'].includes(k));if(i<0)break;P.tocaCarta(i)}C3.quema=false}
  await P.finTurno()};
 const elige=()=>{const b=document.querySelector('#modal.on [data-m]');if(!b)return false;const pr=[...document.querySelectorAll('#modal.on .tres [data-m]')];(pr[0]||b).click();return true};
 for(let r=0;r<n;r++){
  // partida nueva sin recargar
  Object.assign(E,{dia:1,paradas:0,hp:{S:12,M:8},mazo:['cubierto','cubierto','sacos','discrecion','cobertura','cuchillo','colt','cafe','vendas','trazadora'],deHoy:[],muni:20,ganadas:0,peleas:0,perdidas:0,pos:{x:.06,y:.55},huellas:[]});
  E.st={rondas:[],perdidos:0,quemadas:0,jugadas:{},t0:Date.now(),instr:{base:0,hab:0,carta:0}};P.armaMapa();P.cierra();
  let guard=0,rondas=0,err=null;
  try{
   while(guard++<60){
    // bultos primero (el bot «sabe» dónde están: mide el premio de explorar)
    for(const b of E.puntos.filter(p=>p.t==='bulto'&&!p.hecho)){b.oculto=0;P.llegar(b);P.cierra()}
    const p=E.puntos.find(q=>q.t==='pelea'&&!q.hecho)||E.puntos.find(q=>q.t==='guardian');
    if(p.t==='guardian'&&p.hecho)break;
    P.llegar(p);document.querySelector('#modal.on [data-m="si"]').click();
    let g2=0;while(P.C&&!P.C.fin&&g2++<60){await turno();rondas++}
    if(g2>=60){err='pelea sin fin';break}
    await new Promise(r=>setTimeout(r,0));let g3=0;while(document.querySelector('#modal.on')&&g3++<5){if(document.querySelector('#modal.on textarea'))break;elige();await new Promise(r=>setTimeout(r,0))}
    if(document.querySelector('#modal.on textarea'))break}
  }catch(e){err=String(e&&e.stack||e).slice(0,400)}
  out.push({dia:E.dia,peleas:E.peleas,gan:E.ganadas,per:E.perdidas,rondas,perdidos:E.st.perdidos,fin:!!E.puntos.find(q=>q.t==='guardian').hecho,err,instr:E.st.instr});P.cierra()}
 return out}
"""
async def main():
    n=int(sys.argv[1]) if len(sys.argv)>1 else 12
    ok=0;tot=0
    def chk(c,t):
        nonlocal ok,tot;tot+=1;ok+=1 if c else 0;print(('  ok  ' if c else '  FALLA ')+t)
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=1280,height=720));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto(URL);await pg.wait_for_timeout(1200)
        ev=pg.evaluate
        chk(await ev("!!document.querySelector('#modal.on')"),'abre con la ventana de inicio')
        await pg.click('text=Empezar')
        d=await ev("(()=>{const p=PROTO.E.puntos;return {pe:p.filter(q=>q.t==='pelea').length,bu:p.filter(q=>q.t==='bulto'&&q.oculto).length,pa:p.filter(q=>q.t==='pared').length,gu:p.filter(q=>q.t==='guardian').length,mazo:PROTO.E.mazo.length}})()")
        chk(d=={'pe':4,'bu':2,'pa':1,'gu':1,'mazo':10},f'mapa: 4 peleas, 2 bultos ocultos, 1 pared, 1 guardián, mazo de 10 {d}')
        chk(await ev("document.querySelectorAll('.pt.oculto').length")==2,'los bultos no se ven al empezar')
        await ev("PROTO.P.turbo=true")
        # caminar cerca de un bulto lo descubre
        await ev("(async()=>{const b=PROTO.E.puntos.find(p=>p.t==='bulto');await PROTO.caminar(b.x+.03,b.y)})()");await pg.wait_for_timeout(100)
        chk(await ev("PROTO.E.puntos.find(p=>p.t==='bulto').oculto")==0,'caminar cerca descubre el bulto')
        await ev("PROTO.cierra()")
        chk(await ev("PROTO.E.paradas")==0,'caminar no gasta paradas')
        # la pared y el guardián
        await ev("PROTO.llegar(PROTO.E.puntos.find(p=>p.t==='pared'))")
        chk('explosivos' in await ev("document.querySelector('#modal .caja').textContent"),'la pared agrietada pide a alguien de explosivos')
        await ev("PROTO.cierra();PROTO.llegar(PROTO.E.puntos.find(p=>p.t==='guardian'))")
        chk('al menos 3' in await ev("document.querySelector('#modal .caja').textContent"),'el guardián no sale con menos de 3 peleas')
        await ev("PROTO.cierra()")
        # ---- pelea ----
        await ev("PROTO.pelea(['cavador','rezagado'],PROTO.E.puntos.find(p=>p.t==='pelea'))")
        chk(await ev("PROTO.E.paradas")==1,'entrar a pelear gasta una parada')
        chk(await ev("PROTO.C.mano.length")==5,'mano de 5')
        # orden: Sánchez tira al rezagado (5) y Miller también → el de Miller se pierde y no gasta
        r=await ev("""(async()=>{const C=PROTO.C,z=C.zs[1];z.hp=4;const m0=PROTO.E.muni;PROTO.E.mazo.push('colt');C.mano[0]='colt';
          C.sel='S';PROTO.tocaZ(z.id);C.sel='M';PROTO.tocaCarta(0);PROTO.tocaZ(z.id);const res=PROTO.libre();const p0=PROTO.E.st.perdidos;await PROTO.finTurno();
          return {res,m0,m1:PROTO.E.muni,perd:PROTO.E.st.perdidos-p0,mano:PROTO.C.mano.length,desc:PROTO.C.desc.includes('colt')}})()""")
        chk(r['res']==r['m0']-20,'las órdenes apartan su munición (Garand 10 + Colt 10)')
        chk(r['m1']==r['m0']-10 and r['perd']==1,f'el tiro al zombi ya muerto se pierde y no gasta bala {r}')
        chk(r['desc'],'la carta del tiro perdido sí se va al descarte')
        # zombi que se entierra: el tiro falla
        r=await ev("""(async()=>{const C=PROTO.C,z=C.zs.find(q=>q.k==='cavador');z.int='tierra';z.ve=true;z.hp=11;C.h.M.hp=8;const p0=PROTO.E.st.perdidos,m0=PROTO.E.muni;
          C.sel='S';PROTO.tocaZ(z.id);C.sel='M';PROTO.accion('remiendo');PROTO.tocaH('S');await PROTO.finTurno();return {perd:PROTO.E.st.perdidos-p0,hp:z.hp,m:m0-PROTO.E.muni,mi:PROTO.C.h.M.hp}})()""")
        chk(r['perd']==1 and r['hp']==11 and r['m']==0,f'al zombi enterrado no le pega nadie y no se gasta bala {r}')
        chk(r['mi']==4,'el cavador sale por atrás y le pega 4 a Miller')
        # cartas blancas con Miller: a la mitad
        r=await ev("""(async()=>{const C=PROTO.C;C.mano=['sacos','sacos','cubierto'];C.ord=[];C.zs.forEach(z=>z.int='atkS');C.h.S.hp=12;
          C.sel='M';PROTO.tocaCarta(0);const f=C.ord[0].f;C.sel='S';PROTO.tocaCarta(1);const f2=C.ord[1].f;return {f,f2,t:document.querySelectorAll('#mano .c.usada').length}})()""")
        chk(r['f']==.5 and r['f2']==1 and r['t']==2,f'Miller juega la blanca a la mitad; Sánchez entera {r}')
        r=await ev("(async()=>{const C=PROTO.C;await PROTO.finTurno();return {s:PROTO.C.h.S.hp}})()")
        chk(r['s']==12,'Sacos de arena (Blindaje 3) paró el golpe de 3 a Sánchez')
        # una orden por héroe y se puede cambiar
        r=await ev("""(()=>{const C=PROTO.C,z=PROTO.vivos()[0];C.sel='S';PROTO.tocaZ(z.id);const a=C.ord.length;C.sel='S';PROTO.tocaZ(z.id);const b=C.ord.length;C.sel='S';PROTO.accion('quita');return {a,b,c:C.ord.length}})()""")
        chk(r=={'a':1,'b':1,'c':0},f'una sola orden por héroe y se puede quitar {r}')
        # quemar carga munición
        r=await ev("(()=>{const C=PROTO.C;C.mano=['cafe','cubierto'];const m=PROTO.E.muni;C.quema=true;PROTO.tocaCarta(0);C.quema=false;return {d:PROTO.E.muni-m,n:C.mano.length}})()")
        chk(r=={'d':20,'n':1},f'quemar Café carga 20 de munición {r}')
        # Miller cae y Sánchez le dice su nombre
        r=await ev("""(async()=>{const C=PROTO.C;C.zs.forEach(z=>{z.int='atkM';z.hp=30;z.atq=9});C.h.M.hp=3;C.sel='S';PROTO.accion('cubrete');PROTO.tocaH('S');await PROTO.finTurno();const cayo=PROTO.C.h.M.sinN;
          PROTO.C.zs.forEach(z=>{z.int='atkS';z.atq=1});PROTO.C.sel='S';PROTO.accion('nombre');await PROTO.finTurno();return {cayo,vuelve:!PROTO.C.h.M.sinN,hp:PROTO.C.h.M.hp,una:PROTO.C.nombrado}})()""")
        chk(r['cayo'] and r['vuelve'] and r['hp']==2 and r['una'],f'Miller olvida su nombre y Sánchez lo regresa con 2 {r}')
        # cae Sánchez: derrota, día siguiente, se pierde lo recogido hoy
        r=await ev("""(async()=>{const E=PROTO.E,C=PROTO.C;E.mazo.push('escopeta');E.deHoy.push('escopeta');const d=E.dia;C.zs.forEach(z=>{z.int='atkS';z.atq=30});await PROTO.finTurno();
          return {dia:E.dia-d,par:E.paradas,hp:E.hp,esc:E.mazo.includes('escopeta'),txt:document.querySelector('#modal .caja').textContent,C:!!PROTO.C}})()""")
        chk(r['dia']==1 and r['par']==0 and r['hp']=={'S':12,'M':8} and not r['C'],f'si cae Sánchez: despiertan al día siguiente, enteros {r["dia"]} {r["hp"]}')
        chk((not r['esc']) and 'recuerda' in r['txt'],'pierdes lo que recogiste ese día y nadie recuerda nada')
        await ev("PROTO.cierra()")
        chk(errs==[],f'sin errores de página {errs[:2]}')
        # ---- campañas completas con el bot ----
        res=await ev('('+BOT+')('+str(n)+')')
        fin=[x for x in res if x['fin']];malos=[x for x in res if x['err']]
        chk(not malos,f'{n} partidas del bot sin errores {malos[:1]}')
        chk(len(fin)>=n*.5,f'el bot termina el bloque en {len(fin)} de {n}')
        if fin:
            import statistics as s
            print('   días',s.mean(x['dia'] for x in fin),'· peleas',s.mean(x['peleas'] for x in res),'· perdidas',s.mean(x['per'] for x in res),'· rondas/pelea',round(sum(x['rondas'] for x in res)/sum(x['peleas'] for x in res),2),'· tiros perdidos',s.mean(x['perdidos'] for x in res))
            ins={k:sum(x['instr'][k] for x in res) for k in ('base','hab','carta')};t=sum(ins.values());print('   órdenes',{k:round(v/t*100) for k,v in ins.items()})
        chk(errs==[],f'sin errores al final {errs[:2]}')
        await b.close()
    print(f'{ok}/{tot}');sys.exit(0 if ok==tot else 1)
asyncio.run(main())
