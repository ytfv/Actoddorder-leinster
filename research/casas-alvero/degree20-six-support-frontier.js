#!/usr/bin/env node
// Degree-20 six-index support frontier: exact modular filters and Taylor data mod 19.
const choose = (n,k) => { let x=1n; for(let j=1;j<=k;j++) x=x*BigInt(n-j+1)/BigInt(j); return Number(x); };
const mod = (x,p) => ((x%p)+p)%p;
function pairPossible(n,a,b,p) {
  const A=mod(-choose(n,a),p), c=mod(choose(n,b),p), e=mod(choose(n-a,b-a),p);
  if(!A || !mod(1+A,p)) return false;
  const trim=f=>{while(f.length && f.at(-1)===0) f.pop(); return f;};
  const inv=x=>{for(let j=1;j<p;j++) if(mod(j*x,p)===1) return j; throw Error("zero inverse");};
  const rem=(f,g)=>{let r=f.slice(),v=inv(g.at(-1)); while(r.length>=g.length){const k=r.length-g.length,t=mod(r.at(-1)*v,p);for(let j=0;j<g.length;j++)r[j+k]=mod(r[j+k]-t*g[j],p);trim(r);}return r;};
  const add=(f,g)=>trim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)+(g[i]||0),19)));
  const mono=(v,k)=>mod(v,p)===0?[]:[...Array(k).fill(0),mod(v,p)];
  const P=add(add([mod(1+A,p)],mono(-c,b)),mono(-A*e,b-a));
  const Q=add(mono(1-c,a),[mod(A*(1-e),p)]);
  let f=P,g=Q; while(g.length){const h=rem(f,g);f=g;g=h;} return f.length>1;
}
function passesPrime(S,p) {
  let q=1,n=20; while(n%p===0){n/=p;q*=p;}
  const T=S.filter(m=>m%q===0).map(m=>m/q).filter(m=>choose(n,m)%p!==0);
  return T.length>=3 || T.some(m=>choose(n,m)%p===1) || (T.length===2 && pairPossible(n,T[0],T[1],p));
}
function addPoly(f,g,k=1) {
  const h={...f}; for(const [e,v] of Object.entries(g))h[e]=(h[e]||0)+k*v;
  for(const e of Object.keys(h))if(!h[e])delete h[e]; return h;
}
function mulPoly(f,g) {
  const h={};
  for(const [es,v] of Object.entries(f)) for(const [fs,w] of Object.entries(g)) {
    const e=es.split(",").map((x,i)=>+x+(+fs.split(",")[i]));
    if(e.reduce((a,b)=>a+b,0)<=2){const key=e.join(",");h[key]=(h[key]||0)+v*w;}
  }
  return h;
}
function powPoly(f,k,d) {
  let h={[Array(d).fill(0).join(",")]:1}; for(let i=0;i<k;i++)h=mulPoly(h,f); return h;
}
function taylorData(S) {
  const inds=S.filter(m=>m<19),d=inds.length,z=Array(d).fill(0).join(","); let c={0:{[z]:1}};
  for(let ix=0;ix<d;ix++){
    const m=inds[ix],w={[z]:1}; w[Array.from({length:d},(_,j)=>+(j===ix)).join(",")]=1;
    let h={}; for(const [j,v] of Object.entries(c))h=addPoly(h,mulPoly(v,powPoly(w,m-j,d)),-choose(m,+j));
    c[m]=h;
  }
  let G={[z]:-1};
  for(const [m,v] of Object.entries(c))if(+m)G=addPoly(G,v,(choose(20,+m)-20*choose(19,+m))/19);
  const gradient=inds.map((_,i)=>mod(G[Array.from({length:d},(_,j)=>+(i===j)).join(",")]||0,19));
  const quadraticUpper=[];
  for(let i=0;i<d;i++)for(let j=i;j<d;j++){
    const e=Array.from({length:d},(_,k)=>(k===i?1:0)+(k===j?1:0)).join(",");
    quadraticUpper.push(mod(G[e]||0,19));
  }
  return {support:S,constant:mod(G[z]||0,19),gradient,quadraticUpper};
}
const all=[],indices=Array.from({length:18},(_,i)=>i+2);
function generate(start,s){if(s.length===6){all.push(s);return;}for(let i=start;i<indices.length;i++)generate(i+1,[...s,indices[i]]);}
generate(0,[]);
const primes=[2,3,5,11,13,17,19], first=all.filter(S=>primes.every(p=>passesPrime(S,p)));
const survivors=first.filter(S=>{
  if(!S.includes(19))return false;
  const b=[];
  for(const m of S.filter(m=>m!==19)){
    let v=choose(20,m)/19;
    for(const [j,bj] of b)v+=choose(20-j,m-j)*bj;
    b.push([m,mod(-v,19)]);
  }
  return mod(b.reduce((t,[j,bj])=>t+j*bj,0),19)===1;
});
const result={degree:20,supportSize:6,totalSupports:all.length,afterPrimeFilters:first.length,after19FirstOrderFilter:survivors.length,candidates:survivors.map(taylorData)};
console.log(JSON.stringify(result,null,2));
if(all.length!==18564 || first.length!==348 || survivors.length!==14)process.exitCode=1;
