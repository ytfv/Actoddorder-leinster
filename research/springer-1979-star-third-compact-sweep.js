// Exact compact-elliptic sweep for third larger-support STAR candidate.
// Run node springer-1979-star-third-compact-sweep.js [maxLength] (default 8).
// Enumerates free-product reduced words in four projective order-3 generators.
// Any actual K relation can only create duplicates; dedup matrices projectively.
const {G,Q,m,tr,det,inv,I,fmt,key,travel,next}=require("./springer-1979-star-torsion-folding.js");
const Aa=[Q(1,2),Q(-3,2),Q(1,2),Q(1,2)];

const TG=[Aa,[Q(-1109,2210),Q(-11023,2210),Q(777,2210),Q(3319,2210)],[Q(-104116,135915),Q(-647527,135915),Q(67123,135915),Q(240031,135915)],[Q(94,123),Q(157,123),Q(-79,123),Q(29,123)]],TP=[2,3,5,13,17,41];
function IM(x){let D=x.reduce((a,q)=>a*q[1]/G(a,q[1]),1n);return normIM([...x.map(q=>q[0]*(D/q[1])),D])}
function normIM(a){let g=a.reduce(G,0n);a=a.map(x=>x/g);let z=a.slice(0,4).find(x=>x);if(z<0n)for(let i=0;i<4;i++)a[i]=-a[i];return a}
function MIM(a,b){return normIM([a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3],a[4]*b[4]])}
function IIM(a){return normIM([a[3],-a[1],-a[2],a[0],a[4]])}
function QIM(a){return a.slice(0,4).map(x=>Q(x,a[4]))}
const tI=[1n,0n,0n,1n,1n],tG=TG.flatMap(g=>[IM(g),IIM(IM(g))]);
function project(P,g,p){let T=m(g,P),dd=travel(P,T,p).dd;if(dd%2)throw Error("odd displacement");for(let i=0;i<dd/2;i++)P=next(P,travel(P,T,p).dir,p);if(travel(P,m(g,P),p).dd)throw Error("not fixed");return P}
function fixedTuple(g){return TP.map(p=>project(I,g,p))}
function tupleKey(Ps){return Ps.map(key).join(";")}
function enumerateIntegral(maxLen){let elems=new Map(),counts=[],uni=null,visits=0;function visit(g,w,last,lim){if(uni)return;if(w.length===lim){visits++;let t=g[0]+g[3];if(t%g[4])return;let k=g.join(","),trr=t/g[4];if(trr===2n||trr===-2n){if(k!==tI.join(","))uni={word:w,g:g.map(String),trace:String(trr)};return}if(!elems.has(k))elems.set(k,{g,w,t:String(trr)});return}for(let i=0;i<8;i++)if((i>>1)!==last)visit(MIM(g,tG[i]),w+String(i),i>>1,lim)}
for(let L=1;L<=maxLen;L++){let before=elems.size;visit(tI,"",-1,L);counts.push([L,elems.size-before,visits]);if(uni)break}return{elems,counts,uni}}

const maxLen=Number(process.argv[2]??8),r=enumerateIntegral(maxLen),zs=[...r.elems.values()].filter(z=>z.g.join(",")<=IIM(z.g).join(",")),countsT={};
for(let z of r.elems.values())countsT[z.t]=(countsT[z.t]||0)+1;
let edges=[],uni=r.uni,pairCount=0;
for(let i=0;i<zs.length&&!uni;i++)for(let j=i+1;j<zs.length;j++){
 let a=zs[i].g,b=zs[j].g,t=a[0]*b[0]+a[1]*b[2]+a[2]*b[1]+a[3]*b[3],D=a[4]*b[4];
 if(t%D)continue;pairCount++;let trr=t/D,g=MIM(a,b);
 if((trr===2n||trr===-2n)&&g.join(",")!==tI.join(",")){uni={word:zs[i].w+zs[j].w,g:g.map(String),trace:String(trr)};break}
 if(edges.length<100)edges.push([zs[i].w,zs[j].w,String(trr)]);
}
console.log(JSON.stringify({counts:r.counts,countsT,inverseClasses:zs.length,compatiblePairs:pairCount,pairExamples:edges,unipotent:uni},null,2));
// Integral trace = elliptic at every finite tree. Two elliptic tree
// isometries have intersecting fixed subtrees iff their product is elliptic.
// Thus compatiblePairs=0 excludes common fixed tuples for distinct inverse
// classes among this bounded word list, NOT all words. At maxLength=8 the
// exact result had 2,880 distinct integral-trace matrices, all trace 0,+/-1;
// 1,828 inverse-class reps; no compatible pair and no unipotent. maxLength=9
// gave 13,752 matrices, 7,612 inverse-class reps, again zero compatible pairs.
