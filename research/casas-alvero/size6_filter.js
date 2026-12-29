// Degree-20 support-size-six necessary modular filters.
// Exact integer / finite-field arithmetic only; the final five supports are
// then excluded by the valuation/Taylor argument in sparse_five_support.md.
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
function rec(start,s){if(s.length===6){all.push(s);return}for(let t=start;t<I.length;t++)rec(t+1,[...s,I[t]])}rec(0,[]);
function anySupport(S,p){
 let q=1,n=20;while(n%p===0){n/=p;q*=p;}
 const T=S.filter(m=>m%q===0).map(m=>m/q).filter(m=>choose(n,m)%p!==0);
 return T.length>=3 || T.some(m=>choose(n,m)%p===1) || (T.length===2&&pairGcd(n,T[0],T[1],p));
}
const primes=[2,3,5,11,13,17,19];
const first=all.filter(S=>primes.every(p=>anySupport(S,p)));
const mod19=x=>((x%19)+19)%19;

// At p=19 the first-stage reduction is X^20 + a_19 X, with a_19 a unit.
// After scaling its unique nonzero root to 1 it is X(X-1)^19. Since f(0)=0
// exactly and 0 is a simple root of the reduction, it is the only root
// reducing to 0. Every witness r_m for m in the support is nonzero (the
// relevant Hasse derivative at 0 equals a_m), hence every r_m reduces to 1.
// Write a_m=19*b_m for m<19 and apply the divided recurrence at r_m=1.
const second=first.filter(S=>{
 if(!S.includes(19))return false;
 const b=[];
 for(const m of S.filter(m=>m!==19)){
  let v=choose(20,m)/19;
  for(const [j,bj] of b)v+=choose(20-j,m-j)*bj;
  b.push([m,mod19(-v)]);
 }
 // f'(r_19)-f(r_19)/r_19=0, with r_19 reducing to 1.
 return mod19(b.reduce((t,[j,bj])=>t+j*bj,0))===1;
});
console.log(JSON.stringify({total:all.length,first_stage_survivors:first.length,second_stage_survivors:second.length,second},null,2));
const expected=[
 [2,3,4,10,12,19],
 [2,4,10,12,18,19],
 [2,4,10,17,18,19],
 [3,4,5,10,13,19],
 [3,4,9,10,12,19],
 [3,4,10,12,15,19],
 [3,4,10,13,18,19],
 [3,6,10,16,17,19],
 [3,7,9,10,16,19],
 [4,10,16,17,18,19],
 [6,10,15,16,17,19],
 [7,8,10,16,17,19],
 [9,10,15,16,17,19],
 [10,12,13,16,17,19]
];
if(first.length!==348||second.length!==14||JSON.stringify(second)!==JSON.stringify(expected))process.exitCode=1;

