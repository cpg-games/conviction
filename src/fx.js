// ===== SOUND + PARTICLES =====
let AC=null,MUTE=0;
const SFX=(()=>{const ctx=()=>{if(!AC){try{AC=new (window.AudioContext||window.webkitAudioContext)()}catch(e){}}if(AC&&AC.state==='suspended')AC.resume();return AC};
 const tone=(f,t,d,v=.15,ty='triangle',f2)=>{const a=ctx();if(!a||MUTE)return;const o=a.createOscillator(),g=a.createGain(),n=a.currentTime+t;o.type=ty;o.frequency.setValueAtTime(f,n);if(f2)o.frequency.exponentialRampToValueAtTime(f2,n+d);g.gain.setValueAtTime(v,n);g.gain.exponentialRampToValueAtTime(.001,n+d);o.connect(g).connect(a.destination);o.start(n);o.stop(n+d)};
 const noise=(t,d,v,f,f2,q=1)=>{const a=ctx();if(!a||MUTE)return;const n=a.currentTime+t,b=a.createBuffer(1,a.sampleRate*d,a.sampleRate),x=b.getChannelData(0);for(let i=0;i<x.length;i++)x[i]=Math.random()*2-1;const s=a.createBufferSource(),l=a.createBiquadFilter(),g=a.createGain();s.buffer=b;l.type='bandpass';l.Q.value=q;l.frequency.setValueAtTime(f,n);l.frequency.exponentialRampToValueAtTime(f2||f,n+d);g.gain.setValueAtTime(v,n);g.gain.exponentialRampToValueAtTime(.001,n+d);s.connect(l).connect(g).connect(a.destination);s.start(n)};
 return{unlock:ctx,reed:()=>noise(0,.12,.1,2400,900,.8),tap:()=>tone(420,0,.06,.07),drop:()=>{tone(300,0,.05,.06);tone(380,.04,.06,.05)},link:()=>{tone(660,0,.12,.08);tone(990,.07,.16,.08)},
 slash:()=>noise(0,.16,.5,5200,1400,1.4),smash:()=>{tone(120,0,.28,.4,'sine',42);noise(0,.14,.4,700,160)},fire:()=>noise(0,.4,.5,300,1500,.7),frost:()=>[1600,2100,2700].forEach((f,i)=>tone(f,i*.04,.18,.05,'sine')),
 guard:()=>{tone(520,0,.14,.12,'square');tone(780,.01,.1,.07,'square')},step:()=>noise(0,.2,.28,900,3200,.8),buff:()=>[392,494,587].forEach((f,i)=>tone(f,i*.06,.25,.09)),
 combo:()=>[523,659,784,1047].forEach((f,i)=>tone(f,i*.05,.3,.1)),hurt:()=>{tone(180,0,.22,.25,'sawtooth',70);noise(0,.1,.35,500,200)},heal:()=>[440,554,659].forEach((f,i)=>tone(f,i*.07,.2,.07,'sine')),
 rupture:n=>{const k=Math.min(1,n/60);noise(0,.3+k*.4,.6,900,90,.6);tone(140,0,.35+k*.5,.45,'sine',32);tone(90,.05,.3+k*.4,.2,'sawtooth',40);if(n>=25)[392,587,784].forEach((q,i)=>tone(q,.12+i*.06,.5,.08))},
 wind:()=>tone(90,0,.5,.18,'sawtooth',210),stop:()=>{tone(700,0,.1,.12,'square');tone(350,.08,.2,.12,'square')},win:()=>[392,523,659,784,1047].forEach((f,i)=>tone(f,i*.1,.45,.11)),lose:()=>[330,294,247,165].forEach((f,i)=>tone(f,i*.17,.5,.12))}})();
const CALM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const FX=(()=>{let cv,cx,ps=[],on=0,W=0,H=0;
 function size(){const r=cv.parentNode,d=Math.min(2,devicePixelRatio||1);W=r.offsetWidth;H=r.offsetHeight;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0)}
 function tick(){cx.clearRect(0,0,W,H);ps=ps.filter(p=>p.t<p.L);for(const p of ps){p.t++;if(p.t<0)continue;const k=p.t/p.L;cx.save();
   if(p.ty==='arc'){const e=Math.min(1,k*2.2);cx.translate(p.x,p.y);cx.rotate(p.a);cx.globalAlpha=k>.45?1-(k-.45)/.55:1;const s=p.s;cx.beginPath();cx.moveTo(-s,0);cx.quadraticCurveTo(0,-s*.42,-s+2*s*e,0);cx.quadraticCurveTo(0,-s*.12,-s,0);cx.lineWidth=5;cx.strokeStyle='#17121c';cx.stroke();cx.fillStyle=p.c;cx.fill()}
   else if(p.ty==='ring'){cx.globalAlpha=1-k;cx.lineWidth=(1-k)*10+1;cx.strokeStyle=p.c;cx.beginPath();cx.arc(p.x,p.y,p.s*Math.sqrt(k),0,7);cx.stroke()}
   else{p.x+=p.vx;p.y+=p.vy;p.vy+=p.g;p.vx*=.96;cx.globalAlpha=k>.6?1-(k-.6)/.4:1;cx.translate(p.x,p.y);cx.rotate(p.a+=p.r);const s=p.s*(p.ty==='fl'?1-k*.7:1);cx.fillStyle=p.c;cx.strokeStyle='#17121c';cx.lineWidth=1.6;cx.beginPath();if(p.ty==='sh'){cx.moveTo(0,-s);cx.lineTo(s*.45,0);cx.lineTo(0,s);cx.lineTo(-s*.45,0)}else cx.arc(0,0,s*.6,0,7);cx.closePath();cx.fill();if(p.ty!=='fl')cx.stroke()}
   cx.restore()}if(ps.length)requestAnimationFrame(tick);else on=0}
 const go=()=>{if(!on){on=1;requestAnimationFrame(tick)}};
 const burst=(x,y,n,cs,ty='dot',v=5,g=.18)=>{if(CALM)n=n/3|0;for(let i=0;i<n;i++){const a=Math.random()*6.3,q=v*(.4+Math.random());ps.push({ty,x,y,vx:Math.cos(a)*q,vy:Math.sin(a)*q-1,g,a,r:(Math.random()-.5)*.3,s:4+Math.random()*7,c:cs[i%cs.length],t:0,L:24+Math.random()*18})}go()};
 const arc=(x,y,a,s,c='#fff',t=0)=>{ps.push({ty:'arc',x,y,a,s,c,t:-t,L:20});go()},ring=(x,y,s,c)=>{ps.push({ty:'ring',x,y,s,c,t:0,L:22});go()};
 return{init(c){cv=c;cx=c.getContext('2d');size()},size,burst,arc,ring,play(k,x,y,big){const z=big?1.5:1;
  if(k==='slash'||k==='step'){arc(x,y,-.7,75*z,'#fff');burst(x,y,8*z,['#fff','#cfd8df'],'sh',5)}
  else if(k==='smash'){ring(x,y,90*z,'#ffd27a');burst(x,y,14*z,['#d9a04c','#8a5a34','#fff'],'dot',7,.35)}
  else if(k==='fire'){burst(x,y+20,26*z,['#ff8a2e','#ffd873','#e0452b'],'fl',5,-.14)}
  else if(k==='frost'){burst(x,y,16*z,['#a9e6f3','#fff','#5fb9d0'],'sh',6,.2);ring(x,y,60*z,'#a9e6f3')}
  else if(k==='thorn')burst(x,y,8,['#5d8fc9','#fff'],'sh',5);
  else if(k==='combo'){arc(x,y,-.7,105,'#ffe08a');arc(x,y,.75,105,'#ffe08a',4);ring(x,y,120,'#ffe08a');burst(x,y,20,['#ffe08a','#fff','#f0702c'],'sh',8)}}}})();

