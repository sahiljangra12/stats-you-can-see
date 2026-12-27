/* Lessons for places without internet. The learner decides which ones. Everything the page needs is copied into the storage of this browser, without the film and without Python, which are too large. sw.js uses the copy only when there is no connection. */
import {root,json} from "./app.js";import * as S from "./store.js";
export const BOX="dw-saved";const B=new URL(root||"./",location.href).href;
export const can=()=>"caches" in self&&!!navigator.serviceWorker?.controller;
export const saved=()=>S.get("offline",{});
export const mb=b=>b<1e5?"less than 0.1 MB":(b/1048576).toFixed(1)+" MB";
/* used in total. The browser gives an estimate only */
export const room=async()=>{const L=Object.values(saved()),own=L.reduce((a,x)=>a+x.b,0);let free=0;try{const e=await navigator.storage.estimate();free=e.quota-e.usage;}catch(e){}return {n:L.length,own,free};};
const LINK={html:/(?:src|href)="([^"]+\.(?:css|js|svg|png|woff2|webmanifest)(?:\?[^"]*)?)"/g,css:/url\(["']?([^"')]+?)["']?\)/g,js:/(?:from|import)\s*\(?\s*"(\.[^"]+\.js)"/g};
const type=u=>/\.css$/.test(u)?"css":/\.js$/.test(u)?"js":/(\/|\.html)$/.test(u)?"html":"";
/* one lesson: page, notes, and everything they load. Returns the number of bytes */
export const keep=async(n,say=()=>{})=>{const C=await caches.open(BOX),V=document.documentElement.dataset.v,D=(await json("practice"))[n],done=new Map(),todo=[`episodes/${n}/index.html`,`notes/${n}/index.html`,`assets/img/episode-${n}.jpg`,`assets/video/episode-${n}.vtt`,`notes/${n}/notes.pdf`,`notes/${n}/practice.pdf`,"data/"+D.f,...["course","words","practice","questions","find"].map(x=>`sl/json/${x}.json?v=${V}`),"sl/css/notes.css"].map(p=>new URL(p,B).href);
 let bytes=0;const fresh=[];
 try{while(todo.length){const u=todo.shift(),k=u.split(/[?#]/)[0];if(done.has(k)||!k.startsWith(B))continue;done.set(k,0);const r=await fetch(u,{cache:"no-cache"});if(!r.ok||r.status!==200){if(k.includes(`/episodes/${n}/`))throw new Error("page");done.delete(k);continue;}
  const b=await r.clone().arrayBuffer(),t=type(k);bytes+=b.byteLength;done.set(k,b.byteLength);if(!await C.match(k))fresh.push(k);await C.put(k,r);say(done.size);
  if(t){const s=new TextDecoder().decode(b),q=t==="html"?s.split('<footer')[0]:s;for(const m of q.matchAll(LINK[t]))if(!/^(data:|https?:|#)/.test(m[1])&&!/\.(ttf|woff)$/.test(m[1]))todo.push(new URL(m[1],k).href);if(t==="html"||k.endsWith("episode1.js")&&n==1)for(const m of s.matchAll(/(?:data\/)?((?:episode-\d+|python|r)\/[\w.-]+\.(?:csv|json|bin))/g))todo.push(new URL("data/"+m[1],B).href);}}}
 catch(e){for(const k of fresh)await C.delete(k);throw e;}
 const L=saved();L[n]={b:bytes,t:Date.now(),f:[...done.keys()].map(k=>k.slice(B.length))};if(!S.set("offline",L)){for(const k of fresh)await C.delete(k);throw new Error("full");}return bytes;};
/* files that another saved lesson needs stay */
export const drop=async n=>{const L=saved(),x=L[n];if(!x)return;delete L[n];const need=new Set(Object.values(L).flatMap(y=>y.f)),C=await caches.open(BOX);for(const f of x.f)if(!need.has(f))await C.delete(B+f);S.set("offline",L);};
export const dropAll=async()=>{await caches.delete(BOX);S.set("offline",{});};
