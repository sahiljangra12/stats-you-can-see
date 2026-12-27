/* Everything the learner saves. It stays in this browser: localStorage, keys "sl:*". Reads the progress of the episodes ("sycs:*") and never changes it, except in restore and reset, which the learner starts. */
const P="sl:";let broken=false;
export const get=(k,d=null)=>{try{const v=JSON.parse(localStorage.getItem(P+k));return v===null?d:v;}catch(e){return d;}};
export const set=(k,v)=>{try{localStorage.setItem(P+k,JSON.stringify(v));dispatchEvent(new CustomEvent("sl:change",{detail:k}));return true;}catch(e){if(!broken){broken=true;dispatchEvent(new CustomEvent("sl:full"));}return false;}};
const old=k=>{try{return JSON.parse(localStorage.getItem("sycs:"+k));}catch(e){return null;}};
export const uid=()=>Date.now().toString(36)+Math.floor(Math.random()*1e6).toString(36);
export const day=(t=Date.now())=>{const d=new Date(t);return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");};
export const log=(type,ref="")=>{const L=get("log",[]);L.push([Date.now(),type,ref]);set("log",L.slice(-4000));};
/* episodes */
export const steps=n=>new Set(old("done:"+n)||[]);
export const visit=n=>{const v=get("visits",{});v[n]=Date.now();set("visits",v);log("episode",n);};
export const setDone=(n,on)=>{const m=get("manual",{});if(on){m[n]=Date.now();log("completed",n);}else delete m[n];set("manual",m);};
export const isDone=n=>!!get("manual",{})[n]||steps(n).size>=7;
let QB=null;export const bank=b=>{QB=b;};
export const mastered=n=>{if(!isDone(n)||!QB)return false;const q=QB.filter(x=>x.e===+n),H=get("answers",[]);return q.length>0&&q.every(x=>{const a=H.filter(h=>h.q===x.id);return a.length&&a[a.length-1].ok;});};
export const status=n=>mastered(n)?"mastered":isDone(n)?"completed":(get("visits",{})[n]||steps(n).size||old("last")?.ep===+n)?"visited":"new";
export const label={new:"Not started",visited:"Started",completed:"Completed",mastered:"Mastered"};
export const last=()=>{const l=old("last"),v=Object.entries(get("visits",{})).sort((a,b)=>b[1]-a[1])[0];return l?{ep:l.ep,step:l.step}:v?{ep:+v[0],step:""}:null;};
export const nextEp=()=>{const l=last();if(l&&!isDone(l.ep))return {ep:l.ep,step:l.step,resume:true};for(let n=(l?.ep||0)+1;n<=29;n++)if(!isDone(n))return {ep:n,step:"",resume:false};for(let n=1;n<=29;n++)if(!isDone(n))return {ep:n,step:"",resume:false};return null;};
export const track=k=>new Set(old("track:"+k)||[]).size;
/* steps finished inside an episode are noticed when the learner comes back here */
export const sync=()=>{const S=get("seen",{});let ch=false;for(let n=1;n<=29;n++){const k=steps(n).size;if(k!==(S[n]||0)){if(k>(S[n]||0))log("steps",n);S[n]=k;ch=true;}}if(ch)set("seen",S);};
/* bookmarks */
export const marks=()=>get("marks",[]);export const marked=id=>marks().some(m=>m.id===id);
export const mark=m=>{const L=marks(),i=L.findIndex(x=>x.id===m.id);if(i>=0){L.splice(i,1);set("marks",L);return false;}L.unshift({...m,t:Date.now()});set("marks",L);return true;};
/* lists: notes, experiments, projects */
export const add=(k,o)=>{const L=get(k,[]),x={id:uid(),t:Date.now(),...o};L.unshift(x);return set(k,L)?x:null;};
export const put=(k,o)=>{const L=get(k,[]),i=L.findIndex(x=>x.id===o.id);if(i<0)return add(k,o);L[i]={...L[i],...o,t:Date.now()};set(k,L);return L[i];};
export const del=(k,id)=>set(k,get(k,[]).filter(x=>x.id!==id));
/* answers and spaced revision: 1, 3, 7, 16, 35 days */
export const GAP=[0,1,3,7,16,35];
export const answer=(q,ok,pick)=>{const A=get("answers",[]);A.push({q,ok,pick,t:Date.now()});set("answers",A.slice(-3000));const B=get("boxes",{}),b=B[q]||{l:0};b.l=ok?Math.min(5,b.l+1):0;b.due=Date.now()+GAP[b.l]*864e5;B[q]=b;set("boxes",B);log("question",q);};
export const due=()=>Object.entries(get("boxes",{})).filter(([,b])=>b.due<=Date.now()).map(([q])=>q);
/* backup */
export const dump=()=>{const o={};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(/^(sl|sycs):/.test(k)&&k!=="sl:offline")o[k]=localStorage.getItem(k);}return {app:"Stats You Can See",version:1,saved:new Date().toISOString(),data:o};};
export const restore=o=>{if(!o||o.app!=="Stats You Can See"||typeof o.data!=="object")throw new Error("This is not a Datawise backup.");const E=Object.entries(o.data);for(const [k,v] of E){if(!/^(sl|sycs):/.test(k)||typeof v!=="string")throw new Error("This backup contains something unexpected, so nothing was changed.");JSON.parse(v);}reset();E.forEach(([k,v])=>localStorage.setItem(k,v));return E.length;};
export const reset=()=>{Object.keys(localStorage).filter(k=>/^(sl|sycs):/.test(k)).forEach(k=>localStorage.removeItem(k));if("caches" in globalThis)caches.delete("dw-saved").catch(()=>{});};
/* achievements: only from real activity */
export const awards=C=>{const L=get("log",[]),A=get("answers",[]),done=Array.from({length:29},(_,i)=>i+1).filter(isDone),ch=C?.find(c=>c.eps.every(isDone)),right=new Set(A.filter(a=>a.ok).map(a=>a.q)).size,t=(ty)=>L.find(l=>l[1]===ty)?.[0];return [["First lesson completed","Finish all seven steps of an episode, or mark it as completed.",done.length>0],["First experiment","Run a guided challenge in the Playground.",!!t("experiment")],["First research question","Save a research question of your own.",get("projects",[]).some(p=>p.question)],["A whole chapter","Complete every episode of one chapter.",!!ch],["Sound understanding","Answer 20 different questions correctly.",right>=20],["A finished study","Complete all eleven steps of a research project.",get("projects",[]).some(p=>p.finished)]];};
