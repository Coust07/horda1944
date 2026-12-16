# capturas de la etapa 1: uso ver_etapa1.py ESCENA [movil|compu]  -> /tmp/ver/ESCENA-TAM.jpg
import asyncio,sys
from playwright.async_api import async_playwright
ESC=sys.argv[1];TAM=sys.argv[2] if len(sys.argv)>2 else 'movil'
VP=dict(width=844,height=390) if TAM=='movil' else dict(width=1456,height=819)
BASE="CAMP.T.elige5=0;CAMP.T.ofHabla=1;CAMP.nueva();const P=CAMP.P;[['Rossi','granadero','C'],['Novak','lanzallamas','D'],['Murphy','ametrallador','B']].forEach(a=>P.plantel.push(CAMP.sold(...a)));P.res=6;P.plantel[1].hp=3;"
INF=BASE+"CAMP.salir();const n=CAMP.alcanzables()[0].n;await CAMP.prepararPelea(n,'combate',false);const C=CAMP.C;C.olas=[[['Artillero blindado','Portador','Ratas de trinchera'].map(x=>CAMP.zom(x,false)),['Paracaidista infectado','Corredor'].map(x=>CAMP.zom(x,false))],[]];C.grupos=C.olas[0];C.inf=C.grupos.flat().map(z=>z.id);C.grupos.flat().forEach(z=>{P.visto[z.n]=1;P.reac[z.n]=1});"
CUA=BASE+"[['Okonski','radioperador','B'],['Reid','mensajero','D'],['Tanner','cirujano','D']].forEach(a=>P.plantel.push(CAMP.sold(...a)));P.plantel.forEach(s=>s.pel=3);const N=P.mapa.N;P.sen=[{id:9,t:'lanz',n:N.find(n=>n.c===1).id,mapa:1,fin:4,falsa:0,sabe:2},{id:10,t:'aux',n:N.find(n=>n.c===2).id,mapa:1,fin:5,falsa:1,sabe:2},{id:11,t:'rel',n:N.find(n=>n.c===3).id,mapa:1,fin:3,falsa:0,sabe:0}];P.mis=[{id:50,pide:['granadero','tirador'],dias:2,riesgo:.3,pr:{rac:7},fin:5,sabe:2}];P.plantel[5].car='asusta';P.plantel[5].carV=1;P.plantel[6].graves=1;P.nota=['<b>Parte del radio.</b> Okonski captó 2 señales nuevas, una misión. Míralo en el CUARTEL.'];"
PASOS={
 'inicio':"async()=>{CAMP.T.elige5=1;CAMP.nueva();CAMP.fase='inicio';CAMP.pintar();return CAMP.fase}",
 'inicio2':"async()=>{CAMP.T.elige5=1;CAMP.nueva();CAMP.pintar();document.querySelector('[data-a=iniLibre]').click();['tirador','granadero','camillero'].forEach(c=>document.querySelector('[data-a=iniCl][data-id2='+c+']').click());return CAMP.P.inicio.sel.join()}",
 'bunker2':"async()=>{"+BASE+"CAMP.pintar();return CAMP.fase}",
 'informe2':"async()=>{"+INF+"CAMP.pintar();return CAMP.fase}",
 'relevo':"async()=>{"+INF+"CAMP.pintar();CAMP.relAbre();return CAMP.fase}",
 'relevo2':"async()=>{"+INF+"CAMP.pintar();CAMP.relAbre();CAMP.relElige(2);return CAMP.fase}",
 'conv':"async()=>{"+INF+"CAMP.pintar();document.querySelector('[data-a=conv]').click();return CAMP.fase}",
 'pelea':"async()=>{"+INF+"P.plantel.forEach(s=>{if(P.van.includes(s.id))C.form[s.id]=s.gp});const us={};for(const k in C.form){if(us[C.form[k]]!=null){C.form[k]=[0,1,2,3,4].find(q=>!Object.values(C.form).includes(q))}us[C.form[k]]=1}await CAMP.empezar();await new Promise(r=>setTimeout(r,2500));return CAMP.C.mesa.map(u=>u.s.nom+':'+u.pos+'/'+u.s.gp+' hp'+u.s.hp+'/'+u.s.hpMax).join(' | ')}",
 'paga':"async()=>{"+BASE+"P.plantel[6].rg='S';P.dia=5;P.pagaEn=5;P.nota=[];CAMP.contratosDia();CAMP.fase='bunker';CAMP.pintar();return JSON.stringify(P.paga)}",
 'mapaob':"async()=>{"+BASE+"CAMP.salir();const M=P.mapa,al=CAMP.alcanzables();M.O=[{n:al[0].n.id,t:'rocas',ok:0},{n:M.N.find(n=>n.c===2).id,t:'tierra',ok:1},{n:M.N.find(n=>n.c===3).id,t:'ramas',ok:0}];P.pos=al[0].n.id;P.hoy=3;P.van=[1,2,3,6,7];CAMP.ofAlLlegar(al[0].n);CAMP.pintar();return CAMP.fase}",
 'obabre':"async()=>{"+BASE+"CAMP.salir();const M=P.mapa,al=CAMP.alcanzables();M.O=[{n:al[0].n.id,t:'ramas',ok:0}];P.pos=al[0].n.id;P.van=[1,2,3,6,7];CAMP.pintar();document.querySelector('[data-a=obst]').click();return CAMP.fase}",
 'jefes':"async()=>{"+BASE+"CAMP.T.jefeDib=1;CAMP.salir();const M=P.mapa,j=M.N.find(n=>n.t==='jefe'),g=M.N.find(n=>n.c===5);g.t='guarida';g.jo='sacristan';const e=M.N.find(n=>n.c===4);P.limpios.push(j.id,g.id,e.id,...M.N.filter(n=>n.c<4).map(n=>n.id));M.N.forEach(n=>CAMP.verNodo&&CAMP.verNodo(n));P.pos=e.id;CAMP.pintar();const S=document.querySelector('.cMapS,.cMap');return CAMP.fase}",
 'cu1':"async()=>{"+CUA+"CAMP.fase='bunker';CAMP.pintar();document.querySelector('[data-a=cuartel]').click();return 1}",
 'cu2':"async()=>{"+CUA+"CAMP.fase='bunker';CAMP.pintar();document.querySelector('[data-a=cuartel]').click();document.querySelector('[data-a=cuTab][data-id2=mis]').click();document.querySelector('[data-a=cuMis]').click();document.querySelector('.cCu [data-a=cuSel]').click();return 1}",
 'cu3':"async()=>{"+CUA+"CAMP.fase='bunker';CAMP.pintar();document.querySelector('[data-a=cuartel]').click();document.querySelector('[data-a=cuTab][data-id2=enf]').click();return 1}",
 'cu0':"async()=>{"+CUA+"CAMP.fase='bunker';CAMP.pintar();return 1}",
 'cumapa':"async()=>{"+CUA+"CAMP.salir();CAMP.pintar();return 1}",
 'mapa':"async()=>{"+BASE+"CAMP.salir();CAMP.pintar();return CAMP.fase}",
 'informe':"""async()=>{CAMP.T.elige5=0;CAMP.nueva();CAMP.salir();const P=CAMP.P;const n=CAMP.alcanzables().map(a=>a.n).find(n=>n.t==='combate')||CAMP.alcanzables()[0].n;n.t='combate';await CAMP.prepararPelea(n,'combate',false);CAMP.pintar();return CAMP.fase}""",
 'bunker':"""async()=>{CAMP.T.elige5=0;CAMP.nueva();CAMP.pintar();return CAMP.fase}""",
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();ctx=await b.new_context(viewport=VP);pg=await ctx.new_page();errs=[]
        await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba'+('&movil' if TAM=='movil' else ''));await pg.wait_for_timeout(900)
        await pg.evaluate("localStorage.removeItem('nmd1944_campana');Object.assign(CAMP.T,{ocultos:1,enem1:1,rangos:1,caracter:1,mapas:2,gusto:1,resv:1,rel:1,conv:1,elige5:1,contrato:1,reloj:1,obst:1,cuartel:1})")
        await pg.click('#mBeta');await pg.wait_for_timeout(400)
        pre=sys.argv[3] if len(sys.argv)>3 else ''
        r=await pg.evaluate(PASOS.get(ESC,ESC))
        if pre: await pg.evaluate(pre)
        await pg.wait_for_timeout(1800);await pg.screenshot(path=f'/tmp/ver/{ESC if ESC in PASOS else "x"}-{TAM}.jpg',type='jpeg',quality=80)
        print(r,'errores',errs[:3]);await b.close()
asyncio.run(main())
