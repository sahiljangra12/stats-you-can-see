/* Code boxes: Python (Pyodide) and R (webR) running in the reader's own browser. */
(function(){
const BASE=new URL("../../",document.currentScript.src).href;let cbs={},n=0,W=null,pyState="off";
const esc=s=>String(s).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));
function py(){if(W)return W;W=new Worker(BASE+"assets/js/py-worker.js",{type:"module"});W.onmessage=m=>{const d=m.data;if(d.t==="status")for(const k in cbs)cbs[k].status(d.msg);if(d.t==="ready")pyState="on";if(d.t==="done"&&cbs[d.id]){const c=cbs[d.id];delete cbs[d.id];c.done(d);}};W.onerror=e=>{for(const k in cbs)cbs[k].done({err:"Python could not start. Check your internet connection and try again."});cbs={};W=null;};return W;}
const runPy=(code,files,check,status)=>new Promise(done=>{const id=++n;cbs[id]={done,status};status(pyState==="on"?"Running…":"Starting Python… the first time takes a few seconds.");py().postMessage({t:"run",id,code,files,check});});
function stopPy(){if(W){W.terminate();W=null;pyState="off";for(const k in cbs)cbs[k].done({err:"Stopped."});cbs={};}}
let R=null;const rHave=new Set();
async function runR(code,files,check,status){
 try{if(!R){status("Starting R… the first time takes a few seconds.");R=(async()=>{const m=await import("https://webr.r-wasm.org/v0.6.1/webr.mjs");const w=new m.WebR({channelType:m.ChannelType.PostMessage});await w.init();return w;})();}
  const w=await R;for(const f of files){if(rHave.has(f.name))continue;status("Opening "+f.name+"…");const r=await fetch(f.url);if(!r.ok)throw new Error("Could not open "+f.name);await w.FS.writeFile("/home/web_user/"+f.name,new Uint8Array(await r.arrayBuffer()));rHave.add(f.name);}
  status("Running…");const sh=await new w.Shelter();try{const env=await new sh.REnvironment({});let out="",figs=[],err=null,pass=null;
   try{const c=await sh.captureR(code,{env,withAutoprint:true,captureStreams:true,captureConditions:false,captureGraphics:{width:760,height:450,bg:"white",pointsize:13}});out=c.output.filter(x=>x.type==="stdout"||x.type==="stderr").map(x=>x.data).join("\n");figs=c.images||[];}catch(e){err="Something went wrong:\n"+String(e.message||e);}
   if(!err&&check){try{pass=await w.evalRBoolean("isTRUE(all("+check+"))",{env});}catch(e){pass=false;}}
   return {out,figs,err,pass};}finally{await sh.purge();}}
 catch(e){if(!rHave.size)R=null;return {err:"R could not start. Check your internet connection and try again.\n"+String(e.message||e)};}}
function mount(box){
 const lang=box.dataset.lang,src=box.querySelector("textarea"),start=src.value.replace(/^\n/,"").replace(/\s+$/,""),check=box.dataset.check||"",files=(box.dataset.files||"").split(",").filter(Boolean).map(p=>({name:p.split("/").pop(),url:BASE+"data/"+p})),sol=box.dataset.solution||"";
 const bar=document.createElement("div");bar.className="lab-bar";bar.innerHTML=`<span class="lab-lang">${lang==="r"?"R":"Python"}</span><span class="lab-msg" role="status"></span><button class="btn small ghost" data-a="reset">Reset</button>${sol?'<button class="btn small ghost" data-a="sol">Show answer</button>':""}<button class="btn small" data-a="run">Run</button>`;
 const out=document.createElement("div");out.className="lab-out";out.hidden=true;src.before(bar);src.after(out);
 const cm=CodeMirror.fromTextArea(src,{mode:lang==="r"?"r":"python",lineNumbers:true,matchBrackets:true,indentUnit:lang==="r"?2:4,viewportMargin:Infinity,lineWrapping:matchMedia("(max-width:700px)").matches,inputStyle:"contenteditable",extraKeys:{"Ctrl-Enter":()=>go(),"Cmd-Enter":()=>go(),Tab:c=>c.somethingSelected()?c.indentSelection("add"):c.replaceSelection(" ".repeat(c.getOption("indentUnit"))),"Shift-Tab":c=>c.indentSelection("subtract"),Esc:c=>c.getInputField().blur()}});
 cm.setValue(start);cm.getInputField().setAttribute("aria-label",(lang==="r"?"R":"Python")+" code editor. Press Escape to leave.");const msg=bar.querySelector(".lab-msg"),rb=bar.querySelector('[data-a="run"]');let busy=false;
 async function go(){if(busy){if(lang==="python")stopPy();return;}busy=true;box.classList.add("busy");rb.textContent=lang==="python"?"Stop":"Running";rb.disabled=lang==="r";const st=s=>msg.textContent=s;
  const d=await (lang==="r"?runR:runPy)(cm.getValue(),files,check,st);busy=false;box.classList.remove("busy");rb.textContent="Run";rb.disabled=false;msg.textContent="";out.hidden=false;out.innerHTML="";
  if(d.out&&d.out.trim())out.insertAdjacentHTML("beforeend",`<pre>${esc(d.out.replace(/\s+$/,""))}</pre>`);if(d.html)out.insertAdjacentHTML("beforeend",`<div class="df-wrap" tabindex="0">${d.html}</div>`);if(d.text)out.insertAdjacentHTML("beforeend",`<pre>${esc(d.text)}</pre>`);
  for(const f of d.figs||[]){if(typeof f==="string"){const i=new Image();i.alt="Chart made by your code";i.src="data:image/png;base64,"+f;out.append(i);}else{const c=document.createElement("canvas");c.width=f.width;c.height=f.height;c.getContext("2d").drawImage(f,0,0);c.setAttribute("role","img");c.setAttribute("aria-label","Chart made by your code");out.append(c);}}
  if(d.err)out.insertAdjacentHTML("beforeend",`<pre class="err">${esc(d.err)}</pre>`);
  if(d.pass===true){out.insertAdjacentHTML("beforeend",'<p class="ok">Correct. Well done.</p>');box.dispatchEvent(new CustomEvent("solved",{bubbles:true}));}else if(d.pass===false)out.insertAdjacentHTML("beforeend",'<p class="no">Not yet. Check the task and try again.</p>');
  if(!out.childElementCount)out.innerHTML='<p class="quiet">It ran, but there is nothing to show. Write a name on the last line to see its value.</p>';box.dataset.ran=d.err?"error":"ok";box.dispatchEvent(new CustomEvent("ran",{bubbles:true}));}
 bar.onclick=e=>{const a=e.target.dataset.a;if(a==="run")go();if(a==="reset"){cm.setValue(start);out.hidden=true;}if(a==="sol"){cm.setValue(sol);}};box.lab={cm,go};}
const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!e.target.lab){seen.unobserve(e.target);mount(e.target);}}),{rootMargin:"500px"});
window.Labs={scan(r=document){r.querySelectorAll(".lab").forEach(b=>{if(!b.lab)seen.observe(b);});}};
document.addEventListener("DOMContentLoaded",()=>Labs.scan());
})();
