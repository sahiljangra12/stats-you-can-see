import {$$,copy} from "./app.js";import * as S from "./store.js";
$$("[data-copy]").forEach(b=>b.onclick=()=>copy(b.previousElementSibling.textContent));
$$("[data-tp]").forEach(e=>{const n=S.track(e.dataset.tp)+S.track(e.dataset.tp+"-2");if(n)e.textContent=` · ${n} of ${e.dataset.of} done`;});
