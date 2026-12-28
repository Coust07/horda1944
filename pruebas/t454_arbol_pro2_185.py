# t454 · v0.99.185 · EL ÁRBOL A NIVEL PROFESIONAL, grupo 2: cambios 4, 5 y 6 de la propuesta que Raúl aprobó el 27-dic («Sí con tus propuestas»; 19:02 «Si dale»).
#   4) Dibujar el camino: un riel une Competente, Diestro y Maestro en cada rama afín; la casilla con candado dice su requisito sin tocarla; la cabecera lleva tres puntos de avance.
#   5) Respuesta al aprender: un sello de 300 ms cae sobre la casilla, las otras dos opciones se apagan y los botones se hunden al presionarlos.
#   6) Explicar los términos: una línea explica «talento»; «0 / 200 puntos para tipo 2» pasa a «Mejora a tipo 2: 0 / 200» con una barra.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
NUEVA="""(()=>{DADOS.cierra&&DADOS.cierra();CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();CAMP.T.c1Siempre=0;CAMP.turbo=false;window.S=n=>CAMP.P.plantel.find(s=>s.nom===n);
 window.sube=(s,n)=>{const nu=[];for(let i=0;i<n;i++){s.xp=(s.xp||0)+CAMP.xpNec(s);CAMP.ascenso(s,nu)}return nu};CAMP.abrir();return CAMP.P.plantel.map(s=>s.nom)})()"""
# el riel de una rama afín: los tres nudos, y los tramos visibles (cada tramo recortado a su celda) entre el primero y el último
RIEL="""(f=>{const R=e=>e.getBoundingClientRect(),q=id=>document.querySelector('#camp .arbN[data-id2="'+id+'"]'),T=[1,2,3].map(n=>q('c:'+f+':'+n));if(T.some(t=>!t))return null;
 const N=T.map(t=>{const d=t.querySelector('.arbNd'),r=d&&R(d);return d?{x:r.left+r.width/2,y:r.top+r.height/2,on:d.classList.contains('on'),izq:r.right<=R(t).left+1}:null});if(N.some(n=>!n))return {N};
 const S=[];T.forEach((t,i)=>{const c=R(t.closest('.arbC'));t.querySelectorAll('.arbLs,.arbLi').forEach(l=>{const r=R(l);S.push({k:l.className.replace(' on','')+(i+1),on:l.classList.contains('on'),x:r.left+r.width/2,a:Math.max(r.top,c.top),b:Math.min(r.bottom,c.bottom),w:r.width,ocu:getComputedStyle(t.closest('.arbC')).overflow})})});
 const col=T[0].closest('.arbC'),cols=[...col.parentNode.querySelectorAll('.arbC')],ix=cols.indexOf(col)%3,rc=cols.filter((c,i)=>i%3===ix)[1],b=getComputedStyle(rc,'::before'),rr=R(rc);
 S.push({k:'filaC',on:rc.classList.contains('on'),riel:rc.classList.contains('riel'),x:rr.left+parseFloat(b.left)+parseFloat(b.marginLeft)+parseFloat(b.width)/2,a:rr.top,b:rr.bottom,w:parseFloat(b.width),cont:b.content});
 const I=S.map(s=>[s.a,s.b]).sort((a,b)=>a[0]-b[0]);let y=N[0].y,hueco=0;for(const [a,b] of I){if(a>y)hueco=Math.max(hueco,a-y);y=Math.max(y,b)}
 return {N,S,hueco,llega:y>=N[2].y-1,dx:Math.max(...S.map(s=>Math.abs(s.x-N[0].x)),...N.map(n=>Math.abs(n.x-N[0].x)))}})"""
CABE="""(()=>{const p=document.querySelector('#camp .arbPap'),d=document.querySelector('#camp .arbDet');return {pap:p?p.scrollHeight-p.clientHeight:null,det:d?d.scrollHeight-d.clientHeight:null,
 em:[...document.querySelectorAll('#camp .arbH em')].map(e=>[e.textContent,e.scrollWidth-e.clientWidth]).filter(x=>x[1]>1),
 b:[...document.querySelectorAll('#camp .arbN')].map(t=>{const b=t.querySelector('b'),r=b.getBoundingClientRect(),k=t.querySelector('i.ok'),tr=t.getBoundingClientRect();return [b.textContent,b.scrollWidth-b.clientWidth,k?k.getBoundingClientRect().left-r.right:9,tr.right-r.right]}).filter(x=>x[1]>1||x[2]<2||x[3]<4),
 rq:[...document.querySelectorAll('#camp .arbRq')].map(e=>{const r=e.getBoundingClientRect(),t=e.closest('.arbN').getBoundingClientRect();return [e.textContent,r.right-t.right,r.bottom-t.bottom]}).filter(x=>x[1]>-2||x[2]>-1),
 nota:[...document.querySelectorAll('#camp .arbNota,#camp .arbPie')].map(e=>{const r=e.getBoundingClientRect(),q=p.getBoundingClientRect();return r.bottom-q.bottom}).filter(x=>x>0)}})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def abre(w_,h_,idioma='es'):
            c=await b.new_context(viewport=dict(width=w_,height=h_));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
            await c.add_init_script("try{localStorage.setItem('horda1944_idioma','%s');localStorage.setItem('nmd_tuto','{\"todo\":1}')}catch(e){}"%idioma)
            await g.goto(URL+'index.html',wait_until='domcontentloaded');await g.wait_for_timeout(1800);await g.evaluate("document.querySelector('#intro').style.display='none';0");return c,g,E
        c,g,E=await abre(1280,720);ev=g.evaluate;w=g.wait_for_timeout
        s=open(os.path.dirname(os.path.abspath(__file__))+'/../campana.js',encoding='utf8').read()
        chk('la versión es la 0.99.185 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=185)
        r=await ev(NUEVA);chk('campaña del capítulo 1 con Miller y El Viejo',r==['Thomas Miller','El Viejo'],r)

        # ============ 4. EL CAMINO ============
        await ev("CAMP.arbVe(S('El Viejo'));0");await w(500)
        r=await ev("({af:document.querySelectorAll('#camp .arbC.af').length,todas:document.querySelectorAll('#camp .arbC').length,hito:[...document.querySelectorAll('#camp .arbN.hito')].map(e=>e.dataset.id2),nd:document.querySelectorAll('#camp .arbN .arbNd').length,ndOn:document.querySelectorAll('#camp .arbN .arbNd.on').length,propia:[...document.querySelectorAll('#camp .arbN')].filter(e=>e.dataset.id2.startsWith('p:')&&e.querySelector('.arbNd')).length})")
        chk('las dos ramas afines llevan riel en sus cuatro filas; la rama propia no',r['af']==8 and r['todas']==12,r)
        chk('los nudos del riel son Competente, Diestro y Maestro de cada afín (seis), y ninguna pasiva lleva nudo',sorted(r['hito'])==sorted(['c:esc:1','c:esc:2','c:esc:3','c:san:1','c:san:2','c:san:3']) and r['nd']==6 and r['propia']==0,r)
        chk('recién llegado, ningún nudo está lleno',r['ndOn']==0,r)
        for f in('esc','san'):
            r=await ev(RIEL+"('%s')"%f)
            chk(f'{f}: los tres nudos van a la izquierda de su casilla y en la misma vertical que los tramos',r and all(n['izq'] for n in r['N']) and r['dx']<=1.5,r and (r['dx'],r['N']))
            chk(f'{f}: el riel va de corrido de Competente a Maestro, sin huecos (solo las rayas de la tabla)',r and r['llega'] and r['hueco']<=2.5 and all(x.get('ocu','hidden')=='hidden' for x in r['S']) and [x for x in r['S'] if x['k']=='filaC'][0]['riel'],r and (r['hueco'],r['llega'],[(x['k'],round(x['a']),round(x['b'])) for x in r['S']]))
            chk(f'{f}: sin nada aprendido todos los tramos van punteados',r and not any(x['on'] for x in r['S']),r and [(x['k'],x['on']) for x in r['S']])
        # con Diestro en Escopetero: lleno hasta Diestro, punteado a Maestro
        await ev("(()=>{const v=S('El Viejo');v.ar.cp.esc=2;CAMP.arbVe(v)})()");await w(400);r=await ev(RIEL+"('esc')");on={x['k']:x['on'] for x in r['S']}
        chk('con Diestro: nudos de Competente y Diestro llenos, el de Maestro vacío',[n['on'] for n in r['N']]==[True,True,False],r['N'])
        chk('con Diestro: lleno de Competente a Diestro (también en la fila C) y punteado de Diestro a Maestro',on=={'arbLi1':True,'filaC':True,'arbLs2':True,'arbLi2':False,'arbLs3':False},on)
        r2=await ev(RIEL+"('san')");chk('y la otra rama no se mueve',not any(x['on'] for x in r2['S']) and not any(n['on'] for n in r2['N']),r2['S'])
        await ev("(()=>{const v=S('El Viejo');v.ar.cp.esc=3;CAMP.arbVe(v)})()");await w(400);r=await ev(RIEL+"('esc')")
        chk('con Maestro: todo el camino lleno',all(x['on'] for x in r['S']) and all(n['on'] for n in r['N']),r['S'])
        # los tres puntos de la cabecera
        r=await ev("[...document.querySelectorAll('#camp .arbH')].map(h=>{const p=h.querySelector('.arbPp');return {f:h.querySelector('b').textContent,n:p?p.querySelectorAll('u').length:null,on:p?p.querySelectorAll('u.on').length:null,lab:p?p.getAttribute('aria-label'):null,tx:h.querySelector('em').textContent.trim(),es:!!h.querySelector('.arbEs')}})")
        v=await ev("(()=>{const v=S('El Viejo');return {tal:v.ar.tal,cp:v.ar.cp}})()")
        chk('la cabecera de cada afín lleva tres puntos de avance y la de su familia no',r[0]['n'] is None and r[1]['n']==3 and r[2]['n']==3,r)
        chk('los puntos llenos son los grados que lleva (Escopetero 3 de 3, Sanitario 0 de 3) y lo dicen para lector de pantalla',r[1]['on']==3 and r[2]['on']==0 and r[1]['lab']=='3 de 3' and r[2]['lab']=='0 de 3',r)
        # la casilla con candado dice su requisito
        await g.click('.arbV');await w(300);await ev("CAMP.arbVe(S('Thomas Miller'));0");await w(500)
        r=await ev("[...document.querySelectorAll('#camp .arbN.blo')].map(e=>[e.dataset.id2,(e.querySelector('.arbRq')||{}).textContent||'',!!(e.querySelector('.arbRq svg'))])");rq=dict((x[0],x[1]) for x in r)
        chk('todas las casillas con candado dicen su requisito sin tocarlas, con su candadito',len(r)>=8 and all(x[1] and x[2] for x in r),r)
        chk('Diestro pide Competente, Maestro pide Diestro, las de su rama piden su rango y la que ya puede salir no trae candado',rq.get('c:ame:2')=='Competente' and rq.get('c:ame:3')=='Diestro' and rq.get('p:luz')=='Rango B' and rq.get('p:corre')=='Rango A' and 'p:linea' not in rq,rq)
        r=await ev("[...document.querySelectorAll('#camp .arbN:not(.blo)')].filter(e=>e.querySelector('.arbRq')).length")
        chk('las que no tienen candado no traen requisito',r==0,r)
        await g.click('#camp .arbN[data-id2="c:ame:2"]');await w(300);r=await ev("(document.querySelector('#camp .arbTg.ca')||{}).textContent||''")
        chk('y al tocarla el panel lo sigue diciendo completo',r.strip()=='REQUIERE COMPETENTE',r)

        # ============ 6. LOS TÉRMINOS ============
        r=await ev("(()=>{const m=S('Thomas Miller'),n=document.querySelector('#camp .arbNota'),H=[...document.querySelectorAll('#camp .arbH')];return {tal:CAMP.arbFam?CAMP.arbFam(m.ar.tal):m.ar.tal,tx:n?n.textContent:'',es:H.map(h=>!!h.querySelector('.arbEs')),af:m.ar.af,t:m.ar.tal,pie:!!document.querySelector('#camp .arbPie')}})()")
        chk('una línea al pie explica el talento y nombra la rama',r['tx'].startswith('★ Talento: ') and 'Es la rama afín cuyas opciones le salen más seguido a Miller al subir de nivel.' in r['tx'],r)
        chk('la estrella del talento va en la cabecera de esa rama y solo en esa',r['es']==[False,r['af'][0]==r['t'],r['af'][1]==r['t']] and sum(r['es'])==1,r)
        chk('la rama que nombra la línea es la de su talento',re.search(r'Talento: ([^.]+)\.',r['tx']) and re.search(r'Talento: ([^.]+)\.',r['tx']).group(1).upper()==await ev("(()=>{const H=[...document.querySelectorAll('#camp .arbH')].find(h=>h.querySelector('.arbEs'));return H.querySelector('b').textContent.toUpperCase()})()"),r)
        chk('sin rol disponible no sale la nota del rol; solo la del talento',not r['pie'])
        await g.click('.arbV');await w(300);await ev("(()=>{const v=S('El Viejo');v.ar.cp.esc=3;CAMP.arbVe(v)})()");await w(400)
        r=await ev("({nota:(document.querySelector('#camp .arbNota')||{}).textContent||'',pie:(document.querySelector('#camp .arbPie')||{}).textContent||'',orden:[...document.querySelectorAll('#camp .arbPap>p')].map(e=>e.className)})")
        chk('con un rol disponible salen las dos notas: primero la del talento y luego la del rol',r['orden']==['arbNota','arbPie'] and 'Talento' in r['nota'] and 'Con otro rol' in r['pie'],r)
        f1=await ev(CABE);chk('El Viejo con rol disponible (1280×720): todo cabe sin recorrer el papel y nada se corta',f1['pap']<=1 and not f1['em'] and not f1['b'] and not f1['rq'] and not f1['nota'],f1)
        await g.click('.arbV');await w(300)
        # la barra del arma
        await ev("(()=>{const P=CAMP.P;P.wpId=(P.wpId||0)+1;return 0})()")
        await g.click('#camp [data-a="pelo"]');await w(600);await ev("(()=>{const b=[...document.querySelectorAll('#camp .pxI')].find(x=>/Viejo/.test(x.textContent));b&&b.click()})()");await w(500)
        BAR="(()=>{const f=document.querySelector('#camp .pxAf.pts'),b=f&&f.querySelector('.pxBar'),u=b&&b.firstElementChild;return f?{tx:f.textContent.trim(),bar:b?[Math.round(b.getBoundingClientRect().width),Math.round(u.getBoundingClientRect().width),u.style.width,b.getAttribute('role'),b.getAttribute('aria-valuenow'),b.getAttribute('aria-valuemax')]:null,dentro:b?b.getBoundingClientRect().right<=f.getBoundingClientRect().right+1&&b.getBoundingClientRect().bottom<=f.getBoundingClientRect().bottom+1:null}:null})()"
        r=await ev(BAR);chk('el arma dice «Mejora a tipo 2: 0 / 200» y trae su barra, vacía',r and r['tx']=='Mejora a tipo 2: 0 / 200' and r['bar'] and r['bar'][1]==0 and r['bar'][2]=='0%' and r['bar'][3:]==['progressbar','0','200'] and r['dentro'],r)
        await ev("(()=>{const v=S('El Viejo');v.xpT=(v.gasto||0)+80;const b=[...document.querySelectorAll('#camp .pxI')].find(x=>/Viejo/.test(x.textContent));b&&b.click();return 0})()");await w(400)
        r=await ev(BAR);chk('con 80 de 200 puntos la barra va al 40 %',r and r['tx']=='Mejora a tipo 2: 80 / 200' and r['bar'][2]=='40%' and abs(r['bar'][1]-r['bar'][0]*.4)<=2 and r['bar'][4]=='80',r)
        await ev("(()=>{const v=S('El Viejo');v.xpT=(v.gasto||0)+200;const b=[...document.querySelectorAll('#camp .pxI')].find(x=>/Viejo/.test(x.textContent));b&&b.click();return 0})()");await w(400)
        r=await ev("({pts:!!document.querySelector('#camp .pxAf.pts'),btn:(document.querySelector('#camp .pxB')||{}).textContent||''})")
        chk('y al juntar los 200 la barra se va y sale el botón de subir a tipo 2, como antes',not r['pts'] and 'SUBIR A TIPO 2' in r['btn'],r)
        await ev("(()=>{const v=S('El Viejo');v.xpT=(v.gasto||0);return 0})()");await g.click('#camp .pxV');await w(300)

        # ============ 5. RESPUESTA AL APRENDER ============
        await ev("(()=>{const m=S('Thomas Miller');sube(m,1);CAMP.arbMira()})()");await w(600)
        of=await ev("[...document.querySelectorAll('#camp .arbTo')].map(e=>e.dataset.id2)");chk('Miller sube de nivel: tres opciones',len(of)==3,of)
        n0=await ev(CABE);chk('la elección (1280×720): todo cabe y nada se corta',n0['pap']<=1 and n0['det']<=1 and not n0['em'] and not n0['b'] and not n0['rq'] and not n0['nota'],n0)
        r=await ev("(document.querySelector('#camp .arbNota')||{}).textContent||''");chk('durante la elección también sale la línea del talento','Talento' in r,r)
        pick=of[1];await g.click(f'#camp .arbN[data-id2="{pick}"]');await w(250)
        # los botones se hunden: con el ratón apretado la casilla y el botón ámbar bajan
        async def hunde(sel):
            bx=await g.locator(sel).first.bounding_box();await g.mouse.move(bx['x']+bx['width']/2,bx['y']+bx['height']/2);await g.mouse.down();await w(120)
            t=await ev("(s=>{const e=document.querySelector(s),c=getComputedStyle(e);return [c.transform,c.filter]})",sel);await g.mouse.move(5,5);await g.mouse.up();await w(80);return t
        t=await hunde(f'#camp .arbN[data-id2="{of[0]}"]');chk('una casilla se hunde al presionarla',t[0]!='none' and float(t[0].split(',')[-1].strip(')'))>0.5 and 'brightness' in t[1],t)
        t=await hunde('#camp .arbAp');chk('el botón APRENDER HABILIDAD se hunde al presionarlo',t[0]!='none' and float(t[0].split(',')[-1].strip(')'))>0.5,t)
        t=await hunde('#camp .arbVb');chk('y los de arriba también',t[0]!='none' and float(t[0].split(',')[-1].strip(')'))>0.5,t)
        r=await ev("(()=>{const m=S('Thomas Miller');return {pend:m.ar.pend,sel:(document.querySelector('#camp .arbN.sel')||{dataset:{}}).dataset.id2}})()")
        chk('soltar fuera del botón no aprende nada',r['pend']==1,r)
        await g.click(f'#camp .arbN[data-id2="{pick}"]');await w(200)
        r=await ev("""(()=>{document.querySelector('#camp .arbAp').click();const q=s=>[...document.querySelectorAll(s)].map(e=>e.dataset.id2),t=document.querySelector('#camp .arbN.sello'),k=t&&t.querySelector('i.ok');
          const A=k?k.getAnimations().map(a=>[a.animationName,a.effect.getTiming().duration]):[],B=t?t.getAnimations({subtree:true}).map(a=>[a.animationName,a.effect.getTiming().duration,a.effect.pseudoElement||'']):[];
          const m=S('Thomas Miller');return {sello:q('#camp .arbN.sello'),seva:q('#camp .arbN.seva'),ok:!!k,A,B,pend:m.ar.pend,sv:[...document.querySelectorAll('#camp .arbN.seva')].map(e=>e.getAnimations().map(a=>[a.animationName,a.effect.getTiming().duration]))}})()""")
        chk('al aprender, el sello cae sobre la casilla escogida',r['sello']==[pick] and r['ok'] and r['pend']==0,r)
        chk('el sello dura 300 ms (la palomita cae girando) y trae su aro de tinta',['arbSello',300] in r['A'] and any(x[0]=='arbSelloAro' and x[2]=='::after' for x in r['B']) and any(x[0]=='arbSelloLuz' for x in r['B']),r)
        chk('las otras dos opciones se apagan en 300 ms',sorted(r['seva'])==sorted(x for x in of if x!=pick) and all(['arbSeVa',300] in x for x in r['sv']),r)
        await w(1100);await g.click(f'#camp .arbN[data-id2="{of[0]}"]');await w(300)
        r=await ev("({q:document.querySelectorAll('#camp .arbN.sello,#camp .arbN.seva').length,ok:!!document.querySelector('#camp .arbN[data-id2=\"%s\"] i.ok')})"%pick)
        chk('ya que pasó no se repite al volver a pintar, y la casilla queda con su palomita',r['q']==0 and r['ok'],r)
        f2=await ev(CABE);chk('Miller ya con su elección (1280×720): todo cabe y nada se corta',f2['pap']<=1 and not f2['em'] and not f2['b'] and not f2['rq'] and not f2['nota'],f2)
        # dos elecciones seguidas: el sello sale en la primera y la pantalla sigue pidiendo la segunda
        await g.click('.arbV');await w(300);await ev("(()=>{const v=S('El Viejo');v.ar.cp.esc=0;sube(v,2);CAMP.arbMira()})()");await w(600)
        r=await ev("({pend:S('El Viejo').ar.pend,of:[...document.querySelectorAll('#camp .arbTo')].map(e=>e.dataset.id2)})");of2=r['of']
        if r['pend']>=2:
            await g.click(f'#camp .arbN[data-id2="{of2[0]}"]');await w(200)
            r=await ev("(()=>{document.querySelector('#camp .arbAp').click();return {sello:[...document.querySelectorAll('#camp .arbN.sello')].map(e=>e.dataset.id2),pend:S('El Viejo').ar.pend,tres:document.querySelectorAll('#camp .arbTo').length,tit:document.querySelector('#camp .arbTit h2').textContent}})()")
            chk('con dos elecciones pendientes: el sello cae en la primera y la pantalla pide la segunda',r['sello']==[of2[0]] and r['pend']==1 and r['tres']==3 and 'SUBE DE NIVEL' in r['tit'],r)
            # con «reducir movimiento» no hay animación
            await g.emulate_media(reduced_motion='reduce');await w(900);of3=await ev("[...document.querySelectorAll('#camp .arbTo')].map(e=>e.dataset.id2)");await g.click(f'#camp .arbN[data-id2="{of3[0]}"]');await w(200)
            r=await ev("(()=>{document.querySelector('#camp .arbAp').click();const t=document.querySelector('#camp .arbN.sello');return {t:!!t,n:t?t.getAnimations({subtree:true}).length:-1,sv:[...document.querySelectorAll('#camp .arbN.seva')].map(e=>e.getAnimations().length)}})()")
            chk('con «reducir movimiento» del sistema la casilla se marca sin animación',r['t'] and r['n']==0 and all(x==0 for x in r['sv']),r)
            await g.emulate_media(reduced_motion='no-preference')
        else:chk('El Viejo juntó dos elecciones para la prueba',False,r)
        await w(300);chk('sin errores de JavaScript (1280×720)',not E,E[:3]);await c.close()

        # ============ EN TELÉFONO (844×390) ============
        c,g,E=await abre(844,390);ev=g.evaluate;w=g.wait_for_timeout
        await ev(NUEVA);await ev("(()=>{const v=S('El Viejo');v.ar.cp.esc=3;v.ar.cp.san=1;CAMP.arbVe(v)})()");await w(500)
        f=await ev(CABE);chk('teléfono · El Viejo con rol disponible: todo cabe y nada se corta',f['pap']<=1 and not f['em'] and not f['b'] and not f['rq'] and not f['nota'],f)
        r=await ev(RIEL+"('esc')");chk('teléfono · el riel sigue de corrido y alineado',r and r['llega'] and r['hueco']<=2.5 and r['dx']<=1.5,r and (r['hueco'],r['dx']))
        await g.click('.arbV');await w(300);await ev("(()=>{const m=S('Thomas Miller');sube(m,1);CAMP.arbMira()})()");await w(600)
        f=await ev(CABE);chk('teléfono · la elección: todo cabe y nada se corta',f['pap']<=1 and f['det']<=1 and not f['em'] and not f['b'] and not f['rq'] and not f['nota'],f)
        chk('sin errores de JavaScript (teléfono)',not E,E[:3]);await c.close()

        # ============ EN INGLÉS ============
        c,g,E=await abre(1280,720,'en');ev=g.evaluate;w=g.wait_for_timeout
        await ev(NUEVA);await ev("CAMP.arbVe(S('Thomas Miller'));0");await w(500)
        r=await ev("({nota:(document.querySelector('#camp .arbNota')||{}).textContent||'',rq:[...new Set([...document.querySelectorAll('#camp .arbRq')].map(e=>e.textContent))],lab:[...document.querySelectorAll('#camp .arbPp')].map(e=>e.getAttribute('aria-label'))})")
        chk('en inglés: la línea del talento, los requisitos y los puntos',r['nota'].startswith('★ Talent: ') and 'come up more often for Miller' in r['nota'] and set(r['rq'])<={'Rank B','Rank A','Rank C','Competent','Skilled'} and 'Competent' in r['rq'] and r['lab']==['0 of 3','0 of 3'],r)
        f=await ev(CABE);chk('en inglés: todo cabe y nada se corta',f['pap']<=1 and not f['em'] and not f['b'] and not f['rq'] and not f['nota'],f)
        await g.click('.arbV');await w(300);await g.click('#camp [data-a="pelo"]');await w(600)
        r=await ev("(document.querySelector('#camp .pxAf.pts')||{}).textContent||''");chk('en inglés: «Upgrade to type 2: 0 / 200»',r.strip()=='Upgrade to type 2: 0 / 200',r)
        chk('sin errores de JavaScript (inglés)',not E,E[:3]);await c.close()
        await b.close()
    print(f'\n{len(OK)} bien, {len(MAL)} mal')
    if MAL:print('MAL:',MAL)
asyncio.run(main())
