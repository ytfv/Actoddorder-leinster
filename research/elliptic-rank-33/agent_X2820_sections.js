// node agent_X2820_sections.js verifies supplied data. Add --recover to repeat discovery.
// Inputs are agent_X2820_four.json and agent_X2820_witnesses.json in this directory.
// Section x[0..4], y[0..6] are concatenated in ASCENDING order, entries n/d.
// Polynomial identities checked over Z after clearing denominators. At T=a/b,
// x,y acquire factors b^4,b^6 on the raw homogeneous model (A,B in result).
// points entries are [x numerator, x denominator, y numerator, y denominator].
// Comparison score uses a separately scaled model and ignores singular reductions.
// These scores do not prove rank. No conditional upper bounds recomputed.
//
// Independence proof. At no2 the cubic has no root modulo a good prime,
// excluding rational 2-torsion. At each good (p,t) in rows, t is a root.
// Reduction followed by the quadratic character of x-t is a homomorphism
// to F2 (line intersection gives a square product), using f'(t) at (t,0)
// and the trivial character at infinity. Full column rank forces any integral
// relation to have even coefficients. Since there is no rational 2-torsion,
// divide by two repeatedly. Thus the points are independent. Specialization
// also proves independence of the sections over Q(T).
//
// Discovery. Enumerate polynomial x over Fp, sieve by square values, then
// extract polynomial y. Newton lift the coefficient identity digit by digit.
// At p=13 also handle corank 1,2 by parametrizing the kernel, dividing the
// residual by p^2 and lifting when the resulting Jacobian has full rank.
// Rational reconstruction is only accepted after exact polynomial checks.
const gcd=(a,b)=>b?gcd(b,a%b):a<0?-a:a
function exact(f,a,b){
 let [C,D]=[f.c4,f.c6].map(v=>v.reduce((s,x,i)=>s*BigInt(a)+BigInt(x)*BigInt(b)**BigInt(i),0n))
 return [C,D]
}
function verify(f){
 let [C,D]=exact(f,...f.control),[c,d]=f.cc.map(BigInt)
 let [h,j,k,l,m]=f.control_a_invariants.map(BigInt),u=h*h+4n*j,v=h*k+2n*l,w=k*k+4n*m
 if(c!=u*u-24n*v||d!=-(u**3n)+36n*u*v-216n*w||C**3n*d*d!=c**3n*D*D)throw Error(f.id)
 let q=D*c/(C*d),r=BigInt(Math.round(Math.sqrt(Number(q))))
 if(C!=c*r**4n||D!=d*r**6n)throw Error('scale '+f.id+' '+q)
 return String(r)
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
}function singular(f,p,v,limit=64,min=10){
 let {M,cols,r}=jac(f,p,v),P=BigInt(p),w=v.map(BigInt),answers=[]
 if(r<min||r==12)return []
 let e=err(f,w).map(z=>Number(z/P%P)),b=M.map(row=>row.slice(12).reduce((s,z,j)=>s+z*e[j],0)%p)
 if(b.slice(r).some(Boolean))return []
 cols.forEach((j,i)=>w[j]+=P*BigInt(b[i]))
 let free=v.map((_,j)=>j).filter(j=>!cols.includes(j))
 let basis=free.map(j=>v.map((_,i)=>P*BigInt(i==j?1:cols.includes(i)?-M[cols.indexOf(i)][j]:0)))
 let evalE=x=>err(f,x).map(z=>z/(P*P))
 let combine=(x,h,t)=>x.map((z,i)=>z+h[i]*t)
 outer:for(let n=0;n<p**free.length;n++){
 let x=w,m=n
 for(let h of basis){x=combine(x,h,BigInt(m%p));m=Math.floor(m/p)}
 let E=evalE(x),R=E.map(z=>Number(z%P)),B=M.map(row=>row.slice(12).reduce((s,z,j)=>s+z*R[j],0)%p)
 if(B.slice(r).some(Boolean))continue
 cols.forEach((j,i)=>x[j]+=P*P*BigInt(B[i]))
 let H=basis.concat(cols.map(j=>v.map((_,i)=>i==j?P*P:0n)))
 let D=H.map(h=>{let a=evalE(combine(x,h,1n)),b=evalE(combine(x,h,-1n));return a.map((z,i)=>Number(((b[i]-z)/2n%P+P)%P))})
 let N=E.map((_,i)=>D.map(h=>h[i]).concat(E.map((_,j)=>+(i==j))))
 for(let j=0;j<12;j++){
 let t=N.findIndex((row,i)=>i>=j&&row[j]);if(t<0)continue outer
 let inv=1;while(inv*N[t][j]%p!=1)inv++
 ;[N[j],N[t]]=[N[t],N[j]]
 N[j]=N[j].map(z=>z*inv%p)
 for(let i=0;i<13;i++)if(i!=j&&N[i][j])N[i]=N[i].map((z,k)=>(z-N[i][j]*N[j][k]%p+p)%p)
 }
 let q=P
 for(let k=1;k<=limit;k++){
 let u=evalE(x).map(z=>Number(z/q%P)),d=N.map(row=>row.slice(12).reduce((s,z,j)=>s+z*u[j],0)%p)
 if(d[12])continue outer
 H.forEach((h,i)=>x=combine(x,h,q*BigInt(d[i])));q*=P
 }
 let a=recover(f,p,x.map(z=>String(z%q)),limit);if(a)answers.push(a)
 }
 return answers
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
function proxy(f,r){
 let [C,D]=exact(f,r.a,r.b)
 let z=C**3n-D*D
 if(!z)throw Error("singular")
 if(z<0)z=-z
 let rad=1n
 for(let p of [2,3,...primes]){
 let l=BigInt(p)
 while(C%l**4n==0n&&D%l**6n==0n){C/=l**4n;D/=l**6n;z/=l**12n}
 if(z%l==0n){rad*=l;while(z%l==0n)z/=l}
 }
 return {...r,logProxy:Math.log10(Number(rad*z)),A:String(-27n*C),B:String(-54n*D)}
}

function score(rows){
 for(let r of rows)r.score=0
 for(let p of primes){
 if(p>6007)break
 let chi=new Int8Array(p).fill(-1);chi[0]=0
 for(let x=1;x<p;x++)chi[x*x%p]=1
 for(let r of rows){
 let A=Number(BigInt(r.A)%BigInt(p))+p,B=Number(BigInt(r.B)%BigInt(p))+p
 if((4*A*A*A+27*B*B)%p==0)continue
 let n=p+1
 for(let x=0;x<p;x++)n+=chi[((x*x+A)*x+B)%p]
 r.score+=Math.log(n/p)
 }
 }
 return rows.sort((a,b)=>b.score-a.score)
}

function checkSection(f,s){
 let v=s.map(z=>z.split('/').map(BigInt))
 if(v.length!==12||v.some(([a,b])=>!(b>0n)))throw Error("invalid")
 let d=v.reduce((d,[a,b])=>d*b/gcd(d,b),1n)
 let g={c4:f.c4.map(z=>BigInt(z)*d**4n),c6:f.c6.map(z=>BigInt(z)*d**6n)}
 if(err(g,v.map(([a,b],i)=>a*d**(i<5?2n:3n)/b)).some(Boolean))throw Error("section identity")
}
function certificates(f,sections,params){
 verify(f)
 sections.forEach(s=>checkSection(f,s))
 let result=params.map(([a,b])=>{
 let w=witness(f,sections,a,b)
 if(!w.no2||w.indices.length!==sections.length)throw Error("incomplete independence proof "+f.id+" "+a+" "+w.indices.length)
 return w
 })
 return {id:f.id,sections,result,comparison:score(params.map(([a,b])=>proxy(f,{a,b})))}
}

function discover(f,i){
 let found=new Map()
 for(let p of [13,17,19,23,29,31,37]){
 if(i===3&&p>23)break
 for(let v of enumerate(f,p)){
 let w=lift(f,p,v),a=Array.isArray(w)?[recover(f,p,w)]:p===13?singular(f,p,v):[]
 for(let s of a)if(s)found.set(s.slice(0,5).join(),s)
 }
 }
 return Array.from(found.values())
}
const families=require("./agent_X2820_four.json").families
const data=require("./agent_X2820_witnesses.json")
families.forEach((f,i)=>{
 const d=data[i],params=d.result.map(w=>[w.a,w.b])
 const proof=certificates(f,d.sections,params)
 if(JSON.stringify(proof.result)!==JSON.stringify(d.result))throw Error("witness mismatch")
 proof.comparison.forEach((r,j)=>{if(Math.abs(r.score-d.comparison[j].score)>1e-9)throw Error("score mismatch")})
 console.log(f.id,d.sections.length,proof.comparison.map(r=>r.score))
 if(process.argv.includes("--recover")){
 let found=new Set(discover(f,i).map(s=>s.slice(0,5).join()))
 for(let s of d.sections)if(!found.has(s.slice(0,5).join()))throw Error("recovery mismatch")
 }
})
