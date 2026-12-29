// Run node agent_X2820_lines.js to repeat the bisection experiment.
// For each known P=(X,Y), intersect y=Y+m(x-X) with the short model.
// The residual quadratic in x has discriminant
// m^4-6Xm^2-3X^2-4A+8Ym. Seek W^2 Q, W monic cubic, Q separable quadratic,
// m quadratic. Require gcd(D,D') of degree 3 and D degree 8 modulo p.
// Attempt nonsingular Hensel lifts and rational reconstruction with denominator
// cutoffs. A hit would require subsequent exact verification and a conic point.
// No hits in these tests. Columns are p, family index, mod-p candidates, full
// Jacobian rank candidates. Model order 8835, 8808, 8763, 8807.
// 37: 104/4 189/2 151/3 76/7
// 43: 230/2 191/1 108/9 61/6
// 53: 146/5 137/1 142/2 129/7
// These failures do not exclude rational bisections.
const families=require('./agent_X2820_four.json').families
const sections=require('./agent_X2820_witnesses.json').map(o=>o.sections)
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

function rat(z,q){
 let a=q,b=(BigInt(z)+q)%q,c=0n,d=1n
 while(2n*b*b>q){let t=a/b;[a,b,c,d]=[b,a-t*b,d,c-t*d]}
 return d<0n?[-b,-d]:[b,d]
}


function scale(f,s){
 let v=s.map(z=>z.split('/').map(BigInt)),d=v.reduce((h,[a,b])=>h*b/gcd(h,b),1n)
 return {X:v.slice(0,5).map(([a,b])=>a*d*d/b),Y:v.slice(5).map(([a,b])=>a*d**3n/b),A:f.c4.slice().reverse().map(z=>-27n*BigInt(z)*d**4n),d}
}
function search(g,p){
 let mod=h=>h.map(z=>Number((z%BigInt(p)+BigInt(p))%BigInt(p)))
 let X=mod(g.X),Y=mod(g.Y),A=mod(g.A),out=[]
 let inv=Array.from({length:p},(_,x)=>Array.from({length:p}).findIndex((_,j)=>j*x%p==1))
 let h=new Int32Array(9),r=new Int32Array(9),z=new Int32Array(9),x=[0,0,0],u=new Int32Array(5)
 let base=mul(X,X).map((v,i)=>-3*v-4*A[i])
 for(x[2]=0;x[2]<p;x[2]++)for(x[0]=0;x[0]<p;x[0]++)for(x[1]=0;x[1]<p;x[1]++){
 u.fill(0);h.set(base)
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)u[i+j]+=x[i]*x[j]
 for(let i=0;i<5;i++)for(let j=0;j<5;j++)h[i+j]+=u[i]*(u[j]-6*X[j])
 for(let i=0;i<3;i++)for(let j=0;j<7;j++)h[i+j]+=8*x[i]*Y[j]
 for(let i=0;i<9;i++){r[i]=h[i]=(h[i]%p+p)%p;if(i)z[i-1]=h[i]*i%p}
 let lead=h[8];if(!lead)continue
 let R=r,Z=z,m=8,n=7
 while(n>=3){
 for(let i=m;i>=n;i--){
 let d=R[i]*inv[(Z[n]+p)%p]%p
 for(let j=0;j<n;j++)R[i-n+j]=(R[i-n+j]-d*Z[j])%p
 }
 let T=R;R=Z;Z=T;m=n;n--;while(n>=0&&!Z[n])n--
 }
 if(m!==3||n>=0)continue
 let W=Array.from(R.slice(0,4),v=>(v+p)*inv[(R[3]+p)%p]%p)
 let Q=[0,0,lead]
 for(let i=1;i>=0;i--){let w=mul(mul(W,W),Q);Q[i]=((h[i+6]-w[i+6])%p+p)%p}
 if((Q[1]**2-4*Q[0]*lead)%p&&mul(mul(W,W),Q).every((v,i)=>v%p==h[i]))out.push(x.concat(W.slice(0,3),Q))
 }
 return out
}

function prod(a,b){let c=Array(a.length+b.length-1).fill(0n);a.forEach((z,i)=>b.forEach((v,j)=>c[i+j]+=z*v));return c}
function E(g,v){
 let {X,Y,A}=g,m=v.slice(0,3),w=v.slice(3,6).concat(1n),q=v.slice(6)
 let u=prod(m,m),a=prod(u,u),b=prod(X,u),c=prod(X,X),d=prod(Y,m)
 return prod(prod(w,w),q).map((h,i)=>h-a[i]+6n*b[i]+3n*c[i]+4n*A[i]-8n*d[i])
}
function lift(f,p,v){
 let P=BigInt(p),w=v.map(BigInt),m=P
 let x=w.slice(0,3),y=w.slice(3,6).concat(1n),q=w.slice(6),a=prod(x,f.X),u=prod(prod(x,x),x).map((z,i)=>4n*z-12n*a[i]+8n*f.Y[i]),d=prod(y,q),e=prod(y,y)
 let N=Array.from({length:9},(_,i)=>Array.from({length:18},(_,j)=>j<9?Number((((j<3?u[i-j]||0n:j<6?-2n*(d[i-j+3]||0n):-(e[i-j+6]||0n))%P)+P)%P):+(j-9==i)))

 for(let j=0;j<9;j++){
 let t=N.findIndex((row,i)=>i>=j&&row[j]);if(t<0)return null
 let inv=1;while(inv*N[t][j]%p!=1)inv++
 ;[N[j],N[t]]=[N[t],N[j]]
 N[j]=N[j].map(z=>z*inv%p)
 for(let i=0;i<9;i++)if(i!=j&&N[i][j])N[i]=N[i].map((z,k)=>(z-N[i][j]*N[j][k]%p+p)%p)
 }
 for(let k=1;k<=115;k++){
 let r=E(f,w).map(z=>Number(z/m%P)),b=N.map(row=>row.slice(9).reduce((s,z,j)=>s+z*r[j],0)%p)
 w=w.map((z,i)=>z+m*BigInt((b[i]+p)%p));m*=P
 if(k===56&&rat(w[0],m)[1]>10n**29n)return false
 }
 let ans=w.map(z=>rat(z,m))
 if(ans[0][1]>10n**45n)return false
 return ans.map(([a,b])=>a+'/'+b)
}
for(let p of [37,43,53])for(let i=0;i<4;i++){
 let total=0,reg=0
 sections[i].forEach((s,j)=>{
 let g=scale(families[i],s)
 if(g.d%BigInt(p)==0n)return
 let rows=search(g,p);total+=rows.length
 for(let v of rows){let a=lift(g,p,v);if(a!==null)reg++;if(a)console.log("hit",p,i,j,JSON.stringify(a))}
 })
 console.log("stats",p,i,total,reg)
}