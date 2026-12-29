// Degree-20 support-size-five necessary modular filters.
// Exact integer / finite-field arithmetic only; this is a necessary filter,
// not a proof that the remaining supports occur or that degree 20 is solved.
const choose=(n,k)=>{let x=1n;for(let j=1;j<=k;j++)x=x*BigInt(n-j+1)/BigInt(j);return Number(x)};
function pairGcd(n,a,b,p){
 const mod=x=>((x%p)+p)%p,trim=f=>{while(f.length&&f.at(-1)===0)f.pop();return f},mono=(c,e)=>mod(c)===0?[]:[...Array(e).fill(0),mod(c)];
 const add=(f,g)=>trim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)+(g[i]||0))));
 const inv=x=>{for(let j=1;j<p;j++)if(mod(j*x)===1)return j;throw Error('zero inverse')};
 const rem=(f,g)=>{let r=f.slice(),v=inv(g.at(-1));while(r.length>=g.length){let k=r.length-g.length,t=mod(r.at(-1)*v);for(let j=0;j<g.length;j++)r[j+k]=mod(r[j+k]-t*g[j]);trim(r)}return r};
 const gcd=(f,g)=>{while(g.length){let h=rem(f,g);f=g;g=h}return f;};
 const A=mod(-choose(n,a)),c=mod(choose(n,b)),e=mod(choose(n-a,b-a));
 if(!A||!mod(1+A))return false;
 const P=add(add([mod(1+A)],mono(-c,b)),mono(-A*e,b-a)),Q=add(mono(1-c,a),[mod(A*(1-e))]);
 return gcd(P,Q).length>1;
}
const all=[],I=Array.from({length:18},(_,j)=>j+2);
function rec(start,s){if(s.length===5){all.push(s);return}for(let t=start;t<I.length;t++)rec(t+1,[...s,I[t]])}rec(0,[]);
function anySupport(S,p){
 let q=1,n=20;while(n%p===0){n/=p;q*=p;}
 const T=S.filter(m=>m%q===0).map(m=>m/q).filter(m=>choose(n,m)%p!==0);
 return T.length>=3 || T.some(m=>choose(n,m)%p===1) || (T.length===2&&pairGcd(n,T[0],T[1],p));
}
const primes=[2,3,5,11,13,17,19];
const first=all.filter(S=>primes.every(p=>anySupport(S,p)));
const mod19=x=>((x%19)+19)%19;

// At p=19, the first-stage reduction has the form X^20 + a_19 X,
// with a_19 a unit. After scaling its unique nonzero root to 1, this is
// X(X-1)^19. Thus every witness r_m reduces to 0 or 1; the witness r_19
// for f' must reduce to 1. Enumerate all 2^4 residue patterns for the
// other four witnesses instead of assuming that all of them reduce to 1.
// Write a_m=19*b_m for m<19. If r_m -> 0 then b_m -> 0; if r_m -> 1,
// the divided recurrence gives b_m=-C(20,m)/19-sum_{j<m}C(20-j,m-j)b_j.
// Finally f'(r_19)-f(r_19)/r_19=0 gives sum m*b_m=1 (mod 19).
const second=[];
for(const S of first){
 if(!S.includes(19))continue;
 const others=S.filter(m=>m!==19),patterns=[];
 for(let mask=0;mask<(1<<others.length);mask++){
  const unit=new Set(others.filter((m,i)=>(mask>>i)&1)),b=new Map();
  for(const m of others){
   if(!unit.has(m)){b.set(m,0);continue;}
   let v=choose(20,m)/19;
   for(const j of others)if(j<m)v+=choose(20-j,m-j)*b.get(j);
   b.set(m,mod19(-v));
  }
  if(mod19(others.reduce((sum,m)=>sum+m*b.get(m),0))===1)
   patterns.push(others.filter(m=>unit.has(m)));
 }
 if(patterns.length)second.push({support:S,unit_witness_indices:patterns});
}
// The root-fibre argument in sparse_five_support.md proves that every
// actual nonzero witness is a unit: modulo 19, P=X(X-1)^19, and the
// factor Q=P/X has Q(0) a unit. A nonzero root reducing to 0 would make
// Q(root) a unit, impossible. Hence every nonzero root, and every witness
// (the witness cannot be 0 because its derivative has nonzero constant
// term a_m), reduces to 1. The all-unit pattern is therefore the relevant
// sharp filter; keep the 16-pattern census above as a conservative audit.
const allUnit=[];
for(const S of first){
 if(!S.includes(19))continue;
 const others=S.filter(m=>m!==19),b=new Map();
 for(const m of others){
  let v=choose(20,m)/19;
  for(const j of others)if(j<m)v+=choose(20-j,m-j)*b.get(j);
  b.set(m,mod19(-v));
 }
 if(mod19(others.reduce((sum,m)=>sum+m*b.get(m),0))===1)allUnit.push(S);
}
console.log(JSON.stringify({
 total:all.length,
 first_stage_survivors:first.length,
 conservative_zero_or_unit_residue_supports:second.length,
 conservative_patterns:second,
 hensel_forced_all_unit_supports:allUnit
},null,2));
if(first.length!==54||second.length!==28||allUnit.length!==5)process.exitCode=1;
