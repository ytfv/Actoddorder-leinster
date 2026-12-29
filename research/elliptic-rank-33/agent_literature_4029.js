// Node.js, no dependencies. ICARM #4029, Ritik Jain, 2026-10-05.
// https://elliptic-rank.icarm.cloud/curve/4029/commentary-history
// https://elliptic-rank.icarm.cloud/curve/4029
function model(m,n){
 m=BigInt(m);n=BigInt(n)
 function form(...a){return a.reduce((s,c,i)=>s*m+BigInt(c)*n**BigInt(i),0n)}
 let L=form(-322136,-1021548,449964),p=form(355768,-915666,425756),q=form(22951,168966,14688),
 D=form(26832939784,66970009218,-269226474140,-118100932896,151493836288),
 E=form(6280965304,7982233950,-243288090196,58262381184,215951090688),
 B=p*E+q*D+p*q*(L-p-q),b=L*L+4n*(D+E),c=L*B+2n*D*E,
 C=b*b-24n*c,F=36n*b*c-b**3n-216n*B*B
 return {a:[L,D+E,B,D*E,0n],C,F,D,E}
}
let control=model(918256,793907)
let scale2=control.F*393399837918456093471526663384543387918952975310998452767327601n/(-7629603697573288398703049435405391106501885010047318571728018820797253457114963888955944979849n*control.C)
if(control.C!==scale2**2n*393399837918456093471526663384543387918952975310998452767327601n||control.F!==scale2**3n*(-7629603697573288398703049435405391106501885010047318571728018820797253457114963888955944979849n))throw Error('control')

let primes=[]
for(let p=2;p<=10007;p++)if(primes.every(q=>p%q))primes.push(p)
function mod(x,p){return (Number(x%BigInt(p))+p)%p}
function chars(p){
 let s=new Int8Array(p).fill(-1);s[0]=0
 for(let i=1;i<p;i++)s[i*i%p]=1
 return s
}
function score({C,F},p,s){
 let A=mod(-27n*C,p),B=mod(-54n*F,p),N=p+1
 if((4*A**3+27*B**2)%p===0)return 0
 for(let x=0;x<p;x++)N+=s[((x*x+A)*x+B)%p]
 return Math.log(N/p)
}
let tables=primes.filter(p=>p>=5&&p<=251).map(p=>{
 let s=chars(p),inv=[0],row=[]
 for(let i=1;i<p;i++){
 let j=1;while(i*j%p!==1)j++;inv.push(j)
 }
 for(let i=0;i<=p;i++)row.push(score(i===p?model(1,0):model(i,1),p,s))
 return {p,inv,row}
})
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
let best=[],count=0,H=1050
for(let n=1;n<=H;n++){
 let rows=tables.map(({p,inv,row})=>{
 let j=inv[n%p]
 return Array.from({length:p},(_,i)=>row[j?((i-H)%p+p)*j%p:p])
 })
 let sums=new Float64Array(2*H+1)
 for(let row of rows)for(let i=0,j=0;i<sums.length;i++){
 sums[i]+=row[j];if(++j===row.length)j=0
 }
 for(let m=-H;m<=H;m++)if(gcd(Math.abs(m),n)===1){
 count++
 let v=sums[m+H]
 if(best.length<600||v>best[599].v){
 best.push({m,n,v});best.sort((a,b)=>b.v-a.v);if(best.length>600)best.pop()
 }
 }
}
for(let r of best)r.M=model(r.m,r.n)
for(let p of primes)if(p>251){
 let s=chars(p)
 for(let r of best)r.v+=score(r.M,p,s)
 if(p===2003||p===10007){best.sort((a,b)=>b.v-a.v);best.length=p===2003?60:10}
}
function report({m,n,v,M}){
 let {a,C,F,D,E}=M,delta=(C**3n-F**2n)/1728n
 if(!delta)throw Error('singular')
 let smooth={},rest=delta
 for(let p of primes)while(rest%BigInt(p)===0n){rest/=BigInt(p);smooth[p]=(smooth[p]||0)+1}
 // Kummer characters x-e at simple roots e, columns P=(0,0), Q=(-D,0).
 let rows=[],torsion=0
 for(let p of primes)if(p>=5&&mod(delta,p)){
 let s=chars(p),N=p+1
 for(let x=0;x<p;x++){
 let f=mod((a[0]*BigInt(x)+a[2])**2n+4n*BigInt(x)*(BigInt(x)+D)*(BigInt(x)+E),p)
 N+=s[f]
 if(f===0){
 let l=s[(p-x)%p],r=s[mod(-D-BigInt(x),p)]
 if(l&&r&&(l<0||r<0)&&rows.every(z=>z.l!==l||z.r!==r))rows.push({p,x,l,r})
 }
 }
 torsion=gcd(torsion,N)
 if(torsion===1&&rows.length>=2)break
 }
 if(torsion!==1||rows.length<2)throw Error('certificate')
 return {m,n,score:v,a,P:[0,0],Q:[-D,0],rows,smooth,rest}
}
console.log(JSON.stringify({scale2,count,best:best.map(report)},(_,x)=>typeof x==='bigint'?String(x):x,2))

// Optional Node.js archive audit when run inside the branch directory.
if(typeof require!=='undefined'){
 const fs=require('fs')
 function pair(a){
 let [l,d,b,e,f]=a.map(BigInt),u=l*l+4n*d,v=l*b+2n*e
 return [(u*u-24n*v)**3n,(36n*u*v-u**3n-216n*(b*b+4n*f))**2n]
}
let pairs=best.map(x=>pair(x.M.a))

 for(let name of fs.readdirSync('.').filter(x=>/^(conductor|high_height)_archive_.*json$/.test(x))){
 let data=JSON.parse(fs.readFileSync(name,'utf8'))
 let records=data.original_sieve?.candidates??data
 console.error(name,records.length,records.filter(r=>{
 let [c,f]=pair(r.a_invariants)
 return pairs.some(([u,v])=>c*v===u*f)
 }).length)
 }
}
// Observed in V8 (~34 s): 1,341,031 primitive parameters. No j matches
// among 1255 conductor records and 700 high-height archived finalists.
// Rows give independent mod-2 characters because distinct nonzero rows
// in F2^2 span. Good reduction group orders with gcd one exclude torsion
// (all primes used are odd). Thus rank >=2 only. No upper bound tested.
// smooth records trial division of raw discriminant, rest can be composite.
// Run node agent_literature_4029.js and compare stdout with the JSON.
