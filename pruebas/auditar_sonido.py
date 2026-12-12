# Auditoría de sonido de Horda 1944: que cada sonido exista, que cada tramo caiga dentro de su archivo,
# que no se encimen tramos, que no corten a media palabra y que lo que sigue después de cada tramo esté en silencio
# (si el navegador se pasa un poco del final, no debe sonar la frase de al lado). Uso: python3 auditar_sonido.py [--json salida.json]
import asyncio, subprocess, time, json, os, re, sys
import numpy as np
from playwright.async_api import async_playwright
RAIZ = '/home/claude/mazo'
SR = 16000

async def tablas():
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8830'], cwd=RAIZ, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(); pg = await b.new_page()
            await pg.goto('http://localhost:8830/index.html?prueba'); await pg.wait_for_timeout(800)
            T = await pg.evaluate("()=>({..._p.tablasAudio(),FOGt:FOG.t,DLG:{heroe:DLG.heroe,sold:DLG.sold,vend:DLG.vend,payaso:DLG.payaso}})")
            await b.close(); return T
    finally: srv.kill()

def entradas(T, html):
    E = []  # (archivo, tramo o None, de dónde)
    add = lambda f, t, de: E.append((f, [float(t[0]), float(t[1])] if t else None, de))
    for n, t in T['SFX_P'].items(): add('sfx/paquete.mp3', t, f'efecto {n}')
    # efectos por nombre: los que no están en el paquete son un archivo cada uno
    nombres = set(re.findall(r"sfx\('([a-z0-9-]+)'", html)) | set(re.findall(r"sfx\(\s*'([a-z0-9-]+)'", html))
    for k, v in T['SON_Z'].items(): nombres |= set(v.values() if isinstance(v, dict) else v)
    nombres |= set(T['SON_ARMA'].values())
    for j in T['SON_JEFE']:
        for m in ('aparece', 'ataca', 'muere'): nombres.add(f'z-{j}-{m}')
    nombres |= {'z-entidad-rasga', 'z-espejo-muere', 'z-espejo-ataca', 'z-herido-1', 'z-herido-2', 'z-herido-3', 'z-herido-4', 'z-payaso-risa-1', 'z-payaso-risa-2'}
    nombres = {n for n in nombres if not n.endswith('-')}  # prefijos de nombres armados en el código
    for n in sorted(nombres):
        if n not in T['SFX_P']: add(f'sfx/{n}.mp3', None, f'efecto {n}')
    for h, d in T['VOZ_H'].items():
        for k, t in d.items(): add(f'voz/heroe-{h}.mp3', t, f'{h} {k}')
    for a, d in T['DEM_TRAMOS'].items():
        for k, t in d.items(): add(f"voz/anom-{a}-{'hist' if k.startswith('h-') else 'pelea'}.mp3", t, f'demonio {a} {k}')
    for h, d in T['ENT_TRAMOS'].items():
        for k, t in d.items(): add(f'voz/ent2-{h}.mp3', t, f'Entidad/{h} {k}')
    for f, d in T['FOGt'].items():
        for k, t in d.items(): add(f'voz/{f}.mp3', t, f'{f} {k}')
    for x, d in T['REG_T'].items():
        for k, t in d.items(): add(f'voz/regalo-{x}.mp3', t, f'regalo {x} {k}')
    for k, L in T['VEND_CANT'].items():
        for i, l in enumerate(L): add('voz/vend-cantina.mp3', l[2], f'Intendente cantina {k}-{i+1}')
    for k, L in T['VEND_SUERO'].items():
        for i, l in enumerate(L): add('voz/vend-suero.mp3', l[2], f'Intendente suero {k}-{i+1}')
    for i, l in enumerate(T['VEND_ECL']):
        if len(l) > 2 and l[2]: add('voz/vend-eclipse.mp3', l[2], f'Intendente eclipse {i+1}')
    for i, l in enumerate(T['PLATICA']):
        if len(l) > 2 and l[2]: add(l[3] if len(l) > 3 and l[3] else 'voz/vend-platica.mp3', l[2], f'Intendente plática {i+1}')
    for k, l in (T.get('VEND_LIGAR') or {}).items(): add('voz/vend-ligar.mp3', l[2], f'Intendente {k}')
    for h, l in (T.get('COMP_INT') or {}).items(): add('voz/comp-intendente.mp3', l[2], f'{h} sobre el Intendente')
    for h, L in T['ECL_DICE'].items():
        for i, l in enumerate(L):
            if len(l) > 2 and l[2]: add(f'voz/ecl-{h}.mp3', l[2], f'eclipse {h} {i+1}')
    for c, l in T['ECL_DICE_S'].items():
        if len(l) > 2 and l[2]: add('voz/ecl-soldados.mp3', l[2], f'eclipse soldado {c}')
    for k, l in T['RADIO_TX'].items(): add('voz/radio.mp3', l[:2], f'radio {k}')
    for d, o in T['RADIO_DEM'].items():
        for i, l in enumerate(o.get('f', [])): add('voz/radio-dem.mp3', l[:2], f'radio demonio {d} {i+1}')
        for h, t in (o.get('n') or {}).items(): add('voz/radio-dem.mp3', t, f'radio demonio {d} apellido {h}')
    for h, d in (T.get('HISTVT') or {}).items():
        for k, tr in d.items():
            for c, t in tr.items(): add(f'voz/hist-{h}-{k}.mp3', t, f'historia {h} {k} {c}')
    # la voz de la puerta: el ser querido y lo que dice la Entidad antes y después
    for h, o in (T.get('PUERTA') or {}).items():
        if o.get('tm'): add('voz/puerta.mp3', o['tm'], f'puerta {h}')
    for h, o in (T.get('PUERTA_ENT') or {}).items():
        if o.get('tm'): add('voz/puerta-ent.mp3', o['tm'], f'puerta Entidad {h}')
    for k, f in T['MUS'].items(): add(f, None, f'música {k}')
    for l in T['RADIO_PISTAS']: add(l[0], None, f'radio canción {l[1]}')
    add(T['RADIO_ANUNCIO'][0], None, 'radio anuncio')
    # las favoritas: lo que comentan y «pongo música»
    for h, d in (T.get('FAV_T') or {}).items():
        for k, t in d.items(): add('voz/fav.mp3', t, f'favorita {h} {k}')
    # voces por índice: voz() las busca primero como tramo del archivo del héroe (VOZ_H), si no, como archivo propio
    def voz_h(f, de):
        m = re.match(r'^voz/(fusilero|medico|demoliciones|francotirador)-(.+)\.mp3$', f)
        if m and m.group(2) in T['VOZ_H'].get(m.group(1), {}): return
        add(f, None, de)
    for tipo, L in T['GENERAL'].items():
        for i in range(len(L)): add(f'voz/general-{tipo}-{i+1}.mp3', None, f'general {tipo}')
    for clave, L in T['COMP'].items():
        if clave == 'muerto': continue
        for h in T['HEROES']:
            for i in range(len(L)): voz_h(f'voz/{h}-{clave}-{i+1}.mp3', f'compañero {h} {clave}')
    for h, d in T['DLG']['heroe'].items():
        for clave, L in d.items():
            for i in range(len(L)): voz_h(f'voz/{h}-{clave}-{i+1}.mp3', f'héroe {h} {clave}')
    for c, d in (T['DLG']['sold'] or {}).items():
        for clave, L in d.items():
            for i in range(len(L)): add(f'voz/sold-{c}-{clave}-{i+1}.mp3', None, f'soldado {c} {clave}')
    for clave, L in T['DLG']['vend'].items():
        for i in range(len(L)): add(f'voz/vend-{clave}-{i+1}.mp3', None, f'Intendente {clave}')
    for clave, L in T['DLG']['payaso'].items():
        for i in range(len(L)): add(f'voz/payaso-{clave}-{i+1}.mp3', None, f'Payaso {clave}')
    for k, L in T['ENT_FRASES'].items():
        for i in range(len(L)): add(f'voz/entidad-{k}-{i+1}.mp3', None, f'Entidad pelea {k}')
    for a in T['ANOM_MUERE']: add(f'voz/anom-{a}-muere.mp3', None, f'demonio {a} muere')
    for h, d in T['VE_ANOM'].items():
        for a in d: voz_h(f'voz/{h}-ve-{a}.mp3', f'{h} ve a {a}')
    add('sfx/fogata.mp3', None, 'leña de la fogata')
    return E

_cache = {}
def pcm(f):
    if f not in _cache:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(RAIZ, f), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True)
        _cache[f] = np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768
    return _cache[f]
def db(x):
    if len(x) == 0: return -120.0
    r = float(np.sqrt(np.mean(x * x))); return 20 * np.log10(r + 1e-9)
def pico(x, ms=30):  # el tramo de 30 ms más fuerte
    n = int(SR * ms / 1000)
    if len(x) < n: return db(x)
    k = len(x) // n; return max(db(x[i * n:(i + 1) * n]) for i in range(k))

def auditar(E):
    prob = {'falta': [], 'fuera': [], 'mal': [], 'encima': [], 'callado': [], 'corta_ini': [], 'corta_fin': [], 'vecino': []}
    porArch = {}
    for f, t, de in E:
        if not os.path.exists(os.path.join(RAIZ, f)): prob['falta'].append((f, de)); continue
        if t: porArch.setdefault(f, []).append((t, de))
    for f, L in porArch.items():
        a = pcm(f); dur = len(a) / SR
        s = lambda x0, x1: a[max(0, int(x0 * SR)):max(0, int(x1 * SR))]
        for t, de in L:
            if t[1] <= t[0]: prob['mal'].append((f, de, t)); continue
            if t[0] < -0.01 or t[1] > dur + 0.05: prob['fuera'].append((f, de, t, round(dur, 2))); continue
            if pico(s(*t)) < -42: prob['callado'].append((f, de, t))
            if pico(s(t[0] - 0.06, t[0])) > -30: prob['corta_ini'].append((f, de, t, round(pico(s(t[0] - 0.06, t[0])), 1)))
            if pico(s(t[1] - 0.005, t[1] + 0.06)) > -30: prob['corta_fin'].append((f, de, t, round(pico(s(t[1], t[1] + 0.06)), 1)))
            # lo que sigue en los 300 ms después del final (si el navegador se pasa, ¿se oye otra cosa?)
            v = pico(s(t[1] + 0.06, t[1] + 0.3))
            if v > -30: prob['vecino'].append((f, de, t, round(v, 1)))
        # tramos encimados (dos frases distintas que comparten pedazo); los repetidos idénticos son a propósito
        Ls = sorted({(round(t[0], 3), round(t[1], 3)): de for t, de in L}.items())
        for (a0, de0), (b0, de1) in zip(Ls, Ls[1:]):
            if b0[0] < a0[1] - 0.03: prob['encima'].append((f, de0, de1, a0, b0))
    return prob

async def main():
    html = open(os.path.join(RAIZ, 'index.html'), encoding='utf-8').read()
    T = await tablas(); E = entradas(T, html)
    P = auditar(E)
    nt = sum(1 for e in E if e[1]); na = len({e[0] for e in E})
    print(f'Revisados: {len(E)} sonidos ({nt} tramos) en {na} archivos')
    for k, v in P.items(): print(f'  {k}: {len(v)}')
    if '--json' in sys.argv: json.dump({k: v for k, v in P.items()}, open(sys.argv[sys.argv.index('--json') + 1], 'w'), ensure_ascii=False, indent=1)
    return P

if __name__ == '__main__':
    asyncio.run(main())
