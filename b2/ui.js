// No Man's Door 1944 · Versión Baraja — PANTALLA. Lee el motor (motor.js) y anima lo que pasa, evento por evento.
(function(){
'use strict';
const M=window.Motor,$=s=>document.querySelector(s),esp=ms=>new Promise(r=>setTimeout(r,rapido?ms*.35:ms));
let G=null,sel=null,ocupado=false,rapido=false,vista=null;

// ---------- sonido ----------
const SND={},vol={sfx:.7,mus:.35};let musica=null;
const PH=(()=>{try{return parent!==window&&parent.HORDA?parent.HORDA:null}catch(e){return null}})();
const SON_ALIAS={'arma-bengala-1':'arma-bengala'};
function son(k,v){if(!k)return;k=SON_ALIAS[k]||k;try{if(PH&&PH.sfx){PH.sfx(k);return}let a=SND[k];if(!a){a=SND[k]=new Audio('../sfx/'+k+'.mp3');a.preload='auto'}const b=a.cloneNode();b.volume=(v||1)*vol.sfx;b.play().catch(()=>{})}catch(e){}}
function tocaMusica(k){try{if(PH&&PH.sonarMus){PH.sonarMus(k);return}if(musica)musica.pause();musica=new Audio('../mus/m-'+k+'.mp3');musica.loop=true;musica.volume=vol.mus;musica.play().catch(()=>{})}catch(e){}}

// ---------- dibujar ----------
const img=n=>!n?'none':/[\/.]/.test(n)?(/^\.\.\/z-/.test(n)?`url(${n}),url(../e-horda.jpg)`:`url(${n})`):/^(r-|mesa)/.test(n)?`url(img/${n}.jpg)`:`url(../${n}.jpg)`;
function tagsU(u,def){const a=u.lado==='ene'?M.atqZ(vista,u):M.atq(u);const ac=a>def.a?'mejor':a<def.a?'menos':'';const vc=u.v<u.max?'herido':u.max>def.v?'mejor':'';
 return `<div class="tag a ${ac}">${a}</div><div class="tag v ${vc}">${u.v}</div>`}
function icos(u){const r=[];const bl=(u.bl||0)+(u.tmpBl||0);if(bl)r.push(`<span class="bl">⛨ ${bl}</span>`);if(u.oculto)r.push('<span>OCULTO</span>');
 if(u.marcado)r.push('<span class="mk">◎ +3</span>');if(u.arde)r.push(`<span class="ar">ARDE ${u.arde}</span>`);if(u.alambre)r.push('<span>ALAMBRE</span>');if(u.prov)r.push('<span class="pv">PROVOCA</span>');if(u.supr&&u.lado==='ene')r.push(`<span class="mk">-${u.supr} ATQ</span>`);if(u.area&&!u.pancho)r.push('<span>FILA</span>');if(u.morfina)r.push('<span>MORFINA</span>');
 if(u.lado!=='ene'&&u.nuevo&&!u.carga)r.push('<span class="zz">RECIÉN LLEGADO</span>');if(u.lado!=='ene'&&u.fr&&!u.pancho)r.push('<span>FRENTE</span>');
 if(u.lado==='ene'&&u.nuevo&&!u.carga)r.push('<span class="zz">ACABA DE SALIR</span>');return r.length?`<div class="ico">${r.join('')}</div>`:''}
function unidadHTML(u,lado,i){u.lado=lado;const def=lado==='yo'?(M.SOLD[u.k]||{a:u.a,v:u.max}):M.ZOMB[u.k];
 const listo=lado==='yo'&&G===vista&&M.puedeAtacar(G,i);
 return `<div class="unidad ${lado==='ene'?'z':''} ${listo?'listo':''} ${u.nuevo&&lado==='yo'&&!u.carga?'nuevo':''} ${u.oculto?'oculto':''} ${u.pancho?'pancho':''}" data-id="${u.id}" style="background-image:${img(u.img)}">
  <div class="nb">${u.n}${lado==='yo'?`<span class="cl">${u.cl}</span>`:''}</div>${icos(u)}${tagsU(u,def)}</div>`}
function filaHTML(lado,idx,etq){return idx.map(i=>{const u=vista[lado][i];return `<div class="puesto" data-lado="${lado}" data-i="${i}">${u?unidadHTML(u,lado,i):''}</div>`}).join('')+(etq?`<div class="etq">${etq}</div>`:'')}
function cartaHTML(k,o){o=o||{};const s=M.SOLD[k],c=M.CARTAS[k],t=M.TRUCOS[k],z=M.ZOMB[k]||t;const d=s||c||z;const fam=z?'horda':d.fam;
 const cst=z?d.m:M.costo(vista,k),barato=!z&&!s&&cst<d.m;
 const sin=c&&c.fam!=='heroe'&&M.tiene(vista,c.fam);
 const fm=s?`${s.cl}${s.rec||s.ficha?'':' · veterano'}`:t?(t.sec?'Trampa de la horda':'Truco de la horda'):z?'Zombi':`${M.FAM_NOM[c.fam]} · ${c.fam==='heroe'?'Orden':'Familia'}`;
 return `<div class="carta f-${fam} ${s?'sold':''} ${z&&!t?'sold':''} ${sin&&!o.info?'sinergia':''} ${o.cl||''}" ${o.j!==undefined?`data-j="${o.j}"`:''}>
  <div class="im" style="background-image:${img(d.img)}"></div><div class="cst ${barato?'barato':''}">${cst}</div>
  <div class="cn">${d.n}</div><div class="fm">${fm}</div><div class="tx">${d.x||'<i>Sin habilidad.</i>'}</div>
  ${(s||z)&&!t?`<div class="tag a">${d.a}</div><div class="tag v">${d.v}</div>`:''}</div>`}

function pintar(S){vista=S||G;const V=vista;
 $('#ea').innerHTML=filaHTML('ene',[3,4],'atrás');$('#ef').innerHTML=filaHTML('ene',[0,1,2],'frente');
 $('#yf').innerHTML=filaHTML('yo',[0,1,2],'frente');$('#ya').innerHTML=filaHTML('yo',[3,4],'atrás');
 const J=V.jefe,H=V.heroe;
 $('#jefe').style.backgroundImage=img(J.img);
 $('#jefe').innerHTML=`<div class="nom">${J.n.replace(/, /,'<br><small style="font-size:.7em;opacity:.8">')}${/, /.test(J.n)?'</small>':''}</div>${V.secretos.length?`<div class="secr">${V.secretos.map(()=>'<i>?</i>').join('')}<span>trampa${V.secretos.length>1?'s':''}</span></div>`:''}<div class="sub">${J.sub||'Cada zombi que cae le quita 1'}</div><div class="vida"><div class="tag v ${J.v<J.max?'herido':''}">${J.v}</div></div>`;
 $('#heroe').style.backgroundImage=img(H.img);
 $('#heroe').innerHTML=`<div class="nom">${H.n}</div><div class="sub">${V.noche?'<b style="color:#ff9e8f">NOCHE: los de atrás no ven</b>':'Si cae, pierdes'}</div><div class="vida"><div class="tag v ${H.v<H.max?'herido':''}">${H.v}</div></div>`;
 const pb=$('#poder');const pList=G===V?M.blancosPoder(G):[];
 pb.style.backgroundImage=img(M.PODER.img);pb.innerHTML=`<div class="cst">${M.PODER.m}</div><div class="pn">GARAND</div>`;
 pb.className=(V.poder?'usado':pList.length?'listo':'')+(sel&&sel.t==='poder'?' sel':'');
 // mando
 let g='';for(let i=0;i<10;i++)g+=`<div class="g ${i<V.mando?'on':i<V.mandoMax?'gast':''}"></div>`;
 $('#mando').innerHTML=`<div class="t">${V.mando}/${V.mandoMax}<small>MANDO</small></div>`+g;
 $('#horda').innerHTML=`<div>HORDA</div><b>${V.eMazo.length}</b> en la baraja<br>${V.eMano.length} en su mano<br>Hambre ${Math.min(10,V.r)}`;
 $('#mazo').innerHTML=`<b>${V.mazo.length}</b> cartas<br>en tu baraja<br>Ronda ${V.r}`;
 // mano
 $('#mano').innerHTML=V.mano.map((c,j)=>cartaHTML(c.k,{j,cl:(G===V&&M.puedeJugar(G,j)?'si':'no')+(sel&&sel.t==='carta'&&sel.j===j?' sel':'')})).join('');
 const n=V.mano.length;$('#mano').querySelectorAll('.carta').forEach((e,j)=>{const ang=(j-(n-1)/2)*3.2;if(!e.classList.contains('sel'))e.style.transform=`rotate(${ang}deg) translateY(${Math.abs(j-(n-1)/2)*0.9}vh)`});
 const fin=$('#fin');fin.disabled=G!==V||G.turno!=='yo'||!!G.fin;
 const nada=G===V&&G.turno==='yo'&&!G.fin&&!G.mano.some((c,j)=>M.puedeJugar(G,j))&&![0,1,2,3,4].some(i=>M.puedeAtacar(G,i))&&!M.blancosPoder(G).length;
 fin.classList.toggle('listo',nada);
 $('#ver').textContent=(CFG&&CFG.ver?CFG.ver+' · ':'')+'beta 2 · baraja '+M.VERSION;
 marcarBlancos()}

// ---------- selección ----------
function blancosSel(){if(!sel||!G||G.turno!=='yo')return{ids:[],huecos:[]};
 if(sel.t==='unidad')return{ids:M.blancosDe(G,sel.i),huecos:[]};
 if(sel.t==='poder')return{ids:M.blancosPoder(G),huecos:[]};
 const k=G.mano[sel.j]&&G.mano[sel.j].k;if(!k)return{ids:[],huecos:[]};
 if(M.SOLD[k])return{ids:[],huecos:M.huecosPara(G,k)};
 return{ids:M.blancosCarta(G,k)||[],huecos:[]}}
function marcarBlancos(){if(vista!==G)return;const b=blancosSel();
 document.querySelectorAll('.blanco').forEach(e=>e.classList.remove('blanco','amigo'));
 b.ids.forEach(id=>{const e=document.querySelector(`[data-id="${id}"]`);if(e){e.classList.add('blanco');const B=M.buscar(G,id);if(B&&(B.lado==='yo'||B.lado==='heroe'))e.classList.add('amigo')}});
 document.querySelectorAll('.puesto').forEach(p=>p.classList.toggle('hueco',p.dataset.lado==='yo'&&b.huecos.includes(+p.dataset.i)));
 if(sel&&sel.t==='unidad'){const e=document.querySelector(`[data-id="${G.yo[sel.i]&&G.yo[sel.i].id}"]`);if(e)e.classList.add('sel')}
 const k=sel&&sel.t==='carta'&&G.mano[sel.j]&&G.mano[sel.j].k;
 $('#jugarBtn').classList.toggle('on',!!(k&&!M.SOLD[k]&&!M.objDe(G,k)&&M.puedeJugar(G,sel.j)))}
function info(html){const e=$('#info');if(!html){e.classList.remove('on');return}e.innerHTML=html;e.classList.add('on')}
function infoUnidad(id){const B=M.buscar(G,id);if(!B){info();return}const u=B.u;
 if(B.lado==='jefe'){info(`<div class="carta f-horda"><div class="im" style="background-image:${img(u.img)}"></div><div class="cn">${u.n}</div><div class="fm">${G.modo==='jefe'?'Jefe':'La horda'}</div><div class="tx">${u.x||'<b>Cada zombi que cae le quita 1:</b> la horda es su cuerpo.'}</div><div class="tag v">${u.v}</div></div>`);return}
 if(B.lado==='heroe'){info(`<div class="carta f-heroe"><div class="im" style="background-image:${img(u.img)}"></div><div class="cn">${u.n}</div><div class="fm">Tu líder</div><div class="tx">Si cae, pierdes. Mientras tengas a alguien en el frente, los zombis no lo alcanzan.<br><b>M1 Garand</b> (2): 2 de bala a un zombi.</div><div class="tag v">${u.v}</div></div>`);return}
 let h=cartaHTML(u.k,{info:1});
 if(u.pancho)h=h.replace(/<div class="cn">[^<]*<\/div>/,'<div class="cn">Pancho</div>').replace(/<div class="tx">[\s\S]*?<\/div>/,'<div class="tx">Mammon le robó el nombre. Ya no recuerda quién era: <b>sin habilidad</b>.</div>');
 const m=(u.mejoras||[]).slice();if(u.marcado)m.push('Marcado: el siguiente golpe que reciba hace +3');if(u.morfina)m.push('Morfina: la próxima vez que vaya a caer, queda en 1');if(u.tmpBl)m.push('¡Firmes!: Blindaje +'+u.tmpBl+' hasta tu próximo turno');if(u.tmpA)m.push('+'+u.tmpA+' de ataque este turno');
 if(B.lado==='yo'&&u.nuevo&&!u.carga)m.push('Recién llegado: ataca a partir de tu próximo turno');if(u.arde)m.push('Ardiendo: recibe 1 al empezar el turno de la horda');
 info(h+(m.length?`<div class="mej">${m.map(x=>`<div>${x}</div>`).join('')}</div>`:''))}

function limpiaSel(){sel=null;info();if(G)pintar()}
async function actua(f){if(ocupado)return;ocupado=true;sel=null;info();$('#jugarBtn').classList.remove('on');
 G.ev=[];f();await reproduce();ocupado=false;pintar();if(G.fin)finPartida()}

// ---------- toques ----------
document.addEventListener('click',e=>{if(!G||ocupado)return;
 if(e.target.closest('#jugarBtn')){const j=sel.j;actua(()=>M.jugar(G,j,null));return}
 if(e.target.closest('#fin')){if(!$('#fin').disabled)actua(()=>M.finTurno(G));return}
 const pod=e.target.closest('#poder');if(pod){if(G.turno!=='yo')return;
  if(sel&&sel.t==='poder'){limpiaSel();return}sel={t:'poder'};info(`<div class="carta f-heroe"><div class="im" style="background-image:${img(M.PODER.img)}"></div><div class="cst">2</div><div class="cn">M1 Garand</div><div class="fm">Poder de Sánchez</div><div class="tx">${M.PODER.x}</div></div>`);pintar();return}
 const ca=e.target.closest('#mano .carta');if(ca){const j=+ca.dataset.j;
  if(sel&&sel.t==='carta'&&sel.j===j){limpiaSel();return}
  sel={t:'carta',j};info(cartaHTML(G.mano[j].k,{info:1}));pintar();
  if(!M.puedeJugar(G,j)){const k=G.mano[j].k;banner(M.costo(G,k)>G.mando?'Te falta Mando':M.SOLD[k]?'No hay puesto libre':'No hay a quién',null,900)}
  return}
 const ue=e.target.closest('[data-id]');const pu=e.target.closest('.puesto');
 const b=blancosSel();
 // jugar soldado en un hueco
 if(pu&&sel&&sel.t==='carta'&&b.huecos.includes(+pu.dataset.i)&&pu.dataset.lado==='yo'&&!ue){const j=sel.j,i=+pu.dataset.i;actua(()=>M.jugar(G,j,i));return}
 if(ue){const id=ue.dataset.id;
  if(sel&&b.ids.includes(id)){const s=sel;
   if(s.t==='unidad')actua(()=>M.atacar(G,s.i,id));else if(s.t==='poder')actua(()=>M.poder(G,id));else actua(()=>M.jugar(G,s.j,id));return}
  const B=M.buscar(G,id);
  if(B&&B.lado==='yo'&&M.puedeAtacar(G,B.i)){if(sel&&sel.t==='unidad'&&sel.i===B.i){limpiaSel();return}sel={t:'unidad',i:B.i};infoUnidad(id);pintar();return}
  sel=null;pintar();infoUnidad(id);return}
 limpiaSel()});
document.addEventListener('keydown',e=>{if(e.key==='Escape')limpiaSel();if(e.key===' '&&G&&!ocupado&&!$('#fin').disabled){e.preventDefault();actua(()=>M.finTurno(G))}});

// ---------- animación de eventos ----------
function el(id){return document.querySelector(`[data-id="${id}"]`)}
function centro(e){const r=e.getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2,w:r.width,h:r.height}}
function flota(id,txt,cl){const e=el(id);if(!e)return;const c=centro(e);const f=document.createElement('div');f.className='flota '+(cl||'');f.textContent=txt;
 f.style.left=c.x+'px';f.style.top=c.y+'px';document.body.appendChild(f);setTimeout(()=>f.remove(),1000)}
function boom(x,y,s,cl){const b=document.createElement('div');b.className='boom '+(cl||'');b.style.left=x+'px';b.style.top=y+'px';b.style.width=b.style.height=s+'px';document.body.appendChild(b);setTimeout(()=>b.remove(),520)}
async function embiste(de,a){const e=el(de),t=el(a);if(!e||!t)return;const c1=centro(e),c2=centro(t);const dx=(c2.x-c1.x)*.55,dy=(c2.y-c1.y)*.55;
 e.style.zIndex=30;e.style.transition='transform .16s ease-in';e.style.transform=`translate(${dx}px,${dy}px) scale(1.08)`;await esp(170);
 e.style.transition='transform .22s ease-out';e.style.transform='';await esp(120);e.style.zIndex=''}
async function disparo(de,a){const e=el(de),t=el(a);if(!e||!t)return;const c1=centro(e),c2=centro(t);
 e.style.transition='transform .1s';e.style.transform='scale(1.06)';const ln=document.createElement('div');
 const L=Math.hypot(c2.x-c1.x,c2.y-c1.y),ang=Math.atan2(c2.y-c1.y,c2.x-c1.x);
 Object.assign(ln.style,{position:'absolute',left:c1.x+'px',top:c1.y+'px',width:L+'px',height:'.35vh',background:'linear-gradient(90deg,rgba(255,240,180,0),#fff2b0)',transformOrigin:'0 50%',transform:`rotate(${ang}rad) scaleX(0)`,transition:'transform .12s',zIndex:44,pointerEvents:'none'});
 document.body.appendChild(ln);requestAnimationFrame(()=>ln.style.transform=`rotate(${ang}rad) scaleX(1)`);await esp(140);ln.style.opacity=0;ln.style.transition='opacity .2s';setTimeout(()=>ln.remove(),250);e.style.transform=''}
function banner(t,cl,ms,sub){const b=$('#banner');b.className='on '+(cl||'');b.innerHTML=t+(sub?`<small>${sub}</small>`:'');clearTimeout(banner.t);banner.t=setTimeout(()=>b.className='',ms||1100)}

async function reproduce(){const L=G.ev;G.ev=[];
 for(const v of L){
  switch(v.t){
   case'muere':{const e=el(v.a);son(v.lado==='ene'?['z-muere-1','z-muere-2'][Math.random()*2|0]:'muere');if(e){e.classList.add('muere');await esp(480)}pintar(v.snap);break}
   case'ataque':pintar(v.snap);if(v.cura){flota(v.de,'✚','cura');await esp(250);break}son(v.son);
    if(v.son==='golpe')await embiste(v.de,v.a);else await disparo(v.de,v.a);break;
   case'zataque':pintar(v.snap);son(v.son,.8);await embiste(v.de,v.a);break;
   case'dano':pintar(v.snap);{const e=el(v.a);if(e){e.classList.remove('temblor');void e.offsetWidth;e.classList.add('temblor')}
    flota(v.a,'-'+v.n);if(v.a!=='heroe'&&v.a!=='jefe'&&v.a[0]==='z'&&Math.random()<.5)son(['z-grunido-1','z-grunido-2'][Math.random()*2|0],.5);await esp(330)}break;
   case'cura':pintar(v.snap);flota(v.a,'+'+v.n,'cura');await esp(330);break;
   case'bloquea':pintar(v.snap);flota(v.a,'BLOQUEA','bloq');son('sello',.6);await esp(300);break;
   case'mejora':pintar(v.snap);flota(v.a,v.txt,'txt');await esp(380);break;
   case'morfina':pintar(v.snap);flota(v.a,'¡MORFINA!','txt');await esp(400);break;
   case'explosion':{const fila=v.fila===0?'#ef':v.fila===1?'#ea':'#mesa';const e=$(fila);if(e){const c=centro(e);boom(c.x,c.y,c.w*(v.fila<0?.7:1.1));}
    son('arma-granada');const ids=v.ids||[];ids.forEach(id=>{const z=el(id);if(z){const c=centro(z);boom(c.x,c.y,c.w*1.4)}});await esp(260);break}
   case'baja':pintar(v.snap);son('sacar');{const e=el(v.a);if(e)e.classList.add('entra')}await esp(450);break;
   case'zbaja':pintar(v.snap);son(v.son||['z-grunido-1','z-grunido-2'][Math.random()*2|0],.7);{const e=el(v.a);if(e)e.classList.add('entra')}await esp(450);break;
   case'avanza':pintar(v.snap);{const e=el(v.a);if(e)e.classList.add('entra')}await esp(260);break;
   case'carta':pintar(v.snap);son(M.CARTAS[v.k].son||'voltear');banner(M.CARTAS[v.k].n,null,800);await esp(420);break;
   case'roba':pintar(v.snap);son('repartir',.5);{const cs=$('#mano').querySelectorAll('.carta');const e=cs[cs.length-1];if(e)e.classList.add('nueva')}await esp(260);break;
   case'quema':banner('Mano llena',null,900,M.nombre(v.k)+' se pierde');await esp(600);break;
   case'camilla':pintar(v.snap);son('paquete');await esp(350);break;
   case'mina':pintar(v.snap);banner('Mina enterrada',null,900);son('sacar');await esp(400);break;
   case'robo':pintar(v.snap);son('z-hurtador-aparece');banner('Mammon roba un nombre','rojo',1800,v.antes+' ya no recuerda quién es: ahora es «Pancho»');{const e=el(v.a);if(e){e.classList.add('temblor')}}await esp(1500);break;
   case'turno':pintar(v.snap);if(v.de==='ene'){banner('TURNO DE LA HORDA','rojo',900);await esp(800)}else{banner('TU TURNO',null,900);son('medalla',.5);await esp(500)}break;
   case'truco':pintar(v.snap);son(v.son||'voltear');info(cartaHTML(v.k,{info:1}));banner(M.TRUCOS[v.k].sec?'La horda pone una trampa':M.TRUCOS[v.k].n,'rojo',1300,M.TRUCOS[v.k].sec?'Boca abajo junto a Mammon':'');await esp(1300);info();break;
   case'secreto':pintar(v.snap);son('sello');info(cartaHTML(v.k,{info:1}));banner('¡Trampa!','rojo',1200,M.TRUCOS[v.k].n);await esp(1200);info();break;
   case'robada':pintar(v.snap);banner(G.jefe.n.split(',')[0]+' se lleva una carta','rojo',1300,M.nombre(v.k));await esp(900);break;
   case'alma':{const e=el(v.de),j=el('jefe');if(e&&j){const c1=centro(e),c2=centro(j);const a=document.createElement('div');a.className='alma';a.style.left=c1.x+'px';a.style.top=c1.y+'px';document.body.appendChild(a);
    requestAnimationFrame(()=>{a.style.transform=`translate(${c2.x-c1.x}px,${c2.y-c1.y}px) scale(.5)`;a.style.opacity=.2});setTimeout(()=>a.remove(),520)}await esp(380);break}
   case'rafaga':case'llamas':{const e=$(v.fila===0?'#ef':'#ea');if(e){const c=centro(e);boom(c.x,c.y,c.w*.9,v.t==='llamas'?'fuego':'')}(v.ids||[]).forEach(id=>{const z=el(id);if(z){const c=centro(z);boom(c.x,c.y,c.w*1.1,v.t==='llamas'?'fuego':'')}});await esp(220);break}
   case'fin':pintar(v.snap);break;
   default:pintar(v.snap)}
 }}

function finPartida(){const gana=G.fin==='victoria';let f=$('#final');if(!f){f=document.createElement('div');f.id='final';document.body.appendChild(f)}
 son(gana?(G.mammon?'z-hurtador-muere':'medalla'):'caer');const R=M.resultado(G),cay=R.sold.filter(o=>o.cayo).length;
 f.innerHTML=`<div class="tit ${gana?'gana':'pierde'}">${gana?(G.modo==='jefe'?G.jefe.n.split(',')[0].toUpperCase()+' CAYÓ':'LA HORDA SE ROMPIÓ'):G.heroe.n.split(' ').pop().toUpperCase()+' CAYÓ'}</div><p>${gana?`Ganaste en la ronda ${G.r}, con ${G.heroe.v} de vida.`:`La horda te tumbó en la ronda ${G.r}.`}${cay?`<br>${cay} soldado${cay>1?'s':''} de tu pelotón cayó: regresa herido.`:''}${G.jefe.robos?`<br>${G.jefe.n.split(',')[0]} robó ${G.jefe.robos} nombre${G.jefe.robos>1?'s':''}.`:''}</p><button id="otra">CONTINUAR</button>`;
 f.style.backgroundImage=`linear-gradient(rgba(13,12,10,.82),rgba(13,12,10,.95)),${img(gana?G.jefe.img:G.heroe.img)}`;f.classList.add('on');f.querySelector('#otra').onclick=()=>{f.classList.remove('on');const cb=alTerminar;alTerminar=null;if(cb)cb(R)}}

let alTerminar=null,CFG=null;
async function empieza(){G=M.nueva(Date.now(),CFG);sel=null;pintar(G.ev[0]?G.ev[0].snap:G);G.ev=[];son('barajar');banner(CFG.titulo||'PELEA','rojo',1600,CFG.subtitulo||'');await esp(600);pintar()}
// la campaña llama: B2.inicia(cfg, alTerminar(resultado))
window.B2={inicia(cfg,cb){CFG=cfg;alTerminar=cb;ocupado=false;const f=$('#final');if(f)f.classList.remove('on');$('#ver').textContent='';if(cfg.musica)tocaMusica(cfg.musica);empieza()},
 retirada(){if(ocupado||!G||G.fin)return;G.fin='retirada';const R=M.resultado(G);const cb=alTerminar;alTerminar=null;if(cb)cb(R)}};
// para las pruebas automáticas
window.__nmd={get G(){return G},get ocupado(){return ocupado},set rapido(v){rapido=v},empieza,pintar,finPartida};
})();
