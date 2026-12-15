# 14-dic: formación 3 al frente y 2 en retaguardia (anexos de Raúl): prioridad por sector, alcance por clase,
# acceso a retaguardia (Paracaidista, Corredor, Gaseado, provocados), MOVER por 1 de Mando y frente vacío sin avance.
# ids del pelotón inicial: 1 Miller (señalero), 2 Kaminski (tirador), 3 Dupree (escopetero), 4 Luján (camillero), 5 El Viejo (zapador)
# puestos: 0 frente izq, 1 frente centro, 2 frente der, 3 retaguardia izq, 4 retaguardia der
import asyncio,sys,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
ARMA="""window.arma=async(grupos,form,o)=>{o=o||{};CAMP.turbo=true;CAMP.T.puesto=0;CAMP.T.grave=o.grave?1:0;CAMP.nueva();CAMP.salir();const P=CAMP.P;
 if(!o.sen)P.plantel.forEach(s=>{if(s.cl==='senalero')s.cl='ametrallador'});P.plantel.forEach(s=>{s.hp=s.hpMax=30});
 await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C;
 C.olas=[grupos.map(g=>g.map(n=>CAMP.zom(n,false))),[]];C.grupos=C.olas[0];C.todos=[];
 for(const k in C.form)delete C.form[k];Object.assign(C.form,form);C.orden=Object.keys(form).map(Number);await CAMP.empezar();
 while(C.cola.length)await CAMP.entra(C.cola.shift());
 if(!o.sen)C.grupos.flat().forEach(z=>z.prov=0);
 C.mesa.forEach(u=>{u.fijo=0;u.blind=0;if(!o.ocu)u.oculto=false});C.muni=200;C.mando=3;return true};
window.hp=()=>Object.fromEntries(CAMP.P.plantel.map(s=>[s.id,s.hp]));
window.ronda=async(rnd)=>{const a=hp(),R=Math.random;if(rnd!=null)Math.random=()=>rnd;try{await CAMP.finRonda()}finally{Math.random=R}const b=hp(),d={};for(const k in a)if(a[k]!==b[k])d[k]=a[k]-b[k];return d};
window.un=id=>CAMP.C.mesa.find(u=>u.s.id===id);0"""
TODOS="{1:0,3:1,5:2,2:3,4:4}"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=844,height=390));errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate(ARMA)
        ev=pg.evaluate
        # --- 1 prioridad por sector ---
        await ev(f"arma([['Caminante'],['Caminante'],['Caminante']],{TODOS})")
        am=await ev("(()=>{const m=CAMP.amenazas().m;return Object.fromEntries(Object.keys(m).map(k=>[k,m[k].d]))})()")
        r=await ev("ronda()");chk(r=={'1':2,'3':2,'5':2},'cada agrupación le pega al frente de su sector '+str(r))
        chk(am==r,'el aviso rojo anunciaba justo ese daño '+str(am))
        await ev("arma([['Caminante'],['Caminante'],['Caminante']],{1:0,2:3,4:4})")
        r=await ev("ronda()");chk(r=={'1':6},'sector sin soldado: le pegan al del frente más cercano '+str(r))
        a=[];
        for rnd in (0.0,0.99):
            await ev("arma([['Rezagado'],['Caminante'],['Rezagado']],{1:0,5:2})");a.append(await ev("ronda(%s)"%rnd))
        chk(a[0]!=a[1] and sorted(list(a[0].keys())+list(a[1].keys()))==['1','1','5','5'] and sum(a[0].values())==4,'empate de distancia: se decide al azar '+str(a))
        # --- 5 frente vacío ---
        await ev("arma([['Caminante'],['Caminante'],['Caminante']],{2:3,4:4})")
        r=await ev("ronda(0)");pos=await ev("CAMP.C.mesa.map(u=>u.pos)")
        chk(set(r.keys())=={'2','4'} and sum(r.values())==6,'frente vacío: los zombis le pegan a la retaguardia '+str(r));chk(pos==[3,4],'y nadie se adelanta solo '+str(pos))
        # --- 2 alcance ---
        await ev(f"arma([['Caminante']],{TODOS})")
        r=await ev("(async()=>{const C=CAMP.C,z=CAMP.vivos()[0];z.hp=z.max=40;const o=[];[un(3).pos,un(2).pos]=[3,1];o.push(await CAMP.atacar(un(3),z),C.mando);o.push(await CAMP.atacar(un(2),z),C.mando);un(3).pos=0;o.push(await CAMP.atacar(un(3),z),C.mando);un(4).pos=4;un(5).pos=3;o.push(await CAMP.atacar(un(5),z),C.mando);return o})()")
        chk(r[0] is False and r[1]==3,'el Escopetero atrás no ataca y no gasta Mando');chk(r[2] is True and r[3]==2,'el Tirador ataca desde cualquier fila')
        chk(r[4] is True and r[5]==1,'el Escopetero al frente sí ataca');chk(r[6] is False,'el Zapador atrás tampoco alcanza')
        # --- 3 acceso a retaguardia ---
        await ev(f"arma([['Paracaidista infectado']],{TODOS})");r=await ev("ronda(0)")
        chk(r=={'2':3},'Paracaidista: cae atrás, en su sector (izquierda) '+str(r))
        await ev(f"arma([['Paracaidista infectado']],{TODOS})");await ev("un(2).oculto=true");r=await ev("ronda(0)")
        chk(r=={'4':3},'Paracaidista: no ve al oculto, va por el otro de atrás '+str(r))
        await ev(f"arma([['Paracaidista infectado']],{TODOS})");await ev("un(2).oculto=true;un(4).oculto=true");r=await ev("ronda(0)")
        chk(r=={'1':3},'Paracaidista sin nadie visible atrás: pega al frente '+str(r))
        await ev("arma([['Rezagado'],['Corredor']],{1:0,5:2,4:4})");r=await ev("ronda(0)")
        chk(r.get('4')==4 and r.get('1')==1,'Corredor: con hueco al frente de su sector se cuela atrás '+str(r))
        await ev("arma([['Rezagado'],['Corredor']],{1:0,3:1,4:4})");r=await ev("ronda(0)")
        chk(r=={'1':1,'3':4},'Corredor: con el hueco tapado pega al frente '+str(r))
        vis=set()
        for rnd in (0.0,0.3,0.6,0.99):
            await ev(f"arma([['Gaseado']],{TODOS})");await ev("un(2).oculto=true");vis|=set((await ev("ronda(%s)"%rnd)).keys())
        chk('4' in vis and '2' not in vis and len(vis)>=3,'Gaseado: le pega a cualquier fila, nunca al oculto '+str(sorted(vis)))
        await ev(f"arma([['Gaseado']],{TODOS})");await ev("CAMP.C.mesa.forEach(u=>u.blind=5)");r=await ev("ronda(0.5)");chk(r=={},'Gaseado: el blindaje sí lo frena '+str(r))
        await ev(f"arma([['Comando infectado']],{TODOS})");await ev("CAMP.C.mesa.forEach(u=>u.blind=5)");r=await ev("ronda(0)");chk(r=={'1':4},'Comando: ignora el blindaje pero respeta la formación '+str(r))
        await ev("arma([['Caminante','Caminante']],{3:0,5:1,2:2,1:3,4:4},{sen:1})");r=await ev("(async()=>[CAMP.vivos().every(z=>z.prov>0),await ronda(0)])()")
        chk(r[0] and list(r[1].keys())==['1'],'los provocados persiguen al Señalero aunque esté atrás '+str(r[1]))
        await ev(f"arma([['Perro infectado']],{TODOS})");await ev("un(2).oculto=true");r=await ev("(async()=>{await ronda(0.99);return un(2).oculto})()");chk(r is False,'Perro: sigue olfateando al oculto')
        # --- 4 movimiento ---
        await ev("arma([['Caminante','Caminante']],{1:0,5:1,2:3,4:4},{sen:1,ocu:1})")
        r=await ev("""(()=>{const C=CAMP.C,g0=JSON.stringify(C.grupos.map(g=>g.map(z=>z.id))),o=[];un(1).usado=true;const f5=un(5).fijo+0,f1=un(1).fijo;
          o.push(CAMP.mover(un(2),2),C.mando,C.movio,un(2).pos,un(2).oculto);o.push(CAMP.mover(un(1),4),C.mando);
          C.movio=false;o.push(CAMP.mover(un(1),un(5).pos),un(1).pos,un(5).pos,C.mando,un(1).usado,JSON.stringify(C.grupos.map(g=>g.map(z=>z.id)))===g0,un(5).fijo===f5&&un(1).fijo===f1);
          C.movio=false;C.mando=0;o.push(CAMP.mover(un(4),0));return o})()""")
        chk(r[0] is True and r[1]==2 and r[2] is True and r[3]==2,'MOVER a un puesto vacío cuesta 1 de Mando');chk(r[4] is True,'el Tirador sigue oculto al moverse')
        chk(r[5] is False and r[6]==2,'solo un movimiento por ronda');chk(r[7] is True and r[8]==1 and r[9]==0 and r[10]==1,'intercambiar dos soldados')
        chk(r[11] is True and r[12] is True and r[13] is True,'moverse no reactiva el turno, la bengala ni los sacos');chk(r[14] is False,'sin Mando no hay movimiento')
        r=await ev("(async()=>{CAMP.C.mando=3;CAMP.C.movio=true;await CAMP.finRonda();return CAMP.C.movio})()");chk(r is False,'en la ronda siguiente se puede mover otra vez')
        # --- despliegue ---
        r=await ev("""(async()=>{CAMP.turbo=true;CAMP.nueva();CAMP.salir();await CAMP.prepararPelea(CAMP.P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C,f=JSON.stringify(C.form);await CAMP.empezar();
          const a=C.mesa.map(u=>[u.s.id,u.pos]),d=C.cola[0].dest;CAMP.C.movio=false;CAMP.C.mando=3;CAMP.mover(C.mesa[0],d);await CAMP.finRonda();return [f,a,C.mesa.map(u=>[u.s.id,u.pos]),d]})()""")
        chk(json.loads(r[0])=={'1':0,'2':3,'3':1,'4':4,'5':2},'formación inicial: señalero, escopetero y zapador al frente; tirador y camillero atrás '+r[0])
        chk(r[1]==[[1,0],[2,3]],'entran 2 a su puesto '+str(r[1]));chk(len(r[2])==3 and r[2][2][1]!=r[3] and r[2][2][1]<3,'si le ganan el puesto, el que entra cae en el libre más cercano de su fila '+str(r[2]))
        # --- en pantalla: botón MOVER y arrastrar con la flecha ---
        await ev("CAMP.turbo=false;localStorage.removeItem('nmd1944_campana')");await pg.reload();await pg.wait_for_timeout(900)
        await pg.click('#mBeta');await pg.wait_for_timeout(300);await pg.click('[data-a="salir"]');await pg.wait_for_timeout(300);await pg.click('.nd.alc');await pg.wait_for_timeout(250)
        if await pg.evaluate("!!document.querySelector('#camp .pop [data-a=\"ir\"]')"):await pg.click('#camp .pop [data-a="ir"]')   # camino en niebla (beta 0.16): con miradas, tocar una «???» abre el globo MIRAR / IR A CIEGAS
        await pg.wait_for_timeout(400)
        await pg.click('[data-a="pelear"]');await pg.wait_for_timeout(600);await pg.wait_for_function("!CAMP.ocupado",timeout=20000);await pg.wait_for_timeout(300)
        fuera=await ev("[...document.querySelectorAll('.cS .pto')].filter(e=>{const r=e.getBoundingClientRect();return r.left<0||r.right>innerWidth||r.top<0||r.bottom>innerHeight+2}).length")
        chk(await ev("document.querySelectorAll('.cS .pto').length")==5 and fuera==0,'los 5 puestos se ven completos en pantalla')
        chk(await ev("document.querySelectorAll('.cS .hue.fan').length")==3,'los que faltan por entrar se ven como sombra en su puesto')
        await pg.click('[data-a="u"][data-i="0"]');await pg.wait_for_timeout(200);await pg.click('[data-a="mueve"]');await pg.wait_for_timeout(200)
        await pg.screenshot(path='/tmp/camp/F-mover-844.png');await pg.click('.cS .pto[data-p="2"] [data-a="pto"]');await pg.wait_for_timeout(500)
        chk(await ev("CAMP.C.mesa[0].pos===2&&CAMP.C.mando===2"),'botón MOVER y toque en un puesto vacío')
        await pg.click('[data-a="fin"]');await pg.wait_for_timeout(500);await pg.wait_for_function("!CAMP.ocupado",timeout=20000);await pg.wait_for_timeout(400)
        if await ev("CAMP.fase==='pelea'&&CAMP.C.mesa[0]&&CAMP.C.mesa[0].s.hp>0"):
            p0=await ev("CAMP.C.mesa[0].pos");dst=await ev("[0,1,2].find(p=>!CAMP.C.mesa.some(u=>u.s.hp>0&&u.pos===p))")
            u=await pg.query_selector('[data-a="u"][data-i="0"]');r=await u.bounding_box();t=await pg.query_selector(f'.cS .pto[data-p="{dst}"]');tr=await t.bounding_box()
            await pg.mouse.move(r['x']+r['width']/2,r['y']+r['height']/2);await pg.mouse.down();await pg.mouse.move(tr['x']+tr['width']/2,tr['y']+tr['height']/2,steps=8);await pg.wait_for_timeout(300)
            chk(await ev("document.querySelector('#cFlecha').classList.contains('mueve')"),'la flecha se pone azul sobre un puesto');await pg.screenshot(path='/tmp/camp/F-flecha-mover-844.png')
            await pg.mouse.up();await pg.wait_for_timeout(500);chk(await ev("CAMP.C.mesa[0].pos")==dst and p0!=dst,'arrastrar a un puesto también mueve')
        chk(not errs,'sin errores '+str(errs[:3]))
        await b.close()
    print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
