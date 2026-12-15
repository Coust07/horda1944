# 15-dic: HERIDO DE GRAVEDAD (idea de Raúl). El soldado que llega a 0 no cae: queda tendido 2 rondas, sin actuar ni frenar, y los
# zombis no lo rematan. Curarlo lo levanta; 1 de Mando lo estabiliza (sale de la pelea con vida); 3 veces por campaña como máximo;
# al que Mammon le tiene el nombre no hay quién lo levante. Perilla T.grave.
import asyncio,sys,re,io,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
aqui=lambda n:io.open(__file__.replace('t284_campana_herido_de_gravedad',n),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"   # 1 señalero (frente izq), 3 escopetero (centro), 5 zapador (der), 2 tirador y 4 camillero atrás
MIO="""window.est=id=>{const C=CAMP.C,P=CAMP.P,s=P.plantel.find(s=>s.id===id),u=C&&C.mesa.find(u=>u.s.id===id);return {hp:s.hp,caido:s.caido||0,graves:s.graves||0,mesa:!!u,grave:u?u.grave||0:null,tend:u?CAMP.tendido(u):false,usado:u?!!u.usado:null,pos:u?u.pos:null}};
window.baja=async(id,rnd)=>{CAMP.C.mesa.forEach(u=>u.fijo=0);if(id!==1){const a=un(1),b=un(id),p=a.pos;a.pos=b.pos;b.pos=p}CAMP.P.plantel.find(s=>s.id===id).hp=1;return await ronda(rnd==null?0:rnd)};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        pg=await b.new_page(viewport=dict(width=1280,height=720));pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400);await ev(ARMA);await ev('window.juega=window.carta;0');await ev(UT);await ev(MIO)
        A=lambda extra='',g="[['Caminante','Caminante']]":"arma(%s,%s,{grave:1,sinBeng:1,frena:9%s})"%(g,F,extra)
        chk(await ev("[CAMP.T.grave,CAMP.T.graveR,CAMP.T.graveMax,CAMP.T.graveNom]")==[1,2,3,1],'perillas: encendido, 2 rondas, 3 veces, y el sin nombre no se salva')
        # ---------------- cae herido, no muere ----------------
        sec='[Tendido]';await ev(A());await ev("baja(1)");r=await ev("est(1)");st=await ev("[CAMP.P.stats.graves||0,CAMP.P.stats.bajas||0,CAMP.C.caidos.length,CAMP.C.msg]")
        chk(r['hp']==0 and r['caido']==0 and r['tend'] and r['grave']==2 and r['graves']==1 and r['mesa'] and st[:3]==[1,0,0],'el que llega a 0 no cae: queda tendido en su puesto con 2 rondas de reloj, y se le anota 1 herida '+str([r,st[:3]]))
        chk(re.search('herido de gravedad|gravely wounded',st[3] or ''),'y el aviso lo dice: «%s»'%(st[3] or '')[:90])
        r=await ev("(()=>{const u=un(1),C=CAMP.C;C.mando=3;u.usado=false;const m0=C.mando;return [CAMP.alcanza(u)&&false,CAMP.mover(u,3),(CAMP.resguardar(u),C.mando===m0),!!CAMP.amenazas().m[1],CAMP.blancos(zs()[0],0).some(x=>x.s.id===1)]})()")
        a=await ev("(async()=>{const u=un(1);u.usado=false;const z=zs()[0],h=z.hp;const r=await CAMP.atacar(u,z);un(1).usado=true;return [r,h-z.hp]})()")
        chk(r[1:]==[False,True,False,False] and a==[False,0],'tendido no ataca, no se mueve, no se resguarda, y los zombis ya no lo tienen de blanco '+str([r,a]))
        d=await ev("ronda(0)");r=await ev("est(1)");chk('1' not in d and r['hp']==0 and r['grave']==1 and r['tend'],'en el siguiente turno enemigo nadie lo remata (le pegan a otro) y su reloj baja a 1 '+str([d,r['grave']]))
        await ev("CAMP.C.ola=CAMP.C.olas.length");d=await ev("ronda(0)");r=await ev("est(1)");st=await ev("[CAMP.P.stats.bajas,CAMP.P.stats.bajasTarde||0,CAMP.C.caidos.join(),CAMP.C.msg]")
        chk(r['caido']>0 and not r['mesa'] and st[0]==1 and st[1]==1 and st[2] and re.search('murió de sus heridas|died of his wounds',st[3] or ''),'si nadie llega en 2 rondas, muere de sus heridas y Mammon se lleva su nombre '+str([r['caido'],st[:3]]))
        # ---------------- curarlo lo levanta ----------------
        sec='[Curar]';await ev(A());await ev("baja(1)");r0=await ev("(()=>{const C=CAMP.C;C.mando=3;CAMP.curar(un(4),un(1));return [C.mando,C.msg]})()");r=await ev("est(1)")
        chk(r['hp']==3 and not r['tend'] and r['grave']==0 and r['usado'] and r0[0]==2 and r['caido']==0 and re.search('levanta|gets .* back up',r0[1]),'el Camillero lo levanta con su cura (3 de vida) por 1 de Mando; esa ronda ya no actúa '+str([r['hp'],r0]))
        await ev("zs().forEach(z=>z.atq=0)");await ev("ronda(.99)");r=await ev("(async()=>{const u=un(1),z=zs()[0],h=z.hp;CAMP.C.mando=3;const q=await CAMP.atacar(u,z);return [q,h-z.hp>0,est(1).graves]})()");chk(r==[True,True,1],'a la ronda siguiente pelea normal, con su herida anotada '+str(r))
        await ev(A());await ev("baja(1)");r0=await ev("juega('botiquin',{u:un(1)})");r=await ev("est(1)");chk(r0['queda']==0 and r['hp']==5 and not r['tend'] and r['usado'],'el Botiquín también lo levanta (5 de vida) '+str([r0,r['hp']]))
        await ev(A());await ev("baja(3)");r0=[await ev("juega('aliento',{u:un(3)})"),await ev("CAMP.C.msg"),await ev("juega('trazadora',{u:un(3)})"),await ev("juega('bayoneta',{u:un(3)})")];r=await ev("est(3)")
        chk(r0[0]['queda']==1 and r0[2]['queda']==1 and r0[3]['queda']==1 and r['tend'] and re.search('primero hay que levantarlo|get him back up first',r0[1]),'las demás cartas no sirven con él tendido y no se gastan: «%s»'%r0[1])
        await ev(A(",heroe:'medico',pasiva:1"));await ev("baja(1)");r0=await ev("(()=>{CAMP.C.espec=0;return CAMP.ordenEspecial()})()");r=await ev("est(1)");chk(r0 is True and r['hp']==2 and not r['tend'],'el Triaje de Russo (+2 a todos) también lo levanta '+str([r0,r['hp']]))
        # ---------------- estabilizar ----------------
        sec='[Estabilizar]';await ev(A());await ev("baja(1)");r0=await ev("(()=>{const C=CAMP.C;C.mando=3;const q=CAMP.estabilizar(un(1));return [q,C.mando,(C.estables||[]).length,C.msg]})()");r=await ev("est(1)")
        chk(r0[:3]==[True,2,1] and r['hp']==1 and r['caido']==0 and not r['mesa'] and re.search('camilla|stretcher',r0[3]),'1 de Mando lo estabiliza: sale de la pelea en camilla y queda vivo con 1 '+str([r0[:3],r]))
        await ev(A());await ev("baja(1)");r0=await ev("(()=>{const C=CAMP.C;C.mando=0;return [CAMP.estabilizar(un(1)),est(1).tend]})()");chk(r0==[False,True],'sin Mando no se puede')
        await ev(A());r0=await ev("(()=>{CAMP.C.mando=3;return [CAMP.estabilizar(un(1)),CAMP.C.mando]})()");chk(r0==[False,3],'y a uno que está de pie no le hace nada')
        # ---------------- el tope de 3 y el que no tiene nombre ----------------
        sec='[Tope]';await ev(A());await ev("CAMP.P.plantel.find(s=>s.id===1).graves=2");await ev("baja(1)");r=await ev("est(1)");m=await ev("CAMP.C.msg");chk(r['tend'] and r['graves']==3 and re.search('Ya no aguanta otra|cannot take another',m),'la tercera vez todavía se salva, y el aviso advierte que ya no aguanta otra')
        await ev(A());await ev("CAMP.P.plantel.find(s=>s.id===1).graves=3");await ev("baja(1)");r=await ev("est(1)");chk(r['caido']>0 and not r['tend'] and r['graves']==3 and await ev("CAMP.P.stats.bajas")==1,'a la cuarta cae de una vez '+str(r))
        await ev(A());await ev("un(1).pancho=true");await ev("baja(1)");r=await ev("est(1)");chk(r['caido']>0 and r['graves']==0,'al que Mammon le tiene el nombre («Pancho») no hay quién lo levante: cae directo')
        await ev(A());await ev("CAMP.T.graveNom=0;un(1).pancho=true");await ev("baja(1)");r=await ev("est(1)");await ev("CAMP.T.graveNom=1");chk(r['tend'] and r['caido']==0,'con esa perilla apagada, sí queda tendido')
        await ev(A(",pas:{4:'morfina'}","[['Caminante']]"));await ev("baja(1)");r=await ev("est(1)");chk(r['hp']==1 and not r['tend'] and r['graves']==0,'la Morfina va antes: lo deja en 1 y no gasta una de sus 3')
        await ev(A(",amu:['rosario']","[['Caminante']]"));await ev("baja(1)");r=await ev("est(1)");chk(r['hp']==1 and not r['tend'] and r['graves']==0,'el rosario también')
        await ev("arma([['Caminante','Caminante']],%s,{sinBeng:1,frena:9})"%F);await ev("baja(1)");r=await ev("est(1)");chk(r['caido']>0 and not r['tend'] and await ev("CAMP.T.grave")==0,'con la perilla T.grave en 0 todo es como antes: cae');await ev("CAMP.T.grave=1")
        # ---------------- su puesto y el frente ----------------
        sec='[Puesto]';await ev("arma([['Caminante','Caminante']],{1:0,3:1,5:2,2:3},{grave:1,sinBeng:1,frena:9,orden:[1,3,5,2]})");await ev("baja(1)")
        r=await ev("(()=>{const C=CAMP.C,P=CAMP.P,s=P.plantel.find(s=>s.id===4),q={s,cl:s.cl,dest:0,pos:-1,fijo:0,blind:0,traz:0,gran:0,cd:0};return [typeof CAMP.entra]})()")
        r=await ev("(()=>{const C=CAMP.C;C.mando=3;C.movio=false;const ok=CAMP.mover(un(3),0);return [ok,est(3).pos,est(1).pos,est(1).tend]})()");chk(r==[True,0,1,True],'un compañero puede cambiar de puesto con él: lo jala a donde estaba '+str(r))
        await ev(A());await ev("baja(1)");d=await ev("ronda(0)");chk(('3' in d or '5' in d or 'h' in d) and '1' not in d,'su sector queda sin quien frene: los zombis se van contra el frente más cercano o contra ti '+str(d))
        # ---------------- al acabar la pelea ----------------
        sec='[Final]';await ev(A());await ev("baja(1)");await ev("(async()=>{zs().forEach(z=>z.hp=0);await CAMP.ganar()})()");r=await ev("(()=>{const s=CAMP.P.plantel.find(s=>s.id===1),R=CAMP.P.premio;return [s.hp,s.caido||0,s.graves,(R.salv||[]).length,(R.caidos||[]).length]})()")
        chk(r==[1,0,1,1,0],'si ganas con él tendido, sale con 1 de vida y la victoria lo nombra '+str(r))
        await ev(A());await ev("baja(1)");await ev("(()=>{CAMP.C.mando=3;CAMP.estabilizar(un(1))})()");await ev("(async()=>{zs().forEach(z=>z.hp=0);await CAMP.ganar()})()");r=await ev("[(CAMP.P.premio.salv||[]).length,CAMP.P.plantel.find(s=>s.id===1).hp]");chk(r==[1,1],'el estabilizado también sale en la lista '+str(r))
        await ev(A());await ev("baja(1)");await ev("CAMP.regresar(true)");r=await ev("(()=>{const s=CAMP.P.plantel.find(s=>s.id===1);return [s.hp>=1,s.caido||0,(CAMP.P.nota||[]).join(' | ')]})()");chk(r[0] and r[1]==0 and re.search('cargando|carried',r[2]),'si te retiras, lo sacas cargando: vive, y la nota del búnker lo dice «%s»'%r[2][:120])
        # ---------------- el bot ----------------
        sec='[Bot]';await ev(A());await ev("baja(1)");await ev("(async()=>{CAMP.C.mando=3;await CAMP.botRonda()})()");r=await ev("est(1)");st=await ev("[CAMP.P.stats.alzados||0,CAMP.P.stats.estables||0,CAMP.P.stats.bajas||0]");chk(st==[1,0,0] and r['caido']==0,'el bot manda al Camillero a levantarlo antes que otra cosa '+str([st,r['hp']]))
        await ev(A());await ev("(async()=>{CAMP.C.ola=CAMP.C.olas.length;await baja(1);zs().forEach(z=>z.atq=0);await ronda(.99)})()");r1=await ev("est(1)")
        await ev("(async()=>{const C=CAMP.C;un(4).usado=true;C.mando=3;C.mano=[];await CAMP.botRonda()})()");r=await ev("est(1)");chk(r1['grave']==1 and r1['tend'] and r['hp']==1 and not r['mesa'] and r['caido']==0,'sin Camillero libre y en su última ronda, el bot gasta 1 de Mando en estabilizarlo '+str([r1['grave'],r]))
        # ---------------- en pantalla ----------------
        sec='[Pantalla]';await ev("listo(['mun10','botiquin'],{g:[['Caminante','Caminante']],form:%s,grave:1,sinBeng:1,frena:9})"%F);await ev("(async()=>{CAMP.turbo=true;CAMP.P.plantel.find(s=>s.id===3).graves=2;await baja(1);zs().forEach(z=>z.atq=0);CAMP.turbo=false;CAMP.C.mano=['mun10','botiquin'];CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(500)
        r=await ev("(()=>{const e=document.querySelector('#camp .cS [data-id=\"u1\"]'),t=document.querySelector('#camp .cS [data-id=\"u3\"]');return [e.classList.contains('grv'),e.querySelector('.cin').textContent,e.querySelector('.bd.rel').textContent,e.querySelector('.bd.vid').textContent,!!e.querySelector('.bd.atq'),e.querySelectorAll('.gv u').length,e.querySelectorAll('.gv s').length,t.querySelectorAll('.gv u').length,t.querySelectorAll('.gv s').length]})()")
        chk(r[0] and re.search('HERIDO|DOWN',r[1]) and r[2:5]==['2','0',False] and r[5:]==[1,2,2,1],'el tendido se ve tendido: letrero HERIDO, reloj 2 en vez de su ataque, vida 0, y sus cruces (1 de 3); el compañero con 2 heridas enseña 2 '+str(r))
        await pg.screenshot(path='/tmp/camp/cap/g_tendido.png')
        f=await ev("ficha(1)");await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(350);await pg.mouse.move(5,5);await pg.wait_for_timeout(200)
        r=await ev("(()=>{const b=document.querySelector('#camp [data-a=\"estab\"]'),m=document.querySelector('#camp .msg');return [!!b,b&&!b.disabled,m.textContent,!!document.querySelector('#camp [data-a=\"cubre\"]'),!!document.querySelector('#camp [data-a=\"mueve\"]'),document.querySelectorAll('#camp .cTab>.cZ .pv').length]})()")
        chk(r[0] and r[1] and re.search('quedan 2 rondas|2 rounds left',r[2]) and r[3:]==[False,False,0],'al tocarlo, la barra explica y ofrece ESTABILIZAR (sin RESGUARDAR ni MOVER): «%s»'%r[2][:80])
        await pg.screenshot(path='/tmp/camp/cap/g_barra.png')
        await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(250);f4=await ev("ficha(4)");await pg.mouse.click(f4['cx'],f4['cy']);await pg.wait_for_timeout(300);await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(900);await pg.mouse.move(5,5)
        r=await ev("est(1)");cls=await ev("document.querySelector('#camp .cS [data-id=\"u1\"]').className");chk(r['hp']==3 and not r['tend'] and 'grv' not in cls,'tocar al Camillero y luego al herido lo levanta '+str(r['hp']))
        await ev("(async()=>{CAMP.turbo=true;zs().forEach(z=>z.atq=2);await baja(1);zs().forEach(z=>z.atq=0);CAMP.turbo=false;CAMP.C.mano=['mun10','botiquin'];CAMP.C.mando=3;CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(450)
        c=await ev("carta('botiquin')");f=await ev("ficha(1)");await pg.mouse.move(c['cx'],c['cy']);await pg.wait_for_timeout(250);c=await ev("carta('botiquin')");await pg.mouse.move(c['cx'],c['cy']);await pg.mouse.down()
        for i in range(1,11):await pg.mouse.move(c['cx']+(f['cx']-c['cx'])*i/10,c['cy']+(f['cy']-c['cy'])*i/10)
        await pg.wait_for_timeout(200);await pg.mouse.up();await pg.wait_for_timeout(1200);r=await ev("est(1)");chk(r['hp']==5 and not r['tend'] and r['graves']==2,'arrastrarle el Botiquín también, y ya lleva 2 heridas '+str(r))
        await ev("(async()=>{CAMP.turbo=true;zs().forEach(z=>z.atq=2);await baja(1);zs().forEach(z=>z.atq=0);CAMP.turbo=false;CAMP.C.mando=3;CAMP.pintar()})()");await pg.mouse.move(5,5);await pg.wait_for_timeout(450)
        f=await ev("ficha(1)");await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(300);bt=await ev("R('#camp [data-a=\"estab\"]')");await pg.mouse.click(bt['cx'],bt['cy']);await pg.wait_for_timeout(400)
        r=[await ev("est(1)"),await ev("!!document.querySelector('#camp .cS [data-id=\"u1\"]')"),await ev("CAMP.C.mando")];chk(r[0]['hp']==1 and not r[0]['mesa'] and r[1] is False and r[2]==2 and r[0]['graves']==3,'el botón ESTABILIZAR lo saca de la mesa por 1 de Mando '+str([r[0]['hp'],r[2]]))
        z=await ev("AYUDA_TXT=(()=>{document.querySelector('#camp [data-a=\"ayuda\"]')&&0;return 1})()")
        await ev("CAMP.T.grave=1");await pg.close()
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
