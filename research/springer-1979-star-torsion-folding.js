// Exact torsion-aware folding of subgroups of PSL2(Q) acting on a Bruhat–Tits tree.
// Reuses arithmetic and lattice routines from springer-1979-star-folding.js.
// Finite stabilizers in PSL2(Q) are cyclic of order 1,2,3; a residual of infinite
// order or two distinct nontrivial finite cyclic subgroups certifies an infinite
// vertex stabilizer. Such failure does NOT certify a unipotent.
// Stable output certifies a discrete tree action. Returned V,E,S arrays have
// null entries at folded vertices/edges. E labels map target representatives
// into adjacent vertices at source; vertex groups S contain projective reps.
// API foldTorsion(gens,p=5), membership(graph,g), graphGenerators(graph).
// A fold either adds a residual to the target stabilizer, or merges target
// vertices by its exact transporter. Before folding, propagate each edge-fixing
// stabilizer to the neighboring vertex. These operations preserve the image
// of the associated graph-of-groups fundamental group. At termination local
// outgoing direction orbits are disjoint and edge stabilizers agree, so its
// Bass–Serre tree maps locally injectively, hence injectively, into T_p.
// The resulting subgroup therefore acts properly with the stored finite
// vertex stabilizers. Membership traverses the embedded tree orbit graph.
// Tests below verify the initial C3*C3 vertex groups and generator extraction.
// Exact BigInt rational arithmetic. Run with node.
// Candidate STAR group; combined edge stabilizer folding certificate only.
const G=(a,b)=>b?G(b,a%b):a<0n?-a:a,Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(!d)throw 0;if(d<0n){n=-n;d=-d}let g=G(n,d);return[n/g,d/g]},add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>Q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),m=(A,B)=>[add(mul(A[0],B[0]),mul(A[1],B[2])),add(mul(A[0],B[1]),mul(A[1],B[3])),add(mul(A[2],B[0]),mul(A[3],B[2])),add(mul(A[2],B[1]),mul(A[3],B[3]))],tr=A=>add(A[0],A[3]),det=A=>sub(mul(A[0],A[3]),mul(A[1],A[2])),inv=A=>[A[3],neg(A[1]),neg(A[2]),A[0]],I=[Q(1),Q(0),Q(0),Q(1)],solve=(M,r)=>{let T=M.map((a,i)=>[a[0],a[2],a[1],a[3],r[i]]);for(let j=0;j<4;j++){let k=T.findIndex((z,i)=>i>=j&&z[j][0]);if(k<0)throw 1;[T[j],T[k]]=[T[k],T[j]];let d=T[j][j];T[j]=T[j].map(q=>div(q,d));for(let i=0;i<4;i++)if(i!==j){let f=T[i][j];T[i]=T[i].map((q,l)=>sub(q,mul(f,T[j][l])))}}return T.map(a=>a[4])},fmt=a=>a[0]+"/"+a[1],A=[Q(1,2),Q(-3,2),Q(1,2),Q(1,2)]; 
function build(x,y,z,t,X,Y,den){let u=div(add(Q(1),Q(X,den)),Q(2)),w=div(sub(Q(Y,den),sub(mul(Q(2),y),Q(1))),Q(6)),v=add(sub(mul(Q(2),y),Q(1)),mul(Q(3),w)),C=[u,v,w,sub(Q(1),u)],B=solve([I,A,C,m(C,A)],[Q(1),x,z,t]);let D=solve([m(m(A,B),C),m(m(inv(A),B),C),m(m(A,inv(B)),C),m(m(A,B),inv(C))],[Q(0),tr(m(m(inv(A),B),C)),tr(m(m(A,inv(B)),C)),tr(m(m(A,B),inv(C)))]);return [A,B,C,D]}

function mod(a,p){let n=((a[0]%p)+p)%p,d=a[1]%p;for(let i=1n;i<p;i++)if((d*i)%p===1n)return Number(n*i%p);throw 2}function reduce(M,p,k=1){return M.map(q=>mod(mul(q,Q(k)),BigInt(p)))};function norm([a,c],p){if(c===0)return p;for(let i=1;i<p;i++)if(c*i%p===1)return a*i%p};function act(M,x,p){let [a,c]=x===p?[1,0]:[x,1];return norm([(M[0]*a+M[1]*c)%p,(M[2]*a+M[3]*c)%p],p)};function val(n,p){if(!n)return 100000;let k=0;while(n%p===0n){n/=p;k++}return k}function dist(M,p=5n){return Math.max(0,-2*Math.min(...M.map(q=>val(q[0],p)-val(q[1],p))))};function key(M){return M.map(fmt).join(",")}function member(g,B,C){let P=[I,B,inv(B)],T=[C,inv(C)],d=dist(g),steps=[];while(d){let found=false;for(let i=0;i<3&&!found;i++)for(let j=0;j<2&&!found;j++){let h=m(inv(m(P[i],T[j])),g),e=dist(h);if(e===d-2){g=h;d=e;steps.push([i,j]);found=true}}if(!found)return {ok:false,steps,d}}let k=key(g),ok=P.some(h=>key(h)===k||key(h.map(neg))===k);return {ok,steps,res:k}}function schreier(G1,G2,base,p){let gens=[G1,G2,inv(G1),inv(G2)],mg=gens.map(g=>reduce(g,p));let orbit=new Map([[base,{g:I,w:""}]]),Qq=[base];for(let x of Qq)for(let i=0;i<4;i++){let y=act(mg[i],x,p);if(!orbit.has(y)){let r=orbit.get(x);orbit.set(y,{g:m(gens[i],r.g),w:i+r.w});Qq.push(y)}}let K=[];for(let x of Qq)for(let i=0;i<4;i++){let y=act(mg[i],x,p),r=orbit.get(x),s=orbit.get(y);let k=m(m(inv(s.g),gens[i]),r.g);if(key(k)!==key(I)&&key(k)!==key(I.map(neg)))K.push({k,w:[s.w,i,r.w]})}return{orbit:Qq,K}}
let [Aa,B,C,D]=build(Q(-271,246),Q(7501,1230),Q(31,5),Q(101,30),-2201,12709,1230),glinv=M=>inv(M).map(q=>div(q,det(M))),conj=(P,M)=>m(m(glinv(P),M),P),P2=[Q(1),Q(0),Q(1),Q(2)],P3=[Q(3),Q(0),Q(0),Q(1)],P41=I,P2b=m(P2,[Q(1),Q(0),Q(1),Q(2)]),P3b=m(P3,[Q(1),Q(0),Q(2),Q(3)]),P41b=[Q(13),Q(41),Q(1),Q(0)];
function qval(q,p){return val(q[0],p)-val(q[1],p)}function travel(P,T,p){let X=m(glinv(P),T),mn=Math.min(...X.map(q=>qval(q,BigInt(p)))),dd=qval(det(X),BigInt(p))-2*mn;if(!dd)return {dd};let s=mn<0?Q(BigInt(p)**BigInt(-mn)):Q(1,BigInt(p)**BigInt(mn)),M=X.map(q=>mod(mul(q,s),BigInt(p))),dir=norm((M[0]||M[2])?[M[0],M[2]]:[M[1],M[3]],p);return {dd,dir}}function next(P,dir,p){return m(P,dir===p?[Q(1),Q(0),Q(0),Q(p)]:[Q(dir),Q(p),Q(1),Q(0)])}
function pkey(X){let z=X.find(q=>q[0]);return key(z&&z[0]<0n?X.map(neg):X)}
function isCentral(X){return pkey(X)===pkey(I)}
function finiteOrder(X){if(isCentral(X))return 1;let t=tr(X),s=mul(t,t);return s[0]===0n?2:s[0]===s[1]?3:0}
function foldTorsion(gs,p=5,limit=100000){
 let V=[I],S=[[I]],E=[],failure=null,folds=0,adds=0,init;
 function stab(u,g){
   if(travel(V[u],m(g,V[u]),p).dd!==0)throw Error("claimed stabilizer moves vertex");
   if(S[u].some(a=>pkey(a)===pkey(g)))return false;
   let order=finiteOrder(g);
   if(!order){failure={kind:"infinite-order-stabilizer",vertex:u,matrix:g.map(fmt),trace:fmt(tr(g))};return false}
   if(S[u].length>1){failure={kind:"distinct-finite-cyclic-subgroups",vertex:u,old:S[u].slice(1).map(a=>a.map(fmt)),new:g.map(fmt),trace:fmt(tr(g))};return false}
   S[u]=[I,g];if(order===3)S[u].push(m(g,g));adds++;return true;
 }
 function oriented(e,sign){return sign?{u:e.v,v:e.u,h:inv(e.h)}:e}
 function dir(e,s){return travel(V[e.u],m(m(s,e.h),V[e.v]),p).dir}
 for(let k of gs){let g=k.k??k,source=0,P=I;for(let i=0;i<10000;i++){let {dd,dir:d}=travel(P,g,p);if(!dd){if(i===0)stab(0,g);break}if(dd===1){E.push({u:source,v:0,h:g});break}P=next(P,d,p);let v=V.length;V.push(P);S.push([I]);E.push({u:source,v,h:I});source=v;if(i===9999)throw Error("initial path too long")}if(failure)return {ok:false,adds,folds,failure}}
 init=[V.length,E.length];
 for(let rounds=0;rounds<limit;rounds++){
   let changed=false;
   // propagate stabilizers of an edge into the neighboring vertex group.
   for(let e0 of E){if(!e0)continue;for(let sign of [0,1]){let e=oriented(e0,sign),d=dir(e,I);for(let s of S[e.u]){if(isCentral(s)||dir(e,s)!==d)continue;let l=m(m(inv(e.h),s),e.h);if(stab(e.v,l))changed=true;if(failure)return {ok:false,init,folds,adds,failure}}}}
   if(changed)continue;
   let dirs=new Map(),collision=null;
   outer:for(let j=0;j<E.length;j++){if(!E[j])continue;for(let sign of [0,1]){let e=oriented(E[j],sign);for(let s of S[e.u]){let d=dir(e,s),k=e.u+":"+d,h=m(s,e.h),o=dirs.get(k);if(!o){dirs.set(k,{j,sign,u:e.u,t:e.v,h});continue}if(o.j===j&&o.sign===sign)continue;collision={o,j,sign,t:e.v,h};break outer}}}
   if(!collision){
     let result={ok:true,init,folds,adds,vertices:V.filter(Boolean).length,edges:E.filter(Boolean).length,finiteStabilizers:S.filter(x=>x&&x.length>1).map(x=>x.length)};
     let member=g=>{let u=0,T=g,steps=0;for(;steps<100000;steps++){let r=travel(V[u],T,p);if(!r.dd)return u===0&&S[0].some(s=>pkey(s)===pkey(T));let found=false;for(let e0 of E){if(!e0)continue;for(let sign of [0,1]){let e=oriented(e0,sign);if(e.u!==u)continue;for(let s of S[u])if(dir(e,s)===r.dir){T=m(inv(m(s,e.h)),T);u=e.v;found=true;break}if(found)break}if(found)break}if(!found)return false}throw Error("membership path too long")};
     return {...result,member,V,E,S};
   }
   let {o,j,t,h}=collision,l=m(inv(o.h),h);
   E[j]=null;folds++;
   if(o.t===t){stab(t,l);if(failure)return {ok:false,init,folds,adds,failure};continue}
   let keep=o.t,kill=t;if(kill===0){keep=t;kill=o.t;l=inv(l)}
   for(let s of S[kill]){stab(keep,m(m(l,s),inv(l)));if(failure)return {ok:false,init,folds,adds,failure}}
   for(let e of E)if(e){if(e.u===kill){e.u=keep;e.h=m(l,e.h)}if(e.v===kill){e.v=keep;e.h=m(e.h,inv(l))}}
   V[kill]=null;S[kill]=null;
 }
 return {ok:false,init,folds,adds,failure:{kind:"fold-limit"}};
}
function summary(r){let {member,V,E,S,...x}=r;return x}

function membership(graph,g){if(!graph.ok)throw Error("graph is not certified discrete");return graph.member(g)}
function graphGenerators(graph){
 if(!graph.ok)throw Error("graph is not certified discrete");
 let T=[];T[0]=I;let queue=[0];
 for(let u of queue)for(let e of graph.E){if(!e)continue;let v,h;if(e.u===u){v=e.v;h=e.h}else if(e.v===u){v=e.u;h=inv(e.h)}else continue;if(T[v]===undefined){T[v]=m(T[u],h);queue.push(v)}}
 if(queue.length!==graph.vertices)throw Error("disconnected folded graph");
 let out=[],seen=new Set();let push=g=>{let k=pkey(g);if(!isCentral(g)&&!seen.has(k)){seen.add(k);out.push(g)}};
 for(let e of graph.E)if(e)push(m(m(T[e.u],e.h),inv(T[e.v])));
 for(let v of queue)for(let s of graph.S[v])push(m(m(T[v],s),inv(T[v])));
 return out;
}
module.exports={G,Q,add,neg,sub,mul,div,m,tr,det,inv,I,fmt,key,glinv,conj,mod,reduce,norm,act,val,qval,travel,next,pkey,isCentral,finiteOrder,foldTorsion,membership,graphGenerators,Aa,B,C,D,P2,P3,P41,P2b,P3b,P41b,summary};
if(require.main===module){
 const f0=foldTorsion([Aa,D]), f1=foldTorsion([B,C]);
 if(!f0.ok||!f1.ok||f0.vertices!==2||f1.vertices!==2||f0.edges!==1||f1.edges!==1||!f0.member(Aa)||!f0.member(D)||!f1.member(B)||!f1.member(C)||f0.member(B))throw Error("vertex group certificate mismatch");
 for(let g of [f0,f1]){let t=foldTorsion(graphGenerators(g));if(!t.ok||t.vertices!==g.vertices||t.edges!==g.edges)throw Error("generator extraction mismatch");}
 console.log(JSON.stringify({G0:summary(f0),G1:summary(f1)},null,2));
}
