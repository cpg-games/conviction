// ===== THE BAND: small guitar, harp, bass, shakers, hand drums, a whistle. Every string is plucked in code; nothing is sampled =====
const MUS={on:1,mode:'story',light:0,next:0,step:0,played:0};
const BAND=(ac,dest)=>{const sr=ac.sampleRate,cache={},f=m=>440*2**((m-69)/12),out=ac.createGain(),tone=ac.createBiquadFilter(),wet=ac.createGain(),rv=ac.createConvolver(),cp=ac.createDynamicsCompressor();
 tone.type='lowpass';tone.frequency.value=9000;out.connect(tone);tone.connect(cp);cp.threshold.value=-16;cp.ratio.value=4;cp.connect(dest);
 {const L=sr*1.7|0,b=ac.createBuffer(2,L,sr);for(let c=0;c<2;c++){const x=b.getChannelData(c);let lp=0;for(let i=0;i<L;i++){lp+=.35*((Math.random()*2-1)*Math.exp(-i/sr*3.4)-lp);x[i]=lp}}rv.buffer=b;wet.gain.value=.5;wet.connect(rv);rv.connect(tone)}
 const bus=(v,send,body)=>{const g=ac.createGain(),q=ac.createBiquadFilter(),s=ac.createGain();q.type='peaking';q.frequency.value=body;q.gain.value=5;q.Q.value=.9;g.gain.value=v;s.gain.value=send;g.connect(q);q.connect(out);q.connect(s);s.connect(wet);return g};
 const B={cuatro:bus(.62,.16,420),harp:bus(.6,.34,900),bass:bus(1.05,.05,110),perc:bus(.75,.14,300),whistle:bus(.3,.7,1200)};
 // a plucked string: a burst of noise going round a delay line, losing a little brightness on every lap
 const K={cuatro:{d:1.3,k:.9925,b:.5,p:.16},harp:{d:2.4,k:.9972,b:.62,p:.3},bass:{d:1.4,k:.9955,b:.16,p:.22},mute:{d:.16,k:.93,b:.5,p:.12}};
 const string=(kd,m)=>{const id=kd+m;if(cache[id])return cache[id];const q=K[kd],P=sr/f(m)-.5,N=Math.floor(P),fr=P-N,C=(1-fr)/(1+fr),L=sr*q.d|0,b=ac.createBuffer(1,L,sr),x=b.getChannelData(0),e=new Float32Array(N+2);let lp=0;for(let i=0;i<=N;i++){lp+=q.b*((Math.random()*2-1)-lp);e[i]=lp}const pk=Math.max(1,N*q.p|0),D=new Float32Array(N+1);for(let i=0;i<=N;i++)D[i]=e[i]-e[(i+N+1-pk)%(N+1)];
  let w=0,pv=0,ai=0,ao=0,mx=0;for(let i=0;i<L;i++){const c=D[w],a=q.k*(.5*c+.5*pv),y=C*a+ai-C*ao;pv=c;ai=a;ao=y;D[w]=y;w=(w+1)%Math.max(1,N);x[i]=c;mx=Math.max(mx,Math.abs(c))}for(let i=0;i<L;i++)x[i]=x[i]/(mx||1)*Math.min(1,(L-i)/(sr*.06));return cache[id]=b};
 // every note belongs to a hand. When that hand plays again, or the tune changes, the old note is damped: nothing rings over the next chord
 let V=[];const choke=(grp,t,fade=.03)=>{V=V.filter(n=>n.end>ac.currentTime-.2);V.forEach(n=>{if(n.cut||grp&&n.grp!==grp||grp&&n.t>=t)return;n.cut=1;n.end=t+fade;if(n.t>=t){try{n.s.stop(0)}catch(e){}n.end=0;return}n.g.gain.setValueAtTime(n.v,t);n.g.gain.linearRampToValueAtTime(0,t+fade);try{n.s.stop(t+fade+.01)}catch(e){}})};
 const play=(b,t,v,to,rate=1,pan=0,grp='')=>{t=Math.max(0,t);const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;s.playbackRate.value=rate;g.gain.value=v;s.connect(g);if(pan&&ac.createStereoPanner){const p=ac.createStereoPanner();p.pan.value=pan;g.connect(p);p.connect(to)}else g.connect(to);s.start(t);V.push({s,g,v,t,grp,end:t+b.duration});MUS.played++;return g};
 const mk=(id,d,fn)=>{if(cache[id])return cache[id];const L=sr*d|0,b=ac.createBuffer(1,L,sr),x=b.getChannelData(0);fn(x,L);return cache[id]=b};
 const seeds=()=>mk('seeds',.11,(x,L)=>{let h=0,pv=0;for(let i=0;i<L;i++){const t=i/L,n=Math.random()*2-1;h=.72*(h+n-pv);pv=n;x[i]=h*(Math.random()<.5?1:.25)*Math.sin(Math.PI*Math.min(1,t*1.25))**2*.9}});
 const skin=(id,f0,f1,d,n)=>mk(id,d,(x,L)=>{let ph=0,lp=0;for(let i=0;i<L;i++){const t=i/sr;ph+=6.283*(f1+(f0-f1)*Math.exp(-t*26))/sr;lp+=.3*((Math.random()*2-1)-lp);x[i]=Math.sin(ph)*Math.exp(-t*(3.2/d))*.85+lp*n*Math.exp(-t*60)}});
 return{tone,B,out,f,wet,choke,voices:()=>V,
  pluck(t,m,v,kd='cuatro',pan=0,grp){grp=grp||(kd==='bass'?'bass':'');if(grp)choke(grp,t);return play(string(kd,m),t,v*(.94+Math.random()*.12),B[kd==='mute'?'cuatro':kd],1,pan,grp)},
  // strings go by low, high, high, low, the way a cuatro is really tuned. The hand lands on the last chord before it plays the next
  strum(t,c,v,up,mu){choke('hand',t,.02);const s=up?[...c].reverse():c;s.forEach((m,i)=>play(string(mu?'mute':'cuatro',m),t+i*(mu?.003:.009),v*(1-i*.06)*(.95+Math.random()*.1),B.cuatro,1,-.18,'hand'))},
  // the melody is one voice, like a singer: a new note ends the last one
  lead(t,m,v,kd='cuatro'){choke('lead',t+.004,.018);play(string(kd,m),t,v*(.95+Math.random()*.1),B[kd],1,.14,'lead')},
  clap:(t,v,hard)=>play(mk(hard?'clapH':'clapS',.09,(x,L)=>{let a=0,b=0;for(let i=0;i<L;i++){const q=i/sr,n=Math.random()*2-1,k=hard?.5:.26;a+=k*(n-a);b+=(hard?.16:.07)*(a-b);const e=Math.exp(-q*(hard?70:95))+(q>.009?.7*Math.exp(-(q-.009)*(hard?80:110)):0);x[i]=(a-b)*e*(hard?1.5:2.1)}}),t,v*(.88+Math.random()*.24),B.perc,.96+Math.random()*.08,hard?.32:-.3),
  shake:(t,v)=>play(seeds(),t,v*(.85+Math.random()*.3),B.perc,.95+Math.random()*.1,.3),
  drum:(t,k,v)=>play(k==='low'?skin('low',120,62,.62,.5):k==='open'?skin('open',235,168,.34,.7):skin('slap',420,330,.1,1.6),t,v,B.perc,1,k==='low'?0:k==='open'?-.3:.25),
  stick:(t,v)=>play(mk('stick',.05,(x,L)=>{for(let i=0;i<L;i++){const q=i/sr;x[i]=(Math.sin(q*6.283*1450)+.5*Math.sin(q*6.283*2310))*Math.exp(-q*130)*.6}}),t,v,B.perc,.97+Math.random()*.06,.45),
  whistle(t,m,d,v){const o=ac.createOscillator(),l=ac.createOscillator(),lg=ac.createGain(),g=ac.createGain();o.type='sine';o.frequency.setValueAtTime(f(m)*.97,t);o.frequency.exponentialRampToValueAtTime(f(m),t+.09);l.frequency.value=5.1;lg.gain.setValueAtTime(0,t);lg.gain.linearRampToValueAtTime(f(m)*.008,t+Math.min(.5,d*.6));l.connect(lg);lg.connect(o.frequency);g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+.08);g.gain.setValueAtTime(v,t+d*.7);g.gain.linearRampToValueAtTime(.0001,t+d);o.connect(g);g.connect(B.whistle);o.start(t);l.start(t);o.stop(t+d+.05);l.stop(t+d+.05);MUS.played++}}};
// ---- what they play. Six steps to a bar, felt in two and in three at the same time.
// story: a slow song. map: a sweet waltz. fight: twelve flamenco beats, guitar, claps and bass. boss: four minor bars that turn into flamenco and back. Never more than one melody at a time
const TUNE=(()=>{const A=[45,[57,64,69,60]],D=[38,[57,65,69,62]],E=[40,[59,64,68,62]],F=[41,[60,65,69,60]],Cc=[48,[60,64,67,60]],Gg=[43,[59,65,67,62]];
 const FAST=[A,A,D,D,E,E,A,E,F,Cc,E,A,D,A,E,A],SLOW=[A,D,E,A,F,Cc,E,A],DOWN=[A,A,Gg,Gg,F,F,E,E],PAJ=[A,D,E,E],PAS=[Cc,Gg,Gg,Cc,F,Cc,Gg,Cc];
 const LEAD=[[76,0,72,69,0,72],[76,77,76,72,0,69],[77,0,74,69,0,74],[77,79,77,74,0,0],[76,0,74,71,0,68],[71,74,76,80,0,76],[81,0,76,72,0,76],[74,71,68,64,0,0],[72,0,77,81,0,77],[79,0,76,72,0,76],[74,0,71,68,0,71],[72,76,81,0,76,0],[77,0,81,77,0,74],[76,0,72,69,0,64],[68,71,74,76,0,74],[69,0,0,64,0,0]];
 // the boss tune: four turns for the cuatro, each one a whole cycle
 const CU=[[69,72,76,72,69,72,74,77,74,69,74,77,76,74,71,68,71,74,76,0,68,0,64,0],[76,0,76,77,76,72,74,0,74,76,74,69,71,72,74,71,68,71,64,68,71,74,71,68],[81,80,81,76,72,76,77,76,77,74,69,74,74,72,71,68,71,74,76,0,0,76,0,0],[69,0,72,0,76,0,77,0,74,0,69,0,68,0,71,0,74,0,76,74,72,71,69,68]];
 // the other side of the ocean: twelve beats, leaning on 12, 3, 6, 8 and 10, and four chords walking down the stairs
 const gA=[45,[57,60,64,69]],gG=[43,[55,59,62,67]],gF=[41,[53,57,60,65]],gE=[40,[52,56,59,64]],gD=[38,[50,57,62,65]],DOWNS=[gA,gG,gF,gE],LAST=[gF,gE,gD,gE],ACC={0:1,3:.8,6:1,8:.72,10:.9};
 const PI=[[[76,77,76,74,72,0,71,72,74,72,71,69],[74,76,74,72,71,0,69,71,72,71,69,67],[72,74,72,71,69,0,67,69,71,69,67,65],[68,69,71,72,71,69,68,0,64,0,0,0]],
  [[81,0,0,79,77,76,77,0,76,0,74,0],[79,0,0,77,76,74,76,0,74,0,72,0],[77,0,0,76,74,72,74,76,77,76,74,72],[71,72,71,68,69,68,65,0,64,0,0,0]],
  [[69,0,72,0,77,0,76,74,72,0,69,0],[68,0,71,0,76,0,77,76,74,0,71,0],[74,77,81,77,74,69,74,0,72,0,71,0],[68,69,71,72,74,76,77,76,74,72,71,68]]];
 // one cycle of twelve. sing: which melody, or -1 when the guitar has the floor
 const compas=(b,t,k,c,d,sing,q,end,v)=>{const a=ACC[k];
  if(sing<0){if(a)b.strum(t,c[1],v*a,k===3||k===8);if(k===11&&end)[0,1,2].forEach(j=>b.strum(t+j*d/3,c[1],v*(.45+j*.14),j%2))}
  else{if(k===0||k===6)b.strum(t,c[1],v*.5,0);if(q)b.lead(t,q,a?.62:.5)}
  if(k===0)b.pluck(t,c[0],.85,'bass');if(k===6)b.pluck(t,c[0]+(c[0]<43?7:0),.62,'bass');if(k===10&&sing<0)b.pluck(t,c[0],.6,'bass');
  if(a)b.clap(t,.5*a,k===0||k===6||k===10);else if(sing<0&&(k===1||k===4||k===11))b.clap(t,.2,0);
  if(k===0)b.drum(t,'low',.62);if(k===6)b.drum(t,'low',.4);if(k===8||k===10)b.drum(t,'slap',.26)};
 const AIR=[[[0,81,4],[4,84,2]],[[0,86,5]],[[0,83,3],[3,80,3]],[[0,81,6]],[[0,84,4],[4,81,2]],[[0,79,5]],[[0,83,2],[2,86,2],[4,83,2]],[[0,81,6]]];
 const SWEET=[[76,0,79,0,76,0],[74,0,71,0,74,0],[77,0,74,0,71,0],[72,0,0,0,67,0],[81,0,77,0,81,0],[79,0,76,0,72,0],[74,0,77,0,71,0],[72,0,0,0,0,0]];
 const CALL=[[69,0,0,72,0,69],[0,0,67,69,0,0],[0,0,0,0,0,0],[64,0,67,69,0,0]];
 // one bar of right hand: down, up, closed fist, down, up, closed fist, with small strokes tucked in between
 const hand=(b,t,c,i,d,v,top,busy)=>{const shut=i===2||i===5;b.strum(t,c[1],v*(i===0||i===3?1:.6),i===1||i===4,shut&&!top,top);if(busy&&(i===0||i===2||i===4))b.strum(t+d/2,c[1],v*.34,i!==4)};
 const seeds=(b,t,i,d,v,run)=>{b.shake(t,v*(i===0||i===3?1:i===2||i===5?.7:.42));if(run||i===2||i===5)b.shake(t+d/2,v*.4)};
 return{vol:{story:.8,map:.62,fight:.56,boss:.52,white:1.5,devil:.4,dance:.34},len:{story:.35,map:.2,fight:.168,boss:.15,white:.44,devil:.172,dance:.155},wet:{story:.5,map:.34,fight:.16,boss:.16,white:.55,devil:.22,dance:.14},
 step(b,m,n,t,L){const i=n%6,bar=Math.floor(n/6),d=TUNE.len[m];
  if(m==='white'){const c=SLOW[bar%8];if(i%2===0)b.pluck(t,c[1][[0,2,1][i/2]]+12,.34,'harp',i/8-.3);if(i===0)b.pluck(t,c[1][2]+12,.4,'harp');return}
  if(m==='story'){const c=SLOW[bar%8];if(i===0)b.pluck(t,c[0],.5,'bass');if(i===0)[1,2,3,4,5].forEach(z=>b.choke('arp'+z,t,.12));b.pluck(t+(i===3?.03:0),c[1][[0,1,2,3,2,1][i]],i?.32:.42,'cuatro',-.15,'arp'+i);if(bar%16>=8||L>.6)AIR[bar%8].forEach(([s,q,k])=>{if(s===i)b.whistle(t,q,k*d*.95,.32)});if(L>.5&&i===3)b.pluck(t,c[1][2]+12,.26,'harp',.3);return}
  if(m==='devil'||m==='dance'){const hot=m==='dance';if(i===0)b.drum(t,'low',.95);if(i===3)b.drum(t,'low',.55);if(i===2||i===5)b.drum(t,'open',i===5?.7:.55);if(i===4)b.drum(t,'slap',.5);if(bar%4===3&&i>2)b.drum(t+d/2,'open',.5);if([0,2,3,5].includes(i))b.stick(t,i?.28:.4);b.shake(t,i%3?.22:.42);
   const c=DOWN[bar%8];if(hot){if(i===0||i===4)b.pluck(t,c[0],i?.6:.85,'bass');const q=bar%16<8?PI[Math.floor(bar/8)%2][Math.floor(bar%8/2)][bar%2*6+i]:0;if(bar%16<8){if(i===0)b.strum(t,c[1],.3,0);if(q)b.lead(t,q,.46)}else b.strum(t,c[1],i%3?.22:.42,i%2,i===2||i===5)}else{const q=CALL[bar%4][i];if(q)b.pluck(t,q-24,.75,'bass');if(bar%8>5&&i%2===0)b.pluck(t,[69,72,76][i/2],.25,'harp',.3)}return}
  if(m==='map'){const c=PAS[bar%8],q=SWEET[bar%8][i];if(i===2||i===4)b.pluck(t,c[0]-(c[0]>47?12:0)+(i===4?7:0),.5,'bass');hand(b,t,c,i,d,.2);seeds(b,t,i,d,.15);if(q&&(L>.25||bar%16>7)){b.lead(t,q,.4,'harp')}return}
  const pj=m==='boss'&&bar%32<16;
  // the boss tune, stripped to three voices: bass on two and three, a dry closed hand, and the cuatro singing alone
  if(pj){const c=PAJ[bar%4],cy=Math.floor(bar/4)%4,q=CU[cy][n%24],open=bar%64<4;if(i===0&&bar%4===0&&open)b.whistle(t,81,d*16,.42);if(i===2||i===4)b.pluck(t,c[0]+(i===4&&c[0]<43?7:0),.8,'bass');
   if(open){b.strum(t,c[1],i===0||i===3?.5:.3,i===1||i===4,i===2||i===5)}else{if(i===0)b.strum(t,c[1],.3,0);if(i===2||i===5)b.strum(t,c[1],.3,0,1);if(q)b.lead(t,q,i===0||i===3?.66:.54)}
   b.shake(t,i===0||i===3?.3:.13);if(i===0)b.drum(t,'low',.5);if(i===2||i===4)b.clap(t,.26,0);return}
  const k=n%12,cn=Math.floor(n/12)-(m==='boss'?8:0),g=((cn%16)+16)%16,ph=Math.floor(g/4),c=(ph===3?LAST:DOWNS)[g%4],sing=m==='boss'?(ph%2?(ph===1?1:2):-1):ph===0?-1:ph-1;
  compas(b,t,k,c,d,sing,sing<0?0:PI[sing][g%4][k],g%4===3,.5)}}})();
(()=>{let b=null,last='';setInterval(()=>{if(!AC||AC.state!=='running'||document.hidden)return;if(!b){b=BAND(AC,AC.destination);MUS.band=b}
  const off=MUTE||!MUS.on;b.out.gain.setTargetAtTime(off?0:TUNE.vol[MUS.mode],AC.currentTime,.25);if(off){MUS.next=0;return}const m=MUS.mode,L=MUS.light||0;if(m!==last){last=m;MUS.step=0;b.choke('',AC.currentTime+.02,.2);MUS.next=AC.currentTime+.3;b.wet.gain.setTargetAtTime(TUNE.wet[m],AC.currentTime,.2)}
  b.tone.frequency.setTargetAtTime(m==='story'||m==='map'?1500+L*7000:9500,AC.currentTime,.5);if(MUS.next<AC.currentTime)MUS.next=AC.currentTime+.08;while(MUS.next<AC.currentTime+.4){TUNE.step(b,m,MUS.step,MUS.next,L);MUS.next+=TUNE.len[m];MUS.step++}},110);
 // the small sounds use the same instruments
 const P=(l,kd,v,g=.05)=>{SFX.unlock();if(!AC||MUTE)return;if(!b){b=BAND(AC,AC.destination);MUS.band=b;b.out.gain.value=.62}l.forEach((m,i)=>b.pluck(AC.currentTime+.01+i*g,m,v*.8,kd,0,'fx'))},H=(k,v)=>{SFX.unlock();if(!AC||MUTE)return;if(!b){b=BAND(AC,AC.destination);MUS.band=b;b.out.gain.value=.62}k==='stick'?b.stick(AC.currentTime+.005,v):b.drum(AC.currentTime+.005,k,v)};
 Object.assign(SFX,{tap:()=>H('stick',.45),drop:()=>P([57,64],'mute',.8,.03),link:()=>P([69,76],'cuatro',.6),buff:()=>P([57,64,69,76],'cuatro',.6),combo:()=>P([69,72,76,81,84],'harp',.6,.045),heal:()=>P([64,69,72],'harp',.5,.08),win:()=>P([57,64,69,72,76,81],'harp',.7,.09),lose:()=>P([64,60,57,52,45],'cuatro',.7,.2)});
 const g0=SFX.guard,h0=SFX.hurt;SFX.guard=()=>{H('slap',1);H('stick',.6)};SFX.hurt=()=>{h0();H('low',1.1)}})();
