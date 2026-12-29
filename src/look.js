// ===== WHAT THINGS LOOK LIKE: portraits, people in layers so you can see what they wear, and the names of places =====
const FACE={Vesna:'vesna',Button:'button',Anselm:'cond',Ottilie:'ottilie',Corvin:'corvin',Dunya:'dunya',Pim:'pim',Lotte:'lotte',Ebbe:'ebbe',Sabine:'sabine',Halvard:'halvard',Maru:'maru',Tomasa:'tomasa','Old Kettle':'kettle',Ilse:'ilse',Nadi:'nadi',Bruno:'guard',Guard:'guard','The Singer':'singer','Woman in line':'line',Clerk:'clerk','Seven Horns':'seven','Tiny Devil':'tiny',Baker:'baker2',Ario:'ario'};
const PI=(k,c='')=>PIC[k]?`<img class="${c}" src="${PIC[k]}" alt="" draggable="false">`:'';
const bodyOf=p=>p.n==='Ario'?'ario':'h'+(p.h===undefined?1:p.h);
// a person from the front: body, coat, head and hand, gloves, helmet
const bustL=(p,e={})=>{const b=bodyOf(p);return b==='ario'?PI('b_ario'):PI('bb_'+b)+(e.chest?PI('cb_'+e.chest):'')+PI('b_'+b)+(e.hands?PI('gb_'+e.hands):'')+(e.head?PI('hb_'+e.head):'')};
const bust=(p,e,c='')=>`<span class="lay ${c}">${bustL(p,e)}</span>`,npcP=n=>`<span class="lay">${PI('b_'+(FACE[n]||n))}</span>`;
// the same, cropped to the head
const face=(p,e)=>`<span class="fcr">${bustL(p,e)}</span>`,faceN=n=>`<span class="fcr">${PI('b_'+(FACE[n]||n))}</span>`;
// from behind, in a fight
const backL=S=>{const b=bodyOf(S.p),e=S.eq||{};return b==='ario'?PI(S.sword?'me_ario':S.ink?'fme1':'fme0'):PI('mb_'+b)+(e.chest?PI('cm_'+e.chest):'')+PI('me_'+b)+(e.hands?PI('gm_'+e.hands):'')+(e.head?PI('hm_'+e.head):'')};
const foeP=at=>PI(at===DEVIL?'yfoe':at===GOON?'ffoe':'x_'+FOES[at].art);
const SCN={king:'lake0',witch:'iron1',iron:'iron2',stag:'frost1',mantis:'frost2',palace:'street1',tunnel:'tunnel',room:'pbg',lake:'lake2'};
const scene=id=>SCN[id]?`<img class="scn" src="${PIC[SCN[id]]}" alt="">`+'<div class="shade"></div>':'';
const gicon=id=>PI('i_'+id,'gi');
