// QME-Lab 0.1.0 • Robert Vergnes and OpenAI Codex • 2026-12-21T23:57:07Z
// Renderer only. No physics steps are tied to the screen refresh rate.
'use strict';
const $ = id => document.getElementById(id);
const form = $('settings'), controls = form.elements;
const tau = 2*Math.PI, deg = 360/tau;
const mint = '#78e4cf', gold = '#ffb27b', pale = '#b2cdd9';
let run, base, worker, busy = false, playing = false, last = 0, at = 0;
const write = (id,text) => { $(id).textContent = text; };
function message(text,warning=false) {
  write('status',text);
  $('status').classList.toggle('warn',warning);
}
function inputConfig() {
  const cfg = {...base};
  for (const k of Object.keys(base)) {
    const field = controls.namedItem(k);
    if (k !== 'version') cfg[k] = field.type==='checkbox' ? field.checked :
      field.type==='number' ? field.valueAsNumber : field.value;
  }
  return cfg;
}
function setInputs(cfg) {
  for (const k of Object.keys(base)) {
    if(k==='version') continue;
    const field = controls.namedItem(k);
    if (field.type==='checkbox') field.checked = cfg[k];
    else field.value = cfg[k];
  }
}
function changed() {
  message('Press Run to apply inputs. The display and exports still show the last completed run.');
}
form.addEventListener('input',e=>{if(e.target !== $('upload')) changed();});
$('reset').onclick = () => { setInputs(base); changed(); };
$('import').onclick = () => $('upload').click();
$('upload').onchange = async e => {
  const file = e.target.files[0];
  if (!file) return;
  e.target.value = '';
  try {
    if(file.size>8192) throw Error();
    const cfg = JSON.parse(await file.text());
    if(cfg.version!==base.version || Object.keys(cfg).length!==Object.keys(base).length ||
       !['gate','off','uniform'].includes(cfg.coupling)) throw Error();
    for (const k of Object.keys(base)) {
      if(typeof cfg[k]!==typeof base[k]) throw Error();
      if(typeof cfg[k]==='number') {
        const f=controls.namedItem(k);
        if(!Number.isFinite(cfg[k]) || cfg[k]<+f.min || cfg[k]>+f.max) throw Error();
      }
    }
    setInputs(cfg);
    changed();
  } catch { message('Choose a valid v0.1.0 config.json with duration up to 120 s.',true); }
};
function pending(value) {
  busy = value;
  $('inputs').disabled = value;
  $('cancel').hidden = !value;
}
function stop(text) {
  worker?.terminate();
  worker = null;
  pending(false);
  message(text+' Previous results retained.',true);
}
$('cancel').onclick = () => stop('Calculation cancelled.');
form.onsubmit = e => {
  e.preventDefault();
  if (busy || !base) return;
  const cfg = inputConfig();
  if(cfg.coupling==='gate' && cfg.initial_rad<=cfg.half_width_rad)
    return message('Set the release angle above the half-width.',true);
  if(cfg.coupling==='uniform' && cfg.duration_s>8)
    return message('Uniform drive is expensive. Choose up to 8 seconds or run locally.',true);
  pause();
  pending(true);
  message('Starting worker…');
  try {
    worker ??= new Worker('worker.js?v=0.1.0');
    worker.onerror = () => stop('Browser worker unavailable. Use the Python download.');
    worker.onmessage = ({data}) => {
      if (data.error) return stop(data.error+' Try the local Python download.');
      if (data.status) return message(data.status);
      pending(false);
      display(data.result,'Browser run');
      message('Run complete. The controls below the pendulum replay the result.');
      if (window.innerWidth<760) $('origin').scrollIntoView({block:'start'});
      if (!matchMedia('(prefers-reduced-motion: reduce)').matches) play();
    };
    worker.postMessage(cfg);
  } catch(err) { stop(err.message); }
};

function compare(previous, current) {
  if(!previous) return;
  const labels = {coupling:'Coupling',initial_rad:'Release (rad)',phase_deg:'Phase (°)',
    omega_sq_s2:'Gravity (s⁻²)',duration_s:'Duration (s)',damping_s:'Damping (s⁻¹)',
    drive_rad_s:'Drive (rad/s)',strength_rad_s2:'Strength (rad/s²)',
    half_width_rad:'Half-width (rad)',refined:'Refine solver'};
  const changes = Object.entries(labels).filter(([k])=>previous.config[k]!==current.config[k]);
  write('diff',changes.map(([k,label])=>label+' '+previous.config[k]+' → '+current.config[k])
    .join(' · ') || 'Identical inputs. Results can differ slightly across Python environments.');
  const tbody=$('comparison');
  tbody.replaceChildren();
  for(const [name, data] of [['Previous',previous],['Current',current]]){
    const row=tbody.insertRow(), s=data.summary;
    for(const text of [name, data.config.phase_deg+'°',
        s.last_turn_deg==null?'—':s.last_turn_deg.toFixed(3)+'°',
        s.last_ratio==null?'—':s.last_ratio.toFixed(5),
        s.work_per_I.toFixed(5), s.loss_per_I.toFixed(5)]) row.insertCell().textContent=text;
  }
  $('compare').hidden=false;
}
function display(result,origin) {
  compare(run,result);
  pause();
  run = result;
  const c=run.config, s=run.summary;
  write('origin',origin);
  write('mode',({gate:'Local field',off:'Drive off',uniform:'Uniform drive'})[c.coupling]+' · '+c.duration_s+' s');
  $('timeline').max = c.duration_s;
  for(const id of ['play','rewind','timeline']) $(id).disabled = false;
  $('results').hidden=false;
  write('case','Release '+c.initial_rad+' rad · phase '+c.phase_deg+'° · '+(c.refined?'refined':'standard')+' · SciPy '+s.scipy);
  write('peak',s.last_turn_deg==null?'—':s.last_turn_deg.toFixed(3)+'°');
  write('ratio',s.last_ratio==null?'—':s.last_ratio.toFixed(5));
  write('work',s.work_per_I.toFixed(5)+' s⁻²');
  write('loss',s.loss_per_I.toFixed(5)+' s⁻²');
  write('error',s.max_relative_residual.toExponential(2));
  $('error').classList.toggle('warn',!s.balance_pass);
  write('interpret',(s.balance_pass?'Energy balance within 10⁻⁶. ':'Energy balance failed. Refine before interpreting. ')+
    'The ratio counts nominal drive cycles between the last two positive-going centre crossings. A value near an integer alone cannot establish locking. Work and loss are per unit inertia.');
  write('passLabel','Completed field passages · '+s.completed_passages);
  const rows = $('passes');
  rows.replaceChildren();
  $('passLabel').parentElement.hidden = !s.completed_passages;
  let entry;
  for (const e of run.events) {
    if (e[0]==='entry') entry=e;
    if (e[0]!=='exit') continue;
    const tr=rows.insertRow();
    for(const text of [entry[1].toFixed(5),((e[1]-entry[1])*1000).toFixed(3),
        entry[8]>0?'Right':'Left',(entry[7]*deg).toFixed(2),(e[7]*deg).toFixed(2),e[9].toFixed(6)])
      tr.insertCell().textContent=text;
  }
  seek(0);
}

document.querySelectorAll('[data-save]').forEach(button => button.onclick=()=>{
  const key=button.dataset.save, csv=Array.isArray(run[key]);
  const content=csv ? [run[key==='trace'?'trace_fields':'event_fields'],...run[key]]
    .map(row=>row.join(',')).join('\n')+'\n' : JSON.stringify(run[key],null,2)+'\n';
  const link=document.createElement('a');
  link.href=URL.createObjectURL(new Blob([content],{type:csv?'text/csv':'application/json'}));
  link.download=key+(csv?'.csv':'.json');
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),3000);
});

function canvas(id) {
  const el=$(id), w=el.clientWidth, h=el.clientHeight;
  const d=Math.min(2,window.devicePixelRatio || 1);
  if(el.width!==Math.round(w*d) || el.height!==Math.round(h*d)) {
    el.width=Math.round(w*d); el.height=Math.round(h*d);
  }
  const ctx=el.getContext('2d');
  ctx.setTransform(d,0,0,d,0,0);
  ctx.clearRect(0,0,w,h);
  return [ctx,w,h];
}
function path(ctx,points,color,width=1) {
  ctx.beginPath();
  points.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));
  ctx.strokeStyle=color; ctx.lineWidth=width; ctx.stroke();
}
function disc(ctx,x,y,r,color) {
  ctx.beginPath(); ctx.arc(x,y,r,0,tau); ctx.fillStyle=color; ctx.fill();
}
function pendulum(theta) {
  const [ctx,w,h]=canvas('pendulum'), c=run.config;
  const length=Math.min(h-107,w/2-22);
  const top=(h-length-42)/2;
  ctx.translate(w/2,top);
  const point=(a,r)=>[r*Math.sin(a),r*Math.cos(a)];
  ctx.textAlign='center';ctx.font='11px monospace';
  const limit=w<430?54:75;
  for(let i=-limit;i<=limit;i+=3) {
    const a=i/deg, major=i%15===0;
    path(ctx,[point(a,length+2),point(a,length+(major?11:6))],major?'#8abcd0':'#46687c');
    if(major && i && (w>500 || Math.abs(i)<=45)){
      ctx.fillStyle=pale;
      ctx.fillText(i+'°',...point(a,length+25));
    }
  }
  for(const r of [.5,1]) {
    ctx.beginPath();ctx.arc(0,0,length*r,Math.PI/2-limit/deg,Math.PI/2+limit/deg);
    ctx.strokeStyle='#4b7487';ctx.stroke();
  }
  ctx.setLineDash([4,5]);
  path(ctx,[[0,0],[0,length]],'#7190a0');
  path(ctx,[[0,0],point(c.initial_rad,length)],'#ffb27b88');
  ctx.setLineDash([]);
  if(c.coupling==='gate' && c.strength_rad_s2) {
    const glow=Math.abs(theta)<c.half_width_rad;
    for(let i=1;i<=5;i++) {
      ctx.beginPath();ctx.ellipse(0,length+27,15+i*8,12+i*5,0,0,tau);
      ctx.strokeStyle=glow?mint:'#78e4cf66';ctx.stroke();
    }
    for(let i=-28;i<=28;i+=4){
      const g=ctx.createLinearGradient(i,0,i+4,0);
      g.addColorStop(0,'#8e401b');g.addColorStop(.55,'#ffb27b');g.addColorStop(1,'#ae512e');
      ctx.fillStyle=g;ctx.fillRect(i,length+19,4,16);
    }
  }
  ctx.save();
  ctx.rotate(-theta);
  const rod=ctx.createLinearGradient(-3,0,3,0);
  rod.addColorStop(0,'#66889c');rod.addColorStop(.48,'#ecffff');rod.addColorStop(1,'#567381');
  ctx.fillStyle=rod;ctx.fillRect(-3,0,6,length);
  const bob=ctx.createRadialGradient(-5,length-7,1,0,length,16);
  bob.addColorStop(0,'#fff6ca');bob.addColorStop(.45,gold);bob.addColorStop(.86,'#da663b');bob.addColorStop(1,'#773922');
  disc(ctx,0,length,16,bob);ctx.restore();
  path(ctx,[[-44,-10],[44,-10]],pale,2);
  disc(ctx,0,0,10,'#b3d3de');disc(ctx,0,0,7,'#102e40');disc(ctx,0,0,3,pale);
}
function plot() {
  if(!run) return;
  const [ctx,w,h]=canvas('plot'), m=$('view').selectedIndex;
  const values=run.trace, end=run.config.duration_s;
  const title=['°','rad/s','rad/s vs rad','E / I · s⁻²','work  /  loss · s⁻²','|θ| · °'][m];
  write('key',title);
  if(m===4){
    const loss=document.createElement('span');
    loss.style.color=mint;
    loss.textContent='loss';
    $('key').replaceChildren('work / ',loss,' · s⁻²');
  }
  const series=m===5?[run.events.filter(e=>e[0]==='turn').map(e=>[e[1],Math.abs(e[2])*deg])]:
    m===4?[4,5].map(k=>values.map(v=>[v[0],v[k]])):
    [values.map(v=>[v[m===2?1:0],m===0?v[1]*deg:v[m===3?3:2]])];
  const points=series.flat();
  let low=Infinity,high=-Infinity, xmax=m===2?0:end;
  for(const [x,y] of points){ low=Math.min(low,y);high=Math.max(high,y);if(m===2)xmax=Math.max(xmax,Math.abs(x)); }
  if(m===4){low=Math.min(0,low);high=Math.max(0,high);}
  if(m<3) { high=Math.max(Math.abs(low),Math.abs(high)); low=-high; }
  const pad=Math.max((high-low)*.08,.000001);
  low-=pad;high+=pad;
  const xmin=m===2?-xmax:0;
  const X=x=>58+(x-xmin)/(xmax-xmin)*(w-85), Y=y=>13+(high-y)/(high-low)*(h-43);
  ctx.font='11px monospace';ctx.textAlign='right';
  for(let i=0;i<5;i++){
    const v=low+(high-low)*i/4;
    path(ctx,[[58,Y(v)],[w-25,Y(v)]],'#28485b');
    ctx.fillStyle=pale;ctx.fillText(Math.abs(v)<1e-12?'0':String(+v.toPrecision(4)),53,Y(v)+4);
  }
  ctx.textAlign='center';
  for(let i=0;i<=4;i++){
    const x=xmin+(xmax-xmin)*i/4;
    ctx.fillText(String(+x.toFixed(2))+(m===2?'':'s'),X(x),h-9);
  }
  series.forEach((s,i)=>{
    const coords=s.map(([x,y])=>[X(x),Y(y)]);
    path(ctx,coords,i?mint:gold,1.8);
    if(m===5) coords.forEach(([x,y])=>disc(ctx,x,y,2.7,gold));
  });
  const point=sample();
  if(m===2) disc(ctx,X(point[1]),Y(point[2]),4,mint);
  else path(ctx,[[X(at),10],[X(at),h-30]],'#c5f8ee',1.3);
}
function sample(){
  const rows=run.trace, raw=at/run.config.duration_s*(rows.length-1);
  const i=Math.min(Math.floor(raw),rows.length-2);
  return rows[i].map((x,j)=>x+(rows[i+1][j]-x)*(raw-i));
}
function seek(t){
  if(!run)return;
  at=Math.min(run.config.duration_s,t);
  $('timeline').value=at;
  const theta=sample()[1];
  write('theta',(theta*deg).toFixed(2)+'°');
  write('time',at.toFixed(2)+' s');
  pendulum(theta); plot();
}
let anim;
function pause(){
  cancelAnimationFrame(anim);
  playing=false;write('play','▶ Play');
}
function tick(now){
  if(!playing)return;
  seek(at+(now-last)/1000*Number($('speed').value));
  last=now;
  if(at>=run.config.duration_s) pause();
  else anim=requestAnimationFrame(tick);
}
function play(){
  if(playing || !run)return;
  if(at>=run.config.duration_s)seek(0);
  playing=true;last=performance.now();write('play','Ⅱ Pause');anim=requestAnimationFrame(tick);
}
$('play').onclick=()=>playing?pause():play();
$('rewind').onclick=()=>{pause();seek(0);};
$('timeline').oninput=e=>{pause();seek(+e.target.value);};
$('view').onchange=plot;
window.addEventListener('resize',()=>seek(at));
document.addEventListener('visibilitychange',()=>{if(document.hidden)pause();});
$('inputs').disabled=true;
fetch('reference.json?v=0.1.0').then(r=>r.json()).then(data=>{
  base=data.config;
  setInputs(base);pending(false);display(data,'Saved Python run');
  message('Play the saved reference or run a new calculation in your browser.');
}).catch(()=>message('Reference trace unavailable. Reload or download the Python version.',true));

// A small, deliberately non-physical thank-you. It never writes to the model.
let taps=0, tapTimer, waveFrame, closeTimer;
const tribute=$('tribute');
$('mark').onclick=()=>{
  clearTimeout(tapTimer);
  tapTimer=setTimeout(()=>{taps=0;},1800);
  if(++taps<3) return;
  taps=0;
  pause();
  tribute.showModal();
  const start=performance.now();
  function draw(now){
    const t=(now-start)/1000;
    const [ctx,w,h]=canvas('waves');
    ctx.translate(w/2,h/2);
    ctx.scale(w/670,h/430);
    for(let j=0;j<6;j++){
      const points=[];
      for(let i=0;i<=420;i++){
        const a=tau*i/420;
        const ripple=1+.05*Math.sin(7*a-3*t+j*.9);
        points.push([(250+9*j)*ripple*Math.cos(a),(130+11*j)*ripple*Math.sin(a)]);
      }
      path(ctx,points,j%2?'#ffb27b80':'#78e4cf80',1.25);
      const [x,y]=points[Math.floor((t*(j%2?71:59)+70*j)%420)];
      disc(ctx,x,y,4,j%2?gold:mint);
    }
    if(!matchMedia('(prefers-reduced-motion: reduce)').matches)
      waveFrame=requestAnimationFrame(draw);
  }
  draw(start);
  closeTimer=setTimeout(()=>tribute.close(),5500);
};
$('close').onclick=()=>tribute.close();
tribute.onclose=()=>{clearTimeout(closeTimer);cancelAnimationFrame(waveFrame);};
