// Exact characteristic-zero branch certificates for degree-20 M=5, r=6, J=1555.
// Branch I: alpha_8=alpha_18=1, c0=13, y8=y18=q and all other free witnesses 0.
// Branch II: all outer phases zero, so each free witness is 0 or the unique deeper root t.
// All polynomials come from the exact descending CA recurrence; no numerical step.
'use strict';
const J=1555, CENTROID=new Set([5,6,9,14,15]), FREE=[7,8,10,11,12,13,16,17,18];
const decoded=Array.from({length:14},(_,k)=>k+5).filter(i=>(J>>(i-5))&1);
if(JSON.stringify(decoded)!==JSON.stringify([...CENTROID])) throw Error('mask decode mismatch');
const mod19=x=>((x%19)+19)%19, alpha8=1, alpha18=1;
const Lvalue=mod19(8*alpha8+11*alpha18), c0=mod19(6*alpha8+7*alpha18);
const HactiveAt1=mod19(1+c0-(1+c0)), HactiveAt0=c0, HactivePrimeAt1=mod19(1-14*(1+c0));
if(Lvalue!==0||c0!==13||HactiveAt1!==0||HactiveAt0!==13||HactivePrimeAt1!==14) throw Error('phase arithmetic mismatch');
const trimZ=a=>{while(a.length&&a.at(-1)===0n)a.pop();return a;};
const addZ=(a,b)=>{const r=Array(Math.max(a.length,b.length)).fill(0n);for(let i=0;i<r.length;i++)r[i]=(a[i]||0n)+(b[i]||0n);return trimZ(r);};
const scaleZ=(a,c)=>trimZ(a.map(x=>x*c));
const mulZ=(a,b)=>{if(!a.length||!b.length)return[];const r=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return trimZ(r);};
const powZ=(a,n)=>{let r=[1n],x=a.slice();while(n){if(n&1)r=mulZ(r,x);n>>=1;if(n)x=mulZ(x,x);}return r;};
const shiftZ=(a,n)=>[...Array(n).fill(0n),...a];
const binom=(n,k)=>{if(k<0||k>n)return 0n;let r=1n;for(let i=1;i<=Math.min(k,n-k);i++)r=r*BigInt(n-i+1)/BigInt(i);return r;};
function descend(yFree){
  const y={};for(let i=5;i<=18;i++)y[i]=CENTROID.has(i)?[1n]:[];
  for(const i of FREE)y[i]=yFree.get(i)??[];
  const b={20:[1n],19:[-1n]};
  for(let i=18;i>=5;i--){let s=[];for(let j=i+1;j<=20;j++)s=addZ(s,scaleZ(mulZ(b[j],powZ(y[i],j-i)),binom(20-i,j-i)));b[i]=scaleZ(s,-1n);}
  let E=[-1n];for(let i=5;i<=18;i++){const c=binom(20,i);if(c%19n!==0n)throw Error('nonintegral binomial quotient');E=addZ(E,scaleZ(b[i],c/19n));}
  let F=[];for(let i=5;i<=20;i++)F=addZ(F,shiftZ(scaleZ(b[i]||[],binom(20,i)),i-5));
  return {E,F};
}
const modn=(x,p)=>((x%p)+p)%p, trimM=a=>{while(a.length&&a.at(-1)===0)a.pop();return a;};
const addM=(a,b,p)=>{const r=Array(Math.max(a.length,b.length)).fill(0);for(let i=0;i<r.length;i++)r[i]=modn((a[i]||0)+(b[i]||0),p);return trimM(r);};
const negM=(a,p)=>trimM(a.map(x=>modn(-x,p))), subM=(a,b,p)=>addM(a,negM(b,p),p);
const mulM=(a,b,p)=>{if(!a.length||!b.length)return[];const r=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]=modn(r[i+j]+a[i]*b[j],p);return trimM(r);};
const powM=(a,n,p)=>{let r=1;while(n){if(n&1)r=r*a%p;a=a*a%p;n=Math.floor(n/2);}return r;};
const invM=(a,p)=>{if(modn(a,p)===0)throw Error('division by zero');return powM(modn(a,p),p-2,p);};
function divremM(a,b,p){a=trimM(a.map(x=>modn(x,p)));b=trimM(b.map(x=>modn(x,p)));if(!b.length)throw Error('polynomial division by zero');const q=Array(Math.max(0,a.length-b.length+1)).fill(0),il=invM(b.at(-1),p);while(a.length>=b.length&&a.length){const k=a.length-b.length,c=a.at(-1)*il%p;q[k]=c;for(let i=0;i<b.length;i++)a[k+i]=modn(a[k+i]-c*b[i],p);trimM(a);}return[trimM(q),a];}
function bezout(E,F,p){
  const e=trimM(E.map(x=>modn(Number(x%BigInt(p)),p))),f=trimM(F.map(x=>modn(Number(x%BigInt(p)),p)));
  let r0=e.slice(),r1=f.slice(),s0=[1],s1=[],t0=[],t1=[1];
  while(r1.length){const[q,r]=divremM(r0,r1,p);[r0,r1]=[r1,r];[s0,s1]=[s1,subM(s0,mulM(q,s1,p),p)];[t0,t1]=[t1,subM(t0,mulM(q,t1,p),p)];}
  if(r0.length!==1)return null;
  const il=invM(r0[0],p),U=trimM(s0.map(x=>x*il%p)),V=trimM(t0.map(x=>x*il%p)),check=addM(mulM(U,e,p),mulM(V,f,p),p);
  if(check.length!==1||check[0]!==1)throw Error('bad Bezout identity');
  return{U,V,lcE:e.at(-1),lcF:f.at(-1)};
}
const PRIMES=[5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101];
function findBezout(E,F){for(const p of PRIMES){const Em=trimM(E.map(x=>modn(Number(x%BigInt(p)),p))),Fm=trimM(F.map(x=>modn(Number(x%BigInt(p)),p)));if(Em.length!==E.length||Fm.length!==F.length)continue;const z=bezout(E,F,p);if(z)return{p,...z};}return null;}
const strings=a=>a.map(String);

// Recorded nonzero-active phase branch: y8=y18=q, all other free witnesses 0.
const active=descend(new Map([[8,[0n,1n]],[18,[0n,1n]]])),activeCert=findBezout(active.E,active.F);
if(!activeCert)throw Error('no modular Bezout for active branch');

// All-zero-active phase branch: enumerate all 2^9 assignments y_i in {0,t}.
const rows=[],primeCounts={};
for(let bits=0;bits<(1<<FREE.length);bits++){
  const S=FREE.filter((_,k)=>(bits>>k)&1),{E,F}=descend(new Map(S.map(i=>[i,[0n,1n]])));
  if(S.length===0){if(E.length!==1||E[0]===0n)throw Error('empty branch E(0) is zero');rows.push({bits,subset:S,type:'E_nonzero',E0:E[0].toString()});continue;}
  const z=findBezout(E,F);if(!z)throw Error('no modular Bezout for subset '+bits);
  primeCounts[z.p]=(primeCounts[z.p]||0)+1;
  rows.push({bits,subset:S,p:z.p,degreeE:E.length-1,degreeF:F.length-1,lcE:z.lcE,lcF:z.lcF,U:z.U,V:z.V});
}
if(rows.length!==512||rows.filter(x=>x.type!=='E_nonzero').length!==511)throw Error('subset count mismatch');
console.log(JSON.stringify({
  case:{degree:20,M:5,r:6,J},centroidIndices:[...CENTROID],freeIndices:FREE,
  phaseArithmetic:{Lvalue,c0,HactiveAt1,HactivePrimeAt1,HactiveAt0,allZeroActiveHprimeAt0:1},
  nonzeroActiveBranch:{y8_eq_y18:'q',E:strings(active.E),F:strings(active.F),degreeE:active.E.length-1,degreeF:active.F.length-1,bezout:{p:activeCert.p,U:activeCert.U,V:activeCert.V,lcE:activeCert.lcE,lcF:activeCert.lcF}},
  allZeroActiveBranch:{assignments:rows.length,emptySubset:{E0:rows[0].E0,nonzero:true},nonemptySubsets:511,primeCounts,certificates:rows.filter(x=>x.type!=='E_nonzero')},
  conclusion:'both recorded outer-scale branches for mask 1555 are excluded, conditional on the special-case Newton/Hensel branch reduction'
},null,2));
