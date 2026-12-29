// Modular sieve for simultaneous split norm-10 bisections on X948.
// Uses the verified section/lattice data from agent_alternative_trace.js.
// Necessary modular square tests only; unknown primes/poles never exclude.
// Exact rational lifting and independent-point checks are a separate gate.
const fs=require('fs');
const src=fs.readFileSync(__dirname+'/agent_alternative_trace.js','utf8').split('const covers=')[0];
const {A,B,X,Y,vectors}=new Function(src+'\nreturn {A,B,X,Y,vectors};')();
const [shard=0,shards=4,H=30]=process.argv.slice(2).map(Number);
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
let ts=[];
for(let n=1;n<=H;n++)for(let m=-H;m<=H;m++)if(gcd(m,n)===1)ts.push([m,n]);
const all=vectors(),V=all.filter((v,i)=>i%shards===shard);
const primes=[];for(let p=10007;primes.length<19;p+=2){let ok=true;for(let d=3;d*d<=p;d+=2)if(p%d===0){ok=false;break}if(ok)primes.push(p)}
function setup(p){
 const mod=x=>(x%p+p)%p,I=[0,1];for(let i=2;i<p;i++)I[i]=mod(-Math.floor(p/i)*I[p%i]);
 const sq=new Uint8Array(p);for(let i=0;i<p;i++)sq[i*i%p]=1;
 const ev=(r,t)=>r.reduce((s,x)=>mod(s*t+Number(x%BigInt(p))),0);
 const data=Array.from({length:19},(_,t)=>{
   let a=ev(A,t);
   const add=(P,Q)=>{if(!P)return Q;if(!Q)return P;let [x,y]=P,[u,v]=Q;
    if(x===u&&(y!==v||!y))return null;
    let m=mod(x===u?mod(3*x*x+a)*I[mod(2*y)]:mod(v-y)*I[mod(u-x)]),z=mod(m*m-x-u);return [z,mod(m*(x-z)-y)]};
   let table=X.map((r,i)=>{let P=[ev(r,t),ev(Y[i],t)],h={0:null};for(let j=1;j<=20;j++){h[j]=add(h[j-1],P);h[-j]=h[j]?[h[j][0],mod(-h[j][1])]:null}return h});
   let powers=[1];while(powers.length<10)powers.push(mod(powers.at(-1)*t));
   return {add,table,powers,a}
 });
 function quadratic(v){
  let points=[];
  let rows=data.map(({add,table,powers},t)=>{let P=null;for(let j=0;j<17;j++)if(v[j]){if(!(v[j] in table[j]))throw Error('trace coeff out of range');P=add(P,table[j][v[j]])}
   points.push(P);let [x,y]=P||[0,1];return [...powers.map(z=>P?z:0),...powers.slice(0,6).map(z=>mod(x*z)),...powers.slice(0,4).map(z=>mod(-y*z))]});
  for(let i=0;i<19;i++){let j=i;while(j<19&&!rows[j][i])j++;if(j===19)return null;let r=rows[j];rows[j]=rows[i];rows[i]=r;let d=I[r[i]];
   for(let k=i;k<20;k++)r[k]=mod(r[k]*d);
   for(j=i+1;j<19;j++){let b=rows[j],c=b[i];if(c)for(let k=i;k<20;k++)b[k]=mod(b[k]-c*r[k])}}
  let w=Array(20).fill(1);for(let i=18;i>=0;i--){let z=0;for(let j=i+1;j<20;j++)z-=w[j]*rows[i][j];w[i]=mod(z)}
  let samples=[];
  for(let t=0;t<19;t++){if(!points[t])continue;let {a,powers}=data[t],ev=(l,h)=>mod(w.slice(l,h).reduce((s,x,j)=>s+x*powers[j],0)),d=ev(16,20);if(!d)continue;
   let m=mod(ev(10,16)*I[d]),b=mod(ev(0,10)*I[d]),x=points[t][0],s=mod(m*m-x),disc=mod(s*s-4*mod(a-2*m*b-x*s));
   samples.push([t,mod(disc*I[mod(d*d)])]);
  }
  if(samples.length<5)return null;
  // Lagrange interpolate degree <=2, then cross-check remaining samples.
  let q=[0,0,0];
  for(let i=0;i<3;i++){let [t,z]=samples[i],u=samples[(i+1)%3][0],v=samples[(i+2)%3][0],c=mod(z*I[mod((t-u)*(t-v))]);
   q[0]=mod(q[0]+c);q[1]=mod(q[1]-c*(u+v));q[2]=mod(q[2]+c*u*v)}
  if(samples.some(([t,z])=>mod((q[0]*t+q[1])*t+q[2])!==z))return null;
  if(q.every(x=>!x))return null;
  return q;
 }
 let tmods=ts.map(([m,n])=>[mod(m*m),mod(m*n),mod(n*n)]);
 return {quadratic,sq,mod,tmods};
}
let active=V.map((v,i)=>({i,ids:null,unknown:0,tests:0}));
for(const p of primes){
 let {quadratic,sq,mod,tmods}=setup(p),next=[],num=0,unknown=0;
 for(let row of active){let q=quadratic(V[row.i]);if(!q){row.unknown++;unknown++;next.push(row);num+=row.ids===null?ts.length:row.ids.length;continue}
  row.tests++;let ids=row.ids===null?Array.from({length:ts.length},(_,i)=>i):row.ids;
  row.ids=ids.filter(j=>{let [a,b,c]=tmods[j];return sq[mod(q[0]*a+q[1]*b+q[2]*c)]});
  if(row.ids.length){next.push(row);num+=row.ids.length}}
 active=next;console.log('SIEVE_STAGE',p,'traces',active.length,'pairs',num,'unusable',unknown);
 if(!active.length)break;
}
let byT=Array.from({length:ts.length},()=>[]);
for(let row of active){let ids=row.ids===null?Array.from({length:ts.length},(_,i)=>i):row.ids;for(let j of ids)byT[j].push({v:V[row.i],tests:row.tests,unknown:row.unknown})}
let result=byT.map((hits,j)=>({t:ts[j].join('/'),hits})).filter(r=>r.hits.length).sort((a,b)=>b.hits.length-a.hits.length);
console.log('TRACE_COUNTS',all.length,V.length,'PARAMETERS',ts.length,'SURVIVING_PARAMETERS',result.length);
for(let r of result)console.log('COVER_SIEVE_ROW='+JSON.stringify(r));
fs.writeFileSync('covers-'+shard+'.json',JSON.stringify(result));
