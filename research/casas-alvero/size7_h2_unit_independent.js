// Exact independent degree-20 size-seven H2-unit support sieve.
// Assumes the verified degree-20 witness-type restriction, simple bulk mu17
// residue uniqueness, and first-order mod19 support reduction.
const p=19, mod=x=>((x%p)+p)%p;
const choose=(n,k)=>{if(k<0||k>n)return 0;let v=1;for(let i=1;i<=k;i++)v=v*(n-i+1)/i;return v};
function pairGcd(n,a,b,p){
 const mod=x=>((x%p)+p)%p,trim=f=>{while(f.length&&f.at(-1)===0)f.pop();return f},mono=(c,e)=>mod(c)===0?[]:[...Array(e).fill(0),mod(c)];
 const add=(f,g)=>trim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)+(g[i]||0))));
 const inv=x=>{for(let j=1;j<p;j++)if(mod(j*x)===1)return j;throw Error('zero inverse')};
 const rem=(f,g)=>{let r=f.slice(),v=inv(g.at(-1));while(r.length>=g.length){let k=r.length-g.length,t=mod(r.at(-1)*v);for(let j=0;j<g.length;j++)r[j+k]=mod(r[j+k]-t*g[j]);trim(r)}return r};
 const gcd=(f,g)=>{while(g.length){let h=rem(f,g);f=g;g=h}return f;};
 const A=mod(-choose(n,a)),c=mod(choose(n,b)),e=mod(choose(n-a,b-a));
 if(!A||!mod(1+A))return false;
 const P=add(add([mod(1+A)],mono(-c,b)),mono(-A*e,b-a)),Q=add(mono(1-c,a),[mod(A*(1-e))]);return gcd(P,Q).length>1;
}
const all=[],I=Array.from({length:18},(_,j)=>j+2);
function rec(start,s){if(s.length===7){all.push(s);return}for(let t=start;t<I.length;t++)rec(t+1,[...s,I[t]])}rec(0,[]);
function anySupport(S,p){let q=1,n=20;while(n%p===0){n/=p;q*=p;}const T=S.filter(m=>m%q===0).map(m=>m/q).filter(m=>choose(n,m)%p!==0);return T.length>=3 || T.some(m=>choose(n,m)%p===1) || (T.length===2&&pairGcd(n,T[0],T[1],p));}
const primes=[2,3,5,7,11,13,17,19];const first=all.filter(S=>primes.every(p=>anySupport(S,p)));
const second=first.filter(S=>{if(!S.includes(19))return false;const b=[];for(let m of S.filter(m=>m!==19)){let v=choose(20,m)/19;for(const [j,bj] of b)v+=choose(20-j,m-j)*bj;b.push([m,mod(-v)]);}return mod(b.reduce((t,[j,bj])=>t+j*bj,0))===1});
const H2=S=>{let c=[[0,1]];for(let m of S.filter(x=>x!==19)) c.push([m,mod(-c.reduce((v,[j,b])=>v+choose(m,j)*b,0))]);return mod(10*c.reduce((v,[j,b])=>v+choose(18,j)*b,0));};
const Ss=second.filter(S=>H2(S)!==0),zero=second.filter(S=>H2(S)===0);
if(all.length!==31824||first.length!==1381||second.length!==68||Ss.length!==43||zero.length!==25)throw Error("census");
const h=[1,7,9,10,15,10,9,7,1];
// Rabin certificate that h is irreducible of degree 8 over F_19.
const ptrim=f=>{while(f.length&&mod(f.at(-1))===0)f.pop();return f.map(mod)};
const padd=(f,g)=>ptrim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)+(g[i]||0))));
const psub=(f,g)=>ptrim(Array.from({length:Math.max(f.length,g.length)},(_,i)=>mod((f[i]||0)-(g[i]||0))));
const pmul=(f,g)=>{if(!f.length||!g.length)return[];let r=Array(f.length+g.length-1).fill(0);for(let i=0;i<f.length;i++)for(let j=0;j<g.length;j++)r[i+j]=mod(r[i+j]+f[i]*g[j]);return ptrim(r)};
const prem=(f,g)=>{let r=f.slice(),iv=inv(g.at(-1));while(r.length>=g.length){let k=r.length-g.length,t=mod(r.at(-1)*iv);for(let j=0;j<g.length;j++)r[j+k]=mod(r[j+k]-t*g[j]);ptrim(r)}return r};
const pgcd=(f,g)=>{f=ptrim(f.slice());g=ptrim(g.slice());while(g.length){let r=prem(f,g);f=g;g=r}if(!f.length)return[];return ptrim(f.map(x=>x*inv(f.at(-1))))};
const ppowmod=(f,e,g)=>{let r=[1];f=prem(f,g);while(e){if(e%2)r=prem(pmul(r,f),g);f=prem(pmul(f,f),g);e=Math.floor(e/2)}return r};
const X=[0,1];
const inv=x=>{for(let i=1;i<p;i++)if(mod(i*x)===1)return i;throw Error("inv")};
if(ppowmod(X,19**8,h).join(",")!==X.join(",")||pgcd(h,psub(ppowmod(X,19**4,h),X)).length!==1)throw Error("Rabin irreducibility of h");
const mu=[Array(8).fill(0)];mu[0][0]=1;
for(let i=1;i<=17;i++){const prev=mu[i-1],a=[0,...prev],c=a[8];for(let j=0;j<8;j++)a[j]=mod(a[j]-c*h[j]);mu.push(a.slice(0,8))}
if(mu[17].some((x,i)=>x!==(i===0?1:0)))throw Error("primitive17");
if(new Set(mu.map(v=>v.join(","))).size!==17)throw Error("mu17 roots are not all distinct");
let ranks=0;
function rankCheck(idx){const A=mu.slice(0,17);let B=idx.map(i=>A[i].slice()),row=0;for(let j=0;j<8&&row<6;j++){const q=B.findIndex((v,k)=>k>=row&&v[j]);if(q<0)continue;[B[q],B[row]]=[B[row],B[q]];const z=inv(B[row][j]);for(let k=j;k<8;k++)B[row][k]=mod(B[row][k]*z);for(let i=row+1;i<6;i++)if(B[i][j]){const s=B[i][j];for(let k=j;k<8;k++)B[i][k]=mod(B[i][k]-s*B[row][k]);}row++}if(row!==6)throw Error("dependent");ranks++}
function subsets(start,idx){if(idx.length===6){rankCheck(idx);return}for(let i=start;i<=17-(6-idx.length);i++)subsets(i+1,[...idx,i])}
subsets(0,[]);if(ranks!==12376)throw Error("rank census");
const degrees=new Map([[0,0]]),degree=k=>{if(degrees.has(k))return degrees.get(k);let x=k,d=0;while(x){d+=x&7;x>>=3}degrees.set(k,d);return d};
const addScaled=(target,source,scale)=>{for(const [k,v] of source){let z=mod((target.get(k)||0)+v*scale);if(z)target.set(k,z);else target.delete(k)}};
const multiply=(u,v)=>{let out=new Map();for(const [a,x] of u)for(const [b,y] of v)if(degree(a)+degree(b)<=6){let k=a+b,z=mod((out.get(k)||0)+x*y);if(z)out.set(k,z);else out.delete(k)}return out};
const singlePower=(l,m)=>{if(l===0)return new Map([[0,1]]);const M=new Map();for(let j=0;j<=Math.min(m,6);j++){let z=mod(choose(m,j));if(z)M.set(j<<(3*(l-1)),z)}return M};
const patternPoly=(S,L)=>{let cs=[[0,new Map([[0,1]])]],G=new Map([[0,18]]);for(let i=0;i<6;i++){let m=S[i],c=new Map();for(const [j,v] of cs)addScaled(c,multiply(v,singlePower(L[i],m-j)),-choose(m,j));cs.push([m,c]);addScaled(G,c,(choose(20,m)-20*choose(19,m))/19)}return G};
const normalizedPatterns=[];function recpat(pat,top){if(pat.length===6){if(top>=2)normalizedPatterns.push([pat,top]);return}for(let l=0;l<=top+1;l++)recpat([...pat,l],Math.max(top,l))}recpat([],0);
let results=[],tot=0;
for(const S of Ss){const full=patternPoly(S,[1,2,3,4,5,6]);if((full.get(0)||0)!==0)throw Error("nonzero normalized centroid constant");const E=Array.from({length:6},(_,i)=>full.get(1<<(3*i))||0);let pass=0,tested=0,assign=0;
for(const [L,t] of normalizedPatterns){let sums=Array(t+1).fill(0);for(let i=0;i<6;i++)sums[L[i]]=mod(sums[L[i]]+E[i]);if(sums.slice(1).some(x=>x))continue;tested++;let G=patternPoly(S,L);if((G.get(0)||0)!==0)throw Error("group restriction changed centroid constant");let md=Infinity;for(const [k,v] of G)if(degree(k)>=2)md=Math.min(md,degree(k));if(md===Infinity){pass++;continue;}const terms=[...G].filter(([k,v])=>degree(k)===md).map(([k,v])=>[Array.from({length:t},(_,i)=>(k>>(3*i))&7),v]);
const vals=[0];let found=false;function ev(r,used){if(found)return;if(r===t){assign++;let agg=Array(17).fill(0);for(const [a,v] of terms){let q=0;for(let i=0;i<t;i++)q+=a[i]*vals[i];if(!Number.isSafeInteger(q)||!Number.isInteger(agg[q%17]))throw Error('invalid exponent assignment');agg[q%17]+=v;}let z=Array(8).fill(0);for(let j=0;j<17;j++)if(agg[j]%19)for(let k=0;k<8;k++)z[k]+=agg[j]*mu[j][k];if(z.every(x=>mod(x)===0))found=true;return;}for(let j=1;j<17;j++)if(!(used&(1<<j))){vals[r]=j;ev(r+1,used|(1<<j));if(found)return;}}
ev(1,1);if(found)pass++;}
results.push({S,tested,pass,assign});tot+=assign;}
const totalLinearPatterns=results.reduce((a,b)=>a+b.tested,0);
const totalLeadingTermZeros=results.reduce((a,b)=>a+b.pass,0);
// vals[0] is the normalized exponent for group 1; vals[i] belongs to group i+1.
// The previous diagnostic accessed vals[t] out of bounds, resulting in NaN.
// Require integer indexing and assert the independently reproduced census.
if(totalLinearPatterns!==599||totalLeadingTermZeros!==0||tot!==85760)
  throw Error("corrected Taylor exclusion census mismatch");
console.log(JSON.stringify({
  initial:all.length,modular:first.length,first19:second.length,
  unitH2:Ss.length,degenerateH2:zero.length,
  independentSixSubsets:ranks,
  linearCompatiblePatterns:totalLinearPatterns,
  vanishingLeadingTermPatterns:totalLeadingTermZeros,
  witnessAssignmentsInspected:tot,
  interpretation:"No leading homogeneous Taylor assignment survives for the 43 unit-H2 masks."
}));
