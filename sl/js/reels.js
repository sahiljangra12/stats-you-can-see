/* Reels. Three video elements take turns: the film on the screen, the next one, already loading, and the one before. A new element for each film would need a new tap for sound on iPhones. */
import * as S from "./store.js";
import {D,dialog,toast,copy,json,calm,esc} from "./app.js";
const $=(s,r=D)=>r.querySelector(s),$$=(s,r=D)=>[...r.querySelectorAll(s)],box=$(".reels"),feed=$(".rf"),LAST=D.querySelectorAll(".rs").length-1,root=new URL(D.documentElement.dataset.root||"./",location.href),STORE=new URL(box.dataset.store,location.href).href;
const X=$$(".rs"),at=n=>X[n-1],use=(b,n)=>b.querySelector("use").setAttribute("href","#r-"+n),tm=t=>{t=Math.max(0,Math.round(t||0));return Math.floor(t/60)+":"+String(t%60).padStart(2,"0");};
const st=()=>({w:{},l:{},q:{},last:0,...S.get("reels",{})}),up=f=>{const o=st();f(o);S.set("reels",o);},pf=()=>({sound:false,rate:1,auto:false,ask:true,...S.get("reels-set",{})}),setP=o=>S.set("reels-set",{...pf(),...o});
const thrifty=()=>navigator.connection?.saveData===true;
let cur=0,sound=pf().sound,blocked=false,offer=!S.get("reels-set",{}).hasOwnProperty("sound"),stopped=false,asked=new Set(),fast=false,near=0;
/* ---- the three elements */
const pool=[0,1,2].map(()=>{const v=D.createElement("video");v.playsInline=true;v.setAttribute("playsinline","");v.setAttribute("webkit-playsinline","");v.muted=true;v.disableRemotePlayback=true;v.preload="auto";v.tabIndex=-1;v.setAttribute("aria-hidden","true");v.n=0;return v;});
const vid=n=>pool.find(v=>v.n===n),now=()=>vid(cur);
const take=(n,keep)=>{let v=vid(n);if(v)return v;v=pool.find(p=>!p.n)||pool.filter(p=>!keep.includes(p.n)).sort((a,b)=>Math.abs(b.n-cur)-Math.abs(a.n-cur))[0];if(!v)return null;v.pause();v.classList.remove("on");v.n=n;v.src=`${STORE}reel-${String(n).padStart(2,"0")}.mp4`;$(".rv img",at(n)).after(v);v.load();return v;};
const around=()=>{clearTimeout(near);if(cur>LAST)return;const K=[cur,cur+1,cur-1].filter(n=>n>=1&&n<=LAST);if(!thrifty())K.forEach(n=>take(n,K));};
const busy=(n,on)=>{$(".rl",at(n)).hidden=!on;};
/* ---- playing */
const face=()=>{const x=at(cur),v=now();if(!x||!v)return;x.classList.toggle("paused",v.paused&&!x.classList.contains("asking")&&$(".re",x).hidden);$(".rt",x).setAttribute("aria-label",v.paused?"Play":"Pause");};
const soundFace=()=>{const b=$("[data-g=sound]"),on=sound&&!blocked;use(b,on?"on":"off");b.setAttribute("aria-pressed",on);b.setAttribute("aria-label",on?"Sound is on":"Sound is off");b.classList.toggle("ask",!on&&(offer||blocked)&&cur<=LAST);};
const play=async()=>{const v=now(),n=cur;if(!v||D.hidden)return;stopped=false;v.playbackRate=v.defaultPlaybackRate=pf().rate;v.muted=!sound;try{await v.play();if(sound)blocked=false;}catch(e){if(e.name==="NotAllowedError"&&n===cur){if(!v.muted){blocked=true;v.muted=true;try{await v.play();}catch(_){stopped=true;}}else stopped=true;}}soundFace();face();};
const pause=()=>{stopped=true;now()?.pause();face();};
const setSound=on=>{sound=on;blocked=false;offer=false;setP({sound:on});const c=now();pool.forEach(v=>{v.muted=!on;if(on&&v!==c&&v.n){/* this tap also allows the other two to speak later */v.play().then(()=>{if(v.n!==cur){v.pause();v.currentTime=0;}}).catch(()=>{});}});if(on&&c&&!at(cur).classList.contains("asking"))play();soundFace();};
const done=n=>{const o=st();if(o.w[n])return;up(o=>{o.w[n]=Date.now();});S.log("reel",n);};
pool.forEach(v=>{const mine=f=>e=>{if(v.n&&v.n===cur)f(e);};
v.addEventListener("playing",()=>{if(!v.n)return;v.classList.add("on");busy(v.n,false);$(".re",at(v.n)).hidden=true;if(v.n===cur){around();face();}});
v.addEventListener("pause",mine(face));v.addEventListener("waiting",mine(()=>{const n=v.n;setTimeout(()=>{if(v.n===n&&n===cur&&!v.paused&&v.readyState<3)busy(n,true);},350);}));
v.addEventListener("canplay",()=>v.n&&busy(v.n,false));
v.addEventListener("error",()=>{const n=v.n;if(!n||!v.getAttribute("src"))return;busy(n,false);v.bad=true;if(n===cur){$(".re",at(n)).hidden=false;face();}});
v.addEventListener("timeupdate",mine(()=>{if(!drag)line(v.currentTime/v.duration||0);if(v.duration&&v.currentTime>v.duration*.9)done(v.n);}));
v.addEventListener("ended",mine(()=>{done(v.n);const p=pf(),n=v.n;if(p.ask&&!st().q[n]&&!asked.has(n)){asked.add(n);return quiz(n,true);}if(p.auto)return go(n+1);v.currentTime=0;play();}));});
const line=p=>{const r=$(".rp",at(cur));if(!r)return;const v=now();r.style.setProperty("--p",p.toFixed(4));r.setAttribute("aria-valuenow",Math.round(p*100));if(v?.duration){const t=tm(p*v.duration)+" of "+tm(v.duration);r.setAttribute("aria-valuetext",t);$("b",r).textContent=t.replace(" of "," / ");}};
/* ---- from film to film */
const enter=n=>{if(n===cur)return;const o=now();if(o){o.pause();if(o.playbackRate!==1)o.playbackRate=1;}const was=at(cur);if(was){was.classList.remove("paused","asking");const q=$(".rq",was);if(q)q.hidden=true;}cur=n;stopped=false;fast=false;$(".rf2").hidden=true;X.forEach((x,i)=>{x.inert=i+1!==n;});
$("[data-g=up]").disabled=n===1;$("[data-g=down]").disabled=n>LAST;history.replaceState(null,"",n>LAST?location.pathname:"#"+n);
if(n>LAST){const s=st(),w=Object.keys(s.w).length,r=Object.values(s.q).filter(a=>a.ok).length;$("#rz-n").textContent=`${w} of 29 watched, ${r} ${r===1?"question":"questions"} right`;soundFace();return;}
up(s=>{s.last=n;});const v=take(n,[n]);if(v.bad){v.bad=false;v.load();}if(v.currentTime>0&&v.readyState)v.currentTime=0;$(".re",at(n)).hidden=true;line(0);if(v.readyState<2)setTimeout(()=>{if(cur===n&&v.readyState<2&&!v.bad)busy(n,true);},400);play();near=setTimeout(around,1500);
if("mediaSession" in navigator)try{navigator.mediaSession.metadata=new MediaMetadata({title:at(n).dataset.t,artist:"Datawise",album:"Reels",artwork:[{src:new URL(`reels/img/${n}.jpg`,root).href,sizes:"720x1280",type:"image/jpeg"}]});}catch(e){}};
/* The place of the feed decides which film plays. Safari can move a snapping feed by itself while the page is still being built, or stop a scroll halfway. So for a moment after the start and after every jump the feed is put back to where it was sent, unless a finger has taken over. */
let aim=0,guard=0,check=0,rest=0;const place=()=>feed.scrollTop/Math.max(1,feed.clientHeight),put=n=>feed.scrollTo({top:at(n).offsetTop,behavior:"instant"});
const go=(n,jump)=>{n=Math.max(1,Math.min(LAST+1,n));const quick=jump||calm();aim=n;clearTimeout(check);if(quick){put(n);guard=performance.now()+700;}else{guard=0;feed.scrollTo({top:at(n).offsetTop,behavior:"smooth"});}check=setTimeout(home,quick?250:1600);};
const home=()=>{if(aim&&Math.abs(place()-(aim-1))>.01)put(aim);see();};
const see=()=>{const p=place(),n=Math.round(p)+1;if(aim&&n!==aim&&performance.now()<guard)return put(aim);if(n!==cur&&n>=1&&n<=LAST+1&&Math.abs(p-(n-1))<.39)enter(n);};
const eye=new IntersectionObserver(see,{root:feed,threshold:[.61]});
feed.addEventListener("scroll",()=>{clearTimeout(rest);rest=setTimeout(see,130);},{passive:true});
["touchstart","pointerdown"].forEach(t=>feed.addEventListener(t,()=>{aim=0;clearTimeout(check);},{passive:true}));
/* the size of the window changes: stay with the same film */
let rs;new ResizeObserver(()=>{clearTimeout(rs);if(cur)rs=setTimeout(()=>{if(Math.abs(feed.scrollTop-at(cur).offsetTop)>2)go(cur,true);},60);}).observe(feed);
/* ---- the question */
const quiz=(n,end)=>{const x=at(n),q=$(".rq",x);if(!end)now()?.pause();x.classList.add("asking");q.hidden=false;const a=st().q[n];if(a)show(x,a.pick);else fresh(x);face();soundFace();if(D.activeElement?.closest?.(".rr,.ri")||!end)$(".ro button:not(:disabled)",q)?.focus({preventScroll:true});};
const fresh=x=>{$$(".ro button",x).forEach(b=>{b.disabled=false;b.className="";});$(".rw",x).hidden=true;};
const show=(x,pick)=>{const o=$(".ro",x),ok=+o.dataset.ok,w=$(".rw",x);$$("button",o).forEach((b,i)=>{b.disabled=true;b.className=i===ok?"ok":i===pick?"no":"";});$("b",w).textContent=pick===ok?"Right.":"Not quite.";w.hidden=false;const q=w.parentElement;q.scrollTop=q.scrollHeight;};
const shut=(again)=>{const x=at(cur),v=now();$(".rq",x).hidden=true;x.classList.remove("asking");if(v&&(again||v.ended))v.currentTime=0;play();};
/* ---- buttons */
const paint=()=>{const o=st();X.slice(0,LAST).forEach((x,i)=>{$("[data-a=like]",x).setAttribute("aria-pressed",!!o.l[i+1]);$("[data-a=save]",x).setAttribute("aria-pressed",S.marked("reel-"+(i+1)));});};
const like=(n,only)=>{const on=only||!st().l[n];up(o=>{if(on)o.l[n]=Date.now();else delete o.l[n];});paint();};
const share=async n=>{const x=at(n),url=`https://learn.sahillab.com/reels/${n}/`;if(navigator.share){try{await navigator.share({title:x.dataset.h,text:`${x.dataset.h} A short film from Datawise.`,url});}catch(e){if(e.name!=="AbortError")copy(url,"Link copied");}}else copy(url,"Link copied");};
/* a sheet stops the film. It goes on when the sheet is closed, unless it was stopped before. */
const sheet=(html,cls,label)=>{const run=!stopped&&!at(cur).classList.contains("asking");now()?.pause();const d=dialog(html,cls,label);d.dataset.theme="dark";d.tabIndex=-1;d.focus({preventScroll:true});d.scrollTop=0;d.addEventListener("close",()=>{if(run&&!d.stay)play();});return d;};
const text=async n=>{const x=at(n);let T;try{T=(await json("reels"))[n];}catch(e){return toast("The text could not load. Check your connection.");}sheet(`<div class="dl"><h2 style="margin-bottom:16px">${esc(x.dataset.t)}</h2>${T.map(p=>`<p>${esc(p)}</p>`).join("")}<button class="btn" data-close style="width:100%;margin-top:8px">Close</button></div>`,"rtx","The words of this reel");};
const more=()=>{const p=pf(),seg=(k,L,v)=>`<div class="seg" role="group" aria-label="${k}" data-k="${k}">${L.map(([a,t])=>`<button type="button" data-v='${JSON.stringify(a)}' aria-pressed="${a===v}">${t}</button>`).join("")}</div>`;
const d=sheet(`<div class="dl"><h2>Settings</h2><div class="fldr"><b>Speed</b>${seg("rate",[[.75,"0.75×"],[1,"1×"],[1.25,"1.25×"],[1.5,"1.5×"]],p.rate)}</div><div class="fldr"><b>Question at the end</b>${seg("ask",[[true,"Show"],[false,"Do not show"]],p.ask)}</div><div class="fldr"><b>After a reel</b>${seg("auto",[[false,"Play again"],[true,"Go to the next"]],p.auto)}</div><p class="t2" style="margin:20px 0 0;font-size:.92rem">Tap to pause. Tap twice to like. Hold for double speed.</p><button class="btn" data-close style="width:100%;margin-top:18px">Done</button></div>`,"rset","Settings for reels");
$$(".seg button",d).forEach(b=>b.onclick=()=>{$$("button",b.parentElement).forEach(o=>o.setAttribute("aria-pressed",o===b));setP({[b.parentElement.dataset.k]:JSON.parse(b.dataset.v)});});};
const TK='<span class="tk"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4.500 10.500l3.500 3.500 7.500-8"/></svg></span>';
const grid=async()=>{let C;try{C=(await json("course")).chapters;}catch(e){return toast("The list could not load. Check your connection.");}const d=sheet(`<div class="dl"><h2>All reels</h2><div class="seg" role="group" aria-label="Which reels">${[["all","All"],["new","Not watched"],["l","Liked"],["s","Saved"]].map(([k,t],i)=>`<button type="button" data-f="${k}" aria-pressed="${!i}">${t}</button>`).join("")}</div><div class="rgl"></div><button class="btn" data-close style="width:100%;margin-top:22px">Close</button></div>`,"rall","All reels");
const draw=f=>{const o=st(),ok=n=>f==="all"||(f==="new"?!o.w[n]:f==="l"?o.l[n]:S.marked("reel-"+n)),H=C.map(c=>[c,c.eps.filter(ok)]).filter(c=>c[1].length);$(".rgl",d).innerHTML=H.length?H.map(([c,E])=>`<h3>${esc(c.name)}</h3><ul class="rgr">${E.map(n=>`<li><button type="button" data-n="${n}"${n===cur?' aria-current="true"':""} aria-label="Reel ${n}, ${esc(at(n).dataset.t)}${o.w[n]?", watched":""}"><img src="${new URL(`reels/img/${n}.webp`,root).href}" alt="" loading="lazy" width="720" height="1280">${o.w[n]?TK:""}</button></li>`).join("")}</ul>`).join(""):`<p class="t2" style="padding:34px 0;text-align:center">${{new:"You have watched all 29.",l:"Tap the heart on a reel, and it will be here.",s:"Tap Save on a reel, and it will be here and in your notebook."}[f]}</p>`;};draw("all");
$$("[data-f]",d).forEach(b=>b.onclick=()=>{$$("[data-f]",d).forEach(o=>o.setAttribute("aria-pressed",o===b));draw(b.dataset.f);});$(".rgl",d).onclick=e=>{const b=e.target.closest("[data-n]");if(b){const n=+b.dataset.n;d.stay=n!==cur;d.close();go(n,true);}};};
const act={quiz:()=>quiz(cur),close:()=>shut(false),again:()=>shut(true),next:()=>go(cur+1),like:()=>like(cur),share:()=>share(cur),text:()=>text(cur),more,first:()=>go(1,true),retry:()=>{const v=now();$(".re",at(cur)).hidden=true;v.bad=false;v.load();busy(cur,true);play();},
save:()=>{const x=at(cur),on=S.mark({id:"reel-"+cur,type:"Reel",title:cur+". "+x.dataset.t,url:"reels/#"+cur});paint();toast(on?"Saved in your notebook":"Removed from your notebook");}};
box.addEventListener("click",e=>{const o=e.target.closest(".ro button");if(o){const x=at(cur),pick=+o.dataset.o,ok=pick===+$(".ro",x).dataset.ok;up(s=>{s.q[cur]={pick,ok,t:Date.now()};});S.log("question","reel-"+cur);show(x,pick);$(".rn .on",x).focus({preventScroll:true});return;}const b=e.target.closest("[data-a]");if(b)return act[b.dataset.a]?.();const g=e.target.closest("[data-g]")?.dataset.g;if(g==="sound")setSound(!(sound&&!blocked));if(g==="grid")grid();if(g==="up")go(cur-1);if(g==="down")go(cur+1);if((g==="up"||g==="down")&&e.detail)D.activeElement?.blur();});
/* ---- fingers: tap, two taps, hold */
X.slice(0,LAST).forEach(x=>{const t=$(".rt",x);let id=null,x0=0,y0=0,hold=0,one=0,held=false;
const slow=()=>{clearTimeout(hold);if(held){held=false;fast=false;const v=now();if(v)v.playbackRate=pf().rate;$(".rf2").hidden=true;return true;}return false;};
t.addEventListener("pointerdown",e=>{if(e.button)return;id=e.pointerId;x0=e.clientX;y0=e.clientY;clearTimeout(hold);hold=setTimeout(()=>{const v=now();if(id===null||!v||v.paused)return;held=fast=true;v.playbackRate=2;$(".rf2").hidden=false;},420);});
t.addEventListener("pointermove",e=>{if(e.pointerId===id&&Math.hypot(e.clientX-x0,e.clientY-y0)>12&&!held){clearTimeout(hold);id=null;}});
t.addEventListener("pointercancel",()=>{id=null;slow();});t.addEventListener("pointerleave",()=>{id=null;slow();});t.addEventListener("contextmenu",e=>e.preventDefault());
t.addEventListener("pointerup",e=>{if(e.pointerId!==id)return;id=null;if(slow())return;
if($("[data-g=sound]").classList.contains("ask")&&!now()?.paused){setSound(true);return;}
if(one){clearTimeout(one);one=0;like(cur,true);const r=t.getBoundingClientRect(),h=D.createElement("div");h.className="pop";h.style.left=e.clientX-r.left+"px";h.style.top=e.clientY-r.top+"px";h.innerHTML='<svg class="ic" aria-hidden="true"><use href="#r-heart"/></svg>';t.parentElement.append(h);setTimeout(()=>h.remove(),900);return;}
one=setTimeout(()=>{one=0;flip();},240);});
t.addEventListener("click",e=>{if(e.detail===0)flip();});});
const flip=()=>{const v=now();if(!v||at(cur).classList.contains("asking"))return;v.paused?play():pause();};
/* ---- the line at the bottom */
let drag=false;X.slice(0,LAST).forEach(x=>{const r=$(".rp",x);let was=false;const p=e=>{const b=r.getBoundingClientRect();return Math.max(0,Math.min(1,(e.clientX-b.left-12)/(b.width-24)));};
r.addEventListener("pointerdown",e=>{const v=now();if(e.button||!v?.duration)return;drag=true;was=!v.paused;v.pause();r.setPointerCapture(e.pointerId);r.classList.add("drag");line(p(e));v.currentTime=p(e)*v.duration;});
r.addEventListener("pointermove",e=>{if(!drag)return;const v=now();line(p(e));if(!v.seeking)v.currentTime=p(e)*v.duration;});
const end=e=>{if(!drag)return;drag=false;r.classList.remove("drag");const v=now();if(e.type==="pointerup")v.currentTime=Math.min(p(e)*v.duration,v.duration-.05);if(was)play();else face();};r.addEventListener("pointerup",end);r.addEventListener("pointercancel",end);
r.addEventListener("keydown",e=>{const v=now(),k={Home:0,End:.99}[e.key];if(k!==undefined&&v?.duration){e.preventDefault();v.currentTime=k*v.duration;}});});
/* ---- a slow finger: the browser goes on after a flick or half a screen. Here an eighth of a screen is enough: if the picture begins to go back, it is sent on. */
{let from=0,one=false;feed.addEventListener("touchstart",e=>{one=e.touches.length===1;from=cur;},{passive:true});feed.addEventListener("touchend",()=>{if(!one||!from)return;one=false;const n=from,z=at(n).offsetTop,d=feed.scrollTop-z;if(Math.abs(d)<feed.clientHeight/8)return;setTimeout(()=>{const x=feed.scrollTop-z;if(Math.sign(x)===Math.sign(d)&&Math.abs(x)<=Math.abs(d))go(n+Math.sign(d));},50);},{passive:true});}
/* ---- the wheel: one turn or one push on a trackpad is one film, however hard it is */
{let sum=0,lock=0,last=0;feed.addEventListener("wheel",e=>{if(e.ctrlKey)return;const q=e.target.closest(".rq");if(q&&q.scrollHeight>q.clientHeight+2)return;e.preventDefault();const t=performance.now(),d=e.deltaMode?e.deltaY*30:e.deltaY,again=t-last>160||Math.abs(d)>Math.abs(sum)*1.6+30;last=t;if(t<lock||(t<lock+900&&!again)){sum=d;return;}if(again)sum=0;sum+=d;if(Math.abs(sum)>24){go(cur+Math.sign(sum));lock=t+620;sum=d;}},{passive:false});}
/* ---- keys */
const seek=s=>{const v=now();if(v?.duration)v.currentTime=Math.max(0,Math.min(v.duration-.05,v.currentTime+s));};
D.addEventListener("keydown",e=>{if(e.ctrlKey||e.metaKey||e.altKey||$("dialog[open]")||/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName))return;const k=e.key,hit=f=>{e.preventDefault();f();};if(k==="ArrowDown"||k==="PageDown"||k==="j")hit(()=>go(cur+1));else if(k==="ArrowUp"||k==="PageUp"||k==="k")hit(()=>go(cur-1));else if(k==="ArrowRight")hit(()=>seek(5));else if(k==="ArrowLeft")hit(()=>seek(-5));else if(k===" "&&!e.target.closest("button:not(.rt),a"))hit(flip);else if(k==="m")setSound(!(sound&&!blocked));else if(k==="Escape"&&at(cur)?.classList.contains("asking"))shut(false);});
D.addEventListener("visibilitychange",()=>{const v=now();if(!v)return;if(D.hidden)v.pause();else if(!stopped&&!at(cur).classList.contains("asking")&&!$("dialog[open]"))play();});
addEventListener("pagehide",()=>pool.forEach(v=>v.pause()));addEventListener("sl:change",e=>{if(e.detail==="marks"||e.detail==="reels")paint();});
addEventListener("hashchange",()=>{const n=+location.hash.slice(1);if(n>=1&&n<=LAST&&n!==cur)go(n,true);});
/* ---- begin: the reel in the address, or the one where you stopped, or the next one after it */
{const h=+location.hash.slice(1),o=st();let n=h>=1&&h<=LAST?h:o.last||1;if(!h&&o.w[n]&&n<LAST)n++;paint();aim=n;guard=performance.now()+1500;put(n);enter(n);X.forEach(x=>eye.observe(x));[60,300,900,1500].forEach(t=>setTimeout(()=>{if(aim===n)home();},t));}
