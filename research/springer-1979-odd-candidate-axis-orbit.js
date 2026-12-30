// Exact pair-orbit collision search. Node usage: node springer-1979-odd-candidate-axis-orbit.js 21
// Modular slopes index buckets only. Every matching key is checked by exact integer cross multiplication; distinct exact endpoints with the same modular key are retained separately. BFS prunes only exact equal unordered pairs.
function orbit(n){const a=216n,q=46655n,G=[[a*q,-q*q,q*q+a*a,-a*q],[0n,1n,-1n,0n],[0n,36n,-1n,0n]],I=[1n,0n,0n,1n],P=10000019,Q=10000079,PB=BigInt(P),QB=BigInt(Q);
function prime(x){for(let i=2;i*i<=x;i++)if(x%i===0)return false;return true}if(!prime(P)||!prime(Q))throw Error("prime");
function mul(x,y){return [x[0]*y[0]+x[1]*y[2],x[0]*y[1]+x[1]*y[3],x[2]*y[0]+x[3]*y[2],x[2]*y[1]+x[3]*y[3]]}
function reconstruct(w){let z=I;while(w){const j=w%4-1;if(j<0)throw Error("bad code");z=mul(z,G[j]);w=Math.floor(w/4)}return z}
function label(w){let s="";while(w){s+="ABC"[w%4-1];w=Math.floor(w/4)}return s}
function inv(a,p){let x=p,y=a,u=0,v=1;while(y){let k=Math.floor(x/y);[x,y]=[y,x-k*y];[u,v]=[v,u-k*v]}if(x!==1)throw Error("inv");return (u%p+p)%p}
function residue(x,p){let r=x%p;return Number(r<0n?r+p:r)}
function slope(x,y,p,pb){let r=residue(x,pb);return r===0?p:(residue(y,pb)*inv(r,p))%p}
function key(x,y){return 1+slope(x,y,P,PB)*(Q+1)+slope(x,y,Q,QB)}
const len=1<<23,mask=len-1,keys=new Float64Array(len),vals=new Float64Array(len);let hit=null,checks=0,pairs=0,modCollisions=0;
function locate(M,side,w){let k=key(M[side],M[2+side]),i=(Math.imul(k>>>0,0x9e3779b1)^Math.imul(Math.floor(k/4294967296),0x85ebca6b))&mask;while(keys[i]){if(keys[i]===k){let code=vals[i]-1,side2=code%2,w2=Math.floor(code/2),N=reconstruct(w2);checks++;if(M[side]*N[side2+2]===M[side+2]*N[side2]){if(M[1-side]*N[3-side2]!==M[3-side]*N[1-side2])hit={w:label(w),w2:label(w2),side,side2,M:M.map(String),N:N.map(String)};return {old:true,i,k}}modCollisions++}i=(i+1)&mask;}return {old:false,i,k}}
function insert(M,w){let x=locate(M,0,w);if(hit||x.old)return false;let y=locate(M,1,w);if(hit||y.old)return false;keys[x.i]=x.k;vals[x.i]=1+w*2;if(y.i===x.i){y=locate(M,1,w);if(hit||y.old)throw Error("same endpoint impossible")}keys[y.i]=y.k;vals[y.i]=2+w*2;pairs++;if(2*pairs>=len*.85)throw Error("capacity");return true}
insert(I,0);let frontier=[0],hist=[1];for(let d=1;d<=n&&!hit;d++){let next=[];for(const w of frontier){let M=reconstruct(w);for(let j=0;j<3;j++){let v=w*4+j+1;if(insert(mul(G[j],M),v))next.push(v);if(hit)break}if(hit)break}frontier=next;hist.push(next.length)}return {n,pairs,hist,checks,modCollisions,hit}}
console.log(JSON.stringify(orbit(Number(process.argv[2]||21)),null,2));
