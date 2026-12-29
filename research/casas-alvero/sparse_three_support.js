// Exact finite-field certificate checker for centered three-coefficient supports.
// This is a computational exclusion of a sparse subclass, not full CA.
function test(n,a,b,c,p){
const mod=x=>((x%p)+p)%p,trim=f=>{while(f.length&&f.at(-1)===0)f.pop();return f},mono=(c,e)=>mod(c)===0?[]:[...Array(e).fill(0),mod(c)];
const add=(f,g)=>trim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)+(g[i]||0)))),scale=(f,c)=>trim(f.map(v=>mod(v*c))),sub=(f,g)=>add(f,scale(g,-1));
const mul=(f,g)=>{if(!f.length||!g.length)return [];const h=Array(f.length+g.length-1).fill(0);for(let i=0;i<f.length;i++)if(f[i])for(let j=0;j<g.length;j++)h[i+j]=mod(h[i+j]+f[i]*g[j]);return trim(h)};
const inv=x=>{if(mod(x)===0)throw Error('zero inverse');let o=1,z=x,k=p-2;while(k){if(k&1)o=mod(o*z);z=mod(z*z);k>>=1}return o};
const div=(f,g)=>{if(!g.length)throw Error('zero');let r=f.slice(),q=Array(Math.max(0,f.length-g.length+1)).fill(0),ig=inv(g.at(-1));while(r.length>=g.length){const k=r.length-g.length,t=mod(r.at(-1)*ig);q[k]=t;for(let i=0;i<g.length;i++)r[i+k]=mod(r[i+k]-t*g[i]);trim(r)}return [trim(q),r]};
const rem=(f,g)=>div(f,g)[1],monic=f=>f.length?scale(f,inv(f.at(-1))):[],gcd=(f,g)=>{while(g.length){const h=rem(f,g);f=g;g=h}return monic(f)};
const egcd=(f,g)=>{let a=[1],b=[];while(g.length){const [q,r]=div(f,g);f=g;g=r;const t=sub(a,mul(q,b));a=b;b=t}const t=inv(f.at(-1));return [scale(f,t),scale(a,t)]};
const ch=(i,j)=>{let r=1;for(let k=1;k<=j;k++)r=mod(r*mod(i-k+1)*inv(k));return r};
const A=ch(n,a),B=ch(n,b),C=ch(n,c),K=ch(b,a),L=ch(c,a),M=ch(c,b),D=mod(C*L-A),E=mod(B-C*M);
if(mod(E*(K-A))===0||mod(E*K)===0||mod(1-A)===0)return false;
const D0=add([D],mono(E*K,b-a)),R=add([mod(C-1)],mono(E,b));if(gcd(D0,R).length!==1)return false;
const L0=add(add(mono(1-B,c),mono(B,b)),[p-1]),L1=add(add(mono(B*K-A,c-a),mono(-B*K,b-a)),[A]);
const F=add(mul(L0,D0),mul(L1,R));if(F.length!==c+b-a+1)throw Error('LC');const sf=monic(div(F,gcd(F,trim(F.slice(1).map((x,i)=>mod(x*(i+1))))))[0]);
const V=sub(mul(mono(K,b-a),R),mul(mono(1,b),D0)),X=Array.from({length:a+1},()=>[]);X[0]=scale(R,-1);X[a]=D0;
const Q=Array.from({length:c+1},()=>[]);Q[0]=sub(scale(D0,-1),scale(V,B));Q[a]=add(Q[a],scale(D0,A));Q[c-b]=add(Q[c-b],scale(V,B));Q[c]=add(Q[c],scale(D0,1-A));
function noRoots(f,H,J){const r=x=>rem(x,f),clean=x=>{while(x.length&&!x.at(-1).length)x.pop();return x};H=clean(H.map(r));J=clean(J.map(r));while(J.length){const lc=J.at(-1),g=gcd(lc,f);if(g.length>1){if(g.length===f.length)throw Error('trim');return noRoots(g,H,J)&&noRoots(div(f,g)[0],H,J)}if(J.length===1)return true;const w=r(egcd(lc,f)[1]);let U=H.map(x=>x.slice());while(U.length>=J.length){const k=U.length-J.length,t=r(mul(U.at(-1),w));for(let j=0;j<J.length;j++)U[j+k]=r(sub(U[j+k],mul(t,J[j])));clean(U)}H=J;J=U}return H.length===1&&gcd(H[0],f).length===1}
return noRoots(sf,X,Q)}
for(const n of [20,24]){let counts={},fail=[];for(let a=2;a<n-2;a++)for(let b=a+1;b<n-1;b++)for(let c=b+1;c<n;c++){let p=[1009,1013,1019,1021,1031,1033,1039,1049].find(p=>test(n,a,b,c,p));if(p)counts[p]=(counts[p]||0)+1;else fail.push([a,b,c]);}console.log(JSON.stringify({n,counts,fail}));if(fail.length)process.exitCode=1}
