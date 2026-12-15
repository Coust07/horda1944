# 14-dic (noche): la mano y el héroe van pegados abajo aunque la ventana sea alta; las cartas y la flecha perdonan la puntería
# y lo que sueltas mientras corre la animación anterior no se pierde; el Camillero dispara su pistola; sin munición se ve y se oye.
import asyncio,sys,re,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
ARMA=re.search(r'ARMA="""(.*?)"""',io.open(__file__.replace('t279_campana_mano_fluida_medico_municion','t272_campana_sinergias_elites_zombis_cartas'),encoding='utf-8').read(),re.S).group(1)
UT="""window.R=q=>{const e=typeof q==='string'?document.querySelector(q):q;if(!e)return null;const r=e.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height,cx:r.left+r.width/2,cy:r.top+r.height/2,b:r.bottom}};
window.carta=k=>R('#camp .cMano .ct[data-i="'+CAMP.C.mano.indexOf(k)+'"]');window.ficha=id=>R('#camp .cS [data-id="u'+id+'"]');window.zf=z=>R('#camp .cZ [data-id="'+z.id+'"]');
window.listo=async(mano,o)=>{o=o||{};await arma(o.g||[['Caminante','Caminante'],['Caminante']],o.form||{1:0,3:1,5:2,2:3,4:4},o);gordo();const C=CAMP.C;C.mano=mano.slice();C.muni=o.muni==null?200:o.muni;CAMP.turbo=!!o.turbo;CAMP.pintar();return true};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        async def abre(w,h):
            pg=await b.new_page(viewport=dict(width=w,height=h));pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
            await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await pg.evaluate(ARMA);await pg.evaluate(UT);return pg
        # ---------------- ventana alta (la de la captura de Raúl) ----------------
        sec='[Ventana alta]';pg=await abre(1141,898);ev=pg.evaluate
        await ev("listo(['mun10','cubierto','aliento','sacos','botiquin'])")
        await pg.mouse.move(5,5);await pg.wait_for_timeout(700)
        r=await ev("(()=>{const a=R('#camp .cBajo'),h=R('#camp .cH .ft'),c=R('#camp .cMano .ct[data-i=\"2\"]'),s=R('#camp .cS'),m=R('#camp .cMid'),u=innerWidth/66.7;return [innerHeight-a.b,(innerHeight-h.b)/u,(innerHeight-c.b)/u,(s.y-m.b)/u,(a.y-R('#camp .cBar').b)/u,(c.y-a.y)/u]})()")
        chk(abs(r[0])<1 and r[1]<1.2,'la fila de abajo llega al borde y el héroe queda pegado abajo '+str([round(x,1) for x in r[:2]]))
        chk(-0.2<r[2]<1.5 and r[5]>=0,'la carta del centro se ve entera, al ras de abajo '+str([round(r[2],2),round(r[5],2)]))
        chk(r[3]>2 and abs(r[3]-r[4])<0.6,'lo que sobra se reparte parejo arriba y abajo de los soldados '+str([round(x,1) for x in r[3:5]]))
        c=await ev("carta('cubierto')")
        await pg.mouse.move(c['cx'],c['y']-40);await pg.wait_for_timeout(120);a=await ev("document.querySelectorAll('#camp .cMano .ct.alza').length")
        await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(120);d=await ev("document.querySelectorAll('#camp .cMano .ct.alza').length")
        chk(a==0 and d==1,'la mano solo se despierta con el mouse encima de una carta, no fuera de ellas '+str([a,d]))
        await pg.mouse.move(c['cx'],c['y']-60);await pg.wait_for_timeout(120)
        r=await ev("(()=>{const e=document.querySelector('#camp .cMano .ct.alza');return e?1:0})()")
        await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(350)
        r2=await ev("(()=>{const e=document.querySelector('#camp .cMano .ct.alza'),r=e.getBoundingClientRect();return [r.top,r.bottom,innerHeight]})()")
        await pg.mouse.move(c['cx'],r2[0]+12);await pg.wait_for_timeout(150);r3=await ev("document.querySelectorAll('#camp .cMano .ct.alza').length")
        chk(r3==1,'la carta levantada no se cae al subir el mouse por ella '+str(r3))
        await pg.close()
        # ---------------- tamaño base: nada se movió ----------------
        sec='[Teléfono]';pg=await abre(844,390);ev=pg.evaluate
        await ev("listo(['mun10','cubierto','aliento','sacos','botiquin'])")
        r=await ev("[R('#camp .cS').y,R('#camp .cBajo').y,R('#camp .cBajo').h,R('#camp .cH .ft').y]")
        chk(abs(r[0]-161.2)<.7 and abs(r[1]-286)<.7 and abs(r[2]-104)<.7 and abs(r[3]-288)<.7,'en 844×390 la mesa queda donde estaba '+str([round(x,1) for x in r]))
        await pg.close()
        # ---------------- cartas con el mouse ----------------
        sec='[Cartas]';pg=await abre(1334,750);ev=pg.evaluate
        async def arrastra(x0,y0,x1,y1,pasos=6,suelta=True):
            await pg.mouse.move(x0,y0);await pg.mouse.down()
            for i in range(1,pasos+1):await pg.mouse.move(x0+(x1-x0)*i/pasos,y0+(y1-y0)*i/pasos)
            if suelta:await pg.mouse.up()
        await ev("listo(['mun10','cubierto','aliento','sacos','botiquin'],{muni:0})")
        c=await ev("carta('mun10')");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('mun10')")
        hh=await ev("document.querySelector('#camp .cMano .ct').offsetHeight");y0=min(c['b'],750)-25
        await arrastra(c['cx'],y0,c['cx'],y0-hh*.16);await pg.wait_for_timeout(500)
        r=await ev("[CAMP.C.muni,CAMP.C.mano.length]");chk(r==[0,5],'subirla apenas no la juega: regresa a la mano '+str(r))
        c=await ev("carta('mun10')");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('mun10')")
        bj=await ev("R('#camp .cBajo').y");hh=await ev("document.querySelector('#camp .cMano .ct').offsetHeight");y0=min(c['b'],750)-25;y1=y0-hh*.42
        await arrastra(c['cx'],y0,c['cx'],y1);await pg.wait_for_timeout(700)
        r=await ev("[CAMP.C.muni,CAMP.C.mano.length]");chk(r==[10,4] and y1>bj,'con subirla un tercio de carta se juega, sin llegar a la mesa (soltada en y=%d, la mesa acaba en %d) %s'%(y1,bj,r))
        # de lado con el mouse también se levanta
        c=await ev("carta('cubierto')");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('cubierto')")
        await arrastra(c['cx'],c['cy'],c['cx']+40,c['cy']-3,4,False);await pg.wait_for_timeout(80)
        r=await ev("document.querySelectorAll('#camp .cMano .ct.vuelo').length");await pg.mouse.up();await pg.wait_for_timeout(350)
        r2=await ev("[CAMP.C.mano.length,CAMP.C.mando]");chk(r==1 and r2==[4,3],'con el mouse basta arrastrar para levantarla; soltada en la mano no se juega '+str([r,r2]))
        # botiquín: se va al herido más cercano aunque lo sueltes en el hueco
        await ev("listo(['botiquin','aliento'])");await ev("(()=>{const P=CAMP.P;P.plantel.forEach(s=>{s.hp=s.hpMax=10});P.plantel.find(s=>s.id===3).hp=4;CAMP.pintar()})()")
        c=await ev("carta('botiquin')");f=await ev("ficha(3)");f1=await ev("ficha(1)");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('botiquin')")
        await arrastra(c['cx'],c['cy'],f1['cx']+f1['w']*.75,f['b']+f['h']*.3,8,False);await pg.wait_for_timeout(120)
        aro=await ev("(()=>{const e=document.querySelector('#camp .ft.cdrop');return e?e.dataset.id:null})()");await pg.mouse.up();await pg.wait_for_timeout(700)
        r=await ev("[CAMP.P.plantel.find(s=>s.id===3).hp,CAMP.C.mano.includes('botiquin')]");chk(aro=='u3' and r==[9,False],'el botiquín suelto en el hueco, más cerca de un sano, se va al herido (aro verde en %s) %s'%(aro,r))
        # segundo aliento: al que ya actuó
        await ev("(()=>{CAMP.C.mesa.forEach(u=>u.usado=u.s.id===5);CAMP.C.mando=3;CAMP.pintar()})()")
        c=await ev("carta('aliento')");f=await ev("ficha(3)");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('aliento')")
        await arrastra(c['cx'],c['cy'],f['cx']+f['w']*.7,f['b']+f['h']*.25,8);await pg.wait_for_timeout(600)
        r=await ev("[CAMP.C.mesa.find(u=>u.s.id===5).usado,CAMP.C.mano.includes('aliento'),CAMP.C.mando]");chk(r==[False,False,2],'Segundo aliento se va al soldado que ya actuó '+str(r))
        # encima de una ficha manda esa ficha, aunque la carta no le sirva (el juego explica por qué)
        await ev("listo(['aliento'])");await ev("(()=>{CAMP.C.mesa.forEach(u=>u.usado=u.s.id===5);CAMP.pintar()})()")
        c=await ev("carta('aliento')");f=await ev("ficha(1)");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('aliento')")
        await arrastra(c['cx'],c['cy'],f['cx'],f['cy'],8);await pg.wait_for_timeout(500)
        r=await ev("[CAMP.C.mano.includes('aliento'),CAMP.C.mesa.find(u=>u.s.id===5).usado,/ya actu|already acted/.test(CAMP.C.msg||'')]");chk(r==[True,True,True],'soltada encima de uno que no ha actuado no se gasta y lo dice '+str(r))
        await ev("(()=>{CAMP.C.mesa.forEach(u=>u.usado=true);CAMP.C.mando=3;CAMP.pintar()})()")
        c=await ev("carta('aliento')");z=await ev("zf(CAMP.vivos()[0])");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('aliento')")
        await arrastra(c['cx'],c['cy'],z['cx'],z['y']+10,8);await pg.wait_for_timeout(500)
        r=await ev("[CAMP.C.mano.includes('aliento'),CAMP.C.mando]");chk(r==[True,3],'soltada lejos de todo soldado, sobre los zombis, regresa a la mano '+str(r))
        # lo que sueltas mientras corre la animación anterior se juega al acabar
        sec='[Sin perder el gesto]'
        await ev("listo(['mun10','mun20'],{muni:40,cl:{5:'granadero'}})");await pg.mouse.move(5,5);await pg.wait_for_timeout(600)
        f=await ev("ficha(5)");z=await ev("zf(CAMP.vivos()[0])");c=await ev("carta('mun20')");bj=await ev("R('#camp .cBajo').y")
        await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(150);await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(60)
        oc=await ev("CAMP.ocupado");await arrastra(c['cx'],c['cy'],c['cx'],bj-60,5,False);oc2=await ev("CAMP.ocupado");v=await ev("document.querySelectorAll('#camp .cMano .ct.vuelo').length");await pg.mouse.up()
        oc3=await ev("CAMP.ocupado");m0=await ev("CAMP.C.muni");esp=await ev("document.querySelectorAll('#camp .cMano .ct.vuelo.lista').length");await pg.wait_for_timeout(2800)
        r=await ev("[CAMP.C.muni,CAMP.C.mano.slice()]")
        chk(oc and oc2 and v==1,'mientras estalla la granada ya puedes levantar la siguiente carta '+str([oc,oc2,v]))
        chk(oc3 and esp==1 and m0==40 and r==[60,['mun10']],'soltada durante la animación se queda esperando en verde y se juega al acabar: munición %s → %s, mano %s'%(m0,r[0],r[1]))
        # la flecha: imán y orden en espera
        sec='[Flecha]'
        await ev("listo([],{muni:200})")
        f=await ev("ficha(1)");z=await ev("zf(CAMP.vivos()[0])");h0=await ev("CAMP.vivos()[0].hp")
        await arrastra(f['cx'],f['cy'],z['cx'],z['b']+z['w']*.2,8,False);await pg.wait_for_timeout(120)
        fij=await ev("document.querySelectorAll('#camp .ft.cblanco').length");await pg.mouse.up();await pg.wait_for_timeout(1500)
        r=await ev("[CAMP.vivos()[0].hp,CAMP.C.muni,CAMP.C.mesa.find(u=>u.s.id===1).usado]")
        chk(fij==1 and r[0]<h0 and r[1]==190 and r[2],'soltar la flecha un poco abajo del zombi cuenta: lo marca y dispara (vida %s → %s) %s'%(h0,r[0],r[1:]))
        f=await ev("ficha(3)");z2=await ev("zf(CAMP.vivos()[1])")
        await arrastra(f['cx'],f['cy'],z2['cx']+900,z2['cy'],6);await pg.wait_for_timeout(400)
        r=await ev("[CAMP.C.muni,CAMP.C.mesa.find(u=>u.s.id===3).usado]");chk(r==[190,False],'soltarla lejos de todo zombi sigue cancelando sin gastar '+str(r))
        await ev("listo([],{muni:200,cl:{5:'granadero'}})");await pg.mouse.move(5,5);await pg.wait_for_timeout(600)
        f=await ev("ficha(5)");z=await ev("zf(CAMP.vivos()[0])");f3=await ev("ficha(3)");z3=await ev("zf(CAMP.vivos()[2])")
        await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(150);await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(60)
        await arrastra(f3['cx'],f3['cy'],z3['cx'],z3['cy'],6,False);oc=await ev("CAMP.ocupado");await pg.mouse.up();us0=await ev("CAMP.C.mesa.find(u=>u.s.id===3).usado");await pg.wait_for_timeout(3200)
        r=await ev("[CAMP.C.mesa.find(u=>u.s.id===3).usado,CAMP.C.muni]");chk(oc and not us0 and r==[True,190],'una orden dada mientras estalla la granada de otro espera y se cumple '+str([oc,us0,r]))
        await pg.close()
        # ---------------- el Camillero dispara ----------------
        sec='[Camillero]';pg=await abre(844,390);ev=pg.evaluate
        r=await ev("[CAMP.CL.camillero.d,CAMP.CL.camillero.tipo,CAMP.CL.camillero.mun,CAMP.CL.camillero.cura,/pistola/.test(CAMP.CL.camillero.x[0]),/No ataca/.test(CAMP.CL.camillero.x[0])]")
        chk(r==[2,'bala',10,3,True,False],'Camillero: pistola de 2 de bala (10) y sigue curando 3; su texto lo dice '+str(r))
        await ev("listo([],{turbo:true,muni:50})");await ev("window._sfxLog=[]")
        r=await ev("(async()=>{const C=CAMP.C,u=un(4),z=CAMP.vivos()[0],h=z.hp;u.s.rg='D';const ok=await CAMP.atacar(u,z);return [ok!==false,h-z.hp,C.muni,u.usado,C.mando,CAMP.alcanza(u),u.pos]})()")
        chk(r[:5]==[True,2,40,True,2] and r[5],'desde atrás le hace 2 a un zombi, gasta 10 de munición y 1 de Mando, y usa su orden '+str(r))
        await ev("listo([],{muni:50})");await ev("window._sfxLog=[]")
        f=await ev("ficha(4)");z=await ev("zf(CAMP.vivos()[0])");h0=await ev("CAMP.vivos()[0].hp")
        await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(150)
        r0=await ev("[document.querySelector('#camp .cTab').classList.contains('apZ'),/pistol/i.test(document.querySelector('#camp .cBar .msg').textContent)]")
        await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(1300)
        r=await ev("[CAMP.vivos()[0].hp,CAMP.C.muni,window._sfxLog.includes('arma-colt')]");chk(r0==[True,True] and r[0]==h0-2 and r[1]==40 and r[2],'tocándolo y tocando a un zombi dispara, con el sonido de la pistola; la barra lo explica '+str([r0,r]))
        await ev("listo([],{turbo:true})")
        r=await ev("(async()=>{const P=CAMP.P,C=CAMP.C;P.plantel.find(s=>s.id===1).hp=5;const a=P.plantel.find(s=>s.id===1).hp;CAMP.curar(un(4),un(1));return [P.plantel.find(s=>s.id===1).hp-a,un(4).usado]})()")
        chk(r==[3,True],'y sigue curando 3 como antes '+str(r))
        await ev("listo(['todos'],{turbo:true})")
        r=await ev("(async()=>{const C=CAMP.C;await CAMP.jugarCarta(0,{z:CAMP.vivos()[0]});return [un(4).usado,C.mesa.filter(u=>u.usado).length]})()")
        chk(r[0]==False and r[1]>=3,'¡Todos a una! no le gasta la orden: queda libre para curar '+str(r))
        await ev("listo([],{turbo:true,muni:200,form:{1:0,4:4}})")
        r=await ev("(async()=>{const P=CAMP.P;P.stats.dn={};P.stats.ac={};await CAMP.botRonda();return [(P.stats.dn||{}).camillero||0,(P.stats.ac||{}).camillero||0]})()")
        chk(r[0]>=1 and r[1]>=1,'el bot: sin nadie a quien curar y con Mando y munición de sobra, el Camillero dispara '+str(r))
        await ev("listo([],{turbo:true,muni:200,form:{1:0,4:4}})")
        r=await ev("(async()=>{const P=CAMP.P;P.stats.dn={};P.stats.ac={};P.plantel.find(s=>s.id===1).hp=3;await CAMP.botRonda();return [(P.stats.dn||{}).camillero||0,(P.stats.ac||{}).camillero||0]})()")
        chk(r[0]==0,'el bot: si hay un herido, el Camillero cura en vez de disparar '+str(r))
        await ev("listo([],{turbo:true,muni:200})")
        r=await ev("(async()=>{const P=CAMP.P;P.stats.dn={};P.stats.ac={};await CAMP.botRonda();return [(P.stats.ac||{}).camillero||0,Object.keys(P.stats.ac||{}).length]})()")
        chk(r[0]==0 and r[1]>=2,'el bot: con el pelotón completo el Mando se va primero a los que pegan más fuerte '+str(r))
        # ---------------- sin munición ----------------
        sec='[Sin munición]'
        await ev("listo(['mun10','garand'],{muni:0})");await ev("window._sfxLog=[]")
        r=await ev("document.querySelector('#camp [data-id=muni] b').classList.contains('cero')");chk(r,'con 0 de munición el número sale en rojo')
        f=await ev("ficha(1)");z=await ev("zf(CAMP.vivos()[0])");h0=await ev("CAMP.vivos()[0].hp")
        await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(150);await pg.mouse.click(z['cx'],z['cy']);await pg.wait_for_timeout(250)
        r=await ev("[CAMP.vivos()[0].hp,!!document.querySelector('#camp .cRec .plc.falta'),!!document.querySelector('#camp .cMano.pide .ct.t-mun'),window._sfxLog.includes('descolgar'),/munici|ammo/i.test(document.querySelector('#camp .cBar .msg').textContent),!!document.querySelector('#cFx .sp.txt.no'),CAMP.C.mesa.find(u=>u.s.id===1).usado,CAMP.C.mando]")
        chk(r==[h0,True,True,True,True,True,False,3],'disparar sin munición: no gasta nada, el contador tiembla en rojo, brillan tus cartas de munición, suena en seco y sale el letrero '+str(r))
        await pg.wait_for_timeout(1700)
        r=await ev("[!!document.querySelector('#camp .cRec .plc.falta'),!!document.querySelector('#camp .cMano.pide')]");await ev("CAMP.pintar()");r+=await ev("[!!document.querySelector('#camp .cRec .plc.falta'),/munici|ammo/i.test(document.querySelector('#camp .cBar .msg').textContent)]")
        chk(r==[False,False,False,False],'el aviso se apaga solo, sin esperar a que se repinte la mesa '+str(r))
        await ev("window._sfxLog=[]");c=await ev("carta('garand')");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(300);c=await ev("carta('garand')")
        await arrastra(c['cx'],c['cy'],c['cx'],c['cy']-80,5);await pg.wait_for_timeout(250)
        r=await ev("[!!document.querySelector('#camp .cRec .plc.falta'),window._sfxLog.includes('descolgar'),CAMP.C.mano.length]");chk(r==[True,True,2],'querer disparar tu arma sin munición avisa igual '+str(r))
        await ev("listo([],{turbo:true,muni:0})")
        r=await ev("(async()=>{const C=CAMP.C;const ok=await CAMP.atacar(un(1),CAMP.vivos()[0]);return [ok,!!C.sinMun,/munici|ammo/i.test(C.msg||'')]})()");chk(r==[False,False,True],'en turbo (el bot) solo deja el mensaje '+str(r))
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript')
        await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
