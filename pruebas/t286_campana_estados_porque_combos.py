# 15-dic · beta 0.14: Tiro limpio (el Tirador que mata sigue oculto), rasgo «En racha», sangrado, ácido,
# el porqué de cada número al tocar al soldado, y el círculo de alcance de la molotov y la granada de tu mano.
import asyncio,sys,re,io,os
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
UT=re.search(r'UT="""(.*?)"""',aqui('t279_campana_mano_fluida_medico_municion'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
MAS="""window.S=id=>CAMP.P.plantel.find(s=>s.id===id);
window.suma=L=>L.reduce((t,x,i)=>t+(i?parseInt(String(x[0]).replace('−','-').replace('+','')):+x[0]),0);
window.cuadra=()=>CAMP.C.mesa.filter(u=>u.s.hp>0).map(u=>[u.s.id,suma(CAMP.porqueD(u)),CAMP.danoVer(u).d,CAMP.porqueB(u).reduce((t,x)=>t+parseInt(x[0]),0),CAMP.blindDe(u)]);
window.pq=()=>{const g=document.querySelector('#cVoz #cPq');if(!g||!g.classList.contains('on'))return null;const r=g.getBoundingClientRect();
 const tapa=[...document.querySelectorAll('#camp .cBar .msg, #camp .cBar button, #camp .ft.u, #camp .ft.z, #camp .cMano .ct')].filter(e=>{const q=e.getBoundingClientRect();return q.width&&!(q.right<=r.left||q.left>=r.right||q.bottom<=r.top||q.top>=r.bottom)}).length;
 return {txt:g.textContent,tapa,dentro:r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,top:r.top,bottom:r.bottom,letra:parseFloat(getComputedStyle(g.querySelector('span')).fontSize)/Math.min(innerWidth/66.7,innerHeight/37.5)}};
window.quieta=z=>{z.n='Caminante';z.atq=0};window.GG=()=>CAMP.C.grupos.slice().sort((a,b)=>b.length-a.length);0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        async def abre(w,h,tactil=False):
            ctx=await b.new_context(viewport=dict(width=w,height=h),has_touch=tactil);await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
            pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await pg.evaluate("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
            await pg.evaluate(ARMA);await pg.evaluate('window.juega=window.carta;0');await pg.evaluate(UT);await pg.evaluate(MAS);return ctx,pg
        ctx,pg=await abre(1280,720);ev=pg.evaluate
        A=lambda g,extra='':"listo([],{g:%s,form:%s,sinBeng:1,turbo:1%s})"%(g,F,extra)
        # ---------------- Tiro limpio ----------------
        sec='[Tiro limpio]';await ev(A("[['Caminante','Caminante','Caminante']]"))
        r=await ev("(async()=>{const z=zs();z[0].hp=3;z[1].hp=3;const o0=un(2).oculto;await pega(2,z[0]);const a=[o0,z[0].hp<=0,un(2).oculto,!!CAMP.P.sin.limpio];await pega(2,z[2]);a.push(un(2).oculto);await pega(2,z[1]);a.push(z[1].hp<=0,un(2).oculto);return a})()")
        chk(r[:4]==[True,True,True,True],'el Tirador entra oculto, mata de un tiro y sigue oculto; queda descubierta la sinergia «Tiro limpio» '+str(r[:4]))
        chk(r[4] is False,'si su disparo no mata, se descubre como antes')
        chk(r[5:]==[True,True],'y ya descubierto, si mata se vuelve a ocultar '+str(r[5:]))
        await ev(A("[['Caminante','Caminante']]"));r=await ev("(async()=>{CAMP.T.limpio=0;const z=zs();z[0].hp=3;await pega(2,z[0]);const a=un(2).oculto;CAMP.T.limpio=1;z[1].hp=3;un(2).pancho=true;un(2).oculto=false;await pega(2,z[1]);return [a,un(2).oculto,Object.keys(CAMP.SIN).length]})()")
        chk(r==[False,False,12],'con la perilla T.limpio en 0 se descubre aunque mate; un «Pancho» no se oculta; ya son 12 sinergias '+str(r))
        # ---------------- En racha ----------------
        sec='[En racha]';await ev(A("[['Caminante','Caminante','Caminante']]"))
        r=await ev("(async()=>{S(3).ras='racha';const z=zs();z[0].hp=3;const d1=await pega(3,z[0]);const a=[z[0].hp<=0,60-z[1].hp,60-z[2].hp];const h=z[2].hp;await pega(3,z[1]);a.push(z[1].hp>0,h-z[2].hp);return a})()")
        chk(r==[True,2,0,True,0],'el Escopetero «En racha» mata a uno y el siguiente de la agrupación recibe 2; si no mata, nada '+str(r))
        await ev(A("[['Caminante']]"));r=await ev("(async()=>{S(3).ras='racha';const z=zs()[0];z.hp=3;CAMP.C.olas=[CAMP.C.grupos,[[CAMP.zom('Caminante',false)]]];await pega(3,z);return [z.hp<=0,CAMP.fase]})()");chk(r==[True,'pelea'],'si mata al último de la agrupación no pasa nada raro '+str(r))
        await ev(A("[['Caminante','Caminante','Caminante']]",",cl:{5:'granadero'}"));r=await ev("(async()=>{S(5).ras='racha';const z=zs();z[0].hp=3;await pega(5,z[0]);return [z[0].hp<=0,60-z[1].hp,60-z[2].hp]})()")
        chk(r==[True,6,4],'también sirve con un arma de área: la granada mata a uno y el siguiente recibe 2 más (4+2) '+str(r))
        r=await ev("(()=>{const cuenta=t=>{CAMP.T.racha=t;let n=0;for(let i=0;i<300;i++){const s={id:99,cl:'camillero',pel:9,ras:null,pas:'x',hp:5,hpMax:5};CAMP.veterania(s,[]);if(s.ras==='racha')n++}return n};const a=cuenta(2),b=cuenta(0);CAMP.T.racha=2;return [a>20,b]})()")
        chk(r==[True,0],'cualquier clase lo puede sacar de rasgo (hasta un Camillero); con T.racha en 0 ya no sale '+str(r))
        # ---------------- Sangrado ----------------
        sec='[Sangrado]';await ev(A("[['Perro infectado']]",",grave:1"))
        r=await ev("(async()=>{const z=zs()[0],k=CAMP.ZC;z.atq=2;const d0=await ronda(.01),s0=un(1).sangra||0;un(1).fijo=0;const d1=await ronda(.01);return [k['Perro infectado'].sangra,k['Corredor'].sangra,k['Gaseado'].acido,d0,s0,d1,un(1).sangra]})()")
        chk(r[:3]==[1,1,1],'el Perro y el Corredor dejan sangrando; el Gaseado trae ácido')
        chk(r[3]=={} and r[4]==0,'si el blindaje para todo el golpe, no hay sangrado '+str(r[3:5]))
        chk(r[5]=={'1':2} and r[6]==2,'si el Perro le hace daño, Miller queda sangrando 2 rondas '+str(r[5:]))
        r=await ev("(async()=>{quieta(zs()[0]);const a=await ronda(.01),s1=un(1).sangra,b=await ronda(.01),s2=un(1).sangra,c=await ronda(.01);return [a,s1,b,s2,c]})()")
        chk(r==[{'1':1},1,{'1':1},0,{}],'pierde 1 al empezar cada turno enemigo, dos rondas, y se acaba '+str(r))
        r=await ev("(async()=>{const C=CAMP.C;CAMP.sangrar(un(1));C.mando=3;un(4).usado=false;CAMP.curar(un(4),un(1));const a=[un(1).sangra,/hemorragia/.test(C.msg)];S(1).hp=S(1).hpMax;CAMP.sangrar(un(1));C.mando=3;un(4).usado=false;CAMP.curar(un(4),un(1));a.push(un(1).sangra,C.mando);CAMP.sangrar(un(1));S(1).hp=S(1).hpMax;const j=await juega('botiquin',{u:un(1)});a.push(un(1).sangra,j.queda);return a})()")
        chk(r==[0,True,0,2,0,0],'curarlo corta el sangrado: el Camillero (aunque esté entero de vida) y el Botiquín '+str(r))
        await ev(A("[['Caminante']]",",heroe:'medico',pasiva:1"));r=await ev("(async()=>{CAMP.sangrar(un(1));CAMP.acidar(un(3));const ok=CAMP.ordenEspecial();return [ok,un(1).sangra,un(3).acido]})()");chk(r==[True,0,0],'el Triaje de Russo limpia los dos estados '+str(r))
        await ev(A("[['Caminante']]",",grave:1"));r=await ev("(async()=>{quieta(zs()[0]);S(1).hp=1;CAMP.sangrar(un(1));await ronda(.01);const a=[CAMP.tendido(un(1)),un(1).sangra,S(1).graves];CAMP.T.grave=0;S(3).hp=1;CAMP.sangrar(un(3));await ronda(.01);a.push(!!S(3).caido);return a})()")
        chk(r==[True,0,1,True],'si el sangrado lo lleva a 0 queda herido de gravedad (y sin la regla, cae) '+str(r))
        await ev("listo([],{g:[['Caminante']],form:%s,sinBeng:1})"%F);await ev("(()=>{CAMP.sangrar(un(1));un(1).sangra=2;CAMP.acidar(un(3));CAMP.pintar()})()");await pg.wait_for_timeout(300)
        r=await ev("[(document.querySelector('#camp .ft.u[data-id=\"u1\"] .est.sg u')||{}).textContent,(document.querySelector('#camp .ft.u[data-id=\"u3\"] .est.ac u')||{}).textContent,document.querySelectorAll('#camp .ft.u .est').length]")
        chk(r==['2','2',2],'la ficha enseña la gota roja (sangrado) y la verde (ácido) con sus rondas '+str(r))
        # ---------------- Ácido ----------------
        sec='[Ácido]';await ev(A("[['Gaseado']]"))
        r=await ev("(async()=>{const C=CAMP.C;C.mesa.forEach(u=>{CAMP.masB(u,1,'sacos',1);u.traz=2;u.bayo=1});C.alam={0:1,1:1,2:1,3:1,4:1};un(2).oculto=false;const prop={1:2,2:0,3:0,4:0,5:1};await ronda(.01);const t=C.mesa.find(u=>u.acido>0),o=C.mesa.filter(u=>u!==t);return [!!t,t.acido,t.traz,t.bayo,CAMP.blindDe(t),t.fijo===(t.s.id===5?0:t.s.id===1?2:0),!!C.alam[t.pos],o.every(u=>u.traz===2&&u.bayo===1&&CAMP.blindDe(u)>0&&C.alam[u.pos]===1),/Ácido/.test(C.msg),t.s.id]})()")
        chk(r[:9]==[True,2,0,0,0,True,False,True,True],'el Gaseado le deshace sacos, trazadoras, bayoneta y alambre al que toca, y solo a él '+str(r))
        r=await ev("(async()=>{const C=CAMP.C,t=C.mesa.find(u=>u.acido>0);quieta(zs()[0]);C.mando=3;t.usado=false;CAMP.resguardar(t);const a=[t.usado,C.mando];const j=await juega('trazadora',{u:t});a.push(j.queda,t.traz);C.mando=3;await juega('cubierto');a.push(CAMP.blindDe(t),C.mesa.filter(u=>u!==t&&u.s.hp>0).every(u=>u.blind>=2));return a})()")
        chk(r==[False,3,1,0,0,True],'mientras tiene ácido no puede resguardarse ni recibe trazadoras ni «¡A cubierto!» (los demás sí) '+str(r))
        r=await ev("(async()=>{const C=CAMP.C,t=C.mesa.find(u=>u.acido>0);await ronda(.01);const a=[t.acido];await ronda(.01);a.push(t.acido,CAMP.blindDe(t)===t.fijo+(t.pos===1&&0));C.mando=3;const j=await juega('trazadora',{u:t});a.push(t.s.cl,j.queda,t.traz);return a})()")
        chk(r[:3]==[1,0,True] and (r[4:]==[0,2] if r[3] in('tirador','escopetero','senalero') else r[4:]==[1,0]),'dura 2 rondas; al quitarse vuelve el blindaje de su clase y ya se le puede poner trazadoras '+str(r))
        await ev(A("[['Caminante']]"));r=await ev("(async()=>{const C=CAMP.C;CAMP.acidar(un(3));const a=[un(3).acido];C.mando=3;un(4).usado=false;CAMP.curar(un(4),un(3));a.push(un(3).acido,/ácido/.test(C.msg));const j=await juega('trazadora',{u:un(3)});a.push(un(3).traz);CAMP.acidar(un(1));a.push(CAMP.blindDe(un(1)),un(1).fijo);return a})()")
        chk(r==[2,0,True,2,0,2],'curarlo lo limpia y ya acepta mejoras; al Señalero el ácido le anula su Blindaje 2 pero no se lo borra '+str(r))
        # ---------------- El porqué ----------------
        sec='[Porqué]';casos=[]
        for nom,extra,pre in (('normal','',''),('trazadoras, rango E y Pancho','',"un(2).traz=2;un(3).traz=2;S(3).rg='E';S(1).rg='E';un(5).pancho=true;"),('Becker, primera bala',",heroe:'francotirador',pasiva:1",''),('Sánchez con el +2 listo',",heroe:'fusilero',pasiva:1",'CAMP.C.bono3=1;'),('puestos (por encima del hombro)',',puesto:1',''),
                              ('granadero con anilla y Muro',",cl:{5:'granadero'},amu:['anilla'],heroe:'demoliciones',pasiva:1",''),('granadero sin granadas',",cl:{5:'granadero'}",'un(5).gran=0;'),('Respira y dispara',",pas:{2:'respira'}",'un(2).quieto=true;'),('ya actuó',",heroe:'francotirador',pasiva:1",'un(2).usado=true;'),
                              ('sacos, a cubierto, resguardo y pala',",amu:['pala']","")):
            await ev(A("[['Caminante','Caminante']]",extra));
            if 'sacos' in nom:await ev("(async()=>{const C=CAMP.C;C.mando=3;await juega('cubierto');C.mando=3;un(1).usado=false;CAMP.resguardar(un(1))})()")
            if pre:await ev("(()=>{%s})()"%pre)
            c=await ev("cuadra()");casos.append((nom,c,all(x[1]==x[2] and x[3]==x[4] for x in c)))
        malos=[(n,c) for n,c,o in casos if not o];chk(len(casos)==10 and not malos,'en 10 casos la suma de los renglones da la moneda de daño y el escudo de cada soldado '+str(malos[:2]))
        bz=dict((n,c) for n,c,o in casos)['sacos, a cubierto, resguardo y pala'];chk(dict((x[0],x[4]) for x in bz)=={1:6,2:2,3:4,4:2,5:3},'y los escudos de ese caso sí son los esperados (sacos, a cubierto, resguardo, pala y el propio) '+str([(x[0],x[4]) for x in bz]))
        await ev("listo([],{g:[['Caminante','Caminante']],form:%s,sinBeng:1,puesto:1})"%F);await ev("(()=>{un(2).traz=2;S(2).ras='rematador';CAMP.sangrar(un(2));CAMP.pintar()})()");await pg.wait_for_timeout(250)
        f=await ev("ficha(2)");await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(350);r=await ev("pq()")
        chk(r and r['tapa']==0 and r['dentro'] and .78<r['letra']<.95 and 'KAMINSKI' in r['txt'] and 'trazadoras' in r['txt'] and 'por encima del hombro' in r['txt'] and 'Sangra' in r['txt'] and 'Rematador' in r['txt'] and 'Oculto' in r['txt'] and 'Tiro limpio' in r['txt'],'al tocar al Tirador sale el porqué a la izquierda, sin tapar nada: '+str(r and r['txt'][:150]))
        await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(300);r0=await ev("pq()");f4=await ev("ficha(4)");await pg.mouse.click(f4['cx'],f4['cy']);await pg.wait_for_timeout(300);r=await ev("pq()")
        chk(r0 is None and r and 'LUJÁN' in r['txt'] and '+3' in r['txt'] and 'cura' in r['txt'] and 'pistola' in r['txt'],'al soltarlo se quita; el Camillero enseña su cura y su pistola: '+str(r and r['txt'][:80]))
        await ev("listo([],{g:[['Caminante','Caminante']],form:%s,sinBeng:1})"%F);await pg.wait_for_timeout(250);f4=await ev("ficha(4)");await pg.mouse.click(f4['cx'],f4['cy']);await pg.wait_for_timeout(300);r=await ev("[pq(),CAMP.C.sel&&CAMP.C.sel.t]")
        chk(r[0] is None and r[1]=='u','un soldado sin nada que explicar (sin bonos, blindaje ni estados) no abre el cuadro '+str(r))
        await ev("listo([],{g:[['Caminante','Caminante']],form:%s,sinBeng:1,puesto:1})"%F);await ev("(()=>{un(2).traz=2;CAMP.pintar()})()");await pg.wait_for_timeout(250);f=await ev("ficha(2)");await pg.mouse.click(f['cx'],f['cy']);await pg.wait_for_timeout(300);await ev("CAMP.heDice('gana')");await pg.wait_for_timeout(400);r=await ev("(()=>{const a=document.querySelector('#cGlobo').getBoundingClientRect(),b=document.querySelector('#cPq').getBoundingClientRect();return [a.bottom<=b.top+1,a.top>=0]})()");chk(r==[True,True],'si el héroe habla con el cuadro abierto, su globo sale encima y no lo tapa '+str(r))
        await pg.wait_for_timeout(300);await pg.click('#camp [data-a="info"]');await pg.wait_for_timeout(300);r=await ev("[(document.querySelector('#camp .pqz')||{}).textContent||'',pq()]");chk('trazadoras' in r[0] and 'KAMINSKI' in r[0] and r[1] is None,'el botón «?» también trae el desglose, y el cuadro flotante se esconde mientras '+str(r[0][:70]))
        await ctx.close();ctx,pg=await abre(844,390,True);ev=pg.evaluate
        await ev("listo([],{g:[['Caminante','Caminante','Caminante']],form:%s,sinBeng:1,puesto:1})"%F);await ev("(()=>{un(2).traz=2;S(2).ras='rematador';CAMP.sangrar(un(2));CAMP.acidar(un(1));CAMP.C.sel={t:'u',i:CAMP.C.mesa.indexOf(un(2))};CAMP.pintar()})()");await pg.wait_for_timeout(300);r=await ev("pq()")
        chk(r and r['tapa']==0 and r['dentro'] and .78<r['letra']<.95,'en celular acostado el cuadro también cabe y no tapa la barra, soldados, zombis ni cartas '+str(r and [r['tapa'],r['dentro'],round(r['top'])]))
        await ctx.close();ctx,pg=await abre(1280,720);ev=pg.evaluate
        # ---------------- Molotov y granada de tu mano ----------------
        sec='[Molotov]'
        for k,txt,dn,arde in (('molotov','de fuego',2,True),('granada','de explosión',4,False)):
            await ev("listo(['%s','mun10'],{g:[['Caminante','Caminante','Caminante'],['Caminante']],form:%s,sinBeng:1})"%(k,F));await pg.mouse.move(5,5);await pg.wait_for_timeout(400)
            c=await ev("carta('%s')"%k);tam=await ev("GG().map(g=>g.length)");z=await ev("zf(GG()[0][1])");await pg.mouse.move(c['cx'],c['cy']);await pg.mouse.down()
            for i in range(1,13):await pg.mouse.move(c['cx']+(z['cx']-c['cx'])*i/12,c['cy']+(z['cy']-c['cy'])*i/12)
            await pg.wait_for_timeout(300)
            r=await ev("(()=>{const fl=document.querySelector('#cFlecha'),g=document.querySelector('#camp .grp.area');return [fl.classList.contains('modo-area'),!!g,document.querySelectorAll('#camp [data-a=\"z\"].afectado').length,fl.querySelector('#cArea text').textContent,getComputedStyle(fl.querySelector('#cArea')).display!=='none',document.querySelectorAll('#camp .cTab>.cZ .pv').length]})()")
            chk(tam==[3,1] and r[0] and r[1] and r[2]==3 and txt in r[3] and '3 objetivos' in r[3] and r[4],'al apuntar la %s sale el círculo de alcance sobre la agrupación y marca a los 3: «%s»'%(k,r[3]))
            m0=await ev("CAMP.C.mando");await pg.mouse.up();await pg.wait_for_timeout(3600)
            r=await ev("[GG()[0].map(z=>60-z.hp),GG()[1].map(z=>60-z.hp),GG()[0].every(z=>z.quema>0),CAMP.C.mano.length,%d-CAMP.C.mando]"%m0)
            chk(r==[[dn,dn,dn],[0],arde,1,1],'y al soltarla le pega %d a los 3 de esa agrupación y a nadie más '%dn+str(r))
        r=await ev("(()=>{CAMP.C.mano=['garand','todos','granada'];return [CAMP.infoArea({t:'c',i:0}),(CAMP.infoArea({t:'c',i:1})||{}).t,(CAMP.infoArea({t:'c',i:2})||{}).t]})()");chk(r[0] is None and r[1]=='todos atacan' and r[2]=='4 de explosión','las demás cartas siguen igual: el arma apunta a uno y «¡Todos a una!» a la agrupación '+str(r))
        await ctx.close()
        print('ERRORES JS:',errs);chk(not errs,'sin errores de JavaScript');await b.close()
    print('\n%d OK, %d MAL'%(ok,mal))
asyncio.run(main())
