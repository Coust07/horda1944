// Beta 2: simula peleas de la campaña con el motor de baraja (bot sencillo).  Uso: node pruebas/b2_sim.js [partidas]
const M=require('../b2/motor.js');
const N=+process.argv[2]||1000;
function valorBlanco(G,id){if(id==='jefe')return 50;const z=M.buscar(G,id).u;return M.atqZ(G,z)*3+(z.llama?6:0)+(z.dist?4:0)-z.v*0.3}

function botTurno(G){let guard=0;
 while(!G.fin&&G.turno==='yo'&&guard++<60){
  // 1. bajar soldados (los más caros primero), cada uno en su puesto
  let hizo=false;
  const ord=G.mano.map((c,j)=>({c,j})).filter(o=>M.SOLD[o.c.k]&&M.puedeJugar(G,o.j)).sort((a,b)=>M.costo(G,b.c.k)-M.costo(G,a.c.k));
  if(ord.length){const {c,j}=ord[0],d=M.SOLD[c.k];const h=M.huecosPara(G,c.k);
   const pref=d.fr||d.prov?[1,0,2,3,4]:(d.dist||d.punt)?[3,4,1,0,2]:[1,0,2,3,4];const i=pref.find(x=>h.includes(x));
   if(i!==undefined){M.jugar(G,j,i);continue}}
  // 2. cartas útiles
  for(let j=0;j<G.mano.length&&!hizo;j++){const k=G.mano[j].k;if(M.SOLD[k]||!M.puedeJugar(G,j))continue;
   const b=M.blancosCarta(G,k);let obj=null;
   if(b){if(!b.length)continue;
    const o=M.objDe(G,k);
    if(o==='s'||o==='sf'){if(k==='camilla'){const w=b.map(id=>M.buscar(G,id).u).find(u=>u.v<=u.max/3&&!u.pancho);if(!w)continue;obj=w.id}else obj=b.map(id=>M.buscar(G,id).u).sort((x,y)=>y.a-x.a)[0].id}
    else if(o==='a'){const w=b.map(id=>M.buscar(G,id).u).sort((x,y)=>(y.max-y.v)-(x.max-x.v))[0];if(w.max-w.v<4)continue;obj=w.id}
    else obj=b.sort((x,y)=>valorBlanco(G,y)-valorBlanco(G,x))[0];
    if(k==='granada'||k==='molotov'||k==='supresion'||k==='reguero'){const fr=G.ene.slice(0,3).filter(z=>z).length,at=G.ene.slice(3).filter(z=>z).length;if(Math.max(fr,at)<2)continue;obj=(fr>=at?G.ene.slice(0,3):G.ene.slice(3)).find(z=>z).id}
    if(k==='aliento'&&!b.length)continue}
   else{if(k==='metralla'&&G.ene.filter(z=>z).length<3)continue;if(k==='firmes'&&!G.yo.slice(0,3).some(u=>u))continue;if(k==='bolsa'&&M.tiene(G,'granadero')&&!M.hayFrente(G.ene))continue;if(k==='bolsa'&&!M.tiene(G,'granadero')&&G.mano.length>6)continue;if(k==='cinta'&&!M.tiene(G,'ametrallador')&&!M.hayFrente(G.ene))continue;if(k==='combustible'&&M.tiene(G,'lanzallamas')&&!G.yo.some((u,i)=>u&&u.fam==='lanzallamas'&&M.puedeAtacar(G,i)))continue}
   if(M.jugar(G,j,obj))hizo=true}
  if(hizo)continue;
  // 3. ataques: primero matar, luego al jefe, luego al más peligroso
  for(let i=0;i<5&&!hizo;i++){const b=M.blancosDe(G,i);if(!b.length)continue;const u=G.yo[i],n=M.atq(u);
   const mata=b.filter(id=>id!=='jefe'&&M.buscar(G,id).u.v<=n-(M.buscar(G,id).u.bl||0)).sort((x,y)=>valorBlanco(G,y)-valorBlanco(G,x));
   const t=b.includes('jefe')?'jefe':mata[0]||b.sort((x,y)=>valorBlanco(G,y)-valorBlanco(G,x))[0];
   M.atacar(G,i,t);hizo=true}
  if(hizo)continue;
  const p=M.blancosPoder(G);if(p.length){M.poder(G,p.includes('jefe')?'jefe':p.sort((x,y)=>valorBlanco(G,y)-valorBlanco(G,x))[0]);continue}
  break}
 if(!G.fin)M.finTurno(G)}


const FAMS=M.FAMS,RGS='EDCBAS';
function pelo(s){const f=FAMS.slice();for(let i=f.length-1;i>0;i--){const j=(s*31+i*17)%(i+1);[f[i],f[j]]=[f[j],f[i]]}return f.slice(0,5).map((fam,i)=>({id:'x'+s+'_'+i,fam,n:'Sold'+i,rg:RGS[(s+i)%4+1],img:'',frac:1}))}
const NOD={rezagado:1,caminante:1,perro:1,corredor:1,portador:1,enfermera:1,soldado:1,tanquista:1,gaseado:1,corneta:1,artillero:1};
function hordaNodo(s,n){const L=[],ks=Object.keys(NOD);for(let i=0;i<n;i++)L.push(ks[(s*13+i*7)%ks.length]);['aullido','fosa','gas'].forEach(t=>L.push(t));return L}
function corre(tipo){let gan=0,r=[],vida=[];
 for(let s=1;s<=N;s++){const nz=tipo==='jefe'?0:tipo==='elite'?12:9;const hz=hordaNodo(s,nz);
  const cfg={sold:pelo(s),heroe:{n:'Sánchez',img:'',v:30,max:30},modo:tipo==='jefe'?'jefe':'horda',hambre:tipo==='jefe'?0:(tipo==='elite'?2:1),manoX:tipo==='jefe'?0:1,mammon:tipo==='jefe',golpe:tipo==='jefe',presion:tipo==='jefe',
   lider:tipo==='jefe'?{n:'Mammon',img:'',v:40}:{n:'La horda',img:'',v:nz},horda:tipo==='jefe'?null:hz};
  const G=M.nueva(s*7919,cfg);G.sinEv=true;let g=0;while(!G.fin&&g++<60)botTurno(G);
  if(G.fin==='victoria'){gan++;vida.push(G.heroe.v)}r.push(G.r);
  if(s===1){const R=M.resultado(G);console.log('  ejemplo',JSON.stringify(R).slice(0,300))}}
 r.sort((a,b)=>a-b);console.log(tipo,'gana',(gan/N*100).toFixed(1)+'%','rondas mediana',r[N>>1],'p90',r[N*.9|0],'vida al ganar',(vida.reduce((a,b)=>a+b,0)/Math.max(1,vida.length)).toFixed(1))}
['combate','elite','jefe'].forEach(corre);
