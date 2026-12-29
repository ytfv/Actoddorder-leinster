/*
node agent_X1152_sections4239.cjs --sections > sections.jsonl
node agent_X1152_bisection4239.cjs sections.jsonl --search
Uses ICARM #4239 as in companion script. No descent.
Write Z=2y+Lx+B0, F=4x^3+A x^2+B x+C, Z^2=F.
First recovered section S=(u,w) in (x,Z) coordinates has integral
values at interpolation nodes. For Z=w+m(x-u) the residual equation
in z=x-u is 4z^2+(12u+A-m^2)z+F'(u)-2mw=0.
Take m=0. With b=12u+A, D=b^2-16F'(u), W^2=D(T),
R=(u+(-b+W)/8,w). Membership follows by substitution.
The line contains S,R and its conjugate, so trace(R)=-S.
D has degree eight and gcd(D,D')=1 modulo 19 (Euclidean degrees
below). Thus the cover is geometrically irreducible of genus 3 by
Riemann-Hurwitz. No nonconstant map from P^1 can parametrize it.

At each listed t, nonsplit gives an odd prime where D is nonsquare.
For primes in orders, D is a nonzero square mod p and reduction good.
The residue fields at split primes are F_p. The coprime orders imply
trivial torsion over Q(sqrt(D(t))) by injectivity at good odd primes
of local degree one. Hence R minus its distinct conjugate has infinite
order. Subtract conjugate relations to see R independent of all rational
points. The 17 pivot columns of q are independent by the Kummer
calculation in the companion file (rows list [p,root]). This proves
rank >=18 over each QUADRATIC FIELD and over Q(T,W) by specialization,
only >=17 over Q on these fibers. No rank jump over Q established.
Recorded exact data:
[{"p":19,"coef":[3,5,17,8,9,10,12,8,11],"degrees":[7,6,5,4,3,2,1,0]},{"q":{"t":"31037","s":"1","a":["449397827164186","-68749511461990539384304762848","-12153361677191630319163129330721916953993760","1088935980986757630966696733433057909063911087618887671040","0"],"delta":"41852970244097830521922676274240677738737947885540152618149241694792463950846883113769425139035828544560927727165092782618250165910056353452263366106044518806189611417600000","integral":112,"orders":[[11,18],[29,39],[31,43]],"rows":[[11,7],[37,10],[41,4],[43,10],[53,20],[59,11],[59,30],[61,20],[71,54],[73,17],[73,37],[79,29],[79,45],[89,32],[101,85],[103,92],[109,30]],"indices":[0,1,2,3,4,5,6,7,8,9,10,13,14,17,18,21,38]},"u":"24888918432466777650185175120","w":"-817436719804733146477915684550471997043200","b":"225627382401530766539604092644","D":"95226129007834067095791559755433299749040666544481651915536","nonsplit":29,"orders":[[11,18],[31,43]]},{"q":{"t":"32051","s":"1","a":["479242637852398","-78183871258445877355474405860","-14738952136454960768808091538000622782832000","1408305002994744391934096375722521726004002359159016396000","0"],"delta":"90534568268722310548741820698415308723517389940688244601208588910021223430265245052280019423864290758530514375453462968610871427840811289407067543231996480583165753600000000","integral":123,"orders":[[17,25],[37,45],[41,51]],"rows":[[43,36],[47,17],[53,4],[53,47],[59,40],[61,9],[67,40],[71,7],[71,52],[73,60],[83,37],[89,68],[109,43],[127,49],[131,14],[137,81],[139,87]],"indices":[0,1,2,3,4,5,6,7,8,9,10,13,14,17,18,21,38]},"u":"28304269289093428851097449000","w":"-991330444132873588998413697591968817474000","b":"256589252371062337104906114964","D":"123154619126895132236626838644572601078537831236548064977296","nonsplit":37,"orders":[[17,25],[41,51]]}]

Search across 225 traces. Clear denominators by x -> d^2 x, Z -> d^3 Z.
Enumerate quadratic m mod p, seek discriminant H^2 Q with H monic
cubic, Q separable quadratic. Interpolate at 0..8 and prefilter by
gcd with derivative of degree 3. Lift nonsingular solutions of nine
coefficient conditions via evaluations. Check reconstructed equality
at nine nodes (degree <=8). Both 19 and 29 runs returned [].
This search misses bad reductions, roots at infinity, singular lifts,
p-denominators, very large coefficients and non-polynomial slopes.
It does NOT rule out other rational bisections.
*/
function model(t,s=1n){
let L=466548n*t*t-828066n*t*s+32416n*s*s
let P=-478380n*t*t-1076788n*t*s+103008n*s*s
let Q=82612n*t*t-180205n*t*s+81622n*s*s
let D=-26666192028n*t**4n-91335649060n*t**3n*s+11566653808n*t*t*s*s+239872553168n*t*s**3n-53374213248n*s**4n
let E=-47423161625n*t**4n+118525002574n*t**3n*s-104259187849n*t*t*s*s+76235905664n*t*s**3n-24372268764n*s**4n
let B=P*E+Q*D+P*Q*(L-P-Q)
return [L,D+E,B,D*E,0n]}
function cubic(t,x){let [a,b,c,d]=model(t);return (a*x+c)**2n+4n*x*(x*x+b*x+d)}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a}
function frac(a,b){let g=gcd(a,b);return [a/g,b/g]}
function spec(v,t,s){
 let n=v.length,h=0n,d=1n
 for(let i=0;i<n;i++){
 let [a,b]=v[i].map(BigInt)
 for(let j=0;j<n;j++)if(i!==j){a*=t-BigInt(j)*s;b*=BigInt(i-j)}
 if(b<0n){a=-a;b=-b}
 ;[h,d]=frac(h*b+a*d,d*b)
 }
 return [h,d]
}
function data(t,s){
 let a=model(t,s),[l,b,c,d]=a,A=l*l+4n*b,B=2n*l*c+4n*d,C=c*c
 let delta=(A*A*B*B-16n*B**3n-4n*A**3n*C-432n*C*C+72n*A*B*C)/16n
 return {a,A,B,C,delta}
}

function constants([X,Y]){
 let d=[...X,...Y].reduce((d,[,b])=>d*BigInt(b)/gcd(d,BigInt(b)),1n)
 let rows=Array.from({length:9},(_,i)=>{
 let t=BigInt(i),[u,v]=spec(X,t,1n),[w,h]=spec(Y,t,1n),x=u*d*d/v,y=w*d**3n/h,{A,B}=data(t,1n)
 A*=d*d;B*=d**4n
 return [12n*x+A,32n*y,-16n*(12n*x*x+2n*A*x+B)]
 })
 return {d,rows}
}
let primes=[]
for(let p=5;p<=3001;p+=2)if(!primes.some(q=>p%q===0)&&p%3)primes.push(p)
function analyze(t,s){
 let {a,A,B,C,delta}=data(t,s)
 let points=sections.map(([x,y])=>{
 let [u,v]=spec(x,t,s),[w,h]=spec(y,t,s)
 if(w*w*v**3n!==h*h*(4n*u**3n+A*u*u*v+B*u*v*v+C*v**3n))throw Error('point')
 return [[u,v],frac(w*v-h*(a[0]*u+a[2]*v),2n*h*v)]
 })
 let basis=[],orders=[],g=0n,counts=[],rows=[]
 for(let p of primes){
 let P=BigInt(p)
 if(delta%P===0n){counts.push(0);continue}
 let [b,c,d]=[A,B,C].map(z=>Number((z%P+P)%P))
 let leg=new Int8Array(p).fill(-1);for(let j=1;j<p;j++)leg[j*j%p]=1;leg[0]=0
 let N=p+1
 for(let j=0;j<p;j++){
 let f=(((4*j+b)*j+c)*j+d)%p;N+=leg[f]
 if(f||p>401)continue
 let r=0n
 points.forEach(([[u,v]],i)=>{
 let z=(u-BigInt(j)*v)*v%P
 if(!z&&v%P)z=BigInt((12*j*j+2*b*j+c)%p)
 if(leg[Number((z+P)%P)]===-1)r|=1n<<BigInt(i)
 })
 for(let i=0;r;i++)if((r>>BigInt(i))&1n){
 if(basis[i])r^=basis[i]
 else{basis[i]=r;rows.push([p,j]);break}
 }
 }
 counts.push(N)
 if(g!==gcd(g,BigInt(N))){g=gcd(g,BigInt(N));orders.push([p,N])}
 }
 return {t,s,a,delta,integral:points.filter(q=>q[0][1]===1n).length,orders,rows,indices:basis.flatMap((r,i)=>[i]),counts}
}

function proof(t){
 let s=1n,q=analyze(t,s),{A,B,C}=data(t,s)
 let [[u,v],[w,h]]=sections[0].map(z=>spec(z,t,s))
 if(v!==1n||h!==1n)throw Error('nonintegral')
 let b=12n*u+A,c=12n*u*u+2n*A*u+B,D=b*b-16n*c
 let nonsplit=0,orders=[],g=0n
 for(let [i,p] of primes.entries()){
 let n=q.counts[i],r=Number((D%BigInt(p)+BigInt(p))%BigInt(p))
 if(!n||!r)continue
 if(!Array.from({length:p},(_,j)=>j*j%p).includes(r)){nonsplit=p;continue}
 if(g!==gcd(g,BigInt(n))){g=gcd(g,BigInt(n));orders.push([p,n])}
 if(g===1n&&nonsplit)break
 }
 delete q.counts
 return {q,u,w,b,D,nonsplit,orders}
}
function genus(p){
 let {rows}=constants(sections[0])
 let mod=x=>(x%p+p)%p,inv=x=>{for(let i=1;i<p;i++)if(mod(x*i)===1)return i;throw Error('zero')}
 let f=Array(9).fill(0)
 rows.forEach(([a,b,c],i)=>{
 let l=[Number((a*a+c)%BigInt(p))]
 for(let j=0;j<9;j++)if(i!==j)l=Array.from({length:l.length+1},(_,k)=>mod(((l[k-1]||0)-j*(l[k]||0))*inv(i-j)))
 f=f.map((v,j)=>mod(v+l[j]))
 })
 if(!f[8])return
 let g=f.slice(1).map((x,i)=>mod(x*(i+1))),degrees=[],coef=f.slice()
 while(g.length){
 degrees.push(g.length-1)
 while(f.length>=g.length){
 let m=mod(f.at(-1)*inv(g.at(-1)))
 g.forEach((v,j)=>f[f.length-g.length+j]=mod(f[f.length-g.length+j]-m*v))
 while(f.length&&!f.at(-1))f.pop()
 }
 ;[f,g]=[g,f]
 }
 return {p,coef,degrees}
}
const sections=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8').trim().split('\n').at(-1))
const encode=x=>JSON.stringify(x,(_,v)=>typeof v==='bigint'?String(v):v)
const results=[genus(19),proof(31037n),proof(32051n)]
console.log(encode(results))
function search(sections,p){
 const P=BigInt(p),mod=x=>(x%p+p)%p,red=x=>mod(Number(x%P))
 let inv=Array.from({length:p},(_,i)=>{for(let j=1;j<p;j++)if(i*j%p===1)return j})
 let L=Array.from({length:9},(_,i)=>{
 let a=[1]
 for(let j=0;j<9;j++)if(i!==j)a=Array.from({length:a.length+1},(_,k)=>mod(((a[k-1]||0)-j*(a[k]||0))*inv[mod(i-j)]))
 return a})
 let out=[]
 for(let [idx,S] of sections.entries()){
 let {d,rows}=constants(S)
 if(d%P===0n)continue
 let tab=rows.map(r=>{let [a,b,c]=r.map(red);return inv.map((_,m)=>mod((a-m*m)**2+b*m+c))})
 let f=Array(9),g=Array(8),v=Array(9)
 for(let z=0;z<p**3;z++){
 let a=z%p,b=Math.floor(z/p)%p,c=Math.floor(z/p/p)
 for(let i=0;i<9;i++)v[i]=tab[i][(a+i*(b+i*c))%p]
 for(let i=0;i<9;i++){let n=0;for(let j=0;j<9;j++)n+=L[j][i]*v[j];f[i]=n%p;if(i)g[i-1]=i*f[i]%p}
 if(!f[8])continue
 let h=f,k=g,e=8,l=7
 while(l>=3){
 for(let i=e;i>=l;i--){
 let m=h[i]*inv[k[l]]%p
 for(let j=0;j<l;j++)h[i-l+j]=mod(h[i-l+j]-m*k[j])
 }
 let tmp=h;h=k;k=tmp;e=l;--l;while(l>=0&&!k[l])--l
 }
 if(e!==3||l>=0)continue
 let H=h.slice(0,4).map(x=>x*inv[h[3]]%p)
 let q=[]
 for(let i=0;i<9;i++){let n=0;for(let j=0;j<9;j++)n+=L[j][i]*v[j];f[i]=n%p}
 for(let i=2;i>=0;i--){
 q[i]=f[i+6]
 for(let j=0;j<4;j++)for(let k=0;k<4;k++)f[i+j+k]=mod(f[i+j+k]-q[i]*H[j]*H[k])
 }
 if(f.some(Boolean))continue
 let r=lift(rows,[a,b,c,...H.slice(0,3),...q])
 if(r)out.push([idx,r])
 }
 }
 return out
function rat(x,m){
 let a=m,b=(x%m+m)%m,u=0n,v=1n
 while(2n*b*b>m){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}
 return v<0n?[-b,-v]:[b,v]
}

 function lift(rows,z){
 function eq(i,x){
 let t=BigInt(i),[a,b,c]=rows[i], [u,v,w,h,j,k,r,s,l]=x
 let m=u+t*(v+t*w),H=h+t*(j+t*(k+t)),Q=r+t*(s+t*l)
 let grad=[4n*m*(m*m-a)+b,-2n*H*Q,-H*H].flatMap(g=>[g,g*t,g*t*t])
 return [(a-m*m)**2n+b*m+c-H*H*Q,grad]
 }
 let x=z.map(BigInt)
 let M=rows.map((_,i)=>[...eq(i,x)[1].map(red),...rows.map((_,j)=>+(i===j))])
 for(let i=0;i<9;i++){
 let j=M.findIndex((r,k)=>k>=i&&r[i]);if(j<0)return
 ;[M[i],M[j]]=[M[j],M[i]]
 let w=inv[M[i][i]]
 M[i]=M[i].map(v=>mod(v*w))
 M=M.map((r,j)=>j===i?r:r.map((v,k)=>mod(v-r[i]*M[i][k])))
 }
 let m=P
 for(let i=1;i<120;i++){
 let b=rows.map((_,j)=>red(-eq(j,x)[0]/m))
 x=x.map((v,j)=>v+m*BigInt(M[j].slice(9).reduce((a,w,k)=>a+w*b[k],0)%p))
 m*=P
 }
 let R=x.map(v=>rat(v,m))
 if(R.some(([a,b])=>b>10n**60n))return
 let D=R.reduce((u,[,b])=>u*b,1n)
 let [u,v,w,h,j,k,r,s,l]=R.map(([a,b])=>a*D/b)
 if(s*s===4n*r*l)return
 if(rows.every(([a,b,c],i)=>{
 let t=BigInt(i),m=u+t*(v+t*w),H=h+t*(j+t*(k+t*D)),Q=r+t*(s+t*l)
 return (a*D*D-m*m)**2n+b*m*D**3n+c*D**4n===H*H*Q*D
 }))return R
 }
}

if(process.argv.includes('--search'))for(let p of [19,29])console.log(p,encode(search(sections,p)))
