// ===== RULES. If it is not printed on a card or on the foe, it does not happen. =====
// 1. Slide cards up to play them. They cost conviction. You have 3 each turn.
// 2. End turn: your cards play left to right, then the foe does the action you can see.
// 3. Block takes the damage before your health does. It is gone after the foe acts.
// 4. Cards you keep stay in your hand. You draw back up to 5.
// 5. Either you see the foe first, or it ambushes you: for that fight it acts first each turn. Block, Roll and Parry are always ready in time.
// 6. A crit is luck. It hits for double, and the card prints the chance.
// 7. An oil coats your weapon for the whole fight: every hit after it adds its effect. A new oil wipes off the old one.
const ENERGY=3,HAND=5,HEALTH=60,HANDED=3,STUN=5;
// 8. Rupture turns all the poison on the foe into damage at once, times the number printed. The poison is used up. Shields do not stop it.
// k: orb element. after/plus: a bonus next to a named card. crit:[chance, better chance, when]. inc: gained when handed on
const CARD={
  // warrior
  slash:{n:'Slash',c:1,dmg:6},guard:{n:'Guard',c:1,blk:5},smash:{n:'Smash',c:2,dmg:14},
  riposte:{n:'Riposte',c:1,dmg:3,after:'guard',plus:7},follow:{n:'Follow-up',c:1,dmg:4,after:'slash',plus:7},brace:{n:'Brace',c:1,blk:4,after:'smash',plus:6},
  // assassin
  stab:{n:'Stab',c:1,dmg:5,crit:[25]},cloak:{n:'Cloak',c:1,blk:5},venom:{n:'Venom',c:1,psn:3,inc:1},
  backstab:{n:'Backstab',c:1,dmg:6,crit:[25,75,'cloak']},twist:{n:'Twist',c:1,dmg:6,crit:[25,75,'poison']},finish:{n:'Finish',c:2,dmg:11,crit:[25,75,'half']},
  fester:{n:'Fester',c:1,fest:2,inc:1},rupture:{n:'Rupture',c:1,rup:2,crit:[25],inc:1},
  // wizard: every card is an orb. Order does not matter
  fire:{n:'Fire',c:1,dmg:6,k:'f'},frost:{n:'Frost',c:1,blk:5,k:'c'},storm:{n:'Storm',c:1,dmg:4,k:'s',boost:2},
  blaze:{n:'Blaze',c:1,dmg:5,k:'f',same:4},rime:{n:'Rime',c:1,blk:4,k:'c',same:3},eye:{n:'Eye',c:1,k:'s',boost:4,inc:1},
  // anyone
  roll:{n:'Roll',c:1,dodge:1,inc:1},parry:{n:'Parry',c:1,parry:8},jump:{n:'Jump',c:1,dmg:6,brk:1},charge:{n:'Charged',c:2,dmg:11,calm:11},flask:{n:'Flask',c:1,heal:12,once:1,inc:3},
  poil:{n:'Poison Oil',c:1,oil:'poison',o:1,inc:1},hoil:{n:'Holy Oil',c:1,oil:'holy',o:2,inc:1},soil:{n:'Shock Oil',c:1,oil:'shock',o:1,inc:1},
  // one from each boss
  anchor:{n:'Anchor',c:2,dmg:20,brk:1,inc:4},furnace:{n:'Furnace',c:1,dmg:10},
  // the devils' mask
  scare:{n:'Scare',c:1,scare:1,once:1},
  // what the Voice turns your card into
  applaud:{n:'Applaud',c:0,nil:1},obey:{n:'Obey',c:0,nil:1},
  // potions: free, and gone for good once used
  tonic:{n:'Tonic',c:0,heal:20,gone:1,inc:5},vial:{n:'Venom Vial',c:0,psn:8,gone:1,inc:2}};
// five things to wear, one for each part of the body, all of them always on. Each says what it does.
// from: who drops it. fx: psn0 poison at the start, psn on poison cards, rup Rupture, crit, dmg, orb, oil, shk, blk each turn, blkc block cards, hp, heal after a win, card in the first hand
// grab: grabs can be blocked. multi: less from each hit of a flurry. big: less from hits of 15 or more. toll: ignores what that district does to you. seen: no ambush
const SLOT={head:'Helmet',chest:'Torso',hands:'Gloves',legs:'Legs',feet:'Feet'};
const GEAR={
  heronmask:{n:'Heron Mask',s:'head',d:'+15% crit on every hit',from:12,fx:{crit:15},c:['#dfe7f0','#8296ad','#d2a03f']},
  diverhelm:{n:'Diver’s Helmet',s:'head',d:'Grabs can be blocked',from:1,fx:{grab:1},c:['#b98b4a','#8a6230','#9ff0ee']},
  crown:{n:'Candle Crown',s:'head',d:'Fire and frost orbs +1',from:2,fx:{orb:1},c:['#f3e2bd','#d8bd8a','#ff9a3d']},
  helm:{n:'Checkpoint Helmet',s:'head',d:'+8 health',from:3,fx:{hp:8},c:['#a3724f','#7d5139','#7c2f2f']},
  houndhood:{n:'Hound Hood',s:'head',d:'Win a fight, get 6 health back',from:4,fx:{heal:6},c:['#6c7b99','#4a5670','#dfeaf2']},
  strawhat:{n:'Reaper’s Hat',s:'head',d:'Foes start with 2 poison',from:5,fx:{psn0:2},c:['#c79a52','#9a7236','#a8322c']},
  plague:{n:'Plague Coat',s:'chest',d:'Foes start with 3 poison',from:0,fx:{psn0:3},c:['#4f6b3a','#38502a','#8ed64a']},
  shell:{n:'Diver’s Shell',s:'chest',d:'3 block at the start of every turn',from:1,fx:{blk:3},c:['#a8763a','#7d5426','#d2a03f']},
  ferrycoat:{n:'Ferryman’s Coat',s:'chest',d:'+12 health',from:14,fx:{hp:12},c:['#3f5a50','#2c4038','#a9e6f3']},
  apron:{n:'Foundry Apron',s:'chest',d:'Block cards +2',from:15,fx:{blkc:2},c:['#7a4a2e','#5c351f','#ffb347']},
  moth:{n:'Moth Cloak',s:'chest',d:'+10% crit on every hit',from:18,fx:{crit:10},c:['#b9a58a','#8d7a62','#f3e2bd']},
  winter:{n:'Winter Coat',s:'chest',d:'5 block at the start of every turn',from:8,fx:{blk:5},c:['#4a6488','#344a68','#f6f3ec']},
  wraps:{n:'Venom Wraps',s:'hands',d:'Poison cards +1',from:0,fx:{psn:1},c:['#8ed64a','#4f8a2c','#d6f0b8']},
  eelgloves:{n:'Eelskin Gloves',s:'hands',d:'Your first hit each turn adds 1 shock',from:13,fx:{shk:1},c:['#4a50a5','#292c66','#c3caff']},
  waxgloves:{n:'Wax Gloves',s:'hands',d:'Oils +1 on every hit',from:2,fx:{oil:1},c:['#f3e2bd','#d8bd8a','#ff9a3d']},
  gauntlets:{n:'Stoker’s Gauntlets',s:'hands',d:'Weapon cards +1 damage',from:15,fx:{dmg:1},c:['#8b929c','#626974','#ffb347']},
  eeltrousers:{n:'Eelskin Trousers',s:'legs',d:'Flurries: 1 less from each hit',from:13,fx:{multi:1},c:['#3a3f8a','#292c66','#c3caff']},
  waders:{n:'Waders',s:'legs',d:'The Still Lake’s water can’t hurt you',from:14,fx:{toll0:1},c:['#5b7f7c','#3f6158','#a9e6f3']},
  ashlegs:{n:'Ash Trousers',s:'legs',d:'The Iron District’s heat can’t hurt you',from:16,fx:{toll1:1},c:['#5f5058','#433840','#ff8a2e']},
  furlegs:{n:'Fur Leggings',s:'legs',d:'Frostwood’s cold can’t hurt you',from:4,fx:{toll2:1},c:['#cdb893','#9a8560','#f6f3ec']},
  greaves:{n:'Frozen Greaves',s:'legs',d:'2 block at the start of every turn',from:17,fx:{blk:2},c:['#a9cfe6','#6f9cba','#ffffff']},
  sandals:{n:'Reed Sandals',s:'feet',d:'You can’t be ambushed',from:12,fx:{seen:1},c:['#a8985a','#7a6c3a','#d9cf9a']},
  spurs:{n:'Crow Spurs',s:'feet',d:'Rupture hits one more time over',from:16,fx:{rup:1},c:['#3a3446','#231f2c','#c9d2dc']},
  ironboots:{n:'Iron Boots',s:'feet',d:'Hits of 15 or more: 3 less',from:3,fx:{big:3},c:['#6f7680','#4d545d','#aab2bc']},
  snowshoes:{n:'Snowshoes',s:'feet',d:'One more card in your first hand',from:17,fx:{card:1},c:['#8a5a34','#6b4630','#dfeaf2']}};
const wears=S=>S.eq?Object.values(S.eq).filter(Boolean):[],FX0=(S,k)=>wears(S).reduce((n,id)=>n+(GEAR[id].fx[k]||0),0),maxH=S=>HEALTH+FX0(S,'hp')+(S.bread||0);
// one roll, one drop, always something. A foe whose armor you already have teaches you something in its place
const DROP={0:{cards:['venom','cloak','poil'],potion:'vial'},1:{cards:['smash','parry','brace'],potion:'tonic'},2:{cards:['fire','blaze','hoil'],potion:'tonic'},3:{cards:['guard','smash','parry'],potion:'tonic'},4:{cards:['jump','backstab','follow'],potion:'tonic'},5:{cards:['venom','fester','twist'],potion:'vial'},
  12:{cards:['backstab','twist','jump'],potion:'tonic'},13:{cards:['storm','eye','soil'],potion:'vial'},14:{cards:['flask','roll','hoil'],potion:'tonic'},15:{cards:['charge','blaze','brace'],potion:'tonic'},16:{cards:['finish','parry','rupture'],potion:'vial'},17:{cards:['rime','frost','guard'],potion:'tonic'},18:{cards:['eye','storm','roll'],potion:'vial'}},ODDS={armor:30,card:35,potion:20,practice:15};
const gearOf=at=>Object.keys(GEAR).filter(k=>GEAR[k].from===at);
function rollDrop(at,bag,r=Math.random){const d=DROP[at],a=gearOf(at),n=a.filter(k=>!bag.includes(k)),x=r()*100,one=l=>l[Math.floor(r()*l.length)];if(x<ODDS.armor)return n.length?{t:'armor',id:one(n)}:{t:'practice'};if(x<ODDS.armor+ODDS.card)return{t:'card',id:one(d.cards)};if(x<ODDS.armor+ODDS.card+ODDS.potion)return{t:'card',id:d.potion};return{t:'practice'}}
const ANYONE=['roll','parry','jump','charge','flask','poil','hoil','soil'];
const CLASS={
  assassin:{n:'Assassin',d:'Poison it, let it grow, then Rupture it all at once. Do it from the dark and it doubles.',start:['stab','stab','cloak','cloak','venom','venom','backstab','rupture','roll','poil'],learn:['venom','fester','rupture','backstab','twist','finish'],basic:['stab','cloak']},
  wizard:{n:'Wizard',d:'Fire, frost and storm are orbs. Put three together to cast a spell.',start:['fire','fire','fire','frost','frost','frost','storm','storm','roll','soil'],learn:['storm','blaze','rime','eye'],basic:['fire','frost']},
  warrior:{n:'Warrior',d:'Steel. The right order makes each hit harder.',start:['slash','slash','slash','guard','guard','smash','riposte','follow','roll','hoil'],learn:['smash','riposte','follow','brace'],basic:['slash','guard']}};
const classOf=id=>Object.keys(CLASS).find(k=>CLASS[k].learn.includes(id)||CLASS[k].basic.includes(id))||null;
// three orbs make a spell. Its strength is just what the orbs say, added up
const SPELL={fff:'Inferno',ccc:'Glacier',sss:'Thunderhead',cff:'Steam',ccf:'Ember Shield',ffs:'Firestorm',fss:'Skyfire',ccs:'Blizzard',css:'Hailstorm',cfs:'Tempest'};
const spellOf=plan=>plan.length===3&&plan.every(c=>CARD[c.id].k)?SPELL[plan.map(c=>CARD[c.id].k).sort().join('')]:null;
// what foes can do. a: damage of a hit, x: how many hits, grab: block and parry do nothing, sh: shield, heal. Neither a, sh nor heal: it winds up
// i: district. road 0: quiet, a stranger offers one card. road 1: main, harder, you choose the reward. boss (a captain): never ambushes, its pattern never changes, stays free for everyone
const FOES=[
  {i:0,road:0,art:'rat',place:'king',n:'Informer',hp:40,moves:[{n:'Stab',a:7},{n:'Flurry',a:3,x:3},{n:'Winds up'},{n:'Heavy',a:15}],say:'It writes down who still whispers.'},
  {i:0,road:1,art:'diver',place:'king',n:'Drowned Conscript',hp:58,moves:[{n:'Spear',a:10},{n:'Shield up',sh:8},{n:'Winds up'},{n:'Harpoon',a:20}],say:'The order to surface never came.'},
  {i:1,road:0,art:'witch',place:'witch',n:'Candle Clerk',hp:42,moves:[{n:'Burn',a:4,x:2},{n:'Relights',heal:6},{n:'Hot wax',a:10}],say:'One signature, one light goes out.'},
  {i:1,road:1,art:'squire',place:'iron',n:'Checkpoint Guard',hp:62,moves:[{n:'Spear',a:11},{n:'Shield up',sh:8},{n:'Grab',a:12,grab:1},{n:'Flurry',a:5,x:3}],say:'Your papers are never in order.'},
  {i:2,road:0,art:'hound',place:'stag',n:'Winter Hound',hp:38,moves:[{n:'Bite',a:5,x:2},{n:'Howls'},{n:'Maul',a:8,x:2}],say:'Fed on people who ran.'},
  {i:2,road:1,art:'mantis',place:'stag',n:'Reed Reaper',hp:56,moves:[{n:'Sickles',a:6,x:2},{n:'Grab',a:10,grab:1},{n:'Winds up'},{n:'Harvest',a:6,x:3}],say:'It takes the harvest. Then the farmers.'},
  {i:0,boss:1,art:'king',place:'king',n:'The Admiral',hp:194,gift:'anchor',moves:[{n:'Anchor',a:17},{n:'Flurry',a:8,x:3},{n:'Drinks',heal:10},{n:'Grab',a:16,grab:1},{n:'Winds up'},{n:'Drown',a:27}],say:'He drowned the fleet and kept the medals.',end:'He takes off the medals, one by one. Under them, a person.'},
  {i:1,boss:1,art:'foreman',place:'iron',n:'The Foreman',hp:181,gift:'furnace',moves:[{n:'Hammer',a:18},{n:'Stokes up',sh:12},{n:'Sparks',a:7,x:4},{n:'Winds up'},{n:'Quota',a:30}],say:'The quota is always one more.',end:'The chimneys stop. For the first time, people hear birds.'},
  {i:2,boss:1,art:'stag',place:'stag',n:'The Marshal',hp:181,armor:'winter',moves:[{n:'Antlers',a:10,x:2},{n:'Freeze',a:16,grab:1},{n:'Digs in',sh:12},{n:'Winds up'},{n:'Avalanche',a:10,x:3}],say:'He promised spring. That was years ago.',end:'The snow turns to rain. Someone laughs, and stops, and laughs again.'},
  {i:3,boss:1,art:'voice',place:'palace',n:'The Voice',hp:340,moves:[{n:'Static',a:6,x:3},{n:'Order',a:16,grab:1},{n:'Anthem',heal:15},{n:'Verdict',a:18},{n:'Winds up'},{n:'Broadcast',a:32}],say:'You have heard it every day of your life.',end:'The set crackles, and goes quiet. Then the whole city hears itself.'},
  // only met once, by the first person: the warm-up at the Palace gate
  {i:3,goon:1,art:'squire',place:'palace',n:'Palace Guard',hp:70,moves:[{n:'Shove',a:9},{n:'Cut',a:6,x:2},{n:'Winds up'},{n:'Big swing',a:22}],say:'He’d rather not.'},
  // the last fight: everything the one who broke the Voice took in on the way
  {i:3,boss:1,dark:1,art:'dark',place:'palace',n:'Corruption',hp:110,moves:[{n:'Your blade',a:12},{n:'Your rage',a:5,x:3},{n:'Your excuses',sh:10},{n:'Your grip',a:12,grab:1},{n:'Winds up'},{n:'Everything',a:24}],say:'It has a face you know.'},
  // these live in the reeds of the Still Lake
  {i:0,road:0,wild:1,art:'heron',place:'mantis',n:'Reed Heron',hp:36,moves:[{n:'Peck',a:6,x:2},{n:'Winds up'},{n:'Spear beak',a:16}],say:'It counts the people who cross. Then it eats one.'},
  {i:0,road:0,wild:1,art:'eel',place:'king',n:'Lantern Eel',hp:46,moves:[{n:'Coil',a:9,grab:1},{n:'Spark',a:3,x:4},{n:'Slips under',sh:7}],say:'The light is not for you to see by.'},
  {i:0,road:0,wild:1,art:'ferry',place:'king',n:'The Ferryman',hp:50,moves:[{n:'Oar',a:9},{n:'Drinks',heal:6},{n:'Winds up'},{n:'Drag down',a:15,grab:1}],say:'He still asks for the old coins.'},
  {i:1,road:0,wild:1,art:'stoker',place:'iron',n:'The Stoker',hp:54,moves:[{n:'Shovel',a:10},{n:'Coals',a:4,x:3},{n:'Winds up'},{n:'Furnace door',a:18}],say:'He has not stopped since the strike was broken.'},
  {i:1,road:0,wild:1,art:'crow',place:'iron',n:'Inspector Crow',hp:40,moves:[{n:'Peck',a:4,x:3},{n:'Takes notes',sh:7},{n:'Fine',a:13}],say:'It has a form for that. And for that.'},
  {i:2,road:0,wild:1,art:'sentry',place:'stag',n:'Frozen Sentry',hp:52,moves:[{n:'Bayonet',a:10},{n:'Ice wall',sh:10},{n:'Winds up'},{n:'Charge',a:17}],say:'Nobody told him he could go home.'},
  {i:2,road:0,wild:1,art:'moth',place:'stag',n:'Lamp Moth',hp:38,moves:[{n:'Dust',a:3,x:4},{n:'Folds up',heal:7},{n:'Wingbeat',a:12}],say:'It lives in the coats of people who waited.'},
  // the devils' dance. calm: go this many turns in a row without swinging, and it is over
  {i:3,goon:1,calm:3,art:'squire',place:'palace',n:'Seven Horns',hp:64,moves:[{n:'Stamp',a:12},{n:'Rattle',a:8,x:2},{n:'Horns',a:24}],say:'It wants to know what you do when you are afraid.'}];
const DEVIL=19,swings=p=>p.some(c=>CARD[c.id].dmg||CARD[c.id].rup);
// each district wears you down, every turn, unless what you play answers it
const TOLL=2,RULE=[
  {n:'Rising water',d:'Play a block, roll or parry',need:1,has:p=>p.filter(c=>EARLY[kind(c)]).length,s:'block, roll or parry'},
  {n:'Furnace heat',d:'Play two damage cards',need:2,has:p=>p.filter(c=>CARD[c.id].dmg||CARD[c.id].rup).length,s:'damage card'},
  {n:'The cold',d:'Keep moving: play three cards',need:3,has:p=>p.length,s:'card'}];
const DISTRICT=['The Still Lake','Iron District','Frostwood','The Palace'],VOICE=9,bossOf=i=>FOES.findIndex(f=>f.boss&&f.i===i),roadsOf=i=>FOES.map((f,k)=>k).filter(k=>FOES[k].i===i&&!FOES[k].boss&&!FOES[k].wild&&!FOES[k].goon);
// corruption: +1 when you corrupt a road to fight it again, +1 when you sleep. Each one gives the roads +10% health and +1 on every hit, and waits for you in the last fight
// free one captain and the others are alerted: +10% health and +1 on every hit. The Voice is the other way round: each captain still standing gives it +30% health and +3 on every hit
// every time the city falls again, captains, the Voice and Corruption come back with +20% health
const CORR=.1,ALERT=.1,FEED=.3,CYCLE=.2,DARK=15,SHADOW=11,up=(f,h,a)=>({...f,hp:Math.round(f.hp*(1+h)),moves:f.moves.map(m=>m.a?{...m,a:m.a+a}:m)});
const freed=down=>[0,1,2].filter(i=>down[bossOf(i)]).length;
// o: corr (this person), free (captains), cyc (times the city was freed), dk (corruption stored for the last fight)
const foeAt=(at,o)=>{const f=FOES[at],c=o.corr||0,fr=o.free||0,y=CYCLE*(o.cyc||0),k=o.dk||0;if(f.goon)return f;if(f.dark)return up({...f,hp:f.hp+DARK*k},y,Math.floor(k/2));if(at===VOICE){const v=up(f,FEED*(3-fr)+y,3*(3-fr));return{...v,hp:v.hp-8*(o.ho||0)}}if(f.boss)return up(f,ALERT*fr+y,fr);return up(f,CORR*c,c)},foeOf=S=>foeAt(S.at,S);
// every captain, and the Palace, can be fought at any time
const open=(S,at,down)=>{const f=FOES[at];return f.dark?true:!f.boss?!S.clear[at]:!down[at]};
const ruleOf=S=>FX0(S,'toll'+FOES[S.at].i)?null:RULE[FOES[S.at].i];
const moveOf=(S,k=0)=>{const m=foeOf(S).moves;return m[(S.turn+k)%m.length]};
const main=c=>{const d=CARD[c.id];return d.dmg||d.blk||d.psn||d.dodge||d.parry||d.heal||d.o||d.boost||d.fest||d.rup||d.scare||0};
const base=c=>main(c)+(c.up||0);
const kind=c=>{const d=CARD[c.id];return d.nil?'nil':d.dmg?'hit':d.blk?'block':d.psn?'poison':d.dodge?'dodge':d.parry?'parry':d.heal?'heal':d.oil?'oil':d.fest?'fester':d.rup?'rupture':d.scare?'scare':'boost'};
const EARLY={block:1,dodge:1,parry:1}; // ready before an ambusher strikes
const costOf=cs=>cs.reduce((s,c)=>s+(c?cost(c):0),0);
const START=()=>({calm:0,peace:0,sh:0,shk:0,stun:0,oil:null,psn:0,blk:0,dodge:0,parry:[]});
// what card b of the row is worth as things stand (T): base + what is added, and the chance to double
function worth(S,plan,b,T=S){const c=plan[b],d=CARD[c.id],p=b&&plan[b-1],o={b:base(c),add:0,ch:0,link:0,x:1};
  if(d.after&&p&&p.id===d.after){o.add+=d.plus;o.link=1}
  if(d.calm&&(!moveOf(S).a||T.stun)){o.add+=d.calm;o.up=1}
  if(d.k){const oth=plan.filter(q=>q!==c&&CARD[q.id].k);if(kind(c)!=='boost')oth.forEach(q=>{const e=CARD[q.id];if(e.boost)o.add+=e.dmg?e.boost:base(q)});if(d.same)o.add+=d.same*oth.filter(q=>CARD[q.id].k===d.k).length}
  if(d.crit){const [lo,hi,w]=d.crit,yes=w==='cloak'?p&&p.id==='cloak':w==='poison'?T.psn>0:w==='half'?T.foe*2<foeOf(S).hp:0;o.ch=yes?hi:lo;o.up=yes?1:0;if(yes&&w==='cloak')o.link=1}
  // these two work on the poison that is there when their turn comes
  if((d.dmg||d.rup)&&!d.k)o.ch+=FX0(S,'crit');
  o.b+=d.k&&d.k!=='s'?FX0(S,'orb'):d.dmg&&!d.k?FX0(S,'dmg'):d.blk&&!d.k?FX0(S,'blkc'):d.psn?FX0(S,'psn'):d.oil?FX0(S,'oil'):0;
  if(d.fest){o.was=T.psn;o.m=base(c);o.n=T.psn*o.m;return o}
  if(d.rup){o.was=T.psn;o.m=base(c)+FX0(S,'rup');if(p&&p.id==='cloak'){o.dark=2;o.link=o.up=1}o.n=T.psn*o.m*(o.dark||1);return o}
  o.n=o.b+o.add;return o}
// luck: a function that says if a chance comes true. Without it nothing crits, which is what the row shows. 'avg' is for bots
function resolve(S,plan,luck){const MH=maxH(S),CR=FX0(S,'crit'),MU=FX0(S,'multi'),BG=FX0(S,'big'),GR=FX0(S,'grab');let first=1;const m=foeOf(S),mv=moveOf(S),T={calm:S.calm||0,peace:0,me:S.me,foe:S.foe,psn:S.psn||0,sh:S.sh||0,shk:S.shk||0,stun:S.stun||0,oil:S.oil||null,blk:FX0(S,'blk'),dodge:0,parry:[]},ev=[],val=[],cast=plan.length>0&&plan.every(c=>CARD[c.id].k),all=plan.map((c,b)=>b);
  const push=(t,o)=>ev.push({t,...o,S:{...T,parry:T.parry.length}});
  // hits: how many weapon hits this counts as, for the oil
  const strike=(n,o,hits=1)=>{const ab=Math.min(T.sh,n);T.sh-=ab;T.foe=Math.max(0,T.foe-(n-ab));let g=null;if(T.oil&&hits){const q=T.oil.n*hits;g={k:T.oil.k,n:q};if(g.k==='poison')T.psn+=q;else if(g.k==='holy'){g.n=Math.min(q,MH-T.me);T.me+=g.n}else T.shk+=q;}if(hits&&first){first=0;T.shk+=FX0(S,'shk')}
    push('hit',{n:n-ab,ab,g,...o});if(T.shk>=STUN&&T.foe){T.shk-=STUN;T.stun=1;push('stun',{})}};
  const mine=bs=>{if(cast){const sum=t=>bs.filter(b=>kind(plan[b])===t).reduce((s,b)=>s+val[b].n,0),bl=sum('block');let h=sum('hit');if(!T.me)return;if(bl){T.blk+=bl;push('block',{n:bl,cast:1})}if(h&&T.foe){let x=1;if(CR){if(luck==='avg')h=Math.round(h*(1+CR/100));else if(luck&&luck(CR)){h*=2;x=2}}strike(h,{cast:1,x},bs.filter(b=>kind(plan[b])==='hit').length)}return}
    bs.forEach(b=>{if(!T.foe||!T.me)return;const c=plan[b],d=CARD[c.id],v=val[b]=worth(S,plan,b,T),t=kind(c);
      if(t==='hit'){if(luck==='avg')v.n=Math.round(v.n*(1+v.ch/100));else if(luck&&v.ch&&luck(v.ch)){v.x=2;v.n*=2}const had=T.sh;if(d.brk)T.sh=0;strike(v.n,{b,v,brk:d.brk&&had});return}
      if(t==='rupture'){if(luck==='avg')v.n=Math.round(v.n*(1+v.ch/100));else if(luck&&v.n&&luck(v.ch)){v.x=2;v.n*=2}T.psn=0;T.foe=Math.max(0,T.foe-v.n);push('rupture',{b,n:v.n,v});return}
      if(t==='scare')T.stun=1;else if(t==='fester')T.psn=v.n;else if(t==='block')T.blk+=v.n;else if(t==='poison')T.psn+=v.n;else if(t==='dodge')T.dodge+=v.n;else if(t==='parry')T.parry=[...T.parry,v.n];else if(t==='heal'){v.got=Math.min(v.n,MH-T.me);T.me+=v.got}else if(t==='oil')T.oil={k:d.oil,n:v.n};
      push(t,{b,n:v.n,v})})};
  const theirs=()=>{if(!T.foe||!T.me)return;T.sh=0;if(T.stun){T.stun=0;return push('lost',{mv})}
    if(mv.sh){T.sh=mv.sh;return push('shield',{mv})}if(mv.heal){const n=Math.min(mv.heal,m.hp-T.foe);T.foe+=n;return push('drink',{mv,n})}if(!mv.a)return push('wind',{mv});
    for(let i=0,x=mv.x||1;i<x&&T.me&&T.foe;i++){const A=Math.max(1,mv.a-(mv.x?MU:0)-(mv.a>=15?BG:0)),gb=mv.grab&&!GR,o={mv,i,x,a:A};if(T.dodge){T.dodge--;push('attack',{...o,miss:1,n:0})}
      else if(T.parry.length&&!gb){const n=T.parry[0];T.parry=T.parry.slice(1);push('attack',{...o,par:1,n:0});strike(n,{back:1},0)}
      else{const ab=gb?0:Math.min(T.blk,A);T.blk-=ab;T.me=Math.max(0,T.me-(A-ab));push('attack',{...o,ab,n:A-ab})}}};
  if(cast)all.forEach(b=>{val[b]=worth(S,plan,b,T)});
  if(S.amb){mine(all.filter(b=>EARLY[kind(plan[b])]));theirs();T.blk=0;mine(all.filter(b=>!EARLY[kind(plan[b])]))}else{mine(all);theirs()}T.blk=T.dodge=0;T.parry=[];
  const W=ruleOf(S);if(W&&T.foe&&T.me&&!FX0(S,'toll'+FOES[S.at].i)&&W.has(plan)<W.need){const n=Math.min(TOLL,T.me);T.me-=n;push('toll',{n})}
  if(m.calm&&T.foe&&T.me){const hit=swings(plan);T.calm=hit?0:T.calm+1;push('calm',{n:T.calm,hit});if(T.calm>=m.calm){T.peace=1;T.foe=0}}
  if(T.psn&&T.foe&&T.me){T.foe=Math.max(0,T.foe-T.psn);push('psn',{n:T.psn})}
  return{...T,ev,val}}
let UID=1;const mk=c=>({id:c.id,up:c.up||0,own:c.own,by:c.by,u:UID++});
const shuffle=(a,r=Math.random)=>{for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const meet=(r=Math.random)=>r()<.5?'foe':'me',chance=p=>Math.random()*100<p;
function startFight(S,first=meet()){Object.assign(S,START(),{foe:foeOf(S).hp,turn:0,draw:shuffle(S.deck.map(mk)),disc:[],hand:[],open:null,amb:first==='foe'?1:0});
  S.psn=FX0(S,'psn0');if(S.amb&&FX0(S,'seen'))S.amb=0;
  // cards that were left to you always start in your hand
  S.draw=[...S.draw.filter(c=>!c.own),...S.draw.filter(c=>c.own)];fill(S,HAND+FX0(S,'card'));
  S.first=first}
function fill(S,n=HAND){while(S.hand.length<n){if(!S.draw.length){if(!S.disc.length)break;S.draw=shuffle(S.disc);S.disc=[]}S.hand.push(S.draw.pop())}}
const unvox=c=>{const w={...(c.was||c)};delete w.free;return w};
function commit(S,plan,luck=chance){const R=resolve(S,plan,luck),u=plan.map(c=>c.u);for(const k of['me','foe','psn','sh','shk','stun','oil','calm','peace'])S[k]=R[k];S.disc.push(...S.hand.filter(c=>u.includes(c.u)&&!CARD[c.id].once&&!CARD[c.id].gone).map(unvox));plan.forEach(c=>{if(CARD[c.id].gone){const i=S.deck.findIndex(d=>d.id===c.id&&(d.up||0)===c.up&&d.own===c.own);if(i>=0)S.deck.splice(i,1)}});S.hand=S.hand.filter(c=>!u.includes(c.u)).map(unvox);S.vt=[];S.turn++;if(!R.foe&&R.me)S.me=Math.min(maxH(S),S.me+FX0(S,'heal'));if(R.me&&R.foe){fill(S);voiceTakes(S)}return R}
// ---- the Voice in your hand. Every turn it rewrites your two strongest cards. It can change a word, but it can't find a rhyme:
// a card is safe while another card in your hand rhymes with it. Put two rhymes next to each other and you get your words back, free to play
const RHY={slash:'ing',follow:'ing',guard:'and',riposte:'and',smash:'ash',brace:'ash'},TAKES=2,rhymes=(a,b)=>!!a&&!!b&&a.id!==b.id&&!!RHY[a.id]&&RHY[a.id]===RHY[b.id],real=c=>c.was||c,cost=c=>c.free?0:CARD[c.id].c;
const safe=(S,c)=>S.hand.some(o=>o!==c&&rhymes(real(o),real(c))),verse=(S,p)=>p.some((c,i)=>i&&rhymes(p[i-1],c)&&!S.vt.includes(c.u)&&!S.vt.includes(p[i-1].u));
function voiceTakes(S){S.vt=[];if(!S.vox)return;S.vt=S.hand.filter(c=>RHY[c.id]&&!safe(S,c)).sort((a,b)=>base(b)-base(a)).slice(0,TAKES).map(c=>c.u);voiceSync(S,[])}
// keeps the hand true to the row: with a rhyme in it the words come back, without one they are gone again
function voiceSync(S,plan){if(!S.vox||!S.vt)return 0;const ok=verse(S,plan);let ch=0;S.hand=S.hand.map(c=>{if(!S.vt.includes(c.u))return c;if(ok&&c.was){ch=1;return{...c.was,free:1}}if(!ok&&!c.was){ch=-1;const w={...c};delete w.free;return{id:CARD[c.id].blk?'obey':'applaud',up:0,u:c.u,was:w}}return c});return ch}
// practice: every copy of that card in your deck gets better, except the ones that were left to you, which are their own
const PRACTICE=3,better=id=>Math.min(PRACTICE,CARD[id].inc||9),practise=(deck,id)=>deck.forEach(c=>{if(c.id===id&&!c.own)c.up=(c.up||0)+better(id)});
const plus=c=>CARD[c.id].inc||HANDED,handOn=(c,name)=>({id:c.id,up:(c.up||0)+plus(c),own:c.own||name,by:[...(c.by||[]),name]});
const deckFor=cls=>CLASS[cls].start.map(id=>({id}));
// after a win: two cards of your class and one anyone can use. On the road: a stranger offers whatever they have, even if it is no use to you
const learnable=cls=>[...shuffle(CLASS[cls].learn.slice()).slice(0,2),shuffle(ANYONE.slice())[0]];
function giftFor(cls,not=[]){const r=Math.random(),own=CLASS[cls].learn,other=Object.keys(CLASS).filter(k=>k!==cls).flatMap(k=>CLASS[k].learn),p=(r<.4?ANYONE:r<.6?own:other).filter(x=>!not.includes(x));return shuffle(p.slice())[0]}
