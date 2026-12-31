# t451 · v0.99.176 · ETAPA 5 del documento «Los 6 soldados»: CAMBIO DE ROL y ARMAS DE OTRA FAMILIA.
# Rol: al llegar a Maestro en una afín puede tomarla como rol principal, en el búnker: su ataque base y su fila preferida pasan a ser los de esa familia;
# conserva vida, CA y atributos; su familia de origen se queda como Competente; puede regresar cuando quiera.
# Armas: quien tiene árbol puede cargar un arma de otra familia; competente = sin castigo, sin competencia = tira con desventaja.
# Usa el laboratorio de t435 (lab0, U, A, play, pelea). Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
import os as _o,sys as _s;_s.path.insert(0,_o.path.dirname(_o.path.abspath(__file__)))
from sin_ingles import limpio   # v0.99.214: el código de la pelea sin las envolturas del inglés
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT;M=os.path.dirname(os.path.abspath(__file__))+'/'
AYU=re.search(r'AYU=r"""(.*?)"""',open(M+'t435_pendiente155.py',encoding='utf8').read(),re.S).group(1)
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:800])
NUEVA="""(()=>{DADOS.cierra&&DADOS.cierra();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();CAMP.T.c1Siempre=0;CAMP.turbo=false;window.S=n=>CAMP.P.plantel.find(s=>s.nom===n);
 window.F=s=>{const h=CAMP.ddSold(s);return {n:h.n,n0:h.n0||null,cl:h.cl,pg:h.pg,ca:h.ca,at:h.at,bg:h.bg,bm:h.bm,ac:h.ac.map(a=>[a.n,a.b==null?null:a.b,a.torpe?1:0,a.d||'']),arF:h.arF||null,arT:h.arT,ar:h.ar,cp:h.cp,pr:h.pr.map(p=>p.k),gt:h.gt,gp:h.gp,frq:h.frq||null,son:h.son,filaT:h.fila}};
 window.arma=(fam,rg,tp,rar)=>{const P=CAMP.P;P.wpId=(P.wpId||0)+1;const w={id:P.wpId,fam,rg,tp:tp||1,rar:rar||'com',q:[]};CAMP.wpArm().push(w);return w};CAMP.abrir();return CAMP.fase})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}")
        await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800);await ev("document.querySelector('#intro')?.remove();0")
        s=open(M+'../campana.js',encoding='utf8').read();ds=limpio(open(M+'../dados.js',encoding='utf8').read())
        chk('la versión es la 0.99.176 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=176)
        # ============ 1. CAMBIO DE ROL ============
        r=await ev(NUEVA);chk('campaña del capítulo 1 abierta en el búnker',r=='bunker',r)
        r=await ev("""(()=>{const v=S('El Viejo'),o={};v.gp=1;v.gm=4;o.antes=F(v);o.wp0=JSON.stringify(v.wp);o.p0=CAMP.arbRolPuede(v,'esc');v.ar.cp.esc=2;o.p2=CAMP.arbRolPuede(v,'esc');o.pon2=CAMP.arbRolPon(v,'esc');v.ar.cp.esc=3;o.p3=CAMP.arbRolPuede(v,'esc');o.otra=CAMP.arbRolPuede(v,'san');o.noaf=CAMP.arbRolPuede(v,'tir');
          o.pon=CAMP.arbRolPon(v,'esc');o.fam=[CAMP.ddFam(v),CAMP.ddFam0(v)];o.rol=F(v);o.wp=v.wp&&v.wp.fam;o.guard=v.ar.wps&&v.ar.wps['El Viejo']&&v.ar.wps['El Viejo'].fam;o.cl=v.cl;o.hp=[v.hp,v.hpMax];o.gp=[v.gp,v.gm];
          const de=(f,q)=>Object.values(DD_CARTAS).filter(c=>c.de===f&&DD_ORI[c.id]===q);o.bas=de('El Viejo','B').every(c=>CAMP.arbJuega(v,'El Viejo',c.id));o.tie=de('El Viejo','T').concat(de('El Viejo','M'),de('El Viejo','J')).some(c=>CAMP.arbJuega(v,'El Viejo',c.id));
          const H=CAMP.ddHeroe(1),bar=CAMP.ddBaraja([H,CAMP.ddSold(v)]);o.barRol=de('Dupree','B').every(c=>bar[c.id]>=1);o.barOri=de('El Viejo','B').every(c=>bar[c.id]>=1);o.pozo=de('Dupree','T').some(c=>CAMP.ddPozo('T').includes('d_'+c.id));o.pozoOri=de('El Viejo','T').some(c=>CAMP.ddPozo('T').includes('d_'+c.id));return o})()""")
        a,ro=r['antes'],r['rol']
        chk('sin ser Maestro no se puede tomar el rol (ni Competente ni Diestro)',not r['p0'] and not r['p2'] and not r['pon2'],r)
        chk('con Maestro sí; solo en esa afín, no en la otra ni en una familia que no es suya',r['p3'] and not r['otra'] and not r['noaf'] and r['pon'],r)
        chk('la familia de su rol pasa a ser Escopetero; la de nacimiento sigue siendo Zapador',r['fam']==['Dupree','El Viejo'] and r['cl']=='zapador' and ro['n']=='Dupree' and ro['n0']=='El Viejo' and ro['cl']=='Escopetero',r['fam'])
        chk('su ataque base pasa a ser el arma de esa familia: Escopeta y Culatazo en vez de Pala y Colt',[x[0] for x in a['ac']]==['Pala','Colt 1911'] and [x[0] for x in ro['ac']]==['Escopeta M1897','Culatazo'],[a['ac'],ro['ac']])
        chk('conserva su vida, su CA y sus atributos',ro['pg']==a['pg'] and ro['ca']==a['ca'] and ro['at']==a['at'] and r['hp'][0]==r['hp'][1],[a['pg'],ro['pg'],a['ca'],ro['ca']])
        chk('y pega con SUS bonos: la escopeta con el de armas de fuego, el culatazo con el de cuerpo a cuerpo',ro['bg']==a['bg'] and ro['bm']==a['bm'] and ro['ac'][0][1]==a['bg'] and ro['ac'][1][1]==a['bm'],[ro['ac'],a['bg'],a['bm']])
        chk('trae el arma de esa familia; la suya se guarda con él',r['wp']=='Dupree' and r['guard']=='El Viejo' and 'Escopeta M1897' in ro['arT'],[r['wp'],r['guard'],ro['arT']])
        chk('su fila preferida no cambia si ya era la de esa familia (los dos van al frente)',r['gp']==[1,4],r['gp'])
        chk('el bono de su fila preferida es el de su rol (el Escopetero pega más; el Zapador aguantaba más)',a['gt']=='c' and ro['gt']=='d',[a['gt'],ro['gt']])
        chk('su familia de origen se queda como Competente: sus básicas sí, las de tienda, mapa y la legendaria no',r['bas'] and not r['tie'] and ro['cp'].get('El Viejo')==1,ro['cp'])
        chk('a la baraja entran las cartas del rol y las básicas de su origen',r['barRol'] and r['barOri'])
        chk('la tienda ya ofrece cartas del Escopetero y deja de ofrecer las del Zapador',r['pozo'] and not r['pozoOri'],r)
        chk('gana la pasiva de la familia de su rol («A quemarropa») y conserva las que ya había abierto',set(a['pr']).issubset(set(ro['pr'])) and 'quemarropa' in ro['pr'],ro['pr'])
        chk('su voz y sus ojos siguen siendo los suyos (la pelea usa su familia de nacimiento)',"FRQ[u.h.n0||u.n]" in ds and "u.h.oj:u.h.n0||u.n" in ds and ro['frq'] is None)
        r2=await ev("(()=>{const v=S('El Viejo');localStorage.setItem(CAMP.CLAVE,JSON.stringify(CAMP.P));CAMP.cargar();const q=S('El Viejo');return {rol:q.ar.rol,fam:CAMP.ddFam(q),wp:q.wp&&q.wp.fam,ac:F(q).ac.map(x=>x[0])}})()")
        chk('el rol queda guardado con la partida',r2=={'rol':'esc','fam':'Dupree','wp':'Dupree','ac':['Escopeta M1897','Culatazo']},r2)
        r=await ev("(()=>{const v=S('El Viejo'),o={};o.q=CAMP.arbRolQuita(v);o.f=F(v);o.wp=JSON.stringify(v.wp);o.gp=[v.gp,v.gm];o.rol=v.ar.rol;o.fam=CAMP.ddFam(v);o.q2=CAMP.arbRolQuita(v);return o})()")
        f=r['f'];chk('puede regresar a su rol de origen: vuelve su Pala, su Colt y su arma',r['q'] and not r['q2'] and r['rol'] is None and r['fam']=='El Viejo' and f['n']=='El Viejo' and f['n0'] is None and [x[0] for x in f['ac']]==['Pala','Colt 1911'] and f['ac']==a['ac'] and json.loads(r['wp'])['fam']=='El Viejo',r)
        chk('y su fila preferida y su fila mala, como estaban',r['gp']==[1,4] and f['gt']=='c',r['gp'])
        # la fila preferida cuando la de la familia es la otra
        r=await ev("""(()=>{const m=S('Thomas Miller'),o={};m.ar.cp.gra=3;m.ar.cp.ame=3;m.gp=3;m.gm=1;o.t=[DD_HT.Miller.fila,DD_HT.Novak.fila,DD_HT.Dupree.fila];o.a=CAMP.arbRolPon(m,'gra');o.gp1=[m.gp,m.gm];o.b=CAMP.arbRolPon(m,'ame');o.rol=m.ar.rol;o.ac=F(m).ac.map(x=>x[0]);o.gp2=[m.gp,m.gm];o.q=CAMP.arbRolQuita(m);o.gp3=[m.gp,m.gm];
          const v=S('El Viejo');v.ar.cp.san=3;v.gp=1;v.gm=4;o.v=CAMP.arbRolPon(v,'san');o.vgp=[v.gp,v.gm];o.vac=F(v).ac.map(x=>x[0]);o.vq=CAMP.arbRolQuita(v);o.vgp2=[v.gp,v.gm];v.gm=0;CAMP.arbRolPon(v,'san');o.vgp3=[v.gp,v.gm];CAMP.arbRolQuita(v);v.gm=null;CAMP.arbRolPon(v,'san');o.vgp4=[v.gp,v.gm];CAMP.arbRolQuita(v);return o})()""")
        chk('Miller (atrás) a Granadero: sigue atrás; y puede pasar directo de un rol a otro',r['a'] and r['gp1']==[3,1] and r['b'] and r['rol']=='ame' and r['ac'][0]=='BAR M1918' and r['q'] and r['gp3']==[3,1],r)
        chk('El Viejo (al frente) a Sanitario: su fila preferida pasa a ser atrás y la mala queda al frente; con Vendar entre sus acciones',r['v'] and r['vgp'][0]>2 and r['vgp'][1] is not None and r['vgp'][1]<3 and 'Vendar' in r['vac'] and r['vgp2']==[1,4],r)
        chk('si no tenía fila mala de verdad, no le sale una al cambiar de rol',r['vgp3'][0]>2 and r['vgp3'][1]>2 and r['vgp4'][1] is None,[r['vgp3'],r['vgp4']])
        # ============ 2. LA PANTALLA (desde la v0.99.177: como las maquetas de Raúl) ============
        await ev(NUEVA);await ev("(()=>{const v=S('El Viejo');v.ar.cp.esc=3;v.ar.cp.san=1;arma('Dupree','D',2,'rar');arma('Miller','E',3,'poc');arma('El Viejo','C',1);CAMP.pintar&&CAMP.pintar();return 0})()")
        await g.click('#camp [data-a="pelo"]');await w(600);await ev("(()=>{const b=[...document.querySelectorAll('#camp .pxI')].find(x=>/Viejo/.test(x.textContent));b&&b.click()})()");await w(500)
        r=await ev("({btn:(document.querySelector('#camp .pxTop .pxArb')||{}).textContent,bases:[...document.querySelectorAll('#camp [data-a=\"wpBase\"]')].map(e=>[e.dataset.id2,e.textContent]),dar:[...document.querySelectorAll('#camp [data-a=\"wpDar\"]')].map(e=>e.textContent.split(' ')[0]),tx:[...document.querySelectorAll('#camp .pxW small')].map(e=>e.textContent),at:[...document.querySelectorAll('#camp .pxAt.pxAtC i')].map(e=>e.textContent.slice(0,3)),lab:[...document.querySelectorAll('#camp .pxR dt')].map(e=>e.textContent.trim()),eq:(document.querySelector('#camp .pxAn .pxEq')||{}).textContent,pts:(document.querySelector('#camp .pxAf.pts')||{}).textContent||''})")
        chk('«Pelotón y armas» trae arriba a la derecha el botón ÁRBOL DE HABILIDADES','ÁRBOL DE HABILIDADES' in (r['btn'] or ''),r['btn'])
        chk('EN COMBATE con sus seis atributos en caja; el arma que trae dice ✓ EQUIPADA y cuántos puntos lleva para el siguiente tipo',r['at']==['FUE','DES','CON','INT','SAB','CAR'] and 'En combate' in r['lab'] and 'EQUIPADA' in (r['eq'] or '') and '0 / 200' in r['pts'] and 'Mejora a tipo 2' in r['pts'],r)
        chk('en el armero salen las armas base de las familias que sabe usar (Escopetero y Sanitario), con EQUIPAR',r['bases']==[['Dupree','EQUIPAR'],['Luján','EQUIPAR']],r['bases'])
        chk('y las del armero de otras familias, también con EQUIPAR: la que no sabe usar avisa «sin competencia: tira con desventaja»',r['dar']==['EQUIPAR']*3 and any('Escopetero' in t and 'sin competencia' not in t for t in r['tx']) and any('Señalero' in t and 'sin competencia: tira con desventaja' in t for t in r['tx']),r)
        await g.click('#camp .pxTop .pxArb');await w(600)
        VE="""({h2:(document.querySelector('#camp .arbTit h2')||{}).textContent,volver:(document.querySelector('#camp .arbV')||{}).textContent||'',rol:[...document.querySelectorAll('#camp .arbR')].map(e=>[e.textContent,e.disabled,e.dataset.id2]),pie:(document.querySelector('#camp .arbPie')||{}).textContent||'',cab:[...document.querySelectorAll('#camp .arbH')].map(e=>e.innerText.replace(/\\n/g,' | ')),tx:(document.querySelector('#camp .arbTx')||{}).textContent||'',det:(document.querySelector('#camp .arbDet h3')||{}).textContent})"""
        r=await ev(VE)
        chk('el árbol, en el búnker, ofrece TOMAR COMO ROL solo en la afín donde ya es Maestro, y regresa al expediente',r['h2']=='ÁRBOL DE EL VIEJO' and r['rol']==[['TOMAR COMO ROL',False,'esc']] and 'VOLVER AL EXPEDIENTE' in r['volver'],r)
        chk('abajo explica qué cambia y qué conserva','Conserva su vida, su CA y sus atributos' in r['pie'] and 'se cambia en el búnker' not in r['pie'],r['pie'])
        await g.click('#camp .arbN[data-id2="c:esc:3"]');await w(350);a=await ev(VE);await g.click('#camp .arbN[data-id2="c:san:1"]');await w(350);b2=await ev(VE)
        chk('las casillas de Maestro y de Competente lo dicen en el panel','rol principal' in a['tx'] and a['det']=='Maestro' and 'usa sus armas sin desventaja' in b2['tx'] and b2['det']=='Competente',[a['tx'],b2['tx']])
        await g.click('#camp .arbR');await w(600)
        r=await ev(VE);q=await ev("({rol:S('El Viejo').ar.rol,guard:JSON.parse(localStorage.getItem(CAMP.CLAVE)).plantel.find(s=>s.nom==='El Viejo').ar.rol})")
        chk('al tocarlo toma el rol, queda guardado y el árbol lo muestra: «Rol principal», y en su origen «Origen» con VOLVER A ZAPADOR',q=={'rol':'esc','guard':'esc'} and 'Origen' in r['cab'][0] and 'Rol principal' in r['cab'][1] and r['rol']==[['VOLVER A ZAPADOR',False,'']] and 'VOLVER AL EXPEDIENTE' in r['volver'],[q,r])
        await g.screenshot(path='/tmp/a5/t451-rol.jpg',type='jpeg',quality=85)
        await g.click('#camp .arbV');await w(600)
        r=await ev("({exp:!!document.querySelector('#camp .pxE'),sub:(document.querySelector('#camp .pxSub b')||{}).textContent,arma:(document.querySelector('#camp .pxAn b')||{}).textContent||'',bases:[...document.querySelectorAll('#camp [data-a=\"wpBase\"]')].map(e=>e.dataset.id2)})")
        chk('al volver regresa al expediente, que ya dice su rol y trae la escopeta',r['exp'] and 'rol Escopetero' in r['sub'] and r['arma'].startswith('Escopeta M1897') and r['bases']==['El Viejo','Luján'],r)
        await g.screenshot(path='/tmp/a5/t451-exp.jpg',type='jpeg',quality=85)
        await ev("(()=>{const b=document.querySelector('#camp [data-a=\"wpBase\"][data-id2=\"Luján\"]');b&&b.click()})()");await w(500)
        r=await ev("({wp:S('El Viejo').wp,fijo:S('El Viejo').wpFijo,ac:F(S('El Viejo')).ac.map(x=>[x[0],x[2]]),arF:F(S('El Viejo')).arF,arma:(document.querySelector('#camp .pxAn b')||{}).textContent,nota:[...document.querySelectorAll('#camp .pxAd small')].map(e=>e.textContent).join(' '),arm:CAMP.wpArm().length})")
        chk('EQUIPAR le pone el arma base de esa familia: su primer ataque es esa arma, sin castigo, y el resto de su rol se queda',r['wp']['fam']=='Luján' and r['fijo']==r['wp']['id'] and r['ac']==[['Colt 1911',0],['Culatazo',0]] and r['arF']=='Luján' and 'la sabe usar' in r['nota'] and r['arm']==3,r)
        await ev("document.querySelector('#camp [data-a=\"okz\"]').click()");await w(400)
        # fuera del búnker el botón del rol está apagado
        r=await ev("(()=>{const v=S('El Viejo');CAMP.fase='mapa';CAMP.arbVe(v);const b=document.querySelector('#camp .arbR'),o={dis:b&&b.disabled,pie:(document.querySelector('#camp .arbPie')||{}).textContent||'',volver:(document.querySelector('#camp .arbV')||{}).textContent||''};b&&(b.disabled=false,b.click());o.rol=v.ar.rol;document.querySelector('#camp [data-a=\"okm\"]').click();CAMP.fase='bunker';return o})()")
        chk('fuera del búnker el botón está apagado, lo avisa, y aunque se fuerce no cambia el rol',r['dis'] is True and 'El rol se cambia en el búnker' in r['pie'] and r['rol']=='esc' and 'VOLVER AL MAPA' in r['volver'],r)
        # ============ 3. ARMAS DE OTRA FAMILIA ============
        await ev(NUEVA)
        r=await ev("""(()=>{const m=S('Thomas Miller'),v=S('El Viejo'),o={};o.m0=F(m);const h=arma('El Viejo','E',2,'poc');o.sirve=CAMP.wpSirve(m,h);o.cabe=CAMP.wpCabe(m,h);o.sabe=CAMP.arbSabe(m,'El Viejo');o.base=CAMP.wpUsaBase(m,'El Viejo');o.dar=CAMP.wpDar(m.id,h.id);o.m1=F(m);o.arm1=CAMP.wpArm().length;
          const alto=arma('El Viejo','A',1);o.nivel=CAMP.wpCabe(m,alto);CAMP.wpArm().pop();
          o.vuelve=CAMP.wpUsaBase(m,'Miller');o.m2=F(m);o.arm2=CAMP.wpArm().map(w=>w.fam+w.rg+w.tp);
          v.ar.cp.esc=1;o.vb=CAMP.wpUsaBase(v,'Dupree');o.v1=F(v);o.vfijo=v.wpFijo===v.wp.id;const mejor=arma('El Viejo','D',1);const R=CAMP.wpAuto();o.auto=[R.length,v.wp.fam];v.wpFijo=0;const R2=CAMP.wpAuto();o.auto2=[R2.length,v.wp.fam];
          const k=CAMP.sold('Kaminski','tirador','C');CAMP.P.plantel.push(k);const esc=arma('Dupree','E',2);o.sinArbol=[CAMP.wpCabe(k,esc),CAMP.wpDar(k.id,esc.id)];CAMP.P.plantel.pop();return o})()""")
        m0,m1=r['m0'],r['m1']
        chk('un arma de otra familia: las que se ponen solas siguen siendo las de su rol, pero a mano sí se la puedes dar',not r['sirve'] and r['cabe'] and r['dar'],r)
        chk('sin competencia: su primer ataque es esa arma y tira con desventaja; sus otros ataques no cambian',not r['sabe'] and m1['ac'][0][0]=='Pala' and m1['ac'][0][2]==1 and m1['ac'][1][0]==m0['ac'][1][0] and m1['ac'][1][2]==0 and m1['arF']=='El Viejo',m1['ac'])
        chk('pega con SU bono cuerpo a cuerpo, no con el del Zapador',m1['ac'][0][1]==m0['bm'],[m1['ac'][0],m0['bm']])
        chk('el arma base de una familia que no sabe usar no se la puede sacar de la nada',not r['base'])
        chk('sigue pidiendo el nivel del arma',not r['nivel'])
        chk('puede volver a su arma; la ajena regresa al armero',r['vuelve'] and r['m2']['ac'][0]==m0['ac'][0] and r['m2']['arF'] is None and r['arm2']==['El ViejoE2'],r['arm2'])
        v1=r['v1'];chk('ya Competente en Escopetero, El Viejo usa la escopeta sin castigo y conserva su Colt',r['vb'] and [x[0] for x in v1['ac']]==['Escopeta M1897','Colt 1911'] and v1['ac'][0][2]==0 and v1['arF']=='Dupree',v1['ac'])
        chk('lo que escoges a mano no te lo cambia el reparto automático; si lo sueltas, vuelve a ponerle la mejor de su rol',r['vfijo'] and r['auto']==[0,'Dupree'] and r['auto2'][1]=='El Viejo',[r['auto'],r['auto2']])
        chk('un soldado sin árbol (la partida de antes) sigue sin poder cargar armas de otra familia',r['sinArbol']==[False,False],r['sinArbol'])
        r=await ev("""(()=>{const v=S('El Viejo'),o={};const cuenta=()=>{const c={};for(let i=0;i<400;i++){const w=CAMP.wpNueva('elite');c[w.fam]=(c[w.fam]||0)+1}CAMP.P.wpId=0;return c};v.ar.cp.esc=0;o.sin=cuenta();v.ar.cp.esc=1;o.con=cuenta();const w={id:99,fam:'Dupree',rg:'E',tp:2,rar:'com',q:[]};o.quien=CAMP.wpQuien?CAMP.wpQuien(w):null;return o})()""")
        chk('las armas que salen: sin la competencia no hay escopetas; al abrirla empiezan a salir',not r['sin'].get('Dupree') and r['con'].get('Dupree',0)>40,r)
        # con otro rol, el arma de su origen (la que traía, con lo que ya le había subido) sigue siendo suya
        await ev(NUEVA)
        r=await ev("""(()=>{const v=S('El Viejo'),o={};v.ar.cp.esc=3;v.wp={id:77,fam:'El Viejo',rg:'D',tp:2,rar:'rar',q:['cert']};CAMP.arbRolPon(v,'esc');o.rol=v.wp.fam;o.guard=v.ar.wps['El Viejo']&&v.ar.wps['El Viejo'].id;o.arm0=CAMP.wpArm().length;
          o.usa=CAMP.wpUsaBase(v,'El Viejo');o.wp=[v.wp.id,v.wp.rg,v.wp.tp];o.fijo=v.wpFijo;o.f=F(v);o.arm1=CAMP.wpArm().length;o.q=CAMP.arbRolQuita(v);o.wp2=[v.wp.id,v.wp.fam];o.f2=F(v).ac.map(x=>x[0]);o.arF2=F(v).arF;return o})()""")
        chk('con otro rol puede volver a cargar SU arma de origen (la misma, con su rango y su tipo), sin castigo',r['rol']=='Dupree' and r['guard']==77 and r['usa'] and r['wp']==[77,'D',2] and r['fijo']==77 and r['f']['arF']=='El Viejo' and r['f']['ac'][0][2]==0 and r['f']['ac'][1][0]=='Culatazo' and r['arm0']==r['arm1'],r)
        chk('y al regresar a su rol de origen la sigue trayendo',r['q'] and r['wp2']==[77,'El Viejo'] and r['f2'][1]=='Colt 1911' and r['arF2'] is None,r)
        # ============ 4. EN LA PELEA DE DADOS ============
        await ev("DADOS.abre();DADOS.ojos=0;DADOS.refl=0;0");await ev(AYU)
        r=await ev("pelea(['Sánchez','Miller','El Viejo','Luján'])");chk('el laboratorio arma la pelea',r==['Sánchez','Miller','El Viejo','Luján'],r)
        r=await ev("""(()=>{lab0();const D=DADOS.D,m=U('Miller'),z=D.z.find(q=>q.dist===0)||D.z[0];z.dist=0;m.fila=1;const a0=m.h.ac[0],o={};o.normal=A.ventajas(m,a0,z).d;const t=Object.assign({},a0,{torpe:1});o.torpe=A.ventajas(m,t,z).d;o.r=A.ventajas(m,t,z).r;const c=Object.assign(A.copia('botiq'),{torpe:1});o.carta=A.ventajas(m,Object.assign({},t,{carta:1}),z).d;return o})()""")
        chk('el ataque con un arma que no sabe usar tira con desventaja: «SIN COMPETENCIA»','SIN COMPETENCIA' not in r['normal'] and 'SIN COMPETENCIA' in r['torpe'] and r['r']==-1 and 'SIN COMPETENCIA' not in r['carta'],r)
        r=await ev("""(()=>{lab0();const D=DADOS.D,v=U('El Viejo'),z=D.z[0],o={};const mide=(k,arF)=>{v.h=Object.assign({},v.h,{ar:5,arF:arF||undefined,gp:null,car:null,inf:0,pr:[]});const c=A.acDe(v,A.copia(k)),T={t:10,m:0,L:[]};A.persD(v,c,z,T);return T.t};
          o.fam=[A.copia('quema').fam,A.copia('palazo').fam];o.suya=mide('palazo');o.suyaAjena=mide('palazo','Dupree');o.otra=mide('quema');o.otraAjena=mide('quema','Dupree');return o})()""")
        chk('el bono del arma va con las cartas de la familia de ESA arma, no con las de su rol',r['fam']==['Dupree','El Viejo'] and r['suya']-r['suyaAjena']==5 and r['otraAjena']-r['otra']==5,r)
        r=await ev("""(async()=>{lab0();const v=U('El Viejo'),o={};const h0=v.h;v.n='Dupree';v.h=Object.assign({},h0,{n:'Dupree',n0:'El Viejo',cp:{'El Viejo':1}});const de=(f,q)=>Object.values(DD_CARTAS).filter(c=>c.de===f&&DD_ORI[c.id]===q).map(c=>c.id);
          o.rol=de('Dupree','B').concat(de('Dupree','T'),de('Dupree','J')).every(k=>A.esDe(v,A.copia(k)));o.ori=de('El Viejo','B').every(k=>A.esDe(v,A.copia(k)));o.oriT=de('El Viejo','T').concat(de('El Viejo','J')).some(k=>A.esDe(v,A.copia(k)));
          const r=await play('Dupree',de('Dupree','B').find(k=>DD_CARTAS[k].k==='atq'&&DD_CARTAS[k].al>=1)||'psal',D=>D.z[1],[17]);o.no=r.no;o.da=r.da;v.n='El Viejo';v.h=h0;return o})()""")
        chk('con otro rol juega todas las cartas de esa familia, las básicas de su origen y nada más de su origen',r['rol'] and r['ori'] and not r['oriT'],r)
        chk('y la juega de verdad en la pelea',r['no']=='' and sum(r['da'])>0,r)
        chk('la ficha de la pelea dice con qué cartas va el bono del arma y avisa si no es competente',"h.arF?'del '+tD.v(DD_CLASE[h.arF]||h.arF).toLowerCase():'de su familia'" in ds and 'No es competente con esta arma' in ds)
        chk('sin errores',not E,E);await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)));return len(MAL)
sys.exit(1 if asyncio.run(main()) else 0)
