/* Search on the pages with long lists. */
import {$,$$} from "../../sl/js/app.js";
const wire=(inp,items,out,word,extra=()=>true)=>{const i=$(inp);if(!i)return;const f=()=>{const w=i.value.toLowerCase().trim().split(/\s+/).filter(Boolean);let n=0;const L=$$(items);L.forEach(e=>{const on=w.every(x=>e.dataset.w.includes(x))&&extra(e);e.hidden=!on;n+=on;});$(out).textContent=n===L.length?"":n?`${n} ${n===1?word[0]:word[1]} found`:"Nothing found. Try a shorter word.";$$("#bl h2").forEach(h=>h.hidden=!$$("li",h.nextElementSibling).some(l=>!l.hidden));};i.oninput=f;return f;};
wire("#cq","#cl li,#ol li","#cn",["concept","concepts"]);
let dom="";const fd=wire("#dq",".ds","#dn",["source","sources"],e=>!dom||e.dataset.d===dom);$$("#dd button").forEach(b=>b.onclick=()=>{dom=b.dataset.d;$$("#dd button").forEach(x=>x.setAttribute("aria-pressed",x===b));fd();});
const bf=$("#bf"),fb=wire("#bq",".books li","#bn",["book","books"],e=>!bf.checked||e.dataset.free==="1");if(bf)bf.onchange=fb;
