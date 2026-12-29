// Exact finite-field certificate checker for centered three-coefficient supports.
// This is a computational exclusion of a sparse subclass, not full CA.
function test(n,a,b,c,p,direct=false){
const mod=x=>((x%p)+p)%p,trim=f=>{while(f.length&&f.at(-1)===0)f.pop();return f},mono=(c,e)=>mod(c)===0?[]:[...Array(e).fill(0),mod(c)];
const add=(f,g)=>trim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)+(g[i]||0)))),scale=(f,c)=>trim(f.map(v=>mod(v*c))),sub=(f,g)=>add(f,scale(g,-1));
const mul=(f,g)=>{if(!f.length||!g.length)return [];const h=Array(f.length+g.length-1).fill(0);for(let i=0;i<f.length;i++)if(f[i])for(let j=0;j<g.length;j++)h[i+j]=mod(h[i+j]+f[i]*g[j]);return trim(h)};
const inv=x=>{if(mod(x)===0)throw Error('zero inverse');let o=1,z=x,k=p-2;while(k){if(k&1)o=mod(o*z);z=mod(z*z);k>>=1}return o};
const div=(f,g)=>{if(!g.length)throw Error('zero');let r=f.slice(),q=Array(Math.max(0,f.length-g.length+1)).fill(0),ig=inv(g.at(-1));while(r.length>=g.length){const k=r.length-g.length,t=mod(r.at(-1)*ig);q[k]=t;for(let i=0;i<g.length;i++)r[i+k]=mod(r[i+k]-t*g[i]);trim(r)}return [trim(q),r]};
const rem=(f,g)=>div(f,g)[1],monic=f=>f.length?scale(f,inv(f.at(-1))):[],gcd=(f,g)=>{while(g.length){const h=rem(f,g);f=g;g=h}return monic(f)};
const egcd=(f,g)=>{let a=[1],b=[];while(g.length){const [q,r]=div(f,g);f=g;g=r;const t=sub(a,mul(q,b));a=b;b=t}const t=inv(f.at(-1));return [scale(f,t),scale(a,t)]};
const ch=(i,j)=>{let r=1n;for(let k=1;k<=j;k++)r=r*BigInt(i-k+1)/BigInt(k);return Number(r%BigInt(p))};
const A=ch(n,a),B=ch(n,b),C=ch(n,c),K=ch(b,a),L=ch(c,a),M=ch(c,b),D=mod(C*L-A),E=mod(B-C*M);
if(!direct&&(mod(E*(K-A))===0||mod(E*K)===0||mod(1-A)===0))return false;
const D0=add([D],mono(E*K,b-a)),R=add([mod(C-1)],mono(E,b));if(!direct&&gcd(D0,R).length!==1)return false;
const L0=add(add(mono(1-B,c),mono(B,b)),[p-1]),L1=add(add(mono(B*K-A,c-a),mono(-B*K,b-a)),[A]);
const F=add(mul(L0,D0),mul(L1,R));if(!F.length)return false;if(!direct&&F.length!==c+b-a+1)throw Error('LC');function rad(f){if(f.length<=1)return [1];const df=trim(f.slice(1).map((x,i)=>mod(x*(i+1))));if(!df.length)return rad(f.filter((_,i)=>i%p===0));const g=gcd(f,df),w=div(f,g)[0],r=rad(g);return monic(div(mul(w,r),gcd(w,r))[0]);}let sf=rad(F);if(direct&&sf[0]===0)sf=sf.slice(1);if(sf.length<=1)return true;
const V=sub(mul(mono(K,b-a),R),mul(mono(1,b),D0)),X=Array.from({length:a+1},()=>[]);X[0]=scale(R,-1);X[a]=D0;
const Q=Array.from({length:c+1},()=>[]);Q[0]=sub(scale(D0,-1),scale(V,B));Q[a]=add(Q[a],scale(D0,A));Q[c-b]=add(Q[c-b],scale(V,B));Q[c]=add(Q[c],scale(D0,1-A));
function noRoots(f,H,J){const r=x=>rem(x,f),clean=x=>{while(x.length&&!x.at(-1).length)x.pop();return x};H=clean(H.map(r));J=clean(J.map(r));while(J.length){const lc=J.at(-1),g=gcd(lc,f);if(g.length>1){if(g.length===f.length)throw Error('trim');return noRoots(g,H,J)&&noRoots(div(f,g)[0],H,J)}if(J.length===1)return true;const w=r(egcd(lc,f)[1]);let U=H.map(x=>x.slice());while(U.length>=J.length){const k=U.length-J.length,t=r(mul(U.at(-1),w));for(let j=0;j<J.length;j++)U[j+k]=r(sub(U[j+k],mul(t,J[j])));clean(U)}H=J;J=U}return H.length===1&&gcd(H[0],f).length===1}
return noRoots(sf,X,Q)}


const chooseExact=(n,k)=>{let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x};
const modp=(x,p)=>((x%p)+p)%p;
const cmod=(n,k,p)=>Number(chooseExact(n,k)%BigInt(p));
const invmod=(x,p)=>{for(let j=1;j<p;j++)if(modp(j*x,p)===1)return j;throw Error('no inverse')};
const powmod=(x,e,p)=>{let r=1;for(let i=0;i<e;i++)r=modp(r*x,p);return r;};
const gcdInt=(a,b)=>b?gcdInt(b,a%b):a;
// Necessary compatibility for reduced support of exactly two indices.
function pairPossible(a,b,p){
 const A=cmod(20,a,p), B=cmod(20,b,p), K=cmod(b,a,p);
 if(!A||!B)return false;
 const v=modp((A-1)*invmod(B,p),p);
 if(v===0)return false; // actual two-index support requires v != 0
 const r=modp(K-A,p), z=modp(v-A+1,p);
 if(r===0)return z===0; // conservative if the equation does not determine t
 const t=modp(z*invmod(r,p),p),u=modp(A*t-A+1,p),d=gcdInt(b,b-a);
 return t!==0 && u!==0 && powmod(t,b/d,p)===powmod(u,(b-a)/d,p);
}
function singlePossible(m,p){return cmod(20,m,p)===1}
const base=Array.from({length:18},(_,i)=>i+2), supports=[];
for(let a of base)for(let b of base.filter(x=>x>a))for(let c of base.filter(x=>x>b))for(let d of base.filter(x=>x>c))supports.push([a,b,c,d]);
const first=supports.filter(S=>(S.includes(4)||S.includes(16))&&S.includes(19)&&(S.some(i=>[2,3,17,18].includes(i)))&&(S.includes(10)||(S.includes(5)&&S.includes(15))));
const left=first.filter(S=>{const i=S.find(i=>[2,3,17,18].includes(i));return singlePossible(i,17)||singlePossible(19,17)||pairPossible(i,19,17)});
console.log(JSON.stringify({first,left}));
if(left.length!==4)throw Error('unexpected survivor count');
for(const S of left){const t=S.filter(i=>cmod(20,i,13)!==0);if(t.length!==3)throw Error('wrong triple');if(t.some(i=>singlePossible(i,13)))throw Error('singleton remains');for(const a of t)for(const b of t.filter(x=>x>a))if(pairPossible(a,b,13))throw Error('pair remains');const ok=test(20,...t,13,true);console.log(JSON.stringify({S,t,ok}));if(!ok)process.exitCode=1}
