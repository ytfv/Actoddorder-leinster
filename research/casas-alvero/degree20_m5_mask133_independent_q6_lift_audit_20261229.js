// Independent final-lift audit for M=5, p=19, witness mask J=133.
// Run from this directory:
//   node degree20_m5_mask133_independent_q6_lift_audit_20261229.js degree20_m5_r5_full_lift_checkpoint.json
// Uses only exact integer arithmetic in F_19[t]/(Phi_7(t)) and truncated q-series.

"use strict";
const fs = require("node:fs");
const input = process.argv[2] || "degree20_m5_r5_full_lift_checkpoint.json";
const cp = JSON.parse(fs.readFileSync(input, "utf8"));
const J = 133;
const e4 = cp.e4.find(x => x.J === J);
const higher = cp.higher.find(x => x.J === J);
if (!e4 || !higher) throw new Error("missing J=133 checkpoint rows");
const expectedE4Order = [6,11,10,17,18,9,16,8,15];
const expectedHigherOrder = [...expectedE4Order,14];
if (JSON.stringify(e4.order) !== JSON.stringify(expectedE4Order))
  throw new Error("unexpected E4 variable order");
if (e4.ans.length !== 16) throw new Error("expected 16 E4 phase vectors");
if (JSON.stringify(higher.order) !== JSON.stringify(expectedHigherOrder))
  throw new Error("unexpected higher-stage variable order");
if (higher.ans.length !== 1) throw new Error("expected one E5 survivor");

const p = 19;
const norm = x => ((x % p) + p) % p;
const zero = [0,0,0,0,0,0];
const one = [1,0,0,0,0,0];
const fadd = (a,b) => a.map((x,i) => norm(x+b[i]));
const fneg = a => a.map(x => norm(-x));
const fscale = (a,k) => a.map(x => norm(x*k));
function fmul(a,b) {
  const c = Array(11).fill(0);
  for (let i=0;i<6;i++) for (let j=0;j<6;j++) c[i+j] += a[i]*b[j];
  // Phi_7(t)=1+t+...+t^6, so t^6=-(1+t+...+t^5).
  for (let k=10;k>=6;k--) {
    const v = norm(c[k]);
    if (v) for (let j=0;j<6;j++) c[k-6+j] -= v;
  }
  return c.slice(0,6).map(norm);
}
function finv19(a) {
  a = norm(a);
  for (let x=1;x<19;x++) if (norm(a*x)===1) return x;
  throw new Error("nonunit in F_19");
}
const t = [0,1,0,0,0,0];
const mu7 = [one.slice()];
for (let i=1;i<7;i++) mu7.push(fmul(mu7[i-1],t));
const phases = [
  zero.slice(),
  ...mu7.map(x => x.slice()),
  ...mu7.map(x => fscale(x,-1))
];
if (new Set(phases.map(x => x.join(","))).size !== 15)
  throw new Error("phase list is not 0 plus the 14 distinct mu_14 roots");
let zeta7 = one.slice();
for (let i=0;i<7;i++) zeta7 = fmul(zeta7,t);
if (zeta7.some((x,i)=>x!==one[i])) throw new Error("t^7 != 1");
for (let i=1;i<7;i++) {
  let z = one.slice();
  for (let k=0;k<i;k++) z=fmul(z,t);
  if (z.every((x,j)=>x===one[j])) throw new Error("t does not have order 7");
}

const C = Array.from({length:21},(_,n)=>Array(n+1).fill(1));
for (let n=2;n<=20;n++) for (let k=1;k<n;k++) C[n][k]=C[n-1][k-1]+C[n-1][k];
const A = Array(21).fill(0);
for (let i=5;i<=18;i++) {
  if (C[20][i] % 19 !== 0) throw new Error("C(20,i)/19 not integral");
  A[i] = norm(C[20][i]/19);
}
const zeroSeries = d => Array.from({length:d+1},()=>zero.slice());
const constSeries = (x,d) => [[norm(x),0,0,0,0,0],...Array.from({length:d},()=>zero.slice())];
const sAdd = (a,b,d) => Array.from({length:d+1},(_,i)=>fadd(a[i],b[i]));
const sScale = (a,k,d) => Array.from({length:d+1},(_,i)=>fscale(a[i],k));
function sMul(a,b,d) {
  const r=zeroSeries(d);
  for (let i=0;i<=d;i++) if (a[i].some(Boolean))
    for (let j=0;j<=d-i;j++) if (b[j].some(Boolean))
      r[i+j]=fadd(r[i+j],fmul(a[i],b[j]));
  return r;
}
function sPow(a,n,d) {
  let r=constSeries(1,d);
  while (n) {
    if (n%2) r=sMul(r,a,d);
    a=sMul(a,a,d);
    n=Math.floor(n/2);
  }
  return r;
}
function sInv(a,d) {
  if (a[0].slice(1).some(Boolean)) throw new Error("constant denominator is not in F_19");
  const r=zeroSeries(d);
  r[0]=[finv19(a[0][0]),0,0,0,0,0];
  for (let n=1;n<=d;n++) {
    let v=zero.slice();
    for (let i=1;i<=n;i++) v=fadd(v,fmul(a[i],r[n-i]));
    r[n]=fscale(fmul(r[0],v),-1);
  }
  return r;
}
const sShift = (a,k,d) => Array.from({length:d+1},(_,i)=>i>=k?a[i-k].slice():zero.slice());

// For J=133, y_i=1 on i in {5,7,12}; otherwise y_i=q*z_phase(q).
function descend(assign,zphase,d) {
  const b={20:constSeries(1,d),19:constSeries(-1,d)};
  for (let i=18;i>=5;i--) {
    const yi=((J>>(i-5))&1) ? constSeries(1,d) : sShift(zphase[assign[i]],1,d);
    let acc=zeroSeries(d), power=constSeries(1,d);
    for (let k=1;k<=20-i;k++) {
      power=sMul(power,yi,d);
      acc=sAdd(acc,sScale(sMul(b[i+k],power,d),-C[20-i][k],d),d);
    }
    b[i]=acc;
  }
  return b;
}

// The exact nonzero-root equation after y=qz and q^14=19*A_5*b_5/20:
// G(z)=1-z^14+q*z^15/20 + sum_(r=1)^13 q^r*(A_(5+r)b_(5+r)/(A_5b_5))*z^r.
// Since 20=1 in F_19, the q*z^15/20 term is just q*z^15 here.
function rootEquation(label,b,zphase,d) {
  const z=zphase[label];
  let g=sAdd(constSeries(1,d),sScale(sPow(z,14,d),-1,d),d);
  g=sAdd(g,sShift(sPow(z,15,d),1,d),d);
  const denInv=sInv(sScale(b[5],A[5],d),d);
  for (let r=1;r<=13;r++) {
    const ratio=sMul(sScale(b[5+r],A[5+r],d),denInv,d-r);
    const term=sMul(ratio,sPow(z,r,d-r),d-r);
    g=sAdd(g,sShift(term,r,d),d);
  }
  return g;
}

// Returns E(q)=-1+sum A_i*b_i(q) through q^d.
// Simple-root Hensel correction: z_alpha[d] = alpha*[q^d]G(z)/14.
function evaluate(assign,d) {
  const used=[...new Set(Object.values(assign))].filter(x=>x!==0);
  const zphase=Array.from({length:15},(_,i)=>[
    phases[i].slice(),...Array.from({length:d},()=>zero.slice())
  ]);
  for (let k=1;k<d;k++) {
    const b=descend(assign,zphase,k), updates={};
    for (const label of used) updates[label]=rootEquation(label,b,zphase,k)[k];
    // Update simultaneously; the kth digit does not enter [q^k]G.
    for (const label of used)
      zphase[label][k]=fscale(fmul(phases[label],updates[label]),finv19(14));
  }
  const b=descend(assign,zphase,d);
  let E=constSeries(-1,d);
  for (let i=5;i<=18;i++) E=sAdd(E,sScale(b[i],A[i],d),d);
  return E;
}
const isZero = x => x.every(v=>v===0);

// Cross-prime conditions already proved in the input census:
// p=5 forces y_10 and y_15 to be different actual roots; with simple p=19
// phase lifts, their p=19 phase labels therefore differ. p=2 and p=17 force
// the free witnesses y_16 and y_17 to be nonzero.
for (const v of e4.ans) {
  const a=Object.fromEntries(e4.order.map((i,j)=>[i,v[j]]));
  if (a[10]===a[15]) throw new Error("E4 input violates the p=5 distinctness condition");
  if (a[16]===0 || a[17]===0) throw new Error("E4 input violates forced nonzero witness condition");
}

// Stage E5: for J=133, the sparse recurrence makes E_<=5 and the root
// coefficients needed here independent of phase y_13. Put y_13=0 here;
// all 15 possible phases of y_13 are checked separately in the q^6 stage.
const E5survivors=[], firstCounts={};
let tested=0;
for (const v of e4.ans) {
  const base=Object.fromEntries(e4.order.map((i,j)=>[i,v[j]]));
  for (let phase14=0;phase14<15;phase14++) {
    const assign={...base,14:phase14,13:0};
    const E=evaluate(assign,5);
    tested++;
    const first=E.findIndex(x=>!isZero(x));
    if (first===-1) E5survivors.push([...e4.order.map(i=>base[i]),phase14]);
    else firstCounts[first]=(firstCounts[first]||0)+1;
  }
}
if (tested!==240 || E5survivors.length!==1)
  throw new Error("E5 stage did not leave exactly one phase vector");
if (JSON.stringify(higher.ans[0])!==JSON.stringify(E5survivors[0]))
  throw new Error("independent E5 survivor differs from checkpoint");

// Final q^6 check: the remaining phase of y_13 can be any of 0, +/-mu_7.
// The q^6 residue is checked for all 15 choices.
const fixed=Object.fromEntries(higher.order.map((i,j)=>[i,higher.ans[0][j]]));
const q6=[];
for (let phase13=0;phase13<15;phase13++) {
  const E=evaluate({...fixed,13:phase13},6);
  if (E.slice(0,6).some(x=>!isZero(x)))
    throw new Error("a lower E coefficient failed to vanish in the final stage");
  if (isZero(E[6])) throw new Error("q^6 coefficient vanished for phase13="+phase13);
  q6.push({phase13,coefficient:E[6]});
}

// Exact frozen (all free y_i=0) check, using BigInt rather than modular arithmetic.
const B={20:1n,19:-1n};
for (let i=18;i>=5;i--) {
  const yi=((J>>(i-5))&1) ? 1n : 0n;
  let s=0n;
  for (let k=1;k<=20-i;k++) s+=BigInt(C[20-i][k])*B[i+k]*(yi**BigInt(k));
  B[i]=-s;
}
let E0=-1n;
for (let i=5;i<=18;i++) E0+=BigInt(C[20][i]/19)*B[i];
if (B[5]!==899654n || B[7]!==-8997n || B[12]!==7n)
  throw new Error("frozen coefficient recurrence mismatch");
if (E0!==697456313n || E0%19n!==0n)
  throw new Error("frozen centroid constant mismatch");

console.log(JSON.stringify({
  mask:J,
  e4_candidates:e4.ans.length,
  E5_completions_tested:tested,
  E5_first_nonzero_counts:firstCounts,
  E5_unique_survivor:{order:higher.order,phase:higher.ans[0]},
  deferred_phase13_cases:q6.length,
  q6_residues:q6,
  frozen:{b5:String(B[5]),b7:String(B[7]),b12:String(B[12]),E0:String(E0),E0_div_19:String(E0/19n)}
},null,2));
