# t458 · v0.99.189 · Miller explora con su propia voz. Raúl (28-dic 01:21): «y regraba las voces… de miller».
# Las 100 frases con voz del explorador, regrabadas con la voz de Miller: voz/expl-mi-<momento>.mp3 (15 archivos) y sus tramos en EX_T.mi.
# Corre contra :8766 (o el puerto que se le pase).
import asyncio,os,re,sys,json,subprocess
from playwright.async_api import async_playwright
PT=sys.argv[1] if len(sys.argv)>1 else '8766';URL='http://localhost:%s/'%PT
AQUI=os.path.dirname(os.path.abspath(__file__));VOZ=AQUI+'/../voz/'
OK=[];MAL=[]
def chk(n,c,x=''):
    (OK if c else MAL).append(n);print('ok ' if c else 'MAL',n,'' if c else '· '+str(x)[:900])
def dura(f):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True);return float(r.stdout.strip() or 0)
C1="document.querySelector('#intro').style.display='none';CAMP.T.elige5=0;CAMP.turbo=true;CAMP.T.c1Siempre=1;CAMP.nueva();CAMP.T.c1Siempre=0;CAMP.turbo=false;CAMP.abrir();0"
MOM=['ve_combate','ve_elite','ve_sumin','ve_socorro','ve_rescate','ve_evento','demonio','elige','nada','otea','sale','noche','ciegas','informe_nada','lente']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await c.add_init_script("try{localStorage.setItem('horda1944_idioma','es')}catch(e){}")
        await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800)
        s=open(AQUI+'/../campana.js',encoding='utf8').read()
        chk('la versión es la 0.99.189 o posterior',int(re.search(r"const VERSION='0\.99\.(\d+)'",s).group(1))>=189)
        F=sorted(f for f in os.listdir(VOZ) if f.startswith('expl-mi-'))
        chk('están los 15 archivos de voz de Miller, uno por momento',F==sorted('expl-mi-%s.mp3'%m for m in MOM),F)
        D={m:dura(VOZ+'expl-mi-%s.mp3'%m) for m in MOM}
        T=await ev("CAMP.EX_T");mi=T.get('mi') or {}
        chk('EX_T.mi trae los tramos de las 100 frases, las mismas claves que la voz del hombre',len(mi)==100 and sorted(mi)==sorted(T['h']),len(mi))
        mal=[k for k,(a,z) in mi.items() if not (0<=a<z<=D[re.sub(r'\d+$','',k)]+.05 and .8<z-a<7)]
        chk('cada tramo cae dentro de su archivo y dura lo que una frase (de 0.8 a 7 s)',not mal,mal[:6])
        mal=[]
        for m in MOM:
            ks=sorted((k for k in mi if re.sub(r'\d+$','',k)==m),key=lambda k:int(re.search(r'\d+$',k).group()))
            for x,y in zip(ks,ks[1:]):
                if mi[y][0]<mi[x][1]-.01:mal.append((x,y))
        chk('los tramos de un mismo archivo no se enciman',not mal,mal[:6])
        chk('las voces de antes siguen intactas (30 archivos expl-h y expl-m)',len([f for f in os.listdir(VOZ) if re.match(r'expl-[hm]-',f)])==30)
        r=await ev("Promise.all(%s.map(m=>fetch('voz/expl-mi-'+m+'.mp3',{method:'HEAD'}).then(r=>r.status)))"%json.dumps(MOM))
        chk('el juego los encuentra (los 15 responden)',r==[200]*15,r)

        # ============ en el capítulo 1 suena Miller ============
        await ev(C1);await w(900)
        r=await ev("""(()=>{const o={mi:CAMP.P.expl.mi,vz:CAMP.exVz('h'),L:[]};for(const k of %s){const l=CAMP.exLinea(k);o.L.push([k,l&&l.sx,l&&CAMP.exArch(l.sx,k),!!(l&&CAMP.EX_T[l.sx]&&CAMP.EX_T[l.sx][k+(l.i+1)])])}
          const m=CAMP.exLinea('nomira');o.mas=[m&&m.sx,!!(m&&CAMP.EX_T.mi[m.k+(m.i+1)])];const i=CAMP.exLinea('informe');o.inf=[i&&i.sx,!!(i&&CAMP.EX_T.mi[i.k+(i.i+1)]),!!(i&&i.es)];return o})()"""%json.dumps(MOM))
        chk('en el capítulo 1 el explorador habla con la voz de Miller en los 15 momentos, con su archivo y su tramo',r['mi']==1 and r['vz']=='mi' and all(x[1]=='mi' and x[2]=='voz/expl-mi-%s.mp3'%x[0] and x[3] for x in r['L']),r['L'][:4])
        chk('las frases que solo van en texto (las del informe con número y las nuevas) siguen sin voz, como antes',r['mas']==['mi',False] and r['inf']==['mi',False,True],[r['mas'],r['inf']])
        # las frases son las mismas del hombre
        r=await ev("(()=>{const S=new Set();for(let i=0;i<60;i++){const l=CAMP.exLinea('ve_combate');S.add(l.en)}return [...S].sort()})()")
        chk('las frases no cambiaron: son las 8 de siempre para «veo combate»',len(r)==8 and 'Movement ahead. A lot of it.' in r,r)
        await g.click('[data-a=salir]');await w(2500)
        r=await ev("(()=>{const l=CAMP.exDice('nada');return {sx:l&&l.sx,dice:(document.querySelector('.cExD b')||{}).textContent||''}})()")
        chk('en el mapa la frase sale a nombre de MILLER y con su juego de voz',r['sx']=='mi',r)
        chk('sin errores de página',not E,E);await c.close()

        # ============ el arranque viejo no cambia ============
        c=await b.new_context(viewport=dict(width=1280,height=720));g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));ev=g.evaluate;w=g.wait_for_timeout
        await g.goto(URL+'index.html',wait_until='domcontentloaded');await w(1800)
        r=await ev("(()=>{document.querySelector('#intro').style.display='none';CAMP.T.elige5=0;CAMP.turbo=true;CAMP.nueva();CAMP.turbo=false;const l=CAMP.exLinea('nada');CAMP.P.expl.sx='m';const m=CAMP.exLinea('nada');return [!!CAMP.P.c1,l.sx,CAMP.exArch(l.sx,'nada'),m.sx]})()")
        chk('fuera del capítulo 1 siguen las voces de antes: explorador «h» y exploradora «m»',r==[False,'h','voz/expl-h-nada.mp3','m'],r)
        chk('sin errores de página (arranque viejo)',not E,E);await c.close()
        await b.close()
    print('\n%d bien, %d mal'%(len(OK),len(MAL)))
    if MAL:print('MAL:',MAL);sys.exit(1)
asyncio.run(main())
