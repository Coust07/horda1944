# 15-dic · beta 0.16e · VOZ DEL EXPLORADOR Y DE LA EXPLORADORA: ella tiene frases propias; la voz va en un archivo por momento y por sexo
# (voz/expl-<h|m>-<momento>.mp3) con un tramo por frase; las frases con número (informe) quedan solo en texto.
import asyncio,sys,json,subprocess,os
from playwright.async_api import async_playwright
ok=mal=0;sec=''
def chk(c,t):
    global ok,mal
    if c: ok+=1;print('OK ',sec,t)
    else: mal+=1;print('MAL',sec,t)
MZ='/home/claude/mazo/'
def dur(f):return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',MZ+f],capture_output=True,text=True).stdout or 0)
async def main():
    global sec
    async with async_playwright() as p:
        b=await p.chromium.launch();errs=[]
        ctx=await b.new_context(viewport=dict(width=1280,height=720));await ctx.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        pg=await ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)[:300]));ev=pg.evaluate
        await pg.goto('http://localhost:8766/index.html?prueba');await pg.wait_for_timeout(800);await ev("localStorage.removeItem('nmd1944_campana')");await pg.click('#mBeta');await pg.wait_for_timeout(400)
        await ev("""window.SONO=[];window.PRE=[];HORDA.vozTramo=(f,a,b)=>{SONO.push([f,a,b]);return null};HORDA.precargaVoz=f=>{PRE.push(f)};CAMP.T.voces=1;0""")
        # ---------------- frases ----------------
        sec='[Frases]';r=await ev("""(()=>{const H=CAMP.EX_DICE,M=CAMP.EX_DICE_M,hs=new Set();let rep=0,n=0,nh=0,cu=1;for(const k in H){nh+=H[k].length;H[k].forEach(l=>{hs.add(l[0]);hs.add(l[1])});if(!M[k]||M[k].length!==H[k].length)cu=0}
          for(const k in M)M[k].forEach(l=>{n++;if(hs.has(l[0])||hs.has(l[1]))rep++});return [nh,n,rep,cu,Object.keys(M).length,M.informe.every(l=>l[0].includes('{n}')&&l[1].includes('{n}'))]})()""")
        chk(r[0]==108 and r[1]==108 and r[4]==16,'108 frases de él y 108 de ella, en los mismos 16 momentos '+str(r))
        chk(r[2]==0,'ninguna frase de ella repite una de él (ni en español ni en inglés): %d repetidas'%r[2])
        chk(r[3]==1 and r[5],'cada momento tiene la misma cantidad en los dos, y sus informes llevan el número')
        r=await ev("""(()=>{CAMP.nueva();const P=CAMP.P,H=CAMP.EX_DICE,M=CAMP.EX_DICE_M,o=[];for(const sx of ['h','m']){P.expl.sx=sx;const D=sx==='m'?M:H;let bien=1,vis=new Set();for(let i=0;i<16;i++){const l=CAMP.exLinea('sale');if(l.sx!==sx||D.sale[l.i][0]!==l.es)bien=0;vis.add(l.i)}o.push(bien,vis.size)}return o})()""")
        chk(r[0]==1 and r[2]==1,'con explorador salen las de él y con exploradora las de ella')
        chk(r[1]==8 and r[3]==8,'no repite una frase hasta haber dicho todas las de ese momento (cada sexo lleva su cuenta) '+str(r))
        # ---------------- tramos y archivos ----------------
        sec='[Archivos]';T=await ev("CAMP.EX_T");D=await ev("[CAMP.EX_DICE,CAMP.EX_DICE_M]")
        for i,sx in enumerate('hm'):
            t=T.get(sx,{});esp=[k+str(j+1) for k in D[i] if k!='informe' for j in range(len(D[i][k]))]
            chk(sorted(t)==sorted(esp),'%s: hay tramo para las 100 frases que llevan voz y para ninguna otra (%d)'%(sx,len(t)))
            malos=[];arch={}
            for k in t:
                m=k.rstrip('0123456789');f='voz/expl-%s-%s.mp3'%(sx,m)
                if f not in arch:arch[f]=dur(f) if os.path.exists(MZ+f) else -1
                a,bb=t[k]
                if arch[f]<=0 or not(0<=a<bb<=arch[f]+.05) or bb-a<.7 or bb-a>7:malos.append((k,a,bb,arch[f]))
            chk(len(arch)==15 and not malos,'%s: 15 archivos (uno por momento) y cada tramo cae dentro de su archivo y dura entre 0.7 y 7 s %s'%(sx,malos[:3]))
            sol=[]
            for f in arch:
                ks=sorted([t[k] for k in t if k.rstrip('0123456789')==f.split('-',2)[2][:-4]])
                sol+=[1 for x,y in zip(ks,ks[1:]) if y[0]<x[1]+.2]
            chk(not sol,'%s: los tramos de un mismo archivo no se pisan (al menos 0.2 s entre frases)'%sx)
            chk(not [k for k in t if k.startswith('informe') and not k.startswith('informe_nada')],'%s: las frases con número (informe) no llevan voz'%sx)
        # ---------------- en el juego ----------------
        sec='[Juego]'
        for sx in 'hm':
            r=await ev("""(async sx=>{CAMP.nueva();const P=CAMP.P;P.expl.sx=sx;SONO.length=0;PRE.length=0;CAMP.salir();await new Promise(r=>setTimeout(r,700));const d=CAMP.MAPA.dice;const txt=(document.querySelector('#camp .cExD')||{}).textContent||'';
              const L=d?(sx==='m'?CAMP.EX_DICE_M:CAMP.EX_DICE)[d.k]:[];return [SONO.length,SONO[0],PRE[0],d&&d.k,d&&L[d.i][0],txt,d&&CAMP.EX_T[sx][d.k+(d.i+1)]]})""",sx)
            chk(r[0]==1 and r[1] and r[3] in ('sale','elige') and r[1][0]=='voz/expl-%s-%s.mp3'%(sx,r[3]) and r[2]==r[1][0],'%s: al salir al mapa suena UNA vez su frase (la de salida, o la de «elige» si le toca escoger casilla), de su archivo, y se precarga %s'%(sx,r[:3]))
            chk(r[3] in ('sale','elige') and r[4] and r[4] in r[5] and r[6] and r[1][1:]==r[6],'%s: lo que suena es el tramo de la frase que se lee en el rótulo'%sx)
            r=await ev("""(sx=>{const P=CAMP.P;P.expl.sx=sx;SONO.length=0;const a=CAMP.exLinea('ciegas');CAMP.exSuena(a);const b=CAMP.exLinea('informe');CAMP.exSuena(b);const c=CAMP.exLinea('informe_nada');CAMP.exSuena(c);const d=CAMP.exLinea('lente');CAMP.exSuena(d);return SONO.map(x=>x[0])})""",sx)
            chk(r==['voz/expl-%s-ciegas.mp3'%sx,'voz/expl-%s-informe_nada.mp3'%sx,'voz/expl-%s-lente.mp3'%sx],'%s: suenan «a ciegas», «no veo nada» y la de los binoculares; el informe con número no '%sx+str(r))
        r=await ev("""(()=>{CAMP.T.voces=0;SONO.length=0;CAMP.exSuena(CAMP.exLinea('lente'));const a=SONO.length;CAMP.T.voces=1;return a})()""");chk(r==0,'con las voces apagadas no suena nada')
        chk(not errs,'sin errores de JS '+str(errs[:2]))
        await b.close()
    print(f'{ok} OK, {mal} MAL')
asyncio.run(main())
