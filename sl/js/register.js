import {$,$$} from "./app.js";
const q=$("#ds-q"),A=$$(".ds"),n=$("#ds-n"),go=()=>{const w=q.value.toLowerCase().trim().split(/\s+/).filter(Boolean);let k=0;A.forEach(d=>{const on=w.every(x=>d.dataset.t.includes(x));d.hidden=!on;k+=on;});n.textContent=w.length?`${k} of ${A.length} datasets`:`${A.length} datasets`;};q.oninput=go;
const at=()=>{const d=location.hash.length>1&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(d&&d.classList.contains("ds")){d.open=true;d.scrollIntoView({block:"start"});}};addEventListener("hashchange",at);at();
