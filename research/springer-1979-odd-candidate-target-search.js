// Exhaustive finite-ring obstruction for candidate E(11), December 30 2026.
// Run: node springer-1979-odd-candidate-target-search.js [depth=21]
// Tested depth 21 in JS runtime: 6291454 words per side, 99 Bloom positives,
// 98 distinct positive matrices, 0 exact finite-ring matches. Thus no
// projective word of length <=42 equals E(11). Not an all-word NIU proof.
const p=10000019,depth=Number(process.argv[2]||21),mask=(1<<28)-1,bits=new Uint8Array(1<<25);
if (!Number.isInteger(depth)||depth<0||depth>25) throw Error("depth 0..25");
function inv(x){let a=p,b=x,u=0,v=1;while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1)throw Error("not invertible");return (u%p+p)%p}
function mod(x){return ((x%p)+p)%p}
let a=mod(216*inv(46655)),gs=[[a,p-1,mod(1+a*a),mod(-a)],[0,1,p-1,0],[0,6,mod(-inv(6)),0]];
function mul(x,y){return [mod(x[0]*y[0]+x[1]*y[2]),mod(x[0]*y[1]+x[1]*y[3]),mod(x[2]*y[0]+x[3]*y[2]),mod(x[2]*y[1]+x[3]*y[3])]}
// Each input integer lies below p and 2p^2 < 2^53; all modular multiplication
// and addition are exact JS integer operations. Hashes use explicit 32-bit arithmetic.
function canon(x){let t=x[0]||x[1]||x[2]||x[3];return t>p/2?x.map(t=>t?p-t:0):x}
function hs(x){let h=0x811c9dc5,j=0x9e3779b9;for(let i=0;i<4;i++){h=Math.imul(h^x[i],16777619);j=Math.imul(j^x[3-i],0x85ebca6b)}h^=h>>>16;j^=j>>>13;return [h,j|1]}
function bloom(x,set){let [h,j]=hs(x);for(let i=0;i<5;i++){let z=(h+Math.imul(i,j))&mask,idx=z>>>3,b=1<<(z&7);if(set)bits[idx]|=b;else if(!(bits[idx]&b))return false}return true}
function visit(x,k,last,w,fn){fn(canon(x),w);if(k===depth)return;for(let j=0;j<3;j++)if(j!==last)visit(mul(x,gs[j]),k+1,j,w*4+j+1,fn)}
let n=0;visit([1,0,0,1],0,-1,0,(x,w)=>{bloom(x,true);n++});console.log({stage:1,n,depth});
let hits=new Map(),n2=0;visit([1,11,0,1],0,-1,0,(x,w)=>{if(bloom(x,false)){n2++;let k=x.join(",");let v=hits.get(k);if(v)v.push(w);else hits.set(k,[w])}});console.log({stage:2,n2,unique:hits.size});
let matches=0,examples=[];visit([1,0,0,1],0,-1,0,(x,w)=>{if(!bloom(x,false))throw Error("bloom false negative");let v=hits.get(x.join(","));if(v){matches+=v.length;if(examples.length<20)examples.push([w,v.slice(0,20)])}});console.log({depth,n,n2,unique:hits.size,matches,examples});
if(matches===0)console.log("CERTIFIED within finite length bound: E(11) not represented by a projective word of length <= "+(2*depth));
else console.log("Modular matches are not exact rational certificates; check each candidate exactly.");
