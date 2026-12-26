/* Offline copy of the NEW pages only. Episodes, courses, data and their files are never touched, so they are always fresh.
   Network first: a saved copy is used only when there is no connection. */
const N="sl-1",BASE=new URL("./",self.location).pathname,OLD=/^(episodes|learn|data|assets)\//;
self.addEventListener("install",()=>self.skipWaiting());
self.addEventListener("activate",e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith("sl-")&&k!==N)await caches.delete(k);await self.clients.claim();})()));
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method!=="GET"||u.origin!==location.origin||!u.pathname.startsWith(BASE)||OLD.test(u.pathname.slice(BASE.length)))return;
 e.respondWith((async()=>{const c=await caches.open(N);try{const r=await fetch(e.request);if(r.ok&&r.status===200)c.put(e.request,r.clone());return r;}catch(x){const h=await c.match(e.request,{ignoreSearch:true});if(h)return h;if(e.request.mode==="navigate")return new Response('<!doctype html><meta name="viewport" content="width=device-width"><title>No connection</title><body style="font:18px/1.5 system-ui;padding:12vh 8vw"><h1>No connection</h1><p>This page has not been saved on your device yet. Pages you have already opened also work offline.</p>',{headers:{"content-type":"text/html;charset=utf-8"}});throw x;}})());});
