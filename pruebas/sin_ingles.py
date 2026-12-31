# sin_ingles.limpio(código): el archivo de la pelea sin las envolturas del inglés (v0.99.214), para las pruebas que buscan un pedazo de código tal cual se escribió.
#   tD('texto') → 'texto' · tD`plantilla` → `plantilla` · ${tD`trozo`} → trozo
import re
def _fin(s,i):   # i = justo después de la comilla invertida que abre; regresa dónde está la que cierra
    n=len(s)
    while i<n:
        c=s[i]
        if c=='\\':i+=2;continue
        if c=='`':return i
        if c=='$' and s[i+1:i+2]=='{':i=_hueco(s,i+2);continue
        i+=1
    return n
def _hueco(s,i):   # dentro de ${ … }: regresa la posición después de la llave que cierra
    p=0;n=len(s)
    while i<n:
        c=s[i]
        if c in '\'"':
            q=c;i+=1
            while i<n and s[i]!=q:i+=2 if s[i]=='\\' else 1
        elif c=='`':i=_fin(s,i+1)
        elif c=='{':p+=1
        elif c=='}':
            if not p:return i+1
            p-=1
        i+=1
    return n
def limpio(s):
    while True:
        i=s.find('${tD`')
        if i<0:break
        f=_fin(s,i+5)
        if s[f:f+2]!='`}':break
        s=s[:i]+s[i+5:f]+s[f+2:]
    s=re.sub(r'\btD`','`',s)
    return re.sub(r"\btD\(('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")\)",r'\1',s)
