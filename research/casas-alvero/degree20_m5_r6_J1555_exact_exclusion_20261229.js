#!/usr/bin/env node
"use strict";
/*
 Exact necessary-condition exclusion for the degree-20 M=5, r=6 mask J=1555.
 Run: node degree20_m5_r6_J1555_exact_exclusion_20261229.js
 External structural input: p17 common-label census anchors the same order-17
 witness at residue 1, hence actual y17 is not the root 0.
*/
const P=19, mod=x=>((x%P)+P)%P;
function assert(ok,msg){if(!ok)throw new Error(msg);}
function inv(x){x=mod(x);for(let i=1;i<P;i++)if(mod(i*x)===1)return i;throw new Error("nonunit "+x);}
function choose(n,k){if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return Math.round(r);}
const A=i=>choose(20,i)/19, J=1555, centroid=[5,6,9,14,15], free=[7,8,10,11,12,13,16,17,18], bit=i=>(J>>(i-5))&1;
assert(centroid.every(bit)&&free.every(i=>!bit(i)),"mask bits");
function chooseBig(n,k){if(k<0||k>n)return 0n;let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);return r;}
const b0=Array(21).fill(0n);b0[20]=1n;b0[19]=-1n;
for(let i=18;i>=5;i--){let s=0n;if(bit(i))for(let j=i+1;j<=20;j++)s+=chooseBig(20-i,j-i)*b0[j];b0[i]=-s;}
let E0=-1n;for(let i=5;i<=18;i++)E0+=BigInt(A(i))*b0[i];
const modBig=x=>Number((x%19n+19n)%19n);
assert(b0[5]===27766467n&&b0[6]===-2477098n&&E0===17665471255n,"base integers");
assert(modBig(b0[5]/19n)===8&&modBig(b0[6])===8&&modBig(E0/19n)===8,"base residues");

/* Sparse polynomial recurrence over F19, truncated by total degree. */
const N=free.length, zexp=()=>Array(N).fill(0), key=e=>e.join(","), dec=k=>k.split(",").map(Number), deg=e=>e.reduce((s,x)=>s+x,0);
function padd(a,b,s=1){const r=new Map(a);for(const[k,c]of b){const v=mod((r.get(k)||0)+s*c);if(v)r.set(k,v);else r.delete(k);}return r;}
function pscale(a,s){const r=new Map();for(const[k,c]of a){const v=mod(c*s);if(v)r.set(k,v);}return r;}
function pshift(a,i,n,s,max){const r=new Map();for(const[k,c]of a){const e=dec(k);e[i]+=n;if(deg(e)<=max){const v=mod(c*s);if(v)r.set(key(e),v);}}return r;}
const pconst=v=>new Map([[key(zexp()),mod(v)]]);
function buildSymbolic(max){const b=Array(21);b[20]=pconst(1);b[19]=pconst(-1);for(let i=18;i>=5;i--){let r=new Map();for(let j=i+1;j<=20;j++){const c=-choose(20-i,j-i),t=bit(i)?pscale(b[j],c):pshift(b[j],free.indexOf(i),j-i,c,max);r=padd(r,t);}b[i]=r;}let E=pconst(-1);for(let i=5;i<=18;i++)E=padd(E,b[i],A(i));return{b,E};}
function homogeneous(a,d){const r=new Map();for(const[k,c]of a)if(deg(dec(k))===d)r.set(k,c);return r;}
function termsOn(a,d,allowed){const r=[];for(const[k,c]of a){const e=dec(k);if(deg(e)!==d||e.some((v,i)=>v&&!allowed.includes(free[i])))continue;const m=[];for(let i=0;i<N;i++)if(e[i])m.push(free[i]+(e[i]===1?"":"^"+e[i]));r.push([m.join("*")||"1",c]);}return r.sort((a,b)=>a[0].localeCompare(b[0]));}
function expectTerms(got,exp,name){assert(got.map(x=>x.join(":")).sort().join("|")===exp.map(x=>x.join(":")).sort().join("|"),name+" expansion "+JSON.stringify(got));}
const sym=buildSymbolic(5);
expectTerms(termsOn(homogeneous(sym.E,1),1,[8,18]),[["8",8],["18",11]],"E1");
expectTerms(termsOn(homogeneous(sym.E,2),2,free),[["7*8",1],["7^2",9],["8*18",7],["13*18",13],["13^2",3],["17*18",13],["17^2",3],["18^2",4]],"E2");
expectTerms(termsOn(homogeneous(sym.E,3),3,[12,16]),[["12^3",1],["16^3",11]],"E3");
expectTerms(termsOn(homogeneous(sym.E,4),4,[11]),[["11^4",11]],"E4");
expectTerms(termsOn(homogeneous(sym.E,5),5,[10,11]),[["10^5",3],["10*11^4",4]],"E5");
expectTerms(termsOn(homogeneous(sym.b[5],1),1,[8,18]),[["8",6],["18",7]],"b5-linear");
expectTerms(termsOn(homogeneous(sym.b[5],4),4,[11]),[["11^4",8]],"b5-degree4");
expectTerms(termsOn(homogeneous(sym.b[5],5),5,[10,11]),[["10^5",11],["10*11^4",2]],"b5-degree5");

/* Verify irreducibility of the extension moduli by Frobenius/gcd tests. */
function trim(a){const r=a.map(mod);while(r.length>1&&!r.at(-1))r.pop();return r;}
function subPoly(a,b){const r=Array(Math.max(a.length,b.length)).fill(0);for(let i=0;i<r.length;i++)r[i]=mod((a[i]||0)-(b[i]||0));return trim(r);}
function mulModPoly(a,b,g){const r=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]=mod(r[i+j]+a[i]*b[j]);for(let i=r.length-1;i>=g.length-1;i--){const c=r[i];if(c)for(let j=0;j<g.length-1;j++)r[i-g.length+1+j]=mod(r[i-g.length+1+j]-c*g[j]);}return trim(r.slice(0,g.length-1));}
function powModPoly(a,n,g){let r=[1],x=trim(a),e=BigInt(n);while(e>0n){if(e&1n)r=mulModPoly(r,x,g);x=mulModPoly(x,x,g);e>>=1n;}return r;}
function divRemPoly(a,b){let r=trim(a),d=trim(b),q=Array(Math.max(1,r.length-d.length+1)).fill(0),li=inv(d.at(-1));while(r.length>=d.length&&!(r.length===1&&!r[0])){const k=r.length-d.length,c=mod(r.at(-1)*li);q[k]=c;for(let j=0;j<d.length;j++)r[k+j]=mod(r[k+j]-c*d[j]);r=trim(r);}return{q:trim(q),r};}
function gcdPoly(a,b){a=trim(a);b=trim(b);while(!(b.length===1&&!b[0])){const r=divRemPoly(a,b).r;a=b;b=r;}const c=inv(a.at(-1));return trim(a.map(x=>mod(x*c)));}
function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true;}
function primeDivs(n){return Array.from({length:n-1},(_,i)=>i+2).filter(x=>n%x===0&&prime(x));}
function irreducible(g){const d=g.length-1,x=[0,1];assert(subPoly(powModPoly(x,19n**BigInt(d),g),x).every(v=>!v),"Frobenius");for(const ell of primeDivs(d))assert(gcdPoly(subPoly(powModPoly(x,19n**BigInt(d/ell),g),x),g).length===1,"irreducibility gcd "+g);}
const g3=[7,8,18,1],g5=[17,18,7,2,0,1],phi13=Array(13).fill(1);
irreducible(g3);irreducible(g5);irreducible(phi13);

/* F_19^15 tensor field F19[u,v]/(g3(u),g5(v)). */
const zero15=Array(15).fill(0),one15=zero15.slice();one15[0]=1;
const rootsCoords=[
[0,0,0,0,0,0,0],[1,0,0,0,0,0,0],[0,1,0,0,0,0,0],[9,10,10,0,0,0,0],[11,8,9,0,0,0,0],[0,0,0,1,0,0,0],
[10,0,0,16,18,18,8],[7,0,0,13,0,11,10],[12,0,0,6,1,18,11],[9,0,0,2,0,10,9],[6,0,0,5,18,1,13],[4,0,0,7,9,5,2],
[13,0,0,2,4,1,7],[5,0,0,6,9,13,14],[8,0,0,18,17,18,2]];
const roots15=rootsCoords.map(r=>{const a=zero15.slice();a[0]=r[0];a[5]=r[1];a[10]=r[2];for(let i=1;i<=4;i++)a[i]=r[i+2];return a;});
const add15=(a,b)=>a.map((x,i)=>mod(x+b[i])),sc15=(a,k)=>a.map(x=>mod(x*k));
function mul15(a,b){if(a.slice(1).every(x=>!x))return sc15(b,a[0]);if(b.slice(1).every(x=>!x))return sc15(a,b[0]);const c=Array.from({length:5},()=>Array(9).fill(0));for(let i=0;i<3;i++)for(let j=0;j<5;j++){const av=a[i*5+j];if(!av)continue;for(let k=0;k<3;k++)for(let l=0;l<5;l++){const bv=b[k*5+l];if(bv)c[i+k][j+l]=mod(c[i+k][j+l]+av*bv);}}for(let i=4;i>=3;i--)for(let j=0;j<9;j++){const v=c[i][j];if(v)for(let k=0;k<3;k++)c[i-3+k][j]=mod(c[i-3+k][j]-v*g3[k]);}for(let i=0;i<3;i++)for(let j=8;j>=5;j--){const v=c[i][j];if(v)for(let k=0;k<5;k++)c[i][j-5+k]=mod(c[i][j-5+k]-v*g5[k]);}return c.slice(0,3).flatMap(r=>r.slice(0,5));}
function pow15(a,n){let r=one15.slice();while(n>0){if(n&1)r=mul15(r,a);a=mul15(a,a);n>>=1;}return r;}
const H13=z=>add15(add15(sc15(one15,13),z),sc15(pow15(z,14),-14)),nonzero15=roots15.slice(1);
assert(new Set(nonzero15.map(x=>x.join(","))).size===14,"14 roots distinct");
for(const z of nonzero15)assert(H13(z).every(x=>!x),"H13 root substitution");
let nonzeroAlphaSolutions=0;
for(const u of [zero15,...nonzero15])for(const v of [zero15,...nonzero15])for(const w of nonzero15){let q=add15(add15(u,sc15(pow15(u,2),9)),sc15(one15,11));q=add15(q,sc15(add15(v,w),13));q=add15(q,sc15(add15(pow15(v,2),pow15(w,2)),3));if(q.every(x=>!x))nonzeroAlphaSolutions++;}
assert(nonzeroAlphaSolutions===0,"nonzero-alpha E2 solution");

/* F_19^12=F19[zeta]/Phi13. */
const D=12,z0=Array(D).fill(0),one12=Array(D).fill(0);one12[0]=1;
const add12=(a,b)=>a.map((x,i)=>mod(x+b[i])),sc12=(a,k)=>a.map(x=>mod(x*k));
function mul12(a,b){const c=Array(23).fill(0);for(let i=0;i<D;i++)for(let j=0;j<D;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);for(let k=22;k>=D;k--){const v=c[k];if(v)for(let j=0;j<D;j++)c[k-D+j]=mod(c[k-D+j]-v);}return c.slice(0,D);}
function pow12(a,n){let r=one12.slice();while(n>0){if(n&1)r=mul12(r,a);a=mul12(a,a);n>>=1;}return r;}
const zeta=Array(D).fill(0);zeta[1]=1;const mu13=[one12.slice()];for(let i=1;i<13;i++)mu13.push(mul12(mu13[i-1],zeta));
assert(pow12(zeta,13).every((x,i)=>x===one12[i])&&new Set(mu13.map(x=>x.join(","))).size===13,"mu13 roots");
let zeroAlphaSolutions=0,zeroAlphaWitness=null;
for(let i=0;i<14;i++)for(let j=0;j<14;j++)for(let k=0;k<14;k++){const u=i?mu13[i-1]:z0,v=j?mu13[j-1]:z0,w=k?mu13[k-1]:z0;const q=add12(add12(sc12(pow12(u,2),9),sc12(pow12(v,2),3)),sc12(pow12(w,2),3));if(q.every(x=>!x)){zeroAlphaSolutions++;zeroAlphaWitness=[i,j,k];}}
assert(zeroAlphaSolutions===1&&zeroAlphaWitness.join(",")==="0,0,0","alpha zero E2");
assert(mod(8**3)===18&&mod(8**13)!==1,"8 not in mu13");

/* E4/E5 lift table; e_i=1 means actual witness is the deeper root delta. */
const genericBranches=[];
for(const[e8,e18]of [[0,0],[1,0],[0,1],[1,1]]){const c=mod(6*e8+7*e18),L=mod(8*e8+11*e18),d4=mod(-8*inv(1+c)),E4=mod(11+L*d4),d5=mod(-11*inv(1+c)),E5=mod(3+L*d5);genericBranches.push({e8,e18,c,L,d4,E4,d5,E5});}
assert(genericBranches.map(x=>x.E4).join(",")==="11,10,0,11","E4 branch table");
assert(genericBranches.map(x=>x.E5).join(",")==="3,4,14,3","E5 branch table");
assert(mod(5**13)!==1,"5 not in mu13");

/* Exceptional E4 branch: y8=0,y18=delta,y11=t !=0. If y10=a !=0 then
   14a^5+6a beta^4=0, so (a/beta)^4=5, impossible in mu13. Normalize beta=1.
   Enumerate 32 zero/deep identities for y7,y10,y12,y13,y16. */
const MAXW=13,tKey=(a,b)=>a*32+b,tDec=k=>[Math.floor(k/32),k%32];
function tAdd(a,b,s=1){const r=new Map(a);for(const[k,c]of b){const v=mod((r.get(k)||0)+s*c);if(v)r.set(k,v);else r.delete(k);}return r;}
function tShift(a,dt,ds,s=1){const r=new Map();for(const[k,c]of a){const[t,u]=tDec(k);if(t+dt+4*(u+ds)<=MAXW){const v=mod(c*s);if(v)r.set(tKey(t+dt,u+ds),v);}}return r;}
const tConst=v=>new Map([[0,mod(v)]]);
function exceptionalPoly(e7,e10,e12,e13,e16){const y={};for(let i=5;i<=18;i++){if(bit(i))y[i]="one";else if(i===7)y[i]=e7?"s":"zero";else if(i===8)y[i]="zero";else if(i===10)y[i]=e10?"s":"zero";else if(i===11)y[i]="t";else if(i===12)y[i]=e12?"s":"zero";else if(i===13)y[i]=e13?"s":"zero";else if(i===16)y[i]=e16?"s":"zero";else if(i===17||i===18)y[i]="s";else throw new Error("free witness "+i);}
const b=Array(21);b[20]=tConst(1);b[19]=tConst(-1);for(let i=18;i>=5;i--){let r=new Map();for(let j=i+1;j<=20;j++){const c=-choose(20-i,j-i);let v;if(y[i]==="one")v=tAdd(new Map(),b[j],c);else if(y[i]==="zero")v=new Map();else if(y[i]==="t")v=tShift(b[j],j-i,0,c);else v=tShift(b[j],0,j-i,c);r=tAdd(r,v);}b[i]=r;}
let E=tConst(-1),F=new Map();for(let i=5;i<=18;i++){E=tAdd(E,b[i],A(i));F=tAdd(F,tShift(b[i],0,i-5,A(i)));}return{E,F};}
const SERIES=8;
function sMul(a,b){const r=Array(SERIES+1).fill(0);for(let i=0;i<=SERIES;i++)for(let j=0;i+j<=SERIES;j++)r[i+j]=mod(r[i+j]+a[i]*b[j]);return r;}
function sPow(a,n){let r=Array(SERIES+1).fill(0);r[0]=1;for(let i=0;i<n;i++)r=sMul(r,a);return r;}
function evalTS(poly,S){const r=Array(SERIES+1).fill(0);for(const[k,c]of poly){const[t,s]=tDec(k),v=sPow(S,s);for(let i=t;i<=SERIES;i++)r[i]=mod(r[i]+c*v[i-t]);}return r;}
const exceptionalBranches=[];
for(let e7=0;e7<2;e7++)for(let e10=0;e10<2;e10++)for(let e12=0;e12<2;e12++)for(let e13=0;e13<2;e13++)for(let e16=0;e16<2;e16++){const{E,F}=exceptionalPoly(e7,e10,e12,e13,e16),Fs=F.get(tKey(0,1))||0;assert(Fs===11,"F_s");const S=Array(SERIES+1).fill(0);for(let n=1;n<=SERIES;n++)S[n]=mod(-evalTS(F,S)[n]*inv(Fs));const ev=evalTS(E,S);assert(ev.slice(1,8).every(x=>!x),"lower E coefficient");assert(ev[8]!==0,"exception E t8");exceptionalBranches.push({e7,e10,e12,e13,e16,S4:S[4],E8:ev[8]});}
assert(exceptionalBranches.length===32,"32 exceptional identities");

/* All phases zero: every free witness is 0 or delta, and y17=delta. */
const B5=modBig(b0[5]/19n),Ecarry=modBig(E0/19n),b6=modBig(b0[6]),A5=mod(A(5)),A6=mod(A(6)),terminalBranches=[];
for(const[e8,e18]of [[0,0],[1,0],[0,1],[1,1]]){const c=mod(6*e8+7*e18),L=mod(8*e8+11*e18),den=mod(A6*b6+A5*c);assert(den!==0,"terminal denominator");const d=mod(-A5*B5*inv(den)),Ediv=mod(Ecarry+L*d);assert(Ediv!==0,"terminal carry");terminalBranches.push({e8,e18,c,L,den,deltaOver19:d,EOver19:Ediv});}
assert(terminalBranches.map(x=>x.EOver19).join(",")==="8,7,16,8","terminal carries");

console.log('PASS: J=1555 excluded; nonzero-alpha E2 0/3150; zero-alpha E2 1/2744; exceptional deep branches 0/32; terminal carries nonzero in 4/4.');
