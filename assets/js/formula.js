/* A small spreadsheet formula engine: enough of Excel to learn with. */
(function(root){
"use strict";
class XErr extends Error{constructor(c,m){super(m||c);this.code=c;}}
const num=v=>{if(v===null||v===undefined||v==="")return 0;if(typeof v==="number")return v;if(typeof v==="boolean")return v?1:0;const n=Number(v);if(v!==""&&!isNaN(n))return n;throw new XErr("#VALUE!","That needs a number, but it found text: "+v);};
const colN=s=>{let n=0;for(const c of s)n=n*26+c.charCodeAt(0)-64;return n;},colS=n=>{let s="";while(n){s=String.fromCharCode(65+(n-1)%26)+s;n=Math.floor((n-1)/26);}return s;};
function lex(s){const T=[];let i=0;const re=/\s+|"(?:[^"]|"")*"|\$?[A-Za-z]{1,2}\$?\d{1,4}(?![A-Za-z0-9_(.])|\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+|[A-Za-z][A-Za-z0-9._]*|<=|>=|<>|[-+*\/^&=<>(),:%;]/y;
 while(i<s.length){re.lastIndex=i;const m=re.exec(s);if(!m)throw new XErr("#NAME?","I can't read this part: "+s.slice(i));i=re.lastIndex;const t=m[0];if(!t.trim())continue;
  if(t[0]==='"')T.push({t:"s",v:t.slice(1,-1).replace(/""/g,'"')});else if(/^[\d.]/.test(t))T.push({t:"n",v:parseFloat(t)});else if(/^\$?[A-Za-z]{1,2}\$?\d+$/.test(t))T.push({t:"c",v:t.replace(/\$/g,"").toUpperCase()});else if(/^[A-Za-z]/.test(t))T.push({t:"f",v:t.toUpperCase()});else T.push({t:t===";"?",":t});}
 return T;}
class Rng{constructor(rows){this.rows=rows;}get flat(){return this.rows.flat();}}
const flat=a=>a.flatMap(x=>x instanceof Rng?x.flat:[x]);
const nums=a=>{const o=[];for(const x of a){if(x instanceof Rng){for(const v of x.flat)if(typeof v==="number")o.push(v);}else o.push(num(x));}return o;};
const rng=x=>{if(!(x instanceof Rng))throw new XErr("#VALUE!","This function needs a range such as B2:B10.");return x;};
function crit(c){let op="=",v=c;if(typeof c==="string"){const m=/^(<=|>=|<>|=|<|>)(.*)$/.exec(c);if(m){op=m[1];v=m[2];}}
 const n=typeof v==="number"?v:(v!==""&&!isNaN(Number(v))?Number(v):null);
 if(n!==null){return x=>{const y=typeof x==="number"?x:null;if(y===null)return op==="<>";return op==="="?y===n:op==="<>"?y!==n:op==="<"?y<n:op===">"?y>n:op==="<="?y<=n:y>=n;};}
 const re=new RegExp("^"+String(v).replace(/[.+^${}()|[\]\\]/g,"\\$&").replace(/\*/g,".*").replace(/\?/g,".")+"$","i");return x=>{const s=x===null||x===undefined?"":String(x);const e=re.test(s);return op==="<>"?!e:e;};}
function match(v,r,mode){const a=rng(r).flat;if(mode===undefined||mode===1){let k=-1;for(let i=0;i<a.length;i++)if(typeof a[i]===typeof v&&a[i]<=v)k=i;if(k<0)throw new XErr("#N/A","No match found.");return k;}
 const k=a.findIndex(x=>typeof v==="string"&&typeof x==="string"?x.toLowerCase()===v.toLowerCase():x===v);if(k<0)throw new XErr("#N/A","No match found for "+v+".");return k;}
const mean=a=>{if(!a.length)throw new XErr("#DIV/0!","There are no numbers to average.");return a.reduce((p,q)=>p+q,0)/a.length;};
const ifs=(a,sumFirst)=>{const base=rng(a[0]);const n=base.flat.length;const keep=Array(n).fill(true);for(let i=sumFirst?1:0;i<a.length;i+=2){const r=rng(a[i]).flat,f=crit(a[i+1]);if(r.length!==n)throw new XErr("#VALUE!","The ranges must be the same size.");r.forEach((x,j)=>{if(!f(x))keep[j]=false;});}return keep;};
const F={
 SUM:a=>nums(a).reduce((p,q)=>p+q,0),AVERAGE:a=>mean(nums(a)),MIN:a=>Math.min(...nums(a)),MAX:a=>Math.max(...nums(a)),
 MEDIAN:a=>{const x=nums(a).sort((p,q)=>p-q),n=x.length;if(!n)throw new XErr("#NUM!");return n%2?x[(n-1)/2]:(x[n/2-1]+x[n/2])/2;},
 COUNT:a=>flat(a).filter(x=>typeof x==="number").length,COUNTA:a=>flat(a).filter(x=>x!==null&&x!==undefined&&x!=="").length,COUNTBLANK:a=>flat(a).filter(x=>x===null||x===undefined||x==="").length,
 "STDEV.S":a=>{const x=nums(a),m=mean(x);if(x.length<2)throw new XErr("#DIV/0!");return Math.sqrt(x.reduce((p,q)=>p+(q-m)**2,0)/(x.length-1));},
 COUNTIF:a=>{const f=crit(a[1]);return rng(a[0]).flat.filter(f).length;},
 SUMIF:a=>{const f=crit(a[1]),r=rng(a[0]).flat,s=a[2]?rng(a[2]).flat:r;return r.reduce((p,x,i)=>p+(f(x)&&typeof s[i]==="number"?s[i]:0),0);},
 AVERAGEIF:a=>{const f=crit(a[1]),r=rng(a[0]).flat,s=a[2]?rng(a[2]).flat:r;return mean(s.filter((v,i)=>f(r[i])&&typeof v==="number"));},
 COUNTIFS:a=>ifs(a,false).filter(Boolean).length,SUMIFS:a=>{const k=ifs(a,true);return a[0].flat.reduce((p,x,i)=>p+(k[i]&&typeof x==="number"?x:0),0);},AVERAGEIFS:a=>{const k=ifs(a,true);return mean(a[0].flat.filter((x,i)=>k[i]&&typeof x==="number"));},
 ROUND:a=>{const p=10**num(a[1]||0),v=num(a[0])*p;return Math.sign(v)*Math.round(Math.abs(v)+1e-9)/p;},ABS:a=>Math.abs(num(a[0])),SQRT:a=>Math.sqrt(num(a[0])),
 LARGE:a=>{const x=nums([a[0]]).sort((p,q)=>q-p),k=num(a[1]);if(k<1||k>x.length)throw new XErr("#NUM!","There is no item number "+k+".");return x[k-1];},SMALL:a=>{const x=nums([a[0]]).sort((p,q)=>p-q),k=num(a[1]);if(k<1||k>x.length)throw new XErr("#NUM!","There is no item number "+k+".");return x[k-1];},
 RANK:a=>{const v=num(a[0]),x=nums([a[1]]),o=a[2]?num(a[2]):0;return 1+x.filter(y=>o?y<v:y>v).length;},
 INDEX:a=>{const r=rng(a[0]).rows;let i=num(a[1]),j=a[2]===undefined?1:num(a[2]);if(r.length===1&&a[2]===undefined){j=i;i=1;}if(!r[i-1]||r[i-1][j-1]===undefined)throw new XErr("#REF!","That position is outside the range.");return r[i-1][j-1];},
 MATCH:a=>1+match(a[0],a[1],a[2]===undefined?1:num(a[2])),
 VLOOKUP:a=>{const r=rng(a[1]).rows,k=match(a[0],new Rng(r.map(x=>[x[0]])),a[3]===undefined||num(a[3])?1:0);const c=num(a[2]);if(c>r[0].length)throw new XErr("#REF!");return r[k][c-1];},
 XLOOKUP:a=>{let k;try{k=match(a[0],a[1],0);}catch(e){if(a[3]!==undefined)return a[3];throw e;}return rng(a[2]).flat[k];},
 AND:a=>flat(a).every(x=>!!x),OR:a=>flat(a).some(x=>!!x),NOT:a=>!a[0],RAND:()=>Math.random(),RANDBETWEEN:a=>{const l=Math.ceil(num(a[0])),h=Math.floor(num(a[1]));return l+Math.floor(Math.random()*(h-l+1));},
 LEN:a=>String(a[0]??"").length,UPPER:a=>String(a[0]).toUpperCase(),SUMPRODUCT:a=>{const r=a.map(x=>rng(x).flat);return r[0].reduce((p,_,i)=>p+r.reduce((q,x)=>q*(typeof x[i]==="number"?x[i]:0),1),0);},
 TRUE:()=>true,FALSE:()=>false};
const qt=(a,p)=>{const x=nums([a]).sort((u,v)=>u-v);if(!x.length)throw new XErr("#NUM!");const k=(x.length-1)*p,i=Math.floor(k);return x[i]+(x[Math.min(i+1,x.length-1)]-x[i])*(k-i);},phi=z=>{const t=1/(1+.2316419*Math.abs(z)),d=Math.exp(-z*z/2)/2.5066282746310002,p=d*t*(.319381530+t*(-.356563782+t*(1.781477937+t*(-1.821255978+t*1.330274429))));return z>=0?1-p:p;},fact=n=>{let r=1;for(let i=2;i<=n;i++)r*=i;return r;};
Object.assign(F,{"STDEV.P":a=>{const x=nums(a),m=mean(x);return Math.sqrt(x.reduce((p,q)=>p+(q-m)**2,0)/x.length);},"VAR.P":a=>F["STDEV.P"](a)**2,"VAR.S":a=>F["STDEV.S"](a)**2,"QUARTILE.INC":a=>qt(a[0],num(a[1])/4),"PERCENTILE.INC":a=>qt(a[0],num(a[1])),EXP:a=>Math.exp(num(a[0])),FACT:a=>fact(num(a[0])),POWER:a=>num(a[0])**num(a[1]),STANDARDIZE:a=>(num(a[0])-num(a[1]))/num(a[2]),
"POISSON.DIST":a=>{const k=Math.floor(num(a[0])),l=num(a[1]),f=j=>Math.exp(-l)*l**j/fact(j);if(!a[2])return f(k);let s=0;for(let j=0;j<=k;j++)s+=f(j);return s;},"BINOM.DIST":a=>{const k=num(a[0]),n=num(a[1]),p=num(a[2]),f=j=>fact(n)/fact(j)/fact(n-j)*p**j*(1-p)**(n-j);if(!a[3])return f(k);let s=0;for(let j=0;j<=k;j++)s+=f(j);return s;},"NORM.DIST":a=>{const z=(num(a[0])-num(a[1]))/num(a[2]);return a[3]?phi(z):Math.exp(-z*z/2)/(num(a[2])*2.5066282746310002);},"NORM.S.DIST":a=>a[1]?phi(num(a[0])):Math.exp(-(num(a[0])**2)/2)/2.5066282746310002});
const lg=x=>{const g=[76.18009172947146,-86.50532032941677,24.01409824083091,-1.231739572450155,.001208650973866179,-.000005395239384953];let y=x,t=x+5.5;t-=(x+.5)*Math.log(t);let r=1.000000000190015;for(const c of g)r+=c/++y;return -t+Math.log(2.5066282746310005*r/x);},ibeta=(x,a,b)=>{if(x<=0)return 0;if(x>=1)return 1;const f=Math.exp(lg(a+b)-lg(a)-lg(b)+a*Math.log(x)+b*Math.log(1-x));if(x>(a+1)/(a+b+2))return 1-ibeta(1-x,b,a);let c=1,d=1-(a+b)*x/(a+1);if(Math.abs(d)<1e-30)d=1e-30;d=1/d;let h=d;for(let m=1;m<300;m++){let e=m*(b-m)*x/((a+2*m-1)*(a+2*m));d=1+e*d;c=1+e/c;d=1/(Math.abs(d)<1e-30?1e-30:d);if(Math.abs(c)<1e-30)c=1e-30;h*=d*c;e=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1+e*d;c=1+e/c;d=1/(Math.abs(d)<1e-30?1e-30:d);if(Math.abs(c)<1e-30)c=1e-30;const q=d*c;h*=q;if(Math.abs(q-1)<1e-12)break;}return f*h/a;},t2=(t,v)=>ibeta(v/(v+t*t),v/2,.5);
Object.assign(F,{"T.DIST.2T":a=>{const t=num(a[0]);if(t<0)throw new XErr("#NUM!","T.DIST.2T needs a positive t. Wrap it in ABS( ).");return t2(t,num(a[1]));},"T.INV.2T":a=>{const p=num(a[0]),v=num(a[1]);let l=0,h=1e4;for(let i=0;i<200;i++){const m=(l+h)/2;t2(m,v)>p?l=m:h=m;}return (l+h)/2;},COMBIN:a=>{const n=num(a[0]),k=num(a[1]);let r=1;for(let i=1;i<=k;i++)r=r*(n-k+i)/i;return Math.round(r);},ISEVEN:a=>Math.floor(num(a[0]))%2===0,"CONFIDENCE.T":a=>F["T.INV.2T"]([a[0],num(a[2])-1])*num(a[1])/Math.sqrt(num(a[2]))});
const xy=a=>{const p=rng(a[0]).flat,q=rng(a[1]).flat;if(p.length!==q.length)throw new XErr("#N/A","Both ranges must have the same number of cells.");const u=[],v=[];p.forEach((x,i)=>{if(typeof x==="number"&&typeof q[i]==="number"){u.push(x);v.push(q[i]);}});if(u.length<2)throw new XErr("#DIV/0!","These ranges need at least two pairs of numbers.");const m=mean(u),n=mean(v);let s=0,t=0,w=0;u.forEach((x,i)=>{s+=(x-m)*(v[i]-n);t+=(x-m)**2;w+=(v[i]-n)**2;});return {s,t,w,m,n,k:u.length};};
Object.assign(F,{CORREL:a=>{const q=xy(a);if(!q.t||!q.w)throw new XErr("#DIV/0!","One column never changes.");return q.s/Math.sqrt(q.t*q.w);},SLOPE:a=>{const q=xy(a);if(!q.w)throw new XErr("#DIV/0!");return q.s/q.w;},INTERCEPT:a=>{const q=xy(a);if(!q.w)throw new XErr("#DIV/0!");return q.m-q.s/q.w*q.n;},RSQ:a=>F.CORREL(a)**2,STEYX:a=>{const q=xy(a);return Math.sqrt((q.t-q.s*q.s/q.w)/(q.k-2));},LN:a=>{const v=num(a[0]);if(v<=0)throw new XErr("#NUM!","LN needs a number above zero.");return Math.log(v);},LOG10:a=>{const v=num(a[0]);if(v<=0)throw new XErr("#NUM!","LOG10 needs a number above zero.");return Math.log10(v);},SUMSQ:a=>nums(a).reduce((p,q)=>p+q*q,0)});F.PEARSON=F.CORREL;
F.QUARTILE=F["QUARTILE.INC"];F.STDEV=F["STDEV.S"];F["RANK.EQ"]=F.RANK;
function evaluate(src,get){ // get(ref)->value
 const T=lex(src);let p=0;const pk=()=>T[p]&&T[p].t,eat=t=>{if(pk()!==t)throw new XErr("#NAME?",t===")"?"A closing bracket ) is missing.":"Something is missing near the end.");return T[p++];};
 const cmp=()=>{let l=cat();while(["=","<>","<",">","<=",">="].includes(pk())){const o=T[p++].t,r=cat();const a=typeof l==="string"?l.toLowerCase():l??0,b=typeof r==="string"?r.toLowerCase():r??0;l=o==="="?a===b:o==="<>"?a!==b:o==="<"?a<b:o===">"?a>b:o==="<="?a<=b:a>=b;}return l;};
 const cat=()=>{let l=add();while(pk()==="&"){p++;l=String(l??"")+String(add()??"");}return l;};
 const add=()=>{let l=mul();while(pk()==="+"||pk()==="-"){const o=T[p++].t,r=mul();l=o==="+"?num(l)+num(r):num(l)-num(r);}return l;};
 const mul=()=>{let l=pow();while(pk()==="*"||pk()==="/"){const o=T[p++].t,r=pow();if(o==="/"&&num(r)===0)throw new XErr("#DIV/0!","You can't divide by zero or by an empty cell.");l=o==="*"?num(l)*num(r):num(l)/num(r);}return l;};
 const pow=()=>{let l=un();while(pk()==="^"){p++;l=Math.pow(num(l),num(un()));}return l;};
 const un=()=>{if(pk()==="-"){p++;return -num(un());}if(pk()==="+"){p++;return un();}let v=atom();while(pk()==="%"){p++;v=num(v)/100;}return v;};
 const atom=()=>{const t=T[p];if(!t)throw new XErr("#NAME?","The formula stops too early.");
  if(t.t==="n"||t.t==="s"){p++;return t.v;}
  if(t.t==="("){p++;const v=cmp();eat(")");return v;}
  if(t.t==="c"){p++;if(pk()===":"){p++;const e=eat("c");return range(t.v,e.v);}return get(t.v);}
  if(t.t==="f"){p++;if(t.v==="TRUE"&&pk()!=="(")return true;if(t.v==="FALSE"&&pk()!=="(")return false;if(pk()!=="(")throw new XErr("#NAME?",'"'+t.v+'" is not a cell or a function. Text needs quotation marks.');p++;
   if(t.v==="IF"||t.v==="IFERROR"){const s=p;if(t.v==="IFERROR"){let v,bad=false;try{v=cmp();}catch(e){bad=true;p=s;skip();}eat(",");const q=p;if(bad){v=cmp();}else skip();eat(")");return v;}
     const c=cmp();eat(",");let r;if(c){r=cmp();if(pk()===","){p++;skip();}}else{skip();r=false;if(pk()===","){p++;r=cmp();}}eat(")");return r;}
   const a=[];if(pk()!==")"){a.push(cmp());while(pk()===","){p++;a.push(cmp());}}eat(")");const f=F[t.v];if(!f)throw new XErr("#NAME?","This practice sheet doesn't know the function "+t.v+".");return f(a);}
  throw new XErr("#NAME?","I didn't expect “"+t.t+"” here.");};
 const skip=()=>{let d=0;while(T[p]&&!(d===0&&(T[p].t===","||T[p].t===")"))){if(T[p].t==="(")d++;if(T[p].t===")")d--;p++;}};
 const range=(a,b)=>{const A=/([A-Z]+)(\d+)/.exec(a),B=/([A-Z]+)(\d+)/.exec(b);const c0=Math.min(colN(A[1]),colN(B[1])),c1=Math.max(colN(A[1]),colN(B[1])),r0=Math.min(+A[2],+B[2]),r1=Math.max(+A[2],+B[2]);const R=[];for(let r=r0;r<=r1;r++){const w=[];for(let c=c0;c<=c1;c++)w.push(get(colS(c)+r));R.push(w);}return new Rng(R);};
 if(!T.length)throw new XErr("#NAME?","Type a formula after the = sign.");const v=cmp();if(p<T.length)throw new XErr("#NAME?","There is something extra at the end of the formula.");if(v instanceof Rng)throw new XErr("#VALUE!","A range alone can't fit in one cell. Wrap it in a function such as SUM.");return v;}
function sheet(cells){ // cells: {A1: value | "=formula"}
 const S={cells,cache:{},busy:{}};S.get=ref=>{const raw=cells[ref];if(typeof raw!=="string"||raw[0]!=="=")return raw===undefined?null:raw;if(ref in S.cache){const c=S.cache[ref];if(c instanceof XErr)throw c;return c;}
  if(S.busy[ref])throw new XErr("#REF!","This formula uses its own cell, so it goes round in circles.");S.busy[ref]=true;try{return S.cache[ref]=evaluate(raw.slice(1),S.get);}catch(e){const x=e instanceof XErr?e:new XErr("#ERROR",e.message);S.cache[ref]=x;throw x;}finally{S.busy[ref]=false;}};return S;}
root.Formula={fn:F,evaluate,sheet,colS,colN,XErr};
})(typeof window!=="undefined"?window:globalThis);
if(typeof module!=="undefined")module.exports=globalThis.Formula;
