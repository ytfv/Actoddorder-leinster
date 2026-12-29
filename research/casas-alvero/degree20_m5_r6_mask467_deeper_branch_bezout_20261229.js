// Exact exclusion of the all-zero outer-phase/deeper-root branch of M=5,r=6,J=467.
// Enumerates all 2^8 assignments y_i in {0,t} for free i and produces a
// degree-preserving modular Bezout identity for each nonempty assignment.
// Uses only JavaScript BigInt; no floating point or external packages.
'use strict';

const trim = a => { while (a.length && a[a.length - 1] === 0n) a.pop(); return a; };
const addZ = (a,b) => { const r=Array(Math.max(a.length,b.length)).fill(0n); for(let i=0;i<r.length;i++)r[i]=(a[i]||0n)+(b[i]||0n); return trim(r); };
const scaleZ = (a,c) => trim(a.map(x=>x*c));
const mulZ = (a,b) => { if(!a.length||!b.length)return []; const r=Array(a.length+b.length-1).fill(0n); for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j]; return trim(r); };
const powZ = (a,n) => { let r=[1n],x=a.slice(); while(n){if(n&1)r=mulZ(r,x); n>>=1; if(n)x=mulZ(x,x);} return r; };
const shiftZ = (a,n) => [...Array(n).fill(0n),...a];
const binom = (n,k) => { if(k<0||k>n)return 0n; let r=1n; for(let i=1;i<=Math.min(k,n-k);i++)r=r*BigInt(n-i+1)/BigInt(i); return r; };
const centroid = new Set([5,6,9,11,12,13]);
const free = [7,8,10,14,15,16,17,18];

function specializedPolynomials(S) {
  const y={};
  for(let i=5;i<=18;i++)y[i]=centroid.has(i)?[1n]:[];
  for(const i of free)y[i]=S.has(i)?[0n,1n]:[]; // t or exact zero
  const b={20:[1n],19:[-1n]};
  for(let i=18;i>=5;i--){
    let s=[];
    for(let j=i+1;j<=20;j++)
      s=addZ(s,scaleZ(mulZ(b[j],powZ(y[i],j-i)),binom(20-i,j-i)));
    b[i]=scaleZ(s,-1n);
  }
  let E=[-1n];
  for(let i=5;i<=18;i++){
    const c=binom(20,i);
    if(c%19n!==0n)throw new Error(`C(20,${i})/19 is not integral`);
    E=addZ(E,scaleZ(b[i],c/19n));
  }
  // f(t)/t^5; S nonempty guarantees t!=0 is a witness root.
  let F=[];
  for(let i=5;i<=20;i++)F=addZ(F,shiftZ(scaleZ(b[i]||[],binom(20,i)),i-5));
  return {E,F};
}

function modn(x,p){return ((x%p)+p)%p;}
function trimM(a){while(a.length&&a[a.length-1]===0)a.pop();return a;}
function addM(a,b,p){const r=Array(Math.max(a.length,b.length)).fill(0);for(let i=0;i<r.length;i++)r[i]=modn((a[i]||0)+(b[i]||0),p);return trimM(r);}
function negM(a,p){return trimM(a.map(x=>modn(-x,p)));}
function subM(a,b,p){return addM(a,negM(b,p),p);}
function scaleM(a,c,p){return trimM(a.map(x=>modn(x*c,p)));}
function mulM(a,b,p){if(!a.length||!b.length)return [];const r=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]=modn(r[i+j]+a[i]*b[j],p);return trimM(r);}
function invM(a,p){if(a%p===0)throw new Error('division by zero');return powM(a,p-2,p);}
function powM(a,n,p){let r=1;while(n){if(n&1)r=r*a%p;a=a*a%p;n=Math.floor(n/2);}return r;}
function divremM(a,b,p){
  a=trimM(a.map(x=>modn(x,p)));b=trimM(b.map(x=>modn(x,p)));
  if(!b.length)throw new Error('polynomial divide by zero');
  const q=Array(Math.max(0,a.length-b.length+1)).fill(0);
  const il=invM(b[b.length-1],p);
  while(a.length>=b.length&&a.length){
    const k=a.length-b.length,c=a[a.length-1]*il%p;q[k]=c;
    for(let i=0;i<b.length;i++)a[k+i]=modn(a[k+i]-c*b[i],p);
    trimM(a);
  }
  return [trimM(q),a];
}
function extendedBezout(E,F,p){
  const e=trimM(E.map(x=>modn(Number(x%BigInt(p)),p)));
  const f=trimM(F.map(x=>modn(Number(x%BigInt(p)),p)));
  let r0=e.slice(),r1=f.slice(),s0=[1],s1=[],t0=[],t1=[1];
  while(r1.length){
    const [q,r]=divremM(r0,r1,p);
    [r0,r1]=[r1,r];
    [s0,s1]=[s1,subM(s0,mulM(q,s1,p),p)];
    [t0,t1]=[t1,subM(t0,mulM(q,t1,p),p)];
  }
  if(r0.length!==1)return null;
  const il=invM(r0[0],p),U=scaleM(s0,il,p),V=scaleM(t0,il,p);
  const check=addM(mulM(U,e,p),mulM(V,f,p),p);
  if(check.length!==1||check[0]!==1)throw new Error(`bad Bezout identity mod ${p}`);
  return {U,V,lcE:e.at(-1),lcF:f.at(-1)};
}

const primes=[5,7,11,13,17,23,29];
const rows=[];const primeCounts={};
for(let bits=0;bits<256;bits++){
  const S=new Set(free.filter((_,k)=>(bits>>k)&1));
  const {E,F}=specializedPolynomials(S);
  if(S.size===0){
    if(E.length!==1||E[0]!==-8818498367n)throw new Error('empty-subset E(0) mismatch');
    rows.push({bits,subset:[],type:'E_nonzero',E0:E[0].toString()});
    continue;
  }
  let found=null;
  for(const p of primes){
    // Reduction must preserve both characteristic-zero polynomial degrees.
    const Em=trimM(E.map(x=>modn(Number(x%BigInt(p)),p)));
    const Fm=trimM(F.map(x=>modn(Number(x%BigInt(p)),p)));
    if(Em.length!==E.length||Fm.length!==F.length)continue;
    const cert=extendedBezout(E,F,p);
    if(cert){found={p,...cert};break;}
  }
  if(!found)throw new Error(`no modular Bezout certificate for subset bits=${bits}`);
  primeCounts[found.p]=(primeCounts[found.p]||0)+1;
  rows.push({
    bits,subset:[...S],p:found.p,
    degreeE:E.length-1,degreeF:F.length-1,
    lcE:found.lcE,lcF:found.lcF,
    U:found.U,V:found.V
  });
}
if(rows.length!==256||rows.filter(x=>x.type!=='E_nonzero').length!==255)
  throw new Error('subset census count mismatch');
console.log(JSON.stringify({
  mask:467,
  freeIndices:free,
  assignments:rows.length,
  nonemptyDeeperRootAssignments:255,
  emptyAssignment:{E0:'-8818498367',nonzero:true},
  primeCounts,
  certificates:rows.filter(x=>x.type!=='E_nonzero')
},null,2));
