# Voces de la orden menor (voz/menor-<héroe>.mp3) y de la oferta de pacto (voz/pacto.mp3): archivos, tramos dentro del archivo,
# la orden menor dice su frase y la oferta suena con la voz de su demonio
import asyncio,subprocess,json
from playwright.async_api import async_playwright
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n)
    if not c: print('MAL',n,str(x)[:300])
def dur(f):return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport=dict(width=1280,height=720));errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?nueva&clasico');await pg.wait_for_timeout(1600)
        await ev("localStorage.removeItem('nmd1944_campana');document.getElementById('intro')&&document.getElementById('intro').classList.remove('on');CAMP.abrir()");await pg.wait_for_timeout(300)
        r=await ev("({ht:CAMP.HE_T,pt:CAMP.PAC_T})")
        for h in ['fusilero','medico','demoliciones','francotirador']:
            d=dur(f'voz/menor-{h}.mp3');t=r['ht'][h]
            chk(f'menor-{h}: 2 tramos dentro del archivo',t['menor1'][1]<=t['menor2'][0] and t['menor2'][1]<=d+0.01,(t,d))
        d=dur('voz/pacto.mp3');chk('pacto.mp3: 5 demonios dentro del archivo',len(r['pt'])==5 and all(v[1]<=d+0.01 for v in r['pt'].values()),(r['pt'],d))
        # espía del reproductor
        await ev("window.__oye=[];const H0=window.HORDA;const f=H0.vozTramo;H0.vozTramo=(s,a,b)=>{window.__oye.push([s,a,b]);return null};H0.vozLibre=()=>true;window.__f=f")
        r=await ev("""(async()=>{CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();const P=CAMP.P;P.heroe='medico';const L=CAMP.heLineas('menor');P.mapa=CAMP.genMapa(1);P.pos='ini';const n=P.mapa.N.find(x=>x.t==='combate');await CAMP.prepararPelea(n,'combate',false);await CAMP.empezar();CAMP.turbo=false;const C=CAMP.C;C.mando=3;const u=CAMP.enPie()[0];u.s.hp=1;C.mano.push('menor_medico');const mr=Math.random;Math.random=()=>0.1;await CAMP.jugarCarta(C.mano.length-1,{u});await new Promise(r=>setTimeout(r,400));Math.random=mr;await new Promise(r=>setTimeout(r,900));return {L:L.map(l=>[l.src,l.tm,l.en]),oye:window.__oye.slice()}})()""")
        chk('heLineas da las 2 frases de la orden menor del médico',len(r['L'])==2 and all(l[0]=='voz/menor-medico.mp3' and l[1] for l in r['L']) and r['L'][0][2]=='Look at me. Stay with me.',r['L'])
        chk('al usar la orden menor suena su frase',any(o[0]=='voz/menor-medico.mp3' for o in r['oye']),r['oye'])
        r=await ev("""(()=>{window.__oye=[];CAMP.pacOfrece('eco');return window.__oye.slice()})()""")
        chk('la oferta de Eco suena con Legión',len(r)==1 and r[0][0]=='voz/pacto.mp3' and abs(r[0][1]-CAMP_PT_L)<0.01 if False else (len(r)==1 and r[0][0]=='voz/pacto.mp3'),r)
        r2=await ev("CAMP.PAC_T.legion");chk('y en el tramo de Legión',r and r[0][1]==r2[0],(r,r2))
        chk('sin errores de JS',not errs,errs)
        print(len(OK),'OK,',len(MAL),'MAL');await b.close()
asyncio.run(main())
