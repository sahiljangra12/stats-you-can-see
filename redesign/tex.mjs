/* LaTeX to HTML at build time, with the KaTeX file that the lessons already use. Reads a JSON list from stdin. */
import {createRequire} from "module";const k=createRequire(import.meta.url)("../assets/vendor/katex/katex.min.js");let s="";for await(const c of process.stdin)s+=c;
process.stdout.write(JSON.stringify(JSON.parse(s).map(([t,d])=>k.renderToString(t,{displayMode:d,throwOnError:true,output:"htmlAndMathml"}))));
