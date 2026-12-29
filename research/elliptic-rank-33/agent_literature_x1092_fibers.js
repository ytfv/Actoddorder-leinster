// https://elliptic-rank.icarm.cloud/curve/3842 (X1092). Node.js.
function model(m,n){
 m=BigInt(m);n=BigInt(n)
 function form(...a){return a.reduce((s,c,i)=>s*m+BigInt(c)*n**BigInt(i),0n)}
 let L=-form(1538155,-92214,-63843),p=form(0,377221,81663),q=form(8700377,2639207,192390),D=form(0,4352378645285,2047910533662,307043378497,14459329500),E=7n*form(367337640432,81245875297,20123774463,5809845488,479378460),
 B=p*E+q*D+p*q*(L-p-q),b=L*L+4n*(D+E),c=L*B+2n*D*E,
 C=b*b-24n*c,F=36n*b*c-b**3n-216n*B*B
 return {a:[L,D+E,B,D*E,0n],C,F,D,E,p,q,b}
}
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
 for(let x=0,y=B,d=A+1,e=6;x<p;x++){N+=s[y];y=(y+d)%p;d=(d+e)%p;e=(e+6)%p}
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
let best=[],count=0,H=2800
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
 if(best.length<1500||v>best[1499].v){
 best.push({m,n,v});best.sort((a,b)=>b.v-a.v);if(best.length>1500)best.pop()
 }
 }
}
for(let r of best)r.M=model(r.m,r.n)

let control=model(45003,19591),benchmark=0
for(let p of primes)if(p>=5){
 let s=chars(p)
 benchmark+=score(control,p,s)
 if(p>251)for(let r of best)r.v+=score(r.M,p,s)
 if(p===1009||p===4001||p===10007){best.sort((a,b)=>b.v-a.v);best.length=p===1009?280:p===4001?100:60}
}
function reduce({m,n,v,M}){
 let {C,F}=M,rest=(C**3n-F**2n)/1728n,fac={},rad=1n
 if(!rest)throw Error('singular')
 for(let p of primes)while(rest%BigInt(p)===0n){
 if(!fac[p])rad*=BigInt(p)
 fac[p]=(fac[p]||0)+1;rest/=BigInt(p)
 }
 return {m,n,v,fac,rest,proxy:Math.log10(Math.abs(Number(rest*rad)))}
}
let shortlist=best.map(reduce)

function certify({m,n}){
 const {a,C,F,D,E,p,q}=model(m,n),delta=(C**3n-F**2n)/1728n
 let points=[[0n,0n],[-D,0n],[-p*q,-q*(D-p*q)]]
 for(let [x,y] of points)if(y*(y+a[0]*x+a[2])!==x*(x+D)*(x+E))throw Error('invalid')
 let rows=[],orders=[],torsion=0,piv=[]
 for(let l of primes)if(l>=5&&mod(delta,l)){
 let s=chars(l),N=l+1
 for(let i=0;i<l;i++){
 let x=BigInt(i),z=mod((a[0]*x+a[2])**2n+4n*x*(x+D)*(x+E),l)
 N+=s[z]
 if(z)continue
 let signs=points.map(([X])=>s[mod(X-x,l)])
 if(signs.includes(0))continue
 let w=signs.reduce((v,t)=>2*v+Number(t<0),0)
 for(let j=0;j<3;j++)if(w>>j&1){
 if(piv[j])w^=piv[j]
 else {piv[j]=w;rows.push([l,i,signs]);break}
 }
 }
 let g=gcd(torsion,N)
 if(g!==torsion)orders.push([l,N])
 torsion=g
 if(g===1&&rows.length===3)break
 }
 if(rows.length!==3||torsion!==1)throw Error('incomplete')
 return {m,n,a_invariants:a,delta,points,rows,orders}
}
function probable(n){
 if(n<0n)n=-n
 if(n<3n)return n===2n
 let d=n-1n
 while(!(d&1n))d>>=1n
 return primes.slice(0,16).every(p=>{
 let a=BigInt(p),r=1n
 for(let e=d;e;e>>=1n,a=a*a%n)if(e&1n)r=r*a%n
 if(r===1n)return true
 for(let e=d;e<n-1n;e*=2n,r=r*r%n)if(r===n-1n)return true
 return false
 })
}
// Score = sum log(#E(Fp)/p), 5..10007, skipping raw bad primes.
// proxy = log10 of product of distinct trial factors times abs(rest).
// restPRP uses 16 Miller-Rabin bases. Neither primality nor conductor certified.
// On completing the square each simple root e gives a Kummer character
// Legendre(x-e). Rows [prime,e,signs] have binary rank 3. Gcd of the
// displayed group orders is one, excluding torsion by good reduction.
// Hence the three sections are independent on each listed fiber, and
// also over Q(t) by specialization. No larger rank is asserted.
// In V8 the 60 j invariants were distinct and disjoint from 2938 branch
// equation records (a, a_invariants, ainvs or ainvariants in JSON files).
let candidates=shortlist.map(r=>({...r,restPRP:probable(r.rest),...certify(r)}))
console.log(JSON.stringify({count,benchmark,candidates},(_,v)=>typeof v==='bigint'?String(v):v,2))
