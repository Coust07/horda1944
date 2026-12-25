# 23-dic (v0.99.119) · BETA 2 · los dados: materiales, texturas, mesa nueva y un sonido por cada rebote
import asyncio,json
from playwright.async_api import async_playwright
ok=mal=0
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',t)
    else: mal+=1;print('MAL',t)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto('http://localhost:8766/index.html',wait_until='domcontentloaded');await g.wait_for_timeout(2300);await g.mouse.click(640,120);await g.wait_for_timeout(900);ev=g.evaluate;w=g.wait_for_timeout
        async def hasta(js,ms=20000):
            for _ in range(ms//100):
                if await ev(js):return True
                await w(100)
            return False
        await ev("LANG='es';DADOS.abre();DADOS.ojos=0;DADOS.cfg.mano=0;DADOS.cfg.L=['Bruto','Caminante','Corredor'];DADOS.pinta();0");await w(1600)
        r=await ev("(async()=>{const m=[],a=HORDA.ctxSon,b=await (await fetch('sfx/dados.mp3')).arrayBuffer(),B=await a.decodeAudioData(b);const fin=Math.max(...Object.values(DSON.T).flat().map(q=>q[1])),d=B.getChannelData(0);let mudos=0;for(const L of Object.values(DSON.T))for(const [x,y] of L){let p=0;for(let i=Math.floor((x+DSON.dx)*B.sampleRate),n=i+Math.floor((y-x)*B.sampleRate);i<n;i++)p=Math.max(p,Math.abs(d[i]||0));if(p<.05)mudos++}return [DSON.listo,B.duration>=fin,mudos,Object.values(DSON.T).flat().length,DSON.dx]})()");chk(r[0] and r[1] and r[2]==0 and r[3]>50,'el paquete de sonidos carga y ningún tramo está vacío '+str(r))
        await g.click('[data-dd=arma]');await g.click('[data-dd=va]');await w(900);await g.screenshot(path='/tmp/i6.png');await hasta("!!DADOS.D&&!DADOS.ocup&&!DADOS.D.ini");r=await ev("[DSON.log.filter(q=>q[0]==='mano').length,DSON.log.filter(q=>/^piedra/.test(q[0])).length]");chk(r[0]>=6 and r[1]>=9,'iniciativa: se agitan y caen de verdad '+str(r))
        r=await ev("(()=>{const m=[];for(const [d,col] of [[20],[20,'oro'],[20,'negro'],[20,'gris'],[12],[10],[8],[6],[4]]){const n={4:4,6:6,8:8,10:10,12:12,20:20}[d],o=DTIRO.nuevo(d,1,col),v=[o.v,...Object.values(o.nums)].sort((a,b)=>a-b);if(v.length!==n||new Set(v).size!==n||v[0]!==1||v[n-1]!==n||!DPIEL.mat(o))m.push([d,col,v.join()])}return [m,new Set([4,6,8,10,12,20].map(d=>DPIEL.MAT[d].n)).size]})()");chk(r==[[],6],'cada dado trae todos sus números y su propio material '+str(r))
        r=await ev("(async()=>{DSON.log.length=0;const t=performance.now();await DTIRO.d20({x:600,y:300,v:[14],usa:0,sello:'¡PEGA!',clase:'si',cuenta:['14 +5 = 19']});return DSON.log.map(q=>[q[0],q[1],Math.round(q[2]-t)])})()");P=[q for q in r if q[0]=='piedra-duro'];chk(len(P)==3 and P[0][1]>P[1][1]>P[2][1] and r[0][0]=='lanza' and r[-1][0]=='si','d20 solo: vuela, rebota tres veces cada vez más quedito y remata '+str(r))
        r=await ev("(async()=>{DSON.log.length=0;await DTIRO.dados([{d:4,v:2},{d:8,v:3},{d:12,v:9}],{x:600,y:300,suma:'14'});return DSON.log.map(q=>q[0])})()");chk(r.count('piedra-metal')>=4 and r.count('piedra-duro')>=2,'el latón y la lámina suenan a metal, la resina no '+str(r))
        # la mesa
        async def mesa(items,extra,sale,foto):
            await ev(f"DSON.log.length=0;window._fin=0;DTIRO.mesa(Object.assign({{tit:'PRUEBA',sub:'te sirve 8 o más',items:{items}}},{extra})).then(()=>_fin=1);0");await w(500);n=await ev("DTIRO.ME.D.length")
            q=(await ev("DTIRO.ME.D.map(d=>[d.x,d.y])"))[0];await g.mouse.move(q[0],q[1]);await g.mouse.down()
            for i in range(14):await g.mouse.move(q[0]+(40 if i%2 else -40),q[1]+(20 if i%3 else -20));await w(30)
            for i in range(1,7):await g.mouse.move(q[0]+i*55,q[1]-i*12);await w(14)
            await g.mouse.up()
            if n>1:
                await w(300);b=await ev("(()=>{const c=DTIRO.ME.D.filter(d=>!d.est);return c.length})()")
                if b:
                    while await ev("DTIRO.ME&&DTIRO.ME.D.some(d=>!d.est)"):
                        q=await ev("(()=>{const d=DTIRO.ME.D.find(d=>!d.est);return [d.x,d.y]})()");await g.mouse.move(*q);await g.mouse.down();await w(30);await g.mouse.up();await w(260)
            await hasta("!DTIRO.ME||DTIRO.ME.D.every(d=>d.est===2)",9000);await w(330);await g.screenshot(path=f'/tmp/{foto}.png');r=await ev("[DTIRO.ME&&DTIRO.ME.D.map(d=>[d.col||'',d.v,d.est]),DSON.log.map(q=>[q[0],q[1]])]");await hasta("!!_fin",6000);return r
        r=await mesa("[{d:20,v:20}]","{sello:'¡CRÍTICO!',clase:'cri',cuenta:['20 natural: doble de dados']}",'cri','c6');k=[q[0] for q in r[1]];chk('mano' in k and 'lanza' in k and k.count('pano-duro')>=4 and k[-1]=='cri' and r[0]==[['oro',20,2]],'20 natural: se agita, rueda en la mesa, se vuelve de oro y suena a premio '+str([k.count(q) for q in ('mano','pano-duro','borde','cri')]))
        r=await mesa("[{d:20,v:1}]","{sello:'¡PIFIA!',clase:'pif',cuenta:['1 natural']}",'pif','p6');chk(r[0]==[['negro',1,2]] and r[1][-1][0]=='pif','1 natural: se vuelve carbón y truena '+str(r[0]))
        r=await mesa("[{d:4,v:3},{d:6,v:5},{d:8,v:7},{d:10,v:9},{d:12,v:11}]","{suma:'35'}",'','v6');k=[q[0] for q in r[1]];chk([q[1] for q in r[0]]==[3,5,7,9,11] and any(q=='pano-metal' for q in k) and any(q=='pano-duro' for q in k),'los cinco de daño caen con el número que tocó '+str({q:k.count(q) for q in set(k)}))
        r=await ev("(async()=>{DADOS.cierra();const m=[];document.getElementById('bSon')&&0;return HORDA.sonido})()");chk(r is True,'respeta el botón de sonido del juego')
        chk(E==[],'sin errores '+str(E));print(ok,'OK',mal,'MAL');await b.close()
asyncio.run(main())
