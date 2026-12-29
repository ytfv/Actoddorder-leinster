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

// Hensel at the simple residue root 0 forces every support-index witness
// to reduce to 1: if one reduced to 0, it would equal the exact root 0,
// and its derivative equation would force its support coefficient to vanish.
function allUnitObstruction(U){
 const c=new Map([[0,1]]);
 for(const m of U){
  let value=0;
  for(const [j,cj] of c)if(j<m)value+=choose(m,j)*cj;
  c.set(m,mod19(-value));
 }
 let total=19-1;
 for(const m of U){
  const W=(choose(20,m)-20*choose(19,m))/19;
  total=mod19(total+W*c.get(m));
 }
 return total===0;
}
const second=first.filter(S=>S.includes(19)&&allUnitObstruction(S.filter(m=>m!==19)));
const expected=[
 [3,4,10,18,19],
 [3,10,16,17,19],
 [4,5,10,17,19],
 [4,10,12,17,19],
 [8,10,16,17,19]
];
if(JSON.stringify(second)!==JSON.stringify(expected))process.exitCode=1;
console.log(JSON.stringify({total:all.length,first_stage_survivors:first.length,second_stage_survivors:second.length,second},null,2));
if(first.length!==54||second.length!==5)process.exitCode=1;
