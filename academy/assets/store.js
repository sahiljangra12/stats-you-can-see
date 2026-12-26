/* What the Academy remembers, in this browser only, under "dwa:*". The keys of the original course (sl:*, sycs:*) are never written here. */
const P="dwa:";
export const get=(k,d)=>{try{const v=JSON.parse(localStorage.getItem(P+k));return v??d;}catch(e){return d;}};
export const set=(k,v)=>{try{localStorage.setItem(P+k,JSON.stringify(v));dispatchEvent(new CustomEvent("dwa",{detail:k}));return true;}catch(e){dispatchEvent(new Event("sl:full"));return false;}};
export const mark=(k,id)=>{const m=get(k,{});if(!m[id]){m[id]=Date.now();set(k,m);}};
export const GAP=[0,1,3,7,16,35];
export const answer=(q,ok,now=Date.now())=>{const B=get("boxes",{}),b=B[q]||{l:0,n:0,r:0};b.l=ok?Math.min(5,b.l+1):0;b.n++;b.r+=+ok;b.last=+ok;b.due=now+GAP[b.l]*864e5;B[q]=b;set("boxes",B);};
export const due=(now=Date.now())=>Object.entries(get("boxes",{})).filter(([,b])=>b.due<=now).map(([q])=>q);
export const dump=()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k.startsWith(P))o[k]=localStorage.getItem(k);}return {app:"Datawise Academy",version:1,saved:new Date().toISOString(),data:o};};
export const restore=o=>{if(!o||o.app!=="Datawise Academy"||typeof o.data!=="object"||!o.data)throw new Error("This is not a backup of the Academy.");const E=Object.entries(o.data);for(const [k,v] of E){if(!k.startsWith(P)||typeof v!=="string")throw new Error("This backup contains something unexpected. Nothing was changed.");JSON.parse(v);}reset();E.forEach(([k,v])=>localStorage.setItem(k,v));return E.length;};
export const reset=()=>Object.keys(localStorage).filter(k=>k.startsWith(P)).forEach(k=>localStorage.removeItem(k));
