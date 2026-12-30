// Exact third STAR cube initial mixed-corner test and bounded transfer rounds.
// Run node springer-1979-star-third-cube.js [rounds] (default 0).
// Initial cube in T2×T3×T41, alternate folding at T13 and T17.
// Positive initial links/discreteness and finite partial transfers are NOT
// a full saturation certificate; see geometry note.
const {G,Q,add,neg,sub,mul,div,m,tr,det,inv,I,fmt,key,glinv,conj,mod,reduce,norm,act,val,qval,travel,next,pkey,isCentral,finiteOrder,foldTorsion,membership,graphGenerators,summary}=require("./springer-1979-star-torsion-folding.js");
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

function edgeSet(g0,from,to,inds){const ps=[2,3,41];let gens=[...g0,...g0.map(inv)],M=gens.map(g=>inds.map(j=>reduce(conj(from[j],g),ps[j]))),base=inds.map(j=>travel(from[j],to[j],ps[j]).dir),k=x=>x.join(","),move=(i,x)=>x.map((q,l)=>act(M[i][l],q,ps[inds[l]])),orb=new Map([[k(base),{g:I}]]),arr=[base];for(let x of arr)for(let i=0;i<gens.length;i++){let y=move(i,x);if(!orb.has(k(y))){orb.set(k(y),{g:m(gens[i],orb.get(k(x)).g)});arr.push(y)}}let K=[],seen=new Set();for(let x of arr)for(let i=0;i<gens.length;i++){let y=move(i,x),g=m(m(inv(orb.get(k(y)).g),gens[i]),orb.get(k(x)).g),z=pkey(g);if(!isCentral(g)&&!seen.has(z)){seen.add(z);K.push(g)}}return{K,index:arr.length}}


function pair(a,b,p){let P=project(I,a,p);P=project(P,b,p);if(travel(P,m(a,P),p).dd)throw Error("intersection fail");return P}
function cube13(maxRounds=5,maxGens=100){
 let ps=[2,3,41],P0=ps.map(p=>pair(TG[0],TG[1],p)),P1=ps.map(p=>pair(TG[2],TG[3],p)),P=Array.from({length:8},(_,mask)=>[0,1,2].map(i=>mask>>i&1?P1[i]:P0[i])),V=[],logs=[];
 function make(gens){let f=foldTorsion(gens,13,100000);if(!f.ok)return {bad:f};return{f,gens:graphGenerators(f)}}
 for(let mask=0;mask<8;mask++){let gens;if(mask===0)gens=[TG[0],TG[1]];else if(mask===7)gens=[TG[2],TG[3]];else{let a=[0,1,2].filter(i=>mask>>i&1),b=[0,1,2].filter(i=>!(mask>>i&1));gens=[...edgeSet([TG[0],TG[1]],P0,P1,a).K,...edgeSet([TG[2],TG[3]],P1,P0,b).K]}V.push(make(gens));if(V[mask].bad)return{initialFailure:mask,fold:summary(V[mask].bad)}}
 function localOrbit(mask,inds){let gs=V[mask].gens,from=P[mask],to=P[7^mask],mg=gs.map(g=>inds.map(j=>reduce(conj(from[j],g),ps[j]))),base=inds.map(j=>travel(from[j],to[j],ps[j]).dir),keyv=x=>x.join(","),seen=new Set([keyv(base)]),arr=[base];for(let x of arr)for(let i=0;i<gs.length;i++){let y=x.map((q,l)=>act(mg[i][l],q,ps[inds[l]])),k=keyv(y);if(!seen.has(k)){seen.add(k);arr.push(y)}}return arr.length}
 for(let round=0;round<maxRounds;round++){
   let add=Array.from({length:8},()=>[]);
   for(let mask=0;mask<8;mask++)for(let i=0;i<3;i++){let k=mask^(1<<i),K=edgeSet(V[mask].gens,P[mask],P[k],[i]).K;for(let g of K)if(!V[k].f.member(g))add[k].push(g)}
   let record={round,gens:V.map(z=>z.gens.length),add:add.map(g=>g.length),orbits:V.map((z,mask)=>[...[0,1,2].map(i=>localOrbit(mask,[i])),localOrbit(mask,[0,1,2])])};logs.push(record);
   if(add.every(g=>g.length===0))return{stable:true,logs,full:record.orbits.every(x=>x[0]*x[1]*x[2]===x[3])};
   for(let mask=0;mask<8;mask++)if(add[mask].length){let cur=V[mask],gs=[...cur.gens,...add[mask].sort((a,b)=>key(a).length-key(b).length).slice(0,1)],seen=new Set();gs=gs.filter(g=>{let k=pkey(g);if(seen.has(k))return false;seen.add(k);return true});if(gs.length>maxGens)return{limit:mask,logs,gens:gs.length};let n=make(gs);if(n.bad)return{failure:mask,round,logs,fold:summary(n.bad)};V[mask]=n;}
 }
 return {stable:false,logs}
}

const ps=[2,3,41],P0=ps.map(p=>pair(TG[0],TG[1],p)),P1=ps.map(p=>pair(TG[2],TG[3],p)),out=[];
for(let mask=1;mask<7;mask++){let a=[0,1,2].filter(i=>mask>>i&1),b=[0,1,2].filter(i=>!(mask>>i&1)),u=edgeSet([TG[0],TG[1]],P0,P1,a),v=edgeSet([TG[2],TG[3]],P1,P0,b),gs=[...u.K,...v.K],res=[];for(let p of [5,13,17]){let z=summary(foldTorsion(gs,p,10000));res.push({p,...z})}out.push({mask,indices:[u.index,v.index],gens:gs.length,res})}
let rounds=Number(process.argv[2]??0);
console.log(JSON.stringify({P0:P0.map(g=>g.map(fmt)),P1:P1.map(g=>g.map(fmt)),initial:out,transfers:rounds?cube13(rounds,500):null},null,2));
