# 16-dic: TABLERO DE PELEA «Trinchera» (etapa 20). El fondo es el terreno pintado y cada carta va parada en su tarima:
# enemigos al frente, al fondo (terraza) y en alto (torre); los tuyos 3 al frente y 2 en los pozos. Con ?prueba la perilla T.tablero viene apagada.
import asyncio,sys,re,os,io
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
AQ=os.path.dirname(os.path.abspath(__file__))
aqui=lambda n:io.open(os.path.join(AQ,n+'.py'),encoding='utf-8').read()
ARMA=re.search(r'ARMA="""(.*?)"""',aqui('t272_campana_sinergias_elites_zombis_cartas'),re.S).group(1)
F="{1:0,3:1,5:2,2:3,4:4}"
MAS="""window.cajas=()=>{const R=e=>{const b=e.getBoundingClientRect();return [Math.round(b.x),Math.round(b.y),Math.round(b.width),Math.round(b.height),getComputedStyle(e).position]};
 return {z:[...document.querySelectorAll('#camp .cZ .ft.z')].map(e=>[CAMP.vivos().find(z=>z.id===e.dataset.id).n,e.classList.contains('fon'),e.classList.contains('tbAlto'),...R(e)]),
 p:[...document.querySelectorAll('#camp .cS>.pto')].map(e=>[+e.dataset.p,...R(e)]),on:document.querySelector('#camp').classList.contains('tbOn'),W:innerWidth,H:innerHeight,
 tags:[...document.querySelectorAll('#camp .cZ .ft.z .cin')].map(c=>c.textContent)}};0"""
G3="[['Caminante','Corredor','Francotirador infectado'],['Caminante','Caminante','El Obús'],['La Comadrona','Soldado infectado']]"
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=844,height=390));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev(ARMA);await ev(MAS)
        A=lambda g:"(async()=>{await arma(%s,%s,{cl:{1:'tirador'}});CAMP.turbo=false;const z=CAMP.vivos().find(z=>z.n==='Soldado infectado');if(z)z.alto=1;CAMP.vivos().forEach(z=>{z.ocu=0});CAMP.pintar();return true})()"%(g,F)
        await ev("Object.assign(CAMP.T,{demMenor:1,bestia3:1,alto:1,fondo:1,tipos:1});0")
        sec='[Apagado]';chk(await ev("CAMP.T.tablero")==0,'con ?prueba la perilla del tablero viene apagada')
        await ev(A(G3));await pg.wait_for_timeout(500);c=await ev("cajas()")
        chk(not c['on'] and all(z[7]!='fixed' for z in c['z']),'apagada: la pelea se ve como antes (sin tablero, cartas en su fila)')
        chk('AL FONDO' in c['tags'] and 'EN ALTO' in c['tags'],'apagada: siguen los letreros AL FONDO y EN ALTO '+str(c['tags']))
        # ---------------- encendido ----------------
        sec='[Tablero]';await ev("CAMP.T.tablero=1;0");await ev(A(G3));await pg.wait_for_timeout(700);c=await ev("cajas()");W,H=c['W'],c['H']
        chk(c['on'] and len(c['z'])==8 and all(z[7]=='fixed' for z in c['z']) and all(q[5]=='fixed' for q in c['p']),'encendida: tablero puesto y las 8 cartas enemigas y tus 5 puestos van sueltos sobre él')
        todo=[z[3:7] for z in c['z']]+[q[1:5] for q in c['p']]
        chk(all(x>=0 and y>=0 and x+w<=W and y+h<=H for x,y,w,h in todo),'ninguna carta se sale de la pantalla del celular '+str([t for t in todo if not(t[0]>=0 and t[1]>=0 and t[0]+t[2]<=W and t[1]+t[3]<=H)]))
        fr=[z for z in c['z'] if not z[1] and not z[2]];fo=[z for z in c['z'] if z[1] and not z[2]];al=[z for z in c['z'] if z[2]]
        chk(len(fr)==5 and len(fo)==2 and len(al)==1,'5 al frente, 2 al fondo y 1 en alto '+str([len(fr),len(fo),len(al)]))
        base=lambda z:z[4]+z[6]
        chk(max(base(z) for z in fo)<min(z[4] for z in fr)+12 and max(base(z) for z in al)<min(base(z) for z in fo),'el fondo queda arriba del frente y la torre arriba de todos (bases: frente %s, fondo %s, torre %s)'%(sorted(set(base(z) for z in fr)),[base(z) for z in fo],[base(z) for z in al]))
        chk(min(z[5] for z in fr)>max(z[5] for z in fo)>=max(z[5] for z in al),'más lejos, más chica: frente %s, fondo %s, torre %s px de ancho'%(fr[0][5],fo[0][5],al[0][5]))
        def encima(L):
            return [(a[0],b[0]) for i,a in enumerate(L) for b in L[i+1:] if a[3]<b[3]+b[5]-4 and b[3]<a[3]+a[5]-4 and a[4]<b[4]+b[6]-4 and b[4]<a[4]+a[6]-4]
        chk(not encima(fr) and not encima(fo+al),'las cartas de una misma fila no se enciman '+str(encima(fr)+encima(fo+al)))
        # cada carta cae en su tarima (centro en x a menos de 1.5 % del ancho)
        r=await ev("(()=>{const B=CAMP.TABLEROS.trinchera,W=innerWidth;const xs=[].concat(...B.ene.map(g=>g.f.concat(g.a,g.t))).map(p=>p[0]/B.W*W);return [...document.querySelectorAll('#camp .cZ .ft.z')].map(e=>{const b=e.getBoundingClientRect(),cx=b.x+b.width/2;return Math.min(...xs.map(x=>Math.abs(x-cx)))/W})})()")
        chk(max(r)<.015,'cada enemigo cae sobre una tarima '+str([round(x,3) for x in r]))
        P=dict((q[0],q) for q in c['p'])
        chk(P[0][1]<P[1][1]<P[2][1] and abs(P[0][2]-P[2][2])<3 and P[3][2]>P[0][2]+30 and P[4][2]>P[0][2]+30 and P[3][1]<P[0][1] and P[4][1]>P[2][1],'los tuyos: 3 al frente en fila y 2 atrás, más abajo y a los lados '+str([P[k][1:3] for k in range(5)]))
        chk('AL FONDO' not in c['tags'] and 'EN ALTO' not in c['tags'],'con tablero ya no salen los letreros AL FONDO ni EN ALTO '+str(c['tags']))
        r=await ev("(()=>{const e=document.querySelector('#camp .cMid .bFin').getBoundingClientRect(),m=document.querySelector('#camp .cBar').getBoundingClientRect(),cs=[...document.querySelectorAll('#camp .cZ .ft.z,#camp .cS>.pto')].map(x=>x.getBoundingClientRect());const toca=a=>cs.some(b=>a.left<b.right&&b.left<a.right&&a.top<b.bottom&&b.top<a.bottom);return [toca(e),Math.round(m.top)>=Math.max(...[...document.querySelectorAll('#camp .cS>.pto')].filter(x=>+x.dataset.p<3).map(x=>x.getBoundingClientRect().bottom))-2]})()")
        chk(r==[False,True],'FIN DE RONDA no tapa ninguna carta y el aviso queda debajo de tu primera línea '+str(r))
        # ---------------- casos ----------------
        sec='[Casos]'
        await ev(A("[['Caminante','Caminante','Caminante','Caminante','Caminante'],['Corredor']]"));await pg.wait_for_timeout(600);c=await ev("cajas()")
        g=[z[3:7] for z in c['z'][:5]]
        chk(c['on'] and len(set((x,y) for x,y,w,h in g))==5 and all(x>=0 and x+w<=W and y>=0 and y+h<=H for x,y,w,h in g),'5 en una agrupación de 3 tarimas: los que sobran se escalonan, ninguno encima exacto de otro ni fuera '+str(g))
        # 17-dic: con la 2.ª oleada llegan 4, 5 o más agrupaciones y antes la pelea volvía a la vista vieja. Ahora se reparten en carriles.
        PARTE="[['Caminante'],['Perro infectado'],['Caminante'],['Perro infectado','Gaseado'],['Monaguillo','Perro infectado']]"
        await ev("(async()=>{await arma(%s,%s,{cl:{1:'tirador'}});CAMP.turbo=false;const v=CAMP.C.grupos.flat(),P=%s;CAMP.C.grupos=P.map(L=>L.map(n=>v.splice(v.findIndex(z=>z.n===n),1)[0]));const g=CAMP.vivos().find(z=>z.n==='Gaseado');g.fondo=1;g.alto=1;CAMP.vivos().find(z=>z.n==='Monaguillo').fondo=1;CAMP.vivos().forEach(z=>z.ocu=0);CAMP.pintar();return 1})()"%(PARTE,F,PARTE));await pg.wait_for_timeout(600);c=await ev("cajas()")
        chk(c['on'] and len(c['z'])==7 and all(z[7]=='fixed' for z in c['z']),'con 5 agrupaciones el tablero sigue puesto y las 7 cartas van sobre él')
        chk(all(x>=0 and y>=0 and x+w<=W and y+h<=H for x,y,w,h in [z[3:7] for z in c['z']]),'ninguna se sale de la pantalla')
        fr=[z for z in c['z'] if not z[1] and not z[2]]
        chk(not encima(fr),'las del frente no se enciman '+str(encima(fr)))
        r=await ev("(()=>{const g=[...document.querySelectorAll('#camp .cZ .grp')];return g.map(e=>{const r=CAMP.grpRect(e),zs=[...e.querySelectorAll('.ft.z')].map(z=>z.getBoundingClientRect());return zs.every(b=>b.left>=r.left-1&&b.right<=r.right+1&&b.top>=r.top-1&&b.bottom<=r.bottom+1)&&r.width>20})})()")
        chk(r==[True]*5,'la caja de cada agrupación (para apuntar granadas y ataques de área) abarca sus cartas sueltas '+str(r))
        r=await ev("(()=>{const g=[...document.querySelectorAll('#camp .cZ .grp .gl')].map(e=>e.getBoundingClientRect());return g.map(b=>Math.round(b.x+b.width/2))})()")
        chk(r==sorted(r) and len(set(r))==5,'los letreros de las 5 agrupaciones van en orden de izquierda a derecha '+str(r))
        await ev(A("[['Caminante'],['Corredor'],['Caminante'],['Corredor'],['Caminante'],['Corredor'],['Caminante'],['Corredor'],['Caminante'],['Corredor']]"));await pg.wait_for_timeout(300)
        await ev("(()=>{const v=CAMP.C.grupos.flat();CAMP.C.grupos=v.map(z=>[z]);CAMP.pintar();return 1})()");await pg.wait_for_timeout(500);c=await ev("cajas()")
        chk(not c['on'] and all(z[7]!='fixed' for z in c['z']),'con 10 agrupaciones (más que tarimas del frente) la pelea vuelve a la vista de antes')
        await ev(A(G3));await pg.wait_for_timeout(500)
        r=await ev("(()=>{CAMP.turbo=true;const a=CAMP.tbVa();CAMP.turbo=false;CAMP.T.tablero=0;CAMP.pintar();const b=document.querySelector('#camp').classList.contains('tbOn');CAMP.T.tablero=1;CAMP.pintar();return [a,b,document.querySelector('#camp').classList.contains('tbOn')]})()")
        chk(r==[False,False,True],'el robot no usa tablero; al apagar la perilla se quita y al prenderla vuelve '+str(r))
        r=await ev("(async()=>{const z=zn('Corredor')||CAMP.vivos()[0];CAMP.C.quien=null;await CAMP.golpe(z,99,'bala');CAMP.limpia();CAMP.pintar();await new Promise(r=>setTimeout(r,400));const c=cajas();return [c.on,c.z.length,c.z.every(z=>z[7]==='fixed')]})()")
        chk(r==[True,7,True],'después de matar a uno el tablero se vuelve a acomodar solo '+str(r))
        await ev("CAMP.turbo=true;localStorage.removeItem('nmd1944_campana')")
        print(f'{ok} OK, {mal} MAL');print('ERRORES JS:',errs[:3]);await b.close();sys.exit(1 if mal or errs else 0)
asyncio.run(main())
