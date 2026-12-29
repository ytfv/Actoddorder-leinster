// X1092 from https://elliptic-rank.icarm.cloud/curve/3842 (ICARM, NSF DMS 2425401).
// Adapted from agent_X2820_sections.js. No control point search.
// Run node agent_literature_x1092_sections.js in this directory.
// Add --recover to reconstruct the basis from scratch. Enumerate quartic X
// mod p, test for sextic squares, Newton lift the full-rank solutions,
// reconstruct rationals and verify the identities over Q[T].
// Output sections: coefficients X[0..4],Y[0..6] in ascending powers, n/d.
// Short equation Y^2=X^3-27 c4 X-54 c6 with homogeneous coefficients at m/n.
// Raw points [x_num,x_den,y_num,y_den] on the accompanying a_invariants.
// X=36x+3b2, Y=108(2y+a1*x+a3). Both equations are checked.
// For each good prime and simple root t, the Legendre symbol of X-t
// is a character by the chord law (product of three values is a square).
// Use derivative at (t,0), +1 at infinity. Each saved [p,t] row raises
// binary rank. Rank 16 forces even relation coefficients. At no2 a good
// cubic has no root, excluding rational 2-torsion. Halving any relation
// repeatedly proves independence. This proves a lower bound only.
function model(m,n){
 m=BigInt(m);n=BigInt(n)
 function form(...a){return a.reduce((s,c,i)=>s*m+BigInt(c)*n**BigInt(i),0n)}
 let L=-form(1538155,-92214,-63843),p=form(0,377221,81663),q=form(8700377,2639207,192390),D=form(0,4352378645285,2047910533662,307043378497,14459329500),E=7n*form(367337640432,81245875297,20123774463,5809845488,479378460),
 B=p*E+q*D+p*q*(L-p-q),b=L*L+4n*(D+E),c=L*B+2n*D*E,
 C=b*b-24n*c,F=36n*b*c-b**3n-216n*B*B
 return {a:[L,D+E,B,D*E,0n],C,F,D,E,p,q,b}
}

function coefficients(k,n){
 let values=Array.from({length:n+1},(_,i)=>model(i,1)[k]),c=values.map(()=>0n),poly=[1n],fac=1n
 for(let i=0;i<=n;i++){
 if(values[0]%fac)throw Error('interpolation')
 poly.forEach((a,j)=>c[j]+=a*(values[0]/fac))
 values=values.slice(1).map((a,j)=>a-values[j])
 poly=[...poly,0n].map((a,j)=>(poly[j-1]||0n)-BigInt(i)*a)
 fac*=BigInt(i+1)
 }
 return c.reverse().map(String)
}
const f={id:3842,c4:coefficients('C',8),c6:coefficients('F',12)}
const gcd=(a,b)=>b?gcd(b,a%b):a<0?-a:a
function exact(f,a,b){
 let [C,D]=[f.c4,f.c6].map(v=>v.reduce((s,x,i)=>s*BigInt(a)+BigInt(x)*BigInt(b)**BigInt(i),0n))
 return [C,D]
}
const primes=[]
for(let p=5;p<=16001;p+=2)if(p%3&&primes.every(q=>p%q))primes.push(p)
function polys(f,p){return [f.c4,f.c6].map((v,i)=>v.map(x=>Number((BigInt(x)*BigInt(i?-54:-27)%BigInt(p)+BigInt(p))%BigInt(p))).reverse())}
function mul(a,b){let c=Array(a.length+b.length-1).fill(0);a.forEach((x,i)=>b.forEach((y,j)=>c[i+j]+=x*y));return c}

function enumerate(f,p){
 let [a,b]=polys(f,p),sq=Array(p).fill(-1),out=[]
 for(let i=0;i<p;i++)sq[i*i%p]=i
 let ev=(v,t)=>v.reduceRight((s,x)=>(s*t+x)%p,0)
 let A=Array.from({length:p},(_,t)=>ev(a,t)),B=A.map((_,t)=>ev(b,t))
 let inv=Array.from({length:p},(_,x)=>sq.findIndex((_,j)=>j*x%p==1))
 for(let l=0;l<p;l++){
 if(sq[(l*l*l+a[8]*l+b[12])%p]<0)continue
 for(let c=0;c<p;c++){
 if(sq[(c*c*c+A[0]*c+B[0])%p]<0)continue
 for(let j=0;j<p;j++)for(let K=0;K<p;K++)outer:for(let m=0;m<p;m++){
 for(let t=1;t<p;t++){let z=((((l*t+m)*t+K)*t+j)*t+c)%p;if(sq[(z*z*z+A[t]*z+B[t])%p]<0)continue outer}
 let x=[c,j,K,m,l]
 let h=mul(mul(x,x).map((v,i)=>v+a[i]),x).map((v,i)=>(v+b[i])%p)
 let k=h.findIndex(Boolean);if(k<0||k%2||sq[h[k]]<0)continue
 let y=Array(7).fill(0);y[k/2]=sq[h[k]]
 for(let i=k/2+1;i<7;i++){
 let v=h[i+k/2];for(let j=k/2+1;j<i;j++)v-=y[j]*y[i+k/2-j]
 y[i]=(v*inv[2*y[k/2]%p]%p+p)%p
 }
 if(mul(y,y).every((v,i)=>v%p==h[i]))out.push(x.concat(y))
 }
 }}return out
}
function jac(f,p,v){
 let x=v.slice(0,5),y=v.slice(5),a=polys(f,p)[0],u=mul(x,x).map((z,i)=>(3*z+a[i])%p)
 let M=Array.from({length:13},(_,i)=>Array.from({length:25},(_,j)=>j<5?u[i-j]||0:j<12?(p*2-2*(y[i-j+5]||0))%p:+(j-12==i)))
 let r=0,cols=[]
 for(let j=0;j<12;j++){
 let t=M.findIndex((row,i)=>i>=r&&row[j]);if(t<0)continue
 let inv=1;while(inv*M[t][j]%p!=1)inv++
 ;[M[r],M[t]]=[M[t],M[r]]
 M[r]=M[r].map(z=>z*inv%p)
 for(let i=0;i<13;i++)if(i!=r&&M[i][j])M[i]=M[i].map((z,k)=>(z-M[i][j]*M[r][k]%p+p)%p)
 cols.push(j);r++
 }
 return {M,cols,r}
}
function err(f,v){
 let x=v.slice(0,5),y=v.slice(5)
 function prod(a,b){let c=Array(a.length+b.length-1).fill(0n);a.forEach((z,i)=>b.forEach((w,j)=>c[i+j]+=z*w));return c}
 let h=prod(y,y),a=f.c4.slice().reverse().map(BigInt),b=f.c6.slice().reverse().map(BigInt)
 return prod(prod(x,x).map((z,i)=>z-27n*a[i]),x).map((z,i)=>h[i]-z+54n*b[i])
}
function lift(f,p,v,limit=80){
 let {M,cols,r}=jac(f,p,v),P=BigInt(p),q=P,w=v.map(BigInt)
 for(let k=1;k<=limit;k++){
 let e=err(f,w).map(z=>Number(z/q%P)),b=M.map(row=>row.slice(12).reduce((s,z,j)=>s+z*e[j],0)%p)
 if(b.slice(r).some(Boolean))return -k
 if(r<12)return r
 w=w.map((z,i)=>z+q*BigInt((b[i]+p)%p));q*=P
 }
 return w.map(z=>String(z>q/2n?z-q:z))
}
function rat(z,q){
 let a=q,b=(BigInt(z)+q)%q,c=0n,d=1n
 while(2n*b*b>q){let t=a/b;[a,b,c,d]=[b,a-t*b,d,c-t*d]}
 return d<0n?[-b,-d]:[b,d]
}
function recover(f,p,w,k=80){
 let v=w.map(z=>rat(z,BigInt(p)**BigInt(k+1)))
 let d=v.reduce((s,[a,b])=>s*b/gcd(s,b),1n)
 let X=v.slice(0,5).map(([a,b])=>a*d**2n/b),Y=v.slice(5).map(([a,b])=>a*d**3n/b)
 let g={c4:f.c4.map(z=>BigInt(z)*d**4n),c6:f.c6.map(z=>BigInt(z)*d**6n)}
 if(err(g,X.concat(Y)).some(Boolean))return null
 return v.map(([a,b])=>a+'/'+b)
}
function witness(f,sections,a,b){
 let [C,D]=exact(f,a,b),A=-27n*C,B=-54n*D
 function ev(v){
 let d=1n,x=0n
 v.forEach((z,i)=>{let [n,m]=z.split('/').map(BigInt);x=x*BigInt(a)*m+n*d*BigInt(b)**BigInt(i);d*=m;let g=gcd(x,d);x/=g;d/=g})
 return [x,d]
 }
 let points=sections.map(v=>{
 let [x,u]=ev(v.slice(0,5).reverse()),[y,w]=ev(v.slice(5).reverse())
 if(y*y*u**3n!=w*w*(x**3n+A*x*u*u+B*u**3n))throw Error("point")
 return [x,u,y,w].map(String)
 })
 let pivots={},rows=[],no2=0
 for(let p of primes){
 let P=BigInt(p),c=Number(A%P+P),d=Number(B%P+P)
 if((4*c**3+27*d*d)%p==0)continue
 let squares=new Set(),roots=[]
 for(let t=0;t<p;t++){squares.add(t*t%p);if(((t*t+c)*t+d)%p==0)roots.push(t)}
 if(!roots.length&&!no2)no2=p
 for(let t of roots){
 let row=points.map(([x,u])=>{
 let h=BigInt(u)%P;if(!h)return 0
 let z=(BigInt(x)-BigInt(t)*h)*h%P
 return +!squares.has(z?Number((z+P)%P):(3*t*t+c)%p)
 })
 for(let j=0;j<row.length;j++)if(row[j]){
 if(!pivots[j]){pivots[j]=row;rows.push([p,t]);break}
 row=row.map((z,k)=>z^pivots[j][k])
 }
 }
 if((rows.length==points.length&&no2)||p>1000)break
 }
 let indices=Object.keys(pivots).map(Number)
 return {id:f.id,a,b,A:String(A),B:String(B),no2,rows,indices,points}
}
function checkSection(f,s){
 let v=s.map(z=>z.split('/').map(BigInt))
 if(v.length!==12||v.some(([a,b])=>!(b>0n)))throw Error("invalid")
 let d=v.reduce((d,[a,b])=>d*b/gcd(d,b),1n)
 let g={c4:f.c4.map(z=>BigInt(z)*d**4n),c6:f.c6.map(z=>BigInt(z)*d**6n)}
 if(err(g,v.map(([a,b],i)=>a*d**(i<5?2n:3n)/b)).some(Boolean))throw Error("section identity")
}

function discover(){
 let found=new Map()
 for(let p of [13,17,19,23,29])for(let v of enumerate(f,p)){
 let w=lift(f,p,v)
 if(Array.isArray(w)){let s=recover(f,p,w);if(s)found.set(s.slice(0,5).join(),s)}
 }
 let all=[...found.values()]
 return witness(f,all,1,1018).indices.map(i=>all[i])
}
function norm(x,d){let g=gcd(x,d);return [x/g,d/g]}
function raw(point,M){
 let [X,U,Y,V]=point.map(BigInt),[l,d,k,h]=M.a
 let [x,u]=norm(X-3n*M.b*U,36n*U)
 let [y,v]=norm(Y*u-108n*V*(l*x+k*u),216n*V*u)
 if(y*y*u**3n+y*v*(l*x+k*u)*u*u!==v*v*(x**3n+d*x*x*u+h*x*u*u))throw Error("raw point")
 return [x,u,y,v].map(String)
}
function prove(input,sections){
 sections.forEach(s=>checkSection(f,s))
 if(sections.length!==16)throw Error("section count")
 let results=input.candidates.map(({m,n,a_invariants})=>{
 let M=model(m,n)
 if(M.a.join()!=a_invariants.join())throw Error('model')
 let w=witness(f,sections,m,n)
 if(w.indices.length!==16||!w.no2)throw Error('independence '+m+'/'+n+' '+w.indices.length)
 return {m,n,a_invariants,A:w.A,B:w.B,no2:w.no2,rows:w.rows,points:w.points.map(P=>raw(P,M))}
 })
 return {sections,results}
}

const input=require('./agent_literature_x1092_fibers.json')
const proof=require('./agent_literature_x1092_sections.json')
const sections=process.argv.includes('--recover')?discover():proof.sections
if(JSON.stringify(prove(input,sections))!==JSON.stringify(proof))throw Error('certificate mismatch')
console.log(proof.results.length,'fibers with 16 independent points each')
