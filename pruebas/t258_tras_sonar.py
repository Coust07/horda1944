# 13-dic (auditoría): con internet lento, el tope de cada frase cuenta desde que la voz suena (Entidad, Payaso, tutorial, consejos, práctica)
import asyncio,subprocess,time,json
from playwright.async_api import async_playwright
srv=subprocess.Popen(['python3','/home/claude/mazo/pruebas/srv_rango.py','8831'],cwd='/home/claude/mazo',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
OK=[0,0]
def chk(n,c,x=None):OK[0 if c else 1]+=1;print(('OK  ' if c else 'MAL ')+n,'' if c else x)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    pg=await b.new_page(viewport={'width':844,'height':390});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8831/index.html?prueba');await pg.wait_for_timeout(800)
    cdp=await pg.context.new_cdp_session(pg);await cdp.send('Network.enable');await cdp.send('Network.setCacheDisabled',{'cacheDisabled':True})
    await cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':300,'downloadThroughput':300000,'uploadThroughput':60000})
    # tramos largos dentro de archivos grandes: el tope no debe vencerse antes de que la voz termine
    casos=[('voz/vend-tuto.mp3',None),('voz/ent2-fusilero.mp3',None),('voz/comp-guia.mp3',None)]
    for src,_ in casos:
      r=await pg.evaluate("""async(src)=>{_p.setSon(true);const a0=10,a1=14;const a=_p.vozTramo(src,a0,a1);if(!a)return {no:1};
        const t0=performance.now();let sono=null,fin=null,cb=null;
        a.addEventListener('timeupdate',()=>{if(!a.muted&&a.currentTime>=a0-.3&&sono===null)sono=performance.now()-t0});
        a.addEventListener('ended',()=>{if(fin===null)fin=performance.now()-t0});
        await new Promise(ok=>_p.trasSonar(a,a1,300,()=>{cb=performance.now()-t0;ok()}));
        await new Promise(r=>setTimeout(r,600));return {sono,fin,cb}}""",src)
      chk(f'{src}: el tope llega después de que la voz terminó ({r})',r.get('cb') and r.get('fin') and r['cb']>=r['fin']-50 and r.get('sono') is not None,r)
    chk('sin errores',errs==[],errs[:3])
    print('TOTAL',OK);await b.close()
try: asyncio.run(main())
finally: srv.terminate()
