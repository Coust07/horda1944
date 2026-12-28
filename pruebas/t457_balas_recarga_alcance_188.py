# t457 · v0.99.188 · Tres reglas de combate que Raúl aprobó el 28-dic («sí hazlo») y la fila preferida en «Probar enemigos».
#   1) las cartas de bala gastan balas (un tiro 1; una ráfaga o un disparo a toda una zona 3);
#   2) recargar al frente con un enemigo CERCA que todavía tiene su reacción: te pega;
#   3) el que avanza no siempre pega: lentos no pegan, normales con desventaja, rápidos y jefes igual;
#   4) en «Probar enemigos» cada soldado trae su fila preferida («no tiene su posición favorita»).
# Documento: https://claude.ai/artifact/5XP4kb7xmtyNHo14ra9t1c · Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__))
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
AYU=re.search(r'AYU=r"""(.*?)"""',open(AQUI+'/t439_cartas_pactos_159.py',encoding='utf8').read(),re.S).group(1)
SEIS="['Sánchez','Kaminski','Dupree','Miller','El Viejo','Luján']"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
        await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();DADOS.abre();DADOS.ojos=0;DADOS.refl=0;0")
        s=open(AQUI+'/../campana.js',encoding='utf8').read();d=open(AQUI+'/../dados.js',encoding='utf8').read()
        chk('la versión es la 0.99.188 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=188)
        await ev(AYU);await ev("pelea(%s)"%SEIS)

        # ============ 1. LAS CARTAS DE BALA GASTAN BALAS ============
        r=await ev("""(()=>{const K=Object.keys(DD_CARTAS),B=K.filter(k=>A.esBalaC(DD_CARTAS[k]));return {n:B.length,tres:B.filter(k=>A.balasC(DD_CARTAS[k])===3).map(k=>DD_CARTAS[k].n).sort(),uno:B.filter(k=>A.balasC(DD_CARTAS[k])===1).length,
          marca:B.every(k=>new RegExp('<kbd class="nbl" data-tip="[^"]*">'+A.balasC(DD_CARTAS[k])+'</kbd>').test(MANOD.naipe(DD_CARTAS[k]))),sin:K.filter(k=>!A.esBalaC(DD_CARTAS[k])&&/class="nbl"/.test(MANOD.naipe(DD_CARTAS[k]))).length,otras:K.filter(k=>DD_CARTAS[k].t==='bala'&&!A.esBalaC(DD_CARTAS[k])).map(k=>DD_CARTAS[k].n)}})()""")
        chk('son 39 cartas de bala y todas gastan: no queda ninguna de bala fuera',r['n']==39 and r['otras']==[],[r['n'],r['otras']])
        chk('gastan 3 las ráfagas y los disparos a toda una zona (9 cartas); las otras 30 gastan 1',len(r['tres'])==9 and r['uno']==30 and 'Ráfaga' in r['tres'] and 'Postas a la bola' in r['tres'] and 'La Sierra' in r['tres'] and 'Nido de ametralladora' in r['tres'],r['tres'])
        chk('la carta lo dice con su ficha de balas junto al dibujo (1 o 3), y las que no son de bala no la llevan',r['marca'] and r['sin']==0,[r['marca'],r['sin']])
        r=await ev("""(async()=>{const o={},K=U('Kaminski'),k='spring';lab0();o.c0=K.cg[k];const a=await play('Kaminski','cabeza',D=>D.z[0],[19]);o.c1=K.cg[k];o.pego=a.da[0]>0;
          lab0();const b=await play('Kaminski','fila2',D=>D.z[0],[19,19]);o.c3=K.cg[k];o.dos=b.da.filter(x=>x>0).length;
          lab0();K.cg[k]=2;const c=await play('Kaminski','fila2',D=>D.z[0],[19,19]);o.falta=c.no;o.c2=K.cg[k];
          lab0();K.cg[k]=0;const e=await play('Kaminski','cabeza',D=>D.z[0],[19]);o.sin=e.no;
          lab0();K.cg[k]=1;const f=await play('Kaminski','cabeza',D=>D.z[0],[19]);o.ultima=[f.no,K.cg[k]];return o})()""")
        chk('un tiro («Tiro a la cabeza») gasta 1 bala del Springfield de Kaminski: de 5 a 4',r['c0']==5 and r['c1']==4 and r['pego'],r)
        chk('una ráfaga («Dos en fila», le pega a dos) gasta 3 de una sola vez, no una por cada uno',r['c3']==2 and r['dos']==2,r)
        chk('con 2 balas la ráfaga no se puede jugar y dice cuántas le faltan; no gasta nada',r['falta'].startswith('Le faltan balas: trae 2 y esta carta gasta 3') and r['c2']==2,r['falta'])
        chk('sin balas el tiro no se puede jugar: «Sin balas: hay que recargar»',r['sin']=='Sin balas: hay que recargar.',r['sin'])
        chk('con la última bala el tiro sí sale y el cargador queda en 0',r['ultima']==['',0],r['ultima'])
        r=await ev("""(async()=>{const o={},Du=U('Dupree'),Mi=U('Miller');lab0();const D=DADOS.D;D.z[1].dist=0;const a=await play('Dupree','postas',0,[]);o.postas=[a.no,Du.cg.m97];
          lab0();D.z[1].dist=0;const b=await play('Dupree','culatazo',D=>D.z[2],[19]);o.golpe=[b.no,Du.cg.m97];
          lab0();const g=await play('Miller','cafe',null,[]);o.cafe=[g.no,Mi.cg.colt];
          lab0();Du.cg.m97=0;U('Kaminski').cg.spring=1;const m=await play('Sánchez','munit',null,[]);o.munit=[m.no,Du.cg.m97,U('Kaminski').cg.spring];return o})()""")
        chk('un disparo a toda una zona («Postas a la bola») gasta 3 de la escopeta: de 5 a 2',r['postas']==['',2],r['postas'])
        chk('las cartas que no son de bala no gastan: un culatazo o un café dejan el cargador igual',r['golpe']==['',5] and r['cafe']==['',7],[r['golpe'],r['cafe']])
        chk('«Munición para todos» sigue llenando los cargadores',r['munit']==['',5,5],r['munit'])
        chk('las reglas del juego ya lo explican',d.count('Las cartas de bala también: un tiro gasta 1 y una ráfaga o un disparo a toda una zona gasta 3')==1 and d.count('Solo el ataque base las gasta. Las cartas no.')==0)

        # ============ 2. RECARGAR CON UN ENEMIGO CERCA ============
        r=await ev("""(async()=>{const o={},D=DADOS.D,Du=U('Dupree'),Ka=U('Kaminski');const pon=(u)=>{lab0();D.i=D.ord.indexOf(u.id);Object.keys(u.cg).forEach(k=>u.cg[k]=0);D.z.forEach(z=>{z.dist=2;z.f=Object.assign({},z.f,{hab:[]})});D.z[2].dist=0};
          pon(Du);o.op=!!A.recOp(Du);DADOS.forza([19]);let h=Du.hp;await A.recargaU(Du);o.frente=[h-Du.hp>0,Du.cg.m97,Du.rap,D.z[2].rea];
          pon(Ka);o.opA=!!A.recOp(Ka);DADOS.forza([19]);h=Ka.hp;await A.recargaU(Ka);o.atras=[h-Ka.hp,Ka.cg.spring,Ka.rap,D.z[2].rea];
          pon(Du);D.z[2].rea=1;o.opR=!!A.recOp(Du);DADOS.forza([19]);h=Du.hp;await A.recargaU(Du);o.yaReac=[h-Du.hp,Du.cg.m97];
          pon(Du);D.z[2].sre=1;o.opS=!!A.recOp(Du);
          pon(Du);D.z[2].dist=1;o.opL=!!A.recOp(Du);DADOS.forza([19]);h=Du.hp;await A.recargaU(Du);o.lejos=[h-Du.hp,Du.cg.m97];
          pon(Du);Du.rap=1;await A.recargaU(Du);o.sinRap=Du.cg.m97;DADOS.forza([]);return o})()""")
        chk('al frente y con un enemigo CERCA que tiene su reacción: recarga, pero le pegan y el enemigo gasta su reacción',r['op'] and r['frente']==[True,5,1,1],r['frente'])
        chk('desde atrás recargar es seguro: cargador lleno y ni un rasguño',(not r['opA']) and r['atras']==[0,5,1,0],r['atras'])
        chk('si ese enemigo ya gastó su reacción (o no tiene), no le pega',(not r['opR']) and r['yaReac']==[0,5] and not r['opS'],[r['opR'],r['yaReac'],r['opS']])
        chk('si no hay nadie en CERCA, tampoco',(not r['opL']) and r['lejos']==[0,5],r['lejos'])
        chk('sigue costando la rápida: sin rápida no recarga',r['sinRap']==0,r['sinRap'])
        chk('el botón avisa «te pegan» y el robot recarga por el mismo camino',d.count("recOp(u)?'te pegan':'rápida'")==1 and d.count('await recargaU(u)')>=2 and d.count('u.cg[k]=maxCg(u,k);O=opciones(u)')==0)

        # ============ 3. EL QUE AVANZA NO SIEMPRE PEGA ============
        r=await ev("""(async()=>{const o={},D=DADOS.D;const corre=async(vel,dist,jefe)=>{lab0();const z=D.z[1];z.f=Object.assign({},z.f,{vel,hab:[],mul:null,jefe:jefe?1:0,ras:[],leg:null});z.f.atq=[Object.assign({},z.f.atq[0],{al:0})];D.z.forEach(q=>{if(q!==z)q.dist=2});z.dist=dist;const h=D.u.reduce((s,u)=>s+u.hp,0),L0=D.log.length;DADOS.forza([19,2]);await A.turnoZ(z);DADOS.forza([]);
            return {d:z.dist,dano:h-D.u.reduce((s,u)=>s+u.hp,0)>0,log:D.log.slice(L0).map(l=>l[0]).join(' | '),desv:z.est.desv||0}};
          o.lento=await corre(6,1);o.lento0=await corre(6,0);o.normal=await corre(9,1);o.normal0=await corre(9,0);o.rapido=await corre(12,1);o.rapido2=await corre(12,2);o.jefe=await corre(6,1,1);o.jefe9=await corre(9,1,1);o.vel3=await corre(3,1);
          o.gr=[A.avNo({vel:6,ras:[]}),A.avNo({vel:6,ras:[],jefe:1}),A.avNo({vel:9,ras:['lento']}),A.avMal({vel:9,ras:[]}),A.avMal({vel:9,ras:[],jefe:1}),A.avMal({vel:12,ras:[]}),A.avMal({vel:6,ras:[]})];
          const G={no:0,mal:0,ig:0,j:0};DD_Z.forEach(z=>{if(z.jefe)G.j++;else if(A.avNo(z))G.no++;else if(A.avMal(z))G.mal++;else G.ig++});o.G=G;return o})()""")
        chk('un lento (velocidad 6) que tiene que caminar: llega a CERCA y ese turno ya no pega',r['lento']['d']==0 and not r['lento']['dano'] and 'ya no le da tiempo de pegar' in r['lento']['log'],r['lento'])
        chk('el mismo lento, si ya estaba CERCA, pega normal',r['lento0']['dano'],r['lento0'])
        chk('un normal (velocidad 9) que camina pega con desventaja: tira dos dados (19 y 2), se queda con el 2 y falla',r['normal']['d']==0 and not r['normal']['dano'] and r['normal']['desv']==0,r['normal'])
        chk('el mismo normal sin caminar tira un solo dado (19) y pega',r['normal0']['dano'],r['normal0'])
        chk('un rápido (velocidad 12) camina y pega normal; desde LEJOS cruza las dos zonas y pega',r['rapido']['dano'] and r['rapido']['d']==0 and r['rapido2']['dano'] and r['rapido2']['d']==0,[r['rapido'],r['rapido2']])
        chk('a los jefes no les cambia nada: caminan y pegan normal, sean de 6 o de 9',r['jefe']['dano'] and r['jefe9']['dano'],[r['jefe'],r['jefe9']])
        chk('los de velocidad 3 siguen como antes: si avanzan no pegan',not r['vel3']['dano'] and r['vel3']['d']==0,r['vel3'])
        chk('los grupos: lento 6 sí · jefe de 6 no · rasgo «lento» sí · normal 9 con desventaja · jefe de 9 no · rápido no · lento no lleva desventaja',r['gr']==[True,False,True,True,False,False,False],r['gr'])
        chk('de los 70 enemigos: 19 lentos, 23 normales, 11 rápidos y 17 jefes (lo que dice el documento)',r['G']=={'no':19,'mal':23,'ig':11,'j':17},r['G'])
        chk('la ficha del enemigo dice su grupo y las reglas lo explican',d.count("' · lento: si avanza, ese turno no ataca'")==1 and d.count("' · si avanza, ataca con desventaja'")==1 and d.count('<b>El que avanza no siempre pega.</b>')==1)
        chk('sin errores de página (reglas)',not E,E);await c.close()

        # ============ 4. «PROBAR ENEMIGOS»: LA FILA PREFERIDA ============
        c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}');localStorage.setItem('nmd1944_parry_visto',JSON.stringify({n:2}))}catch(e){}")
        await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800)
        await ev("document.querySelector('#intro').style.display='none';DADOS.abre();DADOS.ojos=0;DADOS.refl=0;DADOS.cfg.dif=1;DADOS.cfg.L=['Rezagado','Rezagado'];DADOS.pinta();0")
        await ev("DADOS.modo(1);0");await g.click('[data-dd=arma]');await w(300);await g.click('[data-dd=va]')
        for _ in range(400):
            await w(50)
            if await ev("!!DADOS.D&&!DADOS.D.ini&&!DADOS.ocup&&DADOS.D.i>=0"):break
        await w(400)
        r=await ev("""(()=>{const D=DADOS.D,o={};D.u.forEach(u=>o[u.n]=[u.h.gp==null?null:u.h.gp,u.h.gm==null?null:u.h.gm,u.h.gt||null,u.fila]);return {o,gp:document.querySelectorAll('#dd .ddC .gp').length,mal:document.querySelectorAll('#dd .ddC .gp.mal').length,on:document.querySelectorAll('#dd .ddC .gp.on').length,tpl:DD_HT['Miller'].gp===undefined&&DD_HT['Kaminski'].gp===undefined}})()""")
        o=r['o']
        chk('en «Probar enemigos» cada soldado trae su fila preferida: El Viejo y Dupree al frente, Kaminski y Luján atrás',o['El Viejo'][:3]==[0,None,'c'] and o['Dupree'][:3]==[0,None,'d'] and o['Kaminski'][:3]==[1,None,'d'] and o['Luján'][:3]==[1,None,'c'],o)
        chk('Miller prefiere el frente y empieza atrás, en su fila mala, para que se vean los dos colores',o['Miller']==[0,1,'c',1],o['Miller'])
        chk('el sargento no lleva fila preferida',o['Sánchez'][0] is None,o['Sánchez'])
        chk('las cartas de los soldados enseñan su marca: 5 con fila, 4 en la suya (amarillo) y 1 en la mala (rojo)',r['gp']==5 and r['on']==4 and r['mal']==1,[r['gp'],r['on'],r['mal']])
        chk('las plantillas no se tocaron: la campaña sigue poniendo la fila de cada soldado',r['tpl'])
        chk('sin errores de página («Probar enemigos»)',not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL);sys.exit(1)
asyncio.run(main())
