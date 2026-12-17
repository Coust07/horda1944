# 16-dic: DEMONIOS MENORES EN LAS GUARIDAS (etapa 22). Reparto de Raúl: uno en el mapa 1 (La Comadrona) y dos en el mapa 2 (El Notario y El Sastre);
# cada uno en su propio ramal secreto, aparte del jefe oculto del mapa. Con eso ya no salen al azar como élites. Con ?prueba T.dmGuarida viene apagada.
import asyncio,sys
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        sec='[Apagado]';chk(await ev("CAMP.T.dmGuarida")==0,'con ?prueba la perilla viene apagada')
        cuenta="(n=>{const o={dm:{},jo:0,gua:[],sin:0};for(let i=0;i<60;i++){const M=CAMP.genMapa(n),g=M.S.filter(s=>s.n.t==='guarida');o.gua.push(g.length);g.forEach(s=>{if(s.n.dm)o.dm[s.n.dm]=(o.dm[s.n.dm]||0)+1;else if(s.n.jo)o.jo++});if(g.some(s=>!s.n.dm&&!s.n.jo))o.sin++}return o})"
        await ev("Object.assign(CAMP.T,{ocultos:1,demMenor:1,dmGuarida:0});0")
        r=await ev(cuenta+"(1)")
        chk(r['dm']=={} and r['jo']==60 and set(r['gua'])=={1},'apagada: cada mapa tiene solo su guarida de jefe oculto, sin demonios '+str(r['dm']))
        await ev("CAMP.T.dmGuarida=1;0")
        sec='[Reparto]';r=await ev("[CAMP.DM_GUARIDA,CAMP.dmGuaridas(1),CAMP.dmGuaridas(2),CAMP.dmGuaridas(3)]")
        chk(r[1]==['La Comadrona'] and r[2]==['El Notario','El Sastre'] and r[3]==[],'uno en el mapa 1, dos en el mapa 2 y ninguno todavía en el 3 '+str(r[1:]))
        r=await ev(cuenta+"(1)")
        sec='[Mapa 1]';chk(r['dm'].get('La Comadrona',0)>=57 and len(r['dm'])==1 and r['jo']==60 and r['sin']==0,'60 mapas: La Comadrona tiene su guarida en %s y el jefe oculto sigue en las 60'%r['dm'].get('La Comadrona',0))
        r=await ev(cuenta+"(2)")
        sec='[Mapa 2]';chk(r['dm'].get('El Notario',0)>=57 and r['dm'].get('El Sastre',0)>=54 and len(r['dm'])==2 and r['jo']==60,'60 mapas: El Notario en %s, El Sastre en %s y el jefe oculto en las 60'%(r['dm'].get('El Notario',0),r['dm'].get('El Sastre',0)))
        r=await ev("(()=>{let M,s;for(let i=0;i<20&&!s;i++){M=CAMP.genMapa(2);s=M.S.filter(x=>x.n.dm)}const ids=M.S.map(x=>x.n.id),or=M.S.map(x=>x.a);return [new Set(ids).size===ids.length,new Set(or).size===or.length,M.S.filter(x=>x.n.t==='guarida').every(x=>x.n.c>=2.5)]})()")
        chk(r==[True,True,True],'cada ramal sale de una casilla distinta, sin repetir, y las guaridas no están pegadas a la salida '+str(r))
        sec='[Élites]'
        r=await ev("(()=>{const R=Math.random;Math.random=()=>0;const a=CAMP.elElite(1,false).n;CAMP.T.dmGuarida=0;const b=CAMP.elElite(1,false).n;CAMP.T.dmGuarida=1;Math.random=R;return [CAMP.DEMONIOS.includes(a),CAMP.DEMONIOS.includes(b)]})()")
        chk(r==[False,True],'con guaridas encendidas los demonios ya no salen al azar como élites (apagadas, sí) '+str(r))
        # ---------------- la pelea ----------------
        sec='[Pelea]'
        r=await ev("(async()=>{CAMP.turbo=true;const M=CAMP.genMapa(1),s=M.S.find(x=>x.n.dm);await CAMP.prepararPelea(s.n,'oculto',false);const C=CAMP.C,z=C.olas.flat(2);return [C.dmG,C.jo||null,C.tipo,z.filter(q=>q.n==='La Comadrona').length,C.olas[0][0].length===1&&C.olas[0][0][0].n==='La Comadrona',z.length>=3&&C.olas[0].length>=2,!!C.capo,!!C.lado]})()")
        chk(r[:5]==['La Comadrona',None,'oculto',1,True] and r[5] and r[6:]==[False,False],'la guarida de La Comadrona arma su pelea: ella sola en su agrupación más su horda (2 zombis), sin jefe oculto '+str(r))
        r=await ev("(()=>{const h=document.querySelector('#camp').innerHTML;CAMP.turbo=false;CAMP.pintar();const t=document.querySelector('#camp').textContent;CAMP.turbo=true;return [/La Comadrona/.test(t),/saca|cuerpos|Demonio menor/i.test(t)]})()")
        chk(r==[True,True],'el informe la nombra y dice lo que hace '+str(r))
        await ev("localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
