/* Pure statistical calculations. No page code here. Tested against SciPy in redesign/tests/stats.test.mjs */
export const sum=a=>{let s=0,c=0;for(const x of a){const y=x-c,t=s+y;c=t-s-y;s=t;}return s;};
export const mean=a=>a.length?sum(a)/a.length:NaN;
export const sorted=a=>Float64Array.from(a).sort();
export const quantile=(a,p,isSorted)=>{const s=isSorted?a:sorted(a),n=s.length;if(!n)return NaN;const h=(n-1)*p,i=Math.floor(h);return i+1<n?s[i]+(h-i)*(s[i+1]-s[i]):s[i];};
export const median=a=>quantile(a,.5);
export const variance=(a,ddof=1)=>{const m=mean(a),n=a.length;return n>ddof?sum(a.map(x=>(x-m)**2))/(n-ddof):NaN;};
export const sd=(a,ddof=1)=>Math.sqrt(variance(a,ddof));
export const iqr=a=>quantile(a,.75)-quantile(a,.25);
/* random numbers that can be repeated: mulberry32 */
export const rng=seed=>{let a=(seed>>>0)||1;const r=()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};r.normal=(m=0,s=1)=>{let u;do u=r();while(u<=1e-12);return m+s*Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*r());};r.int=n=>Math.floor(r()*n);r.exp=(m=1)=>-m*Math.log(1-r());return r;};
export const shuffle=(a,r)=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=r.int(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;};
/* special functions */
const LG=[676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7];
export const lgamma=x=>{if(x<.5)return Math.log(Math.PI/Math.abs(Math.sin(Math.PI*x)))-lgamma(1-x);x--;let a=.99999999999980993;const t=x+7.5;LG.forEach((g,i)=>a+=g/(x+i+1));return .5*Math.log(2*Math.PI)+(x+.5)*Math.log(t)-t+Math.log(a);};
export const gammaP=(a,x)=>{if(x<=0)return 0;if(x<a+1){let s=1/a,t=s;for(let n=1;n<2000;n++){t*=x/(a+n);s+=t;if(Math.abs(t)<Math.abs(s)*1e-16)break;}return s*Math.exp(-x+a*Math.log(x)-lgamma(a));}let b=x+1-a,c=1e300,d=1/b,h=d;for(let i=1;i<2000;i++){const an=-i*(i-a);b+=2;d=an*d+b;if(Math.abs(d)<1e-300)d=1e-300;c=b+an/c;if(Math.abs(c)<1e-300)c=1e-300;d=1/d;const e=d*c;h*=e;if(Math.abs(e-1)<1e-16)break;}return 1-Math.exp(-x+a*Math.log(x)-lgamma(a))*h;};
export const betaI=(x,a,b)=>{if(x<=0)return 0;if(x>=1)return 1;const f=Math.exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*Math.log(x)+b*Math.log(1-x));const cf=(x,a,b)=>{let c=1,d=1-(a+b)*x/(a+1);if(Math.abs(d)<1e-300)d=1e-300;d=1/d;let h=d;for(let m=1;m<500;m++){const m2=2*m;let q=m*(b-m)*x/((a+m2-1)*(a+m2));d=1+q*d;if(Math.abs(d)<1e-300)d=1e-300;c=1+q/c;if(Math.abs(c)<1e-300)c=1e-300;d=1/d;h*=d*c;q=-(a+m)*(a+b+m)*x/((a+m2)*(a+m2+1));d=1+q*d;if(Math.abs(d)<1e-300)d=1e-300;c=1+q/c;if(Math.abs(c)<1e-300)c=1e-300;d=1/d;const e=d*c;h*=e;if(Math.abs(e-1)<1e-15)break;}return h;};return x<(a+1)/(a+b+2)?f*cf(x,a,b)/a:1-f*cf(1-x,b,a)/b;};
/* distributions */
export const normPdf=(x,m=0,s=1)=>Math.exp(-.5*((x-m)/s)**2)/(s*Math.sqrt(2*Math.PI));
export const normCdf=(x,m=0,s=1)=>{const z=(x-m)/s,p=.5*gammaP(.5,z*z/2);return z>=0?.5+p:.5-p;};
const bis=(f,lo,hi)=>{for(let i=0;i<200;i++){const m=(lo+hi)/2;f(m)<0?lo=m:hi=m;if(hi-lo<1e-13*Math.max(1,Math.abs(m)))break;}return (lo+hi)/2;};
export const normInv=p=>p<=0?-Infinity:p>=1?Infinity:bis(z=>normCdf(z)-p,-40,40);
export const tCdf=(t,v)=>{const p=.5*betaI(v/(v+t*t),v/2,.5);return t>0?1-p:p;};
export const tInv=(p,v)=>bis(t=>tCdf(t,v)-p,-1e3,1e3);
export const chi2Sf=(x,k)=>1-gammaP(k/2,x/2);
export const fSf=(f,a,b)=>betaI(b/(b+a*f),b/2,a/2);
export const choose=(n,k)=>k<0||k>n?0:Math.round(Math.exp(lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)));
export const binomPmf=(k,n,p)=>k<0||k>n?0:p===0?+(k===0):p===1?+(k===n):Math.exp(lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)+k*Math.log(p)+(n-k)*Math.log(1-p));
export const poisPmf=(k,l)=>l===0?+(k===0):Math.exp(k*Math.log(l)-l-lgamma(k+1));
/* two variables */
export const linreg=(x,y)=>{const n=x.length,mx=mean(x),my=mean(y),sxx=sum(x.map(v=>(v-mx)**2)),syy=sum(y.map(v=>(v-my)**2)),sxy=sum(x.map((v,i)=>(v-mx)*(y[i]-my)));const b=sxy/sxx,a=my-b*mx,sse=Math.max(0,sum(x.map((v,i)=>(y[i]-a-b*v)**2))),s=n>2?Math.sqrt(sse/(n-2)):NaN,se=s/Math.sqrt(sxx),t=b/se;return {n,a,b,r:sxy/Math.sqrt(sxx*syy),sse,s,se,t,p:n>2?2*(1-tCdf(Math.abs(t),n-2)):NaN,mx,my,sxx};};
export const pearson=(x,y)=>linreg(x,y).r;
export const ranks=a=>{const o=a.map((v,i)=>[v,i]).sort((p,q)=>p[0]-q[0]),r=Array(a.length);for(let i=0;i<o.length;){let j=i;while(j<o.length&&o[j][0]===o[i][0])j++;for(let k=i;k<j;k++)r[o[k][1]]=(i+j+1)/2;i=j;}return r;};
export const spearman=(x,y)=>pearson(ranks(x),ranks(y));
/* tests */
export const welch=(a,b)=>{const va=variance(a)/a.length,vb=variance(b)/b.length,se=Math.sqrt(va+vb),d=mean(a)-mean(b),t=d/se,df=(va+vb)**2/(va*va/(a.length-1)+vb*vb/(b.length-1)),q=tInv(.975,df);return {d,se,t,df,p:2*(1-tCdf(Math.abs(t),df)),lo:d-q*se,hi:d+q*se};};
export const pooled=(a,b)=>{const df=a.length+b.length-2,s2=((a.length-1)*variance(a)+(b.length-1)*variance(b))/df,se=Math.sqrt(s2*(1/a.length+1/b.length)),d=mean(a)-mean(b),t=d/se;return {d,se,t,df,p:2*(1-tCdf(Math.abs(t),df))};};
export const oneSample=(a,m0=0)=>{const se=sd(a)/Math.sqrt(a.length),d=mean(a)-m0,t=d/se,df=a.length-1,q=tInv(.975,df);return {d,se,t,df,p:2*(1-tCdf(Math.abs(t),df)),lo:mean(a)-q*se,hi:mean(a)+q*se};};
export const anova=gs=>{const all=gs.flat(),m=mean(all),k=gs.length,n=all.length,ssb=sum(gs.map(g=>g.length*(mean(g)-m)**2)),ssw=sum(gs.map(g=>{const q=mean(g);return sum(g.map(v=>(v-q)**2));})),f=(ssb/(k-1))/(ssw/(n-k));return {f,df1:k-1,df2:n-k,p:fSf(f,k-1,n-k),eta2:ssb/(ssb+ssw)};};
export const chi2=T=>{const R=T.map(sum),C=T[0].map((_,j)=>sum(T.map(r=>r[j]))),N=sum(R);let x=0,mn=Infinity;T.forEach((r,i)=>r.forEach((o,j)=>{const e=R[i]*C[j]/N;mn=Math.min(mn,e);x+=(o-e)**2/e;}));const df=(R.length-1)*(C.length-1);return {x,df,p:chi2Sf(x,df),minExpected:mn,v:Math.sqrt(x/(N*Math.min(R.length-1,C.length-1)))};};
export const propDiff=(x1,n1,x2,n2)=>{const a=x1/n1,b=x2/n2,d=a-b,se=Math.sqrt(a*(1-a)/n1+b*(1-b)/n2),p=(x1+x2)/(n1+n2),z=d/Math.sqrt(p*(1-p)*(1/n1+1/n2));return {a,b,d,se,lo:d-1.959964*se,hi:d+1.959964*se,z,p:2*(1-normCdf(Math.abs(z)))};};
/* power of a two-sided z test for a difference of d standard deviations, n in each group */
export const power2=(d,n,alpha=.05)=>{const z=normInv(1-alpha/2),q=Math.abs(d)*Math.sqrt(n/2);return 1-normCdf(z-q)+normCdf(-z-q);};
/* least squares with any columns, by QR (Householder-free Gram-Schmidt, applied twice) */
export const lstsq=(X,y)=>{const n=X.length,p=X[0].length,Q=Array.from({length:p},(_,j)=>X.map(r=>r[j])),Rm=Array.from({length:p},()=>Array(p).fill(0));for(let j=0;j<p;j++){for(let pass=0;pass<2;pass++)for(let k=0;k<j;k++){let d=0;for(let i=0;i<n;i++)d+=Q[k][i]*Q[j][i];Rm[k][j]+=d;for(let i=0;i<n;i++)Q[j][i]-=d*Q[k][i];}let s=0;for(let i=0;i<n;i++)s+=Q[j][i]**2;s=Math.sqrt(s);Rm[j][j]=s;for(let i=0;i<n;i++)Q[j][i]=s>1e-12?Q[j][i]/s:0;}const c=Q.map(q=>sum(q.map((v,i)=>v*y[i])));const b=Array(p).fill(0);for(let j=p-1;j>=0;j--){let s=c[j];for(let k=j+1;k<p;k++)s-=Rm[j][k]*b[k];b[j]=Rm[j][j]>1e-12?s/Rm[j][j]:0;}return b;};
export const polyfit=(x,y,deg)=>{const lo=Math.min(...x),hi=Math.max(...x),u=v=>2*(v-lo)/(hi-lo||1)-1,row=v=>{const t=[1,u(v)];for(let k=2;k<=deg;k++)t.push(2*u(v)*t[k-1]-t[k-2]);return t.slice(0,deg+1);},b=lstsq(x.map(row),y);return v=>sum(row(v).map((q,i)=>q*b[i]));};
/* classification */
export const confusion=(tp,fp,fn,tn)=>({accuracy:(tp+tn)/(tp+fp+fn+tn),precision:tp+fp?tp/(tp+fp):NaN,recall:tp+fn?tp/(tp+fn):NaN,specificity:tn+fp?tn/(tn+fp):NaN,f1:2*tp+fp+fn?2*tp/(2*tp+fp+fn):NaN});
export const auc=(pos,neg)=>{const r=ranks([...pos,...neg]),n=pos.length;return (sum(r.slice(0,n))-n*(n+1)/2)/(n*neg.length);};
export const bayes=(prior,sens,spec)=>{const tp=prior*sens,fp=(1-prior)*(1-spec);return {ppv:tp+fp?tp/(tp+fp):NaN,tp,fp,fn:prior*(1-sens),tn:(1-prior)*spec};};
export const wilson=(k,n,z=1.959964)=>{const p=k/n,d=1+z*z/n,c=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [c-h,c+h];};
export const pText=p=>!isFinite(p)?"–":p<.001?"< 0.001":p.toFixed(3);
/* logistic regression with one x, by Newton's method */
export const logit=(x,y)=>{const m=mean(x),s=sd(x)||1;let a=0,b=0,h=[1,0,1];for(let k=0;k<100;k++){let g0=0,g1=0,h0=0,h1=0,h2=0;for(let i=0;i<x.length;i++){const z=(x[i]-m)/s,p=1/(1+Math.exp(-(a+b*z))),w=p*(1-p);g0+=y[i]-p;g1+=(y[i]-p)*z;h0+=w;h1+=w*z;h2+=w*z*z;}const d=h0*h2-h1*h1;h=[h2/d,h1/d,h0/d];const da=(h2*g0-h1*g1)/d,db=(h0*g1-h1*g0)/d;a+=da;b+=db;if(Math.abs(da)+Math.abs(db)<1e-11)break;}const B=b/s,se=Math.sqrt(h[2])/s,z=B/se;return {a:a-B*m,b:B,se,z,p:2*(1-normCdf(Math.abs(z))),or:Math.exp(B),lo:Math.exp(B-1.959964*se),hi:Math.exp(B+1.959964*se)};};

/* the same five questions for everybody on one day; every question comes once before any returns */
export const dailyFive=(Q,day)=>{const d=Math.floor((new Date(day+"T12:00")-0)/864e5),n=Math.floor(Q.length/5),r=rng(1000+Math.floor(d/n));return shuffle(Q,r).slice((d%n)*5,(d%n)*5+5);};
