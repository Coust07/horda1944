// COMBATE CON DADOS · los dados (etapa 188, 23-dic, idea de Raúl). Sólidos de verdad, dibujados en vivo con tinta de cómic. El material de cada dado vive en dados-piel.js y lo que suena en dados-sonido.js.
// DTIRO.d20({v:[14] o [14,6] con ventaja,usa:0,malo:0,titulo,cuenta,sello,clase,de}) → el d20 rápido junto al blanco (x,y). DTIRO.dados([{d:8,v:3}],{x,y,suma}) → dados de daño.
const DTIRO=(()=>{
const TINTA='#15110b',cv=document.createElement('canvas'),g=cv.getContext('2d');cv.id='ddLz';
let W=0,H=0,R=1,vel=1,vivo=null,salta=0;
const mide=()=>{R=Math.min(2,devicePixelRatio||1);W=innerWidth;H=innerHeight;cv.width=W*R;cv.height=H*R};
// ---------- sólidos ----------
const V={sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cr:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],n:a=>{const l=Math.hypot(...a)||1;return a.map(x=>x/l)}};
function solido(P){const m=Math.max(...P.map(p=>Math.hypot(...p)));P=P.map(p=>p.map(x=>x/m));const C=[],ya={};
 for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)for(let k=j+1;k<P.length;k++){let n=V.n(V.cr(V.sub(P[j],P[i]),V.sub(P[k],P[i])));let d=V.dot(n,P[i]);if(d<0){n=n.map(x=>-x);d=-d}if(d<.05||P.some(p=>V.dot(n,p)>d+1e-3))continue;const id=n.map(x=>Math.round(x*50)).join();if(ya[id])continue;ya[id]=1;
  let F=P.map((p,q)=>q).filter(q=>Math.abs(V.dot(n,P[q])-d)<2e-3);const c=[0,1,2].map(a=>F.reduce((s,q)=>s+P[q][a],0)/F.length),u=V.n(V.sub(P[F[0]],c)),w=V.cr(n,u);F.sort((a,b)=>{const A=V.sub(P[a],c),B=V.sub(P[b],c);return Math.atan2(V.dot(A,w),V.dot(A,u))-Math.atan2(V.dot(B,w),V.dot(B,u))});
  // «arriba» del número: hacia el vértice más lejano del centro
  const top=F.slice().sort((a,b)=>Math.hypot(...V.sub(P[b],c))-Math.hypot(...V.sub(P[a],c)))[0],r=Math.min(...F.map((q,z)=>{const a=P[q],b=P[F[(z+1)%F.length]];return Math.hypot(...V.sub(a.map((x,y)=>(x+b[y])/2),c))}));C.push({F,n,c,up:F.length===4&&P.length===8?V.n(V.sub(P[F[0]].map((x,y)=>(x+P[F[1]][y])/2),c)):V.n(V.sub(P[top],c)),r})}
 const A={};C.forEach((c,i)=>c.F.forEach((a,z)=>{const b=c.F[(z+1)%c.F.length],k=Math.min(a,b)+','+Math.max(a,b);(A[k]=A[k]||{a:Math.min(a,b),b:Math.max(a,b),c:[]}).c.push(i)}));return {P,C,A:Object.values(A)}}
const f=(1+Math.sqrt(5))/2,pm=[-1,1],S={4:()=>[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],6:()=>pm.flatMap(a=>pm.flatMap(b=>pm.map(c=>[a,b,c]))),8:()=>pm.flatMap(a=>[[a,0,0],[0,a,0],[0,0,a]]),
 10:()=>{const L=[],h=.1055728;for(let i=0;i<10;i++)L.push([Math.cos(i*Math.PI/5),Math.sin(i*Math.PI/5),i%2?h:-h]);L.push([0,0,1],[0,0,-1]);return L},
 12:()=>pm.flatMap(a=>pm.flatMap(b=>[...pm.map(c=>[a,b,c]),[0,a/f,b*f],[a/f,b*f,0],[a*f,0,b/f]])),20:()=>pm.flatMap(a=>pm.flatMap(b=>[[0,a,b*f],[a,b*f,0],[a*f,0,b]]))};
const SOL={},sol=d=>SOL[d]||(SOL[d]=solido(S[d]()));
// rotación: matriz de 3 filas (x derecha, y arriba, z hacia quien mira)
const mul=(A,B)=>A.map(r=>[0,1,2].map(j=>r[0]*B[0][j]+r[1]*B[1][j]+r[2]*B[2][j])),ap=(M,p)=>M.map(r=>V.dot(r,p));
const giro=(e,a)=>{const [x,y,z]=V.n(e),c=Math.cos(a),s=Math.sin(a),t=1-c;return [[t*x*x+c,t*x*y-s*z,t*x*z+s*y],[t*x*y+s*z,t*y*y+c,t*y*z-s*x],[t*x*z-s*y,t*y*z+s*x,t*z*z+c]]};
const deCara=c=>{const z=c.n,y=V.n(V.sub(c.up,z.map(x=>x*V.dot(z,c.up)))),x=V.cr(y,z);return [x,y,z]};
// un dado: d caras, v lo que sale, M orientación, (x,y) centro, r radio en px. Cada cara lleva su textura; aquí se le pone la luz de la lámpara, el brillo que se resbala al girar y los filos
const LUZ=V.n([-.46,.62,.64]),MED=V.n([-.24,.33,.92]);
function dado(o,x,y,r,M){const s=sol(o.d),m=DPIEL.mat(o),pt=s.P.map(p=>ap(M,p)),nn=s.C.map(c=>ap(M,c.n)),X=k=>pt[k][0]*r,Y=k=>-pt[k][1]*r,poli=c=>{g.beginPath();c.F.forEach((k,j)=>g[j?'lineTo':'moveTo'](X(k),Y(k)));g.closePath()},ve=i=>nn[i][2]>.001;
 g.save();g.translate(x,y);g.lineJoin=g.lineCap='round';g.beginPath();s.C.forEach((c,i)=>{if(ve(i)){c.F.forEach((k,j)=>g[j?'lineTo':'moveTo'](X(k),Y(k)));g.closePath()}});g.lineWidth=Math.max(3,r*.12);g.strokeStyle=TINTA;g.stroke();
 s.C.forEach((c,i)=>{if(!ve(i))return;const n=nn[i],on=o.listo&&i===o.cara,cc=ap(M,c.c),u=ap(M,c.up),w=ap(M,V.cr(c.up,c.n)),t=DPIEL.cara(o,i,s,on),k=r/DPIEL.T;g.save();g.transform(w[0]*k,-w[1]*k,-u[0]*k,u[1]*k,cc[0]*r,-cc[1]*r);g.drawImage(t,-t.width/2,-t.height/2);g.restore();
  const l=V.dot(n,LUZ),som=on?0:Math.max(0,Math.min(.7,(.84-l)*.7));poli(c);if(som>.02){g.fillStyle=`rgba(14,8,16,${som.toFixed(3)})`;g.fill()}else if(l>.9||on&&!m.os){g.fillStyle=`rgba(255,244,214,${on?.1:.12})`;g.fill()}
  // el brillo: una mancha de luz que corre por la cara según cómo voltea
  const e=V.dot(n,MED);if(m.br>.2&&e>.5&&r>14&&!(on&&m.os)){const f=Math.pow((e-.5)/.5,m.met?1.3:2.2)*m.br*(on?.2:.72),bx=cc[0]*r+(MED[0]-n[0])*r*1.7,by=-cc[1]*r-(MED[1]-n[1])*r*1.7,q=g.createRadialGradient(bx,by,0,bx,by,r*(m.met?.85:.55));q.addColorStop(0,`rgba(255,252,238,${f.toFixed(3)})`);q.addColorStop(.35,`rgba(255,248,224,${(f*.42).toFixed(3)})`);q.addColorStop(1,'rgba(255,248,224,0)');g.fillStyle=q;g.fill()}});
 // filos: donde se juntan dos caras a la vista corre una línea de tinta y, si le da la luz, otra clara
 s.A.forEach(a=>{const [p,q]=a.c;if(!ve(p)||!ve(q))return;const n=V.n([0,1,2].map(i=>nn[p][i]+nn[q][i])),l=V.dot(n,LUZ);g.beginPath();g.moveTo(X(a.a),Y(a.a));g.lineTo(X(a.b),Y(a.b));g.lineWidth=Math.max(1,r*.036);g.strokeStyle='rgba(18,11,8,.8)';g.stroke();if(l>.42){g.lineWidth=Math.max(.7,r*.022);g.strokeStyle=m.filo;g.globalAlpha=Math.min(.95,(l-.42)*1.75);g.stroke();g.globalAlpha=1}});
 if(o.listo&&o.d!==4){const c=s.C[o.cara];poli(c);g.lineWidth=Math.max(2,r*.055);g.strokeStyle=o.col==='negro'?'#ff7a3a':'#ffe7a0';g.stroke();poli(c);g.lineWidth=Math.max(.8,r*.016);g.strokeStyle=TINTA;g.stroke()}
 g.restore()}
const nuevo=(d,v,col)=>{const s=sol(d),n=s.C.length,L=[];for(let i=1;i<=(d===10?10:n);i++)if(i!==v)L.push(i);L.sort(()=>Math.random()-.5);const cara=0,nums={};for(let i=1;i<n;i++)nums[i]=L[i-1];return {d,v,col,cara,nums,M:mul(giro([1,.7,0],d===6?.34:d===20?0:.16),deCara(s.C[0])),e:[Math.random()-.5,Math.random()-.5,(Math.random()-.5)*.6].map(q=>q||.1),z:(Math.random()-.5)*.35}};
// t 1→0: cuánto giro le falta para quedar quieto
const orienta=(o,falta)=>mul(giro([0,0,1],o.z),mul(giro(o.e,falta),o.M));

const lerp=(a,b,t)=>a+(b-a)*t,fuera=t=>1-Math.pow(1-t,3),ent=(t,a,b)=>Math.max(0,Math.min(1,(t-a)/(b-a)));
const rebote=t=>{const B=[[0,.42,1],[.42,.74,.36],[.74,.94,.1]];for(const [a,b,h] of B)if(t<b){const q=(t-a)/(b-a);return a?4*h*q*(1-q):h*(1-q*q)}return 0};
// polvo donde pega y chispas (20) o brasas y humo (1) cuando se para
const polvo=(x,y,u,f,p)=>{if(p<=0||p>=1)return;g.save();for(let i=0;i<7;i++){const a=Math.PI*(1.05+i*.15),d=u*(1.2+f*2.6)*fuera(p)*(.7+(i*37%10)/16);g.globalAlpha=.34*f*(1-p);g.fillStyle='#d8c9a4';g.beginPath();g.ellipse(x+Math.cos(a)*d*1.35,y+Math.sin(a)*d*.34,u*(.5+p*.9)*(.6+f*.5),u*(.3+p*.5),0,0,7);g.fill()}g.restore()};
const chispas=(x,y,r,p,cl)=>{if(p<=0||p>=1)return;g.save();g.lineCap='round';const n=cl==='cri'?26:14;if(cl==='cri'){const q=g.createRadialGradient(x,y,r*.4,x,y,r*2.6);q.addColorStop(0,`rgba(255,214,90,${.6*(1-p)})`);q.addColorStop(1,'rgba(255,190,40,0)');g.fillStyle=q;g.fillRect(x-r*3,y-r*3,r*6,r*6)}
 for(let i=0;i<n;i++){const a=i*2.399+(cl==='cri'?0:.4),v=.6+((i*53)%17)/17,d=r*(.8+fuera(p)*2.3*v),X=x+Math.cos(a)*d,Y=y+Math.sin(a)*d*(cl==='cri'?1:.6)+(cl==='cri'?p*p*r*1.3:-p*r*1.6*v);g.globalAlpha=1-p;if(cl==='cri'){g.lineWidth=r*.07*(1-p*.6);g.strokeStyle=i%3?'#ffd84a':'#fff6d0';g.beginPath();g.moveTo(X,Y);g.lineTo(X-Math.cos(a)*r*.34*(1-p),Y-Math.sin(a)*r*.34*(1-p));g.stroke()}else{g.fillStyle=i%2?'#1a1512':'#ff7a2a';g.beginPath();g.arc(X,Y,r*(i%2?.26*(.5+p):.06),0,7);g.globalAlpha*=i%2?.2:1;g.fill()}}g.restore()};
function estrella(x,y,rx,ry,n,rot,sem){g.beginPath();for(let i=0;i<n*2;i++){const a=rot+i*Math.PI/n,r=i%2?.74:1.06*(1-.14*((i*7+sem)%5)/4);g[i?'lineTo':'moveTo'](x+Math.cos(a)*r*rx,y+Math.sin(a)*r*ry)}g.closePath()}
const letra=(t,x,y,z,col,o)=>{o=o||{};t=String(tD.v(t)).replace(/ ([+−])(\d)/g,' $1 $2');g.save();g.translate(x,y);g.rotate(o.r||0);g.scale(o.s||1,o.s||1);g.font=`${z}px cBang,Impact,sans-serif`;g.textAlign=o.al||'center';g.textBaseline='middle';g.lineJoin='round';if(o.b!==0){g.lineWidth=z*.17;g.strokeStyle=o.bc||TINTA;g.strokeText(t,0,0)}g.fillStyle=col;g.fillText(t,0,0);g.restore()};
function corre(dur,pinta,tope){return new Promise(ok=>{const t0=performance.now();let hecho=0;salta=0;const paso=now=>{if(hecho)return;let t=(now-t0)*vel;if(salta&&t<tope)t=tope;if(salta>1)t=dur;if(!cv.isConnected)t=dur;g.setTransform(R,0,0,R,0,0);g.clearRect(0,0,W,H);if(t>=dur){hecho=1;vivo=null;cv.classList.remove('on');return ok()}pinta(t);vivo=requestAnimationFrame(paso)};cv.classList.add('on');vivo=requestAnimationFrame(paso)})}
// el d20 de un ataque: cae rápido junto al blanco, se ve qué salió y si pega. Con ventaja caen dos y se tacha el que no cuenta
const FIN=520;
function escena(o){const u=Math.min(W/66.7,H/37.5),dos=o.v.length>1,r=u*2.9,D=o.v.map((v,i)=>nuevo(20,v,dos&&i!==o.usa?'gris':v===20?'oro':v===1?'negro':null)),X=Math.max(u*11,Math.min(W-u*11,o.x)),Y=Math.max(u*9.5,Math.min(H-u*8,o.y)),ds=dos?[X-r*1.15,X+r*1.15]:[X];let s=0;
 const B=D.flatMap((d,i)=>[[.42,1],[.74,.62],[.94,.3]].map(([a,f])=>({t:a*FIN+i*24,f,i,ya:0})));return t=>{if(!s){s=1;DSON.lanza()}B.forEach(b=>{if(!b.ya&&t>=b.t){b.ya=1;DSON.pega('piedra',D[b.i],b.f)}});if(s<2&&t>=FIN){s=2;DSON.sale(o.clase)}const tv=ent(t,0,FIN);D.forEach((d,i)=>{const al=rebote(tv),x=lerp(ds[i]-u*17+i*u*2,ds[i],fuera(tv)),y=Y-al*u*9,no=dos&&i!==o.usa&&tv>=1;g.fillStyle='#0008';g.beginPath();g.ellipse(x+al*u*1.5,Y+r*.9,r*.95*(1-al*.5),r*.26*(1-al*.5),0,0,7);g.fill();B.forEach(b=>{if(b.i===i&&b.f>.4)polvo(lerp(ds[i]-u*17+i*u*2,ds[i],fuera(b.t/FIN)),Y+r*.85,u,b.f,ent(t,b.t,b.t+300))});if(i===o.usa&&(o.clase==='cri'||o.clase==='pif'))chispas(x,Y,r,ent(t,FIN,FIN+620),o.clase);
   d.listo=tv>=1&&i===o.usa;const p=ent(t,FIN,FIN+150);g.globalAlpha=no?.5:1;dado(d,x,y,r*(d.listo?1+.35*(1-p)*p*4:1),orienta(d,Math.pow(1-tv,1.6)*(12+i*3)));g.globalAlpha=1;if(no){g.strokeStyle='#b3261e';g.lineWidth=u*.5;g.lineCap='round';g.beginPath();g.moveTo(x-r*.8,Y-r*.7);g.lineTo(x+r*.8,Y+r*.7);g.stroke()}});
  const q=ent(t,FIN,FIN+130);if(q<=0)return;const c=o.clase,s2=1+.8*(1-q);
  if(o.sello){g.save();g.translate(X,Y-r*1.2-u*1.9);g.scale(s2,s2);const z=u*(c==='cri'?3.7:3.1),w=z*.27*o.sello.length+u;if(c==='cri'||c==='si'){estrella(0,0,w*.78,z*1.12,c==='cri'?15:12,.2,3);g.lineJoin='round';g.fillStyle=c==='cri'?'#c4210f':'#a3271b';g.fill();g.lineWidth=u*.35;g.strokeStyle=TINTA;g.stroke()}letra(o.sello,0,0,z,{cri:'#ffd23e',si:'#ffe9a0',no:'#e8e1cd',pif:'#ff7a5c'}[c]||'#ffe9a0',{r:-.05});g.restore()}
  if(o.cuenta)o.cuenta.forEach((l,i)=>letra(l,X,Y+r*1.2+u*(1.3+i*1.9),u*(i?1.5:1.9),'#fff6e0'))}}
const DURA=o=>FIN+(o.clase==='cri'||o.clase==='pif'?1000:720);
// dados de daño: caen junto a (x,y), ruedan y se suman
function escDanos(L,o){const u=Math.min(W/66.7,H/37.5),n=L.length,cols=Math.min(n,n>8?6:n>4?Math.ceil(n/2):n),r=u*(n>8?1.45:n>4?1.8:2.2),fil=Math.ceil(n/cols),an=cols*r*2.35,X=Math.max(an/2+u,Math.min(W-an/2-u,o.x)),Y=Math.max(u*3+r*fil*2.3,Math.min(H-u*4,o.y)),D=L.map((q,i)=>{const d=nuevo(q.d,q.v,q.col),c=i%cols,f=Math.floor(i/cols),nf=f===fil-1?n-f*cols:cols;return Object.assign(d,{x:X+(c-(nf-1)/2)*r*2.35,y:Y-(fil-1-f)*r*2.25,de:Math.min(180,i*28),g:9+Math.random()*7})}),B=D.flatMap(d=>[[.42,1],[.74,.5],[.94,.22]].map(([a,f])=>({t:d.de+a*420,f:f*(n>5?.7:1),d,ya:0})));let s=0;
 return t=>{if(!s){s=1;DSON.lanza()}B.forEach(b=>{if(!b.ya&&t>=b.t){b.ya=1;DSON.pega('piedra',b.d,b.f)}});D.forEach(d=>{const tv=ent(t,d.de,d.de+420);if(tv<=0)return;const al=rebote(tv),x=lerp(d.x+u*13*(o.der?-1:1),d.x,fuera(tv)),y=d.y-al*u*9;d.listo=tv>=1;g.fillStyle='#0007';g.beginPath();g.ellipse(x+al*u,d.y+r*.9,r*.9*(1-al*.5),r*.25*(1-al*.5),0,0,7);g.fill();polvo(lerp(d.x+u*13*(o.der?-1:1),d.x,fuera(.42)),d.y+r*.85,u*.8,.8,ent(t,d.de+176,d.de+430));dado(d,x,y,r,orienta(d,Math.pow(1-tv,1.6)*d.g))});
  const tr=ent(t,600,730);if(tr>0&&o.suma!=null)letra(o.suma,X,Y+r*1.5+u*2,u*(o.gr||3),o.col||'#ffe08a',{s:1+.8*(1-tr)})}}
// LA DESCARGA (Hold the line): un d20 de cada soldado, todos al mismo tiempo. L = [{v,n,x,y (de dónde sale),sello,clase}], ya en orden de izquierda a derecha
function escDescarga(L){const u=Math.min(W/66.7,H/37.5),n=L.length,r=u*(n>4?3.05:3.5),pa=Math.min(u*10.4,(W-u*6)/n),Y=H*.46,D=L.map((q,i)=>Object.assign(nuevo(20,q.v,q.v===20?'oro':q.v===1?'negro':null),{q,X:W/2+(i-(n-1)/2)*pa,Y:Y+(i%2?u*1.1:-u*1.1),de:[2,4,0,3,1,5,6,7][i]*42,g:11+Math.random()*7})),B=D.flatMap(d=>[[.42,1],[.74,.6],[.94,.3]].map(([a,f])=>({t:d.de+a*FIN,f,d,ya:0}))),tf=FIN+n*42+60;let s=0;
 return t=>{if(!s){s=1;DSON.lanza();setTimeout(()=>DSON.lanza(),70)}B.forEach(b=>{if(!b.ya&&t>=b.t){b.ya=1;DSON.pega('piedra',b.d,b.f)}});if(s<2&&t>=tf){s=2;DSON.sale(L.some(q=>q.clase==='cri')?'cri':L.some(q=>q.clase==='si')?'si':'no')}g.fillStyle=`rgba(5,4,3,${.5*Math.min(1,t/200)})`;g.fillRect(0,0,W,H);
  D.forEach(d=>{const q=d.q,tv=ent(t,d.de,d.de+FIN);if(tv<=0)return;const h=ent(tv,0,.42),x=lerp(q.x,d.X,fuera(tv)),y=tv<.42?lerp(q.y,d.Y,h)-Math.sin(h*Math.PI)*u*7:d.Y-rebote(tv)*u*5;d.listo=tv>=1;g.fillStyle='#0009';g.beginPath();g.ellipse(x,d.Y+r*.92,r*(.5+.45*tv),r*.24,0,0,7);g.fill();
   // la estela
   if(tv<.42){g.save();g.globalAlpha=.55*(1-h);g.strokeStyle='#ffd36a';g.lineWidth=u*.8;g.lineCap='round';g.beginPath();g.moveTo(q.x,q.y);g.lineTo(x,y);g.stroke();g.restore()}polvo(d.X,d.Y+r*.85,u,1,ent(t,d.de+.42*FIN,d.de+.42*FIN+320));
   const f=ent(t,tf,tf+160);if(f>0&&(q.clase==='cri'||q.clase==='pif'))chispas(d.X,d.Y,r,ent(t,tf,tf+700),q.clase);g.globalAlpha=q.clase==='no'&&f>0?1-.35*f:1;dado(d,x,y,r*(1+(q.clase==='si'||q.clase==='cri'?.16:0)*f+.3*(1-f)*f*4),orienta(d,Math.pow(1-tv,1.6)*d.g));g.globalAlpha=1;
   letra(q.n,d.X,d.Y-r-u*1.35,u*1.75,'#fff1d2');if(f>0){const c=q.clase,z=u*(c==='cri'?2.5:2.2);g.save();g.translate(d.X,d.Y+r+u*1.7);g.scale(1+.9*(1-f),1+.9*(1-f));letra(q.sello,0,0,z,{cri:'#ffd23e',si:'#b9f08a',no:'#d0c8b4',pif:'#ff7a5c'}[c],{r:-.05});g.restore()}})}}
// ---------- LA TIRADA EN LA TRINCHERA (v0.99.216, Raúl, 31-dic 11:22, después de ver la muestra: «está bien así, lo de los dados»). Ya no hay mesa: los dados salen abajo, los avientas todos juntos y caen en el campo, a los lados del blanco ----------
// El número se saca antes al azar y parejo; la fuerza y la dirección solo cambian cómo vuelan. Una sola parada por ataque: el d20 y el daño van en el mismo tiro, y si falla el daño se tacha.
// mesa(o) = avientas y caen. o = {tit,sub · items:[{d,v,col}] los de pegarle, con usa,dos,sello,clase,cuenta · dano:[{d,v}] los de daño, que van en el mismo tiro · suma,de,col lo que suman si no hay d20
//   z:{x,y,w,h} la carta del blanco · otros, mios: las cartas de los demás, para no taparlas · nos (es de los tuyos) · zona (z es toda la fila) · tenso (los ojos: al centro) · top (dónde empieza tu línea) · li,ld (de dónde a dónde hay lugar) · sigue (pegó: se quedan ahí hasta remata) · fin (al saberse qué salió)}
// remata({extra:[{d,v}],suma,de}) = caen los dados que se sumaron, sale el total y se quitan. corta() = se acabó la pelea a la mitad del tiro
const ID=[[1,0,0],[0,1,0],[0,0,1]],tras=A=>[0,1,2].map(i=>[A[0][i],A[1][i],A[2][i]]),suave=t=>t*t*(3-2*t),az=(a,b)=>a+Math.random()*(b-a),topa=(x,a,b)=>Math.max(a,Math.min(b,x));
const ejeAng=M=>{const c=Math.max(-1,Math.min(1,(M[0][0]+M[1][1]+M[2][2]-1)/2)),a=Math.acos(c);let e=[M[2][1]-M[1][2],M[0][2]-M[2][0],M[1][0]-M[0][1]];if(Math.hypot(...e)<1e-3){const d=[0,1,2].map(i=>Math.sqrt(Math.max(0,(M[i][i]+1)/2)));e=a<.1?[0,0,1]:d}return [e,a]};
const BRI=[[0,.42,7.5],[.42,.7,3.5],[.7,.89,1.2],[.89,1.3,0]],RUE=1.3,CREMA='#fff6e0',ORO='#ffe08a';   // la rodada: cada brinco, de qué segundo a cuál y qué tan alto (en u)
let CA=null,U=1,ag=null;   // la tirada que está en el campo · la medida de la pantalla · el dedo
const linea=t=>String(tD.v(t)).replace(/ ([+−])(\d)/g,' $1 $2').toUpperCase(),mideT=(t,z)=>{g.save();g.font=`${z}px cBang,Impact,sans-serif`;const w=g.measureText(t).width;g.restore();return w};
// los letreros de cuánto salió: el primer renglón grande y los demás chicos; el que no cabe se parte
function renglones(L,z,zc,max){const R=[];(L||[]).forEach((t,i)=>{linea(t).split(/: | · /).flatMap(p=>mideT(p,i?zc:z)>max?p.split(/, /):[p]).forEach((p,j)=>{let s=i||j?zc:z;if(mideT(p,s)>max)s=zc;let r='';p.split(' ').forEach(w=>{const q=r?r+' '+w:w;if(r&&mideT(q,s)>max){R.push([r,s]);r=w}else r=q});if(r)R.push([r,s])})});return R}
const anchoR=R=>R.reduce((a,[t,z])=>Math.max(a,mideT(t,z)),0),altoR=R=>R.reduce((a,[,z])=>a+z*1.12,0);
function pintaR(R,x,y,col,col2,s){let h=altoR(R),q=y-h/2;g.save();g.translate(x,y);g.scale(s,s);g.translate(-x,-y);R.forEach(([t,z],i)=>{q+=z*.56;letra(t,x,q,z,i?col2:col);q+=z*.56});g.restore()}
// un montón de dados: qué tan grandes, en cuántas columnas y filas
const montonD=(n,fila,esc)=>{const r=(n<2?2.8:n<7?2.35:n<10?2.05:n<13?1.85:1.55)*U*(esc||1),c=fila?n<7?n:Math.ceil(n/2):n<3?n:n===4?2:n<7?3:n<9?4:n<11?5:6,f=Math.ceil(n/c);return {n,r,c,f,w:c*r*2.12,h:r*2+(f-1)*r*1.86}};
const enMonton=(m,i,x,y)=>{const f=Math.floor(i/m.c),k=i%m.c,nf=Math.min(m.c,m.n-f*m.c);return [x+(k-(nf-1)/2)*m.r*2.12,y+(f-(m.f-1)/2)*m.r*1.86]};
// los de pegarle: el d20 (o los dos, con ventaja) junto al blanco, y por fuera los que se le suman (rezo, arenga)
const montonA=(L,dos)=>{const R=L.map(q=>(q.d===20?dos?3.1:3.55:2.1)*U);return {n:L.length,R,r:R[0],w:R.reduce((a,r)=>a+r*2.06,0),h:R[0]*2}};
// DÓNDE CAEN: los de pegarle de un lado del blanco y el daño del otro; los letreros por fuera y, si no caben o taparían a alguien, abajo. Se prueban todas las formas y se queda la que menos se sale de la pantalla y menos cartas tapa
const tapaT=(x,y,w,h,L)=>(L||[]).reduce((a,r)=>a+Math.max(0,Math.min(x+w/2,r.left+r.width)-Math.max(x-w/2,r.left))*Math.max(0,Math.min(y+h/2,r.top+r.height)-Math.max(y-h/2,r.top)),0)/Math.max(1,w*h);
// un lado: sus montones, del blanco hacia afuera. ab = el letrero va abajo
function ladoT(c,L,s,x,ab){return L.map(q=>{const b=ab(q),w=b?Math.max(q.w,q.tw):q.w+U*.75+q.tw,X=x+s*(b?w:q.w)/2,P={q,x:X,ab:b,tx:b?topa(X,c.li+q.tw/2,c.ld-q.tw/2):X+s*(q.w/2+U*.75+q.tw/2),ty:b?q.y+q.h/2+q.th/2+U*.5:q.y};x+=s*(w+U*.9);return P})}
const pesoT=(c,P)=>P.reduce((a,e)=>a+(e.ab?2:0)+5*tapaT(e.tx,e.ty,e.q.tw,e.q.th,c.o.otros)+2*tapaT(e.x,e.q.y,e.q.w,e.q.h,c.o.otros)+1.2*tapaT(e.tx,e.ty,e.q.tw,e.q.th,c.o.mios),0),quedaT=P=>P.forEach(({q,x,ab,tx,ty})=>Object.assign(q,{x,ab,tx,ty}));
function letrerosT(c){const o=c.o,B=c.B;if(c.A){const q=c.A;q.R0=renglones(o.cuenta,1.95*U,1.4*U,12*U);q.tw=anchoR(q.R0);q.th=altoR(q.R0)}if(B){B.R0=renglones([c.sumaT||(B.n*9+9)+' + 9 = '+(B.n*9+18),c.deT].filter(Boolean),(B.n>1?2.35:2.15)*U,1.4*U,17*U);B.tw=anchoR(B.R0);B.th=altoR(B.R0);
 B.y=o.tenso?H*.56:o.nos?Math.min(c.top,o.z.y-o.z.h/2)-B.h/2+B.r*.15:o.zona?o.z.y+o.z.h/2+B.h/2-B.r*.35:Math.min(o.z.y+U*(B.f>1?1.1+.93*B.r/U:3.9),c.top-(B.f>1?U*1.1+(B.f-1)*B.r*.93:U*1.4))}}
function acomoda(c){const o=c.o,z=o.z,A=c.A,B=c.B,G=U*.9,Q=[A,B].filter(Boolean),su=(L,ab)=>L.reduce((s,q,i)=>s+(ab(q)?Math.max(q.w,q.tw):q.w+U*.75+q.tw)+(i?G:0),0);letrerosT(c);
 if(A)A.y=o.tenso?H*.56:o.nos?Math.min(c.top,z.y-z.h/2)-A.r*.8:Math.min(z.y+U*3.3,c.top-U*1.9);
 // un solo montón, centrado: lo tuyo, toda una zona o la tirada tensa
 if(o.nos||o.zona||Q.length<2&&!z.w){const q=Q[0],x=topa(z.x,c.li+q.w/2,c.ld-q.w/2),v=U*.75+q.tw,d=x+q.w/2+v<=c.ld,i=x-q.w/2-v>=c.li;quedaT(ladoT(c,[q],d||!i?1:-1,x-(d||!i?1:-1)*(d||i?q.w:Math.max(q.w,q.tw))/2,()=>!d&&!i));return}
 const iz=z.x-z.w/2-G,de=z.x+z.w/2+G;let me=null;
 for(const [I,D,co] of B&&A?[[[A],[B],0],[[B],[A],1.2],[[A,B],[],6],[[],[A,B],6]]:[[Q,[],A?0:.6],[[],Q,A?.6:0]])for(let k=0;k<1<<Q.length;k++){const ab=q=>!!(k>>Q.indexOf(q)&1),fi=Math.max(0,su(I,ab)-(iz-c.li)),fd=Math.max(0,su(D,ab)-(c.ld-de)),P=[...ladoT(c,I,-1,iz+fi,ab),...ladoT(c,D,1,de-fd,ab)],p=40*(fi+fd)/U+co+pesoT(c,P);if(!me||p<me.p-1e-6)me={p,P,f:fi+fd}}
 quedaT(me.P);return me.f}
// cayeron más dados de daño: se quedan de su lado y crecen hacia afuera; los de pegarle ya no se mueven
function acomodaB(c,V){const B=c.B;letrerosT(c);if(!V)return acomoda(c);const s=V.x>=c.o.z.x?1:-1,li=s>0?c.ld:c.li,x0=V.x-s*V.w/2;let me=null;for(const ab of [false,true]){const w=ab?Math.max(B.w,B.tw):B.w+U*.75+B.tw,f=Math.max(0,s*(x0+s*w-li)),P=ladoT(c,[B],s,x0-s*f,()=>ab),p=40*f/U+pesoT(c,P);if(!me||p<me.p-1e-6)me={p,P,f}}quedaT(me.P);return me.f}
// si no caben, se hacen un poco más chicos
const cabeB=(c,n,f)=>{for(const e of [1,.88,.77]){c.B=montonD(n,c.o.nos||c.o.zona,e);if(!(f(c)>1))break}};
// el lugar de cada dado ya con su montón acomodado
function lugares(c){const {A,B}=c;if(A){const s=B&&A.x>B.x?1:-1;let x=A.x-s*A.w/2;c.dA.forEach((d,i)=>{const r=A.R[i];d.E=[x+s*r*1.03,A.y+(r<A.r?A.r*.3:0)];d.r=r;x+=s*r*2.06})}if(B)c.dB.forEach((d,i)=>{const e=enMonton(B,i,B.x,B.y);if(d.pa&&d.E){d.est=2;d.alt=0;d.de=[d.X,d.Y,d.r];d.tm=c.T}d.E=e;d.r1=B.r;if(!d.pa)d.r=B.r})}
// en la mano: los de pegarle a la izquierda y los de daño en dos o tres filas; así se ven todos antes de tirar
function enMano(c){const L=c.L,a=L.filter(d=>d.gr==='A'),b=L.filter(d=>d.gr!=='A'),k=1.13,cx=W/2,cy=H*.855,n=b.length,al=a.length&&n&&c.A.x>c.B.x;
 if(L.length===1){L[0].H=[cx,cy];return}
 const f=n<3?1:n<13?2:3,co=Math.ceil(n/f),r=n?b[0].r*k:0,wb=n?r*2+(co-1)*r*(n<3?2.05:1.74):0,wa=a.reduce((s,d)=>s+d.r*k*2.02,0),t=wa+wb+(a.length&&n?U*.1:0);let x=cx-t/2;
 if(al)x+=wb+U*.1;(al?a:a.slice()).forEach(d=>{d.H=[x+d.r*k*1.01,cy+(d.d===20?0:U*.8)];x+=d.r*k*2.02});x=al?cx-t/2+r:x+U*.1+r;
 b.forEach((d,i)=>{const fi=Math.floor(i/co),nf=Math.min(co,n-fi*co);d.H=[x+(i%co)*r*(n<3?2.05:1.74)+(fi%2&&nf<co?r*.5:0),cy+(f===1?U*.4:(fi-(f-1)/2)*r*1.48+U*.4)]})}
const haceD=(q,gr,i)=>{const d=Object.assign(nuevo(q.d,q.v,q.col),{gr,i,est:0,go:[],X:W/2,Y:H*1.2,alt:0});d.O0=mul(giro([1,.7,.3],1+i*1.7+Math.random()),d.M);d.O=d.O0;return d};
function abreT(o){U=Math.min(W/66.7,H/37.5);const c={o,T:0,ult:performance.now(),dA:[],dB:[],dC:[],get D(){return [...this.dA,...this.dB,...this.dC]},ox:0,oy:0,mx:0,my:0,top:o.top||H*.53,li:Math.max(U*1.1,o.li||0),ld:Math.min(W-U*1.1,o.ld||W),TX:[],prisa:0};cv.style.opacity='';cv.classList.add('on','me');if(cv.parentNode)cv.parentNode.classList.add('tirando');return c}
const listo=()=>{const c=CA;if(!c||!c.ok)return;const f=c.ok;c.ok=null;f()},corta=()=>{const c=CA;if(!c)return;CA=null;ag=null;cv.classList.remove('on','me');cv.style.opacity='';if(cv.parentNode)cv.parentNode.classList.remove('tirando');g.setTransform(R,0,0,R,0,0);g.clearRect(0,0,W,H);if(c.ok)c.ok()};
function mesa(o){return new Promise(ok=>{
  // ya hay una tirada en el campo y falta el porcentual (el 20 natural): se avienta en el mismo lugar
  if(CA&&CA.f==='espera'){const c=CA,m=montonD(o.items.length,1);c.ok=ok;c.s=o;c.dC=o.items.map((q,i)=>haceD(q,'C',i));c.C=m;m.R0=renglones([o.suma],1.75*U,1.4*U,17*U);const a=c.A,x=a?a.ab?a.x:a.tx:W/2,y=a?a.ab?a.ty+a.th/2+m.r+U*.3:a.y-U*.7:H*.5;m.x=topa(x,c.li+m.w/2,c.ld-m.w/2);m.y=y;c.dC.forEach((d,i)=>{d.E=enMonton(m,i,m.x,m.y);d.r=m.r});c.quitaA=c.T;c.L=c.dC;enMano(c);c.f='mano';c.t0=c.T;c.toco=0;cv.classList.add('me');return}
  if(CA)corta();mide();const c=CA=abreT(o);c.ok=ok;const pe=!!(o.usa!=null||o.clase);
  c.dA=pe?o.items.map((q,i)=>haceD(q,'A',i)):[];c.dB=(pe?o.dano||[]:o.items).map((q,i)=>haceD(q,'B',c.dA.length+i));c.A=pe?montonA(o.items,o.dos):null;c.B=null;c.sumaT=pe?'':o.suma;c.deT=o.de||'';
  if(c.dB.length)cabeB(c,c.dB.length,acomoda);else acomoda(c);lugares(c);c.L=c.dA.concat(c.dB);enMano(c);c.f='mano';c.t0=0;requestAnimationFrame(cuadro)})}
// lo que se sumó después de pegar (la marca, la munición, el pulso firme): caen encima, los otros les hacen lugar, y sale el total
function remata(o){return new Promise(ok=>{const c=CA;if(!c||c.f!=='espera')return ok();c.ok=ok;const X=o.extra||[],n=c.dB.length+X.length;c.sumaT=o.suma;c.deT=o.de||'';c.colS=o.col;if(X.length||!c.B){c.dB=c.dB.concat(X.map((q,i)=>Object.assign(haceD(q,'B',i),{cae:c.T+70+i*Math.min(48,300/X.length),est:3,go:[],vu:9+Math.random()*7})))}const V=c.B;cabeB(c,n,q=>acomodaB(q,V));lugares(c);
  c.tS=Math.max(c.tF+330,X.length?c.T+70+(X.length-1)*Math.min(48,300/X.length)+470:c.T+60);c.f='suma';c.prisa=0})}
// el tiro: cada dado sale de tu mano y se va brincando hasta su lugar
function lanza(d,i,t,gx,fz){const S=[d.X,d.Y-d.alt],E=d.E,la=(i%2?1:-1)*U*Math.min(3.2,1.5+i*.35);d.S=S;d.t1=t;d.fz=fz;
 d.pt=[S,[lerp(S[0],E[0],.5)+la*.8+gx,lerp(S[1],E[1],.83)],[lerp(S[0],E[0],.8)+la*.5+gx*.45,lerp(S[1],E[1],.95)],[lerp(S[0],E[0],.94)+la*.12+gx*.1,lerp(S[1],E[1],.99)],E];
 d.gi=[8.2,5,2.7,1.9].map(k=>k*az(.92,1.12));d.ej=d.pt.slice(1).map((p,k)=>{const vx=p[0]-d.pt[k][0],vy=p[1]-d.pt[k][1];return [vy,vx,(Math.random()-.5)*Math.hypot(vx,vy)*.5||.1]});let G=ID;d.ba=[G];d.ej.forEach((e,k)=>{G=mul(giro(e,d.gi[k]),G);d.ba.push(G)});d.O0=d.O;[d.ce,d.ca]=ejeAng(mul(mul(giro([0,0,1],az(-.15,.15)),d.M),tras(mul(G,d.O0))));d.est=1}
function avienta(vx,vy){const c=CA,v=Math.hypot(vx,vy),fz=topa(.86+v/(U*420),.92,1.18),gx=topa(vx/(U*70),-1,1)*U*3.4;c.f='rueda';c.t1=c.T;c.rz=c.L.length>2?1:0;ag=null;cv.classList.remove('me');DSON.lanza();c.L.forEach((d,i)=>lanza(d,i,c.T+(i?c.rz?20+i*Math.min(38,300/c.L.length):40:0),gx,fz))}
// dónde va un dado que viene rodando
function rueda(d,c){const s=(c.T-d.t1)*d.fz/1000;if(s<=0)return;const k=s>=RUE?3:BRI.findIndex(b=>s<b[1]),b=BRI[k],p=Math.min(1,(s-b[0])/(b[1]-b[0])),q=k===3?1-Math.pow(1-p,2.1):p,A=d.pt[k],Z=d.pt[k+1];d.X=lerp(A[0],Z[0],q);d.Y=lerp(A[1],Z[1],q);d.alt=4*b[2]*U*p*(1-p);
 d.O=mul(giro(d.ce,d.ca*suave(Math.min(1,s/RUE))),mul(mul(giro(d.ej[k],d.gi[k]*q),d.ba[k]),d.O0));if(s>RUE-.12){const w=Math.min(1,(s-RUE+.12)/.34);d.O=mul(giro([1,.4,0],Math.sin(w*9)*.1*(1-w)),d.O)}
 [[.42,1],[.7,.62],[.89,.34]].forEach(([x,f],j)=>{if(s>=x&&!d.go[j]){d.go[j]={x:d.pt[j+1][0],y:d.pt[j+1][1]+d.r*.7,t:c.T,f};DSON.pega('borde',d,f*(d.gr==='A'?1:c.rz?.6:.8))}});if(s>=RUE)d.pa=1;if(s>=RUE+.22)d.est=2}
// el que cae después, derecho y con dos botes
function cae(d,c){const s=c.T-d.cae,p=ent(s,0,430);d.X=lerp(d.E[0]+U*3.2,d.E[0],fuera(p));d.Y=d.E[1];d.alt=rebote(p)*U*13;d.O=orienta(d,Math.pow(1-p,1.6)*d.vu);d.oc=s<0;[[.42,.9],[.74,.45],[.94,.2]].forEach(([x,f],j)=>{if(p>=x&&!d.go[j]){d.go[j]={x:d.X,y:d.Y+d.r*.7,t:c.T,f};DSON.pega('borde',d,f*.7)}});if(p>=1){d.est=2;d.pa=1;d.listo=1}}
const polvoT=(x,y,k,p,f,sem)=>{if(p<=0||p>=1)return;g.save();for(let i=0;i<12;i++){const a=Math.PI*(1.02+i*.088),n=((i*37+sem*13)%10)/10,d=k*(.7+f*2.1*fuera(p))*(.75+n*.6);g.globalAlpha=.42*f*(1-p)*(.6+n*.4);g.fillStyle=i%2?'#cbb98f':'#9d8b66';g.beginPath();g.ellipse(x+Math.cos(a)*d*1.45,y+Math.sin(a)*d*.4-p*k*.5,k*(.4+n*.3)*(.7+p),k*(.24+n*.16)*(.7+p),0,0,7);g.fill()}
 // astillas de las tablas
 g.lineCap='round';g.strokeStyle='#d8b27a';for(let i=0;i<7;i++){const a=-Math.PI*(.1+i*.13)+((sem*7+i*3)%5)/22,d=k*(.6+3*fuera(p))*(.7+((i*31+sem)%7)/12),y2=y+Math.sin(a)*d*.8+p*p*k*2.2;g.globalAlpha=.85*f*(1-p);g.lineWidth=k*.1;g.beginPath();g.moveTo(x+Math.cos(a)*d,y2);g.lineTo(x+Math.cos(a)*(d+k*.36),y2+Math.sin(a)*k*.3);g.stroke()}g.restore()};
const sombraT=(x,y,r,a)=>{g.save();g.translate(x,y);g.scale(1,.4);const q=g.createRadialGradient(0,0,r*.25,0,0,r*1.2);q.addColorStop(0,`rgba(0,0,0,${a})`);q.addColorStop(.6,`rgba(0,0,0,${a*.72})`);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.beginPath();g.arc(0,0,r*1.2,0,7);g.fill();g.restore()};
// el rótulo de quién tira y qué necesita: en un renglón si cabe, y si no en dos
function placaT(o,x,y,a){if(a<=0||!o.tit)return;const t1=linea(o.tit),t2=linea(o.sub||'');let z=U*1.7,w1=mideT(t1,z),w2=t2?mideT(t2,z):0,dos=w1+w2+U*3.6>Math.min(W-U*3,U*50),w=dos?Math.max(w1,w2)+U*2.4:w1+(t2?w2+U*1.4:0)+U*2.2;if(w>W-U*3){z*=(W-U*3)/w;w1=mideT(t1,z);w2=mideT(t2,z);w=W-U*3}const h=dos?z*2.6+U*.7:U*2.6;x=topa(x,w/2+U*.8,W-w/2-U*.8);g.save();g.globalAlpha=a;g.fillStyle='#14110bdd';g.strokeStyle='#81755A';g.lineWidth=U*.12;g.beginPath();g.roundRect(x-w/2,y-h/2,w,h,U*.45);g.fill();g.stroke();
 if(dos){letra(t1,x,y-z*.62,z,CREMA);letra(t2,x,y+z*.66,z,'#ffd36a')}else{letra(t1,x-w/2+U*1.1,y+U*.06,z,CREMA,{al:'left'});if(t2)letra(t2,x+w/2-U*1.1,y+U*.06,z,'#ffd36a',{al:'right'})}g.restore()}
const tachaT=(d,q)=>{g.save();g.lineCap='round';for(const [lw,co] of [[U*.95,TINTA],[U*.52,'#c4362a']]){g.lineWidth=lw;g.strokeStyle=co;g.beginPath();g.moveTo(d.X-d.r*.85,d.Y-d.r*.7);g.lineTo(d.X-d.r*.85+d.r*1.7*q,d.Y-d.r*.7+d.r*1.4*q);g.stroke()}g.restore()};
const apagaT=(d,q)=>{g.save();g.globalCompositeOperation='source-atop';g.fillStyle=`rgba(40,37,32,${.66*q})`;g.beginPath();g.arc(d.X,d.Y,d.r*1.12,0,7);g.fill();g.restore()};
function selloT(o,x,y,q){const c=o.clase,se=linea(o.sello),s=1+.9*(1-fuera(q)),z=U*(c==='cri'?3.2:2.8);x=topa(x,U*(2.6+se.length*.7),W-U*(2.6+se.length*.7));g.save();g.globalAlpha=Math.min(1,q*2);g.translate(x,y);g.scale(s,s);if(c==='si'||c==='cri'){estrella(0,0,U*(1.7+se.length*.6)*(c==='cri'?1.12:1),U*(c==='cri'?3.4:2.95),c==='cri'?15:12,.2,3);g.lineJoin='round';g.fillStyle=c==='cri'?'#c4210f':'#a3271b';g.fill();g.lineWidth=U*.36;g.strokeStyle=TINTA;g.stroke()}letra(se,0,0,z,{cri:'#ffd23e',si:'#ffe9a0',no:'#e8e1cd',pif:'#ff7a5c'}[c]||'#ffe9a0',{r:-.05});g.restore()}
function cuadro(){const c=CA;if(!c)return;if(!cv.isConnected)return corta();if(W!==innerWidth||H!==innerHeight){mide();U=Math.min(W/66.7,H/37.5)}const ya=performance.now(),dt=Math.min(50,Math.max(0,ya-c.ult))*vel;c.ult=ya;c.T+=dt;const T=c.T,o=c.o,s=c.s,TD=c.D;
 g.setTransform(R,0,0,R,0,0);g.clearRect(0,0,W,H);
 // ---- qué toca
 if(c.f==='mano'){const k=1-Math.exp(-dt*.03);c.ox+=(c.mx-c.ox)*k;c.oy+=(c.my-c.oy)*k;c.L.forEach((d,i)=>{const e=ent(T-c.t0,i*Math.min(26,160/c.L.length),230+i*Math.min(26,160/c.L.length)),b=1+2.9*Math.pow(e-1,3)+1.9*Math.pow(e-1,2);d.X=d.H[0]+c.ox;d.Y=d.H[1]+(1-Math.min(1,b))*U*9+c.oy+(ag?0:Math.sin(T*.0032+i)*U*.16);d.alt=ag?U*.7:0;d.ra=1.13*(.9+.1*Math.min(1,b));if(!ag)d.O=mul(giro([.3,1,.1],Math.sin(T*.0011+i*1.3)*.0022*dt/16),d.O)})}
 TD.forEach(d=>{if(d.est===1)rueda(d,c);else if(d.est===3)cae(d,c);else if(d.tm!=null){const q=fuera(ent(T,d.tm,d.tm+240));d.X=lerp(d.de[0],d.E[0],q);d.Y=lerp(d.de[1],d.E[1],q);d.r=lerp(d.de[2],d.r1,q);if(q>=1)d.tm=null}if(d.est!==0)d.ra=lerp(1.13,.97,ent(d.Y,H*.86,H*.36))*(1+d.alt/U*.02)*(d.est===2||d.pa?1:1)});
 if(c.f==='rueda'&&c.L.every(d=>d.pa)){const w=s||o;c.f='res';if(s)c.tC=T;else c.tF=T;c.L.forEach(d=>d.listo=1);if(w.clase)DSON.sale(w.clase);if(w.fin)w.fin();if(!s&&(o.clase==='cri'||o.clase==='pif')){const d=c.dA[o.usa||0];d.col=o.clase==='cri'?'oro':'negro'}if(!s&&o.dos)c.dA.forEach((d,i)=>{if(d.d===20&&i!==(o.usa||0)){d.no=T;d.listo=0;d.col='gris'}});if(!s&&c.dA.length&&c.dB.length&&(!o.sigue||o.clase==='pif'))c.dB.forEach(d=>d.no=T+230);if(!s&&!c.dA.length)c.tS=T+60}
 else if(c.f==='res'){const w=s||o,e=T-(s?c.tC:c.tF),fu=w.clase==='cri'||w.clase==='pif';if(s&&s.acaba?0:s?e>(c.prisa?120:820):o.sigue?e>(o.clase==='si'?40:c.prisa?120:680):0){c.f='espera';c.tE=T;c.prisa=0;c.s=null;listo()}else if(s?s.acaba&&e>(c.prisa?90:900):!o.sigue&&e>(c.prisa?90:c.dB.length&&c.dA.length?820:fu?1150:760)){c.f='va';c.tV=T}}
 else if(c.f==='suma'&&T>c.tS+(c.prisa?90:c.dB.length>1?1060:770)){c.f='va';c.tV=T}
 else if(c.f==='espera'&&T-c.tE>6000){c.f='va';c.tV=T}   // no debería: por si algo se corta entre pegar y el daño
 if(c.f==='va'){const q=ent(T,c.tV,c.tV+180);cv.style.opacity=1-q;if(cv.parentNode)cv.parentNode.classList.remove('tirando');if(q>=1)return corta()}
 // ---- se pinta
 const w=s||o,pl=w.z||o.z,en=c.f==='mano'?ent(T-c.t0,60,220):c.f==='rueda'?1-ent(T,c.t1+120,c.t1+330):0; if(!s)placaT(o,pl.x,o.tenso?U*11:o.nos?pl.y-pl.h/2-U*1.9:pl.y+pl.h/2+U*1.9,en);
 TD.forEach(d=>d.go.forEach((q,j)=>q&&polvoT(q.x,q.y,U*(d.r>U*3?1.5:1.15),ent(T,q.t,q.t+380),q.f,d.i*3+j)));
 const V=TD.filter(d=>!d.oc).sort((a,b)=>(a.est===0)-(b.est===0)||a.Y-b.Y);V.forEach(d=>{const h=d.alt/U;sombraT(d.X+U*(.5+h*.32),d.Y+d.r*d.ra*.72+h*U*.1,d.r*d.ra*(1.02-Math.min(.35,h*.045)),.62-Math.min(.36,h*.05))});
 V.forEach(d=>{const s2=d.est===1?(T-d.t1)/1000:9;if(s2>0&&s2<.9){const x=d.X,y=d.Y-d.alt,p=d.pv||[x,y],vx=(x-p[0])/Math.max(1,dt)*33,vy=(y-p[1])/Math.max(1,dt)*33,v=Math.hypot(vx,vy);if(v>U*.5)for(const k of [1.25,.7]){const X=x-vx*k,Y=y-vy*k,q=g.createRadialGradient(X,Y,d.r*.2,X,Y,d.r*1.05),co=d.d===20?'170,40,30':'84,102,128',a=Math.min(.4,v/U*.1);q.addColorStop(0,`rgba(${co},${a})`);q.addColorStop(1,`rgba(${co},0)`);g.fillStyle=q;g.beginPath();g.arc(X,Y,d.r*1.05,0,7);g.fill()}}d.pv=[d.X,d.Y-d.alt];
  const us=d.gr==='A'&&d.i===(o.usa||0)&&c.tF!=null,po=us?ent(T,c.tF,c.tF+170):0;if(us&&(o.clase==='cri'||o.clase==='pif'))chispas(d.X,d.Y,d.r,ent(T,c.tF,c.tF+700),o.clase);dado(d,d.X,d.Y-d.alt,d.r*d.ra*(1+.9*po*(1-po)),d.O);if(d.no!=null&&T>d.no){const q=fuera(ent(T,d.no,d.no+190));if(d.col!=='gris')apagaT(d,q);tachaT(d,q)}});
 if(c.tF!=null&&o.sello){const q=ent(T,c.tF,c.tF+150),z=o.z;selloT(o,o.nos||o.tenso?c.A.x:z.x,o.tenso?c.A.y-c.A.r-U*3.4:o.nos?c.A.y-c.A.r-U*2.4:Math.max(U*4.4,z.y-z.h/2+U*.4),q)}
 if(c.tF!=null&&c.A&&c.A.R0.length){const q=ent(T,c.tF,c.tF+150),f=c.quitaA!=null?1-ent(T,c.quitaA,c.quitaA+160):1;if(f>0){g.save();g.globalAlpha=q*f;pintaR(c.A.R0,c.A.tx,c.A.ty,CREMA,'#ffe9c8',1+.9*(1-fuera(q)));g.restore()}}
 if(c.tC!=null&&c.C){const q=ent(T,c.tC,c.tC+150);g.save();g.globalAlpha=q;pintaR(c.C.R0,c.C.x,c.C.y+c.C.r+U*1.35,ORO,'#ffe9c8',1+.9*(1-fuera(q)));g.restore()}
 if(c.tS!=null&&T>c.tS&&c.B){const q=ent(T,c.tS,c.tS+150);g.save();g.globalAlpha=q;pintaR(c.B.R0,c.B.tx,c.B.ty,c.colS||o.col||ORO,'#ffe9c8',1+.9*(1-fuera(q)));g.restore()}
 if(s)placaT(s,W/2,H*.645,en);
 if(c.f==='mano'&&!c.toco){const q=ent(T-c.t0,900,1200);if(q>0){g.save();g.globalAlpha=q*(.72+.28*Math.sin(T*.005));letra(linea(c.L.length>1?tD('Tócalos o aviéntalos'):tD('Tócalo o aviéntalo')),W/2,H-U*.95,U*1.3,'#efe6cb');g.restore()}}
 g.globalAlpha=1;requestAnimationFrame(cuadro)}
// el dedo o el mouse: agarras los dados de donde sea, los agitas y al soltar salen; un toque también los tira
cv.addEventListener('pointerdown',e=>{const c=CA;if(!c){salta++;e.stopPropagation();return}e.preventDefault();e.stopPropagation();if(e.button>0)return;if(c.f==='mano'){if(ag||c.T-c.t0<60)return;ag={id:e.pointerId,x0:e.clientX,y0:e.clientY,px:e.clientX,py:e.clientY,t0:performance.now(),ac:0,so:0,H:[[e.clientX,e.clientY,e.timeStamp]]};c.toco=1;try{cv.setPointerCapture(e.pointerId)}catch(_){}}else if(c.f==='res'||c.f==='suma')c.prisa=1});
cv.addEventListener('pointermove',e=>{const c=CA,a=ag;if(!c||!a||e.pointerId!==a.id||c.f!=='mano')return;e.preventDefault();const dx=e.clientX-a.px,dy=e.clientY-a.py,l=Math.hypot(dx,dy),t=performance.now();if(l>.5)c.L.forEach((d,i)=>{d.O=mul(giro([dy+i*.3,dx+i*.2,l*.15],l/d.r*.8),d.O)});a.ac+=l;if(a.ac>U*2.6&&t-a.so>60){a.ac=0;a.so=t;DSON.mano(c.L[Math.floor(Math.random()*c.L.length)],Math.min(1,.3+l/(U*5)))}
 a.px=e.clientX;a.py=e.clientY;c.mx=a.px-a.x0;c.my=a.py-a.y0;a.H.push([a.px,a.py,e.timeStamp]);while(a.H.length>2&&e.timeStamp-a.H[0][2]>110)a.H.shift()});
cv.addEventListener('pointerup',e=>{const c=CA,a=ag;if(!c||!a||e.pointerId!==a.id||c.f!=='mano')return;const q=a.H[0],n=a.H[a.H.length-1],s=Math.max(16,n[2]-q[2])/1000;let vx=(n[0]-q[0])/s,vy=(n[1]-q[1])/s;if(Math.hypot(a.px-a.x0,a.py-a.y0)<U*1.2||e.timeStamp-n[2]>220){vx=(Math.random()-.5)*U*50;vy=-U*80}avienta(vx,vy)});
cv.addEventListener('pointercancel',()=>{ag=null;if(CA){CA.mx=CA.my=0}});
const api={cv,mide,mesa,remata,corta,get ME(){return CA},get espera(){return !!(CA&&CA.f==='espera')},dado,nuevo,orienta,escena,escDanos,ctx:g,set vel(v){vel=v},get vel(){return vel},
 d20:o=>{o.usa=o.usa||0;mide();return corre(DURA(o),escena(o),FIN+140)},
 descarga:L=>{mide();return corre(FIN+L.length*70+980,escDescarga(L),FIN+L.length*70+260)},
 dados:(L,o)=>{mide();return corre((o&&o.dura)||1250,escDanos(L,o||{x:W/2,y:H/2}),780)}};
// las texturas de todos los dados se pintan de a poco al abrir, para que la primera tirada no se trabe
// un d20 sin número, para las fichas de iniciativa
api.ficha=()=>{const c=document.createElement('canvas'),z=132,d=nuevo(20,null);c.width=c.height=z;const k=g.getTransform(),W0=cv.width,H0=cv.height;d.listo=1;cv.width=cv.height=z;g.setTransform(1,0,0,1,0,0);dado(d,z/2,z/2,z*.46,orienta(d,0));c.getContext('2d').drawImage(cv,0,0);cv.width=W0;cv.height=H0;g.setTransform(k);return c.toDataURL()};
api.prepara=()=>{const L=[20,'oro','negro','gris',12,10,8,6,4].map(k=>nuevo(+k||20,1,+k?null:k));let i=0,j=0;const paso=()=>{const t=performance.now();while(i<L.length&&performance.now()-t<7){const d=L[i],s=sol(d.d);DPIEL.cara({d:d.d,col:d.col,cara:0,v:j+1,nums:{}},0,s,0);DPIEL.cara({d:d.d,col:d.col,cara:0,v:j+1,nums:{}},0,s,1);if(++j>=s.C.length){j=0;i++}}if(i<L.length)setTimeout(paso,30)};if(!api.ya){api.ya=1;document.fonts.load('40px cBang','20').then(()=>setTimeout(paso,60),()=>{})}};

return api})();
