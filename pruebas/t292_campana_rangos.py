# 15-dic · beta 0.19 y 0.20 · ASCENSOS y PASIVAS POR RANGO, tandas 1 y 2 (40 de familia + 10 generales).
# Sorteo (2 de la familia + 1 general), apertura por rango (C, B, A; S mejora la general), ascensos por peleas y por jefe,
# cada pasiva en la pelea, el porqué que cuadra con el número de la ficha, y la interfaz.
import asyncio,sys,re,io,os,json
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"   # Miller (señalero) frente izq · Dupree (escopetero) frente centro · El Viejo (zapador) frente der · Kaminski (tirador) atrás izq · Luján (camillero) atrás der
MAS="""window.S=id=>CAMP.P.plantel.find(s=>s.id===id);window.RP={};window.RPon=0;window.NP=['pies','pies','pies'];
CAMP._n1=CAMP.nueva;CAMP.nueva=()=>{CAMP._n1();if(RPon)CAMP.P.plantel.forEach(s=>{const r=RP[s.id];s.pr=(r||[]).concat(NP).slice(0,3);s.rg='A';s.prHp=0})};
// pelea con todos en rango A y las pasivas que diga rp={id:[claves]} (los demás sin ninguna); zombis gordos y quietos salvo o.atq
window.pl=async(rp,o)=>{o=o||{};RP=rp||{};RPon=1;CAMP.T.rangos=1;CAMP.T.caracter=0;await arma(o.g||[['Caminante','Caminante','Caminante']],o.form||"""+F+""",Object.assign({sinBeng:1},o));RPon=0;
 CAMP.vivos().forEach(z=>{z.hp=z.max=o.zhp||60;z.atq=o.atq||0});return true};
window.pon=(id,ks)=>{S(id).pr=(ks||[]).concat(NP).slice(0,3)};
window.dv=id=>CAMP.danoVer(un(id)).d;window.suma=L=>L.reduce((t,x,i)=>t+(i?parseInt(String(x[0]).replace('−','-').replace('+','')):+x[0]),0);
window.cuadra=id=>suma(CAMP.porqueD(un(id)))===dv(id);window.cuadraB=id=>CAMP.porqueB(un(id)).reduce((t,x)=>t+parseInt(x[0]),0)===CAMP.blindDe(un(id));
window.dA=(id,z)=>CAMP.danoA(un(id),z,CAMP.CL[un(id).cl].d,CAMP.CL[un(id).cl].tipo);
window.mata=async z=>{if(!(z.hp>0))return;z.hp=1;await CAMP.golpe(z,5,'filo')};0"""
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)

        sec='[Apagado]'
        r=await ev("[CAMP.T.rangos,(CAMP.nueva(),CAMP.P.plantel.every(s=>!s.pr))]")
        chk(r==[0,True],'con ?prueba viene apagado: nadie trae pasivas de rango (las pruebas viejas no cambian) '+str(r))
        await ev(ARMA);await ev(MAS)

        sec='[Sorteo]'
        r=await ev("""(()=>{CAMP.T.rangos=1;CAMP.turbo=true;const o={n:0,tres:true,fam:true,gen:true,dist:true,off:false,combos:{},gens:{}};for(let i=0;i<80;i++){CAMP._n1();for(const s of CAMP.P.plantel){o.n++;const p=s.pr||[];
          if(p.length!==3)o.tres=false;if(!(CAMP.PR[p[0]]&&CAMP.PR[p[1]]&&CAMP.PR[p[0]].f===CAMP.PRF[s.cl]&&CAMP.PR[p[1]].f===CAMP.PRF[s.cl]))o.fam=false;if(!(CAMP.PR[p[2]]&&CAMP.PR[p[2]].f==='g'))o.gen=false;if(p[0]===p[1])o.dist=false;if(p.some(k=>CAMP.PR[k].off))o.off=true;
          (o.combos[s.cl]=o.combos[s.cl]||{})[p.slice(0,2).sort().join('+')]=1;o.gens[p[2]]=1}}
          o.combos=Object.values(o.combos).map(x=>Object.keys(x).length);o.gens=Object.keys(o.gens).length;o.ini=CAMP.P.plantel.map(s=>s.rg+CAMP.prN(s)).join(' ');return o})()""")
        chk(r['n']==400 and r['tres'] and r['fam'] and r['gen'] and r['dist'],'cada soldado nace con 3: dos distintas de la bolsa de su familia y una general '+str(r['n']))
        chk(not r['off'],'las que quedan para la tanda 2 no entran al sorteo')
        chk(min(r['combos'])>=6 and r['gens']==10,'dos soldados de la misma clase no salen iguales: combinaciones por clase %s, generales vistas %d'%(r['combos'],r['gens']))
        chk(r['ini']=='D0 D0 E0 D0 C1','al empezar solo El Viejo (rango C) trae una abierta: '+r['ini'])
        r=await ev("Object.values(CAMP.PR).reduce((o,p)=>{const k=p.off?'off':p.f==='g'?'g':p.f==='x'?'rara':'fam';o[k]=(o[k]||0)+1;return o},{})")
        chk(r=={'fam':40,'g':10,'off':2,'rara':1},'tandas 1 y 2: 40 de familia y 10 generales construidas, 2 en espera, y 1 rara aparte («En su sitio», etapa 1 del 16-dic) '+json.dumps(r))

        sec='[Ascensos]'
        r=await ev("""(()=>{CAMP._n1();const s=CAMP.sold('Prueba','tirador','E');s.pr=['puntoalto','cabeza','pato'];s.prHp=0;const o=[],nv=[];const paso=(n,j)=>{for(let i=0;i<n;i++)CAMP.ascenso(s,nv,j);o.push(s.rg+CAMP.prN(s)+'/'+s.hpMax)};
          o.push(s.rg+CAMP.prN(s)+'/'+s.hpMax);paso(1);paso(1);paso(2);paso(3);paso(4);paso(12);paso(1,true);return [o,nv.map(x=>x[1]).join(' ')]})()""")
        chk(r[0]==['E0/6','E0/6','D0/7','C1/8','B2/9','A3/10','A3/10','S3/13'],'E→D con 2 peleas, C con 2 más, B con 3 más, A con 4 más; A no sube por peleas; S solo con jefe (y Sangre de pato da +1 de vida en S) '+str(r[0]))
        chk(r[1]=='rg rg pr rg pr rg pr rg','cada ascenso se anota, y la pasiva que abre también: '+r[1])
        r=await ev("""(async()=>{RPon=0;CAMP.T.rangos=1;CAMP.T.caracter=0;await arma([['Caminante']],"""+F+""",{sinBeng:1});const P=CAMP.P;S(3).asc=1;S(5).asc=2;S(2).rg='A';S(2).asc=0;CAMP.C.tipo='oculto';const h3=S(3).hpMax,p5=S(5).pr[1];
          for(const z of zs())await mata(z);for(let i=0;i<3&&CAMP.fase==='pelea';i++)await CAMP.finRonda();const nv=(P.premio||{}).nuevos||[];if(P.premio){P.premio.botin=null;P.premio.cartas=null}P.asc=[];if(P.legado)P.legado.length=0;CAMP.turbo=false;CAMP.pintar();const tx=document.querySelector('#camp').innerText;CAMP.turbo=true;
          return [CAMP.fase,S(3).rg,S(3).hpMax-h3,S(5).rg,CAMP.prN(S(5)),S(2).rg,nv.some(x=>x[0]===3&&x[1]==='rg'),nv.some(x=>x[0]===5&&x[1]==='pr'),tx.includes('asciende a rango'),tx.includes('Con el rango aprendió'),tx.includes(CAMP.PR[p5].n[0])]})()""")
        chk(r==['premio','D',1,'B',2,'S',True,True,True,True,True],'al ganar una pelea: Dupree sube a D (+1 de vida), El Viejo a B y abre su segunda pasiva, y Kaminski (A, en la mesa contra un jefe oculto) llega a S; el premio lo cuenta '+str(r))

        sec='[Tiradores]'
        r=await ev("""(async()=>{await pl({});const z=zs()[0],o={};o.b5=CAMP.blindDe(un(5));const b=dv(2);pon(2,['puntoalto']);o.punto=[dv(2)-b,cuadra(2)];
          pon(2,['cabeza']);z.hp=z.max;const c1=dA(2,z);z.hp=z.max-1;o.cabeza=c1-dA(2,z);
          pon(2,['untiro']);z.hp=1;CAMP.C.mando=3;un(2).usado=false;await CAMP.atacar(un(2),z);const m1=CAMP.C.mando;const z2=zs()[0];z2.hp=1;un(2).usado=false;await CAMP.atacar(un(2),z2);o.untiro=[m1,CAMP.C.mando];return o})()""")
        b5=r['b5']
        chk(r['punto']==[1,True],'Punto alto: +1 desde atrás, y el porqué cuadra '+str(r['punto']))
        chk(r['cabeza']==2,'A la cabeza: +2 contra un zombi con la vida completa')
        chk(r['untiro']==[3,2],'Un tiro, una baja: matar de un disparo devuelve 1 de Mando, una vez por ronda '+str(r['untiro']))
        r=await ev("(async()=>{await pl({});const a=CAMP.C.inf.length;await pl({2:['halcon']});return [a,CAMP.C.inf.length]})()")
        chk(r[1]==r[0]+1,'Ojo de halcón: el informe identifica a un zombi más '+str(r))

        sec='[Escopeteros]'
        r=await ev("""(async()=>{await pl({});const z=zs()[0],o={};pon(3,['meladebes']);const m0=dA(3,z);un(3).pegoZ=z.id;un(3).pegoR=CAMP.C.ronda-1;o.me=dA(3,z)-m0;un(3).pegoR=CAMP.C.ronda-2;o.me2=dA(3,z)-m0;
          pon(3,['culatazo']);z.atq=3;un(3).usado=false;CAMP.C.mando=3;await CAMP.atacar(un(3),z);o.cul=[z.hp>0,z.supr,CAMP.atqZ(z)];
          pon(3,['cartucho']);CAMP.C.muni=0;un(3).usado=false;CAMP.C.mando=3;const h=z.hp,r1=await CAMP.atacar(un(3),z);un(3).usado=false;CAMP.C.mando=3;const r2=await CAMP.atacar(un(3),z);o.cart=[r1,z.hp<h,r2,CAMP.C.muni];return o})()""")
        chk(r['me']==2 and r['me2']==0,'Me la debes: +2 contra el que le pegó la ronda anterior, y solo esa ronda '+str([r['me'],r['me2']]))
        chk(r['cul']==[True,1,2],'Culatazo: el zombi que sobrevive pega 1 menos esa ronda '+str(r['cul']))
        chk(r['cart']==[True,True,False,0],'Cartucho en el bolsillo: dispara una vez sin munición, la segunda ya no '+str(r['cart']))
        r=await ev("""(async()=>{await pl({1:['meladebes'],3:['meladebes'],5:['meladebes']},{atq:5});await ronda(.5);const u=CAMP.C.mesa.find(x=>x.pegoZ&&x.s.hp>0);if(!u)return [false];const z=zs().find(x=>x.id===u.pegoZ),w=zs().find(x=>x.id!==u.pegoZ);return [!!z,u.pegoR===CAMP.C.ronda-1,z&&w?dA(u.s.id,z)-dA(u.s.id,w):null]})()""")
        chk(r==[True,True,2],'y en una ronda de verdad queda anotado quién le pegó '+str(r))

        sec='[Zapadores y Señaleros y Sanitarios]'
        r=await ev("""(async()=>{await pl({5:['terreno','alambre2','pala'],1:['bengala2','linea','luz'],4:['vendaje','bolsallena','palabras']},{natural:1});const z=zs()[0],o={};
          o.terr=[CAMP.blindDe(un(5)),cuadraB(5),!!(CAMP.C.alam||{})[2]];const p0=dA(5,z);z.supr=1;const p1=dA(5,z);z.supr=0;z.quema=1;const p2=dA(5,z);z.quema=0;o.pala=[p1-p0,p2-p0];
          o.linea=CAMP.C.mano.length-CAMP.T.mano;await CAMP.bengala(un(1));o.beng=CAMP.T.bengCd-un(1).cd;z.prov=2;const l1=dA(2,z);pon(1,[]);o.luz=l1-dA(2,z);z.prov=0;
          S(3).hp=10;CAMP.C.mando=3;const bl=CAMP.blindDe(un(3));CAMP.curar(un(4),un(3));o.cura=[CAMP.blindDe(un(3))-bl,CAMP.C.mando,cuadraB(3)];S(3).hp=10;un(4).usado=false;CAMP.curar(un(4),un(3));o.cura2=CAMP.C.mando;
          const q0=dv(2);CAMP.C.caidos=[S(1)];o.pal=[dv(2)-q0,cuadra(2)];CAMP.C.caidos=[];
          S(3).hp=10;CAMP.C.muni=0;pon(4,['buenojo']);pon(2,['recoge']);CAMP.prInicio(CAMP.P.plantel);o.ini=[S(3).hp,CAMP.C.muni];return o})()""")
        chk(r['terr']==[b5+1,True,True],'Buen terreno: un saco más al entrar (el porqué del blindaje cuadra) · Segundo alambre: alambre en su puesto '+str(r['terr']))
        chk(r['pala']==[2,2],'Pala afilada: +2 contra suprimidos y contra los que arden')
        chk(r['linea']==1 and r['beng']==1 and r['luz']==1,'Línea abierta: una carta más en la primera mano · Segunda bengala: recarga 1 ronda antes · Luz roja: +1 de todos al zombi jalado '+str([r['linea'],r['beng'],r['luz']]))
        chk(r['cura']==[1,3,True] and r['cura2']==2,'Vendaje preventivo: +1 de blindaje al curado · Bolsa llena: la primera cura no gasta Mando, la segunda sí '+str(r['cura'])+str(r['cura2']))
        chk(r['pal']==[1,True],'Últimas palabras: si cayó un compañero, +1 a todos (y cuadra) '+str(r['pal']))
        chk(r['ini']==[11,5],'Buen ojo: el más herido recupera 1 al empezar · Recoge lo que hay: empiezas con 5 de munición '+str(r['ini']))

        sec='[Granaderos]'
        r=await ev("""(async()=>{await pl({3:['mecha','onda']},{cl:{3:'granadero'}});const o={},a=dv(3),c=cuadra(3);pon(3,['onda']);o.mecha=[a-dv(3),c];await pega(3,zs()[0]);o.onda=zs().length===3&&zs().every(x=>x.supr>=1);return o})()""")
        chk(r['mecha']==[1,True],'Mecha corta: +1 a sus explosiones, y el porqué cuadra '+str(r['mecha']))
        chk(r['onda'],'Onda: los que sobreviven a su granada quedan pegando 1 menos')

        sec='[Lanzallamas]'
        r=await ev("""(async()=>{await pl({3:['tanque','mechalenta','cortina']},{cl:{3:'lanzallamas'}});const o={},z=zs()[0],mu=CAMP.CL.lanzallamas.mun;CAMP.C.muni=200;await pega(3,z);const m1=CAMP.C.muni;o.qm=zs().every(x=>x.qmas===1&&x.quema>0);
          z.atq=3;o.cort=[CAMP.atqZ(z)];pon(3,['mechalenta']);o.cort.push(CAMP.atqZ(z));pon(3,['tanque','mechalenta','cortina']);z.atq=0;const h=z.hp;await CAMP.finRonda();o.tick=h-z.hp-CAMP.T.quema;
          await pega(3,z);o.tanque=[200-m1,m1-CAMP.C.muni===mu];return o})()""")
        chk(r['tanque']==[0,True],'Tanque lleno: el primer ataque no gasta munición, el segundo sí '+str(r['tanque']))
        chk(r['qm'] and r['tick']==1,'Mecha lenta: lo que prende pierde 1 más por ronda '+str(r['tick']))
        chk(r['cort']==[2,3],'Cortina de fuego: los que arden pegan 1 menos mientras él esté en pie '+str(r['cort']))
        r=await ev("""(async()=>{const o=[];for(const ks of [['ceniza'],[]]){await pl({3:ks},{cl:{3:'lanzallamas'},g:[['Tanquista infectado','Caminante']]});const t=zn('Tanquista infectado');await CAMP.golpe(t,999,'fuego');o.push(t.hp>0,!!t.renacio)}return o})()""")
        chk(r==[False,False,True,True],'Ceniza: el Tanquista que muere ardiendo ya no renace (sin la pasiva, sí) '+str(r))

        sec='[Ametralladores]'
        r=await ev("""(async()=>{await pl({3:['emplazado','artillero','sostenido']},{cl:{3:'ametrallador'}});const o={},z=zs()[0];const e1=CAMP.blindDe(un(3)),cb=cuadraB(3);pon(3,['artillero','sostenido']);o.empl=[e1-CAMP.blindDe(un(3)),cb];
          o.art=[CAMP.prZ(un(3),z,1)];zs()[2].hp=0;o.art.push(CAMP.prZ(un(3),z,1));pon(3,['sostenido']);const s=[dv(3)];for(let i=0;i<3;i++){await pega(3,z);await CAMP.finRonda();s.push(dv(3))}o.sost=s.map(x=>x-s[0]);o.cua=cuadra(3);
          CAMP.C.mando=3;CAMP.C.movio=false;CAMP.mover(un(3),4);o.mov=dv(3)-s[0];pon(3,['emplazado']);o.empl2=CAMP.blindDe(un(3))-(e1-1);return o})()""")
        chk(r['empl']==[1,True] and r['empl2']==0,'Emplazado: +1 de blindaje mientras no se mueva (cuadra); al moverse lo pierde '+str(r['empl'])+str(r['empl2']))
        chk(r['art']==[1,0],'Pulso de artillero: +1 contra agrupaciones de 3 o más '+str(r['art']))
        chk(r['sost']==[0,1,2,2] and r['cua'] and r['mov']==0,'Fuego sostenido: +1 por ronda seguida disparando, tope 2, y se pierde al moverse (el porqué cuadra) '+str(r['sost']))

        sec='[Generales]'
        r=await ev("""(async()=>{await pl({},{cl:{5:'escopetero'}});const o={},z=zs()[0],b=dv(3);pon(3,['buenpulso']);const a1=dv(3)-b;pon(3,['hermano']);const a2=dv(3)-b;pon(3,['buenpulso','hermano','madrugador']);o.dos=[a1,a2,dv(3)-b,cuadra(3)];
          CAMP.C.mando=3;un(3).usado=false;await CAMP.atacar(un(3),z);o.mad=[CAMP.C.ronda,CAMP.C.mando];o.pulso2=dv(3)-b;await CAMP.finRonda();await pega(3,z);o.mad.push(CAMP.C.ronda,CAMP.C.mando);
          pon(3,['pato','estomago']);CAMP.sangrar(un(3),z);CAMP.sangrar(un(5),z);o.pato=[un(3).sangra||0,un(5).sangra===CAMP.T.sangraR];CAMP.acidar(un(3),z);CAMP.acidar(un(5),z);o.est=[un(3).acido===Math.max(1,CAMP.T.acidoR-1),un(5).acido===CAMP.T.acidoR];
          S(3).rg='S';pon(3,['pies','pies','estomago']);un(3).acido=0;CAMP.acidar(un(3),z);o.estS=un(3).acido||0;S(3).rg='A';
          pon(3,['ultimo']);un(3).acido=0;const u0=dv(3),b0=CAMP.blindDe(un(3));CAMP.C.mesa.forEach(u=>{if(u.s.id!==3)u.s.hp=0});o.ult=[dv(3)-u0,CAMP.blindDe(un(3))-b0,cuadra(3),cuadraB(3)];return o})()""")
        chk(r['dos']==[1,1,2,True],'Buen pulso +1 en el primer ataque · Hermano de armas +1 con uno de su familia al lado · juntas +2 y el porqué cuadra '+str(r['dos']))
        chk(r['pulso2']==1,'después de su primer ataque, Buen pulso ya no suma (queda solo Hermano de armas)')
        chk(r['mad']==[1,3,2,2],'Madrugador: en la ronda 1 actúa sin gastar Mando; en la 2 ya paga '+str(r['mad']))
        chk(r['pato']==[0,True] and r['est']==[True,True] and r['estS']==0,'Sangre de pato no sangra · Estómago de hierro: el ácido dura 1 ronda menos, y en rango S no le hace nada '+str(r['pato'])+str(r['est']))
        chk(r['ult']==[2,1,True,True],'Último en caer: solo en pie hace +2 y tiene +1 de blindaje (cuadran los dos porqués) '+str(r['ult']))
        r=await ev("""(async()=>{const o=[];for(const ks of [['nocturno'],[]]){await pl({1:ks,3:ks,5:ks},{atq:5});CAMP.C.noche=true;const am=CAMP.amenazas().m,ids=Object.keys(am),d=await ronda(.5);o.push(ids.length>0&&ids.every(id=>am[id].d===(d[id]||0)),ids.reduce((t,id)=>t+(d[id]||0),0))}return o})()""")
        chk(r[0] is True and r[2] is True and r[3]>r[1]>=0,'Ojo nocturno: de noche le pegan menos, y el número rojo de aviso dice lo mismo que lo que recibe '+str(r))
        r=await ev("""(()=>{CAMP._n1();const s=S(3);s.pr=['pies','pies','veterano'];s.rg='A';s.prHp=0;const h=s.hpMax;CAMP.prAplica(s);const a=s.hpMax-h;s.rg='S';CAMP.prAplica(s);const b=s.hpMax-h;CAMP.prAplica(s);return [a,b,s.hpMax-h]})()""")
        chk(r==[1,2,2],'Veterano: +1 de vida máxima, +2 en rango S, y no se aplica dos veces '+str(r))
        r=await ev("""(async()=>{const o=[];for(const v of [0,.99]){CAMP._n1();const P=CAMP.P,s=P.plantel[0];s.rg='A';s.pr=['pies','pies','comepoco'];CAMP.salir();const R=Math.random,r0=P.rac;let n=0;Math.random=()=>n++?R():v;await CAMP.irA(CAMP.alcanzables()[0].n.id);Math.random=R;o.push(r0-P.rac)}return o})()""")
        chk(r==[0,1],'Come poco: cuando sale la tirada, la parada no gasta ración '+str(r))

        sec='[Tanda 2]'
        r=await ev("""(async()=>{const o=[];for(const ks of [['contratiro'],[]]){await pl({1:ks,2:ks,3:ks,4:ks,5:ks},{g:[['Gaseado']],atq:1});const z=zs()[0];await ronda(.5);o.push(60-z.hp,CAMP.C.mesa.filter(u=>u.ctiro).length)}return o})()""")
        chk(r[0]>0 and r[1]==1 and r[2]==0 and r[3]==0,'Contratiro: al que le pega de lejos le devuelve su disparo, una vez '+str(r))
        r=await ev("""(async()=>{const o=[];for(const ks of [['limpia'],[]]){await pl({3:ks});const [a,b]=zs();a.hp=2;const d=dA(3,a);un(3).usado=false;CAMP.C.mando=3;await CAMP.atacar(un(3),a);o.push(d-2,60-b.hp)}return o})()""")
        chk(r[0]>0 and r[1]==r[0] and r[3]==0,'Limpia trincheras: lo que sobra al matar pasa al siguiente de la agrupación '+str(r))
        r=await ev("""(async()=>{const o=[];for(const ks of [['tapon'],[]]){await pl({1:ks,3:ks,5:ks},{atq:2});const d=await ronda(.5);o.push(d.h||0)}return o})()""")
        chk(r[0]==0 and r[1]>0,'Tapón: con él al frente nadie se cuela hasta ti (sin él, sí) '+str(r))
        r=await ev("""(async()=>{const G=[['Caminante','Caminante'],['Caminante','Caminante']],o={};await pl({3:['barrido']},{cl:{3:'ametrallador'},g:G});const g1=CAMP.C.grupos[1].slice();await pega(3,CAMP.C.grupos[0][0]);o.barr=g1.every(x=>x.supr>=1);
          await pl({3:['caliente']},{cl:{3:'ametrallador'},g:G});const z=CAMP.C.grupos[0][0],g0=CAMP.C.grupos[0].slice();await pega(3,z);await CAMP.finRonda();await pega(3,z);const q2=g0.some(x=>x.quema>0);await CAMP.finRonda();await pega(3,z);o.cal=[q2,g0.every(x=>x.quema>0)];
          await pl({3:['brazo']},{cl:{3:'granadero'},g:G});const h1=CAMP.C.grupos[1].slice();await pega(3,CAMP.C.grupos[0][0]);o.brazo=h1.every(x=>x.hp<60);
          const c=[];for(const ks of [['cuidado'],[]]){await pl({3:ks},{cl:{3:'granadero'},g:[['Portador','Caminante']]});zn('Portador').hp=1;await pega(3,zn('Portador'));c.push(zs().length)}o.cui=c;
          await pl({3:['cauteriza']},{cl:{3:'lanzallamas'}});un(5).sangra=2;await pega(3,zs()[0]);o.cau=un(5).sangra;return o})()""")
        chk(r['barr'],'Barrido: su ráfaga suprime también a la agrupación vecina')
        chk(r['cal']==[False,True],'Cañón caliente: a la tercera ronda seguida disparando, su ataque prende '+str(r['cal']))
        chk(r['brazo'],'Brazo largo: su granada le hace daño también a la agrupación vecina')
        chk(r['cui']==[1,3],'Con cuidado: su granada mata al Portador sin que suelte Caminantes (sin la pasiva salen 2) '+str(r['cui']))
        chk(r['cau']==0,'Cauteriza: al atacar le quita el sangrado al compañero de al lado')
        r=await ev("""(async()=>{await pl({5:['tunel']});const C=CAMP.C;C.mando=0;C.movio=true;const a=CAMP.mover(un(5),1),p=[un(5).pos,un(3).pos,C.mando],b=CAMP.mover(un(5),2);return [a,p,b]})()""")
        chk(r==[True,[1,2,0],False],'Túnel: cambia de puesto con un compañero sin gastar Mando, una vez por ronda '+str(r))
        r=await ev("""(async()=>{const o=[];for(const ks of [['desactivador'],[]]){await pl({1:ks,3:ks,5:ks},{g:[['Dinamitero']],atq:5});const am=CAMP.amenazas().m,av=Object.values(am).reduce((t,x)=>t+x.d,0),d=await ronda(.5);o.push(av,Object.values(d).reduce((t,x)=>t+x,0),zs().length)}return o})()""")
        chk(r[:3]==[0,0,0] and r[3]>0 and r[4]>0,'Desactivador: el Dinamitero que lo alcanza no explota ni le hace daño, y el aviso rojo lo sabe '+str(r))
        r=await ev("""(async()=>{const o=[];for(const ks of [['triage'],[]]){await pl({4:ks},{grave:1});const u=un(3);u.s.hp=0;u.grave=2;o.push(CAMP.tendido(u));CAMP.C.mando=3;CAMP.curar(un(4),u);o.push(u.s.hp)}return o})()""")
        chk(r==[True,5,True,3],'Triage: al herido de gravedad lo levanta con 2 más de vida '+str(r))
        r=await ev("""(async()=>{await pl({1:['clave']});const c=CAMP.CARTAS.cubierto,v=CAMP.prCostoVer(c),a=await carta('cubierto');CAMP.C.mando=3;const b=await carta('cubierto');return [c.m-v,c.m-a.mando,c.m-b.mando,a.queda,b.queda]})()""")
        chk(r==[1,1,0,0,0],'Clave: la primera orden de la pelea cuesta 1 de Mando menos, la segunda ya no '+str(r))
        r=await ev("""(async()=>{const o=[];for(const ks of [['corre'],[]]){RP={1:ks};RPon=1;CAMP.T.rangos=1;CAMP.turbo=true;CAMP.nueva();RPon=0;CAMP.salir();const P=CAMP.P;await CAMP.prepararPelea(P.mapa.N.find(n=>n.c===1),'combate',false);const C=CAMP.C;C.orden=[2,3,1,4,5];await CAMP.empezar();const a=C.mesa.length;CAMP.vivos().forEach(z=>z.atq=0);await CAMP.finRonda();o.push(a,CAMP.C.mesa.length)}return o})()""")
        chk(r==[2,4,2,3],'Corre y avisa: al entrar, el siguiente de la fila entra con él '+str(r))
        r=await ev("""(async()=>{const o=[];for(const ks of [['manosrapidas'],[]]){await pl({3:ks});await pega(3,zs()[0]);CAMP.C.mando=3;const b=CAMP.blindDe(un(3));CAMP.resguardar(un(3));const b1=CAMP.blindDe(un(3));CAMP.C.mando=3;CAMP.resguardar(un(3));o.push(b1-b,CAMP.blindDe(un(3))-b1)}return o})()""")
        chk(r[0]>0 and r[1]==0 and r[2]==0,'Manos rápidas: después de atacar todavía puede resguardarse, una vez por pelea '+str(r))

        sec='[Interfaz]'
        r=await ev("""(()=>{CAMP._n1();const s=S(5);s.pel=2;const t=CAMP.prTxt(s),l=CAMP.pelLista(),n=S(1);n.pel=0;const t0=CAMP.prTxt(n);return [(t.match(/●/g)||[]).length,(t.match(/○/g)||[]).length,t.includes('se abre en rango B'),t.includes('se abre en rango A'),t.includes('Asciende en'),t0.includes('todavía no lo conoces'),l.includes('○'),l.includes(CAMP.PR[s.pr[0]].n[0])]})()""")
        chk(r==[1,2,True,True,True,True,True,True],'la ficha del soldado y VER PELOTÓN muestran las tres: ● abierta, ○ cerrada con el rango en que se abre, y cuánto falta para ascender '+str(r))

        sec='[Bot]'
        r=await ev("""(async()=>{const o={n:0,gana:0,asc:0,err:0};CAMP.T.rangos=1;CAMP.T.caracter=1;for(let i=0;i<10;i++){CAMP._n1();try{const x=await CAMP.auto(500);o.n++;if(x.fin==='mapa1')o.gana++;o.asc+=CAMP.P.stats.ascensos||0}catch(e){o.err++;o.e=String(e)}}return o})()""")
        chk(r['n']==10 and r['err']==0 and r['asc']>10,'10 campañas del bot con rangos y pasivas: ninguna truena y hay ascensos '+json.dumps(r))

        await b.close()
        print('ERRORES JS:',errs[:4])
        chk(not errs,'sin errores de JavaScript')
        print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
